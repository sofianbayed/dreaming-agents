---
name: Project constraints and decisions
description: Standing decisions for tidewick on Python version, dependencies, station ids, time handling.
sources: [00-maintainer-notes]
---
- Minimum Python is 3.11 until at least end of 2026 (decided 2026-01-14). Pattern matching (`match`) is fine; do not use 3.12+ features.
- No third-party dependencies, ever, including tests. Use `unittest` only, not pytest (decision record 0001, 2026-01-14).
- Station ids are lowercase kebab-case and double as file names. Underscores were requested and declined (2026-02-02).
- Times in station files are local standard time year-round. The library will NOT handle daylight saving (2026-02-20). A printed table showing daylight time will differ by an hour in summer; that is expected. If it confuses people, the fix is a README sentence, not code. (Done in session 04: README paragraph + `--at` help text; see [[investigations/cape-mallow-hour-off]].)
- See [[decisions/legacy-format]] and [[release/process]]; open items in [[decisions/open-questions]].
