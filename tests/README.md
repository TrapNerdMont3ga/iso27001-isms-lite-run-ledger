---
title: Register validation for the ISO 27001 ISMS-lite project
date: 2026-12-20
status: Draft
owner: Lamont
---

# tests/validate_registers.py

Run from the repository root:

```bash
python3 tests/validate_registers.py
```

Checks, and exits non-zero if any fail:

- Every CSV in `grc/` parses, and every row has the same number of fields as the header.
- `statement-of-applicability.csv` has exactly 93 rows: A.5.1 to A.5.37, A.6.1 to A.6.8, A.7.1 to A.7.14, A.8.1 to A.8.34, no duplicates.
- SoA `applicable` is Y or N; `implementation_status` is Implemented, Partial, Planned or Not applicable; N rows are Not applicable and Y rows are not.
- Risk register scores equal likelihood x impact, levels match the bands in doc 03, and there are 8 to 15 risks.
- Annex A IDs referenced from the risk register, SOC 2 crosswalk and POA&M exist in the SoA; POA&M IDs referenced from the SoA exist.
- Leak scan: no email addresses, IPv4 addresses, 12-digit numbers (account IDs), ARNs, or known personal or host identifiers in tracked text files.
