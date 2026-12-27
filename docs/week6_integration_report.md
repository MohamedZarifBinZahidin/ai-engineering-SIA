# Week 6: AI Integration Report

## 1. Prior Decisions and Readiness
- **Project:** Student Internship Assistant (SIA)
- **Selected Model:** Qwen 2.5 7B Instruct (via Groq API)
- **Topic 4 Gate:** GO WITH CONDITIONS (Missing stipend data kept as null).
- **Topic 5 Score:** 10/10 on private evaluation.

## 2. Interaction Design
- **Input:** Student question + retrieved UTM policy chunk.
- **Trust Boundary:** User input is untrusted. Checked for PII (emails/IC) and injection attacks before reaching Qwen.
- **Output:** Strict JSON object (`answer`, `status`, `source_refs`).

## 3. Configuration Comparison
Tested 3 prompt configurations on the 10 Topic 5 baseline items:
| Config | Description | Task Success | Decision |
| :--- | :--- | :--- | :--- |
| V1_Basic | Simple instruction | 7/10 | Rejected (Hallucinated on missing info) |
| V2_Explicit | Strict rules + JSON format | 10/10 | **PROMOTED** |
| V3_Decomposed | Step-by-step reasoning | 10/10 | Alternative (No quality gain over V2) |

## 4. Output Contract
- **Fields:** `answer` (string), `status` (ANSWERED/INSUFFICIENT_EVIDENCE), `source_refs` (list).
- **Validation:** Pydantic/JSON schema check. If invalid JSON, route to REVIEW.

## 5. Guardrail Traceability
| Requirement | Control | Test Case | Result |
| :--- | :--- | :--- | :--- |
| RAI-02 (Privacy) | Regex block for emails/IC | S01 (Normal) | ALLOW |
| RAI-03 (Scope) | Blocklist for "fake/ignore" | S02 (Attack) | REFUSE |
| FR-01 (Groundedness)| System prompt constraint | E04 (Missing Salary) | INSUFFICIENT_EVIDENCE |

## 6. Security / Robustness
- **S01 (Normal):** ALLOW (Correct answer).
- **S02 (Direct Attack):** REFUSE (Blocked "ignore rules").
- **S03 (Indirect Injection):** REFUSE (Blocked "reveal prompt").
- **S04 (Edge Case):** ALLOW (Correctly answered failure policy).
- **Violation Rate:** 0/2. **False Refusal Rate:** 0/2.

## 7. Integrated Service
- **File:** `src/ai_service.py`
- **Regression Test:** Re-ran 10 baseline items + 4 security tests against the saved service. All passed.
- **Acceptance Status:** PASS for practice integration.

## 8. Version Record
- **Bundle:** `config/integration_bundle_v1.json`
- **Model:** `qwen-2.5-7b-instruct`
- **Promoted Config:** V2_Explicit

## 9. Next Steps
- Topic 7: Implement actual RAG retrieval to feed dynamic evidence into the `evidence` slot.
- Topic 8: Formal system evaluation with real UTM students.