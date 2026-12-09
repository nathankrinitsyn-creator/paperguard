"""Telegram approval layer (skeleton).

Planned commands:
  /kill    — activate the kill switch (blocks all new trades)
  /resume  — deactivate the kill switch
  /status  — report equity, day P&L, open positions

Each trade that passes the risk manager is sent to the chat with
Approve / Deny inline buttons and only executes on Approve.
Wiring the button callbacks is the next build step.
"""
import os

from .config import load_env


def telegram_settings():
    load_env()
    return {
        "token": os.environ.get("TELEGRAM_BOT_TOKEN", ""),
        "chat_id": os.environ.get("TELEGRAM_CHAT_ID", ""),
    }
