import json
import time


class TradeLog:
    """Append-only JSONL log of every decision, approved or not."""

    def __init__(self, path="trades.jsonl"):
        self.path = path

    def record(self, signal, decision):
        row = {
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "symbol": signal.symbol,
            "side": signal.side,
            "notional": signal.notional,
            "source": signal.source,
            "approved": decision.approved,
            "reasons": decision.reasons,
        }
        with open(self.path, "a") as f:
            f.write(json.dumps(row) + "\n")
        return row
