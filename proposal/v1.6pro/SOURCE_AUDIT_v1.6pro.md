# v1.6pro source and adaptation audit

Checked: 2026-09-10. This is a focused source audit, not an exhaustive novelty claim.

## Existing methods versus this manuscript

| Primary source and locator | Established work used here | Proposed adaptation / boundary |
|---|---|---|
| [Probing-RAG, NAACL Findings 2025](https://aclanthology.org/2025.findings-naacl.181.pdf), §3 / Algorithm 1 | Generated rationale/answer pooling and correctness-derived probing for retrieval. | Adopt the feature/readout family; train on independent evidence labels within failures. Do not claim its scores are necessarily uninformative on EI/EU. |
| [Knowing Before Answering, arXiv v1](https://arxiv.org/html/2608.27661v1), §2.4 | Pre-answer last-prompt activation features and layer-wise logistic classification. | Use a task-matched pre-answer reference. This is not a reproduction of its full benchmark or intervention analyses. |
| [Skill-RAG, arXiv v4](https://arxiv.org/html/2604.15771v4), §§2.2–3.2 | Correctness gate using internal states and a textual failure router. | Directly supervise the evidence-condition state score, then separately assess action utility. |
| [SURE-RAG, arXiv v1](https://arxiv.org/html/2605.03534v1), §§III, V-A2, V-B, VII-B | Candidate-answer relation verification; full/partial/hard-insufficient contexts; artifact checks. | Borrow controlled-condition and shortcut-audit structure. Do not map Supported to EU or assume passage-level neutral scores prove joint insufficiency. Its §V-D describes a planned release; usable processed artifacts were not independently verified here. |
| [Lat-Defuse, ACL Findings 2026](https://aclanthology.org/2026.findings-acl.583.pdf), §§3–4, Appendix D | SAE-space interventions and recovery of distractor-vulnerable cases. | Recognise direct overlap in internal features and failure repair. Our observational readout and external-action evaluation cannot inherit causal claims or be compared numerically with its differently selected population. |
| [The Distracting Effect, ACL 2025](https://aclanthology.org/2025.acl-long.892.pdf), §3 and Appendix A | Standard/reranked/answer-skewed candidate retrieval; semantic filtering; model-dependent distraction measurement. | Borrow retrieve-then-screen structure; review the entire B+d. No free synthetic evidence or target-model distraction ranking in the primary construction. Answer-skewed retrieval is not asserted to dominate standard retrieval. |
| [MuSiQue, TACL 2022](https://aclanthology.org/2022.tacl-1.31.pdf), construction S6/S8 | Connected multi-hop construction and unanswerable variants. | Audit missing links and alternatives; do not automatically adopt answer-entity erasure, all original filtering steps, or a second dataset. |
| [DPR, EMNLP 2020](https://aclanthology.org/2020.emnlp-main.550.pdf), training negatives | High-ranked negative candidates for retriever training. | Candidate mining is a useful component, not a guarantee of S=0 or a reason to train a new retriever. |
| [HotpotQA, EMNLP 2018](https://aclanthology.org/D18-1259.pdf), §3 | Supporting-fact data with a distractor setting. | Annotations seed the audit; necessity and alternative support require review. Do not reuse a passage already present in B as its own replacement. |

SURE-RAG and the cited Knowing Before Answering / Skill-RAG versions are treated as arXiv sources. The ACL/TACL entries above have primary publication records. Descriptions concern the cited versions and do not establish independent replication of their results.

## Inferences and recommendations made for this project

- **WORKING HYPOTHESIS:** state features may discriminate evidence conditions after holding answer correctness at zero. Existing work makes this a specific extension to test, not a justified “first use of hidden states” claim.
- **PROPOSED:** preserve corpus text by replacing an entire passage, auditing the unchanged background and replacement together. This is a design recommendation; the original v1.5 only said necessary-fact deletion and length-matched substitution.
- **PROPOSED:** calibrate candidate mining and surface tolerances independently of the target generator's failures. The precise miner, candidate cap, and thresholds remain open.
- **PROPOSED:** test q,C and q,C,answer text comparators as well as pre/post features. Improved probing against weak lexical controls alone would not settle whether internal features add value.
- **LIMITATION:** reviewer-assigned insufficiency is a documented judgement under a rubric, not an automated mathematical guarantee. Single-reviewer independence refers to separating information used for S and A, not independent raters.

## Claims deliberately excluded

No claim that hard-negative mining, evidence insufficiency, hidden-state probing, failure routing, or internal-state recovery is newly invented. No claim that the studies exhaust prior art. No imported result numbers, artificial gains, approved protocol, or verified benchmark samples. No use of an answer verifier's three-way labels as an automatic replacement for the project's independent S(q,C).

The remaining background citations (Original RAG, Sufficient Context, Adaptive-RAG, SeaKR) retain their established framing from v1.5. This revision does not assert a new full-text audit of every background paper.
