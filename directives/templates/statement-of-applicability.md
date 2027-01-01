# Statement of Applicability (SoA) Template

## Document Metadata

| Field | Value |
|-------|-------|
| Document ID | SoA-[YYYYMMDD]-[ProjectCode] |
| Document Title | Statement of Applicability for [AI System Name] |
| Version | 1.0 |
| Date Created | [Enter creation date: YYYY-MM-DD] |
| Last Updated | [Enter last update date: YYYY-MM-DD] |
| Author/Agent | [Enter name/agent identifier responsible for creation] |
| Responsible Owner | [Enter owner name and organization] |
| Document Status | [Draft / Review / Approved / Active / Archived] |
| Governance Phase | Phase 1 - Business Understanding |
| Applicable Standards | ISO 42001 Clause 6.1.3, NIST SP 800-53 CA-2, NIST AI RMF GOVERN-1 |

---

## 1. Document Purpose

*Instructions: Explain the purpose of the Statement of Applicability. This document determines which governance controls and requirements apply to the AI system and why.*

[Enter purpose statement. Describe how the SoA will be used in governance decision-making and control implementation planning.]

### Intended Use

[Clarify how the SoA is used:
- To justify control inclusion or exclusion
- To establish baseline control requirements
- To align governance with applicable standards
- To guide control implementation prioritization
- To document evidence of governance decisions]

### Target Audience

[Document who uses this SoA: governance teams, auditors, compliance officers, project teams, leadership]

---

## 2. Scope Reference

*Instructions: Reference the Governance Scope Statement. Ensure consistency between SoA applicability decisions and governance scope.*

### Governance Scope Statement Reference

| Element | Reference |
|---------|-----------|
| Document ID | [Link to Governance Scope Statement] |
| System Name | [AI system covered by this SoA] |
| System Scope | [Brief description of in-scope systems and processes] |
| Applicable Standards | [Standards applicable to this system] |
| Governance Phase | [CPMAI phases covered] |

### Key Scope Boundaries

[Briefly state key boundaries established in the Governance Scope Statement that affect control applicability. Include:]
- Systems in scope vs. out of scope
- Data types covered
- Organizational units included
- Geographic/jurisdictional boundaries
- Regulatory/industry context

---

## 3. Control Applicability Matrix - ISO/IEC 42001:2023 Annex A

*Instructions: All 38 controls in Annex A (A.2 to A.10) are listed below, with the number and title the standard gives them. The control text is in the published standard. The clauses of the standard (4 to 10) are requirements, so they are not listed here.*

- **Met by** says who proves the control. **Builder**: the template does it in every project. **Company**: the company's own management system covers it. **Project**: this project proves it by filling in the form named.
- **Applicable** starts at Yes for every control. Change it to No only with a written reason in section 7.
- **Why it applies** starts at Baseline: the project applies every control in the standard's list unless it can show that one is not needed. Replace Baseline with the risk ID, law, contract clause or customer requirement when one of them calls for the control.
- **State** is In place, Partly in place or Planned. Never write In place for a control that is not working yet. For a Company control, copy the state from the company's own record.
- **Record that proves it** names the blank form. Replace it with the path of the filled-in copy. Forms are in `directives/templates/` unless a folder is given. "No form yet" means the template has no form for that part, so name the project's own record.
- The Builder rows describe the template this project came from. Where a Builder row also names a form, fill the form in for the application. The Security & Compliance Officer confirms each row at Gate 1.
- **A.6.2.8** is Partly in place because the Builder logs only its own task runs. The application needs its own event log, described in `telemetry-configuration.md`.

### 3.1 A.2 Policies related to AI

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.2.2 | AI policy | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| A.2.3 | Alignment with other organizational policies | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| A.2.4 | Review of the AI policy | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |

### 3.2 A.3 Internal organization

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.3.2 | AI roles and responsibilities | Builder | Yes | Baseline | In place | `.agent/AGENT-ROSTER.md`; `subagents/install-config.json` |
| A.3.3 | Reporting of concerns | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |

### 3.3 A.4 Resources for AI systems

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.4.2 | Resource documentation | Project | Yes | Baseline | [In place / Partly in place / Planned] | `orchestration/system-spec-template.md` § B. Architecture Specification |
| A.4.3 | Data resources | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 1. Data Inventory |
| A.4.4 | Tooling resources | Builder | Yes | Baseline | In place | `subagents/specialization-ownership-map.json`; `subagents/install-config.json` |
| A.4.5 | System and computing resources | Project | Yes | Baseline | [In place / Partly in place / Planned] | `orchestration/system-spec-template.md` § Technology Stack |
| A.4.6 | Human resources | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |

### 3.4 A.5 Assessing impacts of AI systems

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.5.2 | AI system impact assessment process | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| A.5.3 | Documentation of AI system impact assessments | Project | Yes | Baseline | [In place / Partly in place / Planned] | `ai-impact-assessment.md` |
| A.5.4 | Assessing AI system impact on individuals or groups of individuals | Project | Yes | Baseline | [In place / Partly in place / Planned] | `ai-impact-assessment.md` § 3. Effects on People and Groups |
| A.5.5 | Assessing societal impacts of AI systems | Project | Yes | Baseline | [In place / Partly in place / Planned] | `ai-impact-assessment.md` § 4. Effects on Society |

### 3.5 A.6 AI system life cycle

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.6.1.2 | Objectives for responsible development of AI system | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| A.6.1.3 | Processes for responsible AI system design and development | Builder | Yes | Baseline | In place | `directives/structural-integrity-protocol.md`; `phase-gate-review.md` |
| A.6.2.2 | AI system requirements and specification | Project | Yes | Baseline | [In place / Partly in place / Planned] | `orchestration/system-spec-template.md` § A. System Overview |
| A.6.2.3 | Documentation of AI system design and development | Project | Yes | Baseline | [In place / Partly in place / Planned] | `architecture-decision-record.md` § 3. Decision; `implementation-plan.md` |
| A.6.2.4 | AI system verification and validation | Builder | Yes | Baseline | In place | `orchestration/task-schema.md`; `phase-gate-review.md` § 4. Acceptance Criteria |
| A.6.2.5 | AI system deployment | Builder | Yes | Baseline | In place | `automation/gatekeeper.py`; `go-no-go-recommendation.md` § 8. Sign-Off & Authorization |
| A.6.2.6 | AI system operation and monitoring | Project | Yes | Baseline | [In place / Partly in place / Planned] | `operational-monitoring-plan.md`; `telemetry-configuration.md` |
| A.6.2.7 | AI system technical documentation | Project | Yes | Baseline | [In place / Partly in place / Planned] | `automated-evidence-package.md` § 3.4 Model Development Evidence; `ai-system-user-guide.md` § 9. Technical Documentation |
| A.6.2.8 | AI system recording of event logs | Builder | Yes | Baseline | Partly in place | `automation/governed_factory.py`; `telemetry-configuration.md` § 4. Telemetry Points Inventory |

### 3.6 A.7 Data for AI systems

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.7.2 | Data for development and enhancement of AI system | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md`; `data-lineage-record.md` |
| A.7.3 | Acquisition of data | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-lineage-record.md` § 2. Source Documentation |
| A.7.4 | Quality of data for AI systems | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 2. Data Quality Assessment |
| A.7.5 | Data provenance | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-lineage-record.md` § 3. Transformation Pipeline; `data-lineage-record.md` § 4. Version History |
| A.7.6 | Data preparation | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-lineage-record.md` § 3.2 Detailed Transformation Steps |

### 3.7 A.8 Information for interested parties of AI systems

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.8.2 | System documentation and information for users | Project | Yes | Baseline | [In place / Partly in place / Planned] | `ai-system-user-guide.md` |
| A.8.3 | External reporting | Project | Yes | Baseline | [In place / Partly in place / Planned] | `ai-system-user-guide.md` § 7. Report a Problem |
| A.8.4 | Communication of incidents | Project | Yes | Baseline | [In place / Partly in place / Planned] | `incident-response-plan.md` § 6.2 External Communications |
| A.8.5 | Information for interested parties | Project | Yes | Baseline | [In place / Partly in place / Planned] | `governance-scope-statement.md` § 6. Stakeholder Register; `governance-scope-statement.md` § Stakeholder Communication Plan |

### 3.8 A.9 Use of AI systems

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.9.2 | Processes for responsible use of AI systems | Builder | Yes | Baseline | In place | `orchestration/OPERATING.md`; `directives/structural-integrity-protocol.md` |
| A.9.3 | Objectives for responsible use of AI system | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| A.9.4 | Intended use of the AI system | Project | Yes | Baseline | [In place / Partly in place / Planned] | `ai-system-user-guide.md` § 2. Intended Use; `mission-risk-profile.md` § 3.2 Purpose & Intended Use |

### 3.9 A.10 Third-party and customer relationships

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| A.10.2 | Allocating responsibilities | Project | Yes | Baseline | [In place / Partly in place / Planned] | `governance-scope-statement.md` § 4.2 Governance Roles & Project Team; `reciprocity-inheritance-register.md` § 2. Inheritance Sources |
| A.10.3 | Suppliers | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| A.10.4 | Customers | Project | Yes | Baseline | [In place / Partly in place / Planned] | `standards-crosswalk-matrix.md` § Customer Requirements |

---

## 4. Control Applicability Matrix - NIST SP 800-53 Control Families

*Instructions: Document applicability of NIST SP 800-53 security and privacy control families. Group by family.*

### 4.1 Access Control (AC)

| Control ID | Control Name | Applicable [Y/N] | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| AC-2 | Account Management | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| AC-3 | Access Enforcement | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| AC-6 | Least Privilege | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional AC controls] | | | | | | |

### 4.2 Audit and Accountability (AU)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| AU-2 | Audit Events | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| AU-6 | Audit Review and Analysis | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional AU controls] | | | | | | |

### 4.3 Security Assessment and Authorization (CA)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| CA-2 | Security Assessments | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| CA-7 | Continuous Monitoring | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional CA controls] | | | | | | |

### 4.4 Configuration Management (CM)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| CM-3 | Configuration Change Control | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional CM controls] | | | | | | |

### 4.5 Identification and Authentication (IA)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| IA-2 | Authentication | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional IA controls] | | | | | | |

### 4.6 Incident Response (IR)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| IR-1 | Incident Response Policy | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| IR-4 | Incident Handling | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional IR controls] | | | | | | |

### 4.7 System and Communications Protection (SC)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| SC-7 | Boundary Protection | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional SC controls] | | | | | | |

### 4.8 System and Information Integrity (SI)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| SI-4 | Information System Monitoring | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional SI controls] | | | | | | |

### 4.9 Privacy-Related Controls (from NIST SP 800-53B)

| Control ID | Control Name | Applicable | Justification | Status | Owner | Evidence |
|-----------|---|---|---|---|---|---|
| PT-1 | Privacy Notice | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| PT-2 | Privacy Act Statement | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |
| [Additional privacy controls] | | | | | | |

---

## 5. Control Applicability Matrix - CSRMC Elements

*Instructions: Document applicability of DoD CSRMC core artifacts and practices.*

| CSRMC Element | Element Name | Applicable [Y/N] | Justification | Status | Owner | Evidence |
|-------------|---|---|---|---|---|---|
| MRP | Mission-Risk Profile | Y | Core governance artifact | [Status] | [Role] | [Link to MRP] |
| Govenance Scope | Governance Scope Statement | Y | Establishes governance framework | [Status] | [Role] | [Link] |
| Phase Gates | Phase Gate Reviews | Y | Required for lifecycle governance | [Status] | [Role] | [Template/examples] |
| Risk Register | Continuous Risk Register | Y | Documents and tracks risks | [Status] | [Role] | [Link] |
| Control Implementation | Control Implementation Plan | Y | Tracks control deployment | [Status] | [Role] | [Plan] |
| Incident Response | Incident Response Plan | Y | Manages governance incidents | [Status] | [Role] | [Plan] |
| [CSRMC Element] | [Name] | [Y/N] | [Justification] | [Status] | [Role] | [Evidence] |

---

## 6. Control Applicability Matrix - NIST AI RMF Functions

*Instructions: Document how this SoA addresses NIST AI RMF core functions and categories.*

| NIST AI RMF Function | Category | Applicable [Y/N] | Governance Touchpoint | Implementation Status | Owner | Evidence |
|---------------------|----------|---|---|---|---|---|
| GOVERN | GOVERN-1: Policy, Governance, & Oversight | Y | Mission-Risk Profile, Governance Scope Statement | [Status] | [Role] | [Documentation] |
| GOVERN | GOVERN-2: Institutional Policies & Accountability | Y | Governance structure, decision authority | [Status] | [Role] | [Policies] |
| MAP | MAP-1: Risk Identification & Analysis | Y | Risk Assessment, Control Mapping | [Status] | [Role] | [Risk register] |
| MEASURE | MEASURE-1: Model Testing & Performance | Y | Model Evaluation phase | [Status] | [Role] | [Test plans] |
| [Function] | [Category] | [Y/N] | [Touchpoint] | [Status] | [Role] | [Evidence] |

---

## 7. Exclusion Justifications

*Instructions: Provide detailed rationale for any controls or standards that are determined NOT applicable. This demonstrates rigorous governance decision-making.*

### Controls Excluded from Scope

[If any controls from standards are not applicable, document exclusions here with detailed justification.]

| Control ID | Control Name | Standard | Reason for Exclusion | Accepted By | Date |
|-----------|---|---|---|---|---|
| [Control ID] | [Control name] | [Standard] | [Detailed explanation of why not applicable to this AI system] | [Authority name] | [Date] |

### Standards Not Fully Adopted

[If any applicable standards are only partially adopted, explain why.]

| Standard | Partial Adoption Reason | Specific Controls Excluded | Justification |
|----------|----------------------|--------------------------|---------------|
| [Standard name] | [Why not fully adopted] | [List of excluded controls] | [Explanation] |

---

## 8. Review & Update Triggers

*Instructions: Document conditions that require update and review of the SoA. Regular review ensures ongoing applicability.*

### Scheduled Reviews

| Review Type | Frequency | Next Review Date | Responsible Role |
|------------|-----------|-----------------|-----------------|
| Standard Review | [Annually/Semi-annually/Quarterly] | [Date] | [Role] |
| Standards Update Review | [As standards change] | [Date] | [Role] |

### Update Triggers

*Instructions: List events that trigger immediate SoA review and update:*

- [ ] Change in applicable regulations or regulatory environment
- [ ] Change in AI system scope, purpose, or capabilities
- [ ] Publication of new or updated governance standards (ISO 42001, NIST AI RMF, etc.)
- [ ] Change in organizational risk tolerance or governance approach
- [ ] Change in data sources or data sensitivity classification
- [ ] Integration with new critical systems
- [ ] Governance audit findings
- [ ] Regulatory examination findings
- [ ] Incident related to control gap or applicability
- [ ] Change in organizational structure affecting governance
- [ ] Other: [Specify]

---

## 9. Standards Alignment & Traceability

*Instructions: Document how this SoA satisfies applicable governance standards.*

### ISO 42001 Alignment

- **Clause 6.1.3 (AI risk treatment)**: This SoA document determines applicable controls for the AI management system, satisfying ISO 42001 requirements for control selection and applicability.
- **Clause 6.2 (AI objectives and planning to achieve them)**: Control applicability matrix supports the AI objectives by identifying the controls that apply.

### NIST SP 800-53 Alignment

- **CA-2 (Security Assessments)**: SoA documents assessed control applicability as part of security assessment process.
- **CA-7 (Continuous Monitoring)**: SoA supports continuous monitoring by defining baseline controls to monitor.

### NIST AI RMF Alignment

- **GOVERN-1**: SoA demonstrates governance policy implementation through documented control selection.
- **MEASURE-1**: SoA identifies controls for measuring AI system performance and risk.

### CSRMC Alignment

- **MRP Artifact**: SoA supports MRP by documenting controls to mitigate identified risks.
- **Governance Framework**: SoA core document in CSRMC governance framework.

---

## Revision History

| Version | Date | Author/Agent | Change Description | Status |
|---------|------|-------------|-------------------|--------|
| 1.0 | [YYYY-MM-DD] | [Name] | Initial creation | [Draft/Approved] |

---

## Approvals & Sign-Off

*Instructions: Document formal approval of the Statement of Applicability by authorized governance authorities.*

### Approval Authority

| Role | Name | Organization | Decision | Date | Signature |
|------|------|--------------|----------|------|-----------|
| Governance Lead | [Name] | [Org] | Approved / Conditionally Approved / Not Approved | [YYYY-MM-DD] | [Signature] |
| Security & Compliance Officer | [Name] | [Org] | Approved / Conditionally Approved / Not Approved | [YYYY-MM-DD] | [Signature] |
| Chief Risk Officer | [Name] | [Org] | Approved / Conditionally Approved / Not Approved | [YYYY-MM-DD] | [Signature] |

### Conditions for Approval (if Conditionally Approved)

[Document any conditions that must be met for full approval status.]

### Archival Information

- **Repository Location**: [Document management system path]
- **Backup Location**: [Secondary storage location]
- **Retention Period**: [Years]
- **Access Control**: [Public / Internal / Restricted]

---

**End of Statement of Applicability Template**
