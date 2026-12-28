# D07 · Review of the scalar spacetime bound

22 December 2026 · [Question](D07.md) · [Review copy](../review/D07.pdf) · [Next calculation](D08.md)

## Verdict and dependencies

On a given smooth exact graph as in [D06a (1)](D06-graph.md),
the [angular length estimate](D07-angle.md) and
[spacetime estimate](D07-spacetime.md) of D07 hold at $\gamma=1/3$.
The normalized perturbation slope is small in $L^\infty_I H^{4/3}_x$,
and both $|I|$ and $\int_I B^2\,dt$ are at most $\delta\lambda^{-1/3}$.
The same real smooth annular input cutoff and common anchor are
used throughout. The constants are uniform in the interval, frequency,
trace time and higher smooth norms. No estimate on the maximal
lifespan is made in this calculation.

- [D07a §§2–4](D07-angle.md) use [D06b](D06-flow.md) and
[D06c](D06-correction.md). The transverse component of the ray
displacement at the earlier time has strictly negative angular
derivative on the central arc. Elimination of the longitudinal
component gives the exact integrating factor in D07a (6).
A bound for the correction follows either from the integrated
budget along the segment, or by taking the better of the
pointwise differential bound and the endpoint height bound.
The latter gives $S_0\kappa^2\le\varepsilon^2 M^{-5/3}$.
Both prove the claim at every $\nu\ge\lambda^{-1}$.
- [D07c §§1–4](D07-spacetime.md) require only those widths.
The two signs contribute separately to the paired kernel.
The radial measure is $\lambda^2r\,dr\,d\omega$. Two radial
integrations yield the summable factor $2^{-2k}2^{k/2}$.
The time proof uses nonnegative level sets with a geometric gap
factor $2^{-(n-m)/3}$. The spatial supremum uses finite rational
selectors before monotone convergence. For every measurable
$D\subset I$ this gives
$$
 \|(\lambda\psi,d\psi)\|_{L^4_D L^\infty_x}
 \lesssim_\chi\lambda^{3/4}\min(1,(\lambda|D|)^{1/4})\|F_{\rm in}\|_2 .
$$
- With [D05](D05-audit.md) and [D06](D06-audit.md), this
reproduces all four estimates of [D01a (1)](D01-waves.md)
at height order $7/3$. The input alone is confined to the
annulus. The operator bound includes the low ball and arbitrary
output. D05b §4 uses a separate projection on initial trace data.
Fourth-power summation for separate inputs in D07c §6 gives no
control over composed inverses.

## Extension and tests

The stronger estimate
$$
 |\{\omega:|\Delta\widetilde u(\omega)|\le\nu\}|
 \lesssim\min(1,\sqrt{\nu/S_0}),\qquad
 S_0=|t-s|+|x-y|>0,\quad \nu>0
$$
has two proofs. The [corrected labels](D07-labels.md) give
the shorter geometric argument for a future revision. Cancel
$B^*$ in the transport equation before differentiating the
velocity in angle. The possibly large term $Pr_0$ occurs with
another factor $r_0$, so $Pr_0^2\lesssim e^2 M^{-1/6}$.
Inverting the corrected labels controls the angular derivative
of the foot of the ray without estimating second derivatives of
$h$. The resulting curves are defined by transport and need not
be null. At a double zero the exact angular second derivative
is $-\tau+O(e\tau)$ after ordering the endpoints.

The [second calculation](D07-determinant.md) stays on the
coarse rays and is logically independent of the corrected
velocity argument. It removes the coefficient of $f'$ by
dividing by $\det B^*(s,y,\omega)$ on the small interval.
The key cancellation is in the transport derivative of
$(\partial_\theta B^*)(B^*)^{-1}$. The two proofs share the
coarse estimates and the elementary arc analysis of D07a.

D07b §5 gives a perturbation obeying a small first derivative
bound which flattens the phase on a whole interval. It is a
counterexample to using that size bound alone at arbitrary
widths. A tilted plane wave exhibits a shifted double zero and
a nonzero eikonal defect. It is an exact identity test with
infinite transverse Sobolev norm. D07c §5 uses a flat graph
and a genuine unit $L^2$ input to attain the square-root
angular power and both time regimes of the spacetime estimate.
Intervals suffice to prove sharpness over measurable sets of
prescribed length. These tests give no lower bound on the
regularity of the nonlinear flow.

## Independent review

Independent AI derivations addressed the polar elimination,
transport of the corrected labels, the time inequality and flat
packet. The determinant calculation was developed separately.
Three fresh AI referees reviewed the written arguments.

1. The first checked D07a and D07c, including arbitrarily short
time differences, separated bursts, signed normalization, duality
and the flat lower bound. The original proof in D01a §§7–8 also
survives this check. Its monotonicity on the strip excludes gaps
because the two ends of a gap must have the same boundary value
and the same strictly negative derivative sign. We added the
strong measurability observation at fixed graph and cutoff.
2. The second checked the bounds for the corrected velocity, the
global inverse and the sign of D07b (7) on both time orientations.
The mixed estimates use D06b (1) through order two. Smoothness
suffices to differentiate the inverse even though no uniform
Lipschitz bound on the corrected velocity was used.
3. The third checked D07d without relying on D07b, including the
endpoint cancellation, the mixed derivative counts, the exceptional
interval and the determinant sign. None reported a blocking inference
under the stated hypotheses.

[Local checks](../tools/check.py) include 48 rational algebraic tests
of the polar, determinant and corrected transport identities, dyadic
rounding, scales and time exponents. These are finite checks, not
proofs of the analytic estimates. The PDF is printed from the offline
reader. Native LaTeX compilation remains untested.

The first independent check beyond the scalar estimate is [D08](D08.md),
the frame and differentiated chord estimate [D01b (7)](D01-forms.md).
The complete one-form bound, propagation, flow and general-data
argument remain under review. Expert verification is pending.
