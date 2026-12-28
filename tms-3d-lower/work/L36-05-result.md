# L36-05 · Composition and a one-scale continuation criterion

26 December 2026 · [Question and source versions](L36.md)
· [Guide to the 67 lemmas](../review/2026-12-26-composition.html)
· [Next calculation](L37.md)

**Verdict.** The reviewed standalone estimates compose to give
[L35 Lemma 1](../tex/flow.tex) for every finite $s>8/3$,
and at $s=8/3$ with the weighted data specified below. The
larger strict smallness threshold suffices for existence and
comparison. A quantitative local consequence is (5) below.
This is an internal audit of the implications with L13–35 at
the versions in the card. It uses the earlier reviews of their
individual arguments. Neither the earlier L12 composition nor
any conjectural endpoint estimate is an input.

## What the theorem covers

In physical coordinates $X=(\tau,z)$ take real data
$(\phi_0,\phi_1)\in H^s(\mathbb R^3)\times H^{s-1}(\mathbb R^3)$.
Write $m=\operatorname{diag}(-1,1,1,1)$, $P=d_X\phi$,
$Q(P)=1+m^{-1}(P,P)$, $G=(\phi_1,\partial_z\phi_0)$ and
assume $Q(G)\ge q_0>0$. The equation is
$\partial_\alpha(Q^{-1/2}m^{\alpha\beta}P_\beta)=0$.
Use positive component norms and Lebesgue measures, with the
spatial blocks $P_j$ of L35 including the ball. Set
$$
 \begin{gathered}
 a=s-1,\quad r=\min(a,7/4),\quad \rho=r-3/2,\quad
 \gamma=r-1,\quad \Delta=r-5/3,\quad \vartheta=2r-3,\\
 Z(V)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jV\|_2)_{j\ge0}\|_{\ell^6},
 \qquad A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V).
 \end{gathered}
$$
Require $A_r(G)\le M$ and include $Z$ in the data topology
at equality. A common slab about zero depends only on
$M,q_0,r$ and the profiles. There $Q(P)\ge3q_0/4$,
$\phi\in C H^s\cap C^1 H^a$, $P\in C H^a\cap C^1 H^{a-1}$.
The solution map is continuous also in L35 eq:fl-flow
and eq:fl-equality, with the time supremum **inside** each
block of the energy and weighted trace norms. In particular
for $b=r,a$ the observation norm of $P$ is
$$
 \begin{gathered}
 \mathcal M_b(V;J)^2=\sup_{K\subseteq J,\ 0<h=|K|\le1}
           \mathcal I(V,K)/F_b(h),\qquad
 \mathcal I(V,K)=\sum_{j\ge0}2^j\|P_jV\|_{L^2_K L^\infty}^2,\\
 F_b(h)=
 \begin{cases}
 h^{1/3}/(1+\log_2(1/h))&b=5/3,\\
 h^{\min(2b-3,1)}&b>5/3 .
 \end{cases}                                                     \tag{1}
 \end{gathered}
$$
Take closed intervals $K$. Uniqueness includes timelike
distributional graphs with locally uniform positive margin and
locally essentially bounded $H^{5/3}$ slopes up to the included
faces. For two constructed solutions L35 eq:fl-balls controls
slope differences in $L^2$ on arbitrary balls shrinking at
speed one, and height increments with the additional elapsed
time factor. This quantitative comparison is for the constructed
class. Higher regularity persists on the same maximal interval.
At a finite end $A_r(P)+(\inf_z Q)^{-1}$ tends to infinity.

## Exactly what passes from L13–25

For an exact normalized perturbation $q=dF\in C(J,H^\infty)$
at an admissible plane, $P=p+C_p^Tq$, take an interval $J$
of length at most one starting from either face $t_0$.
Write $e=\|q(t_0)\|_{H^r}$, $Z_0=Z(q(t_0))$.
Choose the L25 weight $1/2$. With common small constants take
$e\le c\sqrt\Delta$ for $\Delta>0$, or $e+Z_0\le c$ at equality.
The output of [the calculation](L36-01-mass.md) is
$$
 \begin{aligned}
 Q&\ge3Q_p/4,\qquad E+H_\gamma(J)+W_\gamma(J)\lesssim e,\\
 \mathcal I(q,K)&\lesssim h^\vartheta e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta}e^6&\Delta>0,\\
 h Z_0^6&\Delta=0 .
 \end{cases}
 \end{aligned}                                                     \tag{2}
$$
Here $E,H_\gamma,W_\gamma$ are the lower sizes in L25
eq:cnt-sizes. The first remainder relative to $h^\vartheta e^2$
is bounded by $C\Delta^{-3}h^{2/3+4\Delta}e^4$. Thus the
smaller $e\le c\Delta^{3/4}$ proves (L36.1) uniformly.
At the larger threshold the remainder itself is $O(c^6)$.
In both cases (2) improves $E\le\varepsilon_0$ and
$\mathcal I(q,J)\le1$ to half their limits. The initial values
are $e,0$. Smoothness gives continuity up to the moving face
by uniform summability, in either direction.

Four other outputs are essential. They hold under the
**temporary** bounds, before the improvement.

1. L13–19 give the dyadic energy envelope
$$
 c_j(K)^2=(2^{\gamma j}D_j(K))^2\lesssim C_j^2,\qquad
 C_j^2=\sum_l2^{-|j-l|/4}2^{2rl}\|P_l q(t_0)\|_2^2.             \tag{3}
$$
Use the full $\mathbf D e_a$ including the time row and mixed
curls, the projected chord and mean correction on each side
of a launch, and direct control at the ball. For the weight
$2^{-|l-j|/8}$ the leakage margin is at least $1/8$. The mass
subdivision starts from the original face, also for $K$ in
the interior. No projected nonlinear trace is evolved as an
exact graph.

2. For $\lambda=2^j$, $j\ge1$, $M_k=2^k$ and length $d$
the optical budgets are $U=M_k^2d/\lambda$,
$\mathcal V=\lambda\mathcal J_k/M_k$ and $D^2=U\mathcal V$.
Cut by $U+\mathcal V+\mathcal I$ with a fixed small allowance.
L20–23 use a common anchor, both signs and angular radius
$\min(1,(\lambda d)^{-1/2})$. L24 estimates the projected
one-form via the scalar operator bounds with the full leaked
output in the residual energy. In L36-01 at the absorption
take the observation supremum over **all admissible one-forms
as well as all subintervals**, as in L24 lines 387–393.
Bernstein gives its initial finiteness. Choose the piece count
first, then the broad band, then the graph and budget thresholds.
This allows the same supremum on both residual halves.

3. Retain both counts. At $k=\lfloor2j/3\rfloor$ one has
$N_j\lesssim1+\lambda^{1/3}(h+\mathcal J_k(K))$.
At the last crossing $2^{3k-2j}h/\mathcal J_k(K)\le1$
with the next ratio above one, at most two $j$ use the
same $k$. With the boundary choices in L36-01 (6) this gives
$N_j\lesssim1+\lambda^{1/3}R_j$ and
$\|R\|_{3/2}\lesssim h^{1/3}\mathcal I(q,K)^{2/3}$.
The zero mass case is immediate. L36-01 (7) combines these
counts with $N_j\log(1+\lambda h/N_j)$ and the direct ball
estimate. For L26 and L28 also keep (8) there, including
the general projected one-form row with time reciprocals
$1/3$ and $i/28$ for $i=7,8,9,11,12,13$.

4. L36-01 (9) holds on **any subset** of output indices.
At equality let $z_j=\sqrt{1+j}C_j$, $n_h=\log_2(1/h)$.
The constant-count factor after multiplying by $1+n_h$ and
using $z_j^2$ is bounded by
$C(1+|j-n_h|)^2 2^{-|j-n_h|/3}$. The other factor
$(1+n_h)h^{2/9}(h^{-1/3}\mathcal I(q,K))^{2/3}$ is bounded
by (2). Hence the mass on a subset $S$ is at most
$C F_{5/3}(h)\|z\|_{\ell^6(S)}^2$. This is the step needed
for (1) and uniform tails. The aggregate bound (2) alone
does not give the logarithmic denominator.

## From smooth graphs to physical data

[The downstream calculation](L36-02-flow.md) §§2–7 checks the
following uses of these outputs.

- L26–27 propagate integer orders at a common lower threshold.
  The regularized construction uses its own estimates until
  the limit is exact. Smoothness and higher norms justify
  operations without determining the eventual lifespan.
- For L28 the normal variable is $Z'=a_qv$, $a_q=Q^{-1/2}$,
  $H=\mathbf g^{-1}$, with spatial $L^6$ representative. The
  Jacobi potential uses the signed contraction of $\Theta$.
  For its two graph inputs and this test start with time
  reciprocals $(8,8,12)/28$, transferring $1/28$ from highest
  to lowest frequency, breaking ties by position. The resulting
  factor $2^{-(\max-\min)/12}$ sums first over the test block.
  Its ball uses $L^6$, its annuli projected gradient inversion.
  The bound absorbs the potential into the forced energy.
  L29 uses $\pi_q(v)=-a_q H^{0\beta}\partial_\beta v$ and
  an oriented identity with the divergence remainder in the
  bulk. The negative norm estimate precedes the high-order
  tail argument. The constants depending on a smooth pair
  disappear upon summing the quadratic errors on a refined path.
- L30–31 use speed one on physical balls. The preliminary
  speed two cone for finiteness in L28 is in normalized
  coordinates. The density there is $\sqrt{Q/Q_p}$ and
  the physical density is $\sqrt Q$, with the shift retained.
  Completion uses uniform tails supplied by (3), comparison
  and the subset estimate. Higher orders use the same lower
  threshold.
- L32–33 use the weighted bound on the reference only. The
  short smooth paths on $h_j=(1+j)^{-1}$ use the temporary
  envelope and fixed count with $k_l=\lfloor2l/3\rfloor$.
  They do not assume a small sixth-power trace on the
  competitor. The local negative distance uses the centered
  height and the dual of $H^1_0$ for velocity. The reflection
  coefficients $(-10,40,-45,16)$ have the additional inverse
  moment needed to kill the dual boundary term. For instance
  $\theta=29/16$, $a_0=43/64$, $a_1=27/40$, $b_0=257/256$
  satisfy the strict inequalities of L36-02 §5. The gaps are
  $\theta-8a_1/3=1/80$ and $11/6-\theta=1/48$.
  At most $1+(1+j)b_*$ steps of comparison cost
  $O(C_4^{1+(1+j)b_*} b_*2^{-11j/6})=o(2^{-\theta j})$
  for fixed sufficiently small $b_*$. This excludes first
  exit on the compact comparison cylinders in either direction.
- L34–35 use compatible cutoff heights, then local agreement.
  Only in the full partition do cutoff derivatives cancel.
  For $R=2^{-k}$ take the cell $\ell^2$ norm **before** the
  frequency $\ell^6$ norm with weights $\sqrt{1+k+l}$.
  L36-02 (10) preserves the logarithmic denominator and
  keeps the sixth-power error separate. A plane change for
  fixed perturbation $E_i$ costs
  $C|\sigma||p'-p|\|E_i\|_{H^1}$ in unit $L^2$. Combine
  finite lists with uniform tails at fixed radius for
  continuity. Convex intersections in the close-plane
  comparison cover thin cuts of arbitrary physical balls.
  The common lower threshold gives restart and persistence.

## One-scale consequence

[The local calculation](L36-03-restart.md) and L36-02 §8
give the following refinement. Suppose $\|G\|_\infty\le A$
separately. Write $\epsilon=\sqrt\Delta$ at strict order
and $\epsilon=1$ at weighted equality. At dyadic $R\le1/2$
use $x_i=Ri$, $p_i=G(x_i)$ and $E_i$ of L36-03 (1),
the compatible slope obtained after subtracting the sampled
affine height and cutting its remainder in $B_8$ in unit
coordinates. Then for $c=c(A,q_0,\text{profiles})>0$
$$
 L_R(G):=\sup_i A_r(E_i)\le c\epsilon
 \quad\Longrightarrow\quad
 \text{existence and comparison for }|\tau|\le R/2.                \tag{4}
$$
Choose $c$ with room for the chart, comparisons after a further
cut and perturbations of the data. The strict mass estimate
at this radius has the extra factor
$1+C c^4\Delta^{-1}(|K|/R)^{2/3+4\Delta}$ in L36-03 (3).
It is uniformly bounded if $|K|/R\le\Delta^{3/(2+12\Delta)}$.

L34 eq:asm-square guarantees (4) when $R^\rho M\le c'\epsilon$.
The largest such dyadic $R_M\le1/2$ is comparable to
$\min(1,(c'\epsilon/M)^{1/\rho})$, with the cap at $M=0$.
For $R<R_M$ use uniqueness and restriction for uniform
observation bounds. For admissible $R\ge R_M$ apply the
estimates at $R$ directly. The energy cost $D_b(R)$ and
$\sqrt{1+k}R^{-5/3}$ are bounded by their values at $R_M$,
and $F_b(h/R)/F_b(h)$ is bounded in terms of $R_M,b$ for
$h\le R$. This accounts for both orders of the two radii.

Suppose $\tau_*$ is a finite maximal end in either direction.
At **each** time $\tau$ with $0<d=|\tau_*-\tau|<1/8$,
$\|P(\tau)\|_\infty\le A$ and $\inf_zQ(P(\tau,z))\ge q_0$,
take $2d<R\le4d$ dyadic. Apply (4) to the traces there.
An extension of length $R/2>d$ would contradict maximality.
Consequently
$$
 \exists i:\quad A_r(E_i)>c\epsilon,\quad 8R\le32d,\qquad
 d^\rho A_r(P(\tau))\gtrsim_{A,q_0}\epsilon .                     \tag{5}
$$
The last inequality uses the same square estimate. The lower
bound is for a compatible cutoff from a possibly moving ball.
It identifies neither a singular point nor a single frequency.

## Boundary of the result

The uniform whole-slab quadratic estimate at $c\sqrt\Delta$
does not follow from the positive counts alone, by the numerical
test in L25 §6 and L36-01. For small smooth normalized exact
graphs the first unrestricted endpoint question remains
$$
 \mathcal I(q,K)\stackrel{?}{\lesssim}|K|^{1/3}
                         \|q(t_0)\|_{H^{5/3}}^2 .
$$
Even a positive answer would still require a check of the
reference condition in L32–33. No numerical test here refutes
this graph bound.

Two referee tests explain the retained terms. L36-04 §5
uses a tilted plane and a single high velocity bump. The ball
of the initial slope vanishes but the projected second time
derivative has a nonzero quadratic term. The weighted version
attains the power and logarithm in (1). L36-04b §6 uses
separated compatible bumps with weighted sizes comparable
to $\delta n^{-1/3}$ at distinct input scales. The global
sixth power is summable whereas the sum of the squared cell
weights diverges at fixed $R$. Exchanging the two sequence
norms in L34 would ask for a false trace bound.

## Review record

L36-01 and L36-02 were derived independently on the two sides
of the smooth mass estimate. L36-03 tests the larger threshold
locally. The two fresh audits check their overlap, the input
quantifier in the transfer and the comparison of radii.
The [guide](../review/2026-12-26-composition.html) indexes
citations, including supplementary examples. Logical use is
narrower. In particular the numerical and sharpness tests of
L25, L26 and L35 are unnecessary for the flow proof. Source
versions for all 23 modules are fixed in the card. The review
copies do not certify native TeX layout.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L36.md) | (L36.1), source table | C6002FF74329 |
| [Mass](L36-01-mass.md) | (1)–(9), closure | 9B240F6BB957 |
| [Flow](L36-02-flow.md) | §§1–9, (1)–(12) | DC1C12A0563F |
| [Restart](L36-03-restart.md) | (1)–(4) | 0D0AB56EA4CB |
| [Mass review](L36-04-audit.md) | §§1–6 | 264C9F7BDE4F |
| [Flow review](L36-04b-flow.md) | §§1–6 | 2CA53622BE45 |
| [Guide](../review/2026-12-26-composition.html) | L13–35 | 1305F0741A95 |
