---
name: No third-party dependencies (decision record 0001)
description: Tidewick allows no third-party dependencies at all, including in tests; tests use unittest only, not pytest. Decision date conflicts between sources (2026-01-14 vs 2025-11).
sources: [00-maintainer-notes (undated), 01-orientation (2026-10-21 02:17)]
---
- Decision 2026-01-14 (decision record 0001): no third-party dependencies, ever, including in tests.
- CONFLICT: [00-maintainer-notes, undated] says record 0001 was decided 2026-01-14; [01-orientation, 2026-10-21] says ADR 0001 (stdlib only) dates from 2025-11.
- pytest was proposed and rejected; use `unittest` only.
- See also [[decisions/python-version]].
