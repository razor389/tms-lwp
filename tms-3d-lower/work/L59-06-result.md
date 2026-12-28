# L59-06 · The joined strict proof

27 December 2026 · [Assignment](L59.md) · [Article](../review/2026-12-27-publication-17.html) · [Dependency inventory](../notes/publication.md) · [Next review](L60.md)

**Disposition.** Close the mathematical audit of edition 17. Three independent range reviews, a separate calculation of the joins and a fresh adversarial reading of the entire article support Theorem 1 as stated. I found no unreconciled grant or blocking inference. This is an internal review. External specialist verification, the separate skeptical reading, final literature and editorial checks and native typesetting are outstanding.

The claim is for real physical data (1.4) with $8/3<s<\infty$, $a=s-1$, $r=\min(a,7/4)$, $\|G\|_{H^r}\le M$ and $Q(G)\ge q_0>0$. The common time uses only $M,q_0,r$ and the cutoff. The output includes (1.5) with separate maximizing times, continuity, comparison with locally $L^\infty_\tau H^{5/3}_z$ slopes up to included faces under a locally uniform positive margin, persistence and (1.6). Neither a spacetime bound on a competitor nor an endpoint existence claim is part of this verdict.

## Discharge of the hypotheses

1. **Chart and energy.** The first report checks the slice-preserving transformation $P=p+C_p^Tq$, $q=dF$, graph volume $\varrho\,dt\,dx=n\,dt\,d\mu_g$, solved time row, full frame derivative, constraint restoration and both time differentiations. The signed chord cancellation is performed before the positive bounds. The energy input to the optics is on a smooth exact graph. The rough time traces in Lemma 3 are proved separately. The closed weight inequalities suffice in §5. For §§4 and 6 the centered weight $2^{-|j-l|/8}$ leaves positive margins at least $1/8,13/24$. Its square gives the kernel $2^{-|j-l|/4}$ in (6.31). The propagation factor is paid on the original slab. Restriction to a new optical cell costs no further factor.

2. **Optical input and output.** The second report uses these estimates under (12.3), including the full time derivative costs of §7. Keep the same launch on every restriction. Section 8 first has a finite operator bound at fixed frequency and then absorbs with the differentiated cube bounds. Section 9 solves the two Cauchy rows with both signs and returns the complement. Section 10 uses the same defect budget for angular control. The dispersion argument pairs a sign with itself and then sums the two observation bounds. This suffices without a cross-sign kernel estimate. Section 11 recovers unrestricted one-forms via the conservative time row and the integrated transverse curl. On both time halves the repeated source has absorption coefficient
   $$
   C\big(\sqrt{2/N}+\sqrt{2N}\,\beta_*\big).
   $$
   Choose $N$, then the Cauchy band, then the small parameters. The supremum includes the residual with every input frequency. The low column subtraction, translated averages, spatial gradient inversion and ball estimate give the separate slope bound. These are the inputs used by §§12, 14 and 16.

3. **One trace for all subintervals.** Write $d=|K|$, $X=\mathcal I(q,K)$, $J_k=\mathcal J_k(K)$, $e=\|q(t_0)\|_{H^r}$, $\Delta=r-5/3>0$. At an interior crossing, $2^{3k}d/J_k$ increases by a factor in $[4,16]$, hence serves at most two indices $j$ per $k$. The clipped ends use the constant part of the count. The excess $R_j=d^{1/3}J_k^{2/3}$ on the interior has $\ell^{3/2}$ norm $\lesssim d^{1/3}X^{2/3}$. Pair with the cubically summable squared envelope after paying the logarithm. Young's inequality in (12.15) yields
   $$
   X\lesssim d^{2r-3}e^2+\Delta^{-3}d^{1+6\Delta}e^6.
   $$
   Take the graph thresholds first and $c$ last. For $e\le c\sqrt\Delta$ the growing slab has $E\lesssim c\sqrt\Delta$ and mass $\lesssim c^2\Delta+c^6$ while the temporary hypotheses hold. This strictly improves both bounds and restores $Q\ge3Q_p/4$. Smooth continuity works from either initial face. Apply the same estimate on every $K$ with the original envelope. At $e\le c\Delta^{3/4}$ the ratio of the second term to the first is bounded by $c^4$. The latter threshold, with slack, suffices for the physical square sum.

4. **Construction and comparison.** The third report grants precisely the chart and frames, basic energies, propagated envelope and the two counts verified above. Section 13 constructs locally before applying the conditional estimate to the first exact solution. Normalization of the integer energy keeps its lower threshold independent of higher order. In §14 the six reciprocal shifts of $(8,8,12)/28$ gain $2^{-\operatorname{diam}/12}$ with the low normal block included. This uses the unrestricted one-form estimate and the optimized count under the temporary bounds. Section 15 passes to the limit with independent derivative and mass tails. Section 16 at $r=5/3$ uses only the fixed count and the temporary bounds. Its additional weights are applied after propagation. Section 17 recovers the needed portion from the local negative norm before first contact. The time step can then be chosen after the comparison constant. This proves the comparison with a strict graph without an a priori observation of the competitor.

5. **General physical data.** Sections 18–19 choose one small dyadic radius using $r-3/2>0$, keep the limiting planes on a converging family and sum localized full derivatives. The height ball retains its own initial value. The threshold for the common interval is independent of higher norms. A sequence approaching either finite endpoint with bounded lower slope norm and margin bounded away from zero gives a uniform restart and contradicts maximality. This proves the limit in (1.6).

## Adversarial findings and resolutions

The global reader checked the full chain again from the theorem. Two potential failures of §17 are substantive tests. Restricting the velocity and extending it by zero would lack the required homogeneous negative norm bound. The reflected test used there has zero boundary trace. An inward-only collar would lose the negative increments in (17.14). The actual compatible extension matches on the outer collar too. Neither shortcut is used. Tilted planes, disjoint source bursts, widely separated frequencies, a large height constant and time-face contacts produced no additional objection. The individual reports separate the results they rederive from those they take as inputs. No step uses an internal decision as an estimate.

**Build disposition.** The frozen folder is one directory deeper than the live article. The reviewed master searches two levels up for the shared style. Updated the [build instructions](../publication/README.md) and [archive instructions](../review/README.md) to specify the matching directory depth. No article bytes changed. This resolves the path ambiguity only. Native TeX and page inspection remain pending.

**Version.** The assembled article has SHA-256 prefix 3C3A05C8C0E3 and the offline copy has prefix 4F8641A8F99D. The tables in the reports identify their exact inputs. The first further challenge is the independent manuscript-only reading in [L60](L60.md), including the signed increment in (17.14). No failed formula in the strict proof remains from this round.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Energy](L59-01-energy.md) | §§2–6 | 5E7EC93274F8 |
| [Optics](L59-02-optics.md) | §§7–12 | 193FA5B4B93A |
| [Construction](L59-03-construction.md) | §§13–19 | F7BAC5402A9B |
| [Joins](L59-04-joins.md) | §§11–12 and applications | 33EA7A845521 |
| [Global reader](L59-05-global.md) | §§1–19 from the statement | 9EDE9851D3B3 |
| [Frozen master](../review/2026-12-27-publication-17-final/main.tex) | input order | 3E142EB18A4E |
| [Shared style](../../tex/krs.sty) | shared definitions | 96D39B73944D |
