# v1.2 revision response

Date: 2026-09-08
Status: revised proposal draft; no implementation or experimental results.

## Sources and limits

- Supervisor-annotated PDF: `C:/Users/35526/xwechat_files/wxid_66htiw8bajwi22_1129/msg/file/2026-09/易凡皓_v1.1.pdf` (5 pages; 10 non-empty annotation comments attributed to Miao Qiao, plus two highlights without comment text).
- The original PDF was read and rendered for review, not altered. Its local path is provenance, not a GitHub-accessible evidence attachment. The annotation substance is recorded below for cross-session recovery.
- Repository proposal before this revision: Git commit `4242341`, `proposal/main.tex` and `proposal/proposal_body.tex`.
- User on 2026-09-08 authorised carrying out the preceding revision recommendations. This is not evidence of supervisor approval of the current RQ or operational protocol.

## Supervisor comments and changes

| ID / PDF page | Comment substance | v1.2 response |
|---|---|---|
| C01 / 1 | Title should be more informative and specific | New draft title: Probing Post-Generation LLM States for Evidence Sufficiency in Failed RAG Attempts. |
| C02 / 1 | Contributions should be a subsection of Introduction | Moved there and rewritten as intended method, controlled analysis and recovery evaluation deliverables. |
| C03 / 1 | Explain the difference from Probing-RAG | Explicitly acknowledges generated rationale/answer pooling and the shared post-generation timing; identifies target labels, failure-conditioned evaluation and incremental value as the proposed distinctions. |
| C04 / 1 | Explain difference from internal-activation evidence classification | Adds last-prompt-token comparison with Knowing Before Answering and a matched pre-answer EI/EU baseline. |
| C05 / 1 | Formulating a problem alone is insufficient as a contribution | Removes standalone problem-formulation contribution; avoids claiming a new algorithm simply by renaming standard probing. |
| C06 / 1 | Motivation/RQs are clear; method rationale, figures and examples need elaboration | RQs unchanged; expands each method step and its purpose; adds a clearly fictional worked EI/EU example. Praise is recorded as feedback, not final RQ approval. |
| C07 / 2 | Established components should be introduced in Preliminaries | Defines retriever and generator there; distinguishes offline annotation/filtering from established RAG components in Figure 1. |
| C08 / 2 | Specify the method used for the representation investigation | Adds feature notation, linear logistic readout, training/validation separation, matched comparisons and selection rules. |
| C09 / 2 | State evaluation against baselines as the contribution | Names fixed recovery actions, pre-answer/observable baselines and offline oracle; all evaluation remains prospective. |
| C10 / 2 | Develop the diagnostic method with a detailed example/diagram | Replaces the figure with an auditable study workflow, removes fixed EI→retrieval/EU→verification arrows and defines a candidate recovery policy. |

## Primary-source checks supporting the closest-work comparison

- Probing-RAG, Algorithm 1: https://aclanthology.org/2025.findings-naacl.181.pdf — generated rationale/answer token features, pooling, layer probes and retrieval decisions. Post-generation timing alone is not a novelty claim.
- Knowing Before Answering, §2.4: https://arxiv.org/html/2608.27661v1 — last-prompt-token features and layer-specific logistic regression; motivates the matched pre-answer comparator.
- Skill-RAG, §§3.1–3.2: https://arxiv.org/html/2604.15771v4 — correctness-trained hidden-state gate and prompt-based skill router; classification labels and routing inputs need explicit comparison.
- These checks were performed during the preceding review. They do not establish a comprehensive novelty search or verify every paper in the bibliography.

## Explicit draft proposals, NOT a frozen experimental protocol

- Binary logistic regression with training-only preprocessing and regularisation chosen by validation macro-F1; 0.5 draft classification threshold; small MLP only for sensitivity analysis.
- Question-disjoint policy-validation subset, separate from probe/layer selection. Sample sizes and feasibility remain open.
- Candidate recovery policy: retrieve when predicted EI probability ≥ validation-selected threshold; otherwise verify using original evidence. Include constant policies; maximise validation recovery accuracy, breaking ties by generated tokens.
- Offline oracle: maximise per-attempt correctness, then minimise recovery-generated tokens; accept either action when tied. Report both-failed cases separately. Accuracy regret measures oracle success minus selected-action success; it is not a unified compute-cost objective.
- Proposed 95% question-group bootstrap; resampling count remains open.
- Exact model/hardware, correctness rule, token/EOS/layer extraction details, dataset configuration, prompts, budgets and operational sign-off remain blockers.

## Scientific boundaries preserved

RQ1 and RQ2, failure-only EI/EU analysis, OTHER handling, independent sufficiency labels, provisional HotpotQA, and the 7–8B model range are retained. Controlled C+/C− perturbations may introduce shortcuts and do not model natural retrieval failures completely. Linear separability is not causation. No experiment or supervisor approval is invented.

## Validation

Tectonic 0.17.0 produced a five-page PDF, inspected page by page. All 21 citation keys resolve; the final log contains no undefined references, missing characters or overfull boxes (some underfull typesetting warnings remain). RQ1/RQ2 are unchanged verbatim. Original bibliography and IEEEtran class are byte-identical. These are document checks, not experimental validation.

Source PDF SHA-256: `bbcd3133738449a83a4956ec9f52b9b31a14ae12ff5c8fa83fb36a4d5ec9b5b9`
