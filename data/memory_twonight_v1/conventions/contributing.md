---
name: tidewick conventions
description: Contribution rules from CONTRIBUTING.md and enforced style rules.
sources: [sesn_example01]
---
- Stdlib only, Python 3.11 floor, in package and tests (ADR 0001). See [[decisions/python-and-dependencies]].
- One concern per change, with a test. Conventional commits: `feat(cli): ...`, `fix(predict): ...`, `docs: ...`.
- Run `make check` before sending (note the cwd gotcha in [[build/tests]]). check_style enforces: lines <= 100 chars, no `print()` in package outside cli.py, module docstring in every file under tidewick/.
- Station ids: lowercase kebab-case, equal to the constituents file name ([[conventions/station-ids]]).
- Releases: update CHANGELOG.md (newest first, `## x.y.z - YYYY-MM-DD`), set `__version__` in tidewick/__init__.py, tag `vX.Y.Z` ([[release/process]]).
- legacy_parser.py is frozen and will be deleted once the last 0.x data files are converted ([[decisions/legacy-parser]]).
- Station data is JSON files reviewed line by line, not SQLite (ADR 0002); revisit only if cross-station queries matter.
