# Statement of Applicability - ISO/IEC 27001:2022

## Document Metadata

| Field | Value |
|-------|-------|
| Document ID | SoA-27001-[YYYYMMDD]-[ProjectCode] |
| Version | 1.0 |
| Date Created | [YYYY-MM-DD] |
| Last Updated | [YYYY-MM-DD] |
| Author/Agent | [Name or agent] |
| Responsible Owner | [Name and organization] |
| Document Status | [Draft / In Review / Approved] |
| Governance Phase | Phase 1 - Business Understanding |
| Applicable Standards | ISO/IEC 27001:2022 Clause 6.1.3 (Information security risk treatment) |

---

## 1. Scope

| Element | Entry |
|---------|-------|
| System covered | [Name, as in the Governance Scope Statement] |
| Governance Scope Statement | [Link] |
| Company's own ISO 27001 Statement of Applicability | [Link, version and date] |

---

## 2. Controls

*Instructions: All 93 controls in Annex A are listed below, with the number and title the standard gives them. The control text is in the published standard.*

- **Met by** says who proves the control. **Builder**: the template does it in every project. **Company**: the company's own management system covers it. **Project**: this project proves it by filling in the form named.
- **Applicable** starts at Yes for every control. Change it to No only with a written reason in section 3.
- **Why it applies** starts at Baseline: the project applies every control in the standard's list unless it can show that one is not needed. Replace Baseline with the risk ID, law, contract clause or customer requirement when one of them calls for the control.
- **State** is In place, Partly in place or Planned. Never write In place for a control that is not working yet. For a Company control, copy the state from the company's own record.
- **Record that proves it** names the blank form. Replace it with the path of the filled-in copy. Forms are in `directives/templates/` unless a folder is given. "No form yet" means the template has no form for that part, so name the project's own record.
- The Builder rows describe the template this project came from. Where a Builder row also names a form, fill the form in for the application. The Security & Compliance Officer confirms each row at Gate 1.
- **Builder rows that are not fully in place**: 5.3, because one person can hold several roles and the agent runs with the operator's own access. 8.4, because branch protection is set by hand on each repository. 8.9 and 8.25, because nothing yet sets or checks the application's own configuration and secure development rules. 8.8, 8.28 and 8.29, because no security scans run yet.

### 2.1 Organizational controls

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| 5.1 | Policies for information security | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.2 | Information security roles and responsibilities | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.3 | Segregation of duties | Builder | Yes | Baseline | Partly in place | `automation/gatekeeper.py`; `orchestration/OPERATING.md` § The loop |
| 5.4 | Management responsibilities | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.5 | Contact with authorities | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.6 | Contact with special interest groups | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.7 | Threat intelligence | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.8 | Information security in project management | Builder | Yes | Baseline | In place | `directives/agent-activation-matrix.md`; `phase-gate-review.md` |
| 5.9 | Inventory of information and other associated assets | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 1. Data Inventory; `threat-model.md` § 3. Asset Inventory |
| 5.10 | Acceptable use of information and other associated assets | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.11 | Return of assets | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.12 | Classification of information | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 6.2 Encryption & Security Requirements by Data Classification |
| 5.13 | Labelling of information | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 1. Data Inventory |
| 5.14 | Information transfer | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 6.2 Encryption & Security Requirements by Data Classification; `data-lineage-record.md` § 10.2 Data Distribution |
| 5.15 | Access control | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 6. Data Access Controls; No form yet: application security plan |
| 5.16 | Identity management | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.17 | Authentication information | Project | Yes | Baseline | [In place / Partly in place / Planned] | No form yet: application security plan |
| 5.18 | Access rights | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 6.3 Audit Logging & Access Monitoring |
| 5.19 | Information security in supplier relationships | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.20 | Addressing information security within supplier agreements | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.21 | Managing information security in the information and communication technology (ICT) supply chain | Project | Yes | Baseline | [In place / Partly in place / Planned] | No form yet: software parts list |
| 5.22 | Monitoring, review and change management of supplier services | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.23 | Information security for use of cloud services | Project | Yes | Baseline | [In place / Partly in place / Planned] | `reciprocity-inheritance-register.md` § 2. Inheritance Sources |
| 5.24 | Information security incident management planning and preparation | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.25 | Assessment and decision on information security events | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.26 | Response to information security incidents | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.27 | Learning from information security incidents | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.28 | Collection of evidence | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.29 | Information security during disruption | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.30 | ICT readiness for business continuity | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.31 | Legal, statutory, regulatory and contractual requirements | Project | Yes | Baseline | [In place / Partly in place / Planned] | `governance-scope-statement.md` § 3. Applicable Standards & Regulatory Requirements |
| 5.32 | Intellectual property rights | Project | Yes | Baseline | [In place / Partly in place / Planned] | `THIRD_PARTY_LICENSES.md`; `data-lineage-record.md` § 2. Source Documentation |
| 5.33 | Protection of records | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.34 | Privacy and protection of personal identifiable information (PII) | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5. Privacy Impact Assessment (PIA) |
| 5.35 | Independent review of information security | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.36 | Compliance with policies, rules and standards for information security | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 5.37 | Documented operating procedures | Builder | Yes | Baseline | In place | `orchestration/OPERATING.md` |

### 2.2 People controls

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| 6.1 | Screening | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 6.2 | Terms and conditions of employment | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 6.3 | Information security awareness, education and training | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 6.4 | Disciplinary process | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 6.5 | Responsibilities after termination or change of employment | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 6.6 | Confidentiality or non-disclosure agreements | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 6.7 | Remote working | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 6.8 | Information security event reporting | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |

### 2.3 Physical controls

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| 7.1 | Physical security perimeters | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.2 | Physical entry | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.3 | Securing offices, rooms and facilities | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.4 | Physical security monitoring | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.5 | Protecting against physical and environmental threats | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.6 | Working in secure areas | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.7 | Clear desk and clear screen | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.8 | Equipment siting and protection | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.9 | Security of assets off-premises | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.10 | Storage media | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.11 | Supporting utilities | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.12 | Cabling security | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.13 | Equipment maintenance | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 7.14 | Secure disposal or re-use of equipment | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |

### 2.4 Technological controls

| Control | Title | Met by | Applicable | Why it applies | State | Record that proves it |
|---|---|---|---|---|---|---|
| 8.1 | User end point devices | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.2 | Privileged access rights | Project | Yes | Baseline | [In place / Partly in place / Planned] | No form yet: application security plan |
| 8.3 | Information access restriction | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 6.1 Roles & Access Levels |
| 8.4 | Access to source code | Builder | Yes | Baseline | Partly in place | `automation/gatekeeper.py`; `docs/handoff/repo-controls-checklist.md` |
| 8.5 | Secure authentication | Project | Yes | Baseline | [In place / Partly in place / Planned] | No form yet: application security plan |
| 8.6 | Capacity management | Project | Yes | Baseline | [In place / Partly in place / Planned] | `operational-monitoring-plan.md` § 4.4 Operational Metrics |
| 8.7 | Protection against malware | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.8 | Management of technical vulnerabilities | Builder | Yes | Baseline | Planned | No form yet: security scans |
| 8.9 | Configuration management | Builder | Yes | Baseline | Partly in place | `automation/vendor_digests.py`; `automation/control_audit.py`; No form yet: application security plan |
| 8.10 | Information deletion | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 7.2 Disposal Procedures |
| 8.11 | Data masking | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.4 De-identification & Masking |
| 8.12 | Data leakage prevention | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 6.3 Audit Logging & Access Monitoring |
| 8.13 | Information backup | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-lineage-record.md` § 8.3 Disaster Recovery; No form yet: application security plan |
| 8.14 | Redundancy of information processing facilities | Project | Yes | Baseline | [In place / Partly in place / Planned] | `orchestration/system-spec-template.md` § Non-Functional Requirements |
| 8.15 | Logging | Project | Yes | Baseline | [In place / Partly in place / Planned] | `telemetry-configuration.md` § 4. Telemetry Points Inventory |
| 8.16 | Monitoring activities | Project | Yes | Baseline | [In place / Partly in place / Planned] | `operational-monitoring-plan.md`; `telemetry-configuration.md` § 8. Security & Adversarial Monitoring |
| 8.17 | Clock synchronization | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.18 | Use of privileged utility programs | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.19 | Installation of software on operational systems | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.20 | Networks security | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.21 | Security of network services | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.22 | Segregation of networks | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.23 | Web filtering | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |
| 8.24 | Use of cryptography | Project | Yes | Baseline | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 6.2 Encryption & Security Requirements by Data Classification; No form yet: application security plan |
| 8.25 | Secure development life cycle | Builder | Yes | Baseline | Partly in place | `directives/structural-integrity-protocol.md`; `phase-gate-review.md`; No form yet: application security plan; No form yet: security scans |
| 8.26 | Application security requirements | Project | Yes | Baseline | [In place / Partly in place / Planned] | `orchestration/system-spec-template.md` § Non-Functional Requirements; No form yet: application security plan |
| 8.27 | Secure system architecture and engineering principles | Project | Yes | Baseline | [In place / Partly in place / Planned] | `architecture-decision-record.md`; `threat-model.md`; No form yet: application security plan |
| 8.28 | Secure coding | Builder | Yes | Baseline | Planned | No form yet: security scans |
| 8.29 | Security testing in development and acceptance | Builder | Yes | Baseline | Partly in place | `phase-gate-review.md` § 4. Acceptance Criteria; No form yet: security scans |
| 8.30 | Outsourced development | Project | Yes | Baseline | [In place / Partly in place / Planned] | `governance-scope-statement.md` § 4.2 Governance Roles & Project Team |
| 8.31 | Separation of development, test and production environments | Project | Yes | Baseline | [In place / Partly in place / Planned] | `orchestration/system-spec-template.md` § Technology Stack |
| 8.32 | Change management | Builder | Yes | Baseline | In place | `automation/gatekeeper.py`; `orchestration/OPERATING.md` § Gates |
| 8.33 | Test information | Project | Yes | Baseline | [In place / Partly in place / Planned] | `model-evaluation-report.md` § 2.2 Test Datasets |
| 8.34 | Protection of information systems during audit testing | Company | Yes | Baseline | [In place / Partly in place / Planned] | [Link to the company's own record] |

---

## 3. Controls Not Applicable

*Instructions: Add one line for every control marked No above. A control with no written reason stays applicable.*

| Control | Title | Reason it does not apply | Accepted by | Date |
|---------|-------|--------------------------|-------------|------|
| [Number] | [Title] | [Reason] | [Name and role] | [YYYY-MM-DD] |

---

## 4. Revision History

| Version | Date | Author/Agent | Change | Status |
|---------|------|--------------|--------|--------|
| 1.0 | [YYYY-MM-DD] | [Name] | Initial version | [Draft/Approved] |

---

## 5. Approvals

| Role | Name | Decision | Date | Signature |
|------|------|----------|------|-----------|
| Responsible Owner | [Name] | [Approved / Not Approved] | [YYYY-MM-DD] | [Signature] |
| Security & Compliance Officer | [Name] | [Approved / Not Approved] | [YYYY-MM-DD] | [Signature] |
| Project Sponsor | [Name] | [Approved / Not Approved] | [YYYY-MM-DD] | [Signature] |
