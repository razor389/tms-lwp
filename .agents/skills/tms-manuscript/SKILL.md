---
name: tms-manuscript
description: "Draft a mathematical note or assemble a paper in the project's KRS-style LaTeX conventions. Check notation, logical dependencies, bibliography and typesetting."
---

# KRS Manuscript

Read notes/notation.md, tex/krs.sty and the claim status in STATE.md. Keep $\phi$ for height, $u$ for optical function, $\Theta$ for graph second form and $k$ for the time slices. Use the project macros and adjust imported notation explicitly. Check curvature and Raychaudhuri signs against the declared conventions before reusing a display.

For a lemma state the domain, metric regularity, smallness assumptions, norm order, constants and allowed dependencies. Put the proof after the statement and cite the exact source label for each import. State results requiring open inputs as conditional. Label heuristic arguments and counterexample sketches. Keep a section on the remaining inference when the intended application is stronger than the result. Use sources/refs.bib and preserve stable labels.

For a new note work in a separate TeX file until integration is requested. Run the build in README.md. Check unresolved citations and references, overfull boxes and paper-specific notation. For review, give the statement, a dependency list, proof location and residual questions. Typesetting success only checks the document.
