---
name: running tidewick commands
description: Verified CLI and tool commands, run from the repo root on Python 3.11.17 (2026-10-21). Test commands are in build/tests.md.
sources: [01-orientation (2026-10-21 02:17), 08-new-station (2026-10-21 02:26)]
---
Run from the repo root (the data dir resolves from the package location since 02:25, not cwd; see [[config/data-directory]]):
- `python -m tidewick stations` prints `port-avery`, `cape-mallow` and `hollins-inlet` (Previously (2026-10-21 02:17): only the first two).
- `python -m tidewick predict hollins-inlet --hours 6` works (generated, synthetic constituents; see [[stations/adding-a-station]]).
- `python -m tidewick predict cape-mallow --at 2026-03-01T06:00` prints `Cape Mallow  2026-03-01T06:00  1.59 m`.
- `python -m tidewick predict port-avery --hours 6 --step-minutes 120` works.
- Series output (no `--at`) starts at `datetime.now()` floored to the hour, so it changes between runs.
- `python tools/check_style.py` prints `0 style problems` (passes as shipped).
- `python tools/make_fixtures.py --help` prints usage. A real run is `<id> <mean_level_m> <utc_offset_hours> "<Name>"`. It writes `data/constituents/<id>.json` and updates `data/stations.json` using generated, not surveyed, amplitudes. It writes into the cwd's `data/`. Full procedure: [[stations/adding-a-station]].
- Tests and `make check`: see [[build/tests]].
