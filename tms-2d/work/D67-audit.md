# D67 · Square summation and the Cauchy problem for general data

25 December 2026 · [Question](D67.md) · [Section 51](../review/D67.pdf#page=686) · [Section 52](../review/D67.pdf#page=700) · [Next](D68.md)

## Result and dependencies

[Theorem 51.1](../review/D67.pdf#page=686) gives both sides of
[(50.33)](../review/D66.pdf#page=685) for every real $s>2$.
[Theorem 52.1](../review/D67.pdf#page=700) uses it to construct
the solution on a common time interval. This supplies the final
implication for [proposed Theorem 1.1](../review/D67.pdf#page=4)
at every $s\ge7/3$, including $19/8$, subject to the earlier
estimates. Review of the entire argument by a mathematician
remains open. The half-order stability bounds for two general
data sets remain separate.

The PDE inputs are the [physical flow](../review/D67.pdf#page=613),
its [smaller restart domain](../review/D67.pdf#page=617) and
[joint continuity](../review/D67.pdf#page=621), the local data
bounds [(50.6)](../review/D67.pdf#page=665) and
[(50.8)](../review/D67.pdf#page=667), the
[local traces](../review/D67.pdf#page=562) and
[comparison on balls](../review/D67.pdf#page=673).
There is no new estimate imported from a paper.

## The linear estimate

Work on the initial slice $\mathbb R^2$ with Lebesgue measure
and the unitary Fourier transform. Use
[(51.1)](../review/D67.pdf#page=686), $W=P(R\,\cdot)$,
$h_i=\int\eta T_i f$, $\bar p_i=\int\eta T_iW$, $p_i=W(i)$.
Here $\eta$ is smooth, even, supported in $B_1$ and of mass
one. In [(51.4)](../review/D67.pdf#page=687) subtract arbitrary
height constants $c_i$ and slopes $a_i$ before multiplying
by $\chi$, one on $B_4$ and supported compactly in $B_5$.
For every real $s$ the squared sum costs precisely, up to
constants locally bounded in $s$,
$$
 \mathcal K_s(R,P)^2+\sum_i(|c_i-h_i|^2+|a_i-\bar p_i|^2),
 \qquad
 \mathcal K_s(R,P)=\|\partial_z W\|_{H^{s-2}} .
$$
This statement uses smooth pairings at negative orders. For
$s\ge2$ the square of the first norm is comparable to
$\|\partial_xP\|_2^2+R^{2(s-2)}\|P\|_{\dot H^{s-1}}^2$,
by separating $R|\xi|\le1$ and $R|\xi|>1$.

1. Periodize the spatial input over translates by $2\pi k$ of
   $[-\pi,\pi)^2$. Parseval in the lattice variable gives
   [(51.7)](../review/D67.pdf#page=688). The weighted quotient is
   at most $(1+|\xi-\nu|)^{|b|}$ for order $b$ and
   $0<\tau\le1$. The Fourier transform of the cutoff absorbs
   this factor in the lattice sum and the integral. Duality
   gives synthesis at all these orders. None of the bounds
   requires a frequency restriction on the localized output.
2. First use $(h_i,\bar p_i)$. On the high spatial input the
   derivative norm controls both full entries as well as the
   localized averages. On the low input a bound on the full
   entries before subtraction would require uncontrolled low
   frequencies. Subtract the two means and the linear part
   first. Poincaré on $B_6$ bounds the slope remainder, then
   the height remainder by the slope remainder. Evenness
   removes the mean of the linear part. This includes every
   derivative falling on the height cutoff. Higher derivatives
   now cost only the first derivative of the low slope after
   summing by finite overlap. Changing the affine part adds
   fixed smooth profiles with the displayed coefficients.
3. Conversely recover $(\partial_z v,\partial_z^2 f)$ on the
   inner balls by [(51.11)](../review/D67.pdf#page=691).
   Synthesize this derivative with the partition supported in
   $B_2$ and recover the two mismatches by testing against
   $\eta$. In fractional difference language the pairs at
   distance at most one share an inner ball. For $s-2=m+\theta$,
   $m$ a nonnegative integer and $0<\theta<1$, the far integral
   costs at most $(4\pi/\theta)\|\partial_z^{m+1}W\|_2^2$.
   The synthesis proof also covers integers directly.
4. For the [single patch estimate](../review/D67.pdf#page=692)
   insert a cutoff equal to one near the support of $\chi$
   inside $B_{11/2}$. Control the slope there before
   differentiating the localized height. Point evaluation on
   $H^{1+a}$, $a=s-2>0$, then bounds $p_i-\bar p_i$.
   The outer cutoff sees only $B_6$.

## Sampling and failure tests

For $\sum_i|p_i-\bar p_i|^2$ relative to $\mathcal K_s^2$,
the best constant is $1/(4\pi a)+O(1)$ as $a\downarrow0$.
At $a=0$ with rescaled input frequencies at most $N$ it is
$(\log N)/(2\pi)+O(1)$. See
[(51.14)](../review/D67.pdf#page=693) and
[(51.15)](../review/D67.pdf#page=694). The zero cell is
controlled by the vanishing of the difference multiplier.
The leading lattice mass comes from the radial integral
with density $(2\pi)^{-2}$. A velocity with Fourier transform
$\langle\xi\rangle^{-2-2a}$ or
$|\xi|^{-2}\mathbf1_{1\le|\xi|\le N}$ attains the respective
leading term already at the origin. In the second test a
small multiple of $1/\log N$ preserves a strict timelike
margin. The loss concerns the choice of point samples.
Averaging works at $s=2$. No sharpness of the PDE threshold
or of the lifespan follows.

For small $R$ a fixed quadratic height on $B_1$ leaves a
remainder of order $R$ on at least $cR^{-2}$ patches.
For large $R$ a fixed smooth velocity near $(1,0)$ misses
all sample points while its localized homogeneous norm
grows as $R^{s-2}$. These [tests](../review/D67.pdf#page=695)
require both powers in the square sum. To restore the full
pair, [(51.17)](../review/D67.pdf#page=696) separately controls
the height and slope samples. At fixed $R$ convergence in
$\mathcal H^s$ is equivalent to convergence of all three
arrays in the square sum by [(51.19)](../review/D67.pdf#page=697).

## From the small flow to the full graph

The supremum $e_R(D)$ over patches at order $7/3$ sets the
threshold. It is comparable to the supremum of the rescaled
slope variation on balls of radius $6R$ by
[(52.4)](../review/D67.pdf#page=701). Many widely separated
small patches can have a large square sum. Only the supremum
has to be small. For $M\ge\|P\|_{\dot H^{4/3}}$, take
$R=c(A,q_*)(1+M)^{-3}$. The bound $e_R\lesssim R^{1/3}M$
permits one choice of $c$ for all $s$. The same argument
permits $cM^{-3}$ when $M>0$.

Use the fixed plane family $A+1,q_*/2$. The open neighborhood
[(52.5)](../review/D67.pdf#page=702) and the smallness in
[(52.6)](../review/D67.pdf#page=702) give $Q(dU_i)\ge3q_*/4$
uniformly in space and time, also for perturbed data. Restore
$h_i+p_{i,0}\sigma+p_{i,\mathrm{sp}}\cdot z$ to the perturbation
$F_i$. For any point of overlap of the radius three balls,
a ball of radius strictly greater than one lies in both
initial radius four balls. Comparison of the full pairs
therefore reaches both time faces. In the weak equation
every derivative of the partition cancels after summing
the common current on overlaps. The physical weak pairing
acquires $R^2$.

The [individual flow bounds](../review/D67.pdf#page=704)
and integration of the velocity give
$\sum_i\|F_i\|_{X^s}^2\lesssim_s\mathcal K_s^2$
with the time supremum **inside** each summand. Spatial
localization alone gives only $C_\sigma\ell^2 H^b$.
Disjoint time pulses of maxima $j^{-1/2}$ on distant
patches disprove the reverse inference on
[page 698](../review/D67.pdf#page=698).
After restoring the affine pieces, synthesis gives all three
continuous time traces with the factors $R^{2-j}$ in
[(51.22)](../review/D67.pdf#page=699). Differentiating the
local equalities first removes the samples in
[(52.14)](../review/D67.pdf#page=705).

For uniqueness take the constructed graph first and use
radius $2R$ at an arbitrary center. The competitor needs
only the stated local distributional class. For continuity
use [(52.16)](../review/D67.pdf#page=707) on the complement
of a finite set, then joint continuity in the plane and
the data on that set. A bounded array could translate to
infinity. Strong convergence gives the necessary uniform
tails. [Page 708](../review/D67.pdf#page=708) also gives the
alternative of fixing each limiting plane on the finite set.

[Proposition 52.2](../review/D67.pdf#page=709) resamples
at later times. The outer ball of radius six and the
partition radius two cost eight lattice units. First
propagate from zero at the lowest order, then reduce the
initial threshold once for all restarts. Starting at $t$
one can reach zero in time at most $R$. A second application
from zero reaches any $t'$ with total radius sixteen. This
avoids applying the small flow for a time $2R$.

## Review and next question

Independent derivations covered the square sum and the
localization maps. A separate referee tested both directions
and endpoint failure. A further review checked the construction
and propagation. Two fresh referees read the written sections
separately. The text specifies the intermediate cutoff on the
slope and the uniform strict margin in the data neighborhood.
The arguments were compared with [D22a](D22-data.md), Sections
3–4, and [D22b](D22-assembly.md), Sections 1–4, after derivation.
The arithmetic checks cover the frequency regimes, physical
dilation, a centered quadratic, the translated annular mass,
the margin and the restart count. These checks do not verify
the proofs.

The first outstanding estimate for Proposition 1.2 is
[(52.22)](../review/D67.pdf#page=711). It compares two
different initial graphs even when their plane centers
are separated. See [D68](D68.md).
