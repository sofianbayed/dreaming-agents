---
name: predict --units option
description: How the --units m|ft option was added to tidewick predict, and test pitfalls.
sources: [03-units-flag]
---
- Added `--units {m,ft}` (default `m`) to the `predict` subparser in `cli.py`; both `--at` and series output print the chosen unit label.
- `predict.py`: `FEET_PER_METER = 3.28084` and `to_units(meters, units)` (raises ValueError on unknown unit). Initially used `/0.3048`, switched to multiplying by 3.28084 to match the spec constant.
- Tests: `test_to_units_*` in test_predict.py; `test_predict_at_units_feet` in test_cli.py.
- Pitfall: CLI output is rounded to 2 dp, so comparing parsed ft to parsed m * 3.28084 fails at `places=2` (5.21 vs 5.2165); use `places=1`.
- Example: `predict cape-mallow --at 2026-03-01T06:00` -> 1.59 m / 5.21 ft.
- Not done: README/CHANGELOG not updated; nothing committed (user asked to leave tree changed).
- See [[project/tidewick-overview]], [[build/tests]].
