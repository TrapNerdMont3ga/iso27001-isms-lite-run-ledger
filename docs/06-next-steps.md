---
title: Next Steps and Owner Decisions (Phase 2)
date: 2026-12-20
status: Draft
owner: Lamont
---

# 06 Next steps

## Owner decisions needed

| # | Decision | Options | Blocks |
|---|---|---|---|
| D1 | **Ledger storage** | Local-only; private cloud drive; object storage with retention lock (governance first or compliance); or drive for working files plus locked object storage for tax records | Access control, encryption at rest, immutability, backup target, supplier and cloud controls (marked "Pending storage decision") |
| D2 | Retention length | 3 years or 7 years | Records protection, deletion, backup retention |
| D3 | Approve scope, policy, roles | Approve as drafted or edit | Clauses 4 and 5 moving from Draft |
| D4 | Risk acceptance criteria and residual risks | Confirm the draft criteria in doc 03 | Risk treatment sign-off |
| D5 | Email intake label/filter and any read-only connector | Yes / no / later | Intake automation controls |
| D6 | Internal auditor | Labeled self-audit, or review by a separate support role | Clause 9.2 |
| D7 | Target dates for POA&M items | Set dates | POA&M tracking |
| D8 | Publication | Whether and when to publish (after a final personal-details check) | Public repo |

## Recommended first hands-on evidence (Phase 2)

These can be done on the current local prototype with **synthetic copies**, so they do not depend on D1. Use synthetic files and sanitized output only.

1. **Access control check on the ledger store.** Record the permissions on the store folder, manifest, audit log and stored originals (expected: folder restricted to the owner, files owner-read/write only), list who or what can reach them, and compare with the roles in doc 04. Save sanitized output as `evidence/access-control/`. Covers Annex A 5.15, 5.18, 8.3; POA&M ISO-02.
2. **Backup and restore test.** Copy the store, manifest, audit log and ledger CSV to a second location, restore them into a clean folder, re-hash every restored file against the manifest, and record the result and time taken. Covers Annex A 8.13, 5.30; POA&M ISO-04.
3. **Log and integrity review.** Re-hash stored originals against the manifest, check the audit log is append-only and complete for each ingest, and write a short review note of anything odd. Covers Annex A 8.15, 8.16, 5.33; POA&M ISO-05.

After these, and once D1 is made: apply the storage-specific access, encryption and retention settings, repeat steps 1 to 3 against the chosen storage, then write the incident procedure and prepare the internal audit.
