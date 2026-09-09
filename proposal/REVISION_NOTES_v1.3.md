# Proposal v1.3 revision notes

Date: 2026-09-08
Status: proposed protocol clarification; no model experiment performed.

## Sources and scope
- User accepted the new title in this conversation and requested another proposal revision.
- Action B and decoding details derive from the subsequent discussion; adopting them in this draft is not final protocol freeze or supervisor approval.
- Hardware provenance: docs/PROJECT_CONTEXT.md, 2026-09-08 resource record. Original supervisor PDF and source A/B remain unchanged.
- RQ1/RQ2, EI/EU eligibility, evidence perturbation and the bibliography are unchanged.

## Changes
1. Adopt the user-selected descriptive title.
2. Define B as one-call Evidence Verification and Answer Revision (EVAR), with unchanged context, original answer, evidence IDs, no gold labels and no explicit error feedback. Include a candidate prompt and illustrative outcomes, not experiment results.
3. Match A's revision prompt, original-answer access, decoding and generation limit; A additionally retrieves evidence. Report retrieval and added-input cost. Add direct retry as an auxiliary control, outside the two-action oracle.
4. Make abstention-as-unsuccessful-recovery an explicit proposed convention; final marker/parser/scoring remain open.
5. Add separate preflight validation of decoding, multiple sampling seeds, repetition/truncation/quality/cost checks and a ban on choosing settings by EI/EU probe performance. Candidate probabilities do not replace answer evaluation.
6. Synchronise the laptop constraint already recorded in the canonical documents. Quantisation is a candidate and feasibility is unverified.

## Still open
Exact checkpoint and thinking mode; quantisation/compute precision; preflight sample size/seeds/acceptance criteria; correctness and evidence adjudication; extraction token/EOS/layers/masks; final prompts, token limits, stopping and abstention; retrieval query/depth/assembly; storage and formal sample counts.

## Verification
Tectonic 0.17.0 compiled a six-page PDF. All six rendered pages were visually checked; no overlap or clipping was observed. RQ1/RQ2 are unchanged; all 21 citation keys resolve; bibliography/class bytes are unchanged. The final log has no unresolved citations/references, overfull boxes or missing characters, with font-substitution and underfull warnings remaining. See docs/PROGRESS.md. No implementation or experimental result has been verified yet.
