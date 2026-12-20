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
| 8.1 to 8.3 | Operation, risk assessment and treatment in practice | Planned (Phase 2 evidence) |
| 9.1 | Monitoring, measurement, analysis, evaluation | Planned |
| 9.2 | Internal audit | Planned (below) |
| 9.3 | Management review | Planned (below) |
| 10.1, 10.2 | Continual improvement; nonconformity and corrective action | Planned (below) |

## 9.2 Internal audit (planned)

- **Goal.** Check that the ISMS meets ISO/IEC 27001:2022 clauses 4 to 10 and the organization's own rules, and that controls in the SoA work as described.
- **Program.** One full audit per year; a smaller audit after any major change (for example the storage decision) or incident.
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
| 2 | Hands-on evidence: access control, backup/restore test, log and hash review; set objectives; incident procedure | Planned |
| 3 | Internal audit, management review, corrective actions, SoA status updates | Planned |
| 4 | Owner review for publication (sanitized) | Planned; needs owner approval |
