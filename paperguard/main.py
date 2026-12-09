"""Entry point: check a signal against the risk manager, log it, and
execute on Alpaca paper only if approved (and, when Telegram is
configured, human-approved). Full loop wiring is the next build step."""
from .config import RiskConfig
from .models import TradeSignal, AccountState
from .risk import RiskManager
from .trade_log import TradeLog


def evaluate(signal, account, risk=None, log=None):
    risk = risk or RiskManager(RiskConfig())
    log = log or TradeLog()
    decision = risk.check(signal, account)
    log.record(signal, decision)
    return decision


if __name__ == "__main__":
    acct = AccountState(equity=100.0, day_start_equity=100.0, open_positions=0)
    sig = TradeSignal(symbol="SPY", side="buy", notional=5.0, source="demo")
    d = evaluate(sig, acct)
    print("APPROVED" if d.approved else "REJECTED", d.reasons or "")
