# L36-03 · A restart test on one spatial scale

26 December 2026 · [Card](L36.md) · Calculation for independent review

I check which gap power is actually used by physical continuation.
The test is local in the data, with no bound on their global
Sobolev size in the smallness constant. Only the reviewed
standalone results listed below enter. I spell out how to
use their proofs outside the smaller radius specified in L34.

## Claim

Use L35 eq:fl-graph in physical coordinates $X=(\tau,z)$,
$m=\operatorname{diag}(-1,1,1,1)$, $P=d_X\phi$,
$Q(P)=1+m^{-1}(P,P)$, $\mathbf g=m+P\otimes P$.
Fix $A<\infty$, $q_0>0$, and the profiles. For finite $a=s-1$
put
$$
 r=\min(a,7/4)\ge 5/3,\quad \rho=r-3/2,\quad
 \Delta=r-5/3,\qquad
 \epsilon=\begin{cases}\sqrt{\Delta}&\Delta>0,\\1&\Delta=0.\end{cases}
$$
Take real $H^{a+1}\times H^a$ data on $\mathbb R^3$,
$G=(\phi_1,\partial_z\phi_0)$, $\|G\|_\infty\le A$,
$\inf_z Q(G)\ge q_0$. Assume $A_r(G)<\infty$ where
$$
 A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V),\qquad
 Z(V)=\|(\sqrt{1+l}\,2^{5l/3}\|P_l V\|_2)_{l\ge0}\|_{\ell^6}.
$$
Use $P_l$ from L34 including the ball. The data topology includes
the weight at equality. Use Lebesgue measures and positive
component norms. For a dyadic $R\le1/2$, $i\in\mathbb Z^3$,
$x_i=Ri$, $p_i=G(x_i)$, let $\eta=1$ on $B_4$ be smooth
with support in $B_8$ and use L34 eq:asm-height,
$$
 \begin{aligned}
 H_i(y)&=R^{-1}(\phi_0(x_i+Ry)-\phi_0(x_i))-p_{i,\rm sp}\cdot y,\\
 E_i(y)&=\left(\eta(y)(\phi_1(x_i+Ry)-p_{i,\rm t}),
                            \partial_y(\eta H_i)(y)\right),\\
 L_R(G)&=\sup_i A_r(E_i).
 \end{aligned}                                                     \tag{1}
$$
Only the data on $B_{8R}(x_i)$ enter $E_i$.
There is $c>0$ depending only on $A,q_0$ and the profiles such that
$$
 L_R(G)\le c\epsilon\quad\Longrightarrow\quad
 \text{the physical flow exists for }|\tau|\le R/2
 \text{ with }Q(P)\ge3q_0/4 .                                    \tag{2}
$$
One scale suffices. The regularity, competitor class, persistence
and continuity are those of L35 Lemma 1. The observation constants
in this one-scale version can use $R$ and the global data bound.
For two such data at this scale the shrinking ball estimates
eq:fl-balls have constants uniform in $R,r,a$ and the global
norms. This asserts no uniform bound on the energy itself in
terms of just the pointwise data bounds.

## Inputs and constants

First enlarge the sampled plane family to $|p|\le A+1$,
$Q_p\ge q_0/2$ for perturbations of data. Allow the segment
reserve in L30 eq:ball-segment. On the slice preserving
chart of L34 eq:asm-chart one has $0<c_1\le n_p\le1$,
$dt=n_p\,d\sigma$, $dx=\det D_p\,dy$, $\sigma=\tau/R$,
and the incoming slope is $v_i=C_{p_i}^{-T}E_i\circ D_{p_i}^{-1}$.
In particular the time row is
$n_{p_i}^{-1}(E_{i,\rm t}-\beta_{p_i}\cdot E_{i,\rm sp})$
at the transformed point. Norms $A_r$ before and after the
linear chart compare uniformly by finite block overlap, with
uniform constants on $5/3\le r\le7/4$. The volume density
in $(t,x)$ is $\sqrt{Q/Q_p}$ before the overall dilation.
The physical shift is retained.

The normalized threshold of L31 eq:lim-small is $c_{31}\epsilon$
at lower order $r$. Its regularity and comparison constants
at that order are uniform. The earlier comparison with
different planes L30 also uses this power. Indeed L25 at
weight $1/2$ supplies the strict excess
$\Delta^{-3}h^{1+6\Delta}e_i^6$, $e_i=\|v_i\|_{H^r}$, which
is $O(c_{31}^6)$ on $h\le1$. Thus the mass stays small.
The time suprema of the energy blocks come from L25
eq:cnt-prop before tightening the gap. At weighted equality
that envelope gives
$$
 (1+l)2^{10l/3}\sup_t\|P_l q^{(i)}(t)\|_2^2
 \lesssim\sum_n(1+|l-n|)2^{-|l-n|/4}
                       (1+n)2^{10n/3}\|P_n v_i\|_2^2 .
$$
Apply convolution on $\ell^3$ to return the weight on either
half. These estimates, with L31 Lemma 2 and both chart maps,
give L35 eq:fl-room at $c_*\epsilon$ even in the strict case.
Choose $c$ small enough for the chart and two further uses
of the uniform comparison constant, as in L35 Lemma 2, allowing
a fixed factor of two on (1). Nothing here divides the mass by
$e_i^2$. No global height bound or upper order enters this choice.

## Construction on this slab

Apply the argument of L34 §4 directly. At each $i$ the cut
perturbation is compatible. Its height is compactly supported
and in $H^{a+1}$ by the spatial row and its finite $L^2$ norm.
Use L31 at $r$. Return to every higher order at this threshold
by L29 eq:cmp-tail on the smooth approximants, taking $k>b$
at each $b\ge r$, and L31 eq:lim-time. Both decay exponents
in each formula are strictly positive. When propagating a
higher order from a weighted reference use the lower trace
ball throughout. The constants at fixed upper order may grow.
The zero height block follows by time integration. This is
the proof of L35 eq:fl-envelope and Lemma 3.

Pull back by L34 eq:asm-pull. The weak equation changes
variables with factor $R^3/\det C_p$ on the test gradient.
The traces agree with the physical data on $B_{4R}(x_i)$.
Each solution meets the one-sided reference condition of
L33 Lemma 7 on compact sets. Indeed the strict gap bounds
the weighted block supremum, and at equality the sixth power
norm does so. Translations, the fixed dilation and compact
cutoffs preserve finiteness. Thus the solutions agree on
overlaps inside $|z-x_i|<4R-|\tau|$ by physical speed one.
The same lemma gives uniqueness against distributional timelike
graphs with a locally uniform margin and locally essentially
bounded $H^{5/3}$ slopes up to the included faces. This
argument uses no global smallness of $G$.

L34 Lemma 2 gives a finite global square sum and at equality
the shifted lists in eq:asm-shift. They need not be small.
L34 Lemma 4, eq:asm-tail and eq:asm-z sum the physical
energies without differentiating a partial partition as if
it summed to one. In particular $\partial_XP$ is obtained
from the full sum of the rescaled derivatives. At fixed $R$
the input lists on omitted cells tend to zero, uniformly on
convergent data sequences by linearity. The height is then
recovered by eq:asm-primitive.

For clarity the cost of the enlarged strict threshold on
a closed interval $K$ is explicit. Put $H_*=|K|/R\le1$,
$h_i=n_{p_i}H_*$ and
$D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$. At $\Delta>0$ one has
$$
 \begin{aligned}
 \Delta^{-3}h_i^{1+6\Delta}e_i^6
 &\le C c^4\Delta^{-1}h_i^{2/3+4\Delta} h_i^{2r-3}e_i^2,\\
 \mathcal I(P,K)
 &\lesssim |K|^{2r-3}
       \big(1+c^4\Delta^{-1}H_*^{2/3+4\Delta}\big)D_r^2 .
 \end{aligned}                                                     \tag{3}
$$
Use L31 eq:lim-mass, split at zero if needed, and sum by
L34 eq:asm-interval and eq:asm-square. Here
$\mathcal I(P,K)=\sum_l2^l\|P_lP\|_{L^2_KL^\infty_z}^2$.
Plane constants cost $H_*\sum_i |p_i|^2$. This proves the
second line also on a subset of cells with the corresponding
trace sum in place of $R^{2r-3}D_r^2$ before dilation.
Thus (3) has a uniform quadratic constant on
$H_*\le\Delta^{3/(2+12\Delta)}$. With $c\Delta^{3/4}$
in (2) the same constant is available on all intervals.
For larger $H_*$ the bound with the gap cost is sufficient
for L35 eq:fl-flow, which allows dependence on $r$ here.
For $b=a>r$ use L35 eq:fl-count at $b<2$ and the order two
energy for $b\ge2$. The count only needs mass at most one
on the chart half. At equality L34 eq:asm-logcell is
unchanged. It keeps the cell square sum inside the sixth
power norm and $H_*\sum_i Z(E_i)^6$ separately.

For continuity use the same $R$ on a neighborhood by the
reserve above, the uniform bound of L34 eq:asm-square on
data differences and Sobolev embedding. The solved defect
in L35 eq:fl-defect costs $C|p'-p|\|E\|_{H^1}$ on one cell.
L35 eq:fl-room and the fixed target argument therefore
give convergence on finite lists in $L^\infty_\sigma L^2_y$.
The normalized tails in §§3–4 there only need the bounds just
verified, with the fixed factor in (3) allowed. For the ball
comparison of §5 take $\delta=c_1\epsilon$ in eq:fl-small,
with $c_1$ small for the common cutoff and the physical
launch threshold. Then choose $c$ smaller for the embedding
and for $C_\eta(\delta+C_*c\epsilon)$ to fit that threshold.
Far planes dominate the perturbations on both faces. For
near planes L35 eq:fl-thin controls the new slope difference
even on thin intersections. L31 compares and L33 identifies
the target, with the same $R^{3/2}$ on each side. This proves
the uniformity claimed in (2).

## Lifespan and concentration at a finite end

By L34 eq:asm-square, (2) applies in particular if
$R^\rho M\le c'\epsilon$ with $M\ge A_r(G)$.
The largest such dyadic $R\le1/2$ is comparable to
$\min(1,(c'\epsilon/M)^{1/\rho})$, taking $1/2$ at $M=0$.
Here $c'$ depends on $A,q_0$ and the profiles. A strict
reserve in its choice covers nearby data. Use this radius
and restrict by uniqueness for the bounds with constants
depending only on the given data bounds and indicated orders.
For the original hypotheses of L35 one can take $A=C M$
by the uniform lower Sobolev embedding. The resulting threshold
then depends on $M$ through the plane family.

Suppose $\tau_*$ is a finite maximal endpoint in either
direction and $d=|\tau_*-\tau|<1/8$ with $\tau$ in the
interval of existence. Suppose at this time
$\|P(\tau)\|_\infty\le A$, $\inf_z Q(P(\tau,z))\ge q_0$.
Choose the unique dyadic $R$ in $(2d,4d]$. Apply (1)
to the actual traces at $\tau$. Then
$$
 \exists i\in\mathbb Z^3:\quad
 A_r(E_i)>c\epsilon,\qquad
 d^\rho A_r(P(\tau))\gtrsim_{A,q_0}\epsilon .                     \tag{4}
$$
Indeed, if every cell met (2), the new slab of half length
$R/2>d$ would extend past the endpoint. Agreement on the
overlap follows as in L35 §7. Each restart has finite height
and upper norms, with no need for a bound on them along a
sequence. This gives the first assertion, with the input
ball of radius $8R\le32d$. Apply L34 eq:asm-square and
$R^\rho\le 4^\rho d^\rho$ for the second.

The test holds separately at every such time. The centers may
move. The local lower bound is for the compatible cutoff slope,
including the differentiated cutoff of the affine remainder.
It gives neither growth of any single dyadic block nor a fixed
spatial singular point. Bounded pointwise slopes and a common
margin are essential to the uniformity of this argument.

The first unsupported strengthening of (3) by this route would
replace the factor $1+c^4\Delta^{-1}H_*^{2/3+4\Delta}$ by a
uniform constant for all strict gaps at the larger threshold.
L25 §6 rules out that inference from the numerical counts alone.
The unweighted graph estimate at $r=5/3$ remains separate.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L36.md) | (L36.1) and second test | C6002FF74329 |
| [Count](../tex/counting.tex) | eq:cnt-prop, eq:cnt-gap, §6 | 4B6C648D4DDB |
| [Comparison](../tex/comparison.tex) | Lemma 3, eq:cmp-tail | 55FF8359763C |
| [Physical balls](../tex/balls.tex) | Lemma 3, eq:ball-segment | 349BA2C1F077 |
| [Completion](../tex/completion.tex) | Lemmas 1–3, eq:lim-small, eq:lim-time, eq:lim-mass, eq:lim-balls | 7E3A111AEA50 |
| [Cones](../tex/local.tex) | Lemmas 1 and 7 | 3336B178A42D |
| [Construction](../tex/assembly.tex) | Lemmas 1–4, eq:asm-square, eq:asm-shift, eq:asm-pull, eq:asm-interval, eq:asm-logcell | A0A8C1491A0F |
| [Flow](../tex/flow.tex) | §§1–5 and 7, eq:fl-room, eq:fl-count, eq:fl-thin | 7D2DE3FFE08C |
