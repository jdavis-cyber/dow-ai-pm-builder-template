# Data Governance Documentation

## Metadata Header

| Field | Value |
|-------|-------|
| Document ID | DGD-2026-001 |
| Version | 1.0 |
| Date Created | [Enter date] |
| Last Modified | [Enter date] |
| Author/Agent | [Enter responsible AI agent or team name] |
| Review Status | [Draft/In Review/Approved] |
| Current Phase | Phase II - Data Understanding / Phase III - Data Preparation |
| Applicable Standards | ISO 42001 A.4.3 (Data resources), A.7.2 to A.7.6, NIST AI RMF MAP-2 (Measure Data Quality & Usability), NIST SP 1270 (Guidance for AI Risk Management), ISO 9001 Clause 8.5.3, Privacy Act of 1974 |

---

## 1. Data Inventory

*Instructions: Catalog all datasets used for model development, training, validation, and production inference. For each dataset, document source, format, size, classification, and ownership. This inventory is foundational to all downstream governance.*

*Customer-owned: write Yes or No for every line, with the reason, such as the contract clause or who sent the item.*

- **Yes** when the customer supplied the item, or the contract says it is theirs.
- **Not clear**: write Yes until the customer confirms.
- List customer documents, software, equipment and accounts too, not only datasets. Use the next free ID.
- Items licensed or lent by someone else, such as a data provider, are marked No unless the customer supplied them. Name the provider in Reason, and tell the provider if the item is lost, damaged or misused.
- Gate 2 checks the mark and the reason. If a marked item is lost, damaged or misused, follow `incident-response-plan.md` section 6.2.

*Labels: say in Notes how each item shows its classification, such as a banner, a file name or a tag.*

| Dataset ID | Dataset Name | Data Source | Format | Size (Records / GB) | Classification | Owner | Customer-Owned | Reason | Steward | Access Controls | Creation Date | Last Updated | Notes |
|------------|-------------|-----------|--------|-------------------|-----------------|-------|---|---|---------|-----------------|--------------|--------------|-------|
| DS-001 | [e.g., Customer Transaction History] | [e.g., Production database; Oracle ERP] | [e.g., Structured; CSV/Parquet] | [e.g., 500M records / 450 GB] | [e.g., Confidential] | [e.g., CFO / Finance Director] | [e.g., No] | [e.g., Collected by our own system] | [e.g., Data Steward - Finance] | [e.g., RBAC: Finance team + Data Science read-only] | [Date] | [Date] | [e.g., PII present: customer names, IDs, payment info; GDPR Subject] |
| DS-002 | [e.g., Product Catalog] | [e.g., Marketing database; Salesforce] | [e.g., Structured; JSON] | [e.g., 2M records / 5 GB] | [e.g., Internal] | [e.g., VP Marketing] | [e.g., No] | [e.g., Written by our own team] | [e.g., Data Steward - Marketing] | [e.g., RBAC: Marketing + Data Science read-only] | [Date] | [Date] | [e.g., No PII; updates daily] |
| DS-003 | [e.g., Third-party Demographic Data] | [e.g., DataCorp Inc. / commercial data provider] | [e.g., Structured; CSV] | [e.g., 50M records / 20 GB] | [e.g., Confidential - Third-party] | [e.g., Chief Data Officer] | [e.g., No] | [e.g., Licensed from a data provider] | [e.g., Data Steward - External Data] | [e.g., RBAC: Executive approval req'd; Data Science read-only after approval] | [Date] | [Date] | [e.g., Licensed from DataCorp; license expires 2026-12-31; geographic/use restrictions apply] |
| DS-004 | [e.g., Historical Model Predictions] | [e.g., Model inference logs from production] | [e.g., Semi-structured; JSON Lines] | [e.g., 100M records / 50 GB] | [e.g., Internal] | [e.g., Chief AI Officer] | [e.g., Yes] | [e.g., The contract says outputs belong to the customer] | [e.g., AI Engineering Lead] | [e.g., RBAC: Data Science + Analytics read-only] | [Date] | [Date] | [e.g., Inference data for model performance tracking; 2 years retention] |
| DS-005 | [e.g., External Market Data] | [e.g., Bloomberg, Reuters feeds] | [e.g., Semi-structured; JSON] | [e.g., Real-time streaming; ~10 TB/month] | [e.g., Internal] | [e.g., CIO / Chief Economist] | [e.g., No] | [e.g., Paid subscription] | [e.g., Data Steward - Market Data] | [e.g., RBAC: Analytics + Risk teams] | [Date] | [Date] | [e.g., Real-time market data; licensed subscription; no retention beyond 90 days] |

---

## 2. Data Quality Assessment

*Instructions: Evaluate each dataset's quality across dimensions: completeness, accuracy, consistency, timeliness. Calculate overall quality scores and identify remediation needs.*

### 2.1 Data Quality Metrics Definition

- **Completeness**: Percentage of non-null values across all fields; target ≥99%
- **Accuracy**: Percentage of values conforming to expected format/range; validated via spot-checking against source systems
- **Consistency**: Values match across related tables/systems; checked via referential integrity and statistical comparison
- **Timeliness**: Data freshness; time between transaction and availability in warehouse
- **Uniqueness**: No duplicate records (where uniqueness is expected); checked via primary key analysis

### 2.2 Data Quality Assessment Results

| Dataset ID | Dataset Name | Completeness (%) | Accuracy (%) | Consistency (%) | Timeliness (hours) | Quality Score | Issues Identified | Severity | Remediation Plan | Target Completion | Owner |
|------------|-------------|-----------------|--------------|-----------------|-------------------|---------------|------------------|----------|-----------------|-----------------|-------|
| DS-001 | Customer Transaction History | 99.8% | 98.5% | 97.2% | 2 | 98.4 / 100 | (1) 0.2% null values in optional fields; (2) 1.5% records fail validation rules; (3) 2.8% inconsistency with GL system | Low-Medium | (1) Review null handling in ETL; (2) Add validation rule documentation; (3) Reconciliation process with GL team | [Target date] | Finance Steward |
| DS-002 | Product Catalog | 100% | 99.8% | 99.9% | <1 | 99.9 / 100 | (1) Rare format inconsistencies in product descriptions (0.2%) | Low | (1) Add string normalization in Salesforce | [Target date] | Marketing Steward |
| DS-003 | Third-party Demographic Data | 98.2% | 94.3% | 91.5% | 24 | 93.3 / 100 | (1) 1.8% missing values (sparse geographic coverage); (2) 5.7% accuracy issues (old data, deceased records); (3) Regional inconsistencies (8.5%) | Medium-High | (1) Request updated data from DataCorp; (2) Implement data freshness check (max 6 months old); (3) Regional validation logic | [Target date] | External Data Steward |
| DS-004 | Historical Model Predictions | 99.9% | 99.5% | 99.7% | <1 | 99.7 / 100 | (1) Occasional missing feature values (0.1% of records) during inference errors | Very Low | (1) Improve error handling in inference pipeline to log all features even on failure | [Target date] | AI Engineering Lead |
| DS-005 | External Market Data | 99.5% | 99.2% | 98.8% | 1 (streaming) | 99.2 / 100 | (1) Occasional data feed outages (0.5%); (2) Edge cases in currency conversion (0.8%) | Low | (1) Implement fallback data source; (2) Improve FX handling with redundant source | [Target date] | Market Data Steward |

### 2.3 Quality Gate Enforcement

- **Training Data Quality Gate**: Minimum overall quality score of 95 required before model training begins; remediation plan must be approved by data governance committee
- **Production Inference Quality Gate**: Minimum completeness 98% and accuracy 97% required to serve predictions; continuous monitoring per telemetry-configuration.md Section 5
- **Escalation**: Quality scores below 90 require immediate escalation to Chief Data Officer

---

## 3. Data Lineage & Provenance

*Instructions: For each dataset, document its origin, transformations, versions, and chain of custody. This enables full traceability and impact analysis.*

### 3.1 Data Lineage - Customer Transaction History (DS-001)

**Dataset ID**: DS-001
**Dataset Name**: Customer Transaction History
**Current Version**: 3.2
**Last Updated**: [Date]

#### Origin & Source

- **Primary Source**: Production Oracle ERP database (ERP-001)
- **Source System Owner**: [Finance Director name]
- **Data Collection Method**: [Nightly batch extract from ERP; SQL query: SELECT * FROM transactions WHERE date >= TRUNC(SYSDATE) - 1]
- **Collection Frequency**: Daily at 2:00 AM UTC
- **Acquisition Date**: Historical data from 2015 onwards; ongoing updates daily
- **Legal Basis for Use**: (GDPR-compliant) Legitimate business interest (operational reporting); Customer consent for certain fields (payment method)
- **Contracts/Licensing**: [Internal data; no external licensing]

#### Transformation Pipeline

| Step # | Transformation Type | Description | Tool/Technology | Input Dataset | Output Dataset | Validation Check | Executed By | Date Executed |
|--------|-------------------|-------------|-----------------|---------------|----------------|-----------------|------------|--------------|
| 1 | Data Extraction | Extract transaction records from ERP for last 24 hours | Oracle SQL*Plus + shell script | ERP production DB | Raw transaction file (CSV) | Row count matches ERP count; sampling validation | ETL Agent | [Daily] |
| 2 | Data Cleaning | Remove duplicates, validate format, handle null values | Python (Pandas) | Raw transaction file | Cleaned transaction file | Null rate <0.2%; duplicate check passes | Data Quality Agent | [Daily] |
| 3 | Data Enrichment | Join with customer master; add country, region, segment | SQL (Snowflake) | Cleaned + Customer Master DB | Enriched transaction table | 99.5% join success rate; no orphaned records | ETL Agent | [Daily] |
| 4 | PII Pseudonymization | Hash customer names & emails; keep numeric IDs | Python (cryptography library) | Enriched transaction table | Pseudonymized transaction table | 100% of PII fields hashed; no plain text remaining | Privacy Agent | [Daily] |
| 5 | Schema Validation | Validate against target schema; coerce data types | Dbt (data build tool) | Pseudonymized transaction table | Production transaction table (Snowflake) | Schema validation passes; 100% type coercion success | Data Quality Agent | [Daily] |
| 6 | Aggregation (Optional) | Aggregate to hourly/daily summaries for analytics | SQL (Snowflake) | Production transaction table | Aggregated summary table | Aggregation completeness check; hourly sums verified | Analytics Agent | [Daily] |

#### Version History

| Version | Date Released | Changes Made | Changed By | Reason | Validation Result | Notes |
|---------|--------------|--------------|-----------|--------|------------------|-------|
| 1.0 | 2023-01-15 | Initial dataset creation | [Data Engineer A] | Project inception | Passed QA | Historic data loaded from ERP archive |
| 2.0 | 2023-06-01 | Added customer segment field; refactored transformations | [Data Engineer B] | Business requirement for segmentation analytics | Passed QA | Backfilled historical segments; recalculated 2023 data |
| 2.1 | 2023-08-15 | Fixed currency conversion bug; improved PII hashing | [Data Engineer A] | Bug fix; GDPR compliance enhancement | Passed QA | Reprocessed 2023 data with corrected currency; added AES-256 for PII |
| 3.0 | 2024-01-10 | Migrated from Oracle to Snowflake; added geo-enrichment | [Data Engineer C] | Infrastructure modernization | Passed QA + User Acceptance Test | New Snowflake pipeline deployed; all transformations validated |
| 3.1 | 2024-06-01 | Added real-time streaming mode (in addition to batch) | [Data Engineer C] | Business requirement for lower-latency analytics | Passed QA; latency test (p95 < 1 min) | Streaming via Kafka; backward compatibility maintained |
| 3.2 | 2025-01-05 | Improved data freshness SLA (now 2 hours instead of 24 hours) | [Data Engineer B] | Performance requirement for model inference | Passed QA + performance testing | Implemented incremental updates instead of full replacement |

#### Chain of Custody

| Event | Action | Date | Actor | Evidence | Notes |
|-------|--------|------|-------|----------|-------|
| DS-001 Creation | Dataset created | 2023-01-15 | Data Engineer A | Initial load log | Version 1.0 released |
| DS-001 v1.0 → v2.0 | Schema modified; transformations refactored | 2023-06-01 | Data Engineer B | Code commit: hash abc123def | Segment field added per business request |
| DS-001 v2.0 Validation | QA testing completed | 2023-06-15 | QA Analyst | QA sign-off document | All test cases passed |
| DS-001 v2.0 → v2.1 | Bug fix deployed (currency conversion) | 2023-08-15 | Data Engineer A | Code commit: hash xyz789 | Historical data reprocessed |
| DS-001 v2.1 Validation | QA + user acceptance test | 2023-09-01 | QA + Business Analyst | UAT sign-off | Approved for production use |
| DS-001 v3.0 Migration | Snowflake migration | 2024-01-10 | Data Engineer C | Migration logs; data reconciliation report | 100% data match verified; zero loss |
| DS-001 v3.2 Optimization | Incremental update optimization | 2025-01-05 | Data Engineer B | Performance baseline + test results | Freshness improved 12x; processing time reduced 80% |

#### Data Quality Gates in Pipeline

1. **Input Validation**: [Stage 1] Verify ERP extract row count matches expected; alert if >2% variance
2. **Transformation Validation**: [Stage 2-4] Null rate checks; format validation; referential integrity checks
3. **Schema Validation**: [Stage 5] Dbt tests: not_null on key fields, unique on transaction_id, relationships checks
4. **Output Quality Gate**: [Final] Compare daily counts to previous 30-day average; alert if >5% deviation

#### Known Limitations & Caveats

1. **Historic Data Accuracy**: Pre-2017 data may have data quality issues; recommend validating any analysis using pre-2017 data
2. **Geographic Coverage**: Transaction data includes only domestic (US) transactions; international operations are in separate dataset (DS-006)
3. **PII Retention**: Original customer names/emails are not retained post-pseudonymization; cannot reverse hash if needed for customer follow-up
4. **Currency**: All amounts converted to USD; original currency not stored (consider for future version)
5. **Business Rules**: Certain transaction types excluded (e.g., refunds >$1000 require manual review; may not appear immediately in dataset)

---

### 3.2 Data Lineage - Product Catalog (DS-002)

[Similar structure as 3.1, with section for each major dataset]

**Dataset ID**: DS-002
**Dataset Name**: Product Catalog

[Include origin, transformations, version history, chain of custody, limitations for this dataset]

---

## 4. Bias & Representativeness Assessment

*Instructions: Analyze datasets for potential sources of bias, underrepresentation, and demographic imbalances. Document mitigation measures.*

### 4.1 Demographic Analysis

#### Customer Transaction History (DS-001)

| Demographic Attribute | Category | Record Count | Percentage | Expected Population % | Representation Gap | Bias Concern | Mitigation Measure |
|----------------------|----------|--------------|-----------|----------------------|-------------------|-------------|-------------------|
| **Gender** | Male | 3,200,000 | 64% | 50% | -14% | Underrepresentation of females may bias model predictions for female customers | Stratified sampling; fairness metrics in training |
| | Female | 1,600,000 | 32% | 50% | +18% | | |
| | Non-binary | 200,000 | 4% | 5% | -1% | | |
| **Age Group** | 18-25 | 500,000 | 10% | 12% | -2% | Younger customers underrepresented; may affect recommendations | Weighted loss function in training; fairness monitoring |
| | 26-40 | 2,000,000 | 40% | 38% | +2% | | |
| | 41-60 | 1,500,000 | 30% | 30% | 0% | | |
| | 60+ | 500,000 | 10% | 20% | -10% | Seniors significantly underrepresented; risk of age bias | Oversampling or synthesis of senior customer transactions |
| **Geographic Region** | Urban | 3,500,000 | 70% | 80% | -10% | Rural customers underrepresented | Expand rural customer acquisition; oversample in training |
| | Rural | 1,500,000 | 30% | 20% | +10% | | |
| **Income Level** | Low (<$30K) | 500,000 | 10% | 25% | -15% | Low-income customers significantly underrepresented; risk of bias | Targeted data collection; fairness constraints in model |
| | Medium ($30K-$75K) | 2,000,000 | 40% | 40% | 0% | | |
| | High (>$75K) | 1,800,000 | 36% | 25% | +11% | High-income customers overrepresented | Reweight in training; fairness metrics |
| | Unknown / Declined | 200,000 | 4% | 10% | -6% | Significant income data missing | Imputation strategy; impact analysis on fairness |

### 4.2 Representativeness Assessment Summary

- **Overall Representativeness Score**: 78 / 100 (Moderate)
  - Strengths: Good geographic coverage in urban areas; gender distribution reasonable
  - Weaknesses: Age and income biases present; underrepresentation of low-income, senior, and rural customers

- **Key Bias Risks**:
  1. **Age Bias**: Customers 60+ are 50% underrepresented compared to census data
  2. **Income Bias**: Low-income customers are 60% underrepresented
  3. **Geographic Bias**: Rural customers underrepresented by 25% relative to population

### 4.3 Mitigation Measures

| Bias Type | Mitigation Approach | Implementation | Owner | Timeline |
|-----------|-------------------|----------------|-------|----------|
| Age Bias | (1) Oversample senior customer transactions (x1.5 weight); (2) Fairness metrics for demographic parity across age groups; (3) Separate model variant for 60+ segment if fairness gap >5% | Modify training data weighting; add age-stratified fairness metrics to telemetry-configuration.md | Data Science Lead | Q1 2025 |
| Income Bias | (1) Address missing income data via imputation or weighted handling; (2) Fairness constraints for income level parity; (3) Fairness monitoring with disparate impact analysis | Implement KNN-based income imputation; add income-stratified fairness metrics | Data Science Lead | Q1 2025 |
| Geographic Bias | (1) Targeted data acquisition for rural customers; (2) Fairness metrics for rural parity; (3) Optional: geographic-specific model if rural-specific patterns exist | Geographic stratification in fairness metrics; rural customer acquisition plan | Product & Data Science | Q2 2025 |

---

## 5. Privacy Impact Assessment (PIA)

*Instructions: Fill this in when `statement-of-applicability-iso27701.md` section 1 says the application handles personal information. If it does not, write "No personal information" here with the date of that answer. Written for US federal work: the Privacy Act of 1974 (5 U.S.C. 552a) and the privacy impact assessment in section 208 of the E-Government Act of 2002. The agency decides whether the records are a Privacy Act system of records. Ask the customer's privacy office, and have counsel confirm. The rows below are examples.*

### 5.1 Personal Information Inventory

*Instructions: One line for each kind of personal information. Include accounts, logs and anything typed into the application.*

| Kind of Information | Data Elements | About Whom | Sensitivity | Location(s) | Dataset ID(s) | Retention Period | Why It Is Needed |
|---------------------|---------------|------------|-------------|-------------|---------------|------------------|------------------|
| [e.g., Identity] | [e.g., Name, work email, user ID] | [e.g., Users] | [e.g., Medium] | [e.g., Account database] | [DS-XXX] | [e.g., Account life plus 1 year] | [e.g., Sign-in and audit log] |
| [e.g., Training record] | [e.g., Course, score, completion date] | [e.g., Students] | [e.g., High] | [e.g., Application database] | [DS-XXX] | [Per records schedule] | [e.g., Proof of completion] |
| [e.g., Free text] | [e.g., Prompts and uploaded files that may contain personal details] | [e.g., Anyone mentioned] | [e.g., High] | [e.g., Prompt log] | [DS-XXX] | [e.g., 30 days] | [e.g., Troubleshooting] |

- **Social Security numbers collected?** [No / Yes, with the authority that allows it]
- **Records of how people exercise First Amendment rights?** [No / Yes, with the authority that allows it. 5 U.S.C. 552a(e)(7)]

### 5.2 Who Decides How the Information Is Used

| Question | Answer |
|----------|--------|
| Who decides why and how it is used? | [The customer / The company / Both, and for which data] |
| Is it kept in a system of records, where records are found by a person's name or ID? (552a(a)(5)) | [Yes / No / The agency is deciding] |
| If yes, does the contract apply the Privacy Act to the company? (552a(m)) | [Yes, contract clause / No / Not applicable] |
| Where are the customer's instructions written? | [Contract, PWS section, agreement] |
| Who at the customer answers privacy questions? | [Name, office, contact] |

When the customer decides, confirm each line:

- [ ] The information is used only for what the customer asked for
- [ ] It is not used for marketing, or to train a model, unless the customer and the people concerned agreed
- [ ] The customer is told if an instruction seems to break the law
- [ ] The customer gets what it needs to show it meets its own duties

| Other Organization That Handles the Information | What It Does With It | Approved by the Customer [Y/N, date] | Agreement in Place | How the Customer Is Told of a Change |
|-------------------------------------------------|----------------------|--------------------------------------|--------------------|--------------------------------------|
| [e.g., Hosting provider] | [e.g., Stores the database] | [Y/N, date] | [Link] | [e.g., Written notice 30 days before] |

### 5.3 Authority, Purpose & Notice

| Use of the Information | Kind of Information | Purpose | Authority (statute, executive order or contract) | Notice Given | Choice Offered |
|------------------------|---------------------|---------|--------------------------------------------------|--------------|----------------|
| [e.g., Sign-in] | [e.g., Identity] | [e.g., Know who is using the system] | [Cite] | [Link to Privacy Act Statement] | [e.g., Required for access] |
| [e.g., Improve the AI model] | [e.g., Free text] | [Purpose] | [Cite] | [Link] | [e.g., Opt in, can withdraw at any time] |

- [ ] Only information that is relevant and necessary to the purpose is collected (552a(e)(1))
- [ ] A Privacy Act Statement appears wherever people are asked for information. It gives the authority, whether answering is required or voluntary, the purpose, the routine uses and what happens if they don't answer (552a(e)(3))
- [ ] The agency has published, or confirmed, a system of records notice that covers this use (552a(e)(4)): [Notice number / Not required, and why]
- **Consent, where it is used**: [How it is asked for, recorded and withdrawn]

### 5.4 De-identification & Masking

| Data Element | Technique | Can It Be Reversed? | By Whom | When Applied |
|--------------|-----------|---------------------|---------|--------------|
| [e.g., Name] | [e.g., Replaced with a random ID] | [e.g., Yes, with the key table] | [e.g., Data Steward] | [e.g., Before analysis] |
| [e.g., Date of birth] | [e.g., Grouped into age bands] | [e.g., No] | [N/A] | [e.g., Before fairness testing] |
| [e.g., Free text] | [e.g., Automated removal of names and numbers, sample checked by a person] | [e.g., No] | [N/A] | [e.g., Before storage] |

- **When the work is finished**: [Deleted / De-identified, and how that is checked]

### 5.5 Safeguards

*Instructions: Describe the administrative, technical and physical safeguards (552a(e)(10)).*

| Safeguard | How It Is Done | Scope | Owner | How It Is Checked |
|-----------|----------------|-------|-------|-------------------|
| **Encryption in transit** | [Protocol and version] | [All transfers] | [Role] | [Method, how often] |
| **Encryption at rest** | [Method and key management] | [Databases, backups] | [Role] | [Method, how often] |
| **Access control** | [Least privilege, sign-in method] | [Systems] | [Role] | [Access review, how often] |
| **Logging** | [What is logged and where] | [Systems] | [Role] | [Review, how often] |
| **Training** | [Privacy training for people with access] | [People] | [Role] | [Completion records] |
| **Accuracy** | [How records used in decisions are kept correct, timely and complete (552a(e)(5))] | [Datasets] | [Role] | [Method, how often] |

### 5.6 Individual Access & Amendment

*Instructions: Under the Privacy Act the agency answers these requests. Say what this project does to help, and how fast it passes a request on.*

| Request | What This Project Does | Passed On To | Time Limit | Owner |
|---------|------------------------|--------------|------------|-------|
| **See or get a copy of a record** (552a(d)(1)) | [Steps] | [Customer's privacy office] | [Days] | [Role] |
| **Correct a record** (552a(d)(2)) | [Steps. The agency acknowledges a request within 10 working days] | [Customer's privacy office] | [Days] | [Role] |
| **Ask for a review when a correction is refused** (552a(d)(3)) | [Steps] | [Customer's privacy office] | [Days] | [Role] |
| **Object to a use, or withdraw consent** | [Steps, where choice was offered] | [Name] | [Days] | [Role] |
| **Delete a record** | [Steps, where the records schedule allows it] | [Name] | [Days] | [Role] |

### 5.7 Disclosure, Sharing & Transfer

| Shared With | Information | Reason and Basis (552a(b)) | Inside or Outside the US | Accounting Kept (552a(c)) |
|-------------|-------------|----------------------------|--------------------------|---------------------------|
| [Organization] | [Kind] | [e.g., Routine use, written consent] | [Country] | [Link to the log] |

- **When a log entry is needed**: for every disclosure except two kinds: to agency staff who need the record for their work (552a(b)(1)), and under the Freedom of Information Act (552a(b)(2)).
- **What the log holds**: date, what was shared, why, and with whom. Agencies keep it for at least five years, or for the life of the record if that is longer.
- **A demand for records, such as a subpoena**: [Goes to the customer and counsel before anything is released]
- **Corrections**: [How people who received a record are told it was corrected]
- **Matching with another agency's records**: [None / Written matching agreement (552a(o))]

### 5.8 Breach Reporting

- **What counts**: loss of control of personal information, access by someone who is not allowed, or use by someone who is allowed for a purpose that is not. Paper and spoken information count too. Suspected counts too.
- **First step**: follow `incident-response-plan.md` section 3.5.
- **Who is told, and how fast**: [Customer contact and the time limit in the contract. If none is written, report as soon as the breach is suspected]
- **For DoD work**: DoDM 5400.11, Volume 2 says contracts must have the contractor report a suspected or confirmed breach as soon as possible and without unreasonable delay. Find that clause and its time limit in the contract. The DoD component reports the breach on DD Form 2959.
- **Who tells the people affected**: [The agency decides. Say who supports it]
- **Record**: [Where breaches, reports and fixes are logged]

### 5.9 Assessment Result

| Question | Answer |
|----------|--------|
| Is a formal PIA required for this system? | [Yes / No / The agency is deciding] |
| Form used | [For DoD: DD Form 2930, under DoDI 5400.16] |
| Privacy risks found | [Risk register IDs] |
| Result | [Go ahead / Go ahead after the listed actions / Do not go ahead] |
| Reviewed by | [Privacy official, Security & Compliance Officer] |
| Next review | [YYYY-MM-DD, and before any new use or new kind of information] |

---

## 6. Data Access Controls

*Instructions: Define role-based access matrix specifying who can access which datasets, for what purposes, under what conditions.*

### 6.1 Roles & Access Levels

| Role | Department | Data Access Level | Datasets Accessible | Conditions / Restrictions | Approval Required |
|------|-----------|------------------|------------------|---------------------------|------------------|
| **Data Engineer** | Data & Analytics | Full (read/write) | DS-001, DS-002, DS-005 (production) | Must operate within established data pipelines; no ad-hoc SQL on production DBs | Manager |
| **Data Scientist** | ML & AI | Read (analytical) | DS-001, DS-002, DS-003, DS-004 (with pseudonymized PII) | For model development/training only; cannot export raw data; limited to pre-approved subsets | Manager |
| **Business Analyst** | Business Operations | Read (aggregated) | DS-002, Aggregated views of DS-001 | Only aggregated/summarized data (no individual records); cannot see PII | No approval |
| **Data Steward** | Data & Analytics | Full (management) | All datasets they steward | Can modify metadata, retention policies, access grants | Chief Data Officer |
| **Compliance Officer** | Compliance & Risk | Read (audit) | All datasets (audit logs + data samples) | For audit & compliance verification only; cannot access raw data for analytics | Chief Compliance Officer |
| **CISO / Security Officer** | Information Security | Full (security audit) | All datasets + security logs | For security incident investigation only; must log access; quarterly review | Chief Information Security Officer |
| **Customer Service Rep** | Customer Service | Read (specific customer) | Customer Master (DS-007) only; filtered to customers they support | Can look up customer info to handle support cases; cannot export data | Manager |
| **Executive / Board Member** | Executive | Read (dashboards) | Executive Dashboards only; aggregated KPIs | Dashboards automatically updated; no ad-hoc data access | Chief Data Officer |
| **AI Ethics Officer** | Risk & Governance | Read (fairness analysis) | DS-001, DS-002, DS-004; fairness metrics | For fairness audits and bias assessment; can request data extracts with approval | Chief Compliance Officer |

### 6.2 Encryption & Security Requirements by Data Classification

| Classification | Encryption in Transit | Encryption at Rest | Access Control | Audit Logging | Approval for Access |
|----------------|----------------------|-------------------|----------------|----------------|------------------|
| **Public** | HTTPS recommended | None required | Open | Optional | None |
| **Internal** | TLS 1.2+ required | Not required | IP whitelist; basic auth | Required | Manager |
| **Confidential** | TLS 1.2+ required; mutual TLS for APIs | AES-256 required | RBAC; VPN/IP whitelist; MFA | Real-time monitoring | Manager + Data Steward |
| **Restricted** | TLS 1.2+ required; VPN required | AES-256 required; separate key per environment | Explicit approval per user; MFA required | Real-time logging + monthly review | Chief Data Officer + Data Steward |

### 6.3 Audit Logging & Access Monitoring

- **What is logged**: All data access attempts (success & failure); query history for databases; file access for data lakes
- **Log retention**: 2 years hot; 7 years cold archive
- **Real-time monitoring**: Alerts on failed authentication attempts; alerts on bulk data exports
- **Monthly access review**: Access control audits to ensure least privilege is maintained
- **Quarterly access recertification**: Managers recertify that reports still need assigned access levels

---

## 7. Data Retention & Disposal

*Instructions: Define how long each dataset is retained and how it is disposed of securely when no longer needed.*

### 7.1 Retention Schedule

| Dataset ID | Dataset Name | Retention Period | Legal/Regulatory Basis | Disposal Method | Archive Strategy | Owner |
|------------|-------------|-----------------|-------------------|----|--|-----|
| DS-001 | Customer Transaction History | 7 years (operational) | Tax law (IRS 7-year requirement) | Cryptographic erasure; shred magnetic media | 1 year hot (Snowflake); 6 years cold archive (S3 Glacier) | Finance Steward |
| DS-002 | Product Catalog | 3 years (current + 2 years historical) | Business continuity; model versioning | Cryptographic erasure | 3 years (snowflake); after 3 years, delete | Marketing Steward |
| DS-003 | Third-party Demographic Data | Duration of license + 1 year | License agreement with DataCorp; compliance buffer | Cryptographic erasure; purge with DataCorp | 1 year hot; after 1 year, securely delete | Chief Data Officer |
| DS-004 | Historical Model Predictions | 2 years (operational); 3 years total | Model versioning; incident investigation | Deletion after retention | 2 years hot (production); 1 year cold archive; then delete | AI Engineering Lead |
| DS-005 | External Market Data | 90 days (license agreement limit) | License agreement; regulatory requirement | Secure deletion per contract | No archival; delete after 90 days | Market Data Steward |

### 7.2 Disposal Procedures

- **Operational Data Deletion**: Data reaching end of retention period is automatically deleted from production systems via scheduled jobs
- **Cold Archive Deletion**: Archives are securely deleted after extended retention; deletion verified via hash/integrity check
- **Cryptographic Erasure**: Keys used to encrypt data are destroyed; data becomes unrecoverable without re-encryption
- **Media Destruction**: Any physical media (disks, backups) containing sensitive data are degaussed or shredded per NIST guidelines
- **Verification**: Deletion is logged and auditable; sample verification of deletions conducted quarterly
- **Temporary Files**: [Which temporary files and caches the application and its jobs create, how long they last, and what removes them]
- **Return or Transfer**: [What goes back to the customer, or to a new provider, when the work ends, in what format and by when. Delete the remaining copies after the customer confirms receipt]
- **Exceptions**: Legal holds may extend retention if litigation is pending; legal counsel notified before deletion

---

## 8. Ethical Data Use Statement

*Instructions: Define ethical principles governing how data is used, prohibited applications, and restrictions on model usage.*

### 8.1 Ethical Data Use Principles

We commit to the following principles in the use of customer data for AI model development and deployment:

1. **Human Dignity**: Data use respects individual privacy and dignity; we do not use data in ways that dehumanize or reduce individuals to scores or categories without their knowledge or meaningful consent.

2. **Fairness & Non-Discrimination**: AI models derived from this data will not be used to discriminate against individuals based on protected characteristics (race, gender, age, disability, national origin, religion, sexual orientation) without explicit, documented business justification and robust fairness testing.

3. **Transparency**: We disclose to customers when AI models are used to make decisions affecting them; we provide explanations of model decisions upon request.

4. **Accountability**: We are accountable for decisions made by AI models; a human maintains final decision-making authority for high-stakes decisions (credit, employment, legal).

5. **Beneficial Purpose**: We use data to create positive value for customers and society; we do not use data for surveillance, manipulation, or harm.

6. **Consent & Control**: Customers retain control over their data; they may withdraw consent, request deletion, or object to specific uses.

### 8.2 Restricted Use Cases

The following applications are explicitly PROHIBITED without additional executive and ethics committee approval:

| Prohibited Use | Reason | Required Approval |
|---|---|---|
| Predictive policing or criminal risk scoring | High risk of bias and discriminatory outcomes; insufficient human oversight in law enforcement | CEO + Board |
| Employment discrimination (hiring, firing, promotion decisions based on protected characteristics) | Violates employment law; high fairness risk; insufficient individual due process | Chief Legal Officer + Board |
| Loan denial based solely on algorithmic score (without human review) | Violates fair lending laws; disproportionate impact on minorities | Chief Risk Officer + Chief Compliance Officer |
| Pricing discrimination based on customer demographic characteristics or "willingness to pay" inferred from demographics | Potential antitrust violation; fairness concern; customer trust impact | Chief Legal Officer + CEO |
| Manipulation or deception (e.g., manipulative product recommendations designed to exploit customer vulnerabilities) | Unethical; customer harm; brand risk | Chief Ethics Officer + CEO |
| Sale of personal data to third parties without explicit customer consent | Privacy violation; customer trust breach; potential legal violation | Chief Privacy Officer + CEO |
| Real-time facial recognition for mass surveillance | Privacy violation; freedom concerns; inadequate regulatory framework | Chief Privacy Officer + Board |

### 8.3 Use Case Approval Workflow

For use cases involving sensitive data or high-risk decisions:

1. **Documentation**: Data scientist documents proposed use case, data elements required, model approach, fairness impact
2. **Ethics Review**: AI Ethics Officer reviews for bias risk, transparency, consent alignment
3. **Legal Review**: Chief Legal Officer reviews for regulatory compliance
4. **Data Steward Approval**: Data Steward (or Data Governance Committee) approves data access for specific use case
5. **Monitoring Plan**: If approved, monitoring plan is established per telemetry-configuration.md; fairness alerts configured
6. **Ongoing Oversight**: Quarterly ethics audit of approved use cases; fairness metrics reviewed; adverse outcomes investigated

---

## 9. Revision History

| Version | Date | Changes Made | Changed By | Reason | Approval Status |
|---------|------|--------------|-----------|--------|-----------------|
| 1.0 | [Date] | Initial template creation | [Agent/Team] | Framework establishment | [Pending] |
| [Version] | [Date] | [Changes] | [Author] | [Reason] | [Status] |

---

## 10. Approvals

This Data Governance Documentation establishes the framework for responsible management of data used in AI systems. Approval by all parties below indicates agreement with data quality standards, privacy protections, ethical use principles, and governance procedures.

| Role | Name | Signature | Date | Notes |
|------|------|-----------|------|-------|
| Chief Data Officer | [Name] | ________________ | ____/____/____ | Confirms data quality standards and governance |
| Chief Privacy Officer | [Name] | ________________ | ____/____/____ | Confirms privacy requirements are met and personal information is handled correctly |
| Chief AI Officer | [Name] | ________________ | ____/____/____ | Confirms fairness and ethical use principles |
| AI Ethics Officer | [Name] | ________________ | ____/____/____ | Confirms bias assessment and mitigation measures |
| Chief Compliance Officer | [Name] | ________________ | ____/____/____ | Confirms regulatory compliance |
| General Counsel | [Name] | ________________ | ____/____/____ | Confirms legal basis for data processing |

---

**Document Classification**: [Confidential / Internal Use / Public]

**Next Review Date**: [e.g., 90 days from approval]

**Related Documents**:
- Data Lineage Record (data-lineage-record.md)
- Telemetry Configuration (telemetry-configuration.md)
- Automated Evidence Package (automated-evidence-package.md)
- AI Governance Framework (ai-governance-framework.md)
- Privacy Impact Assessment (separate agency form if required, such as DD Form 2930)
- Statement of Applicability, ISO 27701 (statement-of-applicability-iso27701.md)
