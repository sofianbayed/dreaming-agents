---
name: Legacy 0.x format and legacy_parser.py
description: The 0.x text format is retired; legacy_parser.py is kept temporarily and must get no new callers.
sources: [00-maintainer-notes (undated), 10-todo-review (2026-10-21 02:28)]
---
- 2026-02-11: The 0.x text data format is retired.
- `legacy_parser.py` stays only until the two remaining 0.x files held by a downstream user are converted; then delete it.
- Nobody should add callers of it.
- 10-todo-review (2026-10-21 02:28): in the repo there are no 0.x text files and nothing calls `parse_legacy` (also untested). The two remaining files are held downstream per the maintainer notes, so deletion is a maintainer call; the review only suggested it. The docs (CONTRIBUTING, ARCHITECTURE) still say "frozen".
