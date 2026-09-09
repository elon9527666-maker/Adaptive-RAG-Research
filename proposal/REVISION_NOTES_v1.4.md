# Proposal v1.4 revision notes

Date: 2026-09-09

Status: focused proposal revision for review. No formal EI/EU experiment was run, no protocol was frozen, and no supervisor approval is claimed.

## Baseline and evidence boundary

- Base: the locally verified v1.3 source and six-page PDF described in `docs/PROPOSAL_V1_3_SUPERVISOR_REVIEW.md`.
- The GitHub `main` ref was checked read-only before editing and still pointed to `4242341`; the local research repository contained later committed and uncommitted work. To avoid overwriting that dirty worktree, v1.4 was authored in an independent workspace.
- The title, RQ1/RQ2, EI/EU definitions, known-failure scope, paired evidence design, EVAR action and two-action offline evaluation are retained.
- The 21-entry bibliography and `IEEEtran.cls` are byte-identical to v1.3.

## Supervisor requirements addressed

| Requirement | v1.4 response |
|---|---|
| C01 | Retains the descriptive v1.3 title. |
| C02 | Keeps Expected Contributions inside the Introduction. |
| C03/C04 | Adds a full-width comparison table for Probing-RAG, Knowing Before Answering, Skill-RAG, a matched text-only baseline and this study. It identifies feature access, token span/processing, readout, supervision/sample and role. |
| C05 | Rewrites contribution 1 as a controlled diagnostic procedure using explicit labels, eligibility and standard probes under direct comparison; it does not claim a new probe architecture. |
| C06/C08/C10 | Replaces the workflow-only figure with a two-panel diagnosis/evaluation diagram showing external A/S labels, gold z, H-to-feature-to-linear-readout prediction p, train-only loss, separate validation stages and paired actions from the same initial attempt. |
| C06/C10 | Extends the Mira/Nero/Luma example into a compact table separating audited support, A/S-derived truth and illustrative p/tau predictions. The deliberately fictional scores include errors so context construction does not determine the prediction. |
| C07 | Keeps established/offline components distinct from the proposed diagnostic procedure; it does not present the evaluator or evidence annotator as online RAG components. |
| C09 | States what each comparator tests and prevents an identical Probing-RAG-style answer-mean feature from being counted twice. |

## P1 revisions

1. Compresses decoding/preflight explanation to its design principles and redirects unresolved values to the protocol appendix.
2. Narrows the post-answer claim to incremental predictive value under matched information/readout budgets and adds a visible q/C/answer text-only comparator.
3. Updates feasibility accurately: a fixed-revision Qwen2.5-7B-Instruct NF4 engineering smoke check passed short synthetic loading/generation/state/save checks with about 6.02 GiB peak reserved memory. It explicitly does not validate formal workloads, research accuracy, quantisation effects or state-path equivalence.
4. States the one-reviewer limitation: concealment, delayed review and unresolved-case exclusion do not remove recall bias or support inter-rater agreement.
5. Describes representations as belonging to one fixed initial sequence and leaves cached generation versus identical-sequence full-forward recomputation open; formal splits must use one verified path consistently.

## Still open

Answer correctness and aliases; evidence adjudication and single-reviewer procedure; dataset version and sample/split sizes; final checkpoint and numerical configuration; decoding and preflight acceptance criteria; answer/EOS/layer/mask/storage semantics; cached versus full-forward state path; baseline implementation details; recovery query, assembly, prompts, parsing and budgets.

These remain proposal or protocol questions. They were not selected from probe/test performance and were not silently frozen in this revision.

## Build and QA

- Compiled with Tectonic 0.17.0 to six pages.
- All six pages were rendered at 144 dpi and visually inspected.
- No visible clipping, overlap, broken table, missing figure element or orphan reference page was observed.
- The final log contains no unresolved citation/reference, missing-character or overfull-box warning. Font substitution and underfull spacing warnings remain, as in the prior toolchain.
- PDF text and source checks confirm the title, both RQs, EI/EU definitions, EVAR, the matched text-only baseline, one-reviewer limitation and engineering-smoke evidence are present.

This QA validates the document artifact, not the proposed research method or any experimental claim.
