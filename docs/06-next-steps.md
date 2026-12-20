---
title: Next Steps and Owner Decisions (Phase 2)
date: 2026-12-20
status: Draft
owner: Lamont
---

# 06 Next steps

## Owner decisions

| # | Decision | Options | Status |
|---|---|---|---|
| D1 | **Ledger storage** | Local-only; private cloud drive; object storage with retention lock; or a mix | **Decided 2026-12-20: local-only for now. No cloud drive, no S3** |
| D2 | Retention length | 3 years or 7 years | **Open.** The 2026-12-20 answer settled storage only |
| D3 | Approve scope, policy, roles | Approve as drafted or edit | Open |
| D4 | Risk acceptance criteria and residual risks | Confirm the draft criteria in doc 03, including new risk R-15 | Open |
| D5 | Email intake label/filter and any read-only connector | Yes / no / later | Open |
| D6 | Internal auditor | Labeled self-audit, or review by a separate support role | Open |
| D7 | Target dates for POA&M items | Set dates | Open |
| D8 | Publication | Whether and when to publish (after a final personal-details check) | Open |
| D9 | Hands-on evidence | Owner runs the checks, or support prepares them | **Decided 2026-12-20: owner runs the three checks from the runbook, on synthetic copies** |
| D10 | Which machine holds the local store | Owner's Mac, or the Ubuntu VM in UTM | **Open.** The runbook assumes the VM for the checks; see the assumption note in doc 07 |
| D11 | Offline backup medium for local-only storage | Reuse an existing external drive, buy one (needs spend approval), or accept the risk | **Open.** POA&M ISO-14 |

## Hands-on evidence (Phase 2)

The owner runs these three checks from [07-hands-on-evidence-runbook.md](07-hands-on-evidence-runbook.md), using **synthetic copies only**, never real financial data.

1. **ISO-02 access-permission check** on the ledger store: record folder and file permissions, list who can reach them, compare with the roles in doc 04. Evidence: `evidence/access-control/`. Annex A 5.15, 5.16, 5.18, 8.2, 8.3.
2. **ISO-04 backup and restore test**: back up the store with `tar`, restore into a clean folder, re-hash every restored file against the manifest, record the result. Evidence: `evidence/backup-restore/`. Annex A 8.13, 5.30.
3. **ISO-05 file-integrity and log review**: re-hash stored originals against the manifest, check the audit log is complete and append-only, write a short review note. Evidence: `evidence/log-review/`. Annex A 8.15, 8.16, 5.33, 5.28.

Because storage is local-only, a passed restore test shows the backup can be restored, but it does **not** close the offsite-copy and retention gap (R-15, ISO-14).

After the checks: decide the offline backup medium (D11) and retention length (D2), write the incident procedure, then prepare the internal audit.
