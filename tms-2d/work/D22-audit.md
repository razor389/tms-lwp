# D22 · Audit of the general-data construction

23 December 2026 · [Question](D22.md) · [PDF](../review/D22.pdf) · [Reader](../review/D22.html) · [TeX](../review/D22.tex)

## What is established conditionally

[D22a (1)](D22-data.md) and [D22b](D22-assembly.md)
give the general-data construction, uniqueness and continuity
asked for in [D04c](D04-data.md). The uniform estimate D04c (3)
is reserved for [D23](D23.md). This argument takes no conclusion
from D04 or the three-dimensional manuscript.

Use physical harmonic graph coordinates and
$\mathcal H^s=H^s(\mathbb R^2)\times H^{s-1}(\mathbb R^2)$.
For $D=(\phi_0,\phi_1)\in\mathcal H^s$, $s\ge7/3$, assume
$P=(\phi_1,\partial_x\phi_0)$ satisfies
$$
 |P|\le A,\qquad Q(P)=1+|P_{\rm sp}|^2-P_0^2\ge q_*>0,
 \qquad \|P\|_{\dot H^{4/3}}\le M .
$$
The solution is continuous into $\mathcal H^s$ in ordinary
traces on $[-R,R]$, $R=c(A,q_*)(1+M)^{-3}$, and
$\phi_{tt}\in C_tH^{s-2}$. It has $Q(d\phi)\ge q_*/2$
and depends continuously on the data in these norms.
For $M>0$ one can take $R=c(A,q_*)M^{-3}$. The same
interval serves all higher orders present in the data.

Competitors solve the distributional equation with current
locally integrable in the interior, $Q>0$ almost everywhere
and ordinary pairs locally bounded in $L^\infty_t\mathcal H^{7/3}_x$
up to the faces. The constructed solution supplies the strict
first graph for the comparison. Uniqueness applies to data
given by the canonical traces of [D21c](D21-traces.md).

## Inputs and reconstruction

- [D19a (1)–(3)](D19-construction.md) and [D19e §4](D19-geometry.md)
give the fixed-plane flow and differentiated traces. They retain
the hypotheses of the smooth estimates D14 and D18, including
the short-interval estimates of D10 and their dependencies.
[D21b (1)–(3)](D21-chart.md) returns the equation, slope
and ordinary velocity to physical coordinates, including the shift.
- [D21e (1)–(2)](D21-domain.md) gives smallness on radius
$6R$ balls at cost $CR^{1/3}M$. The time interval also
works under the local smallness of $\mathcal A_R(P)$
alone with the same slope and margin assumptions.
[D22a (4)–(5)](../review/D22.pdf#page=3) gives
$$
 \sum_i\|D_i\|_{\mathcal H^s}^2\simeq_s
          \|\partial_xP\|_2^2+R^{2(s-2)}\|P\|_{\dot H^{s-1}}^2
$$
for every $s>2$. This is a localization estimate. The flow
requires $s\ge7/3$. Summing the uniform cell bound would
give an infinite majorant. The slow velocity example on
[page 4](../review/D22.pdf#page=4) also excludes dropping
the first summand for these particular cutoff data.
- Initial agreement to radius four gives clearance at least
one on overlaps up to both time faces by [D21a (2)](D21-flux.md)
and D21b §3. [D22b (3)–(6)](../review/D22.pdf#page=7)
sums the **increments** of the local perturbation slopes,
with the time supremum inside the square sum. The affine
slopes cancel. Integrating the velocity supplies the low
height. For continuity freeze the limiting planes, recompute
the means and bound the complementary tail before using
continuity on a finite set of cells.

## The interval and the continuation test

[D22c §§1–3](D22-lifespan.md) shows that all available
orders have the same maximal strict interval. The conserved
density $(1+|\partial_x\phi|^2)/\sqrt Q-1$ and the homogeneous
$1/3$ Hölder estimate bound the supremum of the slope whenever
its $\dot H^{4/3}$ norm stays bounded. Thus at a finite
endpoint $T$ the sum of the latter norm and $(\inf_x Q)^{-1}$
must tend to infinity. With the slope and margin controlled,
the local test fails on a ball of radius $12|T-t|$, and the
slope above frequencies $c/|T-t|$ costs at least
$c'|T-t|^{-1/3}$ in $\dot H^{4/3}$. Existence of breakdown
with the margin and slope controlled remains open.

[D22c §§4–5](../review/D22.pdf#page=12) modifies the
[D21f](D21-contact.md) profile. The incoming angles equal
$2\arctan\sqrt{q_*}$ off a small interval. On the earlier
slice at least one angle has that value. The bounds
$|P|^2\le1+q_*$ and $Q(P)\ge q_*$ survive nested spatial
cutoffs. For $0<q_*\le1$, $A\ge\sqrt{1+q_*}$ and actual
homogeneous slope norm $M>0$, the infimum of forward strict
lifespans over smooth compact data has order $M^{-3}$.
Agreement up to times strictly before contact suffices.
The compact extension may fail earlier elsewhere. Time
reversal gives the backward bound. This leaves smaller
$A$, continuation through contact and the optimal regularity
for well-posedness undecided.

## Quantitative bounds

Direct scaling in D22b (5) charges
$R^{2-s}\|\partial_xP\|_2$ in a high norm. This proves
finiteness, but gives a loss as $R$ decreases.

1. [D22d (1)–(6)](D22-scales.md) uses maximal admissible
cubes of sides $l_i\ge R$. The radius $6l_i$ balls have
bounded overlap. The failed parent tests use radius $25l_i$
balls. A disjoint selection in order of increasing radii
and the sum of the weights $l_i^{-2(s-2)}$ avoid assuming
bounded overlap at this larger radius. The global interpolation
estimate (6) follows by integrating the level set inequality.
2. [D22e (1)](D22-bounds.md) groups the local outputs by
$2^k/l_i$ before projecting in physical frequency. The
power $b=s-1$ for slopes or $b=s-2$ for differentiated
fields is positive, so the lower outputs sum. This gives
homogeneous bounds with constants independent of $R,M$.
At order zero the same negative-index sum would diverge.
D22e (3)–(4) uses a relative conserved current and the
initial ball averages of the slopes.
3. [D22f (1)–(6)](D22-increments.md) gives
$$
 \sup_{|t|\le h}\|d\phi(t)-P\|_{H^{s-1}}
 \lesssim_{s,A,q_*}\|\min(1,h|D_x|)P\|_{H^{s-1}},\qquad 0<h\le R .
$$
The comparison in (2) is between the original datum and
its own smooth truncation at unit scale after dilation by
$h$. The fixed planes are admissible for both, even under
the local criterion. This uses only D21b (3) for stability.
The two frequency powers are tested with exact waves on
[pages 26–27](../review/D22.pdf#page=26).

## A sharper pointwise modulus

[D22g (1)](D22-reference.md) takes a fixed reference datum
in $\mathcal H^{s+\rho}$ and allows arbitrary nearby data in
$\mathcal H^s$, $0<\rho\le1$. The ordinary top traces admit
a pointwise Hölder estimate of order $\rho$ for $s+\rho>17/6$
and of every smaller positive order at equality. In particular
one additional derivative suffices for a Lipschitz estimate
from the fixed reference.

[D19d (3)](D19-summation.md) pays for discarding both tails
with $2^N$ comparable to the ratio of the reference size plus
the data distance to that distance. A direct spatial energy
argument controls slopes at order $r=s+\rho-2$ for $r>1$.
At $r=1$ the bound $\|v\|_\infty\lesssim\|v\|_{H^1}$ fails.
The stronger argument in D22g §§3–6 uses [D10a (2)](D10-oneforms.md)
on $G_k=dP_kw$. Its fourth norm costs
$\lambda^{3/4}(1+h\lambda^{1/3})^{1/4}$ on time length $h$.
The dyadic source estimate (6) has no loss at low output.
At $r=5/6$ the order $r+1/(N+4)$ costs
$\exp(C_L\sqrt{N+4})$ after iteration. Removing this loss
to obtain the exact exponent at equality remains open.

[D22g §7](../review/D22.pdf#page=34) uses disjoint copies of
the [D19f §4](D19-dependence.md) waves in one fixed datum.
Changing tilt $j$ costs $O(\lambda_j^{-1})$ and gives height
separation at least $c_h c_j^2\lambda_j^{-\rho}$ at any
fixed sufficiently small $h>0$. This excludes every larger
exponent for $0\le\rho<1$. The example gives an obstruction
to pointwise Lipschitz estimates below one derivative of extra
Sobolev regularity. It gives no obstruction to continuity
or local well-posedness.

## Review record

Three independent AI calculations examined the construction,
the sums and sharpness. Three fresh AI reviews examined
D22a–c, D22d–e and D22f–g respectively. The fractional cutoff
integral, the margin after averaging and the multiplier test
were made explicit. The last review suggested the one-derivative
threshold and a fixed reference testing it. A further independent
energy calculation and review examined the two-order argument.
The final dyadic proof including D22g (5)–(8) received a fresh
review. No blocking inference was reported under the stated
inputs. Human mathematical verification of the argument and
its dependencies remains open.

The [local checks](../tools/check.py) test the pulse bounds,
relative currents, frequency sums and exponents. The 36-page
PDF was printed from the offline reader. Formula widths, page
starts, outline, TeX braces and environments were checked.
Native LaTeX compilation remains untested. These checks do
not certify a proof.

[D23 (1)–(2)](D23.md) next tests uniform physical stability
for two arbitrary data sets, starting with local recovery of
the affine offsets in the half-order norm.
