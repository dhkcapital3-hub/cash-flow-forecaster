# 13-Week Cash Flow Forecaster

[![Tests](https://github.com/dhkcapital3-hub/cash-flow-forecaster/actions/workflows/tests.yml/badge.svg)](https://github.com/dhkcapital3-hub/cash-flow-forecaster/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](pyproject.toml)

Small, auditable 13-week cash forecasts for startups and fractional CFOs.

No API keys. No network calls. No black box. Every number can be
traced back to its inputs, and every draft summary is marked
for human review before it goes to a board, investor, or lender.

Built by Diana Kwon.

## Who it's for

The founder or fractional CFO who needs to see a cash crunch coming
while there is still time to act on it — collections slowing, a tax
week landing, payroll running ahead of receipts.

## What it does

- **Weekly receipts and payments** — one amount per line per week,
  for 13 weeks.
- **Rolling ending cash** — the bank balance at the end of every
  week, rolled forward from the opening cash.
- **Crunch flags** — the week cash first goes negative, the lowest
  cash week, and the weeks ending cash falls below the minimum
  you need to keep in the bank.
- **Largest lines** — the biggest receipt and payment lines over
  the 13 weeks. Plain facts only, no invented causes.
- **Draft cash commentary** — deterministic first-draft text with
  the exact numbers filled in. It never invents a cause.

## Install

```bash
pip install git+https://github.com/dhkcapital3-hub/cash-flow-forecaster.git
```

Or from source:

```bash
git clone https://github.com/dhkcapital3-hub/cash-flow-forecaster.git
cd cash-flow-forecaster
pip install -e ".[dev]"
```

## Quick start

```bash
python -m cash_flow_forecaster.cli --example
```

Or with your own CSV (`line,kind,w01..w13`):

```bash
python -m cash_flow_forecaster.cli --csv examples/sample_cash_flow.csv --opening-cash 120000
```

The example: $815,000 in, $991,000 out over 13 weeks, from $120,000
opening cash. Cash goes negative in week 6, bottoms at $-68,000 in
week 10, and ends at $-56,000 — the crunch is visible a month
before it happens.

In Python:

```python
from cash_flow_forecaster import build_forecast, draft_cash_commentary

forecast = build_forecast(120000, [
    {"line": "Customer collections", "kind": "receipt",
     "weeks": [40000, 45000, 50000, 55000, 50000, 60000, 65000,
               60000, 55000, 60000, 65000, 70000, 75000]},
    {"line": "Payroll", "kind": "payment",
     "weeks": [30000, 30000, 30000, 30000, 45000, 30000, 30000,
               30000, 45000, 30000, 30000, 30000, 30000]},
])
print(forecast["ending_cash"][-1])  # 450000.0
print(draft_cash_commentary(forecast))
```

## Tests

```bash
python -m pytest tests -q
```

Tests also run automatically on every push via GitHub Actions.

## Companion tools

[ai-cfo-toolkit](https://github.com/dhkcapital3-hub/ai-cfo-toolkit)
— the monthly close: budget vs actual variance, bear/base/bull
forecasts, cash runway, and a one-page monthly CFO pack.

[annual-budget-builder](https://github.com/dhkcapital3-hub/annual-budget-builder)
— turn last year's actuals into next year's monthly budget: growth
per line, seasonality phasing, quarterly totals, and a draft summary.

## Status

v0.1.0 — early, focused, and intentionally small. The next steps
are real-world use: try it on your real 13 weeks, file issues for
the lines, timing, and minimum-cash rules your cash cycle actually
needs, and tell us what the forecast is missing.

## License

MIT — see `LICENSE`.
