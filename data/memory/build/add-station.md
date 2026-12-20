---
name: Adding a station with make_fixtures
description: Verified recipe for adding a station (hollins-inlet done 2026-10-21) with tools/make_fixtures.py, what it writes, and caveats.
sources: [08-new-station (2026-10-21 02:26)]
---
# Recipe (verified 2026-10-21, 08-new-station)
From the repo root (the tool writes into `./data`, so cwd matters):
```
python tools/make_fixtures.py hollins-inlet 1.80 -8 "Hollins Inlet"
# -> wrote data/constituents/hollins-inlet.json and updated data/stations.json
python -m tidewick stations                       # prints ids only, one per line, in file order
python -m tidewick predict hollins-inlet --hours 6
make check                                        # 14 tests OK (skipped=1), 0 style problems
```
Argument order is `<station-id> <mean_level_m> <utc_offset_hours> "<Name>"` (the docstring is accurate; `--help` prints it and `make fixtures` does the same).

# What it does
- Writes `data/constituents/<id>.json` with six constituents (M2, S2, N2, K1, O1, M4). Amplitudes/phases are generated with `random.Random(station_id)`, so output is reproducible per id and is synthetic, not surveyed.
- Appends `{"id","name","mean_level_m","utc_offset_hours"}` to `data/stations.json`; replaces any existing entry with the same id (re-running is idempotent for the index).
- The offset is parsed as float, so it is stored as `-8.0`. No `datum` key is written, so the station loads with datum `MSL` (see [[project/overview]]). Add `"datum"` by hand if needed.
- hollins-inlet result: M2 1.164 m / 21.9°, S2 0.697 / 29.5, N2 0.072 / 12.8, K1 0.279 / 12.3, O1 0.24 / 235.5, M4 0.225 / 113.4; mean level 1.8.
- Station id must be lowercase kebab-case ([[project/conventions]]); the tool itself does not validate it, `stations.load` does.
- Repo changes are uncommitted working-tree edits; repacked to /mnt/session/outputs/tidewick.tar.gz after removing `__pycache__`.

See [[build/tests]].
