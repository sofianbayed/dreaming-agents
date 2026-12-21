---
name: Retired 0.x text data format and legacy_parser.py
description: The 0.x text data format is retired; legacy_parser.py is kept only until two remaining 0.x files are converted, then deleted. Nobody should add callers.
sources: [00-maintainer-notes (undated), 10-todo-review (2026-10-21 02:28), 01-orientation (2026-10-21 02:17)]
---
- Decided 2026-02-11: the 0.x text data format is retired.
- legacy_parser.py stays only until the two remaining 0.x files held by a downstream user are converted; then it is deleted.
- Do not add new callers of legacy_parser.py.
- Format: `station <id>` line, then `NAME AMPLITUDE PHASE` lines; `#` comments and blank lines are skipped. `parse_legacy(text)` returns the JSON shape that `stations.py` expects.
- Introduced in 0.2.0 (2025-12-02) as conversion-only, when JSON station data replaced the 0.x text format (CHANGELOG).
- Repo state (2026-10-21 02:28): the repo has no 0.x `.txt` data files, and nothing in the repo calls `parse_legacy` except its own module; the only references are the docstring, CONTRIBUTING.md, ARCHITECTURE.md and CHANGELOG. The two downstream files above are outside the repo, so their status is unverified. A review suggested deleting the module now; that is not decided, since the maintainer note's condition (two files still to convert) is not confirmed as met.
- Test gap: `legacy_parser.py` has no tests.
