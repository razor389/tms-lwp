# Timelike minimal graphs in 3+1 dimensions

[Lecture notes (PDF)](seminar.pdf) · [Interactive reader](seminar.html) · [TeX source](seminar.tex) · [Mermaid diagrams](proof-maps.md)

These notes accompany the [22 December 2026 review draft](../tex/endpoint-review.pdf). The proposed Theorem 1.1 remains under review. The notes explain the argument and give worked calculations. No independent proof certification is claimed.

Start with [the projection identity](seminar.html#lecture-0) and the [map on page 3](seminar.pdf#page=3). Cover one incoming arrow at the comparison in §7 and ask what would go missing. Then follow the two branches through Lectures 2 and 3. Both the PDF and the offline reader let you select a box to jump to its explanation. The PDF footers take you back to the maps.

## Six maps of the argument

| Map in the reader | Page in the notes | Question to take to the paper |
|---|---|---|
| [The whole argument](seminar.html#fig-route) | [3](seminar.pdf#page=3) | Why does Proposition 5.1 have to wait for §8? |
| [Gauss and Codazzi](seminar.html#fig-gauss) | [8](seminar.pdf#page=8) | Which consequence of the ambient commutator also needs minimality? |
| [Comparison waves](seminar.html#fig-optics) | [19](seminar.pdf#page=19) | What is missing after the pointwise phase defects have been estimated? |
| [Spatial outputs](seminar.html#fig-transfer) | [30](seminar.pdf#page=30) | Where do the wave, comparison error and recovery error go? |
| [Two absorptions](seminar.html#fig-energy) | [39](seminar.pdf#page=39) | Which step replaces the unknown smooth size by the initial size? |
| [Construction and uniqueness](seminar.html#fig-cauchy) | [43](seminar.pdf#page=43) | How can we restart the constructed flow before proving uniqueness? |

## Two experiments

* In [Figure 6](seminar.html#fig-tilt), vary the time slope through $v=1$. Watch the two coordinate speeds and the position of the time vector. Check which sign changes while the slices remain spacelike.
* In [Figure 14](seminar.html#fig-powers), compare $\sigma=4/7$, $3/5$ and $11/18$. Decide which of the frequency sums is at risk before checking Exercise 5.

The reader embeds the math fonts, diagrams and controls. Choose **Enlarge** to scroll through a diagram on a narrow screen. Links to the paper use the existing sibling folder named `tex`. The notes and diagrams themselves work offline.

## Reading alongside the paper

| Lecture | Question | Pages in the review draft |
|---|---|---|
| [1. Height and curvature](seminar.html#lecture-1) | What can the regularity of the data tell us on one slice? | [2–6](../tex/endpoint-review.pdf#page=2), [24–25](../tex/endpoint-review.pdf#page=24) |
| [2. One-form energy](seminar.html#lecture-2) | How do four frame vectors turn bending into approximate wave gradients? | [5–6](../tex/endpoint-review.pdf#page=5), [20–28](../tex/endpoint-review.pdf#page=20) |
| [3. Scalar waves](seminar.html#lecture-3) | Why correct the phase, and what remains to prove about the operator? | [7–20](../tex/endpoint-review.pdf#page=7) |
| [4. Spatial outputs](seminar.html#lecture-4) | How can an input-localized wave control one spatial output of a tensor? | [28–36](../tex/endpoint-review.pdf#page=28) |
| [5. Time intervals](seminar.html#lecture-5) | Where does the gain of $1/348$ come from, and how does energy return to the initial data? | [36–46](../tex/endpoint-review.pdf#page=36) |
| [6. The Cauchy problem](seminar.html#lecture-6) | Why does a low-order comparison suffice for a strong limit and uniqueness? | [46–58](../tex/endpoint-review.pdf#page=46) |

## Editing and rebuilding

Edit [overview.tex](overview.tex) or the six numbered TeX files. The master loads the existing [KRS macros](../tex/krs.sty) read-only. All 18 vector figures are included as individual PDFs for native TeX. The linked HTML and supplied PDF were built with Node, KaTeX, Mermaid 11 and Playwright Chromium from the same sources. A native TeX compile has not been checked.

Edit the six Mermaid blocks in [proof-maps.md](proof-maps.md). The comments pair node names with exact subsection titles. [flowcharts.cjs](flowcharts.cjs) checks those titles and renders each graph. [geometry.cjs](geometry.cjs) draws the surfaces, normal planes, ray and comparison diagrams. [diagrams.cjs](diagrams.cjs) draws the shorter overview, shrinking ball and exponent plot.

From this folder, with those packages already available, run

~~~sh
node build.cjs
~~~

Optional positional arguments are the KaTeX package directory, Playwright package directory, Chromium executable and Mermaid package directory, in that order. The build also looks for Mermaid next to KaTeX. It reads the [draft HTML](../tex/endpoint.html) for equation and statement anchors. It renders the TeX subset used here, checks links, diagram targets, graph presets and mobile widths, then prints the PDF with linked contents. It writes only inside this directory.

For a native article with standard LaTeX packages, run the following here. The distinct job name preserves the supplied PDF.

~~~sh
latexmk -pdf -jobname=seminar-native -interaction=nonstopmode -halt-on-error seminar.tex
~~~
