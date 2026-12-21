---
name: Cape Mallow station data
description: Cape Mallow station facts (mean level, offset, constituents) and its 2026-03-08 predicted highs, as of the 2026-10-21 session.
sources: [04-off-by-an-hour (2026-10-21 02:20)]
---
- Station id `cape-mallow`, name "Cape Mallow", mean_level_m 1.45, utc_offset_hours -8 (in `data/stations.json`).
- Constituents (`data/constituents/cape-mallow.json`): M2 0.92 m / 87.1°, S2 0.30 m / 118.9°, N2 0.19 m / 70.2°, K1 0.51 m / 221.5°, O1 0.33 m / 205°.
- Predicted highs on 2026-03-08 at 1-minute resolution, local standard time: 03:41 (2.743 m), 16:03 (1.174 m). Data and arithmetic checked and considered plausible; no data bug found.
- Reported user symptom (printed table an hour different on 2026-03-08) is explained by standard-time vs civil-clock; see [[time/standard-time-no-dst]].
