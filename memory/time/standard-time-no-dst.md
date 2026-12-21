---
name: Station times use local standard time (no DST handling)
description: Times in and out of tidewick are local standard time year-round; no DST code exists, by design. Civil-clock printed tables run one hour ahead for the whole DST period. README and --at help now say so (uncommitted in the 2026-10-21 working copy).
sources: [00-maintainer-notes (undated), 04-off-by-an-hour (2026-10-21 02:20), 01-orientation (2026-10-21 02:17)]
---
- Decided 2026-02-20: times in station files are local standard time year-round. The library will NOT add daylight-saving handling (ARCHITECTURE.md: "on purpose").
- `predict.py` `EPOCH = datetime(2026, 1, 1)` is "local standard time at every station"; `Station.utc_offset_hours` is loaded but unused by predict/cli (metadata only).
- Symptom (2026-10-21): a user's printed table ran an hour off for cape-mallow on 2026-03-08. Cause: tidewick highs 03:41 (2.74 m) and 16:03 (1.17 m) standard time; the same instants in America/Los_Angeles are 04:41 PDT and 17:03 PDT.
- The offset applies to the whole DST period (roughly March to November in US zones), not only the transition day. An earlier draft of the analysis said otherwise; that was wrong.
- Doc change made in the 2026-10-21 working copy (packaged to /mnt/session/outputs/tidewick.tar.gz; not confirmed merged): `cli.py` `--at` help says "local STANDARD time (no daylight-saving adjustment; see docs/ARCHITECTURE.md)"; README gained a paragraph saying all times are standard time and civil-clock tables run an hour ahead during DST.
- No prediction code was changed. config.py and Makefile were not touched (user instruction).
- See [[stations/cape-mallow]] for the station data.
- Orientation note (01-orientation, 2026-10-21 02:17 and 04-off-by-an-hour, 02:20): tidewick uses local standard time year-round; no DST code, by design.
