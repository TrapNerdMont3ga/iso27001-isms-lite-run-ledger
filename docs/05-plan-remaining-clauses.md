---
title: Plan for Remaining Clauses (internal audit 9.2, management review 9.3, improvement 10)
date: 2026-12-20
status: Draft (planned, not performed)
owner: Lamont
---

# 05 Plan for the remaining clauses

> **Learning legend.** ISO 27001 follows Plan-Do-Check-Act. Clauses 4 to 7 plan and support the ISMS, clause 8 operates it,
> clause 9 checks it (monitoring, internal audit, management review) and clause 10 improves it. An ISMS is not "done" until it has gone
> through at least one check-and-improve cycle.

## Where each clause stands

| Clause | Topic | Phase 1 state |
|---|---|---|
| 4.1 to 4.3 | Context, interested parties, scope | Draft (doc 01) |
| 5.1 to 5.3 | Leadership, policy, roles | Draft (docs 02, 04) |
| 6.1.2, 6.1.3 | Risk assessment and treatment | Method drafted (doc 03); registers drafted |
| 6.1.3 d | Statement of Applicability | Draft (grc/statement-of-applicability.csv) |
| 6.2 | Security objectives and planning | Candidate objectives in doc 02; targets to set |
| 6.3 | Planning of changes | Planned |
| 7.1 to 7.5 | Resources, competence, awareness, communication, documented information | Planned; document control by git history |
| 8.1 to 8.3 | Operation, risk assessment and treatment in practice | Planned. Owner runs the three evidence checks from docs/07 on synthetic copies (ISO-02, ISO-04, ISO-05) |
| 9.1 | Monitoring, measurement, analysis, evaluation | Planned |
| 9.2 | Internal audit | Planned (below) |
| 9.3 | Management review | Planned (below) |
| 10.1, 10.2 | Continual improvement; nonconformity and corrective action | Planned (below) |

## 9.2 Internal audit (planned)

- **Goal.** Check that the ISMS meets ISO/IEC 27001:2022 clauses 4 to 10 and the organization's own rules, and that controls in the SoA work as described.
- **Program.** One full audit per year; a smaller audit after any major change (for example a change to storage or backup arrangements) or incident.
- **Independence.** The auditor should not audit their own work (see doc 04).
- **Inputs.** Scope, policy, risk register, SoA, POA&M, evidence folder, git history.
- **Method.** Sample controls from each Annex A theme; for each, ask for evidence and record Conforming / Minor nonconformity / Major nonconformity / Observation.
- **Outputs (planned files).** `docs/audit-program.md`, `docs/audit-checklist.csv`, `evidence/audit/internal-audit-report.md`.
- **Timing.** After Phase 2 evidence exists. Target date: owner to set.

## 9.3 Management review (planned)

- **Goal.** The owner reviews whether the ISMS is still suitable, adequate and effective, and decides on changes and resources.
- **Inputs to cover.** Status of actions from earlier reviews; changes in context and interested parties; audit results; objectives; incidents; monitoring results; risk assessment and treatment status; improvement opportunities.
- **Outputs.** Decisions on improvement, changes to the ISMS, resources, and accepted residual risks, recorded in `docs/management-review-record.md`.
- **Cadence.** At least yearly; a short quarterly check is suggested for a one-person business.
- **Timing.** After the first internal audit.

## 10 Improvement (planned)

- **10.2 Nonconformity and corrective action.** Record each nonconformity (from audit, incident or review) in `grc/corrective-actions.csv` (planned), find the cause, fix it, check the fix worked, and update risks if needed.
- **10.1 Continual improvement.** Use POA&M closure, audit findings and review decisions to improve the ISMS. Each change is committed with a short note so the history shows improvement over time.
- **Incident link.** Incidents feed corrective actions (Annex A 5.24 to 5.28).

## Phase plan

| Phase | Content | State |
|---|---|---|
| 1 | Scaffold and core documents (this repository) | Draft, done locally |
| 2 | Hands-on evidence: access control, backup/restore test, log and hash review (owner runs docs/07 on synthetic copies); set objectives; incident procedure; decide offline backup medium for local-only storage (ISO-14) | Practice run completed 2026-12-21 on synthetic data; ISO-02, ISO-04, ISO-05 Partial; real-ledger checks open |
| 3 | Internal audit, management review, corrective actions, SoA status updates | Planned |
| 4 | Owner review for publication (sanitized) | Planned; needs owner approval |

## Storage decision and its effect on this plan (owner decision, 2026-12-20)

- **Decision.** Local-only storage for now. No cloud drive and no S3.
- **Retention length.** Decided 2026-12-20: **7 years**. Local-only storage has no retention lock, so enforcement stays Partial or Planned (R-07, R-15, ISO-14).
- **Effect.** The controls that waited on the storage decision are now assessed against local storage. None moved to Implemented.
  Local-only storage leaves backup, offsite-copy and retention protection weaker than locked cloud storage would, so these stay Partial or Planned
  and are tracked as risk R-15 and POA&M ISO-14.
- **Internal audit (9.2).** Include R-15 and ISO-14 in the audit sample, and check that the three owner-run evidence checks were done on synthetic data only.
- **Management review (9.3).** Review whether local-only storage still meets the retention and availability needs, and decide on an offline backup medium.
- **Improvement (10).** Record the backup-medium decision and any corrective action from the evidence checks in the POA&M.

## Ledger location correction (2026-12-20)

- The production run ledger, its backups and the matcher/intake tooling are on a shared, persistent Linux workspace used by the owner's AI assistants (local, not cloud storage). They are not on the owner's Mac or in the lab VM.
- The owner owns the ledger; the finance assistant maintains it as custodian.
- The three hands-on checks stay a VM practice run on synthetic data (docs/07). Evidence from the practice run does not by itself prove controls on the production ledger.
- **Internal audit (9.2).** Add R-15 (backups in the same folder), R-16 (assistant write access) and R-17 (workspace replacement) to the audit sample.
- **Management review (9.3).** Decide on a backup location outside the ledger folder and the shared workspace, and confirm which assistants may write to the ledger.
