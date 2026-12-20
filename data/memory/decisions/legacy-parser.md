---
name: Legacy 0.x format and legacy_parser.py
description: The 0.x text data format is retired; legacy_parser.py is slated for deletion.
sources: [00-maintainer-notes, sesn_example01, sesn_example10]
---
- The 0.x text data format is retired (2026-02-11).
- `legacy_parser.py` stays only until the two remaining 0.x files held by a downstream user are converted; then delete it.
- CONTRIBUTING: legacy_parser.py is frozen (sesn_example01); see [[conventions/contributing]].
- Nobody should add new callers of `legacy_parser.py`.
- sesn_example10 check: no 0.x text files in the repo, no callers of `parse_legacy`, no tests. Reviewer suggested deleting or re-documenting it, but the downstream-files condition above isn't visible in the repo. See [[project/review-and-next-steps]].
