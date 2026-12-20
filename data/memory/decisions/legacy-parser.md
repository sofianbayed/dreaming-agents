---
name: Legacy 0.x format and legacy_parser.py
description: The 0.x text data format is retired; legacy_parser.py is kept temporarily and must get no new callers, then be deleted.
sources: [00-maintainer-notes (undated), 10-todo-review (2026-10-21 02:28)]
---
- Check 10-todo-review (2026-10-21): in the 0.4.0 repo there are no 0.x text files and nothing calls `parse_legacy`; it has no tests. A reviewer suggested deleting it now, but the downstream user's two files are outside the repo, so deletion still needs maintainer confirmation. See [[project/review-and-next-steps]].
- Decision 2026-02-11: 0.x text data format is retired.
- `legacy_parser.py` stays only until the two remaining 0.x files held by a downstream user are converted; then delete it.
- Nobody should add callers of it.
