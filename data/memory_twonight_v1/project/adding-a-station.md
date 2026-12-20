---
name: Adding a station with the project tooling
description: Exact commands to add a tidewick station (hollins-inlet example), what the tool writes, and how to verify.
sources: [sesn_example08]
---
- Use the project tool, not hand-edited JSON. From the repo root (it uses relative `data/`):
  `python tools/make_fixtures.py hollins-inlet 1.80 -8 "Hollins Inlet"`
  Arg order: `<station-id> <mean_level_m> <utc_offset_hours> "<Name>"`. Output: `wrote data/constituents/hollins-inlet.json and updated data/stations.json`.
- Effects: writes `data/constituents/<id>.json` (M2,S2,N2,K1,O1,M4; amplitudes/phases random but seeded by the id, so reproducible; synthetic, not surveyed) and appends to `data/stations.json`. Re-running replaces an existing entry of the same id.
- Quirks of the generated entry: `utc_offset_hours` is written as a float (`-8.0`), no `datum` key (so `stations.load` defaults to "MSL"; port-avery has `"datum": "MLLW"`, cape-mallow has none). Add a datum by hand if one is needed.
- hollins-inlet was created this way (mean 1.8 m, offset -8). Hollins Inlet seeded constituents: M2 1.164 m/21.9°, S2 0.697/29.5, N2 0.072/12.8, K1 0.279/12.3, O1 0.24/235.5, M4 0.225/113.4.
- Verify: `python -m tidewick stations` prints ids one per line in file order (port-avery, cape-mallow, hollins-inlet); `python -m tidewick predict hollins-inlet --hours 6` prints 7 hourly rows `YYYY-MM-DDTHH:MM  X.XX m` starting at the current hour.
- Then `make check` (see [[build/tests]]) — passed 14 tests (1 skipped), 0 style problems after the station was added.
- Station id must be lowercase kebab-case ([[conventions/station-ids]]). Overview: [[project/tidewick-overview]].
