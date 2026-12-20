---
name: Open questions
description: Undecided design questions as of 2026-10-21: CI publishing, unused utc_offset_hours, legacy_parser.py deletion (datum question was resolved by implementation).
sources: [00-maintainer-notes (undated), 05-datum-field (2026-10-21 02:23), 10-todo-review (2026-10-21 02:28)]
---
- Resolved (05-datum-field, 2026-10-21): station datum is now carried on Station and shown in `predict --at` output; see [[project/overview]]. Previously: undecided, maintainers leaned yes (undated chat).
- Publishing setup in CI: open, no owner (see [[release/process]]).
- Raised in 10-todo-review (2026-10-21): what `Station.utc_offset_hours` is for (unused; use or drop), and whether to delete `legacy_parser.py` now (see [[decisions/legacy-parser]]). Also pending: CLI error handling and stale data-dir docs, listed in [[project/overview]].
