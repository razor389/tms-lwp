# Timelike minimal graphs at the Sobolev endpoint

**Mathematical review draft · 22 December 2026**

[Read the 58-page PDF](endpoint-review.pdf) · [Open the offline HTML](endpoint.html) · [LaTeX master](endpoint.tex)

The proposed Theorem 1.1 is on **pages 2–3**. For real scalar data in $H^{11/4}\times H^{7/4}(\mathbb R^3)$ with $Q(d\phi)\ge q_*>0$ initially, the claim is a common lifespan on bounded sets, persistence at higher orders, strong continuous dependence and uniqueness among pointwise timelike distributional solutions with continuous endpoint state. The proof stays in harmonic graph coordinates. It also claims an $L^2$ estimate for differences of slopes on Euclidean balls shrinking at unit speed.

Three AI referee passes on the assembled proof led to clarifications of the dependence on the prescribed bounds in Theorem 1.1 and the restart margin in Lemma 12.1. The subsequent notation revision, the curvature flux discussion on page 2 and the slice example in §5.3 have received a self-check only. Human verification is pending.

## From the geometry to the scalar waves

Page 2 explains how the slice curvature estimate at $11/4$ relates by scaling to the null curvature flux in KRS. Pages 3–5 introduce the one-forms $G_b=\Theta(\cdot,e_b)$, the comparison with $d\psi$ and the geometric notation. The slice normal $T$ and the timelike frame vector $e_0$ play different roles. On page 22 the identity for $\mathbf D(\sqrt Q\,W)$ relates the frame construction to the balanced multiplier of Ai, Ifrim and Tataru. The KRS strategy appears most directly on pages 28–36, where we use the scalar parametrix to estimate a covariant system.

The [slice example on pages 24–25](endpoint.html#section-5.3) rules out a uniform $H^1_x$ estimate for the spatial connection below height order $11/4$ on these slices. It leaves the regularity threshold for the Cauchy problem open.

## Suggested order of review

Read pages 2–5, then compare **Proposition 5.1 on pages 20–21** with its proof on **pages 37–39**. At $\lambda=2^j$ one needs a gain of $\lambda^{-1/12}$ for the $L^3_tL^6_x$ norm of $P_j\Theta$ on one interval. Adding cubes over $O(\lambda^{7/29})$ intervals after the mass bound leaves only $\lambda^{-1/348}$. A logarithmic or power loss must be accounted for before invoking absolute summability. This calculation is on a given smooth graph. Construction and uniqueness come later.

| PDF pages | Estimate to scrutinize | Main question |
|---|---|---|
| 5–13 | [Corrected phase (3.18)](endpoint.html#opt:defect) | With $F=a+h$ and $\widetilde u=u+hc$, do the tangential projection and the exact graph equation remove every dangerous linear term, including in the time slots? |
| 13–17 | [Fixed-time comparison (3.20)–(3.21)](endpoint.html#opt:opnorm) and [initialization (3.7)](endpoint.html#opt:inverse) | Does the paired operator stay bounded when $\lambda h$ is large? Does the weighted inverse control the full gradient, including outside the data band at an arbitrary chosen time? |
| 17–20 | [Angular measure (4.3)](endpoint.html#opt:sublevel) | Does the perturbed phase preserve the required sublevel area at every $\nu\ge\lambda^{-1}$, including close to a cone generator? |
| 20–28 | [Frame (5.9)](endpoint.html#fm:connection) and [nearby traces (5.16)](endpoint.html#fm:omega) | Is an undifferentiated increment retained in each time and skew slot? Can one square sum the nearby-slice bounds without interchanging the supremum and sum? |
| 28–33 | [Simultaneous derivative (6.4)](endpoint.html#fm:joint) and [recovery (6.9)](endpoint.html#fm:return) | Do the projected normal tails gain the factor $r$ before the kernel derivative costs $r^{-1}$? Are the density, time jump and two signs retained? |
| 33–36 | [Spatial output (7.1)](endpoint.html#fm:formestimate) | Are the constants multiplying the recursive supremum independent of the band endpoints once the two inverse weights in (7.9) are used? |
| 37–39 | [Energy return (8.5)](endpoint.html#fm:absorb) | Is the full mass finite before absorption? Are both midpoint trace errors and the shortest intervals covered? |
| 39–51 | [Jet bound (9.15)](endpoint.html#ev:lowerinduction) and [local vertical energy (10.6)](endpoint.html#ev:localvertical) | Is the slope threshold independent of the integer order? Does subtracting a fixed mean suffice on a shrinking cone without a bound on the height difference? |
| 51–55 | [Approximation (11.3)](endpoint.html#eq:tail) and [tangent argument (12.3)](endpoint.html#eq:tangent) | Is restart justified before rough uniqueness? Does the competitor require only the continuous endpoint state and timelikeness? |
| 55–58 | [Comparison (13.4)](endpoint.html#eq:intersection) and [synthesis (13.6)](endpoint.html#eq:synthesis) | Are constants uniform on thin intersections? Can the spatial estimates be summed with the time supremum inside each block? |

The most useful objection identifies the first unsupported formula, the available input norms at that step and any missing power or dependence of the constant. A counterexample to an intermediate estimate would identify a failure of this proof route.

## Reading and rebuilding

The HTML contains its fonts and equations. The PDF was printed from this HTML with KaTeX and Chromium. Its page numbers refer to that rendering. The LaTeX master uses the six adjacent section files, [krs.sty](krs.sty) and [refs.bib](../sources/refs.bib). The source was checked for matching environments, cross-references and citations. A native TeX build has not been run successfully in the preparation environment.

With TeX Live, latexmk, BibTeX, AMS, mathtools, Latin Modern, geometry and hyperref available, run the following from the extracted directory.

~~~sh
cd tex
latexmk -pdf -interaction=nonstopmode -halt-on-error endpoint.tex
~~~

The native output name is **endpoint.pdf**. The included review PDF retains its own filename. Equations, statements and cross-references are the preferred locators across renderings.
