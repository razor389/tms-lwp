# L11-04 · Direct local well-posedness on the physical slices

24 December 2026 · [Card](L11.md) · [Point samples](L11-01-patching.md)
· [Mean planes](L11-02-comparison.md) · [Fresh review](L11-03-audit.md)

## Verdict

(L11.1)–(L11.3) hold. From the reviewed L-series inputs this
completes the construction for general uniformly timelike data
at every $s>8/3$. There is a separate weighted theorem at equality.
The unrestricted endpoint remains open. The result here is an
internal proof with a local audit of this step. The next card
checks the composition of the earlier estimates.

Let $X=(\tau,z)\in\mathbb R^{1+3}$, $m=\operatorname{diag}(-1,1,1,1)$,
$P=d_X\phi$, $\mathbf g=m+P\otimes P$,
$Q(P)=1+m^{-1}(P,P)$. For real data
$(\phi_0,\phi_1)\in H^s\times H^{s-1}(\mathbb R^3)$ set
$$
 \begin{gathered}
 a=s-1,\quad r=1+\gamma=\min(a,7/4),\quad
 \rho=r-3/2,\quad \vartheta=2\rho,\\
 G=(\phi_1,\partial_z\phi_0),\qquad
 Q(G)\ge q_0>0,\qquad \|G\|_{H^r}\le M.
 \end{gathered}
$$
For $s>8/3$ there is $R_*=R_*(M,q_0,r)>0$ such that for
every dyadic $R\le R_*$ the problem
$$
 \partial_\alpha(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0,\qquad
 (\phi,\partial_\tau\phi)|_{\tau=0}=(\phi_0,\phi_1)
$$
has a unique timelike distributional solution in the class
below on $J=[-R/2,R/2]$. One can take $R_*$ dyadic.
The flow depends continuously on the data. In particular
$$
 Q(P)\ge q_0/2,\qquad
 \phi\in C(J,H^s)\cap C^1(J,H^{s-1}).                             \tag{1}
$$
Use positive component norms with $d\tau,dz$ and the
[spatial blocks](../notes/notation.md) including $j=0$. Put
$D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$. Then
$$
 \begin{aligned}
 \|P\|_{X_a(J)}&\lesssim_a D_a,\qquad
 \|\phi\|_{X_s(J)}\lesssim_s\|P_0\phi_0\|_2+D_a,\\
 \|\partial_XP\|_{X_\gamma(J)}&\lesssim D_r,\\
 \mathcal I(P,K)=\sum_{j\ge0}2^j\|P_j P\|_{L^2_K L^\infty_z}^2
       &\lesssim |K|^\vartheta D_r^2
             \quad (K\subset J\text{ a closed interval}).
 \end{aligned}                                                     \tag{2}
$$
The norms $X_b$ use the supremum **inside** the block sum.
Continuity holds in (1)–(2), with mass norm
$\sup_{|K|>0}|K|^{-\vartheta/2}\mathcal I(\cdot,K)^{1/2}$.
Constants allow $M,q_0,r$, the strict gap, fixed profiles
and the indicated orders. They are uniform for $R\le R_*$.
Neither high norms nor the location of the data tails enter
the lifetime.

For two such solutions, $W=\phi^1-\phi^0$, $\tau,\sigma\in J$,
$d=|\tau-\sigma|<L$, on arbitrary concentric physical balls,
$$
 \begin{aligned}
 \|d_X W(\tau)\|_{L^2(B_{L-d})}
   &\lesssim \|d_X W(\sigma)\|_{L^2(B_L)},\\
 \|W(\tau)-W(\sigma)\|_{L^2(B_{L-d})}
   &\lesssim d\|d_X W(\sigma)\|_{L^2(B_L)} .
 \end{aligned}                                                     \tag{3}
$$
This also gives global $L^2$ slope stability by exhaustion.

**Uniqueness and continuation.** On compact subcylinders up
to included time faces assume a locally uniform positive
margin and locally essentially bounded $H^r$ slope in time,
using smooth interior spatial cutoffs. Take traces of the
continuous representative in [L10-04](L10-04-result.md).
Agreement of both traces propagates through the physical
unit speed cone in the common domain. This includes all
timelike competitors in (1). No mass hypothesis is imposed.
For these general local competitors the quantitative bound
is only asserted locally as in L10. Formula (3) with its
uniform constant for arbitrary balls is for the constructed
flows.

Higher Sobolev regularity persists on the same interval.
On compact intervals of existence iterate by finitely many
restarts using uniqueness, with continuity in the same
topologies. At a finite maximal endpoint no sequence of
times approaching it can have both bounded lower slope
norm and a common positive margin. Otherwise one restart
would cross it.

**Weighted equality.** For $s=8/3$ take $r=a=5/3$ and in
the hypotheses, topology, continuation and local uniqueness
class use $A_r(v)=\|v\|_{H^r}+Z(v)$ with
$$
 Z(v)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jv\|_2)_j\|_6 .
$$
Keep (1), (3) and the first two lines of (2). With
$R=2^{-k}$ the additional bounds are
$$
 \begin{aligned}
 Z_J(P)&\lesssim Z(G)+\sqrt{1+k}\,R^{-5/3}\|G\|_2,\\
 \mathcal I(P,K)&\lesssim |K|^{1/3}D_r^2+
       |K|\big(Z(G)+R^{-5/3}\|G\|_2\big)^6 .                     \tag{4}
 \end{aligned}
$$
Here $Z_J$ puts the time supremum inside each block.
Both output norms are continuous for these data. On a
uniformly $Z$-bounded family, ordinary Sobolev convergence
alone still gives convergence in (1) and in $X_{5/3}$ for
the slope. It need not give $Z_J$ convergence even at zero
time. We make no mass continuity claim in that weaker topology.

## Proof of the patching step

Use slope samples $p_i=G(Ri)$ on $\mathbb Z^3$. Set
$y=z/R-i$, $u_{\rm ph}=\tau/R$, and subtract the affine
tangent height in the rescaled variables. Cut off its
remainder and the velocity difference by the same profile,
one on $B_4$, supported in $B_8$. Write $E_i$ for the
resulting compatible perturbation slopes. By
[L11-01 (3)–(5)](L11-01-patching.md) and
[L11-03 (R1)–(R3)](L11-03-audit.md),
$$
 \begin{aligned}
 \sup_i A_r(E_i)&\lesssim R^\rho A_r(G),\\
 \sum_i(|p_i|^2+\|E_i\|_{H^a}^2)&\lesssim_a R^{2a-3}D_a^2.
 \end{aligned}                                                     \tag{5}
$$
Use $A_r=H^r$ in the strict case. To see the second estimate,
localize $G(R\cdot)$ at unit scale. From input $l$ to output
$j$ the cost in $\ell^2_i L^2$ is bounded by
$C_m\min(1,2^{m(l-j)})$ by bounded overlap and $m>a$ even
derivatives. Young after weighting gives the $H^a$ estimate
and local embedding controls the samples. Integrate the
residual gradient on segments for the undifferentiated
height and use at most $\lceil a\rceil-1$ slope derivatives
on the remaining height term with a differentiated cutoff.
The centered estimate for the first line uses both the
low mean value gain and the rescaled high tail in L10-02
(4)–(5). An independent proof with averaged slopes and
a convex Poincaré bound gives (5) in
[L11-02 (1)–(5)](L11-02-comparison.md). Both extension
maps are linear, so their estimates include differences.

Choose the radius for $M+1,3q_0/4$ and a common compact
plane family, leaving strict room in L10 for the comparison
below. Apply L10 to the perturbation in the plane chart
$(n_p u_{\rm ph},D_p(y+\beta_p u_{\rm ph}))$ with $p=p_i$.
Use velocity $n_p^{-1}(E_{i,0}-\beta_p\cdot E_{i,\rm sp})$
at $D_p^{-1}x$ and restore the slope $p_i+V_i$ with
$V_i=C_{p_i}^T q_i\circ C_{p_i}$. Since $0<c\le n_p\le1$
the interval is common, and $Q\ge3Q_{p_i}/4\ge9q_0/16$
for these point planes. Restore the initial height constant
and scale by $R$. The local graphs agree as heights on
overlaps of balls of radius $4R-|\tau|$ by L10 on initial
intersection balls of radius greater than $|\tau|$.
The divergence test rescales by $R^3$. Locality now gives
the equation everywhere with both traces.

Use a partition supported on translates of $B_2$ at unit
scale. In $L^u_\tau L^v_z$ with $(u,v)=(\infty,2),(2,\infty)$
the synthesis cost from block $l$ to physical $j$ is
$$
 C_m R^{1/u+3/v}\min(1,2^{m(l+k-j)})                              \tag{6}
$$
on the cell square sum of the unit norms. Apply bounded
overlap and product differentiation before projection.
Use the first bound for the ball. Affine slopes enter at
$l=0$ with compact support after multiplication. The same
estimate bounds the square sum of the separate cut products.
After weighting at $0<b<m$ the two geometric tails give
$R^{1/u+3/v-b}$ by Young. For $(\infty,2)$ use $b=a$
and (5), including the case of each product separately.
This gives (L11.1), (L11.3). For derivatives the agreement
cancels partition derivatives, and one pays $R^{-1}$ at
$b=\gamma$. For mass take $(2,\infty)$ and $b=1/2$. The
scale factor is one. With $h=|K|/R$, L10 gives
$$
 \mathcal I(P,K)\lesssim h\sum_i|p_i|^2+
      h^\vartheta\sum_i\|E_i\|_{H^r}^2+
      \mathbf1_{\{r=5/3\}}h\sum_i Z(E_i)^6.                      \tag{7}
$$
In the strict case $h^\vartheta R^{2r-3}=|K|^\vartheta$.

For (4) apply the mixed bound in [L11-03 (R5)–(R8)](L11-03-audit.md).
Write $w_j=\sqrt{1+j}$. For $v_j=w_{k+j}$ or $w_j$ put
$$
 S_v(E)=\left\|\left(v_j 2^{rj}
                \Big(\sum_i\|P_j E_i\|_2^2\Big)^{1/2}\right)_j\right\|_6.
$$
The ratio $v_j/v_l\le\sqrt{1+|j-l|}$ preserves the two
geometric tails in unit variables. Setting $W_R=G(R\cdot)$
gives
$$
 S_v(E)+v_0\|(p_i)\|_2
 \lesssim\|(v_j2^{rj}\|P_jW_R\|_2)_j\|_6
 \lesssim v_0 R^{-3/2}\|G\|_2+R^{1/6} Z(G).
$$
For samples and the derivative of the height cutoff, the
cost $v_0\|W_R\|_{H^b}$ at $3/2<b<r$ fits the first bound
by Hölder. For the second, the unit annuli $j\ge1$ come
from $j+k$. Use the actual ball at zero. L10-01 (F2)
gives a uniform positive convolution in each cell, with
the finite overlaps from both chart maps. Thus $S_v^*(V)$
with each block supremum inside the cell sum is controlled
by $S_v(E)$ by Minkowski. Use $v_j=w_{k+j}$ for unit
synthesis. The physical high blocks recover $w_j$ after
dilation, and the low blocks $j\le k$ use the unit output
$L^2$ norm times $w_k R^{-1/6}$. This proves the first
line of (4). For (7) use $v_j=w_j$ and
$\sum_i Z(E_i)^6\le S_v(E)^6$, giving the second line.

The linear input bounds give uniformly small cell tails
along converging sequences, including by dominated convergence
in the outer sixth powers. All synthesis bounds apply to
every subset of cells. On finite lists use joint continuity
of the physical perturbations and planes by L10-01 (F14)
and its tail argument. Integrate the velocity from $\phi_0$
for the height ball, and invert the spatial gradient on
annuli only. This proves continuity. For higher orders
choose $m>a'$ in (F2) at the lower threshold and reweight
to any $a'\ge a$. The two exponents become $a',m-a'$.

For (3) work in a unit cell. Let $B$ be the rescaled
observation ball, $B^-$ its contraction by $d/R\le1$ and
$\Omega=B\cap B_3$. Compare on $B^-\cap B_1$.
For separated planes the full slope difference is
pointwise comparable to the plane separation at both
times by smallness. For nearby planes restart graph zero
at $\sigma$. Add to its data a second perturbation
$$
 (\eta(U-\fint_\Omega U),\ \eta v),\qquad
 \eta=1\ \text{on } B_{5/2},\quad\operatorname{supp}\eta\subset B_3
$$
with $U,v$ the two unit height and velocity differences at
that face. This gives a second launch on the same plane.
Small plane separation and perturbation bounds control
its $A_r$ size globally. For the $L^2$ cost on $B$, the
convex Poincaré inequality (4) in L11-02 uses only the
diameter of $\Omega$, even for thin intersections. Apply
L10-01 (F13) on $B$, and agreement with graph one up to
a height constant on $B_{5/2-d/R}$. Square and sum, using
the $B_1$ cover and $B_3$ overlap. Integrate the velocity
on the fixed final ball. The [audit (R9)](L11-03-audit.md)
also checks this with two auxiliary launches. The restart
argument uses the original physical foliation throughout.

## Failures and handoff

The audit shows that the power $R^{-a}$ cannot be dropped
from (L11.1) by testing a velocity constant on a ball.
It gives dispersed compatible traces with finite global
weighted norm but $\sum_i Z(E_i)^2=\infty$. This refutes
the exchanged norm argument. A single escaping annulus also
rules out weighted smallness from unweighted data alone.
None gives an ill-posedness example. The first open endpoint
input remains the unweighted mass estimate on a small graph.

There is no remaining local patching condition in the strict
theorem. The [next audit](L12.md) tests whether one set of
constants and solution classes works through the entire
strict argument, beginning with the absorption and restart
estimates, before preparing a manuscript.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L11.md) | (L11.1)–(L11.3) | 0E53A9B2EAD2 |
| [Point samples](L11-01-patching.md) | (1)–(13), restart | D675474C02A5 |
| [Mean planes](L11-02-comparison.md) | (1)–(10), persistence | 8E6D82704A7C |
| [Fresh review](L11-03-audit.md) | (R1)–(R9), tests and sharper weight | 0703A29D550A |
| [Charts](../notes/notation.md) | Slope and blocks | F19C3033D2F3 |
| [Completion](L10-01-flow.md) | (F2)–(F4), (F7)–(F14) | 03AA9362976A |
| [Local class](L10-02-local.md) | (1)–(8), coverage | A57325F849BB |
| [Rough theorem](L10-04-result.md) | (1)–(5) | C771BAF60631 |
