---
name: tidewick harmonics.py and predict.py code layout (after the 02:27 readability refactor)
description: Current internals of harmonics.py and predict.py after the behaviour-preserving readability refactor of 2026-10-21 02:27; public signatures unchanged. No direct harmonics test yet.
sources: [09-refactor-harmonics (2026-10-21 02:27)]
---
- Refactor done 2026-10-21 02:27 (session 09). Behaviour, public signatures, math and error messages intended to be unchanged. Only these two files were edited; tests were not changed.
- `harmonics.py`: `SPEEDS` dict (M2, S2, N2, K1, O1, M4; deg/hour) and `speed(name)`. `speed` now does an explicit `if name not in SPEEDS:` check and raises `KeyError("unknown constituent ...; known: ...")`. It used to be try/except KeyError with `from None`. Same exception type and message.
- `predict.py` constants: `EPOCH = datetime(2026, 1, 1)`, `FEET_PER_METER = 3.28084`, and new `MINUTES_PER_HOUR = 60`, `SECONDS_PER_HOUR = 3600.0`.
- `predict.py` helpers: `to_units(meters, units)` (unchanged) and new private `_hours_since_epoch(when)`, used by `height_at`.
- `series(station, start, hours, step_minutes=60)` now has the return annotation `list[tuple[datetime, float]]`. It builds a generator of timestamps and returns a list comprehension. Step count is still `int(hours * 60 / step_minutes) + 1` (truncating), now written with `MINUTES_PER_HOUR`.
- Validation is unchanged: `hours <= 0` or `step_minutes <= 0` raises ValueError("hours and step_minutes must be positive").
- Test coverage gap: no test calls `harmonics.speed` directly. `tests/` has no `test_harmonics*` file (grep on 02:27). Its behaviour is only exercised through `predict` and `stations.load`.
- Checks after the refactor: `make test` 14 tests OK (1 skipped), `make slow` 14 OK, `make check` 0 style problems. The CLI spot checks (`predict port-avery --hours 6`, `predict cape-mallow --at 2026-03-01T06:00` → `1.59 m`) looked the same. No CLI output was captured before the edit, so "unchanged" is a visual check only.
- Related: [[build/tests]], [[project/overview]].
