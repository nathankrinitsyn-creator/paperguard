from dataclasses import dataclass, field


@dataclass
class TradeSignal:
    symbol: str
    side: str            # "buy" or "sell"
    notional: float      # dollar value of the trade
    source: str = "manual"


@dataclass
class AccountState:
    equity: float
    day_start_equity: float
    open_positions: int = 0


@dataclass
class Decision:
    approved: bool
    reasons: list = field(default_factory=list)
