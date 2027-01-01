# Standards Crosswalk Matrix — Gap-Labeled Scaffold

> Scaffold status: Draft / Not Approved. Do not treat blank or placeholder rows as completed mappings.

## Framework Status

| Framework | Status | Mapping Rule |
|---|---|---|
| CPMAI | Baseline factory-governance lifecycle | Map to phase artifacts and gate records |
| ISO/IEC 42001 | Baseline factory-governance AIMS target | Map only where clause/source reference is confirmed |
| NIST AI RMF | Baseline AI risk overlay | Map to GOVERN/MAP/MEASURE/MANAGE evidence |
| ISO/IEC 27001 | Baseline information security controls | Use the numbers and titles in `statement-of-applicability-iso27001.md` |
| ISO/IEC 27701 | Applies when the application handles personal information | Use the numbers and titles in `statement-of-applicability-iso27701.md` |
| ISO 9001 | The company's quality record | Map the clauses below to gate records. The rest points to the company's quality manual |

## Crosswalk Rows

| Topic | CPMAI | ISO/IEC 42001 | NIST AI RMF | ISO/IEC 27001 | ISO/IEC 27701 | Evidence Artifact | Status |
|---|---|---|---|---|---|---|---|
| Phase governance | Phase gate records | Clause 8.1, A.6.1.3 | GOVERN | 5.8, 8.25 | A.3.27 | `.governance/Phase_Gates/` | Draft |
| Runtime accountability | Agent roster/manifest | A.3.2, A.4.4 | GOVERN | 5.3, 8.9 | None | `.agent/AGENT-ROSTER.md`, `.codex/agents/runtime-manifest.json` | Draft |
| Evidence integrity | Verification/evidence index | Clause 7.5, A.6.2.8 | MANAGE | 8.32 | None | `docs/verification/evidence-index.md` | Draft |

## ISO 9001 Records

ISO 9001 is the company's own quality record. It is not part of what the customer gets. These gate records show that the project followed it.

| What the project proves | ISO 9001:2026 clause | Record |
|---|---|---|
| Requirements agreed with the customer | 8.2 Requirements for products and services | The customer requirements listed below |
| Design reviewed | 8.3 Design and development of products and services | `phase-gate-review.md` |
| Outside providers chosen and checked | 8.4 Control of externally provided processes, products and services | `reciprocity-inheritance-register.md` for security controls; [Link to the company's supplier records] for the rest |
| Work done under set conditions | 8.5.1 Control of production and service provision | `orchestration/task-schema.md`; `phase-gate-review.md` § 4. Acceptance Criteria |
| Each result traced to its source | 8.5.2 Identification and traceability | `evidence-index.md` |
| Customer property looked after | 8.5.3 Property belonging to customers or external providers | `data-governance-documentation.md` § 1. Data Inventory; `incident-response-plan.md` § 6.2 External Communications |
| Results kept safe | 8.5.4 Preservation | `phase-gate-review.md` § 8. Archival Instructions; `data-lineage-record.md` § 8. Reproducibility & Recoverability |
| Support after delivery | 8.5.5 Post-delivery activities | `operational-monitoring-plan.md`; `incident-response-plan.md` |
| Changes controlled | 8.5.6 Control of changes | `automated-evidence-package.md` § 3.5 Operational & Monitoring Evidence |
| Release approved | 8.6 Release of products and services | `go-no-go-recommendation.md` |
| Problems found and fixed | 8.7 Control of nonconforming outputs | `corrective-action-register.md` |
| Everything else | The rest of the standard | [Link to the company's quality manual] |

### Customer Requirements

*Instructions: Point to the requirements the customer signed out, usually a spreadsheet, and the work statement behind it. The file may carry no signature, so write down which version it is, when it came and who sent it. Add a line each time a new version arrives.*

| Document | Version | Date Received | Sent By | Location | Work Statement Section |
|---|---|---|---|---|---|
| [File name] | [Version] | [YYYY-MM-DD] | [Name and organization] | [Path or link] | [PWS section] |

Do not infer or fabricate mappings. Mark unverified mappings as `Reference required` or `Reference Needed`.
