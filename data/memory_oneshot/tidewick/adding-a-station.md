---
name: Adding a station to tidewick
description: Exact commands to add a station with tools/make_fixtures.py, what it writes, and how to verify it.
sources: [08-new-station]
---
Worked example (session 08): add `hollins-inlet` ("Hollins Inlet", mean level 1.80 m, UTC-8).

1. Run from the repo root (the tool writes to relative `data/`):
   `python tools/make_fixtures.py hollins-inlet 1.80 -8 "Hollins Inlet"`
   -> prints `wrote data/constituents/hollins-inlet.json and updated data/stations.json`.
   Arg order: `<id> <mean_level_m> <utc_offset_hours> "<Name>"`; no flags. Ids must be lowercase kebab-case.
2. Verify:
   - `python -m tidewick stations` -> `port-avery`, `cape-mallow`, `hollins-inlet` (ids only, file order).
   - `python -m tidewick predict hollins-inlet --hours 6` -> hourly table, starts at the current local hour, prints N+1 rows (7 for `--hours 6`).
   - `make check` -> 14 tests OK (skipped=1), 0 style problems (no env var needed on 0.4.0+; see [[build/tests]]).
3. Deliver: remove `__pycache__`, `tar czf /mnt/session/outputs/tidewick.tar.gz -C /work tidewick`.

Behaviour/quirks of the tool:
- Constituents (M2,S2,N2,K1,O1,M4) are random but deterministic: `random.Random(station_id)`. Amplitudes are synthetic, not surveyed. For hollins-inlet: M2 1.164 m/21.9°, S2 0.697/29.5, N2 0.072/12.8, K1 0.279/12.3, O1 0.24/235.5, M4 0.225/113.4.
- stations.json entry is appended at the end; utc offset is stored as a float (`-8.0`, others are `-8`); mean level `1.8`. No `datum` key is written (defaults to MSL; see [[tidewick/datum-field]]); add it by hand if needed.
- Re-running for an existing id replaces its index entry (moved to end) and overwrites its constituents file.
- Docstring only says the usage line; `--help` also notes "Amplitudes are generated, not surveyed." `make fixtures` just prints help.

See also [[tidewick/overview]]. (Note: stations.json now lists three stations incl. hollins-inlet, which has no test; see [[investigations/project-review-next-steps]].)
