---
name: Adding a station with make_fixtures.py
description: The project's tool for adding a station (tools/make_fixtures.py) and what it does and does not produce; verified end to end 2026-10-21 02:26 with hollins-inlet.
sources: [08-new-station (2026-10-21 02:26)]
---
- Command, run from the repo root: `python tools/make_fixtures.py <id> <mean_level_m> <utc_offset_hours> "<Name>"`.
  Verified: `python tools/make_fixtures.py hollins-inlet 1.80 -8 "Hollins Inlet"`, which printed `wrote data/constituents/hollins-inlet.json and updated data/stations.json`.
- It writes `data/constituents/<id>.json` (M2, S2, N2, K1, O1, M4) and replaces or appends the entry in `data/stations.json`. It uses the cwd's `data/`, so run it from the repo root.
- Amplitudes and phases are generated, not surveyed. They are seeded by the station id, so reruns give the same numbers. Predictions for generated stations are synthetic and must not be presented as real tides.
- The tool writes no `datum` field, so the station gets the `MSL` default (see [[stations/datum-field]]).
- `utc_offset_hours` is stored as a float (`-8` becomes `-8.0`). Harmless.
- Check the result with `python -m tidewick stations` and `python -m tidewick predict <id> --hours 6`. Both worked for hollins-inlet on 2026-10-21. The 6-hour table for hollins-inlet started at 02:00 with 1.62 m and peaked at 2.80 m at 08:00 (synthetic values).
- Then run `make check` (see [[build/tests]]). It passed with 14 tests, 1 skipped, and 0 style problems after the addition.
- Station ids must be lowercase kebab-case (see [[stations/station-ids]]). The loader rejects anything else.
- Current station list: [[project/overview]].
