# Phase Gate Review Template

*Note: This is a reusable template for all six CPMAI lifecycle phases. Complete the phase-specific sections in italics for each phase.*

## Document Metadata

| Field | Value |
|-------|-------|
| Document ID | PGR-[Phase]-[YYYYMMDD]-[ProjectCode] |
| Document Title | Phase [#] Gate Review - [Phase Name] for [AI System Name] |
| Version | 1.0 |
| Date Created | [Enter creation date: YYYY-MM-DD] |
| Last Updated | [Enter last update date: YYYY-MM-DD] |
| Author/Agent | [Enter name/agent identifier responsible for review] |
| Review Facilitator | [Name and role of gate review facilitator] |
| Gate Review Date | [YYYY-MM-DD] |
| Gate Review Status | [Pending / In Progress / Complete] |
| Document Status | [Draft / Review / Approved / Active / Archived] |
| Governance Phase | [Phase 1 / Phase 2 / Phase 3 / Phase 4 / Phase 5 / Phase 6] |
| Applicable Standards | CPMAI Phase Gates, ISO 42001 Clause 8.1, A.6.1.3, NIST AI RMF cross-cutting |

---

## 1. Project & Phase Information

*Instructions: Document project identification and the specific phase being reviewed. Establish context for the gate review.*

### 1.1 Project Identification

| Element | Value |
|---------|-------|
| Project Name | [AI system or project name] |
| Project Code | [Project identifier/code] |
| AI System Name | [Name of AI system being developed/operated] |
| System Type | [Predictive/Generative/Recommender/Classifier/Other] |
| Project Sponsor | [Executive sponsor name and organization] |
| Project Manager | [Project manager name and contact] |
| Project Start Date | [YYYY-MM-DD] |
| Planned Project End Date | [YYYY-MM-DD] |

### 1.2 Phase-Specific Information

| Element | Value |
|--------|-------|
| Phase Number | [1, 2, 3, 4, 5, or 6] |
| Phase Name | [*Phase 1: Business Understanding / Phase 2: Data Understanding / Phase 3: Data Preparation / Phase 4: Model Development / Phase 5: Model Evaluation / Phase 6: Operationalization*] |
| Phase Start Date | [YYYY-MM-DD] |
| Phase Planned End Date | [YYYY-MM-DD] |
| Phase Actual End Date | [YYYY-MM-DD or "In Progress"] |
| Phase Duration | [Actual days/weeks] |
| Phase Lead/Owner | [Name and organization] |

### 1.3 Gate Review Information

| Element | Value |
|---------|-------|
| Gate Review Type | [Standard Gate / Accelerated Gate / Interim Gate / Catch-up Gate] |
| Gate Review Date | [YYYY-MM-DD] |
| Gate Review Location | [Virtual/In-Person/Hybrid, meeting details] |
| Gate Facilitator | [Name, role, organization] |
| Gate Review Duration | [Expected duration in hours] |

### 1.4 Review Team

| Role | Name | Organization | Title | Contact |
|------|------|--------------|-------|---------|
| Gate Facilitator | [Name] | [Org] | [Title] | [Contact info] |
| Phase Lead | [Name] | [Org] | [Title] | [Contact] |
| Governance Representative | [Name] | [Org] | [Title] | [Contact] |
| Risk Lead | [Name] | [Org] | [Title] | [Contact] |
| Technical Lead (if applicable) | [Name] | [Org] | [Title] | [Contact] |
| Business Sponsor | [Name] | [Org] | [Title] | [Contact] |

---

## 2. Purpose of the Gate Review

*Instructions: Document what this phase gate validates. This section is customized per phase.*

### 2.1 Gate Purpose Statement

*[Select the appropriate phase description below and customize as needed]*

**PHASE 1 - Business Understanding Gate**

This gate review validates that:
- [AI system's business context and strategic alignment are clearly articulated]
- [Stakeholders are identified and their needs understood]
- [Initial risk assessment is complete and documented]
- [Governance scope is defined and approved]
- [Project team is assembled with appropriate competencies]
- [Phase 1 deliverables are complete and of acceptable quality]
- *[Specific entry criteria for Phase 2 are satisfied]*

**PHASE 2 - Data Understanding Gate**

This gate review validates that:
- [Data sources are identified, assessed, and documented]
- [Data governance controls are implemented and access roles assigned]
- [Data quality baseline is established]
- [Privacy and regulatory compliance measures are in place]
- [Training, validation and test data requirements are specified]
- *[Data exploration is complete, and the data is understood well enough to start data preparation]*

**PHASE 3 - Data Preparation Gate**

This gate review validates that:
- [Data to be used is selected, with reasons for what is included and excluded]
- [Data is cleaned, transformed and labeled as planned]
- [Training and test data are properly constructed]
- [Data lineage and versions are documented]
- *[Prerequisites for model development are satisfied]*

**PHASE 4 - Model Development Gate**

This gate review validates that:
- [Model architecture and approach are documented and justified]
- [Model development follows established standards and practices]
- [Model training is complete with documented parameters]
- [Test and validation design is documented]
- [Initial performance metrics meet minimum thresholds]
- [Version control and model management are in place]
- [Security and privacy controls for model artifacts are implemented]
- *[Model is ready for formal evaluation]*

**PHASE 5 - Model Evaluation Gate**

This gate review validates that:
- [Performance testing is complete across all required metrics]
- [Fairness and bias assessment is documented]
- [Robustness and adversarial testing is complete]
- [Model interpretability and explainability are demonstrated]
- [Performance meets acceptance criteria and the Phase 1 success measures]
- [Risks are documented and mitigations are in place]
- *[Model is approved for production deployment]*

**PHASE 6 - Operationalization Gate**

This gate review validates that:
- [Deployment plan is complete and tested]
- [Operations procedures are documented]
- [Monitoring, alerting and drift detection are functioning]
- [Incident response procedures are established and effective]
- [User training is complete]
- [Production infrastructure is ready]
- [System performance is within acceptable parameters]
- [Maintenance and updates are current]
- *[System continues to meet operational requirements, or a decision to iterate or retire it is made]*

### 2.2 Gate Review Objectives

[Specific objectives for this gate review beyond the phase purpose:]

1. [Objective 1: What specifically are we validating today?]
2. [Objective 2: Specific decision or approval needed?]
3. [Objective 3: Any special focus areas for this gate?]

### 2.3 Gate Decision Authority

[Document who will make the go/no-go decision at this gate.]

| Authority | Name | Organization | Role | Escalation |
|-----------|------|--------------|------|-----------|
| Primary Decision Maker | [Name] | [Org] | [Role: typically Project Sponsor or governance committee] | [Who to escalate to if needed] |
| Supporting Decision Makers | [Names] | [Orgs] | [Roles] | [Escalation] |

---

## 3. Required Deliverables & Evidence Checklist

*Instructions: Document all deliverables that must be provided for this gate review. Create a checklist verifying presence and completeness of evidence.*

### Phase-Specific Deliverables

*[Select the appropriate phase's deliverables below. Each line names the blank form, and the section in it (§), that produces the document. Forms are in `directives/templates/` unless a folder is given.]*

**PHASE 1 - Business Understanding Deliverables**

| Deliverable | Blank form and section | Required [Y/N] | Provided [Y/N] | Evidence Location | Completeness | Reviewer Notes |
|------------|------------------------|--------|--------|-----------------|--------------|-----------------|
| Business Objectives, Success Measures & Constraints | `orchestration/system-spec-template.md` § A. System Overview | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Project Plan, covering all six phases | `orchestration/task-board-template.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Mission-Risk Profile (MRP) | `mission-risk-profile.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Governance Scope Statement | `governance-scope-statement.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Statement of Applicability, ISO 42001 | `statement-of-applicability.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Statement of Applicability, ISO 27001 | `statement-of-applicability-iso27001.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Personal Information Answer & Statement of Applicability, ISO 27701 | `statement-of-applicability-iso27701.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| AI Impact Assessment | `ai-impact-assessment.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Stakeholder Register | `governance-scope-statement.md` § 6. Stakeholder Register | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Communication Plan | `governance-scope-statement.md` § Stakeholder Communication Plan | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Project Team Roster | `governance-scope-statement.md` § 4.2 Governance Roles & Project Team | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Initial Risk Register | `risk-register.md` § 5. Risk Register | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| AI Go/No-Go (business, data and execution feasibility) | `phase-gate-review.md` § Decision Rationale | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Phase 1 Exit Criteria Summary | `phase-gate-review.md` § 4. Acceptance Criteria | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |

**PHASE 2 - Data Understanding Deliverables**

| Deliverable | Blank form and section | Required [Y/N] | Provided [Y/N] | Evidence Location | Completeness | Reviewer Notes |
|------------|------------------------|--------|--------|-----------------|--------------|-----------------|
| Data Inventory & Catalog | `data-governance-documentation.md` § 1. Data Inventory | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Data Quality Assessment Report | `data-governance-documentation.md` § 2. Data Quality Assessment | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Data Governance Policy | `data-governance-documentation.md` § 6. Data Access Controls; `data-governance-documentation.md` § 7. Data Retention & Disposal; `data-governance-documentation.md` § 8. Ethical Data Use Statement | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Privacy Impact Assessment (PIA) | `data-governance-documentation.md` § 5. Privacy Impact Assessment (PIA) | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Training/Test Data Specification | `model-evaluation-report.md` § 2.2 Test Datasets | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Telemetry Configuration | `telemetry-configuration.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Reciprocity & Inheritance Register | `reciprocity-inheritance-register.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Updated Risk Register | `risk-register.md` § 5. Risk Register | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |

**PHASE 3 - Data Preparation Deliverables**

| Deliverable | Blank form and section | Required [Y/N] | Provided [Y/N] | Evidence Location | Completeness | Reviewer Notes |
|------------|------------------------|--------|--------|-----------------|--------------|-----------------|
| Data Selection & Sources | `data-lineage-record.md` § 2. Source Documentation | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Data Preparation Plan | `data-lineage-record.md` § 3. Transformation Pipeline | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Prepared Data Quality Results | `data-lineage-record.md` § 5. Quality Gates & Checkpoints | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Data Labels (if applicable) | `data-lineage-record.md` § 6. Annotations & Labels | [Y/N] | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Data Lineage Documentation | `data-lineage-record.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Automated Evidence Package (AEP) | `automated-evidence-package.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Updated Risk Register | `risk-register.md` § 5. Risk Register | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |

**PHASE 4 - Model Development Deliverables**

| Deliverable | Blank form and section | Required [Y/N] | Provided [Y/N] | Evidence Location | Completeness | Reviewer Notes |
|------------|------------------------|--------|--------|-----------------|--------------|-----------------|
| Model Architecture Document | `architecture-decision-record.md` § 3. Decision; `architecture-decision-record.md` § 4. Alternatives Considered | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Model Development Plan, with Hyperparameters (EV-MD-001) | `automated-evidence-package.md` § 3.4 Model Development Evidence | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Test Plan | `model-evaluation-report.md` § 2. Evaluation Methodology | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Training Data Summary | `data-lineage-record.md` § 1. Dataset Identification | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Model Training Results (EV-MD-004) | `automated-evidence-package.md` § 3.4 Model Development Evidence | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Model Version Record | `model-evaluation-report.md` § 1.1 Model Identification | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Model Card / Technical Report (EV-MD-002) | `automated-evidence-package.md` § 3.4 Model Development Evidence | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Bias Assessment | `bias-assessment.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Threat Model | `threat-model.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Cyber Resilience Posture Report (CRPR) | `cyber-resilience-posture-report.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Automated Control Validation Ruleset (ACVR) | `automated-control-validation-ruleset.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Updated Risk Register | `risk-register.md` § 5. Risk Register | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |

**PHASE 5 - Model Evaluation Deliverables**

| Deliverable | Blank form and section | Required [Y/N] | Provided [Y/N] | Evidence Location | Completeness | Reviewer Notes |
|------------|------------------------|--------|--------|-----------------|--------------|-----------------|
| Performance Test Results | `model-evaluation-report.md` § 3. Performance Evaluation | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Fairness Test Results | `model-evaluation-report.md` § 4. Fairness Evaluation | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Robustness Test Results | `model-evaluation-report.md` § 5. Robustness Evaluation | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Model Interpretability Report | `model-evaluation-report.md` § 6. Explainability Evaluation | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Acceptance Criteria Evaluation, against the Phase 1 success measures | `model-evaluation-report.md` § 2.3 Evaluation Metrics & Success Criteria; `model-evaluation-report.md` § 9. Findings & Recommendations | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Model Approval Recommendation | `go-no-go-recommendation.md` § 1. Recommendation Summary | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| CCV Report | `ccv-report.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Automated Evidence Package (AEP) | `automated-evidence-package.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Updated AI Impact Assessment | `ai-impact-assessment.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Updated Risk Register | `risk-register.md` § 5. Risk Register | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |

**PHASE 6 - Operationalization Deliverables**

| Deliverable | Blank form and section | Required [Y/N] | Provided [Y/N] | Evidence Location | Completeness | Reviewer Notes |
|------------|------------------------|--------|--------|-----------------|--------------|-----------------|
| Deployment Plan | `go-no-go-recommendation.md` § 8.3 Deployment Steps & Window Authorization; `go-no-go-recommendation.md` § 6. Rollback Criteria; `go-no-go-recommendation.md` § 7. Monitoring Plan for Initial Deployment | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Go-Live Checklist | `go-no-go-recommendation.md` § 2. System Readiness Assessment | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Infrastructure Readiness | `go-no-go-recommendation.md` § 2.1 Technical Readiness | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Operational Readiness | `go-no-go-recommendation.md` § 2.4 Operational Readiness | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| User Training Records | `go-no-go-recommendation.md` § 2.5 Stakeholder Readiness | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| User Guide | `ai-system-user-guide.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Monitoring & Maintenance Plan, with Model Owners | `operational-monitoring-plan.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Incident Response Plan | `incident-response-plan.md` | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Performance Monitoring Report (EV-OP-004) | `automated-evidence-package.md` § 3.5 Operational & Monitoring Evidence | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Drift Analysis (EV-OP-004) | `automated-evidence-package.md` § 3.5 Operational & Monitoring Evidence | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Deployment, Change & Maintenance Log (EV-OP-006) | `automated-evidence-package.md` § 3.5 Operational & Monitoring Evidence | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Incident Summary (if any) | `governance-review-template.md` § 5.2 Significant Events & Incidents | [Y/N] | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| System Health Assessment | `governance-review-template.md` § 5.1 Key Metrics | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Lifecycle Decision (continue, iterate, retrain or retire) | `governance-review-template.md` § 7. Decisions Required | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Final Report & Lessons Learned | `governance-review-template.md` § 5. Current Period Summary; `governance-review-template.md` § 10. Review Notes & Discussion Summary | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |
| Updated Risk Register | `risk-register.md` § 5. Risk Register | Y | [Y/N] | [File path/link] | [Complete/Partial/Missing] | [Notes] |

### Evidence Organization

[Provide centralized access to all deliverables and supporting evidence]

- **Primary Repository**: [Central location where all deliverables are stored]
- **Index/Manifest**: [Link to index of all gate review evidence]
- **Access Requirements**: [How to access: shared drive, system credentials, etc.]

---

## 4. Acceptance Criteria

*Instructions: Define measurable criteria that must be met for the phase to be approved to proceed. This section is customized per phase.*

### Acceptance Criteria Evaluation

*[Select the appropriate phase's acceptance criteria below]*

**PHASE 1 - Business Understanding Acceptance Criteria**

| Criterion ID | Criterion Description | Met [Y/N/P] | Measurement/Evidence | Notes |
|------------|----------------------|---------|-----------|-------|
| P1-AC-1 | Business objectives, success measures and constraints are documented and approved | [Y/N/P] | [How verified] | [Comments] |
| P1-AC-2 | Mission-Risk Profile is complete with risk assessment | [Y/N/P] | [Verification method] | [Comments] |
| P1-AC-3 | Governance scope is defined with clear boundaries | [Y/N/P] | [Method] | [Comments] |
| P1-AC-4 | All applicable standards identified and documented | [Y/N/P] | [Method] | [Comments] |
| P1-AC-5 | Stakeholder analysis complete and register maintained | [Y/N/P] | [Method] | [Comments] |
| P1-AC-6 | Initial risk register contains minimum 10 identified risks | [Y/N/P] | [Risk count and severity] | [Comments] |
| P1-AC-7 | Project team assembled with required competencies | [Y/N/P] | [Team roster verification] | [Comments] |
| P1-AC-8 | Communication plan addresses all stakeholder groups | [Y/N/P] | [Plan review] | [Comments] |
| P1-AC-9 | Project plan covers the remaining phases | [Y/N/P] | [Task board review] | [Comments] |
| P1-AC-10 | Business, data and execution feasibility support a go decision | [Y/N/P] | [Feasibility answers in the decision rationale] | [Comments] |
| P1-AC-11 | The personal information question is answered with a reason | [Y/N/P] | [`statement-of-applicability-iso27701.md` section 1] | [Comments] |
| P1-AC-12 | Every control marked not applicable has a written reason | [Y/N/P] | [`statement-of-applicability.md` section 7, `statement-of-applicability-iso27001.md` section 3, `statement-of-applicability-iso27701.md` section 6] | [Comments] |

**PHASE 2 - Data Understanding Acceptance Criteria**

| Criterion ID | Criterion Description | Met [Y/N/P] | Measurement/Evidence | Notes |
|------------|----------------------|---------|-----------|-------|
| P2-AC-1 | Data sources identified and assessed (min. 80% quality) | [Y/N/P] | [Quality assessment results] | [Comments] |
| P2-AC-2 | Data governance controls implemented and tested | [Y/N/P] | [Control testing evidence] | [Comments] |
| P2-AC-3 | Privacy compliance measures in place and documented | [Y/N/P] | [PIA completion, controls evidence] | [Comments] |
| P2-AC-4 | Data quality baseline established (target metrics met) | [Y/N/P] | [Quality metrics, baseline data] | [Comments] |
| P2-AC-5 | Training, validation and test data requirements specified | [Y/N/P] | [Specification review] | [Comments] |
| P2-AC-6 | Data access controls implemented and roles assigned | [Y/N/P] | [Access control testing] | [Comments] |
| P2-AC-7 | Every item in the data inventory is marked customer-owned Yes or No, with the reason | [Y/N/P] | [Data inventory review] | [Comments] |

**PHASE 3 - Data Preparation Acceptance Criteria**

| Criterion ID | Criterion Description | Met [Y/N/P] | Measurement/Evidence | Notes |
|------------|----------------------|---------|-----------|-------|
| P3-AC-1 | Data selection documented, with reasons for inclusion and exclusion | [Y/N/P] | [Documentation review] | [Comments] |
| P3-AC-2 | Data cleaned and transformed per the preparation plan | [Y/N/P] | [Pipeline quality gate results] | [Comments] |
| P3-AC-3 | Training dataset prepared per specification | [Y/N/P] | [Dataset specification validation] | [Comments] |
| P3-AC-4 | Test dataset prepared with representative distribution | [Y/N/P] | [Test set analysis] | [Comments] |
| P3-AC-5 | Data labels meet quality targets (if applicable) | [Y/N/P] | [Labeling quality metrics] | [Comments] |
| P3-AC-6 | Data lineage and provenance documented | [Y/N/P] | [Documentation review] | [Comments] |

**PHASE 4 - Model Development Acceptance Criteria**

| Criterion ID | Criterion Description | Met [Y/N/P] | Measurement/Evidence | Notes |
|------------|----------------------|---------|-----------|-------|
| P4-AC-1 | Model architecture justified and documented | [Y/N/P] | [Architecture review] | [Comments] |
| P4-AC-2 | Test and validation design documented | [Y/N/P] | [Test plan review] | [Comments] |
| P4-AC-3 | Model training completed with results documented | [Y/N/P] | [Training results, logs] | [Comments] |
| P4-AC-4 | Initial performance meets minimum thresholds | [Y/N/P] | [Performance metrics] | [Comments] |
| P4-AC-5 | Model versioning system implemented and versions recorded | [Y/N/P] | [Version record review] | [Comments] |
| P4-AC-6 | Model artifacts secured per security requirements | [Y/N/P] | [Security control testing] | [Comments] |
| P4-AC-7 | Model card/technical report completed | [Y/N/P] | [Document review] | [Comments] |
| P4-AC-8 | Key hyperparameters documented and justified | [Y/N/P] | [Documentation review] | [Comments] |
| P4-AC-9 | Code review and quality checks completed | [Y/N/P] | [Code review findings] | [Comments] |
| P4-AC-10 | Bias mitigation strategies documented and tested | [Y/N/P] | [Bias assessment] | [Comments] |

**PHASE 5 - Model Evaluation Acceptance Criteria**

| Criterion ID | Criterion Description | Met [Y/N/P] | Measurement/Evidence | Notes |
|------------|----------------------|---------|-----------|-------|
| P5-AC-1 | Performance testing complete across all metrics | [Y/N/P] | [Test results] | [Comments] |
| P5-AC-2 | Model performance meets acceptance criteria and the Phase 1 success measures | [Y/N/P] | [Metric comparison to criteria] | [Comments] |
| P5-AC-3 | Fairness assessment completed for protected groups | [Y/N/P] | [Fairness metrics] | [Comments] |
| P5-AC-4 | Robustness testing completed (adversarial scenarios) | [Y/N/P] | [Test results] | [Comments] |
| P5-AC-5 | Model interpretability demonstrated | [Y/N/P] | [Explainability report] | [Comments] |
| P5-AC-6 | All acceptance criteria met or risk accepted | [Y/N/P] | [Gap analysis] | [Comments] |
| P5-AC-7 | Model approval recommended by review committee | [Y/N/P] | [Approval recommendation] | [Comments] |

**PHASE 6 - Operationalization Acceptance Criteria**

| Criterion ID | Criterion Description | Met [Y/N/P] | Measurement/Evidence | Notes |
|------------|----------------------|---------|-----------|-------|
| P6-AC-1 | Deployment plan executed successfully | [Y/N/P] | [Deployment verification] | [Comments] |
| P6-AC-2 | Production environment validated and ready | [Y/N/P] | [Infrastructure validation] | [Comments] |
| P6-AC-3 | System performance meets SLAs and remains within acceptable range | [Y/N/P] | [Performance monitoring data] | [Comments] |
| P6-AC-4 | Monitoring and alerting operational | [Y/N/P] | [Monitoring system validation] | [Comments] |
| P6-AC-5 | Performance drift within defined threshold | [Y/N/P] | [Drift analysis] | [Comments] |
| P6-AC-6 | User training completed for all operators | [Y/N/P] | [Training records] | [Comments] |
| P6-AC-7 | Incident response procedures tested | [Y/N/P] | [Incident drill results] | [Comments] |
| P6-AC-8 | Runbooks and documentation accessible to operations | [Y/N/P] | [Operational readiness review] | [Comments] |
| P6-AC-9 | Maintenance activities documented and completed | [Y/N/P] | [Deployment, change and maintenance log review] | [Comments] |
| P6-AC-10 | No critical issues, or all have documented workarounds | [Y/N/P] | [Issue log review] | [Comments] |
| P6-AC-11 | No unresolved critical security issues | [Y/N/P] | [Security incident log] | [Comments] |
| P6-AC-12 | System health assessment completed | [Y/N/P] | [Key metrics review] | [Comments] |
| P6-AC-13 | Lifecycle decision documented (continue/iterate/retrain/retire) | [Y/N/P] | [Recorded decision] | [Comments] |
| P6-AC-14 | Regulatory compliance maintained | [Y/N/P] | [Compliance verification] | [Comments] |

### Acceptance Criteria Summary

| Criterion Status | Count | Percentage | Risk Level |
|-----------------|-------|-----------|-----------|
| Met (Y) | [Count] | [%] | [Low/Medium/High] |
| Partially Met (P) | [Count] | [%] | [Low/Medium/High] |
| Not Met (N) | [Count] | [%] | [Low/Medium/High] |
| **Total** | [Count] | [100%] | [Overall risk] |

---

## 5. Findings & Required Corrective Actions

*Instructions: Document any findings from the gate review—observations that do not meet criteria or raise concerns. Assign corrective actions with owners and due dates.*

### Findings Summary

| Finding ID | Description | Severity | Category | Assigned To | Due Date | Status | Notes |
|-----------|------------|----------|----------|------------|----------|--------|-------|
| F-[Phase]-001 | [Description of finding] | [Critical/High/Medium/Low] | [Performance/Risk/Compliance/Other] | [Owner name] | [YYYY-MM-DD] | [Open/In Progress/Closed] | [Comments] |
| F-[Phase]-002 | [Finding description] | [Severity] | [Category] | [Owner] | [Date] | [Status] | [Notes] |

### Critical Findings

*[High and Critical severity findings require immediate attention]*

| Finding ID | Title | Impact | Required Action | Deadline |
|-----------|-------|--------|-----------------|----------|
| [ID] | [Title] | [What's at risk] | [Action required] | [Date] |

### Corrective Action Plan

[For each significant finding, provide:]

- **Root Cause Analysis**: [What caused the issue?]
- **Corrective Action**: [Specific action to address the root cause]
- **Timeline**: [When will this be completed?]
- **Verification Method**: [How will we verify it's fixed?]
- **Responsible Owner**: [Who is accountable?]

---

## 6. Residual Risks & Deviations Accepted

*Instructions: Document any risks or deviations from standard processes that are accepted to proceed to the next phase. This requires explicit approval from authority.*

### Residual Risks

*[Risks that cannot be fully mitigated but are accepted to proceed]*

| Risk ID | Risk Description | Risk Domain | Likelihood | Impact | Risk Level | Mitigation Strategy | Accepted By | Date | Conditions |
|---------|-----------------|------------|-----------|--------|-----------|-------------------|-------------|------|-----------|
| RR-[Phase]-001 | [Risk description] | [Domain] | [H/M/L] | [H/M/L] | [H/M/L] | [Mitigation approach] | [Authority] | [Date] | [Conditions for acceptance] |
| RR-[Phase]-002 | [Risk] | [Domain] | [Likelihood] | [Impact] | [Level] | [Mitigation] | [Authority] | [Date] | [Conditions] |

### Accepted Deviations from Standard Process

*[Cases where the project deviates from governance standards but is approved to continue]*

| Deviation ID | Standard/Policy | Deviation Description | Justification | Impact | Accepted By | Date | Mitigation |
|-------------|-----------------|----------------------|---------------|--------|-------------|------|-----------|
| DEV-[Phase]-001 | [Which standard/policy] | [How does project deviate] | [Why is deviation necessary] | [What's the impact] | [Authority] | [Date] | [How risk is mitigated] |

### Approval for Risk/Deviation Acceptance

[Document explicit approval to proceed with residual risks and deviations]

| Risk/Deviation | Accepted By [Name/Role] | Date | Signature | Conditions/Contingencies |
|---|---|---|---|---|
| [ID and title] | [Authority name] | [Date] | [Signature] | [Any conditions on acceptance] |

---

## 7. Decision & Leadership Sign-Off

*Instructions: Document the gate review decision. This is the formal approval or conditional approval to proceed to the next phase.*

### Gate Review Decision

**DECISION: [Approved / Conditionally Approved / Not Approved]**

*Instructions: Select one:*

- **Approved**: Phase meets all acceptance criteria and is approved to proceed to next phase.
- **Conditionally Approved**: Phase may proceed to next phase conditional on satisfying documented conditions before full phase completion.
- **Not Approved**: Phase does not meet acceptance criteria; remediation required before proceeding.

### Decision Rationale

[Provide brief explanation of the decision, particularly if conditional or not approved]

[Rationale statement: 1-2 paragraphs explaining the decision, key factors, and any conditions]

*[Gate 1 only: answer all three. Any "No" needs a condition below or a Not Approved decision.]*

- **Business feasibility**: [Yes/No: is the problem worth solving, and does it need AI? Why?]
- **Data feasibility**: [Yes/No: is enough suitable data available and permitted for this use? Why?]
- **Execution feasibility**: [Yes/No: can this team build, deploy and support it with the time, skills and technology it has? Why?]

### Conditions for Approval (if Conditionally Approved)

*[If Conditionally Approved, list specific conditions that must be met]*

| Condition ID | Condition Description | Due Date | Verification Method | Verified By |
|------------|----------------------|----------|-------------------|------------|
| C-[Phase]-001 | [Specific condition that must be met to finalize approval] | [YYYY-MM-DD] | [How will we verify this is complete?] | [Who validates?] |
| C-[Phase]-002 | [Condition] | [Date] | [Verification method] | [Verifier] |

### Leadership Sign-Off & Approval Authority

*Instructions: Document formal approval from those with authority to make the gate decision. All signatories must confirm understanding of findings and conditions.*

| Name | Title/Role | Organization | Decision | Date Reviewed | Date Approved | Signature | Comments |
|------|-----------|--------------|----------|--------------|---------------|-----------|----------|
| [Name] | [Title, e.g., Project Sponsor] | [Org] | [Approved/Conditionally Approved/Not Approved] | [Date] | [Date] | [Signature] | [Any specific comments] |
| [Name] | Security & Compliance Officer (required at every gate) | [Org] | [Decision] | [Date] | [Date] | [Signature] | [Comments] |
| [Name] | [Title, e.g., Governance Lead] | [Org] | [Decision] | [Date] | [Date] | [Signature] | [Comments] |
| [Name] | [Title, e.g., Risk Lead] | [Org] | [Decision] | [Date] | [Date] | [Signature] | [Comments] |

### Authority Confirmation

*[Each decision-maker confirms they have reviewed all materials and understand implications of the decision]*

I/We confirm that:
- [ ] I have reviewed all gate review materials and supporting evidence
- [ ] I understand the acceptance criteria and how the phase performed against them
- [ ] I am aware of all findings, residual risks, and accepted deviations
- [ ] I have authority to make this decision
- [ ] My signature represents formal approval/conditional approval/rejection

---

## 8. Archival Instructions

*Instructions: Document how gate review artifacts will be preserved for audit, compliance, and organizational memory.*

### Archival Location & Structure

[Document where and how gate review materials are archived]

| Material Type | Primary Archive Location | Backup Location | Retention Period | Access Control |
|--------------|--------------------------|-----------------|------------------|-----------------|
| Gate Review Document | [Path in document repository] | [Secondary storage] | [Years] | [Who can access] |
| Supporting Evidence | [Path] | [Backup] | [Retention] | [Access] |
| Test Results | [Path] | [Backup] | [Retention] | [Access] |
| Approval Documents | [Path] | [Backup] | [Retention] | [Access] |

### Evidence Index

[Create an index that cross-references all gate review materials]

```
Gate Review Index
├── 01_Gate_Review_Document
├── 02_Deliverables_Evidence
│   ├── Business_Objectives
│   ├── Risk_Register
│   ├── Governance_Documents
│   └── [Phase-specific deliverables]
├── 03_Test_Results
├── 04_Findings_and_Corrective_Actions
├── 05_Approvals_and_Sign-offs
└── 06_Meeting_Minutes
```

### Retention Requirements

| Document Type | Retention Period | Regulatory Justification | Destruction Method |
|---------------|-----------------|------------------------|--------------------|
| Gate Review Document | [Years] | [Why this long] | [How destroyed when expired] |
| Supporting Evidence | [Years] | [Regulatory requirement] | [Method] |
| Approvals | [Years] | [Compliance requirement] | [Method] |

### Access Control & Confidentiality

[Document any access restrictions or confidentiality requirements for archived materials]

- Access Control Level: [Public / Internal / Restricted / Highly Restricted]
- Who May Access: [List roles/people authorized to access]
- Need-to-Know Requirements: [Any special conditions for access]
- Confidentiality Classification: [If sensitive, indicate classification]

### Compliance & Audit Trail

[Ensure archival supports compliance and audit requirements]

- **Audit Trail Maintained**: [Yes/No] - [Who maintains, how accessed]
- **Change Log**: [Link to change tracking if materials are updated]
- **Version Control**: [How versions are tracked and stored]

---

## Standards Alignment & Traceability

*Instructions: Document how this phase gate review satisfies applicable standards.*

### CPMAI Phase Gate Alignment

- **CPMAI Methodology**: This gate review constitutes the formal phase gate required by CPMAI methodology at the completion of [Phase Name].
- **Phase Completion Criteria**: Gate review validates all required deliverables and acceptance criteria for the phase.
- **Governance Touchpoint**: Gate review is a key governance touchpoint for decision-making and phase progression.

### ISO 42001 Alignment

- **Clause 8.1 (Operational planning and control)**: Each gate review checks planned work against set criteria before the project moves on. Its results feed the management review (Clause 9.3).

### NIST AI RMF Alignment

- **GOVERN Function**: Gate review demonstrates organizational governance of AI system through structured reviews and decision-making.
- **Cross-cutting Practices**: Review validates risk management and compliance across lifecycle phases.

---

## Revision History

| Version | Date | Author/Agent | Change Description | Status |
|---------|------|-------------|-------------------|--------|
| 1.0 | [YYYY-MM-DD] | [Name] | Initial phase gate review | [Draft/Approved] |

---

## Meeting Minutes & Additional Notes

*Instructions: Capture meeting notes, discussions, and any additional context from the gate review.*

### Gate Review Meeting Notes

**Date & Time**: [YYYY-MM-DD, HH:MM-HH:MM]
**Location**: [Virtual/In-Person, meeting location]
**Attendees**: [List of people who attended]

#### Key Discussion Points

1. [Discussion topic and outcome]
2. [Discussion point]
3. [Discussion point]

#### Questions & Answers

[Record any significant Q&A from the meeting]

#### Action Items from Discussion

[Any action items beyond the formal corrective actions already documented]

---

## Approvals & Final Sign-Off

| Role | Name | Signature | Date | Status |
|------|------|-----------|------|--------|
| Gate Review Facilitator | [Name] | [Signature] | [YYYY-MM-DD] | [Approved/Other] |
| Project Sponsor | [Name] | [Signature] | [YYYY-MM-DD] | [Approved/Other] |
| Security & Compliance Officer | [Name] | [Signature] | [YYYY-MM-DD] | [Approved/Other] |

---

**End of Phase Gate Review Template**
