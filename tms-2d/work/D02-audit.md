# D02 · Derivation and review record

22 December 2026 · [Statement and proof](D02-01.md) · [Typeset note](../review/D02.pdf)

## What changed

The original [D02 question](D02.md) was to replace the whole-interval slope bound in
[D01c](D01-graph.md) by the data norm for $1/3<\gamma\le3/8$.
The new proof first assumes the slope norm and integrated control norm are both small.
It improves them together, so it can use D01a–b at $\gamma=1/3$ without assuming
the strict inequality from D01c §3. The regularity $\sigma$ propagated by the current
is allowed to exceed $\gamma$. The same argument works through $\sigma=7/8$.

The previous majorant at height order $7/3$ gave a constant sequence in the final
weighted square sum. In D02 (14) the majorant is a single $\ell^2$ sequence for the
whole interval. It is obtained before dividing the time interval according to frequency.

## Dependencies

| Result | Input | Main check |
|---|---|---|
| D02 (3)–(4) | [D01b §§1–2](D01-forms.md) | Spatial coefficient translation gains $(1-\sigma)/3$ over $\sigma$, including high inputs returning to low frequency. |
| D02 (5)–(7) | [D01a §2](D01-waves.md), D01b (4), D01c §1 | Retain the whole block size in the scaled norm, including the time derivative. Telescope the density together with the source. |
| D02 (8)–(11) | D01b (2), (6)–(8), previous rows | A thin profile costs $\eta^{-1}$ after integration. Both averages are compared with the spatial trace at the midpoint. |
| D02 (12)–(14) | D01b (1), (11)–(14), previous rows | The same sequence bounds every piece. Adding fourth powers costs $\lambda^{1/12}$. |
| D02 (1), (15) | D02 (11), (14), continuity | The $Y_{1/2}$ norm controls $\|B\|_4$. The $Y_{1/24}$ norm of $\partial q$ at the higher order controls its time integral in $L^\infty$. |
| Smooth corollary in §9 | D02 (1), (15), local symmetric hyperbolic construction | The regularized systems only use classical energy. Apply the geometric estimates after taking their smooth limit. |

The D01b one-form spacetime estimate is used on the short pieces only. The current estimate
on the whole interval follows from its divergence proof under the integrated assumption.
The parent three-dimensional paper and the AIT nonlinear energy theorem are not inputs.

## Independent checks

Two independent AI derivations addressed the original question on a given smooth solution.
Both used a divergence expression for the time derivative of the second form, estimates
for the ordinary frame derivative, and two comparisons at the midpoint. The assembled proof
uses the increments of the solved second form instead. This keeps the higher orders and
the time derivative in the same sequence.

Three fresh AI referees then reviewed the assembled implications.

- The energy referee checked §§1–5 under the temporary assumptions, including the margin
$1/24$ in (4), the connection increment and the order of choosing $\eta,e_*,m_*$.
- The summation referee checked §§6–8 at both ends of the range and the strict joint
improvement, including the order of summation on separated bursts.
- The smooth evolution referee checked §9, including the commutator, interpolation,
the $O(R^{-1})$ residual and restart using a finite higher norm for each datum.

No blocking issue was identified in these passes. The estimates remain research proposals
conditional on D01. Human mathematical verification is pending.

## Scope

The common lifespan is for smooth small perturbations in normalized coordinates.
No exponential estimate in §9 is uniform over a rough approximating sequence.
A uniform linearized estimate, construction of the rough flow, uniqueness class,
continuity and passage to general data are open. See [D03](D03.md).

[The consistency checks](../tools/check.py) test selected exponents, the two tails
of the translation kernel, the order of the time supremum, labels and the generated
reader. The PDF was printed locally from HTML. Native TeX compilation remains unchecked.
