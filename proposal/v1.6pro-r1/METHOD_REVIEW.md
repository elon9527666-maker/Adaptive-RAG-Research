# v1.6pro-r1 — method, figures and example review

Date: 2026-09-10

CONFIRMED: manuscript revision and six-page PDF verification. This records document work, not an implemented or approved experimental protocol. RQ1/RQ2, title, author and the 13 bibliography entries remain unchanged from v1.6pro.

## What changed and where

| Element | Revision | PDF evidence |
|---|---|---|
| Contribution links | Introduction points to method, evaluation and closest-work comparison with an explicit purpose for each reference. | p. 1 |
| Proposed Method | Section III-A specifies eligible training attempts, independent evidence supervision, BCE + L2 objective, train-only scaling, classification threshold kappa and separate recovery threshold tau. | p. 2, Eq. 6 |
| Figure 1 | Five numbered steps connect construction, assessment, representations, readout and action choice. Label-to-fit and fit-to-readout paths distinguish supervision from prediction. Gray components are established operations. | p. 3 |
| Table I | Separate S, A and z columns eliminate broken labels; the same Book A/Mira/Luma example illustrates full and broken support chains. | p. 3 |
| Worked example | Section III-C follows Figure 1 Steps 1–5: construction and independent labels, H-to-score prediction, then both recovery actions and Figure 2 evaluation. Ground-truth labels are not substituted for predicted scores or action outcomes. | pp. 3–4 |
| Action B | EVAR uses the original question, unchanged context and initial answer, without a gold answer, correctness verdict or evidence label. Action A adds evidence then uses the same EVAR instruction. | p. 4 |
| Table II | Existing signal/target and proposed extension are separated; source citations are retained, and columns use readable left alignment. | p. 5 |
| Figure 2 | Correctness-control training explicitly includes resolved A=0 and A=1; S-probes use eligible A=0. Probe-validation includes kappa; policy-validation selects tau. All test comparisons use eligible failures. | p. 6 |
| Final layout | Bibliography uses both columns; all six rendered pages inspected. No visible clipping, overlap, missing glyphs or unresolved references. | pp. 1–6 |

## Method assessment

The research-design chain is explicit: reviewed context variants → generation → independent A/S eligibility → feature extraction → fitted EI score → score-guided action → paired recovery evaluation. The figures, equations and worked example describe this same chain.

The example uses short fictional statements to explain support composition. It does not demonstrate passage-length matching or serve as an accepted mined sample. Full-context review, alias and alternative-chain checks, surface matching and rejection remain necessary for real candidates. Its hypothetical initial answer is Nero; no measured state, score or recovery result is invented.

Figure 1 is an original synthesis of established operations in the proposed study; its gray/blue distinction denotes methodological use, not invention of every component. Table II cites the compared approaches. Internal cross-references explain what each figure/table contributes; adding unrelated citations would not improve the argument.

## OPEN QUESTION — execution details

The inherited `../v1.6pro/OPEN_ITEMS_v1.6pro.md` and `../../docs/PRE_SAMPLE_PROTOCOL_DRAFT.md` still govern unresolved execution choices. These include exact A/rubric/aliases, corpus/miner/query and matching tolerances, token/EOS/layer/state conventions, model/precision/decoding, sample counts, fitting grids and classification-threshold selection criterion, and recovery retrieval/token/parser settings. Kappa and tau are distinct parameters; their numerical values are not selected here. Equation 6 makes the existing regularized logistic design explicit and does not approve a fitting configuration.

No experimental code was changed; no formal sample, probe or recovery was run. The manuscript can be reviewed as a proposed study, but is not yet a fully frozen executable protocol.

## Build evidence

Tectonic 0.17.0 compiled the included source to six pages. All pages were rendered with Poppler and visually inspected after the final edits. Final log has no overfull boxes, missing characters or unresolved citations/cross-references. Five underfull paragraph warnings and font-setup substitution warnings remain; no corresponding visible layout or glyph defect was observed. The local build also emitted a Fontconfig configuration warning. Build metadata and hashes are in `VALIDATION.json`; the retained final log is `build.log`.
