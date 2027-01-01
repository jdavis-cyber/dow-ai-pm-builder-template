# AI PM Builder's Template — Governance & Evidence Template Index

**Version**: 1.0
**Author**: Jerome Davis
**Last Updated**: 2026-02-09
**Purpose**: Master index of all governance and evidence generation templates for the Enterprise AI Governance & Lifecycle Management Framework.

---

## Usage

All templates in this directory are designed for AI agent population during project execution. Each template contains:

- **Metadata headers** with Document ID, Version, Status, Phase, and Applicable Standards
- **Instructional placeholders** in `[brackets]` for agent or human population
- **Standards cross-references** at each section level
- **Revision History** and **Approvals** sections for audit traceability

Agents should reference this index to identify the correct template for their current phase and deliverable requirement. The Program Analyst enforces template usage at phase gates.

---

## Template Inventory

### Phase I — Business Understanding

| Template | File | CSRMC Element | Primary Standards |
|----------|------|---------------|-------------------|
| Mission Risk Profile (MRP) | `mission-risk-profile.md` | MRP | CSRMC, NIST AI RMF GOVERN-1, ISO 42001 Clause 6.1 |
| Governance Scope Statement | `governance-scope-statement.md` | — | ISO 42001 Clause 4.3/5.1, NIST AI RMF GOVERN-2 |
| Statement of Applicability (SoA), ISO 42001 | `statement-of-applicability.md` | — | ISO 42001 Clause 6.1.3, NIST SP 800-53 CA-2 |
| Statement of Applicability, ISO 27001 | `statement-of-applicability-iso27001.md` | — | ISO 27001 Clause 6.1.3 |
| Statement of Applicability, ISO 27701 | `statement-of-applicability-iso27701.md` | — | ISO 27701 Clause 6.1.3 |
| AI Impact Assessment | `ai-impact-assessment.md` | — | ISO 42001 A.5.3, A.5.4, A.5.5 |

### Phase II — Data Understanding

| Template | File | CSRMC Element | Primary Standards |
|----------|------|---------------|-------------------|
| Telemetry Configuration | `telemetry-configuration.md` | Telemetry | CSRMC, NIST AI RMF MEASURE-2, ISO 42001 A.6.2.6, A.6.2.8 |
| Reciprocity & Inheritance Register | `reciprocity-inheritance-register.md` | Reciprocity | CSRMC, NIST SP 800-53 CA-2, ISO 42001 Clause 8.1 |
| Data Governance Documentation | `data-governance-documentation.md` | — | ISO 42001 A.4.3, A.7.2 to A.7.6, NIST AI RMF MAP-2, NIST SP 1270 |

### Phase III — Data Preparation

| Template | File | CSRMC Element | Primary Standards |
|----------|------|---------------|-------------------|
| Automated Evidence Package (AEP) | `automated-evidence-package.md` | AEP | CSRMC, ISO 42001 Clause 7.5, NIST AI RMF cross-cutting |
| Data Lineage Record | `data-lineage-record.md` | — | ISO 42001 A.7.5, NIST AI RMF MAP-2.3 |

### Phase IV — Model Development

| Template | File | CSRMC Element | Primary Standards |
|----------|------|---------------|-------------------|
| Cyber Resilience Posture Report (CRPR) | `cyber-resilience-posture-report.md` | CRPR | CSRMC, NIST AI RMF MANAGE-2, NIST SP 800-53 CA-7, ISO 42001 Clause 8.3, A.6.2.6 |
| Automated Control Validation Ruleset (ACVR) | `automated-control-validation-ruleset.md` | ACVR | CSRMC, NIST SP 800-53 CA-2/CA-7 |
| Threat Model | `threat-model.md` | — | NIST AI RMF MAP-5, NIST AI 100-1, ISO 42001 Clauses 6.1.2 and 8.2 |
| Bias Assessment | `bias-assessment.md` | — | NIST SP 1270, NIST AI RMF MEASURE-2.6, ISO 42001 A.5.4, A.7.4 |
| Architecture Decision Record (ADR) | `architecture-decision-record.md` | — | ISO 42001 Clause 7.5, NIST AI RMF GOVERN-1.2 |

### Phase V — Model Evaluation

| Template | File | CSRMC Element | Primary Standards |
|----------|------|---------------|-------------------|
| CCV Report | `ccv-report.md` | CCV | CSRMC, NIST SP 800-53 CA-7, ISO 42001 Clause 9.1 |
| Go/No-Go Recommendation | `go-no-go-recommendation.md` | — | CPMAI Phase V Gate, NIST AI RMF MANAGE-1, ISO 42001 Clause 8.1 |
| Model Evaluation Report | `model-evaluation-report.md` | — | NIST AI RMF MEASURE-1 through MEASURE-4, ISO 42001 A.6.2.4 |

### Phase VI — Operationalization

| Template | File | CSRMC Element | Primary Standards |
|----------|------|---------------|-------------------|
| Operational Monitoring Plan | `operational-monitoring-plan.md` | Telemetry | CSRMC, NIST AI RMF MANAGE-4, ISO 42001 A.6.2.6, Clause 9.1 |
| Incident Response Plan | `incident-response-plan.md` | Resilience | NIST SP 800-53 IR-1 through IR-10, NIST AI RMF MANAGE-4, ISO 42001 A.8.4, Clause 10.2 |
| AI System User Guide | `ai-system-user-guide.md` | — | ISO 42001 A.6.2.7, A.8.2 |

### Cross-Cutting (All Phases)

| Template | File | CSRMC Element | Primary Standards |
|----------|------|---------------|-------------------|
| Phase Gate Review | `phase-gate-review.md` | — | CPMAI Phase Gates, ISO 42001 Clause 8.1, A.6.1.3 |
| Risk Register | `risk-register.md` | — | ISO 42001 Clause 6.1, NIST AI RMF GOVERN-5/MANAGE-2, NIST SP 800-53 RA-3 |
| Evidence Index | `evidence-index.md` | AEP | ISO 42001 Clause 7.5, CSRMC AEP, NIST SP 800-53 AU-1 |
| Governance Review Template | `governance-review-template.md` | — | ISO 42001 Clause 9.3, NIST AI RMF GOVERN-1.5 |
| Standards Crosswalk Matrix | `standards-crosswalk-matrix.md` | — | ISO 42001 Clause 6.1.3, ISO 9001, NIST AI RMF cross-cutting |
| Standards Applicability Record | `standards-applicability-record.md` | — | All standards in scope |
| Corrective Action Register | `corrective-action-register.md` | — | ISO 42001 Clause 10.2, NIST SP 800-53 CA-5 |
| Implementation Plan | `implementation-plan.md` | — | Plan for one task, approved before work starts |
| Agent Handoff Record | `agent-handoff-record.md` | — | Handoff between agents |
| Verification Artifact | `verify.md` | — | Evidence for one task |
| Self-Annealing Record | `self-annealing-record.md` | — | Defect, cause and prevention |

---

## CSRMC Element Coverage

| CSRMC Element | Template(s) | Phase(s) |
|---------------|-------------|----------|
| Mission Risk Profile (MRP) | `mission-risk-profile.md` | I, updates II-VI |
| Critical Controls Identification | `statement-of-applicability.md`, `standards-crosswalk-matrix.md` | I-II |
| Telemetry Configuration | `telemetry-configuration.md`, `operational-monitoring-plan.md` | II-III, VI |
| Reciprocity & Inheritance Register | `reciprocity-inheritance-register.md` | II, updates III-VI |
| Cyber Resilience Posture Report (CRPR) | `cyber-resilience-posture-report.md` | IV-V, updates VI |
| Automated Evidence Package (AEP) | `automated-evidence-package.md`, `evidence-index.md` | III-VI |
| Continuous Compliance Validation (CCV) | `ccv-report.md` | V-VI |
| Automated Control Validation Ruleset (ACVR) | `automated-control-validation-ruleset.md` | IV-V |

---

## Standards Coverage Summary

| Standard | Forms That Name It |
|----------|---------------------|
| CPMAI v7 | All (lifecycle structure) |
| ISO/IEC 42001 | 25 of 33 forms |
| ISO/IEC 27001 | 9 of 33 forms |
| ISO/IEC 27701 | 6 of 33 forms |
| ISO 9001 | 4 of 33 forms |
| NIST AI RMF 1.0 | 22 of 33 forms |
| NIST SP 800-53 Rev 5 | 13 of 33 forms |
| DoD CSRMC | 12 of 33 forms |
| NIST SP 1270 | 3 of 33 forms |
| NIST AI 100-1 | 1 of 33 forms |

---

## Phase Gate Deliverable Mapping

The forms each gate uses. Section 3 of `phase-gate-review.md` says which section of each form produces which document.
Forms are in this folder unless a folder is given.

| Phase Gate | Required Templates |
|------------|-------------------|
| Gate 1 — Business Understanding | `phase-gate-review.md`, `orchestration/system-spec-template.md`, `orchestration/task-board-template.md`, `mission-risk-profile.md`, `governance-scope-statement.md`, `statement-of-applicability.md`, `statement-of-applicability-iso27001.md`, `statement-of-applicability-iso27701.md`, `ai-impact-assessment.md`, `risk-register.md` |
| Gate 2 — Data Understanding | `phase-gate-review.md`, `data-governance-documentation.md`, `model-evaluation-report.md`, `telemetry-configuration.md`, `reciprocity-inheritance-register.md`, `risk-register.md` |
| Gate 3 — Data Preparation | `phase-gate-review.md`, `data-lineage-record.md`, `automated-evidence-package.md`, `risk-register.md` |
| Gate 4 — Model Development | `phase-gate-review.md`, `architecture-decision-record.md`, `automated-evidence-package.md`, `model-evaluation-report.md`, `data-lineage-record.md`, `bias-assessment.md`, `threat-model.md`, `cyber-resilience-posture-report.md`, `automated-control-validation-ruleset.md`, `risk-register.md` |
| Gate 5 — Model Evaluation | `phase-gate-review.md`, `model-evaluation-report.md`, `ai-impact-assessment.md`, `go-no-go-recommendation.md`, `ccv-report.md`, `automated-evidence-package.md`, `risk-register.md` |
| Gate 6 — Operationalization | `phase-gate-review.md`, `go-no-go-recommendation.md`, `operational-monitoring-plan.md`, `incident-response-plan.md`, `ai-system-user-guide.md`, `governance-review-template.md`, `automated-evidence-package.md`, `risk-register.md` |

---

## Agent Quick Reference

When you need to produce a governance artifact:

1. Check this index for the correct template
2. Copy the template to the appropriate evidence repository folder (see `ai-governance-framework.md` Evidence Repository Structure)
3. Populate all instructional placeholders with project-specific content
4. Update the metadata header (Document ID, Version, Date, Author/Agent, Status)
5. Submit for review per the Human Reporting Protocol
6. Update the Evidence Index (`evidence-index.md`) with the new artifact

---

*Maintained By*: Program Analyst
*Applies To*: All agents in the workspace
*Source*: Enterprise AI Governance & Lifecycle Management Framework v1.1.1
