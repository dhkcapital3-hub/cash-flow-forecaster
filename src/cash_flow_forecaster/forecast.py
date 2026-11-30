"""Build a 13-week cash flow forecast from weekly receipt and payment lines.

Each line is a dict with:
    line: str            — e.g. "Customer collections"
    kind: "receipt" | "payment"
    weeks: list[float]   — one amount per week, for 13 weeks

The builder returns, per line, the 13-week total, plus weekly
receipts, payments and net, and the rolling ending cash balance
for each week starting from the opening cash.

The point of the tool is the crunch: the week cash first goes
negative, the lowest cash week, and the weeks cash falls below
the minimum you need to keep in the bank.
"""

from __future__ import annotations

WEEKS = 13


def build_forecast(opening_cash: float, lines: list[dict],
                   weeks: int = WEEKS) -> dict:
    """Build the full 13-week cash forecast from receipt/payment lines."""
    built_lines = []
    for line in lines:
        kind = line.get("kind", "payment")
        if kind not in ("receipt", "payment"):
            raise ValueError(f"Line {line.get('line')!r}: kind must be "
                             f"'receipt' or 'payment', got {kind!r}")
        amounts = [float(a) for a in line["weeks"]]
        if len(amounts) != weeks:
            raise ValueError(f"Line {line.get('line')!r}: expected "
                             f"{weeks} weekly amounts, got {len(amounts)}")
        built_lines.append({
            "line": line["line"],
            "kind": kind,
            "weeks": [round(a, 2) for a in amounts],
            "total": round(sum(amounts), 2),
        })

    def _weekly(kind: str) -> list[float]:
        kind_lines = [l for l in built_lines if l["kind"] == kind]
        return [round(sum(l["weeks"][i] for l in kind_lines), 2)
                for i in range(weeks)]

    receipts = _weekly("receipt")
    payments = _weekly("payment")
    net = [round(receipts[i] - payments[i], 2) for i in range(weeks)]
    ending_cash: list[float] = []
    balance = round(float(opening_cash), 2)
    for n in net:
        balance = round(balance + n, 2)
        ending_cash.append(balance)

    return {
        "opening_cash": round(float(opening_cash), 2),
        "weeks": weeks,
        "lines": built_lines,
        "receipts": {"weekly": receipts, "total": round(sum(receipts), 2)},
        "payments": {"weekly": payments, "total": round(sum(payments), 2)},
        "net": {"weekly": net, "total": round(sum(net), 2)},
        "ending_cash": ending_cash,
    }


def check_forecast(forecast: dict, minimum_cash: float = 50000) -> dict:
    """Check a built forecast for the things a CFO would flag first.

    Returns plain facts only — no invented causes. A warning is raised
    when cash goes negative in any week, when ending cash falls below
    the minimum cash level, or when the 13-week net is negative.
    """
    receipts = forecast["receipts"]["total"]
    payments = forecast["payments"]["total"]
    net = forecast["net"]["total"]
    ending = forecast["ending_cash"]
    warnings = []
    first_negative = next((i + 1 for i, c in enumerate(ending) if c < 0), None)
    if first_negative is not None:
        warnings.append(
            f"Cash goes negative in week {first_negative}.")
    below = [i + 1 for i, c in enumerate(ending) if c < minimum_cash]
    if below:
        warnings.append(
            f"Ending cash falls below ${minimum_cash:,.0f} in weeks "
            + ", ".join(f"W{w}" for w in below) + ".")
    if net < 0:
        warnings.append(f"13-week net is negative: ${net:,.0f}.")
    minimum_cash_value = min(ending)
    minimum_week = ending.index(minimum_cash_value) + 1
    receipt_lines = sorted(
        (l for l in forecast["lines"] if l["kind"] == "receipt"),
        key=lambda l: l["total"], reverse=True)
    payment_lines = sorted(
        (l for l in forecast["lines"] if l["kind"] == "payment"),
        key=lambda l: l["total"], reverse=True)
    return {
        "total_receipts": receipts,
        "total_payments": payments,
        "net": net,
        "opening_cash": forecast["opening_cash"],
        "final_ending_cash": ending[-1],
        "minimum_ending_cash": minimum_cash_value,
        "minimum_cash_week": minimum_week,
        "first_negative_week": first_negative,
        "weeks_below_minimum": below,
        "largest_receipt_line": receipt_lines[0]["line"] if receipt_lines else None,
        "largest_payment_line": payment_lines[0]["line"] if payment_lines else None,
        "warnings": warnings,
    }
