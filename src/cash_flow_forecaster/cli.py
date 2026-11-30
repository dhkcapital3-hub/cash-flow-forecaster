"""Command line: run the example 13-week forecast and print the summary.

Usage:
    python -m cash_flow_forecaster.cli --example
    python -m cash_flow_forecaster.cli --csv examples/sample_cash_flow.csv --opening-cash 120000
"""

from __future__ import annotations

import argparse
import csv
import json
import sys

from .commentary import draft_cash_commentary
from .forecast import WEEKS, build_forecast, check_forecast


def _example_lines() -> list[dict]:
    return [
        {"line": "Customer collections", "kind": "receipt",
         "weeks": [40000, 45000, 50000, 55000, 50000, 60000, 65000,
                   60000, 55000, 60000, 65000, 70000, 75000]},
        {"line": "Other income", "kind": "receipt",
         "weeks": [5000] * 13},
        {"line": "Payroll", "kind": "payment",
         "weeks": [30000, 30000, 30000, 30000, 45000, 30000, 30000,
                   30000, 45000, 30000, 30000, 30000, 30000]},
        {"line": "Rent", "kind": "payment",
         "weeks": [12000] * 13},
        {"line": "Vendors", "kind": "payment",
         "weeks": [20000, 22000, 18000, 25000, 20000, 22000, 20000,
                   24000, 20000, 22000, 18000, 25000, 20000]},
        {"line": "Tax", "kind": "payment",
         "weeks": [0, 0, 0, 0, 0, 35000, 0, 0, 0, 0, 0, 0, 0]},
        {"line": "Debt service", "kind": "payment",
         "weeks": [8000] * 13},
    ]


def _print_forecast(forecast: dict, minimum_cash: float = 50000) -> None:
    print("13-week cash forecast")
    for line in forecast["lines"]:
        print(f"  {line['line']} ({line['kind']}): "
              f"${line['total']:,.0f} over 13 weeks")
    print(f"\nOpening cash: ${forecast['opening_cash']:,.0f}")
    print(f"Receipts: ${forecast['receipts']['total']:,.0f}")
    print(f"Payments: ${forecast['payments']['total']:,.0f}")
    print(f"Net:      ${forecast['net']['total']:,.0f}")
    print("Ending cash: " + ", ".join(
        f"W{i + 1}=${v:,.0f}" for i, v in enumerate(forecast["ending_cash"])))
    print("\nChecks")
    print(json.dumps(check_forecast(forecast, minimum_cash=minimum_cash), indent=2))
    print("\n" + draft_cash_commentary(forecast, minimum_cash=minimum_cash))


def _example() -> None:
    _print_forecast(build_forecast(120000, _example_lines()))


def _from_csv(path: str, opening_cash: float,
              minimum_cash: float = 50000) -> None:
    week_cols = [f"w{i + 1:02d}" for i in range(WEEKS)]
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    lines = [{
        "line": r["line"],
        "kind": r.get("kind", "payment"),
        "weeks": [float(r[c]) for c in week_cols],
    } for r in rows]
    _print_forecast(build_forecast(opening_cash, lines),
                    minimum_cash=minimum_cash)


def main(argv=None):
    p = argparse.ArgumentParser(description="13-Week Cash Flow Forecaster")
    p.add_argument("--example", action="store_true", help="Run the built-in example")
    p.add_argument("--csv", help="Path to a cash-flow CSV "
                   "(line,kind,w01..w13)")
    p.add_argument("--opening-cash", type=float, default=0,
                   help="Opening cash balance (default 0)")
    p.add_argument("--minimum-cash", type=float, default=50000,
                   help="Minimum cash to keep in the bank (default 50000)")
    args = p.parse_args(argv)
    if args.example:
        _example()
        return 0
    if args.csv:
        _from_csv(args.csv, args.opening_cash, args.minimum_cash)
        return 0
    p.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
