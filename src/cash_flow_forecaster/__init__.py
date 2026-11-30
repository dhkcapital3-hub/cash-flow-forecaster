"""13-Week Cash Flow Forecaster — small, auditable cash forecasts.

Turn weekly receipt and payment lines into a 13-week rolling cash
forecast: ending cash per week, the week cash first goes negative,
the lowest cash week, and the weeks cash falls below the minimum
you need to keep in the bank. Built for fractional CFOs and founders
who need to see a cash crunch coming while there is still time to
act on it.

No API keys, no network calls, no black box. Every number can be
traced back to its inputs, and every draft summary is marked for
human review before it goes to a board, investor, or lender.
"""

from .commentary import draft_cash_commentary
from .forecast import WEEKS, build_forecast, check_forecast

__all__ = [
    "WEEKS",
    "build_forecast",
    "check_forecast",
    "draft_cash_commentary",
]

__version__ = "0.1.0"
