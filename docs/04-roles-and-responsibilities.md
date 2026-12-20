---
title: Information Security Roles and Responsibilities (clause 5.3)
date: 2026-12-20
status: Draft
owner: Lamont
---

# 04 Roles and responsibilities

> **Learning legend.** Clause 5.3 asks that responsibilities for information security are assigned and communicated. **Segregation of duties**
> means no single person can both make and hide a risky change. In a one-person business that is hard, so the usual compensating controls are
> append-only logs, owner approval steps, and periodic review.

Roles are named by function so no personal names appear.

| Role | Who | Responsibilities |
|---|---|---|
| ISMS owner / top management | Business owner | Approves scope, policy, risk acceptance, storage, spend, sharing and publication. Reviews the ISMS (management review). Owns all risks |
| Records owner | Business owner | Set the retention length (7 years, decided 2026-12-20); decides disposal and what counts as tax support |
| Finance reviewer and ledger custodian | Finance assistant (under the owner) | Maintains the production CSV run ledger as custodian; the owner remains the owner. The only writer to the production ledger (owner decision 2026-12-20, 11:46 AM ET). Reads match reports and flags; drafts dispute language. Cannot send, pay, change storage or retention settings |
| Matcher (technical operator's tooling) | Matcher tooling run by technical support | Only suggests matches and never writes to the production ledger (owner decision 2026-12-20, 11:46 AM ET). It writes a separate match report |
| Other AI assistants | Other assistants sharing the workspace | All assistants run as the same OS account, so they could technically write the ledger. Procedural rule: they must not write to the production ledger (ISO-15) |
| Technical operator | Technical support (under the owner) | Runs and maintains parsers, hasher and matcher; proposes changes; collects sanitized evidence. No retention-bypass rights by default |
| Internal auditor | To be decided (should not audit their own work) | Runs the internal audit (clause 9.2) and reports findings |
| Suppliers | Email and storage providers | Protect their services under their own terms; reviewed as suppliers |

## Production ledger writer rule (owner decision, 2026-12-20)

- The **finance assistant** is the **only** writer to the production ledger (owner decision 2026-12-20, 11:46 AM ET). The matcher only suggests matches and never writes.
- This is an **administrative/procedural control**: a documented rule plus review. It is **not** technically enforced, because every AI assistant runs as the same OS account.
- Folder 700 and file 600 permissions (verified 2026-12-20 11:41 AM ET) block other local accounts, not other assistants.
- Planned detective control: a hash and diff check of the ledger after each write, recorded in a change log and reviewed (ISO-17).

## Segregation-of-duties limits

- The owner holds final approval, so the owner cannot be fully separated from operations. Compensating controls: append-only audit log, manifest hashes, approval recorded before Tier 2 changes, periodic log review.
- The internal auditor must be independent of the work being audited. Options: a checklist-driven self-audit clearly labeled as such, or review by a separate support role. Owner to decide.

## RACI for key ISMS activities (R = does it, A = accountable, C = consulted, I = informed)

| Activity | Owner | Finance reviewer | Technical operator | Internal auditor |
|---|---|---|---|---|
| Approve policy and scope | A/R | I | C | I |
| Maintain risk register | A | C | R | I |
| Storage and backup-medium decisions | A/R | C | C | I |
| Access review | A | I | R | C |
| Maintain the production ledger | A | R (custodian, only allowed writer) | C (matcher suggests matches only, never writes) | I |
| Review ledger changes (change log) | A | R | C | C |
| Backup and restore test | A | C | R | C |
| Log and hash review | A | C | R | C |
| Approve disputes or payout requests | A/R | C | I | I |
| Internal audit | A | I | C | R |
| Management review | A/R | I | C | C |
