---
name: Open questions
description: Undecided items in tidewick.
sources: [00-maintainer-notes, sesn_example05, sesn_example07, sesn_example10]
---
- ~~Should predictions carry the station's datum in their output?~~ Implemented for `predict --at` in sesn_example05 (see [[project/datum-field]]); series output still doesn't show it. Datum is only a label — heights are not converted between datums.
- docs/ARCHITECTURE.md still says the data dir defaults to `./data` relative to the working directory; stale since the config fix (noted at the 0.4.0 release, [[release/process]]). Needs a `docs:` change.
- Proposed (not decided) in sesn_example10: friendly CLI errors, config tests, fix stale data-dir docs in README/ARCHITECTURE, decide fate of `utc_offset_hours`; see [[project/review-and-next-steps]].
- CI publishing setup: open, no owner (see [[release/process]]).
