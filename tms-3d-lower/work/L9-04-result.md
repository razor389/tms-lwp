# L9-04 · Common smooth interval and comparison from a ball

24 December 2026 · [Card](L9.md) · [Conventions](../notes/notation.md)
· [Construction](L9-01-construction.md) · [Finite increments](L9-02-comparison.md)
· [Fresh audit](L9-03-audit.md)

## Verdict and data

(L9.1)–(L9.4) hold. In addition the smooth solutions satisfy
a uniform comparison on shrinking physical balls and a tame
bound at every positive real slope order. These discharge the
local theory hypothesis in L8 and the smooth comparison question
at the end of L9-01. The strong limit at rough regularity and
the admissible class of rough competitors require further work.

Take the slice-preserving coordinates $y=C_pX$ renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $F=f\circ C_p^{-1}$,
$\phi=c_0+p\cdot X+f$, $q=d_yF$ and $P=p+C_p^Tq$.
Translate the data face to zero. Take smooth real $F_0,F_1$
with $q^{\rm in}=(F_1,\partial_x F_0)\in H^\infty$.
The initial height need not be square integrable.
Use positive component norms in $dx,dt$.

There is a uniform $r>0$ such that for
$\|q^{\rm in}\|_\infty\le r/2$ there is a unique smooth exact
graph on $[-T_*,T_*]$, $T_*=c_* /(1+M_3)$,
$M_3=\|q^{\rm in}\|_{H^3}$. It has
$$
 q\in C_t H^\infty,\quad Q(P)\ge Q_p/2,\quad
 \|q\|_{L^\infty_{t,x}}\le3r/4,\qquad
 \sup_{|t|\le T_*}\|q(t)\|_{H^k}\lesssim_k\|q^{\rm in}\|_{H^k}
 \quad(k=0,1,\ldots).                                             \tag{1}
$$
Uniqueness includes $C^2$ timelike competitors on the full slab
by the local agreement argument in [L9-02](L9-02-comparison.md).

For the **common interval** $I=[-1,1]$, take
$2/3\le\gamma\le3/4$, and write
$$
 e=\|q^{\rm in}\|_{H^{1+\gamma}},\qquad
 Z=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_j q^{\rm in}\|_2)_j\|_{\ell^6}.
$$
Require $e$ small, and at $\gamma=2/3$ require $Z$ small too.
Then the solution extends to all of $I$ with $Q(P)\ge3Q_p/4$.
For either closed half $J$ and every closed $K\subseteq J$ of
length $h>0$, with $H_\gamma,W_\gamma,B$ from L7,
$$
 \begin{aligned}
 H_\gamma(J)+W_\gamma(J)&\lesssim e,\qquad
 \mathcal I(K)=\int_K B^2dt
 \lesssim h^{2\gamma-1}e^2+\mathbf1_{\{\gamma=2/3\}}h Z^6,\\
 \sup_I\|q\|_{\dot H^k}&\lesssim_k\|q^{\rm in}\|_{\dot H^k}
                                      &&(k=0,1,\ldots),\\
 \|q\|_{X_a(I)}&\lesssim_a\|q^{\rm in}\|_{H^a}
                                      &&(a>0).
 \end{aligned}                                                     \tag{2}
$$
Use $\dot H^0=L^2$ and the time supremum on each block in
$X_a$. All norms include all four slope components. At any
$s>8/3$ use $\gamma=\min(s-2,3/4)$ and $a=s-1$.
The height estimate in $X_{a+1}$ then requires the height
ball as well. No polynomial weight is used for $s>8/3$.


In the hypotheses for (2), two data sets at the same plane obey
$$
 \sup_I\|q^1-q^0\|_2\lesssim\|q^{1,\rm in}-q^{0,\rm in}\|_2 .     \tag{3}
$$
For two physical solutions with sufficiently small physical
perturbation slopes in the corresponding initial norms the
planes may differ. Use $X=(\tau,z)$, $W=\phi^1-\phi^0$,
$\tau,\tau_0\in[-1,1]$, $d=|\tau-\tau_0|<R$ and concentric
physical balls of arbitrary center. Then
$$
 \begin{aligned}
 \|d_X W(\tau)\|_{L^2(B_{R-d})}&\lesssim
                       \|d_X W(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d})}&\lesssim
                       d\,\|d_X W(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                     \tag{4}
$$
The thresholds for (2)–(4) may decrease by fixed factors.
Constants allow the compact plane bounds, cutoffs and fixed
exponents, with dependence on a lower bound for the positive
gap in the strict L7 estimate. There is no dependence on the
higher data norms, ball, direction or mesh. The smallness
threshold works for all higher orders.

## Construction and continuation

Here are the steps linking the detailed derivations. With
$H_v=\mathbf g_v^{-1}$ in the chart, $H_0=m^{-1}$. Use
(C1)–(C2) of [L9-01](L9-01-construction.md), including
$-2H^{0i}/H^{00}$ in the solved system and the **spacetime**
spatial block in $\mathsf S=\operatorname{diag}(-H^{00},(H^{lj}))$.
Then $\mathsf S\mathsf A^i$ is symmetric. The normalized ball
gives $I_4/2\le\mathsf S\le2I_4$. Before normalization the
spatial eigenvalue along the tilt is $(1-p_0^2)/Q_p$, equal
to $-3$ at $p=(2,2,0,0)$.

At $R\ge1$ solve
$\partial_t v=J_R(\mathsf A^i(v)\partial_i J_Rv)$ with
$v(0)=J_Rq^{\rm in}$ by contraction on the spatially band
limited subspace. Choose $C R^{-3/2}M_3\le r/8$ to start.
In the differentiated energy the outer commutator
$[J_R,\mathsf S]$ costs $O(R^{-1}U)$,
$U=\|\partial_x v\|_\infty$, against a derivative costing
$O(R)$. For order $k>1$ and $l\ge1$ derivatives on the
coefficient use fractions $(l-1)/(k-1),(k-l)/(k-1)$ on
$\partial_x\mathsf A,\partial_xJ_Rv$. Together with the
direct orders zero and one, (C3)–(C6) give
$|E'_{k,R}|\lesssim_k(|p|+\|v\|_\infty)U E_{k,R}$.
This includes the transition annulus and low outputs. On the
bootstrap $\|v\|_{H^3}\le K M_3$, $\|v\|_\infty\le7r/8$,
$\int U\lesssim K c_*$ in each direction gives the improved
bounds $K M_3/2,3r/4$ for $K$ large then $c_*$ small.
The instantaneous replacement of $U$ by the L7 density $B^2$
in the raw energy estimate fails the temporal tilt test in L9-01.

The spatial curl stays zero, while the mixed defect is
$(J_R^2-I)\partial_i v_{\rm t}$. The full residual is
$$
 (J_R-I)(\mathsf A^i(v)\partial_iJ_Rv)
       +\mathsf A^i(v)\partial_i(J_R-I)v .
$$
Two cutoff powers and three total derivatives, using $6/l$
for each positive factor order $l$, give $C R^{-2}M_3$ in
$C_t L^2$. The transition test (R3) of the [audit](L9-03-audit.md)
attains this. The difference energy with these sources costs
$\exp(C\int(U_R+U_{R'}))\lesssim1$ on the local interval,
proving (L9.3). The audit also gives (R4) with rate
$\min(R,R')^{-m}\|q^{\rm in}\|_{H^m}$ for integers $m\ge1$
by comparing below both cutoffs first. Interpolation now gives
strong convergence in each fixed order. Passing the equations
and integrating $F=F_0+\int_0^t q_{\rm t}$ recover the exact
graph and traces. Smooth uniqueness follows from (C10) in the
ball or the physical cone calculation below.

Apply L7 and L8 **after** this limit on every existing closed
half interval of length at most one. They give the first two
lines of (2), $\|q\|_\infty<r/2$ and $\sup\|q\|_{H^3}\le C_3 M_3$.
Restart within $c_* /(2(1+C_3 M_3))$ of any proposed maximal
end at distance at most one. By uniqueness this crosses the end.
The restart length may tend to zero along smooth data sequences.

## Uniform estimates from smooth comparisons

For (3) interpolate the initial traces linearly and take adjacent
exact solutions at parameter distance $\delta$. Let $q$ be the
first slope, $z=dV$ the increment. Smooth energy gives
$\|z\|_{C H^2}+\|\partial_t z\|_{C L^2}\le C_{\rm pair}\delta$.
Use the representative $V$ in $L^6$ by fixing the constant at zero
time. Write $a_v=Q(p+C_p^T v)^{-1/2}$,
$\mathcal P(v)=C_p a_v m^{-1}(p+C_p^T v)$.
Since $d\mathcal P_v=a_v H_v$ and
$\varrho_q a_q=Q_p^{-1/2}$, [L9-02 (5)](L9-02-comparison.md) gives
$$
 (\square_{\mathbf g}+\Theta:\Theta)(a_qV)
 =-\partial_\alpha(\mathcal P(q+z)-\mathcal P(q)-a_qH_q z)^\alpha .
$$
Its right side costs $C_{\rm pair}\delta^2$ in $L^1_I L^2$.
Use $\|d(a_q V)\|_2\simeq\|z\|_2$ by Sobolev and the $L^3$
coefficient derivative. [M0-09 (4)](M0-09-result.md) gives
$C\delta\|q^{1,\rm in}-q^{0,\rm in}\|_2+C_{\rm pair}\delta^2$
for the increment in $C L^2$. Sum $N$ increments, $\delta=1/N$,
and send $N\to\infty$ for each fixed pair. The spatial tilt
test (R8)–(R9) rules out a uniform quadratic source estimate
in the initial $L^2$ distance.

Compare with the exact solution for $\mathsf S_j q^{\rm in}$
using (3) for the difference and (2) at integer $m>a$ for
this smoother solution. For $d_l=\mu_l^a\|P_l q^{\rm in}\|_2$
this yields
$$
 \mu_j^a\sup_I\|P_jq\|_2\lesssim_m
 \sum_{l\ge j}2^{-a(l-j)}d_l+
 \sum_{0\le l\le j}2^{-(m-a)(j-l)}d_l .                           \tag{5}
$$
Use the order zero bound for the ball. Young gives the last
line of (2). At $a=0$ the first kernel loses summability,
so the order zero conclusion is in $C_t L^2$ only.

In physical coordinates
$$
 (t,x)=(n_p\tau,D_p(z+\beta_p\tau)),\quad
 F_0=f_0\circ D_p^{-1},\quad
 q^{\rm in}=(n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0),
                 D_p^{-T}\partial_z f_0)\circ D_p^{-1}.
$$
The common half length is $1/n_p\ge1$. Finite frequency
overlap transfers the bounds, also for the weighted trace.
Integration on the ball and spatial differentiation on annuli
give $\|F\|_{X_{a+1}(I)}\lesssim_a\|P_0 F_0\|_2+
\|q^{\rm in}\|_{H^a}$ if $P_0 F_0\in L^2$.

For (4) first prove agreement of $C^2$ solutions with equal
base slopes by the physical scalar current. It is future causal
for the graph and hence for $m$. The side contribution to
the face energy derivative on $B_{R-d}$ is nonpositive in
either direction by [L9-02](L9-02-comparison.md). For sufficiently
separated planes (4) follows from pointwise comparability of
the slope difference to the plane separation. For close planes
interpolate the physical traces at $\tau_0$ within the enlarged
family $Q_p\ge q_1/2$. On the base ball extend the difference
of heights modulo its mean and the difference of velocities
by the smooth collar construction of L9-02. The global slope
cost is at most $C\|d_X W(\tau_0)\|_{L^2(B_R)}+\eta$ for any
$\eta>0$. Add $1/N$ of this extension at each interpolation
point on its **own** plane. For fixed extension and large $N$
this preserves smallness. Agreement identifies the perturbed
solution on the smaller ball with the next graph up to a
constant. Sum (3) in physical coordinates and take $\eta\to0$.
Use two time steps for $d>1$ and integrate on the final ball
for the height assertion.

## Boundary of this result

For a distributional competitor $q\in C(I,H^{s-1})$ with small
data, a first missing assertion is
$$
 q(t)\stackrel{?}{=}\lim_{j\to\infty}\mathcal U(t)\mathsf S_j q(0)
       \quad\text{in }L^2,
$$
where $\mathcal U$ evolves smooth slopes. The path test in the
audit remains a proposal. [L10](L10.md) takes up the strong
limit, continuity and uniqueness class. General localization
and the unweighted endpoint remain separate.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L9.md) | (L9.1)–(L9.4) | 85F5DAB69D4A |
| [Construction](L9-01-construction.md) | (C1)–(C11), tilt, physical transfer | 97745D9A1C3D |
| [Comparison](L9-02-comparison.md) | (1)–(8), cone and extension | 1EE5B2996E5D |
| [Audit](L9-03-audit.md) | (R1)–(R11), L10 test pending | 27CBEF976556 |
| [Mass](L7-04-result.md) | (1), (7)–(8) | 8BC8E2A85622 |
| [Energy](L8-04-result.md) | (1)–(2), (17)–(18) | 0100205AC34C |
| [Jacobi forcing](M0-09-result.md) | (1)–(4) | 7400816B4E6F |
