"""Run simulated signals through the risk manager — no broker, no keys."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from paperguard.models import TradeSignal, AccountState
from paperguard.risk import RiskManager
from paperguard.config import RiskConfig

account = AccountState(equity=100.0, day_start_equity=100.0, open_positions=0)
risk = RiskManager(RiskConfig())

signals = [
    TradeSignal("SPY", "buy", 5.0, "demo"),     # small, should pass
    TradeSignal("SPY", "buy", 50.0, "demo"),    # 50% of equity, should fail size rule
    TradeSignal("QQQ", "buy", 5.0, "demo"),     # fine
]

for s in signals:
    d = risk.check(s, account)
    print(("APPROVED " if d.approved else "REJECTED "), s.symbol, f"${s.notional:,.2f}", d.reasons or "")

risk.kill()
d = risk.check(TradeSignal("SPY", "buy", 1.0, "demo"), account)
print("After /kill:", "APPROVED" if d.approved else "REJECTED", d.reasons)
