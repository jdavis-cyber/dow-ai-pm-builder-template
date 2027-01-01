# Statement of Applicability - ISO/IEC 27701:2025

## Document Metadata

| Field | Value |
|-------|-------|
| Document ID | SoA-27701-[YYYYMMDD]-[ProjectCode] |
| Version | 1.0 |
| Date Created | [YYYY-MM-DD] |
| Last Updated | [YYYY-MM-DD] |
| Author/Agent | [Name or agent] |
| Responsible Owner | [Name and organization] |
| Document Status | [Draft / In Review / Approved] |
| Governance Phase | Phase 1 - Business Understanding |
| Applicable Standards | ISO/IEC 27701:2025 Clause 6.1.3 (Privacy risk treatment) |

---

## 1. Personal Information Question

*Instructions: Answer this at Gate 1. Personal information is anything that identifies a person, alone or combined with something else, such as a name, an email address, an account ID or a photo. Include users, staff and anyone described in the data.*

| Question | Answer |
|----------|--------|
| Does the application collect, store, show or pass on personal information? | [Yes / No] |
| Reason for the answer | [What was checked, and what it showed] |
| Answered by | [Name and role] |
| Date | [YYYY-MM-DD] |

**If the answer is No**, stop here. Sections 2 to 6 stay blank. Answer again when the data, the users or the purpose change.

**If the answer is Yes**, continue, and fill in section 5 of `data-governance-documentation.md`.

---

## 2. Role

| Who decides why and how the personal information is used? | Role | Fill in |
|-----------------------------------------------------------|------|---------|
| [ ] The customer | Processor | Sections 4 and 5 |
| [ ] The company | Controller | Sections 3 and 5 |
| [ ] Each decides for part of it | Both | Sections 3, 4 and 5. Say which data falls under which role: [Explain] |

All 78 controls in Annex A are in sections 3 to 5, with the number and title the standard gives them. The control text is in the published standard. PII is the standard's short form for personal information.

- **Met by** says who proves the control. **Builder**: the template does it in every project. **Company**: the company's own management system covers it. **Project**: this project proves it by filling in the form named.
- **Applicable** starts at Yes for every control. Change it to No only with a written reason in the list of controls not applicable.
- **State** is In place, Partly in place or Planned. Never write In place for a control that is not working yet. For a Company control, copy the state from the company's own record.
- **Record that proves it** names the blank form. Replace it with the path of the filled-in copy. Forms are in `directives/templates/` unless a folder is given. "No form yet" means the template has no form for that part, so name the project's own record.
- The Builder rows describe the template this project came from. The Security & Compliance Officer confirms each one at Gate 1.
- Delete nothing. In the section for the role that does not apply, leave the rows as they are and write "Role does not apply" under the heading.

---

## 3. Controller Controls (Table A.1)

31 controls. They apply when the company decides how the personal information is used.

| Control | Title | Met by | Applicable | State | Record that proves it |
|---|---|---|---|---|---|
| A.1.2.2 | Identify and document purpose | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.2.3 | Identify lawful basis | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.2.4 | Determine when and how consent is to be obtained | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.2.5 | Obtain and record consent | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.2.6 | Privacy impact assessment | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.9 Assessment Result |
| A.1.2.7 | Contracts with PII processors | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.1.2.8 | Joint PII controller | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.1.2.9 | Records related to processing PII | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.1 Personal Information Inventory |
| A.1.3.2 | Determining and fulfilling obligations to PII principals | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.6 Individual Access & Amendment |
| A.1.3.3 | Determining information for PII principals | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.3.4 | Providing information to PII principals | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.3.5 | Providing mechanism to modify or withdraw consent | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.3.6 | Providing mechanism to object to PII processing | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.6 Individual Access & Amendment |
| A.1.3.7 | Access, correction or erasure | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.6 Individual Access & Amendment |
| A.1.3.8 | PII controllers' obligations to inform third parties | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.1.3.9 | Providing copy of PII processed | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.6 Individual Access & Amendment |
| A.1.3.10 | Handling requests | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.6 Individual Access & Amendment |
| A.1.3.11 | Automated decision making | Project | Yes | [In place / Partly in place / Planned] | `ai-impact-assessment.md` § 3. Effects on People and Groups |
| A.1.4.2 | Limit collection | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.4.3 | Limit processing | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.4.4 | Accuracy and quality | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 2. Data Quality Assessment |
| A.1.4.5 | PII minimization objectives | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.3 Authority, Purpose & Notice |
| A.1.4.6 | PII de-identification and deletion at the end of processing | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.4 De-identification & Masking; `data-governance-documentation.md` § 7.2 Disposal Procedures |
| A.1.4.7 | Temporary files | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 7.2 Disposal Procedures |
| A.1.4.8 | Retention | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 7.1 Retention Schedule |
| A.1.4.9 | Disposal | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 7.2 Disposal Procedures |
| A.1.4.10 | PII transmission controls | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.5 Safeguards |
| A.1.5.2 | Identify basis for PII transfer between jurisdictions | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.1.5.3 | Countries and international organizations to which PII can be transferred | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.1.5.4 | Records of transfer of PII | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.1.5.5 | Records of PII disclosure to third parties | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |

---

## 4. Processor Controls (Table A.2)

18 controls. They apply when the customer decides how the personal information is used.

| Control | Title | Met by | Applicable | State | Record that proves it |
|---|---|---|---|---|---|
| A.2.2.2 | Customer agreement | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.2.2.3 | Organization's purposes | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.2.2.4 | Marketing and advertising use | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.2.2.5 | Infringing instruction | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.2.2.6 | Customer obligations | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.2.2.7 | Records related to processing PII | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.1 Personal Information Inventory |
| A.2.3.2 | Comply with obligations to PII principals | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.6 Individual Access & Amendment |
| A.2.4.2 | Temporary files | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 7.2 Disposal Procedures |
| A.2.4.3 | Return, transfer or disposal of PII | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 7.2 Disposal Procedures |
| A.2.4.4 | PII transmission controls | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.5 Safeguards |
| A.2.5.2 | Basis for PII transfer between jurisdictions | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.2.5.3 | Countries and international organizations to which PII can be transferred | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.2.5.4 | Records of PII disclosures to third parties | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.2.5.5 | Notification of PII disclosure requests | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.2.5.6 | Legally binding PII disclosures | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.7 Disclosure, Sharing & Transfer |
| A.2.5.7 | Disclosure of subcontractors used to process PII | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.2.5.8 | Engagement of a subcontractor to process PII | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |
| A.2.5.9 | Change of subcontractor to process PII | Project | Yes | [In place / Partly in place / Planned] | `data-governance-documentation.md` § 5.2 Who Decides How the Information Is Used |

---

## 5. Shared Controls (Table A.3)

29 controls. They apply to both roles. Each one matches an ISO 27001 control, so the same record proves both. Check that the record covers personal information too.

| Control | Title | Met by | Applicable | State | Same as ISO 27001 | Record that proves it |
|---|---|---|---|---|---|---|
| A.3.3 | Policies for information security | Company | Yes | [In place / Partly in place / Planned] | 5.1 | [Link to the company's own record] |
| A.3.4 | Information security roles and responsibilities | Company | Yes | [In place / Partly in place / Planned] | 5.2 | [Link to the company's own record] |
| A.3.5 | Classification of information | Project | Yes | [In place / Partly in place / Planned] | 5.12 | `data-governance-documentation.md` § 6.2 Encryption & Security Requirements by Data Classification |
| A.3.6 | Labelling of information | Project | Yes | [In place / Partly in place / Planned] | 5.13 | `data-governance-documentation.md` § 1. Data Inventory |
| A.3.7 | Information transfer | Project | Yes | [In place / Partly in place / Planned] | 5.14 | `data-governance-documentation.md` § 6.2 Encryption & Security Requirements by Data Classification; `data-lineage-record.md` § 10.2 Data Distribution |
| A.3.8 | Identity management | Company | Yes | [In place / Partly in place / Planned] | 5.16 | [Link to the company's own record] |
| A.3.9 | Access rights | Project | Yes | [In place / Partly in place / Planned] | 5.18 | `data-governance-documentation.md` § 6.3 Audit Logging & Access Monitoring |
| A.3.10 | Addressing information security within supplier agreements | Company | Yes | [In place / Partly in place / Planned] | 5.20 | [Link to the company's own record] |
| A.3.11 | Information security incident management planning and preparation | Company | Yes | [In place / Partly in place / Planned] | 5.24 | [Link to the company's own record] |
| A.3.12 | Response to information security incidents | Company | Yes | [In place / Partly in place / Planned] | 5.26 | [Link to the company's own record] |
| A.3.13 | Legal, statutory, regulatory and contractual requirements | Project | Yes | [In place / Partly in place / Planned] | 5.31 | `governance-scope-statement.md` § 3. Applicable Standards & Regulatory Requirements |
| A.3.14 | Protection of records | Company | Yes | [In place / Partly in place / Planned] | 5.33 | [Link to the company's own record] |
| A.3.15 | Independent review of information security | Company | Yes | [In place / Partly in place / Planned] | 5.35 | [Link to the company's own record] |
| A.3.16 | Compliance with policies, rules and standards for information security | Company | Yes | [In place / Partly in place / Planned] | 5.36 | [Link to the company's own record] |
| A.3.17 | Information security awareness, education and training | Company | Yes | [In place / Partly in place / Planned] | 6.3 | [Link to the company's own record] |
| A.3.18 | Confidentiality or non-disclosure agreements | Company | Yes | [In place / Partly in place / Planned] | 6.6 | [Link to the company's own record] |
| A.3.19 | Clear desk and clear screen | Company | Yes | [In place / Partly in place / Planned] | 7.7 | [Link to the company's own record] |
| A.3.20 | Storage media | Company | Yes | [In place / Partly in place / Planned] | 7.10 | [Link to the company's own record] |
| A.3.21 | Secure disposal or re-use of equipment | Company | Yes | [In place / Partly in place / Planned] | 7.14 | [Link to the company's own record] |
| A.3.22 | User endpoint devices | Company | Yes | [In place / Partly in place / Planned] | 8.1 | [Link to the company's own record] |
| A.3.23 | Secure authentication | Project | Yes | [In place / Partly in place / Planned] | 8.5 | No form yet: application security plan |
| A.3.24 | Information backup | Project | Yes | [In place / Partly in place / Planned] | 8.13 | `data-lineage-record.md` § 8.3 Disaster Recovery; No form yet: application security plan |
| A.3.25 | Logging | Project | Yes | [In place / Partly in place / Planned] | 8.15 | `telemetry-configuration.md` § 4. Telemetry Points Inventory |
| A.3.26 | Use of cryptography | Project | Yes | [In place / Partly in place / Planned] | 8.24 | `data-governance-documentation.md` § 6.2 Encryption & Security Requirements by Data Classification; No form yet: application security plan |
| A.3.27 | Secure development life cycle | Builder | Yes | In place | 8.25 | `directives/structural-integrity-protocol.md`; `phase-gate-review.md` |
| A.3.28 | Application security requirements | Project | Yes | [In place / Partly in place / Planned] | 8.26 | `orchestration/system-spec-template.md` § Non-Functional Requirements; No form yet: application security plan |
| A.3.29 | Secure system architecture and engineering principles | Project | Yes | [In place / Partly in place / Planned] | 8.27 | `architecture-decision-record.md`; `threat-model.md`; No form yet: application security plan |
| A.3.30 | Outsourced development | Project | Yes | [In place / Partly in place / Planned] | 8.30 | `reciprocity-inheritance-register.md` § 2. Inheritance Sources |
| A.3.31 | Test information | Project | Yes | [In place / Partly in place / Planned] | 8.33 | `model-evaluation-report.md` § 2.2 Test Datasets |

---

## 6. Controls Not Applicable

*Instructions: Add one line for every control marked No above. A control with no written reason stays applicable.*

| Control | Title | Reason it does not apply | Accepted by | Date |
|---------|-------|--------------------------|-------------|------|
| [Number] | [Title] | [Reason] | [Name and role] | [YYYY-MM-DD] |

---

## 7. Revision History

| Version | Date | Author/Agent | Change | Status |
|---------|------|--------------|--------|--------|
| 1.0 | [YYYY-MM-DD] | [Name] | Initial version | [Draft/Approved] |

---

## 8. Approvals

| Role | Name | Decision | Date | Signature |
|------|------|----------|------|-----------|
| Responsible Owner | [Name] | [Approved / Not Approved] | [YYYY-MM-DD] | [Signature] |
| Security & Compliance Officer | [Name] | [Approved / Not Approved] | [YYYY-MM-DD] | [Signature] |
| Project Sponsor | [Name] | [Approved / Not Approved] | [YYYY-MM-DD] | [Signature] |
