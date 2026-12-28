# D33 · Spatial projection of the principal average

23 December 2026 · [Question](D33.md) · [PDF](../review/D33.pdf#page=63) · [Reader](../review/D33.html#sec:projection) · [Expanded TeX](../review/D33.tex) · [Supplement](../review/D33-tests.pdf) · [Next](D34.md)

## Scope and dependencies

[Proposition 17.1](../review/D33.pdf#page=63) proves (16.21)
on a given smooth exact graph under (2.6), with $L_p=|p|+\varepsilon$.
For $r=\lambda^{-1}=2^{-j}\le c_*|J|$, $j\ge1$, the right
side improves to
$$
 C_{\psi,Q} L_p\varepsilon
      \big(\mathfrak S(E_G+\mathcal F_G)+r^{1/6}E_G\big).
$$
Fix the plane bounds, test and cutoffs, the box and the two
reference profiles as in §16. Take arbitrary $G$ as in
Proposition 12.1. Use coordinate components, $dx$ and $dt$,
with the $L^1_J$ norm of the source outside $L^2_x$. Only the
output is projected. The two signs give separate estimates at
the midpoint. The same graph, frequency and grid occur in
the supremum $\mathfrak S$ over all intervals and inputs.
Equation (17.2) shows finiteness at fixed frequency. It gives
no uniform control as $r$ tends to zero.

| Step | Location | Inputs |
|---|---|---|
| Fixed graph supremum and number of closed cells | [p. 63](../review/D33.pdf#page=63) | (12.1), spatial kernel |
| Slope, frame, determinant and weighted variation | [pp. 63–64](../review/D33.pdf#page=63) | (2.4)–(2.5), (11.3)–(11.9), (13.2), (13.5) |
| Common majorant and projected error | [pp. 64–65](../review/D33.pdf#page=64) | (14.2), §15.4, (17.4) |
| Square sum in scales and cells | [p. 65](../review/D33.pdf#page=65) | (11.3), (16.18), (17.6) |
| Evaluation of a family in nine real parameters | [p. 66](../review/D33.pdf#page=66) | (14.1), (15.13), (17.1), (17.9) |
| Slab count, spatial test and reduction | [pp. 66–67](../review/D33.pdf#page=66) | (2.6), (16.17), (17.5)–(17.6), (17.11) |

## Order of projection and evaluation

A direct application of (14.1) to the moving profile fails.
For example differentiating $K_{A_j(P)}$ at the center
introduces $\partial_a K_a\,\partial A_j$ and (17.4) allows
a rate $C L_p\varepsilon r^{-2/3}$. Even the size estimate
$O(L_p\varepsilon E_G)$ in slice $L^2_x$ for the unprojected
difference loses $(2+|J'|/r)^{1/4}$ after projection and
summation. This can cost $r^{-1/6}$ on (2.6).

The two parameters in the calculation are distinct. For
$F_j(a;P)$ the actual partial frame in the chord at $P$
stays fixed when $a$ varies. Only the profile and its
numerator mass vary linearly with the choice of kernel.
The common reference mass is bounded below by $1/2$.
After projection use $(\det a)Q_\lambda F_j(a;\cdot)$
evaluated at $a=A_j(P)$, with $\det A_j(P)=\varrho_{s_j(P)}^{-1}$.
The density inside $Q_\lambda$ remains $\varrho^{-1}$.

For every comparison time $\sigma$ in the window, use
(13.2) down to level zero in the exact recurrence (11.7)
before taking a minimum. The Gram derivative uses only
the tangential part. The ordinary spatial derivative then
costs at most $C L_p\Lambda_j(\sigma)$. The square average
in (13.5) centered at $x$ controls the difference between
the full slope at $x-y$ and $s_j(t,x)$, including the
tail above $r^{-1}$. In the horizontal case $L_p=\varepsilon$
because the density differential and the ordinary connection
coefficient both vanish at zero slope.

Cauchy--Schwarz with the absolute spatial kernel gives
(17.6) with both slice norms. For (17.8) the graph, $J$,
$J'$, $G$ and all tests stay fixed across the scales and
the grid origins may vary. The windows at the two faces
still have length at least $r$. Enlarged cells overlap a
bounded number of times at each scale, and (11.3) is a
convolution in the scale difference with an $\ell^1$
kernel. There is no new source sum beyond (16.18).
This part uses only (11.1). At a single scale the extra
$r^{1/3}$ in (17.6) against the cell count under (2.6)
leaves $r^{1/6}$.

## Three parameter arguments

* **Averaged Taylor expansion.** The normalized integral in
(17.9) uses all nine matrix entries. Changing the base of
the third derivative costs $s^{-9/4}$ with weight $s^2/2$.
The integral of $s^{-1/4}$ is $4/3$.
After taking each cell and spatial supremum inside the
integral of the fourth power, sum in the cells at fixed
parameter, then integrate. This uses three parameter
derivatives and one additional profile derivative for
(14.1). No derivative in a graph variable is taken after
evaluation. Mixed partials of a fixed order form a finite
array with equivalent norms.
* **Repeated integration.** For an independent check expand
the difference from the center of the cube by the fundamental
theorem of calculus, once for each of the nine coordinates.
Each nonempty subset of size $m$ gives the corresponding
mixed partial integrated over the oriented rectangle in
those coordinates with all others fixed at the center.
Take absolute values and enlarge to a fixed rectangle of
volume $(2h)^m$. Minkowski in the cell norm and (14.1) give
(17.11) since $\sum_{m=1}^9\binom9m(2h)^m\lesssim h$ for
$h\le1$. The cost is a mixed derivative of order nine.
* **Parameter Fourier series.** In [D10b §§4–5](D10-profiles.md)
the cutoff about $I_3$ is supported in a fixed cube before
periodization. Eleven integrations by parts in the largest
frequency coordinate, also after one profile derivative, give
$\|K_\nu\|_{C^1}\lesssim\langle\nu\rangle^{-11}$. A dyadic
shell of radius $R$ contributes $O(R^9 R^{1-11})=O(R^{-1})$
including one index weight. The series converges absolutely
in the kernel norm and the supremum of the slice $L^2_x$
norms by (14.1). At fixed scale projection is continuous to
the spatial supremum. The coefficient
$b_\nu=\varrho^{-1}\exp(ic\nu\cdot(A_j-I_3))-1$ costs
$O(L_p\varepsilon\langle\nu\rangle)$ in $C_x^{1/3}$.
Indeed the transition and Gram increments at level $k$
are $O(L_p d_k)$ and $O(d_k^2)$ respectively. Stop at
$2^k\simeq |y|^{-1}$ or earlier at $j$, use (17.4) at
the stopping scale with comparison time $t$, and sum the
discarded tail by $d_k\lesssim\varepsilon 2^{-k/3}$.
Apply the density differential to the same slope bound.
This gives the fixed-scale comparison through the scalar
commutator below.

Two derivatives alone cannot give the same abstract
evaluation bound from fixed-parameter fourth powers. In a
fixed cube away from the center put one smooth bump of
radius $\tau$ and height $\tau^2$ in each of
$\simeq\tau^{-9}$ disjoint small cubes. Assign each bump
to a different cell, normalizing out $r$. At any one
parameter, the cell $\ell^4$ norm of each derivative
through order two is bounded. Evaluation at the peak in
each cell costs $\tau^{2-9/4}$. This tests the use of
fixed-parameter norms alone, without constraints from the
graph family.

## Frequency tests

For an input $U_\mu$ in a spatial annulus of size $\mu$
or the initial unit ball, use
$$
 \|[Q_\lambda,b]U_\mu\|_\infty
 \lesssim_Q [b]_{C^{1/3}_x}\|U_\mu\|_2
 \begin{cases}
 \mu\lambda^{-1/3},&\mu\ll\lambda,\\
 \lambda^{2/3},&\mu\simeq\lambda,\\
 \lambda\mu^{-1/3},&\mu\gg\lambda .
 \end{cases}
$$
In the low case integrate the kernel increment against
$\|U_\mu\|_\infty\lesssim\mu\|U_\mu\|_2$. At comparable
scales use the $L^2$ norm of $|y|^{1/3}k_r(y)$.
For a high input $Q_\lambda U_\mu=0$ and only coefficient
blocks of size comparable to $\mu$ can return to the output
annulus. Their kernels have zero mass. Apply the Hölder
bound to each block and $L^2_x$ to $L^\infty_x$ projection
to the product. The weights are summable relative to
$\lambda^{2/3}$ on either side. Spatial Plancherel also
allows square summation of the inputs. No orthogonality
of the returned outputs is used.

Take $b=M^{-1/3}e^{iMx^1}$,
$U=e^{-iMx^1}\lambda f(\lambda x)$ for fixed Schwartz $f$
supported in frequency inside a region where $Q_{\rm out}$
is nonzero, $Q_{\rm out}(D_x)f\ne0$. For $M\gg_Q\lambda$
the coefficient seminorm and input norm are bounded and
the output supremum is comparable to $\lambda M^{-1/3}$.
This is a multiplier test. It gives no lower bound for
the graph average.

## Density test and review

The first failed line in the stronger sum with a changed
outside factor would bound the full density minus the
partial determinant at the center by $C L_p\mathfrak m_j(t)$. In the
[separate calculation](D33-tests.md) smooth exact graphs
at fixed nonzero temporal tilt have $A_j(0)=I_3$.
After dividing by the amplitude and letting it tend to
zero at fixed $N$, the full density increment at zero is
$\kappa\sum_{l\le N}1/l$. Its projected product has a
bounded first variation at zero when the increment is
inside the convolution. Taking it outside instead gives
a term proportional to that harmonic sum. In contrast
$\mathcal I(J)^{1/2}$ divided by the amplitude is
$O(\sqrt{\log(2+N)})$ and the divided source is bounded.
The frequency and time interval are fixed before both
limits. The example uses no asserted uniform lifespan.

See [pp. 1–3](../review/D33-tests.pdf) for the failure
even on one cell and [p. 4](../review/D33-tests.pdf#page=4)
for the surviving $L^2_x$ sum and fourth power bound.
The distinction is only for the supremum term in the
stronger estimate with the full density outside.
For the horizontal plane no such obstruction is asserted.
All the displayed estimates of §17 through (17.13)
use the partial determinant or compare to the identity.
The flat graph at $q=0$ has $\varrho=1$, $A_j=I_3$ and
zero projection error on either half.

Independent derivations checked the projection through
evaluation and the weighted commutator. Fresh referee
passes supported §17 through (17.13) and the counterexample
through (10). The second referee also derived the two
surviving bounds, checked here in (11)–(13) of the supplement.
One numerical correction to the first review concerns
$\int_0^1s^{2-9/4}\,ds=4/3$. The manuscript uses only
integrability. The [local checks](../tools/check.py) test
this exponent, the cell count, a signed discrete projection
with varying determinant and full density, and the two
sums in the example. These checks do not certify a proof.

The first pending estimate is [(17.14)](../review/D33.pdf#page=67).
[D34](D34.md) concerns the trace of $G_*$ and matching the
two signed scalar waves. Uniform control of $\mathfrak S$,
propagation and the nonlinear steps remain pending in this
manuscript.
