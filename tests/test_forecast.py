"""Tests for cash-flow-forecaster v0.1.0."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cash_flow_forecaster import (
    build_forecast,
    check_forecast,
    draft_cash_commentary,
)
from cash_flow_forecaster.cli import _example_lines, main


def test_build_forecast_example_totals():
    forecast = build_forecast(120000, _example_lines())
    assert forecast["receipts"]["total"] == 815000.0
    assert forecast["payments"]["total"] == 991000.0
    assert forecast["net"]["total"] == -176000.0
    assert forecast["ending_cash"][-1] == -56000.0


def test_ending_cash_rolls_week_by_week():
    forecast = build_forecast(120000, _example_lines())
    assert forecast["ending_cash"][0] == 95000.0
    assert forecast["ending_cash"][4] == 15000.0
    assert forecast["ending_cash"][5] == -27000.0


def test_first_negative_week_is_six_and_minimum_is_week_ten():
    forecast = build_forecast(120000, _example_lines())
    check = check_forecast(forecast)
    assert check["first_negative_week"] == 6
    assert check["minimum_ending_cash"] == -68000.0
    assert check["minimum_cash_week"] == 10


def test_weeks_below_minimum_cash():
    forecast = build_forecast(120000, _example_lines())
    check = check_forecast(forecast, minimum_cash=50000)
    assert check["weeks_below_minimum"] == [4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    assert any("W4" in w for w in check["warnings"])


def test_no_negative_weeks_when_cash_is_ample():
    forecast = build_forecast(500000, _example_lines())
    check = check_forecast(forecast)
    assert check["first_negative_week"] is None
    assert check["minimum_ending_cash"] == 312000.0
    assert check["weeks_below_minimum"] == []


def test_rejects_wrong_week_count():
    try:
        build_forecast(100000, [
            {"line": "Sales", "kind": "receipt", "weeks": [1000] * 12},
        ])
    except ValueError as e:
        assert "13 weekly amounts" in str(e)
    else:
        raise AssertionError("Expected ValueError for 12 weeks")


def test_rejects_unknown_kind():
    try:
        build_forecast(100000, [
            {"line": "Mystery", "kind": "other", "weeks": [1000] * 13},
        ])
    except ValueError as e:
        assert "kind must be" in str(e)
    else:
        raise AssertionError("Expected ValueError for kind 'other'")


def test_check_flags_largest_lines():
    forecast = build_forecast(120000, _example_lines())
    check = check_forecast(forecast)
    assert check["largest_receipt_line"] == "Customer collections"
    assert check["largest_payment_line"] == "Payroll"


def test_commentary_repeats_real_numbers_and_requires_human_review():
    forecast = build_forecast(120000, _example_lines())
    text = draft_cash_commentary(forecast)
    assert "$815,000" in text
    assert "$-56,000" in text
    assert "week 6" in text
    assert "Human review required" in text


def test_cli_example_runs():
    assert main(["--example"]) == 0
