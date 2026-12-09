"""Thin Alpaca paper client. Execution happens only after RiskManager approval."""
import requests

from .config import alpaca_settings


class AlpacaPaperClient:
    def __init__(self):
        s = alpaca_settings()
        self.base = s["base_url"].rstrip("/")
        self.headers = {
            "APCA-API-KEY-ID": s["key_id"],
            "APCA-API-SECRET-KEY": s["secret"],
        }

    def account(self):
        r = requests.get(f"{self.base}/v2/account", headers=self.headers, timeout=15)
        r.raise_for_status()
        return r.json()

    def submit_order(self, symbol, side, notional):
        payload = {
            "symbol": symbol,
            "side": side,
            "type": "market",
            "time_in_force": "day",
            "notional": str(notional),
        }
        r = requests.post(f"{self.base}/v2/orders", headers=self.headers, json=payload, timeout=15)
        r.raise_for_status()
        return r.json()
