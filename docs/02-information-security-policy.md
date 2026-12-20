---
title: Information Security Policy (clause 5.2)
date: 2026-12-20
status: Draft (not yet approved by the owner)
owner: Lamont
---

# 02 Information security policy

> **Learning legend.** Clause 5.2 asks top management (here, the owner) to set a short policy: the security goals, a commitment to meet
> requirements and to keep improving, and how the policy is shared. Topic-specific policies (access control, backups, and so on) sit under it.

## Purpose

Protect the confidentiality, integrity and availability of the OptiPrim3 run ledger and its records, so pay can be checked accurately
and tax and audit support stays trustworthy for its full retention period.

## Policy statements (Draft)

1. **Confidentiality.** Ledger documents, settlements and pay data are confidential business records. They are shared only with roles that need them, never through public links, and never published. Public portfolio material uses synthetic data only.
2. **Integrity.** Originals are hashed on intake. The ledger is append-only: corrections are new entries, not silent overwrites. Stored files are checked against the manifest on a schedule.
3. **Availability.** Records, the manifest and the audit log have at least one tested backup copy, separate from the working copy.
4. **Least privilege.** Each person, tool or connector gets only the access needed for its role. Read-only access is the default for automation.
5a. **Ledger writer.** The finance assistant is the only writer to the production ledger (owner decision 2026-12-20, 11:46 AM ET). The matcher only suggests matches and never writes to the production ledger. This is a procedural rule; all assistants run as the same OS account, so it is enforced by documentation and review, not by the file system.
5. **Owner approval.** Changes to accounts, storage, sharing, connector permissions, retention settings, and any spend need the owner's explicit approval.
6. **Human decisions.** Automated steps flag problems; they do not decide pay, send disputes or split fuel costs. Finance reviews flags and the owner approves actions.
7. **Retention and disposal.** Records are kept for **7 years** (owner decision, 2026-12-20). Storage is local-only, and local storage has no retention lock, so keeping records for 7 years depends on backups, permissions and careful handling rather than a storage lock. Disposal after that is planned and approved, never automatic.
8. **Test data.** Test or sample documents are marked TEST and kept out of tax-support storage and pay matching.
9. **Incidents.** Suspected loss, exposure or tampering is recorded and handled under a written incident procedure (to be written, see POA&M).
10. **Continual improvement.** Risks, controls and this policy are reviewed at least yearly and after any incident or major change.

## Objectives

Measurable security objectives (clause 6.2) will be set in Phase 2. Draft candidates:

- 100% of stored originals pass the manifest hash check each quarter.
- A restore test is done and recorded at least twice a year.
- Access to ledger storage is reviewed at least twice a year, with results recorded.
- Zero real financial records in any public repository.

## Approval and review

| Field | Value |
|---|---|
| Approved by | Pending owner approval |
| Approval date | Pending |
| Next review | Yearly, or after a major change or incident |
| Communication | Kept in this repository; shared with support roles when approved |
