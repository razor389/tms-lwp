# D03 · Derivation and review record

22 December 2026 · [Original question](D03.md) · [Review copy](../review/D03.pdf) · [Offline reader](../review/D03.html)

## Conditional claim

For one fixed normalized affine graph chart in $1+2$ dimensions, [D03c §1](D03-flow.md)
gives a proposed local theory on $[-1,1]$ for perturbation height and velocity in
$H^s\times H^{s-1}$, $7/3\le s\le19/8$, with small initial slope in $H^{4/3}$.
The data map is continuous in this topology and Lipschitz at half a derivative.
Uniqueness is for timelike distributional solutions with both ordinary traces
continuous in the indicated spaces. A competing solution need not be a limit
of smooth solutions.

This claim assumes the [D01 comparison](D01-waves.md), [one-form argument](D01-forms.md)
and [D02 propagation and construction](D02-01.md). The reviews here address the
implications in D03. They leave human mathematical verification of the full chain
open. No estimate from the three-dimensional theorem or external paper is assumed.

## The decisive calculation

The original choice $L^8 L^{14/3}$ of wave norm requires $\Theta$ in $L^8 L^{7/2}$.
Interpolating the D02 blocks for $\Theta$ then costs the power $5/14-\gamma$.
At $\gamma=1/3$ this is $+1/42$. The original proof route therefore stops short.

For an exact scalar wave $z$, [D03a §§2–3](D03-scalar.md) uses the three
profile derivatives of a single chord kernel as the components of a one-form.
Its leading curl vanishes. In the divergence, self-adjointness in the integration
variable replaces the flat contraction by the square of the projected normal.
This gives the order-zero scalar spacetime estimate. Taking both the order-zero
and order-one estimates on each canonical input produces a summable factor
$2^{-|j-k|/2}$ between input $k$ and output $j$.

The resulting mixed norms are $L^{20/3}L^5$ for a wave and $L^{10}L^{10/3}$
for $\Theta$. Both block powers vanish. The spatial summation in D03b (6)
retains the square sums. D03b §6 shows that the four independent interpolations
in this use of spatial Hölder require $\gamma\ge1/3$. This is a restriction on
that argument alone.

## Dependency and review map

| Step | Inputs used | Check |
|---|---|---|
| [D03a (1)–(3)](D03-scalar.md) | D01b §§1–3, harmonic immersion | Differentiate at each endpoint separately. The projected lift tail is quadratic. The volume density stays in the wave pairing. |
| D03a (4) and output | D01b §4, D01b (1) | Both time signs give the same jump. Freeze profiles before applying one-form estimates. Commute only the spatial output. |
| [D03b (1)–(5)](D03-stability.md) | D01b (1)–(2), D02 §9, D03a (1) | The canonical pairing is with $dx$. Keep the low height. The short intervals cost $2^{j/12}$ after summing fourth powers. |
| D03b (6)–(8) | D02 (1), previous row | Disjoint output siblings give depth exponents $-7/10$ and $-29/40$. The forcing state is $(0,-\varrho f)$. |
| D03b (9)–(12) | Graph identities, Codazzi, D03b (1) | Keep the signed potential, the shift, and $v\pi_a$ in the momentum. The absorption factor is $C\epsilon^2 |J|^{1/2}$. |
| [D03c (2)–(5)](D03-flow.md) | D02 (1), (15)–(17), §9, D03b (12) | Differentiate only along fixed smooth segments. Use the top output estimate at $23/8$ and the weak difference bound on opposite sides of the input frequency. |
| D03c (6)–(9) | D03b §§6–7, smooth D03c (2), D02 (1) | Invert the flux locally, estimate the defect at half order and compare all smooth restarts at one terminal time. Improve the competitor bound strictly. |

## Independent checks and limitations

Independent AI derivations addressed the chord cancellation, the canonical
propagator, the original pair and the smoothed trajectory. A second approach
to the lower order by propagating an extra fractional derivative of $dz$ was
suggested. Its translated one-form bounds were not used or independently
verified. The direct profile differentiation in D03a suffices for this proof.

Three fresh AI referees reviewed the written arguments separately.

- The scalar review checked the fixed-center and fixed-integration-point derivatives,
the sign of the ambient projection, the time support, both jumps and the Fourier
series. A flat packet with radial width comparable to $\lambda$ and angular width
$\min(1,(\lambda d)^{-1/2})$ tests the power of $W_\lambda(d)$ on a time
interval of length $d$. It does not test the loss from adding many intervals.
- The stability review checked the endpoint energies, the low output, the two
exact interpolations, the time restriction and both momentum conversions.
The original pair and the restriction of the interpolation argument are recorded
separately in D03b §6. The latter is an additional arithmetic observation.
- The flow review checked uniform differentiability on a fixed segment, both
tails in (5), convergence for varying data, chain rule and restarts. A sequence
$c_l=(1+l)^{-1}$ tests the need to sum by convolution in (5). We clarified the
coefficient continuity in §4 and distinguished the comparison threshold from
the D02 coefficient radius after review.

No blocking step was reported by these referees under their respective inputs.
The general-data problem still needs local comparison and a summable construction
across physical charts. The first unresolved implication is [D04 (1)](D04.md).

The [local checks](../tools/check.py) include exact rational tests of the normal
projection, frequency powers, interpolation and consistency of the generated
documents. They cannot validate the estimates. The PDF was printed from the
offline HTML. A native build of the [TeX source](../review/D03.tex) is untested.
