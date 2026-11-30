"""Deterministic draft commentary for a built cash forecast.

The text only repeats numbers the forecast actually produced. It never
invents a cause for a change, and it is always marked for human review
before it goes to a board, investor, or lender.
"""

from __future__ import annotations

from .forecast import check_forecast


def draft_cash_commentary(forecast: dict, minimum_cash: float = 50000) -> str:
    """Write a first-draft, one-paragraph summary of the 13-week forecast."""
    check = check_forecast(forecast, minimum_cash=minimum_cash)
    lines = [
        f"Draft 13-week cash forecast: ${check['total_receipts']:,.0f} in "
        f"and ${check['total_payments']:,.0f} out, for a net of "
        f"${check['net']:,.0f}.",
        f"Opening cash ${check['opening_cash']:,.0f}, ending cash "
        f"${check['final_ending_cash']:,.0f} in week "
        f"{forecast['weeks']}.",
        f"Lowest cash ${check['minimum_ending_cash']:,.0f} in week "
        f"{check['minimum_cash_week']}.",
    ]
    if check["first_negative_week"] is not None:
        lines.append(
            f"Cash goes negative in week {check['first_negative_week']} — "
            f"act before then.")
    if check["largest_receipt_line"]:
        lines.append(
            f"Largest receipt line: {check['largest_receipt_line']}.")
    if check["largest_payment_line"]:
        lines.append(
            f"Largest payment line: {check['largest_payment_line']}.")
    if check["warnings"]:
        lines.append("Flags: " + " ".join(check["warnings"]))
    lines.append("Human review required before sharing — "
                 "check every receipt and payment line.")
    return " ".join(lines)
