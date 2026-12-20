---
name: Open questions
description: Undecided design questions for tidewick.
sources: [00-maintainer-notes]
---
- ~~Should predictions carry the station's datum in their output?~~ Implemented in session 05 for `predict --at` only (see [[tidewick/datum-field]]); the series output (no `--at`) still doesn't show it.
- Open (session 10): what `Station.utc_offset_hours` is for (currently unused); whether CLI errors should be friendly messages instead of tracebacks. See [[investigations/project-review-next-steps]].
- Publishing setup has no owner (see [[release/process]]).
