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
| Records owner | Business owner | Decides retention length, disposal and what counts as tax support |
| Finance reviewer | Finance support (under the owner) | Reads the ledger, match reports and flags; drafts dispute language. Cannot send, pay, change storage or retention settings |
| Technical operator | Technical support (under the owner) | Runs and maintains parsers, hasher and matcher; proposes changes; collects sanitized evidence. No retention-bypass rights by default |
| Internal auditor | To be decided (should not audit their own work) | Runs the internal audit (clause 9.2) and reports findings |
| Suppliers | Email and storage providers | Protect their services under their own terms; reviewed as suppliers |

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
| Backup and restore test | A | I | R | C |
| Log and hash review | A | C | R | C |
| Approve disputes or payout requests | A/R | C | I | I |
| Internal audit | A | I | C | R |
| Management review | A/R | I | C | C |
