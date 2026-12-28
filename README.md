# Timelike minimal graphs in harmonic graph coordinates

These four research drafts study local well-posedness for the scalar timelike minimal surface equation. The data are the initial graph height and its time derivative. All four proofs await independent expert verification.

## Papers

<!-- papers:start -->
| Space | Initial data | Paper | Source | Draft date |
|---|---|---|---|---|
| Two dimensions | $H^{7/3}\times H^{4/3}$ | [PDF, 39 pp.](papers/tms-2d.pdf) | [LaTeX](tms-2d/paper/tex/endpoint.tex) | 25 December 2026 |
| Three dimensions | $H^{11/4}\times H^{7/4}$ | [PDF, 49 pp.](papers/tms-3d.pdf) | [LaTeX](tex/endpoint.tex) | 22 December 2026 |
| Three dimensions | $H^s\times H^{s-1}$ for $s>8/3$ | [PDF, 95 pp.](papers/tms-3d-lower.pdf) | [LaTeX](tms-3d-lower/publication/main.tex) | 27 December 2026 |
| Three dimensions | $H^{8/3}\times H^{5/3}$ (unweighted endpoint) | [PDF, 35 pp.](papers/tms-3d-endpoint.pdf) | [LaTeX](tms-3d-lower/endpoint/main.tex) | 28 December 2026 |
<!-- papers:end -->

The two-dimensional paper treats the $7/3$ height exponent. In three dimensions the $11/4$ paper develops the geometric argument at that regularity, including a spacetime estimate for the second fundamental form. The $s>8/3$ paper extends the range of data and gives a separate uniqueness argument in a broader class.

The [unweighted $s=8/3$ endpoint paper](papers/tms-3d-endpoint.pdf) is a sequel to the [$s>8/3$ paper](papers/tms-3d-lower.pdf). The [reading guide](tms-3d-lower/review/2026-12-28-endpoint-specialist-guide.md) identifies the estimates it uses from the earlier paper and the new argument at equality.

After a reviewed correction, run `python -B tools/build_papers.py` to refresh the affected PDFs and this table. The root check flags stale editions. See [Maintaining the papers](papers/README.md) for the source map and verification steps. The older review PDFs below have their own pagination.

## Review materials for the three-dimensional $11/4$ paper

Start with [Theorem 1.1 on pages 2–3](tex/endpoint-review.pdf#page=2), the [review guide](tex/REVIEW.md) and the [dependency audit](work/M1-01.md). The [offline HTML](tex/endpoint.html) includes linked formulas. The [LaTeX master](tex/endpoint.tex) uses six section files, krs.sty and the existing bibliography. This draft covers the argument through A13. The subsequent results on higher variations are separate. Expert verification remains pending.

The [review package](endpoint-review.zip) contains the paper, the editable sources, a guide and the dependency table. Regenerate it with `python3 tools/package_review.py` after rebuilding both renderings and checking the guide's page numbers.

The [strategy and regularity note](work/M1-02.md) compares the frame identity with AIT, explains where the KRS scalar parametrix strategy enters and distinguishes a necessary regularity for the slice estimate from the interval summation calculation.

Run the following from the project root for structural checks and a native build when TeX is available.

~~~sh
python3 tools/check_manuscript.py
cd tex
latexmk -pdf -interaction=nonstopmode -halt-on-error endpoint.tex
~~~

The original review PDF was printed from the HTML. To reproduce this rendering with existing local Node, KaTeX, Playwright and Chromium installations, use the following from the project root. The KaTeX package root must contain its dist directory and license. The two arguments to the print script are optional when Playwright resolves locally with its configured browser.

~~~sh
python3 tools/check_manuscript.py --katex PATH_TO_KATEX
node tools/print_review.cjs PATH_TO_PLAYWRIGHT PATH_TO_CHROMIUM
~~~

## Start a session

Extract the archive and open the **tms-krs** directory itself in Codex, including the hidden .agents and .codex directories. Review the files and trust the project in your Codex client if prompted. No global installation, model selection or account changes are needed. The coordinator reads [AGENTS.md](AGENTS.md). Paste the following prompt.

> Use $tms-session to continue from STATE.md. Follow the active review question with an independent derivation and referee. Save the actual proof or the first failure, update the state, and run the checks. Use KRS notation throughout.

The same prompt works from the command line after changing into the extracted folder.

```sh
codex 'Use $tms-session. Continue the active review question from STATE.md with a fresh referee. Record the derivation and update STATE.md.'
```

For subsequent sessions use `$tms-session Continue the active claim in STATE.md with a fresh referee.` Each session is bounded. No background agents run after the session ends. If your client does not expose custom agents, ask the coordinator to open the corresponding role and workflow files and run the passes serially. All instructions are plain text.

## Where to begin mathematically

| Read | Purpose |
|---|---|
| [STATE.md](STATE.md) and [M1-01](work/M1-01.md) | Current review status, proof dependencies and first estimate to reproduce |
| [Conventions](notes/notation.md) | KRS notation, optical signs and translation from AIT and MR |
| [Energy and flux](notes/energy.md) | Balanced frame, Codazzi current, frequency localization, geometric multilinear estimates and Jacobi stability |
| [Optics](notes/optics.md) | Flat trace, proposed conjugacy obstruction, corrected phase and interval budget |
| [Conditional flux calculation](tex/flux.pdf) · [LaTeX source](tex/flux.tex) | Two-page derivation assuming the frame bound |
| [Reading map](sources/reading.md) · [BibTeX](sources/refs.bib) | Fourteen primary references, versioned locators and limits of applicability |
| [Attempt format](work/record.md) | What to preserve across sessions |

The project distinguishes the symmetric deformation tensor from the full connection. The latter is required by the proposed div–curl argument. The conditional note records exactly where it enters.

## Workflows

| Invoke | Example request |
|---|---|
| $tms-session | Continue the first unresolved claim and get an independent review. |
| $krs-geometry | Expand the approximate null flux including lapse and both signs of the defect. |
| $tms-energy | Test the frame construction for the antisymmetric part of the connection. |
| $tms-parametrix | Compute the largest transport error for the corrected phase on one slab. |
| $tms-multilinear | Track the cap factor in the Plancherel argument and the cost of the cap sum. |
| $tms-counterexamples | Check the proposed focusing example under time translation and graph scaling. |
| $tms-referee | Find the earliest unsupported use of a null flux or a uniform frequency envelope. |
| $tms-sources | Check exactly what AIT Lemma 7.4 proves and where its hypotheses enter. |
| $tms-manuscript | Write a reviewed lemma using the existing notation package and bibliography. |

## Offline checks

Use Python 3.11 or newer. No Python packages are required. Run from the project root.

```sh
python3 tools/check.py
python3 tools/algebra.py --samples 32 --seed 937
python3 tools/scales.py --alpha 1/3 --beta 2/3
python3 tools/scales.py --alpha 1/2 --beta 1
python3 tools/scales.py --sigma 4/7
python3 tools/scales.py --sigma 11/18
```

The calculations use rational arithmetic. In the scale script, $M=\lambda^\beta$ and the proposed number of windows is $O(\lambda^\alpha)$. The slope index $\sigma$ selects the balanced exponents from [S1-01 (A2)](work/S1-01-scales.md). Change either exponent to test a new partition. These are necessary bookkeeping checks. They do not certify estimates or a theorem.

## Sources and writing

The project includes links and annotations for the external literature. Copies of those papers stay in a local cache. Downloads are optional and only occur on an explicit fetch command. From a network-enabled environment with access to arXiv, use

```sh
python3 tools/papers.py list
python3 tools/papers.py fetch ait krs sz3
python3 tools/papers.py pages ait 56 59
```

The page reader uses Poppler's pdftotext and physical PDF pages. Inspect the PDF for subtle typesetting. The source cache is ignored by Git. The journal-only entry has a direct link. An offline client can still work through all local derivations and record pending source checks.

To rebuild the sample using a standard TeX Live installation with latexmk, BibTeX, AMS, mathtools, Latin Modern and hyperref, run

```sh
cd tex
latexmk -pdf -interaction=nonstopmode -halt-on-error flux.tex
```

The macros live in [krs.sty](tex/krs.sty). Keep new proofs in separate files until reviewed. For details of project discovery, see the official [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/), [skills](https://developers.openai.com/codex/skills/) and [subagents](https://developers.openai.com/codex/subagents/) guides.
