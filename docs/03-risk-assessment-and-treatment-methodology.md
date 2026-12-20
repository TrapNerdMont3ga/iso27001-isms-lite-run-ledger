---
title: Risk Assessment and Risk Treatment Methodology (clauses 6.1.2 and 6.1.3)
date: 2026-12-20
status: Draft
owner: Lamont
---

# 03 Risk assessment and treatment methodology

> **Learning legend.**
> - **Risk assessment (6.1.2)**: find the risks, work out how likely and how damaging each is, and rank them. The method must give consistent, comparable, repeatable results.
> - **Risk treatment (6.1.3)**: choose what to do about each risk, pick the controls that do it, compare those controls with Annex A so none are forgotten, and write the Statement of Applicability.
> - **Inherent vs residual risk**: inherent is the risk before treatment; residual is what is left after the planned controls.
> - **Risk acceptance**: the owner agrees in writing to live with a residual risk.

## 1. Approach

Asset-based and scenario-based. Start from the assets in [../grc/asset-register.csv](../grc/asset-register.csv), then ask what could go
wrong for each asset's confidentiality, integrity and availability (loss, theft, change, error, outage), and who or what could cause it.

## 2. Scales

**Likelihood** (within the next 12 months)

| Score | Label | Meaning |
|---|---|---|
| 1 | Rare | Not expected; would be surprising |
| 2 | Unlikely | Could happen, but not expected this year |
| 3 | Possible | Could reasonably happen this year |
| 4 | Likely | Expected to happen this year |
| 5 | Almost certain | Expected more than once this year |

**Impact** (on the business, its records or its obligations)

| Score | Label | Meaning |
|---|---|---|
| 1 | Negligible | No lasting effect; fixed in minutes |
| 2 | Minor | Small rework; no lost records or money |
| 3 | Moderate | Lost time or a pay check delayed; records recoverable |
| 4 | Major | Confidential records exposed, or records lost that are hard to rebuild; a dispute weakened |
| 5 | Severe | Records lost for good, large exposure of financial data, or tax/audit support cannot be produced |

**Risk score** = Likelihood x Impact (1 to 25)

| Score | Level | Default response |
|---|---|---|
| 1 to 4 | Low | Accept or handle in routine work; review yearly |
| 5 to 9 | Medium | Treat with planned controls; track in POA&M |
| 10 to 16 | High | Treat with priority; owner reviews |
| 17 to 25 | Critical | Treat immediately; owner decision required |

## 3. Risk acceptance criteria (Draft, owner to confirm)

- Low risks may be accepted by the owner and recorded in the risk register.
- Medium risks may be accepted only with a written reason and a review date.
- High and Critical risks are treated; acceptance needs the owner's written decision and a review date.
- No risk that could expose real financial records publicly is accepted.

## 4. Treatment options

| Option | Meaning | Example for this system |
|---|---|---|
| Modify (reduce) | Add or strengthen controls | Restrict store permissions; test restores |
| Avoid | Stop the activity that creates the risk | Do not publish real ledger data |
| Share (transfer) | Move part of the risk to another party | Insurance; provider durability commitments |
| Retain (accept) | Keep the risk knowingly | Accept a Low risk with a review date |

## 5. From treatment to the SoA

1. For each risk, list the Annex A controls that treat it (column `annex_a_controls` in the risk register).
2. Build the SoA with all 93 Annex A controls. Mark a control **applicable** if it treats a risk, meets a legal or business requirement, or is needed for the ISMS itself.
3. Give each control a status: **Implemented** (operating, with evidence on file), **Partial** (partly in place or only on the prototype, or documented but not yet operating), **Planned** (not started), or **Not applicable** (only when the control is marked not applicable).
4. Record gaps in the POA&M.
5. The owner approves the treatment plan and accepts residual risks.

## 6. Review

Re-assess at least yearly, after any incident, and whenever the storage decision changes. The owner chose local-only storage on 2026-12-20; the risk register was updated for it, including new risk R-15 (no offsite copy, no retention lock).

## 7. Results of the first assessment (Draft)

See [../grc/risk-register.csv](../grc/risk-register.csv). Scores are the author's draft estimates for owner review, not measured values.
