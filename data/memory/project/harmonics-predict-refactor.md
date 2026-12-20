---
name: harmonics/predict readability refactor
description: Behaviour-preserving refactor of tidewick/harmonics.py and predict.py done 2026-10-21; what changed and how it was verified.
sources: [09-refactor-harmonics (2026-10-21 02:27)]
---
# Refactor of harmonics.py and predict.py (09-refactor-harmonics, 2026-10-21)

Request: readability only, no behaviour change; run all tests (incl. skipped-by-default) before and after. Uncommitted; repacked to `/mnt/session/outputs/tidewick.tar.gz` (pycache removed).

Changes:
- `harmonics.speed()`: `try/except KeyError ... from None` replaced by `if name not in SPEEDS:` raise the same KeyError message (known names sorted).
- `predict.py`: added constants `MINUTES_PER_HOUR = 60`, `SECONDS_PER_HOUR = 3600.0`; private helper `_hours_since_epoch(when)`; `series()` now builds timestamps with a generator + list comprehension and is typed `list[tuple[datetime, float]]`. Step count still `int(hours * MINUTES_PER_HOUR / step_minutes) + 1` (truncating) — keep that.
- Public signatures, math and error messages unchanged. Module-level names `EPOCH`, `FEET_PER_METER`, `SPEEDS` are used only in their own modules.

Callers: `cli.py` uses `predict.to_units/height_at/series`; `stations.py` uses `harmonics.speed` to validate names; tests use `predict.series/to_units`.

Verification: `make test`, `make slow`, `make check` identical before/after (see [[build/tests]]); CLI spot check `python -m tidewick predict cape-mallow --at 2026-03-01T06:00` → `Cape Mallow (MSL)  2026-03-01T06:00  1.59 m`. Note `predict port-avery --hours 6` without `--at` starts from the current time, so its output is not a stable comparison.

Style check limits still apply (100 cols, module docstrings): see [[project/conventions]].
