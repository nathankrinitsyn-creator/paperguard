# Contributing

Thanks for looking. Issues and pull requests are welcome.

## Ground rule
PaperGuard is **paper-only by design**. Contributions that add live-trading
support will not be merged — the project's purpose is risk discipline before
real money is involved.

## Dev setup
```bash
pip install -r requirements.txt
python examples/simulated_run.py
python -m pytest tests/
```

## Pull requests
- Keep the risk manager free of network and AI calls — it must stay plain,
  testable code.
- Add a test for any new risk rule.
- Run the simulated runner and the test suite before opening the PR.
