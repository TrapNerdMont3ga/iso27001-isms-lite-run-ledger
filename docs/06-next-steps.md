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
| D2 | Retention length | 3 years or 7 years | **Decided 2026-12-20: 7 years** |
| D3 | Approve scope, policy, roles | Approve as drafted or edit | Open |
| D4 | Risk acceptance criteria and residual risks | Confirm the draft criteria in doc 03, including R-15, R-16 and R-17 | Open |
| D5 | Email intake label/filter and any read-only connector | Yes / no / later | Open |
| D6 | Internal auditor | Labeled self-audit, or review by a separate support role | Open |
| D7 | Target dates for POA&M items | Set dates | Open |
| D8 | Publication | Whether and when to publish (after a final personal-details check) | Open |
| D9 | Hands-on evidence | Owner runs the checks, or support prepares them | **Decided 2026-12-20: owner runs the three checks from the runbook, on synthetic copies** |
| D10 | Which machine holds the local store | Owner's Mac, or the Ubuntu VM in UTM | **Resolved 2026-12-20: neither.** The production ledger, its backups and the tooling are on a shared, persistent Linux workspace used by the owner's AI assistants (local, not cloud storage) |
| D11 | Backup location and medium outside the ledger folder and the shared workspace | Reuse an existing external drive, buy one (needs spend approval), or accept the risk | **Deferred by owner 2026-12-20: decide later.** R-15 and ISO-14 stay Open |
| D12 | Which AI assistants may write to the production ledger | Confirm the custodian (finance assistant) and any others | **Decided 2026-12-20, 11:46 AM ET: the finance assistant is the only writer.** The matcher only suggests matches and never writes. Procedural rule, no technical enforcement (ISO-15, ISO-17) |
| D13 | Tightening production ledger permissions | Approve a change, or accept and record | **Approved and done:** verified 2026-12-20 11:41 AM ET, folder 700, ledger and backups 600 (ISO-16 Closed) |
| D14 | Workspace replacement during maintenance | Confirm what a replacement keeps | **Open.** Assumption, R-17 |

## Hands-on evidence (Phase 2)

**Update 2026-12-21:** the owner completed all 30 steps in the VM on synthetic data. ISO-02, ISO-04 and ISO-05 are Partial: the procedures are validated, and the same checks on the real ledger remain open. See [../evidence/review-2026-12-21.md](../evidence/review-2026-12-21.md).

The owner runs these three checks from [07-hands-on-evidence-runbook.md](07-hands-on-evidence-runbook.md), as a **VM practice run on synthetic copies only**, never real financial data. The production ledger is on the shared assistant workspace, not in the VM.

1. **ISO-02 access-permission check** on the ledger store: record folder and file permissions, list who can reach them, compare with the roles in doc 04. Evidence: `evidence/access-control/`. Annex A 5.15, 5.16, 5.18, 8.2, 8.3.
2. **ISO-04 backup and restore test**: back up the store with `tar`, restore into a clean folder, re-hash every restored file against the manifest, record the result. Evidence: `evidence/backup-restore/`. Annex A 8.13, 5.30.
3. **ISO-05 file-integrity and log review**: re-hash stored originals against the manifest, check the audit log is complete and append-only, write a short review note. Evidence: `evidence/log-review/`. Annex A 8.15, 8.16, 5.33, 5.28.

Because storage is local-only, a passed restore test shows the backup can be restored, but it does **not** close the offsite-copy and retention gap (R-15, ISO-14).

After the checks: decide the backup location and medium (D11), write the incident procedure, then prepare the internal audit.
