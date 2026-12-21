---
name: predict --units option
description: The predict command accepts --units m (default) or ft; conversion lives in predict.to_units. Added 2026-10-21.
sources: [03-units-flag (2026-10-21 02:19)]
---
- `python -m tidewick predict <station> --units {m,ft}`; default `m`. Implemented via argparse `choices`, so other values
  such as `km` are rejected with an argparse error.
- Conversion: `predict.to_units(meters, units)` in `tidewick/predict.py`. Uses `FEET_PER_METER = 3.28084`
  (metres times 3.28084). Raises ValueError for unknown units.
- Both output paths use it: the `--at` single reading and the time-series loop. The printed unit label follows the chosen unit.
- Output examples (2026-03-01T06:00, cape-mallow): `1.59 m` and `5.21 ft`.
- Tests: `test_to_units_converts_meters_to_feet`, `test_to_units_rejects_unknown_unit` (tests/test_predict.py);
  `test_predict_at_units_feet` (tests/test_cli.py). The CLI test compares the m and ft output to one decimal place.
- Gotcha: printed heights are rounded to 2 decimals, so comparing printed ft against printed m times 3.28084 fails at
  2 decimal places (off by ~0.0065). Compare against raw `predict.height_at` values, or use a looser tolerance.
- The series path (no `--at`) is not covered by a unit test; it uses the current clock for its start time.
- Commands and environment: see [[build/tests]].
