# D13 · Audit of dispersion and removal of the temporary bounds

22 December 2026 · [Question](D13.md) · [PDF](../review/D13.pdf) · [Reader](../review/D13.html) · [TeX](../review/D13.tex)

## Result

[D13a–c](../review/D13.pdf#page=1) recover [D02 (12)–(15)
and (1)](D02-01.md) on a given smooth timelike minimal graph.
The two temporary assumptions in [D12a (1)](D12-chord.md)
follow by strict improvement. The remaining smallness
condition is on the initial perturbation slope alone.

Use the [normalized harmonic chart](../notes/notation.md)
with $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C_JH^\infty$,
$0<|J|\le1$ and either time face $t_0$. Set
$E_{\sigma,0}=\|q(t_0)\|_{H^{1+\sigma}}$ and
$V=(\partial q,\Theta,w)$ with $w_{ab}=\Theta(e_a,e_b)$.
For sufficiently small $E_{1/3,0}$, all $1/3\le\sigma\le7/8$
and every closed subinterval $K\subset J$ of length $h>0$,
$$
\begin{aligned}
 \|q\|_{X_{1+\sigma}(J)}+\|V\|_{X_\sigma(J)}
    &\lesssim E_{\sigma,0},\\
 \|q\|_{Y_{\sigma+1/6}(K)}+\|V\|_{Y_{\sigma-5/6}(K)}
    &\lesssim h^{1/12}E_{\sigma,0},\\
 \mathcal I(K)&\lesssim h^{2/3}E_{1/3,0}^2 .
\end{aligned}
$$
Both time norms are taken block by block before square
summation. All component norms are positive with $dt,dx$.
The constants are uniform in the smooth solution, higher
norms, $\sigma$, intervals and scale indices, for the fixed
smooth cutoffs and plane bounds.

## Where the endpoint is obtained

[The fixed-profile calculation](D13-recovery.md) applies
D08c (6)–(8) after the two frame slots of [D11b (1)](D11-increments.md)
have been accounted for. For each fixed displacement use
[D11c (1)](D11-translations.md) before integrating over the
displacement box. On either half of a short interval $I$,
the source costs $C\|K_1\|_{C^1}\mathfrak d_j\mathcal I(I)$
for the fixed profile $K_1$, with
$\mathfrak d_j=\lambda^{-\sigma}\Omega_j$ computed on $J$.

[D09d (2)](D09-increments.md) uses spatial cancellation at
each source time, including the density. Only after expanding
the variable profile in the entries of the frozen frame do
we apply [D10a (3)](D10-oneforms.md) to individual fixed
forms. The remainder and commutators cost at most
$C(E+\delta)\lambda^{-1/6}\mathfrak d_j$ in the normalized
grid norm. In particular [D13a (8)–(9)](D13-dispersion.md)
use $w^{[j]}$ in $L^\infty$ and its remainder in $L^2$,
including high inputs returning to the output.
The sequence $\Omega_j$ alone suffices in D02 (12).
The bound for its $\ell^2$ norm uses [D12c (4)](D12-propagation.md)
under the temporary bounds, with no use of D02 (1).

On $K$ the [count](D13-count.md) leaves the factor
$$
 \min\big(h\lambda^{2/3},\lambda^{-1/3}+h+\mathcal I(K)\big)
$$
in the weighted **fourth power**. The $\lambda^{-1/3}$ term
allows one last piece. Splitting at $\lambda=h^{-1}$,
using Minkowski at the lowest order and substituting once
gives $\|B\|_{L^4(K)}\lesssim h^{1/12} E_{1/3,0}$.
Continuity from either face then improves both temporary
bounds to less than half their thresholds. At $\sigma=7/8$
summing with the two distinct frequency weights gives
$$
 \int_K\|\partial q\|_\infty\,dt
   \lesssim h^{7/8}\|q(t_0)\|_{H^{15/8}}.
$$
The higher norm enters only the estimate at that order.

## Independent recovery and tests

[D13d](D13-profile.md) and [D13e](D13-comparison.md)
use one profile in each time direction. The divergence system
controls the variation of the projected field over a small
fraction $\eta$ of a wavelength. Replacing the partial frame
by the identity before commuting the projection could cost
$C_\eta E\lambda^{1/6}D$ in the grid norm, which would
grow with frequency. After commuting, the tilt multiplies
the projected field itself. The local absorption coefficient
is $3^{1/4}(C\eta+C_\eta E)<1/2$ on the input interval.

For arbitrary coordinate forms this argument uses the
scalar trace and wave error of [D05b](D05-trace.md),
[D06c](D06-correction.md), the scalar sampling estimate
of [D10a §3](D10-oneforms.md) from [D07c](D07-spacetime.md)
and D08a–c. Choose the local absorption constants first,
then partition by the source mass, choose the trace band
and decrease the graph and slab thresholds. This proves
the one-form bound independently of D09 and the one-form
conclusion of D10. For the graph columns we also use
D13a §3 and D13b §1. This route establishes the same final
output bound. The separate remainder identity D02 (13)
was checked by the first route.

The [packets](D13-packets.md) are exact finite-energy
solutions at $p=0$. The convergent series in §2 uses the
cubic order of the solved nonlinearity. It gives the required
time of existence for these particular examples without a
general construction theorem. They attain the one-interval
powers, both time factors in D13a and the time exponent
in D13c (4).

For a unit interval the examples attain $\lambda^{3/4-\sigma}$
relative to the initial norm. The upper bound is
$\lambda^{5/6-\sigma}$. The [repeated concentrations](D13-measures.md)
show that the intervening $\lambda^{1/12}$ is unavoidable
from the numerical short-interval bounds alone. Whether it
is attained by the graph equation is open. The measure
extension uses the length of an enclosing interval. Its
final example rules out using only the Lebesgue measure
of a disconnected support. None of these tests gives
a lower regularity bound for local well-posedness.

## Checks and limits

Three independent AI derivations treated the fixed profiles,
the time sums and the packet tests. Three fresh AI reviews
found no remaining blocking implication under the stated inputs.

- The first checked the signed jumps, weighted spatial
  source subtraction, both commutators, last interval and
  bootstrap, including D13c (3)–(4). D13b now names the
  hypotheses of (6) separately from its conclusion.
- The second checked the two density systems, time variation,
  transverse curl and order of both absorptions. The normalizing
  profile now has the same thin time support explicitly.
  The scalar dependencies are given directly.
- The third checked the series, real reflected sectors,
  time reversal, power tests and covering constants for
  measures. The interval restriction on $K$ is explicit.

The [local checks](../tools/check.py) include 775 pairs
of time and frequency scales, 36 real packet phases and
108 finite observation budgets. The 22-page PDF is printed
from the offline reader. Native LaTeX compilation remains
untested. The finite checks and reviews do not certify the
proof. The [next review](D14.md) concerns the common smooth
lifespan in D02 §9. Stability, rough construction, uniqueness
and continuous dependence still require separate verification.
