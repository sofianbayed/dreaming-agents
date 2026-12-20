---
name: Refactor of harmonics.py and predict.py
description: What was changed in the behaviour-preserving readability refactor of harmonics/predict, how it was verified, and constraints to keep.
sources: [sesn_example09]
---
- Task: refactor `tidewick/harmonics.py` and `tidewick/predict.py` for readability with no behaviour change; run all tests (including skipped-by-default) before and after and report how.
- Verification used (see [[build/tests]]): `make test` (14 tests, skipped=1), `make slow` (`TIDEWICK_SLOW=1`, 14 run), `make check` (+ style, 0 problems). Identical before and after. CLI spot check: `python -m tidewick predict port-avery --hours 6` and `predict cape-mallow --at 2026-03-01T06:00` (-> `Cape Mallow (MSL)  2026-03-01T06:00  1.59 m`).
- Changes made:
  - `harmonics.speed()`: try/except KeyError replaced by `if name not in SPEEDS:` raise; same exception type and message.
  - `predict.py`: constants `MINUTES_PER_HOUR = 60`, `SECONDS_PER_HOUR = 3600.0`; private helper `_hours_since_epoch(when)`; `series()` rewritten as a generator + list comprehension with return type `list[tuple[datetime, float]]`. Step count stays `int(hours * MINUTES_PER_HOUR / step_minutes) + 1` (truncation preserved).
- Facts: no `test_harmonics*` exists; `harmonics.speed` is used by `predict.py` and `stations.py` (validates names); `predict.to_units/height_at/series` used by `cli.py`. `EPOCH`, `FEET_PER_METER`, `SPEEDS` are referenced only in their own modules.
- Output repacked to `/mnt/session/outputs/tidewick.tar.gz` (after removing `__pycache__`).
- Gap: no unit tests for `harmonics` directly (only via predict/stations).
