---
name: Retired 0.x text format and legacy_parser.py
description: The 0.x text data format is retired; legacy_parser.py is to be deleted after remaining files are converted.
sources: [00-maintainer-notes]
---
- The 0.x text data format was retired 2026-02-11.
- `legacy_parser.py` stays only until the two remaining 0.x files held by a downstream user are converted; then delete it.
- Do not add new callers of `legacy_parser.py`.
- Session 10 review: repo contains no 0.x files and nothing calls `parse_legacy`, but that doesn't mean it's deletable; the downstream files are outside the repo. See [[investigations/project-review-next-steps]].
- Related: [[decisions/project-constraints]].
