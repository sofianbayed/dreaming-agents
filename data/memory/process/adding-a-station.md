---
name: Adding a station (hollins-inlet worked example)
description: Verified command to add a station with tools/make_fixtures.py, what it writes, quirks, and how to confirm it.
sources: [08-new-station (2026-10-21 02:26)]
---
# Adding a station with the project tooling

Verified 2026-10-21 (08-new-station), run from repo root `/work/tidewick`:

```
python tools/make_fixtures.py hollins-inlet 1.80 -8 "Hollins Inlet"
# -> wrote data/constituents/hollins-inlet.json and updated data/stations.json
python -m tidewick stations                      # lists port-avery, cape-mallow, hollins-inlet
python -m tidewick predict hollins-inlet --hours 6   # prints hourly "ISO time  height m" rows (7 rows)
make check                                       # 14 tests OK (1 skipped), 0 style problems
```

Argument order is `<station-id> <mean_level_m> <utc_offset_hours> "<Name>"` (exactly 4 args; `--help` prints usage).
The docstring order is correct (an earlier agent remark that it differed was wrong).

## What the tool does / quirks
- Constituents M2,S2,N2,K1,O1,M4 are **generated** with `random.Random(station_id)`: reproducible per id, synthetic, not surveyed.
  hollins-inlet: M2 1.164 m/21.9°, S2 0.697/29.5, N2 0.072/12.8, K1 0.279/12.3, O1 0.24/235.5, M4 0.225/113.4.
- Re-running for an existing id replaces its entry (the index entry is filtered out, then appended at the end).
- Index entry gets `utc_offset_hours` as a float (`-8.0`), and **no `datum`** key, so it loads as datum `MSL`
  (port-avery has `"datum": "MLLW"`; cape-mallow has none either). Add datum by hand only if wanted.
- It modifies `data/` in place; it must run from the repo root (uses relative `data/` path, ignores `TIDEWICK_DATA_DIR`).
- `Station` loader (`tidewick/stations.py`) validates id as kebab-case and that the constituents file's `station` field matches.

Related: [[project/conventions]], [[decisions/station-ids]], [[build/tests]].
