---
title: Context of the Organization, Interested Parties and ISMS Scope (clauses 4.1 to 4.3)
date: 2026-12-20
status: Draft
owner: Lamont
---

# 01 Context, interested parties and scope

> **Learning legend.** Clause 4 asks: *what world does this organization operate in, who cares about its information, and what exactly
> does the ISMS cover?* 4.1 looks at internal and external issues, 4.2 lists interested parties and what they need, and 4.3 draws the
> scope boundary. A clear scope keeps later audits honest: you are judged only on what is inside it.

## 4.1 The organization and its context

**Organization.** A single-owner trucking business (OptiPrim3). The owner drives, runs the business and approves every outside action.
Finance review and technical work are done with support (people and tools) under the owner's direction.

**In-scope system.** The run ledger. After each run the owner emails a packet of source documents: a terminal gate ticket, the billed
bill of lading or proof of delivery, and the fuel receipt. Each week the carrier sends a settlement statement as a PDF. The ledger:

1. takes in those documents (intake is by email; automated intake is designed, not built),
2. hashes each original with SHA-256 and stores it with a manifest entry and an append-only audit log entry,
3. parses the documents and builds **one ledger row per run** in a CSV ledger,
4. matches each run to exactly one line on the weekly settlement, by load number, and writes a separate match report with flags,
5. leaves every decision (disputes, payout requests, fuel allocation) to finance review and owner approval.

The ledger never decides pay, files a dispute or sends mail.

**Internal issues**

| Issue | Effect on information security |
|---|---|
| One-person business; the owner also drives long hours | Little time for security tasks; controls must be simple and scheduled. Segregation of duties is limited (see doc 04) |
| Business records double as tax evidence | Records must stay intact and readable for the 7-year retention period (owner decision 2026-12-20) |
| Ledger is a Phase 0 local prototype | Most controls are designed, not yet operating |
| Storage is local-only (owner decision 2026-12-20; no cloud drive, no S3) | Access relies on local user accounts and file permissions; there is no retention lock, and backups and any offsite copy must be arranged locally (risk R-15) |
| Ledger location (correction 2026-12-20) | The production CSV ledger, its backups and the matcher/intake tooling are on a shared, persistent Linux workspace used by the owner's AI assistants (local, not cloud storage). It is not on the owner's Mac or in the lab VM. The owner owns the ledger; the finance assistant maintains it as custodian |
| Backups sit in the same folder as the ledger | A folder-level loss takes the ledger and its backups together (R-15) |
| Several AI assistants share the workspace | Which assistants can write to the ledger is an unverified assumption (R-16) |
| Workspace maintenance | Whether a workspace replacement could remove the ledger folder is an unverified assumption (R-17) |
| Free Tier / no-spend rule | Prefer built-in and open-source controls; any paid storage needs owner approval |

**External issues**

| Issue | Effect on information security |
|---|---|
| Tax and fuel-tax record-keeping expectations (retention commonly at least 3 years; 7 years is the conservative end) | Retention and protection of records (Annex A 5.31, 5.33) |
| Dependence on the cloud email provider (storage is local-only) | Supplier and cloud-service controls (5.19 to 5.23) for email |
| Phishing and account takeover aimed at small businesses | Email account security, MFA, awareness |
| Carrier disputes over pay | Integrity of records and evidence collection (5.28) matter |
| Portfolio publication | Public material must use synthetic data only |

## 4.2 Interested parties and their needs

| Interested party | Needs and expectations relevant to information security |
|---|---|
| Business owner | Accurate pay records, records safe for years, low cost, control over every outside action |
| Finance reviewer (support role) | Read access to ledger and match reports; clear flags; no ability to send or change locks |
| Technical support (support role) | Ability to run and maintain parsers with least privilege; no retention-bypass rights by default |
| Carrier / settlement sender | Receives only approved, accurate dispute or document requests (sent only by the owner) |
| Terminals and document-capture app | Source of documents; their systems are outside the boundary |
| Tax authority and fuel-tax (IFTA) auditors | Complete, unaltered records kept for the retention period |
| Email provider (supplier) | Account security depends partly on their controls and terms |
| Customers / shippers | Business data on bills of lading handled confidentially |
| Portfolio reviewers and hiring managers | Honest claims; no real business or personal data published |

## 4.3 Scope of the ISMS

The scope statement, the System Boundary block, and what is in and out of scope are in the [README](../README.md#isms-scope-statement-draft-for-owner-approval).
The scope is **Draft** until the owner approves it. Interfaces that are designed but not enabled (email intake label, connectors)
are inside the scope as planned components, and their controls are marked Planned.
