---
name: Cape Mallow "an hour off" investigation
description: Why a printed tide table can differ from tidewick by one hour around/after US DST start (2026-03-08); conclusion is not a bug.
sources: [04-off-by-an-hour]
---
- Report: predicted high tide for cape-mallow on 2026-03-08 is ~1 hour earlier than the user's printed table.
- Conclusion: **not a code or data bug.** Tidewick works in local *standard* time all year (`predict.EPOCH = datetime(2026,1,1)`, ARCHITECTURE.md: "no daylight-saving adjustment anywhere in the code, on purpose"). 2026-03-08 is the second Sunday of March, i.e. US spring-forward day. See [[decisions/project-constraints]] (decided 2026-02-20: fix is docs, not code).
- `Station.utc_offset_hours` (cape-mallow and port-avery both -8) is loaded by `stations.py` but never used by `predict.py`/`cli.py`; it is metadata only.
- Verified numbers (1-minute series from `predict.series`): cape-mallow highs on 2026-03-08 at 03:41 (2.743 m) and 16:03 (1.174 m) standard time. Via `zoneinfo` America/Los_Angeles these are 04:41 PDT and 17:03 PDT. So a civil-clock table reads one hour later than tidewick.
- Data checked (cape-mallow.json constituents M2/S2/N2/K1/O1, stations.json): nothing wrong.
- Changes made (docs only; predict/harmonics/stations/data/config.py/Makefile untouched): `--at` help text in `cli.py` now says "station's local STANDARD time (no daylight-saving adjustment; see docs/ARCHITECTURE.md)"; README got a paragraph saying all times are standard time and a civil-clock table runs an hour ahead during DST.
- Note: `harmonics.speed` / `height_at` also treats naive `datetime` inputs; `cli` series start uses `datetime.now()` (machine local clock, not station standard time) — a possible related confusion, not addressed.
- Env gotcha reconfirmed: bare `make check` fails (7 errors, 11 tests) on cwd/data dir; see [[build/tests]]. Verified identical on untouched tarball. Use `python3 -m unittest discover -s tests -t .` from repo root; 11 tests OK (1 skipped), 0 style problems.
