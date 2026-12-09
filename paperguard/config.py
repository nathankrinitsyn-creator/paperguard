import os
from dataclasses import dataclass


@dataclass
class RiskConfig:
    max_position_pct: float = 0.10     # single trade <= 10% of equity
    daily_loss_limit_pct: float = 0.02 # halt after -2% on the day
    max_open_positions: int = 5


def load_env():
    """Load .env if python-dotenv is available; never hard-fail without it."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass


def alpaca_settings():
    load_env()
    base_url = os.environ.get("ALPACA_BASE_URL", "https://paper-api.alpaca.markets")
    # Hard guard: paper only. This is the whole point of the project.
    if "paper-api" not in base_url:
        raise ValueError("PaperGuard is paper-only. ALPACA_BASE_URL must be the paper endpoint.")
    return {
        "key_id": os.environ.get("ALPACA_API_KEY", ""),
        "secret": os.environ.get("ALPACA_SECRET_KEY", ""),
        "base_url": base_url,
    }
