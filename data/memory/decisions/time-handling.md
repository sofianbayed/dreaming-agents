---
name: Time handling (no DST)
description: Station file times are local standard time year-round; no DST in the library. The "cape-mallow looks an hour off" report was investigated 2026-10-21 and is expected behaviour; the fix was README and --help wording only.
sources: [00-maintainer-notes (undated), 04-off-by-an-hour (2026-10-21 02:20)]
---
- 2026-02-20: Times in station files are local standard time year-round. The library will not add DST handling.
- A printed table showing daylight time will differ by an hour in summer; this is expected, not a bug.
- If it keeps confusing people, the fix is a README sentence, not code.

# Investigation: cape-mallow 2026-03-08 "an hour early" (2026-10-21)
- Verdict: not a code or data bug. 2026-03-08 is a Sunday, the US spring-forward day (second Sunday of March 2026).
- `predict.py` uses EPOCH 2026-01-01T00:00 as local standard time, with no tz math. `Station.utc_offset_hours` (-8 for both stations) is loaded in `stations.py` but never used by predict or cli.
- Computed highs for cape-mallow on 2026-03-08 (1-minute series, `TIDEWICK_DATA_DIR=$(pwd)/data`): 03:41 (2.743 m) and 16:03 (1.174 m) standard time. Through America/Los_Angeles these are 04:41 and 17:03 PDT, so a civil-clock table reads 1 h later than tidewick. This matches the report.
- The mismatch applies to every day while DST is in effect (from 2026-03-08 onward until the autumn change), not only the transition day. Before 03-08 standard and civil time agree.
- Changes made (docs/UX only; the predict math, config.py, Makefile and data were left alone): `cli.py` `--at` help now says "station's local STANDARD time (no daylight-saving adjustment; see docs/ARCHITECTURE.md)", and README has a paragraph saying all times are standard time and that civil-clock tables run an hour ahead during DST. This is the README-sentence fix the maintainers anticipated. The tarball was repacked to /mnt/session/outputs/tidewick.tar.gz; it is not a commit.
- Possible future option, not decided: a `--civil`/tz conversion using `utc_offset_hours` would contradict the documented decision, so it needs maintainer approval.

See [[project/overview]], [[decisions/open-questions]].
