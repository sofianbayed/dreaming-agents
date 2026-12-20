---
name: Python version and dependency policy
description: Minimum Python version and the no-third-party-dependencies rule (decision record 0001).
sources: [00-maintainer-notes]
---
- Minimum Python is 3.11, to stay until at least end of 2026 (decided 2026-01-14).
- Pattern matching (`match`) is fine to use. Do not use anything from 3.12+ yet.
- No third-party dependencies, ever, including in tests (decision record 0001). pytest was explicitly rejected: use `unittest` only.
- Related: [[release/process]]
