---
name: Time handling (no DST)
description: Station file times are local standard time year-round; the library will not handle daylight saving. Includes the cape-mallow 2026-03-08 case study.
sources: [00-maintainer-notes, sesn_example04]
---
- Times in station files are local standard time all year (decided 2026-02-20).
- No daylight-saving handling will be added to the library.
- A printed table showing daylight time will differ by an hour in summer; this is expected, not a bug.
- If it keeps confusing users, the agreed fix is a sentence in the README, not code.
- Code side: predict.py `EPOCH = datetime(2026,1,1)` is naive local standard time; docs/ARCHITECTURE.md says "no daylight-saving adjustment anywhere in the code, on purpose". `Station.utc_offset_hours` (-8 for both stations) is loaded but never used.
- Docs fix applied (sesn_example04): README paragraph on standard time + clearer `--at` help text in cli.py ("station's local STANDARD time (no daylight-saving adjustment; see docs/ARCHITECTURE.md)") — the "sentence in the README" fix.

## Case study: cape-mallow an hour off on 2026-03-08 (sesn_example04)
- Report: predicted high tide for cape-mallow on 2026-03-08 is ~1h earlier than the user's printed table.
- Finding: not a bug. 2026-03-08 is the 2nd Sunday of March 2026 (US spring-forward). tidewick outputs local standard time; printed tables follow the civil clock.
- Predicted highs (1-min series, standard time): 03:41 (2.743 m) and 16:03 (1.174 m). Converted via America/Los_Angeles (utc_offset -8): 04:41 PDT and 17:03 PDT, i.e. tidewick is exactly 1h earlier than a DST-following table.
- Data (cape-mallow.json, stations.json) and loader showed no sign/phase/unit problems; tests pass.
- No change to predict.py, data, config.py or Makefile. Adding DST would contradict the documented decision.
- Test workaround: [[build/tests]].
- Related: [[conventions/station-ids]]
