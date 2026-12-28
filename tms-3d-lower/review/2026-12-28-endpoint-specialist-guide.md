# Timelike minimal graphs at the Sobolev exponent 8/3

**Private copy for mathematical review · 28 December 2026**

Start with the [endpoint article](2026-12-28-endpoint-03.html) (A36768CF0620). The [companion](2026-12-27-publication-18.html) (CBE73A55E8C0) is the precise edition cited as [1]. Both reading copies are offline MathML with source links at the foot of each article. The LaTeX sources govern. The prefixes identify the expanded TeX with LF line endings. SHA256SUMS records individual files in the archive.

[Theorem 1](2026-12-28-endpoint-03.html#thm:main) concerns the scalar equation on three-dimensional Euclidean space for uniformly timelike data in H⁸ᐟ³ × H⁵ᐟ³. The time slices are those of the initial graph coordinates. The endpoint refers to a spacetime estimate in this argument. Sharpness for the equation is unknown.

The two dates matter. In §1.3 of the 27 December companion the unrestricted equality case is described as open. That statement concerns the earlier argument. Sections 3–7 of the 28 December paper replace the summation at equality following [(12.12) in the companion](2026-12-27-publication-18.html#eq:count-block). The new argument is presented here for independent verification.

Extract the complete archive before opening the HTML in a MathML-capable browser. Open both articles side by side. Numbered citations lead to the bibliography, and a link at the foot of the endpoint article opens the companion.

## Where to test the proof

1. Read [the target observation](2026-12-28-endpoint-03.html#eq:observation) and [the absorption step](2026-12-28-endpoint-03.html#eq:mass) together. On a given smooth graph take any smooth one-form through both faces of the half interval with finite energy including its divergence and all six curl components. Only the output on the left of (3.1) is projected. The [lower directional test](2026-12-28-endpoint-03.html#eq:witness) uses the slope generating the metric. Can all constants be chosen before improving the two smooth bounds?
2. Check [the projection and return](2026-12-28-endpoint-03.html#pr:moving) and [recovery from the columns](2026-12-28-endpoint-03.html#pr:lower) with both faces and nonzero curl. The crucial error is averaged over a full half interval, with the spatial projection on the output. Directional apertures shrink while the slope threshold stays fixed.
3. Test [persistence](2026-12-28-endpoint-03.html#eq:floor), [angular velocity](2026-12-28-endpoint-03.html#eq:velocity) and [the joint current](2026-12-28-endpoint-03.html#eq:pair). In particular the two observations need not peak simultaneously. Check the measure, the shift, the orientation of the two fluxes and which quantities sum before a spatial supremum.
4. For the remaining directions, compare [the optical budget](2026-12-28-endpoint-03.html#op:budget) with [the angular sublevel proof](2026-12-28-endpoint-03.html#op:strip). The full principal budget can grow. Inspect [the displaced ray in (6.9)](2026-12-28-endpoint-03.html#op:move), the two contractions in [the signed defect](2026-12-28-endpoint-03.html#op:defects) and the [operator estimate](2026-12-28-endpoint-03.html#op:fixed). In (6.11) the field is restricted to a region and an enlarged cap. The norm in (6.14) is global after the cutoff extension. Check the reproduction of both signed traces at the common launch time, allowing different inputs for each cube and sign, and the number of times each error in [the residual sum](2026-12-28-endpoint-03.html#eq:residual) is paid.
5. In the [construction](2026-12-28-endpoint-03.html#sec:evolution), distinguish the preliminary smooth constants from the uniform comparison. Verify [comparison on balls](2026-12-28-endpoint-03.html#ev:balls) for different affine slopes and launches before using [a fixed target](2026-12-28-endpoint-03.html#lem:agree) to identify local competitors. Finally check [the lattice synthesis](2026-12-28-endpoint-03.html#eq:synth) and the uniform tails for a convergent family.

The companion supplies technical lemmas at their printed exponents. Its strict Cauchy theorem itself is unnecessary. Particular places to compare are §§2 and 6 for the frame and averaged columns, §§7–9 for the phase and fixed-time bounds, §11 for one-form transfer and §§13–15 for evolution and comparison.

For direct comparison open the companion's [averaged current (6.17)](2026-12-27-publication-18.html#eq:average-current), [fixed-time estimate (8.6)](2026-12-27-publication-18.html#eq:op-bounds), [Proposition 26](2026-12-27-publication-18.html#prop:transfer) and [Jacobi estimate (14.2)](2026-12-27-publication-18.html#eq:jac-size). The parameter called a in the averaged-current estimate is a length. In §4 of the endpoint paper it denotes frequency.

## Building the sources

The archive has one shared tex/krs.sty. From each of the directories tms-3d-lower/endpoint and tms-3d-lower/publication use the following command with a standard TeX installation. Run it again until the contents and references settle.

~~~text
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

The native typesetting and a human specialist assessment remain outstanding. Please identify any missing hypothesis or failed estimate by the article, section, display and choice of scales or data involved.
