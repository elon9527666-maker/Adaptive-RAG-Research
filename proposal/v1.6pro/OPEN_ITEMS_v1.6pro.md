# v1.6pro execution handoff — outside the manuscript

Updated: 2026-09-10

Experimental work remains paused. The user's authorization covers manuscript revision and source delivery, not protocol freezing or sample generation. Formal decisions must be recorded before execution. Existing Qwen2.5 engineering checks are not formal EI/EU results; do not repeat model downloads or completed checks merely to resume.

## Review first

1. **Scope of construction:** approve or revise the proposed whole-passage replacement. If sentence-level deletion is preferred, define a different source-faithful protocol and update manuscript/state consistently. Neither is an approved execution choice yet.
2. **Contribution and comparators:** review the two contributions and whether the planned q,C / q,C,answer text comparisons and secondary pre+post check fit the small pilot. Do not report full published-system reproductions. A lack of incremental prediction or recovery gain is a valid outcome.
3. **Closest-work boundary:** review SOURCE_AUDIT and the Introduction/Related Work together. The focused search does not prove final novelty; no supervisor approval is recorded.

## OPEN QUESTION — before research sample generation

| Area | Choices still required |
|---|---|
| A(q,y) | Exact Match, token-level F1 or threshold, normalized matching, aliases, human/LLM adjudication, parser, resolved/unresolved, invalid/truncated/empty responses, initial abstention. The A=0 rule determines primary-analysis eligibility and must be frozen first. |
| Evidence and corpus | HotpotQA release/config/hash; corpus snapshot and passage boundaries; question IDs; source titles; supporting links; alternative chains; conflict/OTHER handling. No dataset has been newly downloaded or constructed here. |
| Candidate mining | BM25, dense, reranking or a bounded combination; index/version; query definition; ranking and tie-break; candidate/review caps; source deduplication; disjoint calibration IDs. BM25 is a reference option, not an approved winner. |
| Surface control | Tokenizer-based slot/context tolerances; overlap definition; entity/alias coverage; source style; unique-document count; position rules; exclusion thresholds; matching/subset audit. Earlier draft numerical suggestions remain unapproved. Do not fabricate padding text to meet a tolerance. |
| Evidence review | Independent S/A information views; written missing-link and alternative-chain rationale; single-person review schedule; uncertainty and recheck rules; audit manifest fields. Reviewer sees no target answer/H during S review. No claim of inter-rater agreement. |
| Model/resources | Exact checkpoint/revision; precision/quantization; GPU configuration, available VRAM, batch size, examples and context/output budgets, throughput and storage. The local RTX 4060 8 GB smoke configuration is an engineering candidate only. |
| Pre-answer token | Final context token, final prompt token, assistant marker, or another explicit index. Resolve chat-template semantics. |
| Answer pooling | Exact generated span; inclusion/exclusion of EOS and other special tokens; reasoning versus final-answer text; empty span behaviour. |
| Final token | Last answer token before EOS versus EOS state; ensure the chosen state actually exists on the selected extraction path. |
| Layers | Layer numbering and returned-state mapping; embedding participation; raw versus final-normalized last layer; layers analysed and layers saved. |
| Padding and state source | Variable lengths and masks; one consistent cached-generation or forward path for all splits; persistence dtype, filenames and checks. Cached and full-forward states were not bitwise equal in engineering checks. |
| Decoding preflight | Separate question manifest; model-appropriate greedy/sampling candidates; seeds/repetitions; stop/truncation checks; acceptance and selection criteria. Six synthetic cases did not select a decoding winner. |
| Fitting and inference | Split counts, scaling, class weights, L2 grid, layer search, classification threshold, confidence/text baselines, feature access and capacity matching. The correctness-trained comparator needs both correct and incorrect training-question attempts and validation-only score orientation. Extra pre+post dimensions require explicit accounting. |
| Recovery | A/B prompts; corpus/retriever/query/top-k; exclusion or allowance of original missing passage; enlarged-context limits; token caps including verification; parser/abstention; cost/oracle ties; stochastic replication. Both start independently from the same initial failure. |
| Reporting | Group-bootstrap procedure/count; unresolved recovery handling; matched-subset exclusions; class support and failure yields; whether the eligible sample count supports fitting or only descriptive feasibility. |

Only the user currently reviews answers/evidence, for approximately 30–60 minutes per day. The earlier 10-question / 24-hour plan was proposed, not approved. Do not resume that queue while experiments are paused. Using a lower-cost work assistant later does not itself change the research model.

Before implementing, reconcile this draft with docs/PRE_SAMPLE_PROTOCOL_DRAFT.md and record actual approvals in docs/DECISIONS.md. Never silently treat a newer manuscript sentence as execution approval. PRE_SAMPLE_PROTOCOL_DRAFT.md is intentionally unchanged by this source revision.

## If a PDF is requested later

Use this version's main.tex, then inspect all pages and the two figures/two tables. Static checks do not verify compilation, pagination, typography, or readable diagram layout. Keep these operational notes out of the manuscript body.
