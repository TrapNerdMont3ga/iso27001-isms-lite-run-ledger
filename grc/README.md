---
title: GRC registers for the ISO 27001 ISMS-lite project
date: 2026-12-20
status: Draft
owner: Lamont
---

# grc/ registers

> **Learning legend.**
> - **Asset register**: what information and supporting items the business must protect, who owns each, and how sensitive it is.
> - **Risk register**: what could go wrong, how likely and how bad, and what will be done about it.
> - **Statement of Applicability (SoA)**: all 93 Annex A controls, whether each applies, why, and its implementation status.
> - **SOC 2 crosswalk**: shows how the same controls line up with the SOC 2 Trust Services Criteria, a common US audit framework. It is a mapping, not a SOC 2 report.
> - **POA&M**: the gaps and the plan to close them.

| File | Rows | Notes |
|---|---|---|
| asset-register.csv | 15 assets | Synthetic descriptions only. `custodian_role` shows who maintains each asset; the owner owns all assets |
| risk-register.csv | 17 risks | Scores are draft estimates for owner review. R-15 covers backups kept in the same folder and no offsite copy; R-16 assistant write access; R-17 workspace replacement (assumption) |
| statement-of-applicability.csv | 93 controls | Status values: Implemented, Partial, Planned, Not applicable. Storage column records the local-only decision of 2026-12-20 |
| soc2-crosswalk.csv | 44 criteria | Security, Availability, Confidentiality, Processing Integrity; Privacy not selected |
| poam.csv | 17 items | 12 Open, 3 Partial (ISO-02, ISO-04, ISO-05), 1 Approved, in progress (ISO-17), 1 Closed (ISO-16); target dates left for the owner. ISO-14 covers backup separation and offsite copy; ISO-15 covers assistant write access |

Multi-value cells use `;` as the separator. Annex A titles are paraphrased, not quoted from the standard.
Validate with `python3 tests/validate_registers.py`.
