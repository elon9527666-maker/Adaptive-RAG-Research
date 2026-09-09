# v1.5 revision notes

Date: 2026-09-10
Deliverable: English research-paper-style manuscript and LaTeX source; no PDF requested.

## Source provenance

The locally verified starting source is the repository's v1.3 main.tex/proposal_body.tex and its unchanged 21-entry bibliography. No local v1.4 artifact was found in the checked proposal and workspace output directories. The user referred to v1.4 and supplied the editorial problem directly; v1.5 implements that instruction without claiming to have inspected a missing v1.4 file.

The original supervisor PDF and existing v1.2/v1.3 PDFs are unchanged. The new title, author block and RQ1/RQ2 remain as in the verified source. Closest-work comparisons follow the preceding source-backed review in docs/PROPOSAL_V1_3_SUPERVISOR_REVIEW.md.

## Editorial changes

- Removed project-status and approval language from the abstract, method and conclusion. No repeated not-new/not-frozen/not-approved disclaimers remain in the manuscript.
- Reorganised the manuscript as Abstract, Introduction/Contributions, Preliminaries, Method, Related Work, Evaluation Design, Discussion and Limitations, Conclusion.
- Retained honest study-design language without adding a Results section, measured performance, model-success claims or completed-experiment tense.
- Added a diagnostic information-path figure: annotation supplies training targets; internal features supply predictions. Added a separate selection/evaluation figure distinguishing the two validation roles and test outcomes.
- Added an illustrative paired-context table and a worked symbolic probe example, including possible misclassification. No illustrative numerical scores or fabricated hidden vectors are used.
- Added a closest-method comparison table and a comparison-to-purpose table.
- Replaced the potentially duplicate Probing-RAG-style feature baseline with explicit attribution of answer-mean pooling as an adopted feature family. A full controller reproduction or a change to rationale generation is not silently included.
- Kept EVAR and the matched supplementary-retrieval intervention; shortened the prompt to explanatory content. The exact executable prompts and marker/parser choices remain in the external technical checklist.
- Removed decoding tutorials, environment setup details and engineering smoke results from the manuscript. Preserved scientific limits in one Discussion section, including single-reviewer bias, controlled perturbations, predictive versus causal interpretation and numerical-configuration scope.

## Supervisor-response mapping

| Comments | v1.5 response |
|---|---|
| C01/C02 | Existing specific title retained; Contributions is an Introduction subsection |
| C03/C04 | Related-work comparison table separates features, supervision and task; pooling overlap acknowledged through attribution |
| C05/C08/C09 | Contributions name the diagnostic procedure, matched comparison and recovery evaluation; explicit readout/loss and comparison-purpose table |
| C06/C07/C10 | Preliminaries define established components; two figure sources show computation and evaluation; example traces target versus prediction |

## Technical boundary and validation

The manuscript describes a method and evaluation design. The present-tense definitions do not freeze an experiment or approve the unconfirmed single-reviewer/preflight settings. See OPEN_ITEMS_v1.5.md for implementation requirements. In particular, the displayed L2 penalty is a concrete candidate regularised-readout specification; its adoption, lambda grid and fitting settings still require experimental protocol decisions.

Static checks are recorded separately in VALIDATION_v1.5.json. No TeX engine was run, no PDF was generated, and no rendered-layout QA was performed. Figure/table placement and rendered line widths still require checking if PDF compilation is later requested. Reference-key consistency is not a full verification of the bibliography's metadata.

No model experiment, benchmark download, Git commit or push is part of this revision. Experimental work remains paused until the user explicitly resumes it.
