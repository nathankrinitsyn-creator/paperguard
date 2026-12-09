# Roadmap

## v0.1 (current)
- Hard-coded risk manager: position-size cap, daily loss limit, max open positions, kill switch
- Paper-only guard (refuses live broker endpoints)
- Trade decision logging (JSONL)
- Simulated runner and test suite

## v0.2 (next)
- Telegram approve/deny buttons wired to execution
- /kill, /resume, /status commands
- Live Alpaca paper account state (equity, positions) feeding the risk checks

## v0.3
- Trade-log analysis: win rate and expectancy across 100+ paper trades
- Config file support (YAML) in addition to code defaults
- Example signal sources (simple moving-average demo)

## Later
- Additional paper broker adapters
- Docker packaging
