# Maintaining the reader PDFs

The [main index](../README.md#papers) lists the four current drafts. The source of each
date is the manuscript’s LaTeX date. Older review editions keep their original
pagination, reports and archives.

| PDF filename | Canonical manuscript | Bibliography |
|---|---|---|
| tms-2d.pdf | [Two space dimensions](../tms-2d/paper/tex/endpoint.tex) | [References](../tms-2d/paper/tex/references.tex) |
| tms-3d.pdf | [Three dimensions at 11/4](../tex/endpoint.tex) | [BibTeX](../sources/refs.bib) |
| tms-3d-lower.pdf | [Three dimensions above 8/3](../tms-3d-lower/publication/main.tex) | [References](../tms-3d-lower/publication/references.tex) |
| tms-3d-endpoint.pdf | [Three dimensions at 8/3](../tms-3d-lower/endpoint/main.tex) | [References](../tms-3d-lower/endpoint/references.tex) |

## After a correction

1. Make the correction in the canonical project and complete its mathematical review.
   Update the date in its master for a new revision. For a frozen paper, follow
   its amendment process first. Keep reviewed copies unchanged.
2. From the repository root run `python -B tools/build_papers.py`. This rebuilds
   the affected papers, updates the input and PDF fingerprints in `manifest.json`,
   and refreshes the table between the markers in the main README.
3. Inspect the changed PDFs and logs, including title, contents, mathematical displays,
   links, references and page breaks. Run `python -B tools/check.py`. Keep the
   corrected sources, corresponding PDFs, manifest and index together in the same revision.
   Circulation requires separate approval.

Run `python -B tools/build_papers.py --check` to verify the edition without TeX.
A stale input, modified PDF or mismatched table fails this check.
Use `--force` to typeset all papers again, for example after changing the TeX installation.

## Native build

Use Python 3.11 or newer and TeX Live with pdfLaTeX, BibTeX, AMS classes and fonts,
mathtools, Latin Modern, CM-Super, geometry, hyperref and microtype. On Windows the
builder looks for the project’s portable installation in
`%LOCALAPPDATA%\TMS-Papers\texlive\bin\windows`. It also accepts TeX on PATH.
Set `TMS_TEX_BIN` to select a different directory of TeX executables.

The builder copies only the manuscript inputs into a new directory under
`.paper-build/`, prints that location and leaves the logs there. It reads the
shared [KRS macros](../tex/krs.sty) and applies [print spacing](print.tex)
without changing the master or its sections. The [endpoint print settings](tms-3d-endpoint-print.tex)
adjust the horizontal margins for the projection formulas in §2. BibTeX runs for the 11/4 paper.
It compares auxiliary files until references settle and checks the TeX recorder.
A build that encounters an unresolved reference, missing glyph or overfull box
stops before replacing the public files. Shell escape is disabled. Warnings about
unused EPS conversion and the relative path of the shared package are expected.

Only the generated table belongs between the index markers. Keep the filenames
stable. If a manuscript gains a local dependency outside the usual LaTeX inputs,
register it in [the build script](../tools/build_papers.py) and verify the new
manifest. A matching fingerprint establishes which inputs went into a build.
Mathematical correctness and visual approval require separate review.
