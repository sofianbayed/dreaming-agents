---
name: predict --units option
description: How the --units m|ft option was implemented in tidewick predict (uncommitted working-tree change, 2026-10-21).
sources: [03-units-flag (2026-10-21 02:19)]
---
- `predict` accepts `--units {m,ft}` (argparse choices, default `m`); invalid values are rejected by argparse.
- `predict.py`: `FEET_PER_METER = 3.28084` and `to_units(meters, units)` (raises ValueError on unknown unit). Initially used `/0.3048`, switched to the spec's 3.28084 multiplier.
- `cli.py`: both the `--at` path and the series loop convert and print the unit label instead of hardcoded `m`.
- Tests: two in `tests/test_predict.py` (conversion, unknown unit), `test_predict_at_units_feet` in `tests/test_cli.py`.
- Pitfall: CLI test compares printed (2-decimal rounded) values, so ft vs m*3.28084 only matches to `places=1`, not 2.
- Example: `cape-mallow --at 2026-03-01T06:00` → 1.59 m / 5.21 ft.
- User asked for no commit; changes left in the working tree. CHANGELOG/README not updated. See [[project/tidewick-overview]], [[build/tests]].
