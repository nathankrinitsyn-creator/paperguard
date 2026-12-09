from .models import TradeSignal, AccountState, Decision
from .config import RiskConfig


class RiskManager:
    """Hard-coded risk checks. No AI in this layer, on purpose."""

    def __init__(self, config: RiskConfig = None):
        self.config = config or RiskConfig()
        self.killed = False

    def kill(self):
        self.killed = True

    def resume(self):
        self.killed = False

    def check(self, signal: TradeSignal, account: AccountState) -> Decision:
        reasons = []

        if self.killed:
            reasons.append("kill switch is active")

        if signal.side not in ("buy", "sell"):
            reasons.append(f"invalid side: {signal.side}")

        if signal.notional <= 0:
            reasons.append("notional must be positive")

        max_notional = account.equity * self.config.max_position_pct
        if signal.notional > max_notional:
            reasons.append(
                f"position too large: ${signal.notional:,.2f} > "
                f"{self.config.max_position_pct:.0%} of equity (${max_notional:,.2f})"
            )

        if account.equity > 0:
            day_pnl_pct = (account.equity - account.day_start_equity) / account.day_start_equity
            if day_pnl_pct <= -self.config.daily_loss_limit_pct:
                reasons.append(
                    f"daily loss limit hit ({day_pnl_pct:.2%}); trading halted for the day"
                )

        if signal.side == "buy" and account.open_positions >= self.config.max_open_positions:
            reasons.append(f"max open positions reached ({self.config.max_open_positions})")

        return Decision(approved=not reasons, reasons=reasons)
