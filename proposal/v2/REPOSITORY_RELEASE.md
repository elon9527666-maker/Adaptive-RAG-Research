# v2 repository archive

Date: 2026-09-10

The user authorized repository publication with “可入仓库” and supplied `易凡皓v2.pdf`. This directory archives that PDF unchanged as `manuscript_v2.pdf`, alongside the previously delivered v2 LaTeX source. Use `v2.tex` as the source entry; `v2_source.zip` is the original source-only download.

The original source package, including `README.md`, `REVISION_NOTES_v2.md` and `VALIDATION_v2.json`, is preserved byte-for-byte. Its statements about no PDF, no visual QA and no Git publication describe the earlier source-generation stage. This release record and `PDF_REVIEW_v2.json` document the subsequent PDF review and repository preparation.

## Provenance and scope

- The source integrates this conversation's Abstract, Introduction / Contributions, Preliminaries and Proposed Method reviews. Their exact snapshots are included under `review_snapshots/`.
- The source baseline is `proposal/v1.6pro/`, not `v1.6pro-r1/`. v2 does not imply that every r1 change has been merged. All previous versions remain available.
- Publication is prepared from remote main `4151d6957bc486686b7732fa311917d67dd01284` in an isolated clone. The original dirty research checkout is left untouched.
- This is a research proposal. The example scores and thresholds remain hypothetical; no experiments, protocol freezing or new research conclusions are part of this archive.

## Supplied PDF review

The supplied PDF has 8 pages. All pages were rendered and visually inspected; the title, revised abstract, methods, figures, tables and bibliography are present. Its metadata identifies pdfTeX-1.40.29. The file was not edited or recompiled for this archive. The original build log is unavailable, so this review does not establish a reproducible or byte-identical source-to-PDF build.

Known layout issues retained in the supplied artifact:

1. Page 4, Figure 1: the arrow label “both outcomes” overlaps text in the “Paired recovery evaluation” node. A later layout-only revision should move or remove the arrow label, then recompile and inspect the figure.
2. Page 8 contains only references [10]–[13] in the left column, leaving substantial whitespace. Pagination can be adjusted in a later layout pass.

Archiving does not mean final layout acceptance. The supplied PDF's SHA256 is `bce6ba8258faf403d7dec58439dde247c6721dd4dc9e1ef5064cf91d6c23a3ae`.
