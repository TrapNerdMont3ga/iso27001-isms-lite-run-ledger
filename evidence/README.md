---
title: Evidence folder
date: 2026-12-21
status: Draft
owner: Lamont
---

# Evidence

Hands-on evidence goes here, sanitized before commit: no real financial data, load numbers, names,
email addresses, hostnames, usernames, IP addresses or account IDs.

| Folder / file | Contents |
|---|---|
| [access-control/](access-control/) | ISO-02 practice-run output and redacted screenshot; production ledger permission check (2026-12-20, ISO-16) |
| [backup-restore/](backup-restore/) | ISO-04 practice-run restore test |
| [log-review/](log-review/) | ISO-05 practice-run integrity check, audit log, tamper demo, review note, redacted screenshots |
| [access-control/2026-12-21-iso-02-real-ledger-access-summary.md](access-control/2026-12-21-iso-02-real-ledger-access-summary.md) | ISO-02 real-ledger access check, sanitized summary |
| [backup-restore/2026-12-21-iso-04-real-ledger-restore-summary.md](backup-restore/2026-12-21-iso-04-real-ledger-restore-summary.md) | ISO-04 real-ledger restore test, sanitized summary |
| [log-review/2026-12-21-iso-05-real-ledger-integrity-summary.md](log-review/2026-12-21-iso-05-real-ledger-integrity-summary.md) | ISO-05 real-ledger integrity baseline, sanitized summary |
| [log-review/2026-12-21-iso-05-real-ledger-review-note.md](log-review/2026-12-21-iso-05-real-ledger-review-note.md) | ISO-05 real-ledger review note |
| [review-2026-12-21.md](review-2026-12-21.md) | Review of the practice-run evidence against ISO-02, ISO-04 and ISO-05 |

The practice run used synthetic copies only, following [../docs/07-hands-on-evidence-runbook.md](../docs/07-hands-on-evidence-runbook.md).

Redaction note: in the 2026-12-20 permission evidence, the shared assistant account name is replaced with the generic label "assistant-account"; history was rewritten so earlier commits do not contain it either.

The real-ledger checks (2026-12-21) were read-only. Only sanitized summaries are committed; raw outputs stay in an internal folder that is never committed.
