# D09 · Review of spatial recovery

22 December 2026 · [Question](D09.md) · [Review copy](../review/D09.pdf) · [Next calculation](D10.md)

## Verdict

On the given smooth exact graph under [D06a (1)](D06-graph.md)
and [D08](D08-audit.md), we recovered [D01b (10)–(13)](D01-forms.md)
at $\gamma=1/3$. For $r=\lambda^{-1}\le c_*|J|$,
each time half $J'$, $t\in J'$, $A=e^{(j)}(t,x)$ and
$w_a=G(e_a)$, the coordinate estimate is
$$
 \|P_r^\psi G-\varrho^{-1}G_{K_A}[w]\|_{L^2_x}(t)
 \lesssim_\psi\varepsilon r^{1/3} E_G+
 r\mathcal A_r\big(\|\mathcal LG(\cdot)\|_2+B^2 E_G\big)(t).
$$
The input is any locally $C^1$ one-form up to the faces
with finite energy and source in $L^1_JL^2_x$. It has no
input cutoff. The constants have the uniformity in
[D09b §1](D09-recovery.md). There is no optical or spacetime
comparison input to this calculation.

## The two points requiring care

1. [D09a](D09-disk.md) gives a physical-space derivation on the
full disk, the tilted Fourier calculation and a first-order
identity valid at a closed time face. The source kernel reaches
$\tau=0$ and its derivative has an $r^{-2}\delta_0(\tau)$ term.
Both orientations have the same right-minus-left jump. Integrating
on the supported side gives the full value of the column,
without a derivative trace. The phrase “in the box” in D01b §4
must cover all allowed displacements $|h|\le C_0r$, including
$\tau=0$. The support of the remote smooth profile alone would
miss this term. Both original applications have the required
larger displacement estimate.
2. In D09b (5)–(7) the jump combines with the testing density
to give the exact trace matrix
$$
 \frac{\varrho(R)}{\Lambda^{00}}
       \mathsf J(A^Tdt)\mathsf P(e(R)^Tdt),\qquad t'=t .
$$
The time entry of the linear slope difference cancels in the
density-weighted time row. The spatial entries can remain.
The divergence still costs $B(t')^2$. Take absolute kernel
bounds and use translations at **fixed** $h$ with $L^2_x$
inside. The matrix $A$ stays fixed in the integration variable
and varies with the center only on evaluation.

For a subtracted input $w_P(R)=w(R)-w(P)$ the recovery of
$P_r^\psi w$ retains the increment in all geometric errors.
The source is exactly D01b (13) for either input. Passing from
the subtracted array to a coordinate convolution without a
further estimate would leave $(P_r^\psi e^{-T})w(P)$.
D02 first recovers the frame components, as required.

## Refinements and limits

The [tilt estimate](D09-tilt.md) yields
$$
 \|\mathcal R_G\|_{L^4_{J'}L^2_x}
 \lesssim_\psi r^{1/4}
 \left(\|\mathcal LG\|_{L^1_J L^2_x}
 +\big((|p|+\varepsilon)\mathcal I(J)^{1/2}
                         +\mathcal I(J)\big)E_G\right).
$$
The mixed time factor is controlled using $\mathcal A_r B$ in
$L^\infty_t$ and $B$ in $L^2_t$. A spatial multiplier at
$\lambda$ costs $O(\lambda)$ from $L^2$ to $L^\infty$.
This estimates only the remainder.

For $w_a=\Theta(e_a,e_b)$, [D09d](D09-increments.md) proves the
two translations needed for [D02 (13)](D02-01.md) from the
individual smooth block sizes. It retains
$\mathfrak d_j=r^\sigma\Omega_j$ uniformly for
$1/3\le\sigma\le7/8$, with the time suprema inside the square
sum. The spatial cancellation of $H_A$ is applied before taking
absolute values, subtracting $(\varrho\mathcal S)(t',x)$ at
the same time. Only spatial derivatives of the weighted
source enter this estimate, so $B(t')^2$ suffices in place
of $(B(t')+\varepsilon)^2$. This does not establish the
separate time-translation estimate for $\mathcal S$ in
D02 (6) or propagation of the sequence from a trace.

[Exact homogeneous waves](D09-tests.md) on tilted graphs
attain the order $\varepsilon r^{1/3} E_G$ on a time band
of size comparable to $r$. A flat example tests the source
factor $r^{1/4}$. These examples and the graph column tests
use just the smooth unit-scale construction in D02 §9
through the limit of (16) and smooth restart via (17).
No common lifespan from rough data is used.

[The column calculation](D09-column.md) uses the same slices
in tangent coordinates to evaluate the actual second form.
Its single cosine gives an error at twice the frequency,
which misses the D02 annulus. The [two-frequency test](D09-annulus.md)
keeps the projection. In scaled variables the two inputs
$(1/2,3)$ and $(1/2,-3)$ give the output $(1,0)$.
The center-density term cancels the terms involving the input
multipliers. The surviving projected sine has coefficient
$1/8$ in D09g (2). For the fixed spatial tilt, disk profiles
and output of D02 on $J=[0,L_0r]$ this gives
$$
 \|Q_\lambda\mathcal R_j\|_{L^4_{J'}L^\infty_x}
   \simeq\lambda^{3/4}\alpha^2,\qquad
 \alpha=c_1\varepsilon r^{1/3}.
$$
This matches the D09d bound on those intervals. It does not
test sharpness of a bound on longer intervals, the principal
one-form term, interval summation, or the regularity threshold
of the flow. The choice of a fixed nonzero spatial tilt is
essential to these lower bounds.

## Independent review

Three independent AI derivations covered the disk, density
and subtracted source. Five fresh AI referees checked the
written calculations. None identified a blocking inference
under the stated inputs.

1. The D09a–c review checked the oriented conormal and drift,
the shifted trace, displacement range and mixed time weights.
A Fourier mode transported with the drift and with only a time
component has zero frozen divergence. Its curl contributes the
complement of the remote cutoff integral, independently testing
the source sign away from the characteristic cone.
2. The D09d review split the translated connection times the
differentiated slope by the larger input frequency. The
high connection increment costs
$\min(1,r\mu_l)\mu_l^{-1/2-\sigma}h_l B$ in $L^2$,
and the low slope derivative costs $\mu_l^{1/2}B$.
This confirms the absence of a logarithm. The sequence
$\mathfrak d_j$ now has notation distinct from the array $D_l$.
3. The D09e review checked the exact tangent density, the
homogeneous correction at cost $O(r\alpha^2)$ and both budgets.
4. The D09f review computed the inverse spatial derivative
twice to confirm the density sign, and proposed the two
incoming directions in D09g after observing that a single
cosine misses the output.
5. A separate review of D09g checked the sum mode for a
nonradial bump, passage to finite-energy data and persistence
over $cr$. The time derivative bound here uses smooth uniform
control in the rescaled example alone.

[Local checks](../tools/check.py) include 297 polarizations,
66 oriented jumps, 24 tilted Fourier tests, both frequency
calculations and discrete time windows. They are finite
consistency checks. The PDF is printed from the offline
reader. Native LaTeX compilation remains untested.

The next question is [D10](D10.md), starting with D01b (15)
and continuing through the comparison at a selected trace
and strict absorption. The full LWP argument remains conditional
and awaits human mathematical verification.
