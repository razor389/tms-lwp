# D05 · Independent verification of the fixed-time bound

22 December 2026 · [Question](D05.md) · [Review copy](../review/D05.pdf) · [Original §5](D01-waves.md)

## Verdict and scope

The two estimates in D01a (9) follow from the specified phase and tail
inputs, at $\gamma=1/3$, for each sign at every trace time on the slab.
The new proof uses $[A]_{10}$ in place of $[A]_{15}$, with the same
definition by **total** scaled order. All spatial outputs are included.
[D05b](D05-trace.md) also recovers the first three bounds of D01a (1)
under the additional derivative and budget assumptions of D01a §§1–4.
In particular the trace time may be selected after inspecting a curl
as in D01b §6. The optical anchor stays fixed.

The differentiated coarse flow producing those inputs and the angular
and spacetime estimates of D01a §§7–8 remain to be reproduced. There
is no conclusion here about the iteration of inverses on adjacent slabs.
D01–D04 remain the original record under review. This verification
alone cannot certify the general-data result.

## Three calculations for the local operator

1. [D05a §4](D05-weight.md) uses a positive frequency weight
$w_\lambda=(1+|\xi|^2/\lambda^2)^{-2}$. The relative change of the
weight times the Jacobian has an absolutely convergent representation
in separated factors. Its error from identity has size $O(\varepsilon+\delta)$.
On a single spatial cube the exact weighted operator times its adjoint
therefore bounds its own error by a small multiple of its norm.
The starting Hilbert–Schmidt norm is finite. Absorb, then restrict the
input to the annulus. This is the recommended proof for a revision.
2. [D05c §§1–3](D05-pairs.md) reproduce the dyadic frequency pairs
of D01a §5. The original smoothing scale $M(d/M)^{4/5}$ gives
$(d/M)^{-6/5}$ for a smooth block with 16 integrations. On returning
to the actual phase the centered restricted factor costs
$C\varepsilon M^{-1/3}(d/M)^{2/15}$. Its sum costs
$C\varepsilon M^{-4/15}$ times the finite local supremum on the
other factor.
3. D05c §4 smooths at the actual separation. Three integrations and
local $L^2$ bounds on tail derivatives give a direct Schur cost
$C(1+\rho(\lambda/M)^{2/3})\lesssim1$. An absolute
return estimate at the original smoothing scale would allow a factor
$(\lambda/M)^{7/15}$ multiplying $\varepsilon$. The loss only affects
that particular majorant.

## Derivatives to verify in D06

Write $H_U=\partial_\xi\partial_x U-I_2$, $H_C=\partial_\xi C_{\rm ph}$.
The entries below count **additional** derivatives of these displayed
matrices, in $M^{-1}\partial_x,M\partial_\xi$ on fixed annuli. Bounds
on the matrices with only scaled spatial derivatives apply to all
$\xi\ne0$ by homogeneity.

| Step | $H_U$ | $H_C$ | Other inputs |
|---|---|---|---|
| Positive weight, D05a §4 | 5 spatial | 6 spatial | $M\|h\|_\infty$ and $\int|\zeta||\widehat h|$ small |
| Spatial cubes, D05a §5 | 9 total | 10 total | 3 frequency integrations and 7 independent box derivatives of the amplitude |
| Flat comparison, D05b §§1–2 | 10 total | 10 total and 10 on $M^{-1}\partial_x H_C$ | Taylor degree 3, 13 derivatives of the fixed smooth symbol, 3 frequency integrations for the remainder |
| Original local pairs, D05c §2 | 16 spatial | 17 spatial | 16 integrations, or orders 11 and 12 for 11 integrations |
| Direct Schur, D05c §4 | 3 spatial | 4 spatial | Homogeneous tail norm and Fourier integral of §1 |

For the original two-cube calculation with five frequency integrations
and ten box derivatives the corresponding orders are 14 and 15,
with 15 derivatives on the amplitude. Its subsequent trace comparison
uses 15 on both matrices and 15 on $M^{-1}\partial_x H_C$. Thus the
original argument invokes higher phase derivatives than its amplitude
count alone suggests. D01a (8) is stated for every fixed order.

For the new signed columns and integrated residual, take the other
entries of D01a (8) through order ten. The signed column substitution
costs $O_\chi(\varepsilon+\delta)$ and the integrated residual costs
$O_\chi(\delta)$. The compression of $\mathcal A_t\mathcal A_t^*$
is invertible on a fixed data band inside the plateau of $\chi$.
The estimate of the other rows retains leakage into the low ball.

## Independent review and tests

Independent AI derivations addressed the dyadic pairs, the trace and
column calculation, and the direct Schur estimate. The positive-weight
proof was derived separately. Three fresh AI referees then read the
written arguments under the stated inputs.

- The first checked global invertibility at the puncture, absolute
convergence of the weight expansion, noncircular absorption, synthesis
on two cubes and the one-point operator. A spatial tilt at the anchor
gives a direct Jacobian test even when $\lambda\|h\|_\infty$ is large.
- The second reviewed the Taylor coefficients, both signs, the band
inverse and the integrated error. A small dilation of a sharp annular
multiplier gives an order-one error. Sharp projection is legitimate
on the trace data in D05b §4. The comparison symbol must be smooth.
- The third checked the partner count, both smoothing scales and the
direct Schur powers. An admissible rescaled tail with Fourier transform
$c\rho|\tau|^{-3/2}\mathbf1_{|\tau|<1}$ can have infinite global
$L^2$ norm. The low-frequency argument in D05c §4 uses only the
Fourier integral on a fixed spatial box. We clarified the parameter
range in the last scaling observation.

No blocking step was reported within the reviewed implications.
[The consistency script](../tools/check.py) tests dyadic rounding,
partner counts on a finite grid, scale exponents, and 72 rational
chord, Jacobian, weight and sign configurations. A first version of
the test matrix missed the identity in its second diagonal entry.
The corrected test forms the entire identity plus displacement
derivative and also checks the chord equality against the original
phase difference. These tests do not verify the analytic estimates.
The review PDF was printed from the local reader. Native TeX compilation
is untested. See [D06](D06.md) for the next calculation.
