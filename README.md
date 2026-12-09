# PaperGuard

A safety layer for paper-trading bots. PaperGuard sits between a trading
signal (from an AI, a script, or a human) and a **paper-only** Alpaca account,
and checks every trade against hard risk rules written in plain code — not by
the AI — before anything executes.

## Why

Most beginner trading-bot repos connect a model straight to a broker with no
guardrails. One bad signal can blow up the account. PaperGuard is the missing
middle layer: the signal can suggest anything, but it only executes if it
passes the risk manager, and a human can stop everything with one command.

## Rules (v0.1)

- **Paper only** — refuses to run against a live-trading endpoint.
- **Max position size** — no single trade may exceed a set % of equity.
- **Daily loss limit** — trading halts for the day once losses pass the limit.
- **Max open positions** — caps how many positions can be open at once.
- **Kill switch** — a single flag (or Telegram `/kill`) blocks all new trades.
- **Trade log** — every approved and rejected signal is written to a JSONL log.

## Quick start (no broker needed)

```bash
pip install -r requirements.txt
python examples/simulated_run.py
```

This runs simulated signals through the risk manager and prints each decision.

## With Alpaca paper + Telegram (optional)

1. Create a free paper account at https://app.alpaca.markets and get paper API keys.
2. Copy `.env.example` to `.env` and fill in your **paper** keys and Telegram bot token.
3. Run `python -m paperguard.main`.

## Status

v0.1 scaffold: risk manager, config, trade log, and simulated runner are
working and tested. Alpaca and Telegram integrations are wired as thin
clients to be completed next.

## License

MIT — see LICENSE.
