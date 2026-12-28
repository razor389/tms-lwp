# L12-05 · Composition of the strict Cauchy theorem

24 December 2026 · [Question](L12.md) · [Observation](L12-01-observation.md)
· [Energy and comparison](L12-02-energy.md) · [Completion](L12-03-completion.md)
· [Independent audit](L12-04-audit.md)

## Verdict

The reviewed strict estimates compose. In particular (L12.1)
and (L12.2) hold, and the argument gives [L11-04 (1)–(3)](L11-04-result.md)
with a stronger interval norm specified below. This is an
internal audit of the proof at the linked versions. The
review found no missing implication in that composition.
The single-interval scalar estimates suffice. Neither a joint
transition bound nor an unweighted endpoint estimate enters.

Let $m=\operatorname{diag}(-1,1,1,1)$, $X=(\tau,z)$,
$P=d_X\phi$, $\mathbf g=m+P\otimes P$, $Q(P)=1+m^{-1}(P,P)$.
Consider
$$
 \partial_\alpha(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0,\qquad
 (\phi,\partial_\tau\phi)|_0=(\phi_0,\phi_1).
$$
For $s>8/3$, real data in $H^s\times H^{s-1}(\mathbb R^3)$, put
$$
 a=s-1,\quad r=1+\gamma=\min(a,7/4),\quad
 \rho=r-3/2,\quad \vartheta=2\rho,\quad \Delta=\gamma-2/3,\quad
 G=(\phi_1,\partial_z\phi_0).
$$
Assume $Q(G)\ge q_0>0$ and $\|G\|_{H^r}\le M$.
There is a dyadic $R_*=R_*(M,q_0,r)>0$ such that on
$J_R=[-R/2,R/2]$, for every dyadic $0<R\le R_*$, there
is a unique timelike distributional solution in the class
below, $Q(P)\ge q_0/2$ and
$\phi\in C(J_R,H^s)\cap C^1(J_R,H^{s-1})$.

Use positive component norms with $d\tau,dz$,
$\mu_j=2^j$, $j\ge0$, with the true ball at zero.
Write $X_b$ for the $\ell^2_j$ norm of
$\mu_j^b\|P_j\cdot\|_{L^\infty_{J_R}L^2_z}$ and
$D_b^R=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$. Then
$$
 \begin{aligned}
 \|P\|_{X_a}&\lesssim_a D_a^R,\qquad
 \|\phi\|_{X_s}\lesssim_s\|P_0\phi_0\|_2+D_a^R,\\
 \|\partial_XP\|_{X_\gamma}
 +\left(\sum_{j\ge0}\mu_j\sup_{K\subseteq J_R}
      |K|^{-\vartheta}\|P_jP\|_{L^2_K L^\infty_z}^2\right)^{1/2}
 &\lesssim D_r^R .
 \end{aligned}                                                   \tag{1}
$$
Here $K$ ranges over closed intervals of positive length,
independently at each output. The flow is continuous in
these norms as well. The constants allow $M,q_0,r$, fixed
profiles and the indicated orders. On any two constructed
flows, for $W=\phi^1-\phi^0$, $d=|\tau-\sigma|<L$ and
arbitrary concentric physical balls,
$$
 \|d_X W(\tau)\|_{L^2(B_{L-d})}
  +d^{-1}\|W(\tau)-W(\sigma)\|_{L^2(B_{L-d})}
  \lesssim \|d_XW(\sigma)\|_{L^2(B_L)} .                           \tag{2}
$$
Omit the second term for $d=0$. Local uniqueness on unit
speed cones holds for timelike distributional competitors
with locally uniform positive margin and locally essentially
bounded $H^r$ slopes up to included faces, using spatial
cutoffs. Their traces are those of L10-02 (2)–(3).
They need no spacetime hypothesis. Higher Sobolev regularity
persists and a finite maximal time precludes a sequence
approaching it with both bounded $H^r$ slope and a common
positive margin.

## Proof of composition

Work first in $y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))$
renamed $(t,x)$, with $|p|\le A_1$, $Q_p\ge q_1>0$,
$P=p+C_p^Tq$, $q=dF$, in $dt,dx$. For smooth compatible
data $v=(F_1,\partial_x F_0)$ write $e=\|v\|_{H^r}$.
Constants in the following normalized argument can be
fixed uniformly in the strict gap except where shown.
Start on L9's short smooth interval. L12-02 (1) and
the cutoff limit preceding (2) give the exact input.
On the regularized equation even mixed curl can fail.
In physical variables at $p=(2,2,0,0)$ the spatial
inverse metric has eigenvalue $-3$. The positive block
used for construction is in the chart.

**One half from the data face.** On a closed half
$J$ of length at most one impose temporarily
$E=\sup_J\|q\|_{H^r}\le E_0$ and $\mathcal I(J)\le1$.
Use $b_l,H_\gamma,c_j,W_\gamma$ of L7-04. Set
$d_l=\mu_l^r\|P_lv\|_2$, $k_\nu(n)=2^{-\nu|n|}$.
L12-01 (O1)–(O5) and L12-03 (1) give
$$
 E+H_\gamma+W_\gamma\lesssim e,\qquad
 \mu_j^\gamma b_j(J)+c_j(J)\lesssim(k_{1/16}*d)_j .               \tag{3}
$$
The input is the full L0 connection bound for all four
frame vectors. The divergence and curl of
$\Theta(\cdot,e_b)$ then cost $O(B^2|\Theta|)$.
The L1 current uses $n\,dt\,d\mu_g$ and both time faces,
and L2 uses weights centered at each $j$ with rate $1/8$.
This step precedes the optical estimate.

For $K\subset J$ set $h=|K|$, $X=\mathcal I(K)$.
At $\lambda=\mu_j\ge2$ choose $M_o=2^k$ comparable to
$(\lambda^2 X/h)^{1/3}$ clipped to $[1,\lambda]$.
With $\Lambda_k=\sum_l\min(M_o,\mu_l)\|q_l\|_\infty$,
the kernel $2^{-|k-l|/2}$ on $\mu_l^{1/2}\|q_l\|_\infty$
gives $\mathcal J_k(K)=\int_K\Lambda_k^2/M_o\lesssim X$.
Cut by small fixed increments of
$M_o^2|I|/\lambda+(\lambda/M_o)\mathcal J_k(I)+\mathcal I(I)$.
The product of the first two charges is the squared
integrated optical budget $M_o |I|\mathcal J_k(I)$.
At the bottom clip $\lambda X\le h/\lambda$ and at the
top $\lambda h\le X$. Thus the count is
$N_j\lesssim1+(\lambda h)^{1/3}X^{2/3}$.

L12-01 (O6)–(O13) check the common choice
$M_o(1+M_o|I|)\le2\lambda$ with one interior anchor
satisfying $|I|\Lambda_k(t_*)^2\le2M_o\mathcal J_k(I)$.
Use the future optical branch of $d\mathsf S_k F$,
$L'=H_{d\mathsf S_k F}du$, $bL'=T+N$ for that metric,
and both reflected frequency signs in the corrected
phase. Fix the internal source count, then the band,
smooth plateau and small thresholds in this order.
L4's five-row comparison and complement apply at every
curl-selected launch. The L6 localized error retains the
input before averaging. The sum across changes of anchor
is of the observations of the given graph. There is no
restart of the projected scalar input.

Square the estimate for $\lambda P_jq$ on each piece,
add, and divide by $\lambda$. With $y_*=\lambda h$,
$$
 \begin{aligned}
 X_j(K)&=\mu_j\|P_jq\|_{L^2_KL^\infty}^2\\
 &\lesssim \lambda^{-\vartheta}
       (1+y_*^{1/3}X^{2/3})\log(1+y_*)\,c_j(J)^2\\
 &\lesssim h^\vartheta(1+\Delta^{-1}X^{2/3})c_j(J)^2 .
 \end{aligned}                                                   \tag{4}
$$
Indeed $y_*^{-2\Delta}\log(1+y_*)\lesssim\Delta^{-1}$
and the first term has a uniform bound with exponent
$-\vartheta$. Use Bernstein on the ball. By (3),
$$
 X\le C h^\vartheta e^2(1+\Delta^{-1}X^{2/3})
 \quad\Longrightarrow\quad
 X\le C' h^\vartheta e^2+C'\Delta^{-3}h^{3\vartheta}e^6.          \tag{5}
$$
This strengthens (L12.2). Take $e\le c\Delta^{3/4}$.
Then $\Delta^{-1}X^{2/3}\lesssim c^{4/3}$ for $c\le1$.
Choose $E_0$ first for all local estimates including
$Q(P)\ge3Q_p/4$, and $c$ small for $E\le E_0/2$ and
$\mathcal I(J)\le1/2$. Smooth continuity propagates both
improvements. Equations (3)–(4) give the normalized
version of the last norm in (1) with the supremum
taken separately on each block. No sharp threshold in
$\Delta$ is asserted.

**All higher orders and finite differences.** Use the
slice argument of L8-04 (6), (9), (17)–(18) as checked
in L12-02. The quantitative lower bound by integration
on a segment avoids a smallness requirement depending
on the order. The squared energy pays $C_m B^2$ in the
differential inequality. Consequently
$\sup_J\|q\|_{\dot H^m}\lesssim_m\|v\|_{\dot H^m}$
for every integer $m\ge0$. The order-three bound restarts
the short smooth construction up to unit time from the
original face, in both directions.

For M0-09 take the reciprocal time exponents
$(8,8,12)/28$ with the ordered shifts of size $1/28$
there. The graph factors with time exponent above three
use interpolation of energy and $L^3_tL^6_x$. There are
only finitely many choices before fixing $E_0$.
L12-02 (14)–(18) apply the forced Jacobi estimate to
$Z=a_q V$ for the height increment with the $L^6$
representative, retaining the signed potential
$\Theta:\Theta$. The identity $\varrho_q a_q=Q_p^{-1/2}$
converts the Taylor source with the correct volume.
First send the interpolation mesh size to zero for a
fixed smooth pair. This yields
$\sup_J\|q^1-q^0\|_2\lesssim\|v^1-v^0\|_2$ at a common
plane, completing (L12.1). A quadratic source bound
uniform in the pair's $L^2$ distance would fail, as
tested in L12-04 (R4).

**Passage to physical slopes.** In L12-03 (5) compare
with a smooth cutoff at the output frequency using the
last comparison for the high input and a higher integer
order for the low input. This gives strong convergence
for convergent $H^a$ data by uniform block tails. For
different planes compare on shrinking physical balls.
Fix the collar width before refining the interpolation
mesh and only then shrink the collar. A fixed mesh can
fail for the velocity extension by L12-04 (R5).
Pass the ball comparison by separate smooth limits.
For arbitrary competitors use the solved time equation
after inverting $(P_{\rm t}/\sqrt Q,P_{\rm sp})$,
and compare the smooth flows from moving mollified
traces at a fixed target. The local defect tends to zero
at rate $O_R(\eta^\rho)$ at mollifier radius $\eta$,
as detailed after L12-03 (6). This proves cone agreement
without assuming continuity of the rough flow in advance.

Choose the physical scale so $R^\rho(M+1)$ meets all
the finitely many extension and restart thresholds of
L12-03 (6)–(9). The mean planes then have $Q_p\ge2q_0/3$.
The near-plane interpolation stays in an enlarged compact
family and distant planes allow direct pointwise comparison.
Gluing uses physical cone agreement, including the height
constant. The scale factors for the derivative and normalized
mass rows are both $R^{3/2-r}$. More precisely, with $R=2^{-k}$
each slope block in (1) of order $b=a$ and each derivative
or mass block with $b=r$ is bounded by
$$
 C_b\left(2^{-c_b|j-k|}R^{-b}\|G\|_2+
    \sum_{l>k}2^{-c_b|j-l|}2^{bl}\|P_lG\|_2\right),\quad c_b>0 .  \tag{6}
$$
The scale and supremum are checked in L12-04 (R8).
The physical comparison after L12-03 (9) uses bounded
overlap inside the observation ball, proving (2) even
for thin intersections. Exhaustion gives global $L^2$
comparison. Then (6) gives continuity by finite blocks
and uniformly vanishing tails on convergent data. The
solved time equation handles the finite derivative blocks.
Integrate the velocity for the height ball and invert the
spatial derivative on positive annuli. The lifespan is
independent of the higher norm and height ball, so the
same construction at a later trace gives the continuation
claim.

## Review boundary

The audit checks the composition against the listed local
arguments. A standalone exposition should retain the time
row obstruction in L0, five-row launch and smooth plateau,
the local error in transfer, the order-independent choice
of slope size, both limiting arguments in comparison and
the order of norms in (6). [L13](L13.md) begins with the
frame. At $\Delta=0$ the failed bound in (4) would require
$\sup_{y>0}\log(1+y)<\infty$. The separate weighted theorem
and the restricted endpoint experiments do not remove
this obstruction for arbitrary data.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L12.md) | (L12.1)–(L12.2) | 2B72244F02A4 |
| [Observation](L12-01-observation.md) | (O1)–(O14) and concentration | 12227FCFAC23 |
| [Energy](L12-02-energy.md) | (1)–(18) and stress tests | 3D6387B9771C |
| [Completion](L12-03-completion.md) | (1)–(9) and physical comparison | ABCCDD73C261 |
| [Fresh audit](L12-04-audit.md) | (R1)–(R8) and 28 linked inputs | ED315E0B067C |
| [Physical theorem](L11-04-result.md) | (1)–(3), continuation | 320CD7CBBEC9 |
