# Timelike minimal graphs in two space dimensions

[Read the course PDF](course.pdf) · [Open the interactive reader](course.html) · [Download the offline packet](course-kit.zip) · [Edit the TeX](course.tex)

These sixteen lectures accompany the [25 December 2026 verification draft](../paper/review/endpoint.pdf). The audience is a graduate student with a first course in PDE at the level of Evans and Fourier analysis at the level of Muscalu and Schlag, volume I. Pages 2–5 introduce the geometry and estimates. All sixteen exercises link to worked answers, with return links.

**For the comparison of methods, start on [page 9](course.pdf#page=9).** Both AIT and the present argument reduce general graph data locally to perturbations of affine solutions. Their treatments of energy and dispersion then differ. MR use the freedom of parametrization to impose a balanced gauge in three space dimensions. The tilted-slab calculation on page 12 explains why the time foliation matters to a mixed norm.

| Lectures | Focus | Draft |
| --- | --- | --- |
| [1–2](course.html#p6) | First variation, proposed theorem, earlier work | [Section 1](../paper/review/endpoint.html#sec:problem) |
| [3–4](course.html#p13) | Plane coordinates, two wave operators, endpoint exponents | [Sections 3–5](../paper/review/endpoint.html#sec:plane) |
| [5–6](course.html#p19) | Positive currents, moving frames, packets and the two signs | [Frame](../paper/review/endpoint.html#sec:frame), [trace](../paper/review/endpoint.html#sec:wavetrace) |
| [7–9](course.html#p25) | Smoothing frequency, rays, the phase correction and the operator error | [Sections 7–9](../paper/review/endpoint.html#sec:operator) |
| [10–11](course.html#p35) | Chords and one-forms with curl | [Section 6](../paper/review/endpoint.html#sec:observe) |
| [12–13](course.html#p42) | Codazzi, translations and integrated recovery | [Sections 10–11](../paper/review/endpoint.html#sec:codazzi) |
| [14–15](course.html#p49) | Linearized energy, smooth construction and continuity | [Sections 12–14](../paper/review/endpoint.html#sec:jacobian) |
| [16](course.html#p57) | Contact, restart, comparison and gluing | [Sections 15–16](../paper/review/endpoint.html#sec:contact), [Section 2](../paper/review/endpoint.html#sec:localization) |
| [Answers](course.html#p62) | Solutions and [primary reading](course.html#p66) | [Proof dependencies](../paper/DEPENDENCIES.md) |

The reader works offline. Its controls change [the tilt](course.html#p12), [the sector aperture](course.html#p22) and [the smoothing exponent](course.html#p25). Extract the whole packet to keep the links to the companion draft. The packet also contains an expanded course.tex, the shared style and four PDF figures.

## Status and sources

This is an exposition of the draft's proposed single order $H^{7/3}\times H^{4/3}$ in physical graph coordinates. Detailed proofs of the technical estimates remain in the companion draft. No optimality claim or new research result is intended. Internal independent calculations checked the frame and chord cancellations, the packet and the endpoint summation. A separate referee read the lecture calculations and exercise solutions. The theorem awaits expert review.

For the graph results see Ai, Ifrim and Tataru [v2, Theorem 1.3](https://arxiv.org/pdf/2110.15296v2#page=6), [Lemma 7.4](https://arxiv.org/pdf/2110.15296v2#page=56) and [Sections 11.1 and 11.4–5](https://arxiv.org/pdf/2110.15296v2#page=111). For the parametric results see Moschidis and Rodnianski [v1, Section 2.4 Remark 2](https://arxiv.org/pdf/2504.01244v1#page=14), [Theorems 3.2–3.3](https://arxiv.org/pdf/2504.01244v1#page=17) and [Definition 4.2](https://arxiv.org/pdf/2504.01244v1#page=19). The null notation follows Klainerman, Rodnianski and Szeftel [v3, Definition 5.3](https://arxiv.org/pdf/1204.1767v3#page=36).

## Rebuild

Run from tms-2d with the project's existing Node, KaTeX, Playwright Core, Chromium and Python installations.

~~~powershell
$env:PYTHONUTF8 = "1"
node lectures/build.cjs
python -B lectures/package.py
python -B paper/tools/build.py
python -B tools/check.py
python -B ../tools/check.py
~~~

The Node command also accepts the directory containing both Node modules as its first argument and the Chromium executable as its second. It reads the shared KRS macros, formats the TeX teaching pages, checks links and print fit, prints the vector figures and course PDF, and tests the interactive controls. The Python packaging command checks the PDF page tree against the contents and verifies all packet entries. Only the lecture directory receives build output.

For native typesetting run pdflatex twice on course.tex from this directory. The distributed PDF was printed from the offline reader. Native TeX compilation and pagination have not been tested. None of the build checks certify the mathematics.
