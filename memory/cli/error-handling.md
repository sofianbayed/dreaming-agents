---
name: CLI error handling (bad input gives tracebacks)
description: Invalid CLI input (unknown station, malformed --at, non-positive --hours or --step-minutes) currently raises uncaught ValueErrors and prints a Python traceback; none of these paths are tested.
sources: [10-todo-review (2026-10-21 02:28)]
---
- Observed 2026-10-21 02:28 (transcript 10), on 0.4.0, Python 3.11.17, run from the repo root:
  - `python -m tidewick predict nope-station --hours 1` → traceback ending `ValueError: no station 'nope-station' in stations.json` (raised in `stations.load`, called from `cli.main`).
  - `python -m tidewick predict port-avery --hours 0` → traceback ending `ValueError: hours and step_minutes must be positive` (raised in `predict.series`).
  - `python -m tidewick predict port-avery --at not-a-date` → traceback ending `ValueError: Invalid isoformat string: 'not-a-date'` (raised by `datetime.fromisoformat` in `cli.main`).
- No code catches these. No test covers them (the tests in `tests/test_cli.py` only check success paths).
- Proposed fix (not done): catch ValueError in `cli.main`, print a one-line message to stderr, and return a non-zero exit code. Add tests for each case.
- Related: [[project/review-next-steps]].
