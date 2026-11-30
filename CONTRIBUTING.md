# Contributing

Thanks for looking — this is a small, focused tool, and issues from a
real cash cycle are worth more than new features.

## How to help

- **File an issue** for what your forecast actually needs: the lines,
  timing, or minimum-cash rules your cash cycle runs on. Include the
  shape of the problem if you can (anonymised is fine).
- **Report a bug** with the smallest input that reproduces it and
  the output you expected.
- **Open a pull request** for a fix or a small, well-tested addition.
  Keep it focused — one change per PR.

## Running the tests

```bash
pip install -e ".[dev]"
python -m pytest tests -q
```

Every change should keep the tests passing. New calculations need a
test that shows the exact numbers.

## Ground rules

- Every line needs exactly 13 weekly amounts, and the ending cash
  must roll week by week from the opening cash.
- Every number must trace back to its inputs. No invented causes,
  no invented results.
- Draft commentary is always marked for human review.
- No API keys, no network calls.
