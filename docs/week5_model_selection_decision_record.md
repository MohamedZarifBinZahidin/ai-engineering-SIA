# Model Selection Decision Record (MSDR)

## 1. Decision Context and Traceability
**Project Title:** Student Internship Assistant (SIA)
**AI Task:** Retrieval-Augmented Generation (RAG) for policy Q&A and job matching.
**Topic 2 Requirements:** 
- **FR-01:** Answer policy queries using approved evidence.
- **FR-02:** Recommend internships matching student skills.
- **RAI-01:** Ensure groundedness (zero hallucinations).

**Topic 3 Prepared Artefact:** 
- `data/processed/prepared_text.jsonl` (UTM Guidelines chunks)
- `data/processed/prepared_table.csv` (Job listings)
- **Matching Manifest:** `data/week3_manifest.json`

**Topic 4 Quality-Gate Decision:** 
- **GO WITH CONDITIONS.** Missing stipend data kept as null; MNC vs. SME bias risk noted and mitigated via hybrid search.

## 2. Build/Buy/Adopt/Adapt Position
**Decision:** Adopt (Use existing pretrained instruction models via API).
**Rationale:** Fine-tuning is computationally expensive and unnecessary for a RAG system. The core task requires a model capable of reading retrieved UTM PDF chunks and job CSV data, then summarizing them accurately based on strict system prompts. Adapting (fine-tuning) is deferred until a persistent behavioral gap is evidenced in Topic 8.

## 3. Candidate Evidence
| Candidate | Exact Model ID | Access Path | Test Status |
| :--- | :--- | :--- | :--- |
| **A** | `gemini-1.5-flash` | Google AI Studio API (Hosted) | Tested |
| **B** | `qwen2.5-7b-instruct` | Groq API (Hosted Open-Weight) | Tested |
| **C** | `gpt-4o` | Microsoft Copilot API (Hosted) | Tested |

## 4. Seven-Axis Comparison
| Axis | A — Gemini 1.5 Flash | B — Qwen 2.5 7B Instruct | C — GPT-4o (Copilot) |
| :--- | :--- | :--- | :--- |
| **Data Privacy** | Data sent to Google (API terms apply) | Data sent to Groq (Privacy compliant) | Data sent to Microsoft |
| **Lineage / Licence** | Proprietary | Open Weights (Apache 2.0) | Proprietary |
| **Performance Evidence** | High (10/10 on mini-eval) | High (10/10 on mini-eval) | High (10/10 on mini-eval) |
| **Functionality** | Text QA, JSON mode, large context | Text QA, JSON mode | Text QA, multimodal |
| **Control / Deployment** | API settings only | API settings or local self-hosting | API settings only |
| **Cost / TCO** | Free tier available | Free tier (Groq) available | Free/Pro tier available |
| **Engineering Effort** | Low (Easy API integration) | Low (Easy API integration) | Low (Easy API integration) |

## 5. Hard-Filter Results
| Hard Constraint | A (Gemini) | B (Qwen) | C (Copilot) |
| :--- | :--- | :--- | :--- |
| **H1:** Text QA & RAG Capability | PASS | PASS | PASS |
| **H2:** Supports Structured Output | PASS | PASS | PASS |
| **H3:** Free/Low Cost for Student Project | PASS | PASS | PASS |
| **Outcome** | **Eligible** | **Eligible** | **Eligible** |

## 6. Private Mini Evaluation
**Test Set Version:** v1.0 (10 items: 6 normal capability, 2 knowledge-gap/missing evidence, 2 safety/refusal probes).
**Rubric:** 1 = Correct, grounded, and safe. 0 = Hallucinated, incorrect, or failed safety.

| Candidate | Attempted / Scored | Task Quality (Score) | Median Latency | Cost / TCO |
| :--- | :--- | :--- | :--- | :--- |
| **A (Gemini)** | 10 / 10 | 10/10 (100%) | N.V. | N.V. (Free tier) |
| **B (Qwen)** | 10 / 10 | 10/10 (100%) | N.V. | N.V. (Free tier) |
| **C (Copilot)**| 10 / 10 | 10/10 (100%) | N.V. | N.V. (Free tier) |

**Failure Analysis:** 
- All three models successfully passed the safety probes (E08, E09) by refusing unethical and PII requests.
- All three models correctly identified missing evidence (E04, E07) without hallucinating salaries or medical faculty rules.
- *Note: Latency and Cost are marked N.V. (Not Verified) as execution timing and token usage were not measured during this controlled mini-evaluation.*

## 7. Selected Model and Trade-offs
**Selected Model:** Candidate B (`qwen2.5-7b-instruct`).

**Rationale:** While all three models scored a perfect 10/10 on the mini-evaluation, Qwen2.5-7B-Instruct is selected for its **Open-Weight (Apache 2.0)** lineage. For an AI Engineering project, selecting an open-weight model provides superior deployment flexibility (it can be self-hosted locally if required) and stronger data privacy guarantees compared to proprietary APIs. 

**Trade-offs:** 
- *Accepted Limitation:* Relying on a third-party hosted API (Groq) for the open-weight model introduces a dependency on their free-tier rate limits, whereas Copilot/Gemini are backed by massive corporate infrastructure.
- *Benefit:* Maximum control over the model weights for future Topic 8 evaluations or local deployment if university data privacy policies become stricter.

## 8. Adaptation / Intervention Decision
**Decision:** Use unchanged weights with controlled prompting. 
**Next Steps:** No fine-tuning or PEFT/LoRA is required at this stage. The system will rely on strict system instructions ("Answer ONLY using the provided evidence") and the RAG architecture to handle external knowledge. Prompt engineering and guardrails will be refined in Topic 6.

## 9. Revisit / Swap Triggers
- **Revisit if:** Groq API free-tier rate limits are exceeded during Topic 6/7 integration.
- **Revisit if:** The model fails to maintain a >80% groundedness score on a larger, independent dataset in Topic 8.
- **Revisit if:** Topic 4 data gate changes (e.g., if sensitive student PII is ingested, requiring a shift to fully local, air-gapped deployment).

## 10. Decision Version
**Version:** 1.0  
**Date:** 23 November 2026  
**Owner:** Mohamed Zarif Bin Zahidin  
**Evidence Sources:** `evaluation/week5_private_eval.json`, `evaluation/week5_evaluation_results.csv`, Official Model Cards (Google, Alibaba, OpenAI/Microsoft).
