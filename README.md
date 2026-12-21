# ISO/IEC 27001:2022 ISMS-lite: OptiPrim3 Run Ledger

**Status:** Draft (Phase 2: hands-on practice-run evidence reviewed, 2026-12-21). Nothing here has been audited or certified.
**Owner:** Lamont
**Brand:** Prim3Secured
**Cost:** $0. Documents and CSV registers only. No sign-ups, no cloud resources, no spend.
**In-scope system:** the OptiPrim3 run ledger (settlement-paperwork intake and ledger tool).

## What this project is

Project 4 in the GRC portfolio, after the B3 AWS IAM Identity Center lab, the B3 compliance pack, and the C3 Nessus/STIG hardening lab.
It builds a small, honest **information security management system (ISMS)** around one real, bounded business system: the run ledger
that turns each run's paperwork into one ledger row and keeps the originals as tax and audit support.

Phase 1 (this commit) delivers the paperwork core:

1. **Context and scope** (clauses 4.1 to 4.3): who the organization is, who cares, and what the ISMS covers.
2. **Information security policy** (clause 5.2).
3. **Roles and responsibilities** (clause 5.3).
4. **Risk assessment and treatment method** (clauses 6.1.2 and 6.1.3).
5. **Registers**: asset register, risk register, **Statement of Applicability** for all 93 Annex A controls, SOC 2 crosswalk, POA&M.
6. **Plan** for the remaining clauses: internal audit (9.2), management review (9.3), improvement (10).

Later phases collect hands-on evidence (access control, backup/restore test, log review), run the internal audit and management review,
and close POA&M items. See [docs/06-next-steps.md](docs/06-next-steps.md).

## ISMS scope statement (Draft, for owner approval)

> The ISMS covers the confidentiality, integrity and availability of the OptiPrim3 run ledger: the intake of run-packet documents
> (gate ticket, bill of lading / proof of delivery, fuel receipt) and weekly carrier settlement statements; the parsing, hashing and
> matching steps; the CSV run ledger and match reports; the hashed store of original documents with its manifest and append-only audit log;
> and the people, endpoints and local storage that handle them. The organization is a single-owner trucking business.

### System Boundary

| Item | Value |
|---|---|
| Organization | Single-owner trucking business (referred to as OptiPrim3) |
| In-scope system | Run ledger: intake, parsers, hashed store, CSV ledger, Thursday settlement matcher |
| Ledger build state | Phase 0 local prototype (design, parsers, local hashed store, matcher, tests). Email intake automation and any connector access are **designed only, not built** |
| Ledger storage | **Local-only** (owner decision, 2026-12-20): no cloud drive and no S3. The controls that were waiting on this decision are resolved for local storage; backup, offsite-copy and retention gaps stay Partial or Planned (risk R-15, POA&M ISO-14) |
| Retention | **7 years** (owner decision, 2026-12-20) for ledger records. Local-only storage has no retention lock, so keeping records for 7 years relies on backups, permissions and procedures, which stay Partial or Planned (R-07, R-15, POA&M ISO-14) |
| Locations | The production CSV run ledger, its backups and the matcher/intake tooling are on a shared, persistent Linux workspace used by the owner's AI assistants (local, not cloud storage). Correction recorded 2026-12-20: the ledger is **not** on the owner's Mac or in the lab VM. The owner owns the ledger; the finance assistant is its custodian. Email intake uses the owner's email provider |
| Interfaces (designed, not enabled) | Owner's email inbox (intake label/filter), document-capture app, carrier settlement sender |
| Data in this repository | **Synthetic examples only.** No real settlements, load numbers, amounts, names, addresses or account details |
| Assessment basis | ISO/IEC 27001:2022 clauses 4 to 10 and Annex A (2022); SOC 2 Trust Services Criteria as a crosswalk only |
| Out of scope | See below |

### In scope

- Original run-packet documents and weekly settlement statements, from intake to long-term storage.
- The hashed store: original files, SHA-256 manifest, append-only audit log.
- The CSV run ledger, match reports and exception flags.
- Parser, hasher and matcher code and its configuration.
- Endpoints used to capture, send or review ledger documents (owner phone and computer).
- Accounts and AI assistants that can reach ledger data (email account, accounts and assistants on the shared assistant workspace).
- The people and AI assistants who use or support the ledger (owner, finance assistant as custodian, technical support).

### Out of scope

- Truck telematics, engine data and any in-cab device (a planned truck-health module is out of scope until it exists).
- Carrier, broker and terminal systems themselves (they are suppliers or external parties, covered only through supplier controls).
- Payroll, banking and tax-filing systems outside the ledger.
- Other portfolio labs (B3, C3) and the side-hustle projects.
- Any certification, SOC 2 examination or formal attestation. This is portfolio evidence of ISMS practice, not a certification.

## Honest status (Phase 1)

| Item | State |
|---|---|
| Core ISMS documents (docs/) | Draft, written; awaiting owner review and approval |
| Asset register, risk register | Draft |
| Statement of Applicability (93 controls) | Draft; **0 Implemented**, 27 Partial, 58 Planned, 8 Not applicable (each exclusion justified in the SoA) |
| SOC 2 crosswalk | Draft mapping only; not a SOC 2 report |
| POA&M | Draft; 17 items: 12 Open, 3 Partial (ISO-02, ISO-04, ISO-05), 1 Approved, in progress (ISO-17), 1 Closed (ISO-16) |
| Hands-on evidence | **Practice run complete, and real-ledger checks run (2026-12-21).** The owner finished all 30 runbook steps in the VM on synthetic data. Read-only checks on the real ledger then passed for ISO-02 (access) and ISO-04 (restore); ISO-05 has a real-ledger baseline. ISO-02, ISO-04 and ISO-05 stay **Partial**: recurring schedules, a separate backup copy (ISO-14) and the change log (ISO-17) are still open. See the evidence index below |
| Internal audit, management review | Planned |

```mermaid
flowchart LR
  A[Owner emails run packet<br/>gate ticket, BOL/POD, fuel receipt] --> S[Staging<br/>hash, classify, TEST vs real]
  W[Weekly settlement PDF] --> S
  subgraph WS[Shared, persistent Linux workspace used by the owner's AI assistants - local, not cloud storage]
    S --> P[Parsers<br/>PDF text, OCR for photos]
    P --> L[CSV run ledger<br/>one row per run, maintained by the finance assistant]
    P --> H[Hashed store<br/>originals + SHA-256 manifest + audit log]
    L --> M[Thursday matcher<br/>by load number, flags only]
    BK[(Ledger backups<br/>same folder as the ledger)]
    L --- BK
  end
  W --> M
  M --> F[Finance review<br/>owner approves any dispute]
```

## Hands-on evidence: practice run and real-ledger checks (2026-12-21)

The owner completed all 30 steps of [docs/07-hands-on-evidence-runbook.md](docs/07-hands-on-evidence-runbook.md) in the Ubuntu lab VM on **synthetic data**.
This validates the three check procedures. It does not show that the real ledger is backed up, access-reviewed or integrity-checked on a schedule.

> **Learning legend.** A **practice run** tests that a procedure works, using made-up data. **Evidence** is the saved output of that run.
> A POA&M item marked **Partial** has part done and part still open. For these three checks, the procedure and the first real-ledger run are done; recurring schedules and related items (ISO-14, ISO-17) remain open.

| Check | Result | POA&M | Evidence |
|---|---|---|---|
| ISO-02 access-permission check | Passed on synthetic data: folders 700, files 600, 1 VM login account | Partial | [permissions](evidence/access-control/2026-12-21-iso-02-permissions.txt), [account count](evidence/access-control/2026-12-21-iso-02-accounts.txt), [screenshot, redacted](evidence/access-control/2026-12-21-iso-02-screenshot-01.png) |
| ISO-04 backup and restore test | Passed on synthetic data: restored originals 4 of 4 OK | Partial | [restore test (primary evidence)](evidence/backup-restore/2026-12-21-iso-04-restore-test.txt) |
| ISO-05 integrity and log review | Passed on synthetic data: 4 of 4 OK, log complete, tamper detected | Partial | [integrity check](evidence/log-review/2026-12-21-iso-05-integrity-check.txt), [audit log](evidence/log-review/2026-12-21-iso-05-audit-log-synthetic.jsonl), [tamper demo](evidence/log-review/2026-12-21-iso-05-tamper-demo.txt), [review note](evidence/log-review/2026-12-21-iso-05-review-note.md), [screenshot step 22, redacted](evidence/log-review/2026-12-21-iso-05-integrity-screenshot-01.png), [tamper screenshot, redacted](evidence/log-review/2026-12-21-iso-05-tamper-screenshot-01.png) |

### Real-ledger checks (read-only, 2026-12-21, 4:58 PM ET)

| Check | Result | POA&M | Still open | Evidence |
|---|---|---|---|---|
| ISO-02 access-permission check | Passed: folder 700, 3 of 3 files 600, all owned by the shared assistant account | Partial | Recurring access-review schedule; review of assistant access and the writer rule (ISO-15) | [real-ledger access summary](evidence/access-control/2026-12-21-iso-02-real-ledger-access-summary.md) |
| ISO-04 backup and restore test | Passed: 2 of 2 backup copies restored to a temporary folder match the originals; temporary copy deleted | Partial | Backup schedule; copy outside the ledger folder and shared workspace (ISO-14) | [real-ledger restore summary](evidence/backup-restore/2026-12-21-iso-04-real-ledger-restore-summary.md) |
| ISO-05 integrity baseline | Baseline created for 3 files (ledger and 2 backups), all 600; no comparison yet | Partial | Scheduled review with at least one comparison run; change log (ISO-17) | [real-ledger integrity summary](evidence/log-review/2026-12-21-iso-05-real-ledger-integrity-summary.md), [review note](evidence/log-review/2026-12-21-iso-05-real-ledger-review-note.md) |

The real-ledger checks read file metadata and hashes only. Raw outputs are kept internally and not committed. The summaries are sanitized: no hashes of real files, amounts, load numbers, paths or names.

Review of the evidence: [evidence/review-2026-12-21.md](evidence/review-2026-12-21.md). Screenshots were redacted (solid black boxes over the VM prompt) and stripped of metadata.

## Repository layout

| Path | What it is |
|---|---|
| [docs/01-context-and-scope.md](docs/01-context-and-scope.md) | Clauses 4.1 to 4.3: organization context, interested parties, scope |
| [docs/02-information-security-policy.md](docs/02-information-security-policy.md) | Clause 5.2: information security policy (Draft) |
| [docs/03-risk-assessment-and-treatment-methodology.md](docs/03-risk-assessment-and-treatment-methodology.md) | Clauses 6.1.2 and 6.1.3: how risks are scored, accepted and treated |
| [docs/04-roles-and-responsibilities.md](docs/04-roles-and-responsibilities.md) | Clause 5.3: roles, including segregation-of-duties limits in a one-person business |
| [docs/05-plan-remaining-clauses.md](docs/05-plan-remaining-clauses.md) | Plan for internal audit (9.2), management review (9.3), improvement (10) |
| [docs/06-next-steps.md](docs/06-next-steps.md) | Phase 2 hands-on evidence steps and owner decisions needed |
| [docs/07-hands-on-evidence-runbook.md](docs/07-hands-on-evidence-runbook.md) | Owner runbook: ISO-02 access check, ISO-04 backup/restore test, ISO-05 integrity/log review, on synthetic copies |
| [docs/08-change-log-procedure.md](docs/08-change-log-procedure.md) | ISO-17 ledger change log procedure (Draft, approved 2026-12-21) |
| [grc/asset-register.csv](grc/asset-register.csv) | Information and supporting assets, owner role, classification |
| [grc/risk-register.csv](grc/risk-register.csv) | Risks with likelihood, impact, score, treatment and Annex A links |
| [grc/statement-of-applicability.csv](grc/statement-of-applicability.csv) | All 93 Annex A (2022) controls: applicable, justification, status |
| [grc/soc2-crosswalk.csv](grc/soc2-crosswalk.csv) | Annex A controls mapped to SOC 2 Trust Services Criteria |
| [grc/poam.csv](grc/poam.csv) | Plan of Action and Milestones for the gaps |
| [tests/validate_registers.py](tests/validate_registers.py) | Checks CSVs parse, SoA has exactly 93 rows, statuses are valid, no leaks |
| [evidence/](evidence/) | Sanitized hands-on evidence from the VM practice run and the real-ledger checks, plus the evidence review |

## Learning legend

- **ISMS (Information Security Management System)**: the set of policies, roles, risk decisions and records an organization uses to manage information security on purpose, and to improve it over time. "Lite" means a right-sized version for a one-person business.
- **ISO/IEC 27001:2022**: the international standard for an ISMS. Clauses 4 to 10 are the management requirements (context, leadership, planning, support, operation, evaluation, improvement). Annex A is its list of 93 reference controls.
- **Annex A themes (2022)**: **A.5 Organizational** (37 controls: policies, roles, suppliers, incidents, legal), **A.6 People** (8: screening, awareness, remote work, reporting), **A.7 Physical** (14: premises, devices, media), **A.8 Technological** (34: access, malware, backups, logging, secure development). The 2013 version had 114 controls in 14 groups; 2022 merged and regrouped them into these 4 themes and added 11 new controls.
- **Statement of Applicability (SoA)**: the master list that says, for every Annex A control, whether it applies to the scope, why, and how far it is implemented. It is the document an auditor asks for first.
- **Risk assessment vs risk treatment**: assessment finds and scores risks; treatment decides what to do about each one (reduce it with controls, accept it, avoid the activity, or share it, for example with insurance).
- **Risk owner**: the person accountable for a risk and for accepting any leftover (residual) risk. Here that is the business owner.
- **POA&M (Plan of Action and Milestones)**: the fix-it list of gaps, each with a planned fix, a milestone and a target date.
- **SOC 2 Trust Services Criteria (TSC)**: the AICPA criteria used in SOC 2 examinations. **Security** (the Common Criteria, CC1 to CC9) is always included. **Availability**, **Confidentiality**, **Processing Integrity** and **Privacy** are optional categories. This project maps Security, Confidentiality, Processing Integrity and Availability.
- **SHA-256 manifest**: a list of fingerprints of stored files. Re-hashing a file and comparing it to the manifest shows whether it changed.
- **WORM / retention lock**: "write once, read many". Storage that stops a file from being changed or deleted until a retain-until date.

## Publication rule

This repository is meant to be public later. It uses synthetic examples only and contains no AWS account IDs, ARNs, organization IDs,
email addresses, hostnames, usernames, IP addresses or personal details. Publishing needs the owner's explicit approval; nothing is pushed from this phase.

## Copyright note

ISO/IEC 27001 is copyrighted. This project cites clause and Annex A control numbers with short titles paraphrased in our own words.
It does not reproduce the standard's text.
