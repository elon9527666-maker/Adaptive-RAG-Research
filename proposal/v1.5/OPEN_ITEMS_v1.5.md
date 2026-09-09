# v1.5 implementation handoff — outside the manuscript

Updated: 2026-09-10

## Current boundary

Experimental work remains paused. v1.5 is a manuscript/source revision, not approval of an executable research protocol. The user plans to use a lower-cost work assistant later; no exact assistant model was specified and this does not change the research checkpoint.

The existing Qwen2.5-7B-Instruct engineering checks are documented in docs/MODEL_FEASIBILITY.md. No formal EI/EU dataset, probe result or recovery evaluation has been verified. Do not re-download the model or repeat completed checks merely to resume work.

## Decisions required before execution

1. **Answer assessment and eligibility:** exact correctness rule, normalisation, aliases, human adjudication, parser, invalid/truncated/empty outputs and initial abstention. The manuscript's binary A applies to resolved assessments; do not force uncertainty into A=0. Recovery abstention scoring remains an existing proposed convention, not approval of a marker/parser.
2. **Evidence and data:** release/config/hash, question IDs, C+/C− construction, replacement tolerance, alternative support paths, split and exclusion rules. HotpotQA remains the initial candidate, not a completed selection/download/annotation.
3. **Single-reviewer procedure:** user is the only human reviewer and has about 30–60 minutes per day. The 10-question/24-hour/full-review plan was proposed but never approved before the user paused experiments. Do not interpret v1.5 as accepting it.
4. **Model and representations:** final checkpoint/revision and numerical settings; pre-answer position, answer/EOS span, last position, layer/index/RMSNorm semantics, padding, storage and a consistent state source. The engineering cached/non-cached comparison found differences; do not mix state paths across splits. Manuscript notation abstracts these unresolved implementation details.
5. **Probe fitting:** candidate L2 regularisation, standardisation, lambda grid, class weighting, classification threshold, layer selection and partition sizes. The regularised loss in v1.5 is a method-level candidate, not a measured or approved recipe.
6. **Independent preflight:** question manifest, prompts, decoding candidates, seeds/repetitions, budgets, acceptance criteria and decision rule. The previous six synthetic questions did not distinguish decoding settings and cannot justify choosing a winner.
7. **Baselines and controls:** concrete confidence/context-only/prompted baselines and feature access; adopted answer-mean pooling is one family, not a duplicated named baseline. A full Probing-RAG controller, alternative rationale prompt or answer-text classifier is not silently added. Claims of benefit remain relative to implemented comparators.
8. **Recovery and reporting:** exact A/B prompts, retriever/corpus/query/top-k/context assembly, token budgets, parser/abstention, constants/policy threshold, cost tie-break, oracle handling, bootstrap count and grouped reporting. Never choose settings using test outcomes.

Record adopted decisions in docs/DECISIONS.md and synchronise the canonical state before formal sample generation. Actual adjudication records are created after outputs exist; the rubric and workflow must be specified before generation. Engineering smoke results are not research results.

## Manuscript-only follow-up

If a PDF is later requested, compile main.tex and verify all pages, tables, equations, references and both figures visually. Do not infer successful compilation from the current static source checks. Keep progress, permissions, build issues and unresolved items in these sidecar/state files rather than reintroducing them into the abstract or conclusion.
