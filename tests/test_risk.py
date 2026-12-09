import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from paperguard.models import TradeSignal, AccountState
from paperguard.risk import RiskManager
from paperguard.config import RiskConfig


def acct(equity=100.0, start=100.0, open_pos=0):
    return AccountState(equity=equity, day_start_equity=start, open_positions=open_pos)


def test_small_trade_approved():
    d = RiskManager(RiskConfig()).check(TradeSignal("SPY", "buy", 5.0), acct())
    assert d.approved


def test_oversized_trade_rejected():
    d = RiskManager(RiskConfig()).check(TradeSignal("SPY", "buy", 50.0), acct())
    assert not d.approved


def test_daily_loss_limit_halts():
    d = RiskManager(RiskConfig()).check(TradeSignal("SPY", "buy", 1.0), acct(equity=97.0))
    assert not d.approved


def test_kill_switch_blocks_everything():
    r = RiskManager(RiskConfig())
    r.kill()
    d = r.check(TradeSignal("SPY", "buy", 1.0), acct())
    assert not d.approved


def test_max_positions():
    d = RiskManager(RiskConfig()).check(TradeSignal("SPY", "buy", 1.0), acct(open_pos=5))
    assert not d.approved
