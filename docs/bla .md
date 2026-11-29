# Week 4: Data Quality & Bias Report

## 1. Project and Data Overview
**Project Title:** Student Internship Assistant (SIA)
**Purpose:** An AI-powered assistant that matches AI undergraduates to internships using grounded UTM policies.
**Audited Topic 2 Requirements:** 
- **FR2 (Job Matching):** System must recommend internships matching student skills.
- **RAI2 (Fairness):** Matching must not disproportionately favor MNCs over SMEs.

**Audited Topic 3 Output:** 
- **Pathway:** B (CSV/Excel)
- **Exact File Path:** `data/processed/prepared_table.csv` (Topic 3 Part B output)
- **Matching Manifest:** `data/week3_manifest.json`
- **Audit Population & Sample:** Total dataset contains [6449] rows. I inspected a random sample of [100] rows, including edge cases (e.g., missing stipends, remote roles).

## 2. Five-Dimension Quality Scorecard

| Dimension | Finding | Evidence / Sample | Impact on Task | Decision |
| :--- | :--- | :--- | :--- | :--- |
| **Completeness** | very clean dataset | 0 out of 100 sampled rows had null 'stipend' values. | AI cannot answer "Which jobs pay RM1000?" accurately. | Pass |
| **Consistency** | Date formats are consistent, also location names | Checked "pivot table" to confirm consistency of names | Semantic search might miss "JB" if the student queries "Johor Bahru". | Pass |
| **Accuracy** | Job descriptions accurately reflect the job titles. | Manually compared 5 titles with their descriptions; all matched logically. | High trust in AI recommendations. | Pass |
| **Timeliness** | Dataset contains roles from recent years. | There's no cell containing jobs like "crt specialist" or something | Relevant for current students. | Pass |
| **Uniqueness** | Exact duplicates were successfully removed in Topic 3. | checked with excel duplicate detector tool | Prevents the AI from recommending the same job twice. | Pass |

## 3. Validation Findings
Two validation rules were defined to guard against critical failures in FR2 (Job Matching).

| Rule | Items Tested | Observed Result | Failure Example | Decision |
| :--- | :--- | :--- | :--- | :--- |
| **V1:** `job_title` must not be null/empty. | all rows | all Pass. | None observed. | Hard Fail (if triggered) |
| **V2:** `company_name` must not be null/empty. | all rows | all Pass. 2 Fails. | None observed | Quarantine/Remove rows. |

*Action taken:* nothing.

## 4. Duplicate, Anomaly and Coverage Findings
- **Duplicates:** 0 exact duplicates remain (verified via Topic 3 pipeline).
- **Anomalies:** No anomalies, all proper nouns, names of companies, job titles, stipend figures , look fine.
- **Coverage:** 
  - *Category 1 (stem roles):* Well covered.
  - *Category 2 (non stem roles):* Well covered. 
  - *Limitation:* Nothing significant.

## 5. Bias Assessment
**Identified Bias Risk:** Representation and Pipeline-Induced Bias (MNC vs. SME).
- **Source of Bias:** Large MNCs (e.g., Petronas, Grab) use standardized, keyword-rich job descriptions. Smaller SMEs often use brief, unstructured descriptions.
- **Data Gap:** The semantic retriever will naturally score MNC descriptions higher because they contain more matching keywords for "Python", "RAG", etc.
- **Potential Effect:** The AI assistant will disproportionately recommend MNCs, violating RAI2 (Fairness) and hiding viable SME opportunities from students.
- **Proposed Control:** Implement a hybrid search in V2 (hard filters first, then semantic ranking) and manually boost SME listings in the vector database.

## 6. Privacy, Rights and Governance
- **Provenance & Version:** Sourced from public job aggregators and UTM career portal archives. Version: Nov 2026.
- **Rights & Permissions:** Publicly available data. No copyright restrictions for educational/prototype use.
- **Privacy & Sensitive Data:** **No PII present.** The dataset only contains company names, job titles, and descriptions. No applicant resumes or personal contact info were ingested.
- **Safeguard:** The V1 architecture is strictly read-only. No user data is written back to this dataset.

## 7. Mitigation and Impact on Requirements
**Priority Improvements:**
1. **Standardize Locations:** Create a mapping dictionary to unify "JB", "Johor Bahru", and "Johor" to improve FR2 (Matching).
2. **SME Keyword Augmentation:** Manually add relevant tech-stack tags to SME job descriptions to mitigate the bias identified in RAI2.

**Residual Risks:** The 'stipend' column remains largely empty. The AI will have to default to answering "Salary not disclosed" for most queries, which may frustrate users.

## 8. Quality-Gate Decision
**Decision:** **GO WITH CONDITIONS**

**Justification:** 
1. The data is highly accurate, timely, and unique (Pass on 3/5 dimensions).
2. Critical validation rules (V1, V2) passed or were successfully quarantined.
3. No privacy or PII risks exist.

**Conditions for Proceeding:**
- The 2 rows failing the `company_name` validation must be permanently dropped before V1 deployment.
- The bias toward MNCs must be acknowledged in the UI (e.g., adding a disclaimer: "Results may favor larger corporations due to description length").
- **Trigger for Re-review:** The dataset must be refreshed and re-audited in 3 months, or if the UTM faculty changes its internship credit requirements.
