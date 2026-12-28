# L11-03 · Independent audit of physical patching and comparison

24 December 2026 · [Card](L11.md) · [Conventions](../notes/notation.md)
· [Rough input](L10-04-result.md)

## Statement tested

I derived the summation and comparison below from the card and the
reviewed inputs before reading the L11 drafts. All norms use positive
components in the original graph coordinates $X=(\tau,z)$ with
Lebesgue $d\tau,dz$, or the indicated rescaled variables. We use
$P=d_X\phi$, $Q(P)=1+m^{-1}(P,P)$,
$\mathbf g=m+P\otimes P$ and the original divergence flux
$Q(P)^{-1/2}m^{-1}P$.

Take real $(\phi_0,\phi_1)\in H^s\times H^{s-1}(\mathbb R^3)$,
$G=(\phi_1,\partial_z\phi_0)$, $Q(G)\ge q_0>0$ and
$$
 a=s-1,\qquad r=\min(a,7/4)=1+\gamma,\qquad
 \rho=r-3/2,\qquad \vartheta=2\gamma-1,\qquad
 w_j=\sqrt{1+j}.
$$
The strict test has $s>8/3$ and $A_r(V)=\|V\|_{H^r}$. Separately
at $s=8/3$ use $A_r(V)=\|V\|_{H^r}+Z(V)$ with
$Z(V)=\|(w_j 2^{rj}\|P_j V\|_2)_j\|_6$ and $r=5/3$.
Use $Z_J$ for this norm with $\sup_J$ inside each block.
Require $A_r(G)\le M$ in the corresponding test.

* **(L11.2)** is supported for each $a\ge r$ in the strict
  test and for $a=r$ at weighted equality, including the
  affine slopes, differences and the height cutoff.
* **(L11.1) and (L11.3)** are supported on
  $J=[-R/2,R/2]$ for every sufficiently small dyadic $R$.
  The constants in those inequalities can be taken independent
  of $R$ in this range. They allow $M,q_0,r$, profiles and the
  displayed order, including dependence on any strict L7 gap.
* **Construction and uniqueness** on all of $\mathbb R^3$
  for this local time, persistence, continuity, comparison on
  arbitrary shrinking balls and restart are supported under
  the hypotheses below. No bound on higher norms or frequency
  tails enters the lifetime. At weighted equality the separate
  $Z$ bound enters the lifetime and the local uniqueness class.
  The unweighted equality case remains outside these inputs.

## A summation lemma including the ball

Write $R=2^{-k}\le1$, $W(y)=G(Ry)$ and $H(y)=R^{-1}\phi_0(Ry)$.
Take smooth fixed compact cutoffs with $\chi$ supported on
$B_2$ and $\sum_{i\in\mathbb Z^3}\chi(y-i)=1$, obtained by
normalizing translates of a bump positive on $\overline B_1$.
Write $\chi_i(z)=\chi(z/R-i)$. At unit scale let
$\mathcal A V=(\eta(y)V(i+y))_i$ and
$\mathcal S (V_i)=\sum_i\chi(y-i)V_i(y-i)$. For an even integer
$m>b>0$ define
$$
 K_{b,m}(n)=2^{-(m-b)n_+-b(-n)_+}.
$$
For input block $l$ and output $j$ the following bounds hold,
including $j=0$ or $l=0$.
$$
\begin{aligned}
 2^{bj}\|(\|P_j(\mathcal A P_l V)_i\|_2)_i\|_2
 &\lesssim_m K_{b,m}(j-l) 2^{bl}\|P_l V\|_2,\\
 2^{bj}\|P_j\mathcal S((P_l V_i)_i)\|_{L^\alpha L^p}
 &\lesssim_m K_{b,m}(j-l) 2^{bl}
      \|(\|P_l V_i\|_{L^\alpha L^p})_i\|_2 ,
 \qquad (\alpha,p)=(\infty,2),(2,\infty).
\end{aligned}                                                     \tag{R1}
$$
The $P_j$ are spatial Fourier projections. For $j\le l$
use their uniform kernel bounds, bounded overlap before the
output projection and, for the second row, the time supremum
of a sum of squares bounded by the sum of the suprema. For
$p=\infty$, bound a spatial supremum by the square sum of
the individual suprema and integrate in time. For $j>l$ apply
$(-\Delta_y)^{m/2}$ before the output projection. Derivatives
on the cutoffs cost constants, those on an input cost at most
$C_m 2^{ml}$ by Bernstein. The inverse annular multiplier
costs $C_m2^{-mj}$ by its rescaled integrable kernel. In the
first row the sum over cells precedes the norm of the input by
bounded overlap of all the differentiated cutoffs. In the second
row a constant $p_i$ can be included as a separate input with
$l=0$ and size $|p_i|$ or $h^{1/2}|p_i|$ on a time interval
of length $h$ for the two respective choices. The cutoff is
applied before any global spatial norm of that constant.

Both signs of spatial frequency and all returns to low output
are included. No wave sign or matching time grid is required
for these operations. The two kernels are summable in $j-l$,
even multiplied by $w_{k+j}/w_{k+l}\le\sqrt{1+|j-l|}$.
One may start with finite lists and pass by tails in the
indicated sequence spaces.

## Trace extensions

Take $p_i=W(i)$, $\eta=1$ near $\overline B_4$, supported in $B_8$.
Write
$$
 H_i(y)=H(i+y)-H(i)-p_{i,\mathrm{sp}}\cdot y,\qquad
 E_i=(\eta(y)(W_{\rm t}(i+y)-p_{i,0}),\,\partial_y(\eta H_i)).
$$
For any $b>3/2$, use (R1) at exponent $b$ with a larger
cutoff equal to one on $\overline B_8$, then Sobolev embedding.
This controls $(\sup_{B_8(i)}|W|)_i$ in $\ell^2$ by
$C_b\|W\|_{H^b}$, including $(|p_i|)_i$.
Integration along the segment from zero bounds
$\|H_i\|_{L^2(B_8)}$ by the same local supremum times a constant.
For $n=\lceil a\rceil$ the product rule gives
$$
 \|H_i\partial_y\eta\|_{H^a}
 \lesssim_a \|H_i\|_{L^2(B_8)}
    +\sum_{|\alpha|\le n-1}\|\partial_y^\alpha
                    (W_{\mathrm{sp}}(i+\cdot)-p_{i,\mathrm{sp}})\|_{L^2(B_8)} .
$$
Here $n-1\le a$, so these terms square-sum by bounded overlap.
Use (R1) on $\eta W$ and ordinary cutoff bounds on $\eta p_i$.
Together these give
$$
 \sum_i\big(|p_i|^2+\|E_i\|_{H^a}^2\big)
 \lesssim_a\|W\|_{H^a}^2
 \lesssim_a R^{-3}\|G\|_2^2+R^{2a-3}\|G\|_{\dot H^a}^2.           \tag{R2}
$$
All maps here are linear on compatible initial states. The
same estimate holds on differences. No height constant or
height $L^2$ norm is on the right.

**Smallness.** The same centered estimates as
[L10-02 (4)–(5)](L10-02-local.md) hold for the larger fixed
cutoffs. Indeed put $d_l=2^{rl}\|P_l G\|_2$. For $l<k$ the
centered block after cutoff costs
$C R^\rho 2^{-(1-\rho)(k-l)}d_l$ in $H^2$ by Bernstein and
the mean value formula. For $l\ge k$ only the subtracted
constant needs this estimate, now with $2^{-\rho(l-k)}$.
The remaining high block in the scaled variables costs
$R^\rho 2^{-r(l-k)}d_l$ in $L^2$. Apply the single-cutoff
bound of (R1) at $l-k$ including the ball, since the rescaled
Fourier support is bounded by $2^{l-k+1}$. At equality
$w_{l-k}\le w_l$. The $H^2$ terms also control $Z$ since
$2-r>0$. For $H_i\partial_y\eta$ use the centered gradient
on a larger cutoff in $L^\infty$ and $H^1$, with the same
segment integral for $H_i$. This proves
$$
 \sup_i A_r(E_i)\lesssim R^\rho A_r(G).                           \tag{R3}
$$
The constants in (R3) do not involve $a$ above $r$.

## Graphs and orientation

Choose an enlarged bounded data set, for example $M+1$ and
$3q_0/4$, with an admissible compact plane family by Sobolev
embedding. Use the uniform physical smallness threshold from
[L10-04 (1)–(3)](L10-04-result.md), decreased first for the
comparison below, including room for one restart. Take $R$
dyadic sufficiently small that the right side of (R3) is
strictly below this threshold for the enlarged set. Such a
fixed $R$ and hence $T_{\rm life}=R/2$ depend only on
$M,q_0,r$ and fixed conventions. All smaller radii work.

Use $\sigma=\tau/R$, $y=(z-Ri)/R$ in cell $i$. For the
perturbation $f_i$ in these unit physical variables take
$f_i(0)=\eta H_i$, $\partial_\sigma f_i(0)=E_{i,\rm t}$
and put $V_i=d_{\sigma,y}f_i$. The L10 normalized variables are
$(t,x)=(n_{p_i}\sigma,D_{p_i}(y+\beta_{p_i}\sigma))$.
With $p=p_i$ the initial normalized slope is
$$
 v_i=\big(n_p^{-1}(E_{i,\rm t}-\beta_p\cdot E_{i,\rm sp}),
                          D_p^{-T}E_{i,\rm sp}\big)\circ D_p^{-1},
 \qquad V_i=C_p^T q_i\circ C_p .
$$
Here $0<c\le n_p\le1$, $dt=n_p\,d\sigma$ and
$dx=(\det D_p)\,dy$ on each slice. The time shear is a
translation for spatial norms. The singular values of $D_p$
and its inverse give bounded overlap of the frequency indices
in both directions, including the balls. The physical graph is
$$
 \phi^{(i)}(\tau,z)=\phi_0(Ri)+R\big(p_{i,0}\sigma+
                              p_{i,\mathrm{sp}}\cdot y+f_i(\sigma,y)\big).
$$
Its full physical slope is $p_i+V_i$ and $Q\ge3Q_{p_i}/4$.
For the original data this gives $Q\ge3q_0/4$, and for the
enlarged set $Q\ge9q_0/16$. The common factor in a weak
divergence test after rescaling is $R^4R^{-1}$. The L10
physical chart already includes the original flux. There is
no change of foliation.

The actual initial height and velocity match on $B_{4R}(Ri)$.
At a point in two balls of radii $4R-|\tau|$ a ball about
that point of radius strictly larger than $|\tau|$ fits in
the initial intersection. Apply L10 physical cone agreement
on this ball, or (F13) to the two rescaled graphs in common
unit physical coordinates translated to one origin. The
initial height difference vanishes as well as its gradient,
so equality holds for the heights on an open neighborhood,
in either time direction. These balls contain the supports
of the partition and cover the slab. Weak divergence and the
gradient relation are local, including through $\tau=0$.
The same comparison gives independence of exterior cutoffs
and radii on the common interval.

## Synthesis in the strict norms

By (R2) and L10,
$\sum_i\|V_i\|_{X_a(J/R)}^2\lesssim_a\|W\|_{H^a}^2$.
Multiplication by a unit cutoff and dilation back to physical
space cost $C_a R^{3/2-a}$ on each $H^a$ norm. Together with
the cutoff plane term this proves (L11.1). To prove (L11.3)
let $\widetilde P(\sigma,y)=P(R\sigma,Ry)$.
The identity $\widetilde P=\mathcal S((p_i+V_i)_i)$ holds
because the heights already agree. The second row of (R1) in
$\ell^2_j$ yields
$\|\widetilde P\|_{X_a(J/R)}\lesssim_a\|W\|_{H^a}$. For
$j>k$ the physical block is exactly the rescaled unit block
$j-k$, with norm factor $R^{3/2}$. For $0\le j\le k$ use
$C R^{3/2}\sup\|\widetilde P\|_2$, then
$\sum_{j\le k}2^{2aj}\lesssim_a R^{-2a}$. Hence
$$
 \|P\|_{X_a(J)}
 \lesssim_a R^{3/2-a}\|W\|_{H^a}
 \lesssim_a \|G\|_{\dot H^a}+R^{-a}\|G\|_2 .                     \tag{R4}
$$
This uses the block suprema on each cell. The single bound
$\sup_J\|P(\tau)\|_{H^a}$ would be insufficient. For example,
take $N$ smooth disjoint time bumps of maximum one, each times
a different separated spatial annulus of $H^a$ size one.
The time supremum of $H^a$ is bounded but $X_a\gtrsim\sqrt N$.
This tests norms of paths only.

## Weighted equality on all of space

Here $a=r=5/3$. I retain the shifted weight and **sum the
cells inside the frequency norm**. Put
$$
 \mathcal E_k=\left\|\left(w_{k+j}2^{rj}
            \Big(\sum_i\|P_j E_i\|_2^2\Big)^{1/2}\right)_j\right\|_6,
 \qquad D_k=\|(w_{k+j}2^{rj}\|P_j W\|_2)_j\|_6 .
$$
Then
$$
 \mathcal E_k+w_k\|(|p_i|)_i\|_2
 \lesssim D_k
 \lesssim w_k R^{-3/2}\|G\|_2+R^\rho Z(G).                        \tag{R5}
$$
For the first inequality use (R1) with the shifted ratio on
$\eta W$. Fix $3/2<b<r$. The sample bound and the $H^2$
product estimate for $H_i\partial_y\eta$ cost
$C\|W\|_{H^b}$ in the cell square sum. The latter uses only
one derivative of $W$ and the local suprema. Their shifted
weighted cost is at most $C w_k\|W\|_{H^b}$ because
$w_{k+j}\le w_k w_j$ and $2-r>0$. This is $\lesssim D_k$
by Hölder using $2^{-(r-b)j}\in\ell^3$.
The second inequality in (R5) follows by shifting $j\ge1$
to the original $j+k$ and using the raw $L^2$ bound on the
unit ball. The same bounds hold on differences.

For each cell [L10-01 (F2)](L10-01-flow.md) passes to the
rough solution block by block by its smooth completion.
Inserting both chart maps broadens its geometric kernel by
a bounded number of indices, uniformly in $i$. Thus for
some $c>0$, for every $j\ge0$,
$$
 2^{rj}\sup_{J/R}\|P_j V_i\|_2
 \lesssim\sum_{l\ge0}2^{-c|j-l|}2^{rl}\|P_l E_i\|_2 .            \tag{R6}
$$
Use the triangle inequality in $\ell^2_i$, multiply by
$w_{k+j}$, and apply Young in $\ell^6_j$. Apply (R1) with
the same weight ratio to synthesize $\widetilde P$, adding
the plane term from (R5). For physical $j>k$ the shifted
weight becomes $w_j$. The physical $j\le k$ cost
$C w_k R^{-\rho}\sup\|\widetilde P\|_2$, which is bounded by
$C R^{-\rho} D_k$. Indeed the shifted $\ell^6$
bound on the weighted $2^{rj}$ output blocks controls $w_k\sup
\|\widetilde P\|_2$ by summing $2^{-rj}$ against $\ell^6$.
Consequently
$$
 Z_J(P)\lesssim R^{-\rho}D_k
       \lesssim Z(G)+w_k R^{-r}\|G\|_2 .                          \tag{R7}
$$
For this step one must use the shifted bound on the
**output**. An unweighted $H^r$ bound alone with an extra
factor $w_k$ would give a weaker high-frequency price.

## Spacetime mass and continuity

For any closed $K\subset J$ of positive length put $h=|K|/R\le1$,
$e_i=\|E_i\|_{H^r}$, and $Z_i=Z(E_i)$ only at equality.
Use $\mathcal I(U,K)=\sum_{j\ge0}2^j\|P_j U\|_{L^2_K L^\infty}^2$.
By (R1) with $b=1/2$ and [L10-01 (F8)–(F10)](L10-01-flow.md),
$$
 \mathcal I(P,K)
 \lesssim h\sum_i|p_i|^2+h^\vartheta\sum_i e_i^2+
                   \mathbf1_{\{r=5/3\}}h\sum_i Z_i^6 .            \tag{R8}
$$
In unit physical coordinates the time lengths in the L10
normalized chart are $n_{p_i}h$, and the integrals use
$d\sigma=dt/n_{p_i}$. Crossing zero costs a bounded factor
by splitting. In physical coordinates $d\tau=R\,d\sigma$
cancels $2^k$ in the high blocks. For $j\le k$ the total cost
is at most $C R\sum_{j\le k}2^j\|\widetilde P\|_{L^2_{K/R}
L^\infty}^2$. Cauchy–Schwarz against $(2^{-l/2})_l$ bounds
this by the unit mass including its ball. At equality,
$$
 \sum_i Z_i^6
 =\sum_l\sum_i(w_l2^{rl}\|P_l E_i\|_2)^6
 \le\sum_l\left(\sum_i(w_l2^{rl}\|P_l E_i\|_2)^2\right)^3
 \le \mathcal E_k^6 .
$$
Thus the mass payment uses sixth powers over cells. It never
requires the square sum of the $Z_i$.

For data converging in $H^s\times H^a$ and additionally in
slope $Z$ at equality, use the same radius on the enlarged
set. The linear maps in (R2) and (R5) converge in their
respective norms. Tails outside finite cell lists therefore
tend uniformly to zero in those norms. In (R5) this follows
first for each input by dominated convergence in the outer
$\ell^6$, then uniformly by norm convergence. The estimates
(R1), (R4), (R6) and (R8) apply to any such tail. For finitely
many cells use [L10-01 (F14)](L10-01-flow.md) for the
perturbations as the planes move and retain the cutoff affine
differences separately. High tails follow from (F2)–(F3) and
(F9) with chart overlap, or the joint continuity in L10-04.
This proves continuity in $X_a$, in $Z_J$ at equality and in
$\sup_K |K|^{-\vartheta/2}\mathcal I(\cdot,K)^{1/2}$. On a
uniformly $Z$-bounded set, convergence in unweighted data alone
still gives $X_{5/3}$ convergence. Use (R2), (F14) and the
unweighted part of (F3). A resulting unweighted limit of data
has finite $Z$ by Fatou on the blocks. This argument gives no
uniform weighted tail in (F9) for that weaker convergence.

Finite cells are continuous in time and the discarded tail
is small in $C_J H^a$ by (R1). Integrate
$\phi=\phi_0+\int_0^\tau P_{\rm t}(v)\,dv$ and use
$2^j\|P_j\phi\|_2\lesssim\|P_jP_{\rm sp}\|_2$ for $j\ge1$.
The ball costs at most $\|P_0\phi_0\|_2+
T_{\rm life}\sup_J\|P_0 P_{\rm t}\|_2$. The same argument on
differences gives continuous dependence in
$C_J H^s\cap C_J^1 H^a$ and $X_s$ for the height. Uniform
block tails also give $C_J Z$ for the weighted slope.

## Comparing slopes at a moving boundary

For two constructed graphs with the same data bounds, let
$W_{10}=\phi^1-\phi^0$. Take any $\tau_0,\tau\in J$,
$d=|\tau-\tau_0|<L$ and concentric physical balls $B_L,B_{L-d}$.
Then
$$
\begin{aligned}
 \|d_X W_{10}(\tau)\|_{L^2(B_{L-d})}
 &\lesssim\|d_X W_{10}(\tau_0)\|_{L^2(B_L)},\\
 \|W_{10}(\tau)-W_{10}(\tau_0)\|_{L^2(B_{L-d})}
 &\lesssim d\,\|d_X W_{10}(\tau_0)\|_{L^2(B_L)} .
\end{aligned}                                                     \tag{R9}
$$
The constants are independent of $L$, center, duration and
direction. Exhaustion gives global slope comparison. In
particular comparison to zero controls $\sup_J\|P\|_2$ by
$\|G\|_2$ since $q_0\le1$ by decay at infinity.

Here is a derivation using **two** auxiliary data sets on one
plane. This checks the one-increment version in
[the parent comparison](../../tex/patching.tex), eq:intersection.
Work in unit physical variables centered at $Ri$. Write
$B,B'$ for the rescaled observation balls, with radii differing
by $e=d/R\le1$. We need the output on $B'\cap B_2$.
If it is nonempty, $\Omega=B\cap B_{13/4}$ has positive volume.
The actual slopes agree with their cell representations at
the starting face on $B_{13/4}$ since $4-|\tau_0|/R\ge7/2$.
Denote the two cell slopes by $p^b+V^b$, $b=0,1$.
Choose $\delta>0$ small, then make the threshold in (R3)
small enough that $\sup|V^b|\le\delta/4$ and
$\sup A_r(V^b)$ is below the restart allowance.
If $|p^1-p^0|\ge\delta$ the full difference has size between
$|p^1-p^0|/2$ and $3|p^1-p^0|/2$ everywhere. Use
$B'\cap B_2\subset\Omega$ to compare the two slice norms.

For closer planes subtract the common plane $p^0$ at the
starting face. Call the resulting unit heights and velocities
$h_b,w_b^*$, so
$(w_b^*,\partial_y h_b)=p^b-p^0+V^b(\tau_0/R)$. Let
$\zeta\in C_c^\infty(B_{13/4})$ equal one near $\overline B_3$.
Launch both graphs on $p^0$ with perturbation data
$$
 \big(\zeta(h_b-\langle h_b\rangle_\Omega),\ \zeta w_b^*\big).
$$
Their perturbation slopes have $A_r$ bounded by
$C_\zeta(\delta+\sup A_r(V^b))$. In fact
$|h_b-\langle h_b\rangle_\Omega|\le(13/2)
\|\partial_y h_b\|_{L^\infty(B_{13/4})}$ there, and the
derivative-cutoff term costs the same bound in $H^2$
using $\partial_y h_b$ in $H^1$. The other terms use the
fixed cutoff bound from (R1). Thus both launches are
admissible by choosing $\delta$ before (R3), independent
of the geometry of $\Omega$.

For $H_{10}=h_1-h_0$ the variance identity and integration
on segments give
$$
 \|H_{10}-\langle H_{10}\rangle_\Omega\|_{L^2(\Omega)}^2
 \le (\operatorname{diam}\Omega)^2
   \int_0^{1/2}(1-\theta)^{-3}\,d\theta\,
   \|\partial_y H_{10}\|_{L^2(\Omega)}^2 .
$$
Indeed divide the integrated squared differences by
$2|\Omega|$, use Jensen along each chord and exchange endpoints
on its second half. On the first half use the chord point as
the first variable, with Jacobian $(1-\theta)^3$. Convexity
keeps it in $\Omega$ and the second variable contributes
$|\Omega|$. Hence the starting slope difference of the
auxiliary graphs on **all of $B$** costs at most a fixed
multiple of the actual starting slope difference on $\Omega$,
even on thin intersections. Apply L10-01 (F13) to the
auxiliary pair on $B$. By cone agreement each auxiliary
slope agrees with its original slope on $B_{3-e}$ at the
target, containing $B_2$. The constants in the heights do
not affect this slope identification. This proves the
desired comparison on $B'\cap B_2$ with input only on
$\Omega$. Restore $R^{3/2}$ on both norms, square and sum
using the output cover and bounded overlap at the input.
Integration on the fixed final ball gives the second line
of (R9).

A covering by interior smaller balls alone fails as a
quantitative argument. For $0<d<L$, any family of balls
of radii strictly between $d$ and $L$, contained in $B_L$
with bounded overlap, is finite by volume. Their shrinkages
can touch the boundary sphere of $B_{L-d}$ in only finitely
many points. They miss an open portion near another boundary
point. L10's union argument propagates equality without
a quantitative summation. The intersection estimate above
supplies the missing quantitative step.

## Uniqueness and restart

The L10-02 class on compact subcylinders up to included faces
requires a locally uniform positive timelike margin and
$\operatorname{ess\,sup}_\tau A_r(\zeta P(\tau))<\infty$
for every interior smooth spatial cutoff $\zeta$. At equality
$Z$ is part of $A_r$. Within this class L10-02 (2)–(3)
gives a continuous representative from the Lipschitz local
$L^2$ pair $(P_{\rm t}/\sqrt Q,P_{\rm sp})$ by inversion
and interpolation at an exponent strictly between $3/2$
and $r$. The traces refer to that representative. Agreement
of both initial traces propagates through every physical
unit speed cone in the common domain by (1), (7)–(8) and
coverage there. It includes uniqueness against continuous
local $H^{s-1}$ timelike competitors in the strict case.
No global mass assumption or quantitative comparison on
large balls for arbitrary local competitors is used.
For two strict solutions with different admissible lower
orders use the smaller common order.

Starting at any interior face the data again have the stated
regularity, using (R7) at equality. Uniqueness identifies
all restarts on overlaps. Higher $a$ persists on the common
interval by (R2) and (R4) applied at that order with the same
lower exponent in the L10 estimate. Indeed one can multiply
(F2) at order $r$ by $2^{(a-r)j}$, choosing $m>a$. This
gives kernel exponents $a,m-a$ and weight $2^{al}$ on the
input. Finite restarts give persistence and continuity
on compact time intervals of existence. At a finite maximal
endpoint, even a sequence approaching that endpoint with
bounded $A_r(P)$ and uniformly positive margin would give a
common restart length across it. A high norm limit or bound
on the initial height ball along that sequence is unnecessary.
The argument at equality retains a uniform upper bound for $Z$.

## Adversarial tests and the first unsupported inference

* **Low frequencies and centers.** Take zero height and a
  smooth compact velocity equal to a fixed $0<c<1/2$ on
  $B_1$, of magnitude at most $c$ everywhere. At zero time
  $\gtrsim R^{-3}$ cells have $p_i=(c,0,0,0)$ and $\chi_i$
  wholly inside this ball. Each costs
  $c^2 R^{3-2a}\|\chi\|_{\dot H^a}^2$ in the squared
  homogeneous norm. This forces the low price in (L11.1)
  and the sampling price in (L11.2). It gives no lower bound
  of that size for (L11.3), where cutoff derivatives can
  cancel. With zero velocity, $\phi_0=L^{-1}\eta(z/L)$ for
  a nonzero smooth compact profile and $L\to\infty$ has
  $Q\ge1$, $\|\partial_z\phi_0\|_{H^r}=O(L^{-1/2})$ but
  $\|\phi_0\|_2\simeq L^{1/2}$. A slope estimate cannot
  replace the height ball.
* **High input.** In the strict case take $G=(v_j,0)$ with
  $v_j=\epsilon 2^{-\rho j}g(2^j z)$ and real annular
  Schwartz $g\ne0$. The lower norm is comparable to
  $\epsilon$, while $H^a$ costs $\epsilon 2^{(a-r)j}$.
  The data are uniformly timelike for small $\epsilon$.
  The radius from (R3) can stay fixed even when $a>r$.
  At equality change $\epsilon$ to $\epsilon/w_j$. The
  unweighted norm tends to zero and $Z$ stays comparable
  to $\epsilon$ already at the initial face. Thus uniform
  $Z$ bounds and unweighted convergence cannot imply $Z_J$
  convergence. With $\epsilon/(1+j)^{1/4}$ the weighted
  norms diverge.
* **Spatial dispersion at equality.** Even point samples
  all zero do not justify the exchanged order of summation
  $\ell^2_i\ell^6_j$. Fix dyadic $R=2^{-k}$, let
  $j_n=J_0+n^2$ with $J_0\gg k$, $b_n=n^{-1/3}$ and
  $z_n=R(i_n+(1/2,0,0))$ with pairwise distances $>20R$.
  Take zero height and real velocity
  $$
    \epsilon\sum_{n\ge1}\frac{b_n}{w_{j_n}}2^{-j_n/6}
                  g(2^{j_n}(z-z_n)),
       \qquad 0\ne g\in C_c^\infty(B_{1/8}).
  $$
  Supports are disjoint, miss the lattice and give $Q\ge1/2$
  for small $\epsilon$. The $n$-th term costs at most
  $C_m\epsilon K_{r,m}(j-j_n)b_n/w_{j_n}$ in its output
  $2^{rj}L^2$ block by the derivative and raw bounds in
  (R1). Since $(b_n/w_{j_n})\in\ell^2$ and $(b_n)\in\ell^6$,
  both global data norms are finite by Young. Cell $i_n$
  contains the full packet and no other one. Its block
  $j_n-k$ costs at least $c_g\epsilon R^{1/6}b_n$ after
  weighting, since $w_{j_n-k}/w_{j_n}$ stays bounded below
  and the annular multiplier acts nontrivially on $g$.
  Thus $\sum_i Z_i^2=\infty$ while (R5) and (R8) apply.
  Finite truncations disprove any uniform version on smooth
  traces.
* **Shift and speed.** On $p=(1,3/4,0,0)$ the chart has
  $Q_p=9/16$, $n_p=3/5$, $\beta_p=(12/25,0,0)$. Even a
  purely spatial initial perturbation contributes to the
  normalized velocity when $\beta_p\cdot E_{\rm sp}\ne0$.
  To test physical speed take instead
  $\phi=c(\tau+z_1)+\epsilon f(\tau+z_1)$, $c\ne0$ small.
  This is an exact graph with $Q=1$ because the common
  covector is null, and its divergence vanishes. Fix
  $L>0$, $M>0$, $q_0=1/2$ and a smooth compact cutoff
  equal to one on $B_{L+2}$. Given $0\le v<1$, take
  $0<d<\min(1,L,T_{\rm life})$ and nonconstant
  $f\in C_c^\infty((L,L+(1-v)d))$. Cut off both initial
  traces, comparing with the analogous data with $\epsilon=0$.
  Choose $c$ and then $\epsilon\ne0$ small enough for the
  fixed data bounds. By L10 cone agreement each solution
  matches its exact wave at time $d$ on $B_{L+2-d}$. Their
  initial slopes agree on $B_L$ while their final slopes
  differ on part of $B_{L-vd}$. This rules out replacing
  speed one by a universal smaller speed.

The first unsupported weighted shortcut is the passage
from (R5) to $\sum_i Z_i^2\lesssim D_k^2$. The packets
above contradict it. The checkable repair is (R6) before
the cell square sum and (R8) with $\sum_i Z_i^6$.
For the unweighted endpoint, (R3) with only $H^{5/3}$
on the right cannot make all weighted extensions small at
a fixed radius. The single escaping annulus at the origin
retains weighted size $\gtrsim R^{1/6}(1+j)^{1/4}$ there,
since the smooth cutoff discards a Schwartz tail and the
subtracted constant times the cutoff has rapidly decreasing
high blocks. One would need an unweighted small-plane theory,
including a substitute for L10-01 (F8)–(F10) in the mass
argument. No ill-posedness conclusion follows.

## Review of both derivations

**[Point samples](L11-01-patching.md).** Equations (2)–(4)
agree with (R1)–(R2). In (5) the low Fourier restriction
uses $\int_{|\xi|\le1}|\xi|^{2l-2r}d\xi<\infty$ for
$l=1,2$, since $r<5/2$. The centered term of order zero
uses the first derivative on a bounded ball. This supports
the homogeneous improvement in (5). The lifetime in (6)–(7)
allows a single restart after choosing the comparison radius.
The stated $q_0/2$ margin follows from $9q_0/16$ for the
enlarged data.

The kernel in (8) has shift $l-j-k_R$ for output $l$.
The factor $R^{1/v+3/w-\alpha}$ is exact. For derivatives
the partition terms cancel on the common graph. The L10
physical derivative on a unit cell costs $C\|E_i\|_{H^r}$
in $X_\gamma$, including the time shear by the chain rule.
Thus (R1) and the physical dilation give
$$
 \|\partial_X P\|_{X_\gamma(J)}^2
 \lesssim R^{-2}R^{3-2\gamma}\sum_i\|E_i\|_{H^r}^2
 \lesssim \|G\|_{\dot H^r}^2+R^{-2r}\|G\|_2^2 .
$$
The same finite-list argument as for (R4) gives continuity
using L10-01 (F7), (F14) and the solved system. This also
works at weighted equality with the weighted hypotheses.
For (10), $2r-3=\vartheta$ cancels the power of $R$ in
$h^\vartheta$. The static height in the draft gives
$|\partial_z\phi|\sim\lambda^{3/2-r}$ at the relevant
scale, verifying the mass obstruction $|K|\lambda^{4-2r}$
to a deduction from $X_r$ alone.

**[Mean planes](L11-02-comparison.md).** In (1)–(2) the
linear part of the centered height has zero mean on $B_6$.
The mean slope is within $C R^\rho A_r(G)$ of the point
sample, so the plane margin follows from continuity of $Q$
on the bounded set, without convexity of the timelike region.
In (3)–(5) the frequency decomposition before averaging
is valid because the height, velocity, averages and affine
subtractions are linear, and the slope of each height block
is exactly its spatial gradient block. The convex Poincaré
estimate pays for that block even at frequency zero.
The resulting kernel is (R1). The compact chart overlap
before the mixed sum in (6) is necessary and suffices by
(R6). In (7)–(8) the additional $\sqrt{1+k}$ is allowed
by the ratio of the weights. Formula (R7) above removes it
from the high input term by retaining the shifted weight
throughout. The sixth-power sum in (9) and the two distinct
continuity assertions follow from (R5)–(R8).

**Both boundary proofs.** In L11-01 (11)–(13) and L11-02
(10) the one auxiliary perturbation is small on the entire
space. Its $L^2$ cost on the observation ball uses only
$\Omega=B\cap B_3$. The variance calculation above applies
with diameter at most six. On the restart ball the initial
height differs by a constant, so its slope comparison is
valid. The output radius $5/2-d/R$ in physical elapsed time
$d$ is at least $3/2$, sufficient for the $B_1$ cover.
At every interior face $B_3$ is within the original patch's
agreement region. The scale choices are uniform for either
order of time and for arbitrarily small intersections.
These checks support the continuation assertions under the
specified lower norms. I found no unsupported inference in
the claimed strict or weighted implications from the reviewed
inputs. The failures above concern stronger implications.

## Reviewed versions

No external rough-evolution theorem is used. Version strings
are SHA-256 prefixes.

| File | Locator | Version |
|---|---|---|
| [Card](L11.md) | (L11.1)–(L11.3), tests | 0E53A9B2EAD2 |
| [Conventions](../notes/notation.md) | Chart and blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Physical graph and slice signs | CC6E497A2751 |
| [Smooth comparison](L9-02-comparison.md) | (3), (7)–(8), physical balls | 1EE5B2996E5D |
| [Flow](L10-01-flow.md) | (F1)–(F4), (F7)–(F10), (F13)–(F14) | 03AA9362976A |
| [Local comparison](L10-02-local.md) | (1)–(8), coverage | A57325F849BB |
| [Previous review](L10-03-audit.md) | (R1), (R6)–(R9), speed and escape | 19CF8F691D66 |
| [Rough theorem](L10-04-result.md) | (1)–(5), local class | C771BAF60631 |
| [Parent comparison](../../tex/patching.tex) | eq:cell, eq:localsmall, eq:cellgraph, eq:intersection, eq:reconstruct, eq:synthesis | FDC328CD04DE |
| [Point samples](L11-01-patching.md) | (1)–(13), restart, tests | D675474C02A5 |
| [Mean planes](L11-02-comparison.md) | (1)–(10), persistence | 8E6D82704A7C |
