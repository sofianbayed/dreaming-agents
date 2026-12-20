---
name: Time handling (no DST)
description: Station file times are local standard time year-round; the library will not add daylight-saving handling. Includes the cape-mallow 2026-03-08 "an hour off" case study (DST vs standard time, not a bug).
sources: [00-maintainer-notes (undated), 04-off-by-an-hour (2026-10-21 02:20)]
---
# Policy
- Decision 2026-02-20: times in station files are local standard time all year.
- No DST handling will be added to the library.
- A printed table showing daylight time will differ by an hour in summer; this is expected, not a bug.
- If it keeps confusing people, the fix is a sentence in the README, not code.
- Confirmed 2026-10-21: code has no tz logic (`utc_offset_hours` is unused metadata); ARCHITECTURE.md documents it. A cape-mallow 2026-03-08 "hour early" report was this DST effect; README and `--at` help were updated to say "standard time".

# Case study — cape-mallow "an hour off" on 2026-03-08 (04-off-by-an-hour, 2026-10-21)
- Report: cape-mallow high tide on 2026-03-08 ~1h earlier than user's printed table.
- 2026-03-08 is a Sunday, US spring-forward day. Highs from a 1-minute series: 03:41 (2.74 m) and 16:03 (1.17 m) standard time. Via America/Los_Angeles (matches utc_offset -8) = 04:41 / 17:03 PDT. So a civil-clock table runs 1h later than tidewick whenever DST is in effect. (That the user's table follows civil time was inferred, not confirmed.)
- Code facts: `predict.py` `EPOCH = datetime(2026,1,1)` naive, standard time; `Station.utc_offset_hours` is loaded from stations.json (-8 for both stations) but never used by predict/cli. No tz math anywhere. ARCHITECTURE.md says no DST "on purpose". Harmonic data/loader showed no sign/phase problems.
- Changes made (docs only, in working copy and `/mnt/session/outputs/tidewick.tar.gz`; no commit/CHANGELOG): `--at` help in `cli.py` now says "station's local STANDARD time (no daylight-saving adjustment; see docs/ARCHITECTURE.md)"; README paragraph says the same. This follows the maintainer's "fix is a sentence in the README" guidance.
- Not done: converting to civil time via `utc_offset_hours` + zoneinfo (would contradict the decision; needs an ADR).
- Peak-finding recipe: `predict.series(station, datetime(2026,3,8), hours=24, step_minutes=1)` and take local maxima (run from repo root or set `TIDEWICK_DATA_DIR`).
- Test status in that session: see [[build/tests]] (`make check` failed on cwd issue; 11 tests pass from root, style clean).
