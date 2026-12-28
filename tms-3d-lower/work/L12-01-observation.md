# L12-01 · Uniform observation and the lower slope

24 December 2026 · [Card](L12.md) · [Conventions](../notes/notation.md)

**Verdict.** The first two lines of (L12.1) and the pre-Young
inequality (L12.2) follow in the strict range. There is a shorter
choice of coarse scale for this audit. For $X=\mathcal I(K)>0$,
$h=|K|$ and $\lambda=2^j\ge2$, round $(\lambda^2 X/h)^{1/3}$
down to a dyadic and clip it to $[1,\lambda]$. This gives
$$
 N_j\le C\big(1+(\lambda h)^{1/3}X^{2/3}\big)
 \quad (X\le1).                                                 \tag{O1}
$$
Only the observations of the actual graph on $K$ are added. The
scalar construction needs one pair of phases per optical interval.
Inside it one can choose different pairs of **inputs** on the
source cuts. No wave is reset by projecting its outgoing trace.
The detailed checks below use the listed L0–L7 results and the
local part of L9. A separate order-three estimate at the end checks
smooth continuation here.

## Common hypotheses and energy

In the slice-preserving chart $y=C_p X_{\rm phys}$ renamed $(t,x)$
let $P=p+C_p^Tq$, $q=dF$, $\ell=C_p^{-T}p$, $|p|\le A_1$,
$Q_p\ge q_1>0$. Take smooth real compatible
$v=(F_1,\partial_x F_0)\in H^\infty$, allowing a constant of height.
Put $r=1+\gamma$, $2/3<\gamma\le3/4$, $\Delta=\gamma-2/3$,
$\delta=\gamma-1/2$, $e=\|v\|_{H^r}$. Use [L9-04 (1)](L9-04-result.md)
on the coefficient ball of radius $r_{\rm loc}$, starting with
$\|v\|_\infty<r_{\rm loc}/2$. Work **after** the cutoff limit on a
closed interval $J$ of existing smooth evolution from either face
$t_0=0$, $0<|J|\le1$. Assume temporarily
$$
 E=\sup_J\|q\|_{H^r}\le\varepsilon,\qquad
 \mathcal I(J)=\int_J B^2\,dt\le\eta\le1,\qquad
 B^2=\sum_{l\ge0}\mu_l\|q_l\|_\infty^2,\quad q_l=P_l q .
$$
The constants below allow the compact plane bounds, fixed cutoffs,
annuli and finitely many fixed exponents. Only indicated constants
require a lower bound on $\Delta$. Use $dx,dt$, positive component
norms and the actual inward time derivatives. On any closed $K\subset J$
use the same definitions, including the ball,
$$
 \begin{aligned}
 b_l(K)&=\mu_l\sup_K\|q_l\|_2+
       \sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2,\qquad
 H_\gamma(K)=\|(\mu_l^\gamma b_l(K))_l\|_{\ell^2},\\
 D_j(K)&=\sum_l\min(1,\mu_l/\mu_j)b_l(K),\qquad
 c_j(K)=\mu_j^\gamma D_j(K).
 \end{aligned}
$$

Uniform boundedness of $C_p^{\pm1}$ and $\delta\ge1/6$ give
$\sum_l\|q_l\|_\infty\lesssim E$ by Bernstein and Cauchy–Schwarz.
For $z=q$ or $\mathsf S_l q$ require
$|Q(p+C_p^Tz)-Q_p|\le C(E+E^2)\le q_1/4$ and
$|z|\le r_{\rm loc}/4$. Then $H_z=\mathbf g_z^{-1}$ has
$-H_z^{00}\simeq1$ and the solved row is
$$
 \partial_t q_{\rm t}
 =-(2H_q^{0i}\partial_i q_{\rm t}+H_q^{ij}\partial_i q_{{\rm sp},j})/H_q^{00},
 \qquad \partial_t q_{{\rm sp},i}=\partial_i q_{\rm t}.
$$
In particular $\Theta=a_q\partial q$ obeys
$|\Theta|\lesssim|\partial_xq|$. These tests do not divide by
a tilt component.

Write $\mathsf E=(e_0,\ldots,e_3)$ for the normalized L0 frame,
$w=\mathsf E^T\Theta\mathsf E$, $W_\gamma=\|w\|_{X_\gamma}$ and
$G_{\rm col}=\Theta\mathsf E$. For $s_l=\mathsf S_l q$ the transition
of the unnormalized columns is $I_4-U_{s_l}\otimes q_l$. The
Gram correction at this step is quadratic in $q_l$. The full
connection recurrence of [L0-04 (6)](L0-04-result.md) leaves
one undifferentiated block in each new term, with cost
$\|q_l\|_\infty\Lambda_l$, where
$\Lambda_l=\sum_i\min(\mu_i,\mu_l)\|q_i\|_\infty$.
Indeed $\Lambda_l/\sqrt{\mu_l}$ is convolution of
$\sqrt{\mu_i}\|q_i\|_\infty$ with $2^{-|l-i|/2}$. The transition
products are bounded by $\exp(C\sum_l\|q_l\|_\infty)$. Thus
$\|\mathbf D\mathsf E\|_\infty\lesssim B^2$, also for each partial
frame in its metric, and $\|\mathsf E-I_4\|_\infty\lesssim\delta_p$
with $\delta_p=(|p|+E)E$.

For $\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)$ and
$G^{(b)}=\Theta(\cdot,e_b)$ the two sources are
$$
 H_q^{\mu\nu}\Theta_{\nu\beta}(\mathbf D_\mu e_b)^\beta,\qquad
 \Theta_{\nu\beta}(\mathbf D_\mu e_b)^\beta-
 \Theta_{\mu\beta}(\mathbf D_\nu e_b)^\beta.
$$
Codazzi and the zero trace give these formulas for **all** $b$.
In the scalar equations for $w_{\cdot b}$ the trace and curl
add $m^{ca}G^{(b)}(\mathbf D_{e_c}e_a)$ and
$G^{(b)}([e_c,e_a])$. Denote the resulting source by $\mathcal S$.
Use [L0-02 (E1), (E6)–(E11)](L0-02-energy.md) and
[L0-04 (7)](L0-04-result.md) with either density. The connection
uses $\mathsf S_l\partial_t q$, the form uses its solved row.
For each **fixed** shift $z=(\tau,z')$, $|z|\le d_\lambda=\lambda^{-1}$,
on the times of $K$ with $t+\tau\in K$,
$$
 \sup_t\|\delta_z w\|_2\lesssim D_j(K),\qquad
 \int\|\delta_z\mathcal S\|_2\,dt\lesssim\mathcal I(K) D_j(K).
                                                               \tag{O2}
$$
Use the derivative bound times $|z|$ on the increments $l\le j$
and both values above. On the segment each time translation has
Jacobian one. The high input pair in $\partial_t^2s_l$ costs up
to $C\mu_l^{2-\gamma} EB$ in (E6), including low output. No
bound by $C\mu_l\Lambda_l$ for this term is required.

For later use write $E_G(U)=\sup_U\|G\|_2$,
$F_G(U)=\|\mathcal LG\|_{L^1_U L^2_x}$ and $\mathcal E_U(G)=E_G(U)+F_G(U)$.
For real $G$ set $S=G\otimes G-\frac12\mathbf g H_q(G,G)$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$.
By [L1-01 (C1)–(C6)](L1-01-current.md),
$\varrho_q\mathfrak j^0\,dx=S(T,e_0)d\mu_g$ is coercive, with
$T=-nH_qdt$, $\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
The upper face has positive sign. The divergence costs
$C(|G||\mathcal LG|+B^2|G|^2)$. For locally $C^1$ forms up to
the faces with finite $\mathcal E_U$, a spatial cutoff of radius
$R$ adds $O(R^{-1}|U| E_G(U)^2)$. Exhaustion, then integration of
the regularized square-root energy, gives for every $s\in U$
$$
 E_G(U)\le C\exp(C\mathcal I(U))(\|G(s)\|_2+F_G(U)).
                                                               \tag{O3}
$$
Use both directions and sum the real and imaginary stresses.
The energy is continuous for the actual traces. Local continuity
and the $L^2$ bound give weak continuity, hence strong continuity
by freezing the positive face matrix at the limit time. This also
justifies observation at atoms.

## The two uses of the chord

Use the profiles $\zeta,g_*,\psi=-\Delta_xg_*$ of [L2.B](L2.md)
and the mass-subtracted operator $\mathcal T_j^\iota$ in graph
volume on any interval $U$ with $|U|\ge d_\lambda$.
Here $\iota=+$ on the earlier half and $-$ on the later, including
both choices at the midpoint. By [L2-04 (2)–(5)](L2-04-result.md)
the displacement satisfies $|z|<d_\lambda/3$ and
$d_\lambda/64<\iota\tau<d_\lambda/8$, strictly inside the input
time faces even at equality in the length condition. The kernel
and its commutator with $e_c$ both kill constants. The latter
includes the input divergence in graph volume and costs
$$
 C d_\lambda^{-4}
 \big(B(t)^2+B(t+\tau)^2+
 d_\lambda^{-1}\mathcal I(U\cap[t-d_\lambda,t+d_\lambda])\big)
$$
on this support. Integration in $t$ at fixed shift costs
$C d_\lambda^{-4}\mathcal I(U)$ by Fubini.

Put $G_*=\mathsf E^{-T}\mathcal T_j^\iota(\mathsf E^T G)$ on
$U^\iota$. Commuting the scalar trace and curl and subtracting the
output connection terms gives
$$
 \begin{aligned}
 E_{G_*}(U^\iota)&\lesssim E_G(U),\qquad
 F_{G_*}(U^\iota)\lesssim F_G(U)+\mathcal I(U)E_G(U),\\
 E_{(G_{\rm col})_*}(U^\iota)&\lesssim D_j(U),\qquad
 F_{(G_{\rm col})_*}(U^\iota)\lesssim\mathcal I(U)D_j(U).
 \end{aligned}                                                  \tag{O4}
$$
The second line uses (O2) on the two zero-mass kernels before
integrating displacements. This is the reassembly following
[L2-04 (6)](L2-04-result.md). Interior support gives local $C^1$
regularity on each closed half.

For propagation take $U=J$. By [L1-02 (B11)–(B12)](L1-02-reconstruction.md)
the flat residual after spatial convolution with $\psi_{d_\lambda}$
costs $C\delta_p\lambda D_j(J)$ in $L^2$ on each slice, including
the time row. This uses $L^3\cdot L^2\subset L^{6/5}$ and kernel
$L^{3/2}$ cost $C\lambda$ after moving one spatial derivative off a
high input. Integrating over a signed shift of size at most
$d_\lambda/16$ gives $O(\delta_p D_j(J))$. Thus (O4) and the
two half energies can be matched via [L2-04 (7)–(8)](L2-04-result.md).
At the midpoint the two flat tests have identical norms since the
propagating multipliers are conjugates and the two stationary time
factors are one. The spatial factor at radius $a=d_\lambda|\xi|$
is bounded by $C\min(a^2,a^{-2})$ and is bounded below on
$[1/2,2]$. For $j=0$ or $|J|<d_\lambda$,
$|J|\mu_j^{1-\delta}\le1$ allows [L1-04 (11)](L1-04-result.md).
For the ball retain $\|P_0v\|_2$ in the inverse map of L1-04 (2).

The kernel for $c_j(K)$ on $\mu_l^\gamma b_l(K)$ is
$2^{-(1-\gamma)(j-l)}$ below $j$ and $2^{-\gamma(l-j)}$ above.
Both rates are at least $1/4$. Young after separate time suprema,
the initial flat tests and the L1 reconstruction give
[L2-04 (9)](L2-04-result.md) with unit weights,
$$
 H_\gamma(J)+W_\gamma(J)
 \le C_2 e + C_2(\delta_p+\eta)(H_\gamma(J)+W_\gamma(J)).
$$
Take $C_2(\delta_p+\eta)\le1/2$. This uses one energy interval
for all frequencies. In particular by finite overlap and the
partition of unity,
$$
 E+H_\gamma(J)+W_\gamma(J)+\|c(K)\|_{\ell^2}\le C_E e
 \quad\text{simultaneously for all }K\subseteq J.               \tag{O5}
$$
No scalar comparison interval has been used in propagating this norm.

## Scalar comparison on one optical interval

For $I\subseteq K$, $d_I=|I|>0$, $M=2^k\in[1,\lambda]$ set
$A=\Lambda_k$, $\mathcal J=\int_I A^2/M\,dt$,
$P_M=1+Md_I$, $D^2=Md_I\mathcal J$, $\Delta_0=D+D^2$.
Fix $C_0=2$. Require
$$
 MP_M\le2\lambda,\qquad
 D,\quad (\lambda/M)\mathcal J,\quad\mathcal I(I)\le c_0 .
                                                               \tag{O6}
$$
Choose once $t_*\in\mathrm{int}(I)$ with
$d_I A(t_*)^2\le2M\mathcal J$ by averaging, arbitrary if zero.
The packet aperture and transverse radius are
$\min(1,(\lambda d_I)^{-1/2})$ and
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim M^{-1}$.
These are the $i=0$ hypotheses of [L3-04](L3-04-result.md),
[L4-04 (1)](L4-04-result.md), [L5-04 (1)](L5-04-result.md)
and the additional full mass in [L6-04](L6-04-result.md).
There is no lower length requirement or upper bound on $\lambda/M$.

Set $a=\mathsf S_k F$, $v_c=da$, $H=F-a$ for the height tail.
On $\mathbf g_{v_c}$ choose $u(t_*)=x\cdot\omega$,
$V=L'_{v_c}=H_{v_c}du$, $b_{v_c}^{-1}=-T_{v_c}u$,
$b_{v_c}V=T_{v_c}+N_{v_c}$. The coarse lapse is $1+O(E)$,
shift $O(E)$ and $b_{v_c}^{-1}=1+O(E+D)$. With
$K_c=A(t_*)+M\mathcal J$, $R_c=A+K_c$, we have
$\int_I A\le D$, $d_I K_c\lesssim\Delta_0$,
$\int_I A R_c\lesssim M\mathcal J$. In L3-04 (5)–(6) the
coarse curvature costs $CA^2$ by Gauss, including its Ricci trace.
The Hessian $S_c=(\mathbf D^{v_c})^2 u$ costs $CK_c$ and the
integrated spatial derivative of $V/V^0$ costs $C\Delta_0$.
The ray Jacobian stays within $1/2$ of identity on decreasing
$c_0$, giving global inversion by contraction.

The ambient null vector $(C_p^{-1}V,c)$ with $c=(\ell+v_c)(V)$
pairs to $-a_q VH$ with the upward exact normal. Its dual
restricts to $du+c\,dH$. Thus for $\widetilde u=u+Hc$ the
pointwise coefficients are
$$
 \begin{aligned}
 \mathcal P&=H_q(d\widetilde u,d\widetilde u)
   =-a_q^2(VH)^2+2H H_q(du+c\,dH,dc)+H^2H_q(dc,dc),\\
 \mathcal W&=\square_{\mathbf g}\widetilde u
   =H_q^{\alpha\beta}\big((S_c)_{\alpha\beta}
     +2\partial_\alpha c\,\partial_\beta H+
       H\partial_{\alpha\beta}c\big).
 \end{aligned}                                                  \tag{O7}
$$
The cancellation is $c H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$
on the exact graph. For a parallel local model $F=f(x\cdot\omega_0-t)$,
$u=x\cdot\omega_0-t+t_*$ in that direction and the corrected
function depends on the same null argument. Both coefficients
vanish. This model has infinite transverse volume.

Choose $0<a_0<1/4$, $b_1=a_0^{-1}$, and a smooth real radial
$\vartheta=1$ on $[a_0,b_1]$, supported in $(a_0/2,2b_1)$.
For $f\in L^2_\xi\oplus L^2_\xi$, $\rho=|\xi|$ use
$$
 \psi_f=(2\pi)^{-3/2}\lambda^{-1}\sum_{\epsilon=\pm1}
 \int e^{\mathrm i\Phi_\epsilon}\vartheta(\rho/\lambda)
      f_\epsilon(\xi)\,d\xi,\qquad
 \Phi_\epsilon=\epsilon\rho\,\widetilde u(t,x,\epsilon\xi/\rho),
 \qquad d\xi=\rho^2 d\rho\,d\omega .
$$
The amplitude has zero spacetime derivatives. Its wave coefficient
after removing the profile and exponential is
$(-\rho^2\mathcal P+\mathrm i\epsilon\rho\mathcal W)/\lambda$.
The labels cover the whole sphere for each sign. No angular
derivative of the input is needed.

For the **operator** step use L3-04 (7)–(10) with the scaled
derivatives $M^{-1}\partial_x,(\lambda/P_M)\partial_\xi$ and
the first unscaled label derivative there. In particular
$\partial_x\partial_\xi\Phi_\epsilon-I_3=O(E+\Delta_0)$
pointwise for both signs. The coarse factors in (O7) have
the 15 derivatives required by L4-04 (2), since $MP_M\le2\lambda$.
Use order 16 for the differentiated coarse correction in the chord.
Keep $H_q,a_q,H,dH$ outside the operators. The $00$ derivative
of $c$ can cost $C(MR_c+E^2 M^{2-2\delta})$. Its extra term
after $\|H\|_\infty\lesssim A/M^2$ integrates to
$O(E^2 M^{-2\delta} D)$. For the smooth paired comparison the
order-13 remainder in L4-04 (7) costs $C_\vartheta\tau^{13}P_M^2$
where $\tau\lesssim E M^{-\delta}$ is the weighted Fourier tail.
This is $O_\vartheta(\tau)$ even at $M=1$ since $P_M\le2M$ and
$12\delta\ge2$. Thus the input annulus may stay fixed when
$\lambda/M$ grows.

Put $\mathcal A_s f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(s)$,
$\mathcal B_s f=(\mathcal A_s f,\partial_x\psi_f(s))$.
L4-04 (2), (8)–(9) and [L4-02 (B4)–(B7)](L4-02-error.md) give
$$
 \begin{aligned}
 \sup_{s\in I}\|\mathcal B_s\|&\lesssim_\vartheta1,\qquad
 \sup_{s\in I}\|\mathcal B_s\mathcal A_s^*-\mathcal M(D_x/\lambda)\|
   \le\kappa=C_\vartheta(E+\Delta_0),\\
 \mathcal M(\zeta)&=2\vartheta(|\zeta|)^2
 \begin{pmatrix}1&0\\0&|\zeta|^2\\ \mathrm i\zeta&0\end{pmatrix},
 \qquad
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \le C_\vartheta\big(\Delta_0+\mathcal J+(\lambda/M)\mathcal J\big)\|f\|_2 .
 \end{aligned}                                                  \tag{O8}
$$
Indeed the two direct summands leave only equal-sign pairs.
Replace the row factors by $(1,\epsilon|\zeta|,\mathrm i\zeta)^T$,
retaining the true phases. After smooth multiplier comparison
the odd entries cancel. The integrated operator bound uses
$\lambda AR_c/M^2+K_c+AR_c/M+E^2M^{-2\delta}A$ from (O7).
The size of $\lambda H$ need not be small.

Let $\Pi_i$ be the sharp spatial projection onto
$a_0\lambda\le|\xi|\le b_1\lambda$ in $i$ output components.
Require $\kappa\le a_0^2$. For **every** $s\in I$ including the
faces, $S_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2$ on the band
has $S_s\ge D_0^2$, $D_0=\operatorname{diag}(1,|D_x|/\lambda)$,
and $\|D_0^{-2}S_s-2I_2\|\le1$. For band data
$d=(\lambda w_0,\mathrm i w_1)$ use
$$
 \begin{aligned}
 g_s&=S_s^{-1}d,\quad f=\mathcal A_s^*\Pi_2g_s,\qquad
 \|f\|_2^2=\langle d,S_s^{-1}d\rangle\le\|D_0^{-1}d\|_2^2,\\
 \Pi_5\mathcal B_s f&=(d,\partial_x w_0),\qquad
 \|(1-\Pi_5)\mathcal B_s f\|_2\le\kappa\|D_0^{-2}d\|_2 .
 \end{aligned}                                                  \tag{O9}
$$
For the final inequality use $(1-\Pi_5)\mathcal M\Pi_2=0$
and $\|g_s\|\le\|D_0^{-2}d\|$. This bounds the full complement,
including the ball, without differentiating an uncontrolled
leakage term. On the affine graph $f_\epsilon$ on the band is
$\tfrac12 e^{\mathrm i\epsilon(s-t_*)\rho}
 (\lambda\widehat w_0+\mathrm i\epsilon\lambda\widehat w_1/\rho)$.
On a general graph $f$ can use the whole smooth support. A sharp
incoming profile would lose the uniform inversion by L4-04 (11).

For observation the needed angular regularity differs from (O8).
L3-04 (7) gives $\|d(Hc)\|_{L^\infty_x C^1_\omega}\lesssim A/M$
using $P_M K_c+A$ on $\partial_\omega dc$. For $\tau'=|t-s|>0$
near the cone, segment integration gives a squared excluded angular
radius $O(\mathcal J([s,t]_*)/(M\tau'))\lesssim c_0/(\lambda\tau')$
from this term. Thus [L5-04 (3)–(6)](L5-04-result.md) applies at
all widths $\nu\ge1/\lambda$. Two radial integrations and the
angular sublevel estimate give the same-sign kernel bound
$C_\vartheta\lambda^3/(1+\lambda(|t-s|+|x-y|))$ on each row.
Opposite signs already have zero phase difference on the plane
at $t+s=2t_*$, $x=y$. Sum the separate estimates by the triangle
inequality. No cap restriction is imposed on (O9).

For a nonzero finite positive observation measure $\sigma$ on
any subset of $I$ write $m_\lambda=\sup_z\sigma([z,z+d_\lambda])$,
$m_T=\sigma(I)$, $1/p_t+1/p_x=1/2$, and define
$$
 Z_2=\lambda^{3/2}\sqrt{m_\lambda\log(1+m_T/m_\lambda)},\qquad
 Z_{p_t}=(\lambda^3m_\lambda)^{1/p_t}\quad (2<p_t<\infty).
$$
Use zero for the zero measure. L5-04 (7) gives
$\|d\psi_f\|_{L^{p_t}(d\sigma)L^{p_x}_x}\lesssim_{\vartheta,p_t}
 Z_{p_t}\|f\|_2$ also at $(2,\infty)$. At this pair Schur on any
sampled path costs $C\lambda^3 m_\lambda\log(1+m_T/m_\lambda)$ before the square
root, by integrating the level mass $\min(m_T,Cm_\lambda/u)$ for
$0<u<1$. Finite dense sampling recovers the spatial supremum.
For the finite pairs the time Lorentz estimate there implies
the ordinary norm by dyadic layering. Both $Z$ costs decrease
under restriction. Graph budgets and sources always use $dt$.

## Source cuts and recovery of all components

Fix a smooth spatial output $\Pi_\lambda=\pi(D_x/\lambda)$
supported on $1/2\le|\xi|/\lambda\le2$, in particular $P_j$.
It is independent of the sharp data projections. For any interval
$U\subseteq I$, $|U|\ge d_\lambda$, the local part of
[L6-04 (3)–(9)](L6-04-result.md) gives, on each half,
$$
 \|\Pi_\lambda G\|_{L^{p_t}(d\sigma)L^{p_x}_x(U^\iota)}
 \le C\|\Pi_\lambda G_*\|_{L^{p_t}(d\sigma)L^{p_x}_x(U^\iota)}
  + C Z_{p_t}\big((|p|+E)\sqrt{\mathcal I(U)}E_G(U)+F_G(U)\big).
                                                               \tag{O10}
$$
Here and below the set in this norm restricts graph time. To check
the constants take cells of length $d_\lambda$ enlarged by
$4d_\lambda$ each way and intersect with $U$ to give $W_m$ of length
between $d_\lambda$ and $9d_\lambda$. Freeze at
$v_x=s_j(\bar s,x)$, $A_x=e^{(j)}(\bar s,x)$, minimizing $\Lambda_j$
on $W_m$. The local $L^2$ mean uses
$d_\lambda^{-3}(1+|y-x|/d_\lambda)^{-12}dy$. Subtract the tangent
affine function at $v_x$ from the slope density $\varrho_q$,
calling the result $R$. The current
$\delta^\alpha_0 R-(q_{\rm t}-v_{x,{\rm t}})\partial_{q_\alpha}R$
is conserved by closure and the exact divergence equation. Its
time density is $(1/(2Q_p)+O(E))|q-v_x|^2$. The logarithmic
derivative of the weight is bounded by $12/d_\lambda$. Hence
propagation on $W_m$ costs a fixed constant and the slope
deviation in local mean is $O(\omega_m)$ with
$\omega_m=d_\lambda\Lambda_j(\bar s)$. Summing by parts the
differences of the projection products as in L6-04 (4) gives
$O((|p|+E)\omega_m)$ for the frame. This uses bounded total
variation of the transition coefficients from $\sum_l\|q_l\|_\infty$.
The windows have bounded overlap so
$\sum_m\omega_m^2\lesssim d_\lambda\int_U\Lambda_j^2
\lesssim\mathcal I(U)$.

In the conservative equation the time row is
$(-\varrho_q H_q^{0\beta}G_\beta,G_i)$, with source
$(-\varrho_q\mathbf D^\alpha G_\alpha,(dG)_{0i})$.
Freeze the time density by including its projected difference in
the unknown as in L6-04 (7). Then only spatial derivatives of
flux errors remain. At $v_x=0,A_x=I_4$ the time group in Fourier
variables is generated by $\mathrm i\left(\begin{smallmatrix}
0&\xi^T\\\xi&0\end{smallmatrix}\right)$.
On $1/4\le|\zeta|\le3$ the frozen flat time average has real
parts at least $\cos(3/16)$ on the two wave factors and one on
both stationary factors. The spatial multiplier is at least
$|\zeta|^2\cos(3/4)$. The inverse in L6-04 (8) is therefore
smooth there by small perturbation, and has a uniform integrable
kernel majorant after a smooth enlargement. Hold $v_x,A_x$ fixed
until evaluation. L6-04 (6), (9) give a cell error bounded in
$L^{p_x}$ by
$$
 C\lambda^{3/p_t}
 \big((|p|+E)\omega_m E_G(U)+F_G(W_m)\big).
$$
The observation mass per cell is at most $m_\lambda$ in the definition
of $Z_{p_t}$. Taking the square sum suffices for $p_t\ge2$,
since $\sum_m F_G(W_m)\lesssim F_G(U)$. At $p_t=2$ use
$\log(1+m_T/m_\lambda)\ge\log 2$. This proves (O10) with no band in $C$.

Now take $\mathfrak S$ to be the supremum of
$\|\Pi_\lambda G\|_{L^{p_t}(d\sigma)L^{p_x}_x}/(Z_{p_t}\mathcal E_U(G))$
over all positive-length closed subintervals of this fixed $I$,
all finite positive measures supported there and all locally $C^1$
forms up to the faces with finite energy and positive denominator.
Use a fixed finite list of the stated exponents. This is finite
by Bernstein and $m_T/m_\lambda\le 1+\lambda|I|$. On
$a_0\lambda|U|<1$ the direct bound is already $C_{a_0}$ by the
same covering on $U$. To test the need for both stationary
modes, on the plane take $G=(0,\lambda^{3/2}g(\lambda x))$
constant in time, with $g$ Schwartz, annular and divergence free,
$\pi(D_x)g\ne0$. On $[0,1]$ take $M=1$. The temporal curls and
divergence vanish and $E_G$ is constant in $\lambda$. Without
the spatial curls the $(2,\infty)$ estimate would bound a quantity
of size $\lambda^{3/2}$ by $C\lambda\sqrt{\log(1+\lambda)}$.
In fact $F_G$ is of order $\lambda$.

On longer intervals take either half of $U$ and $G_*$ from (O4).
By the flat convolution comparison of L2-04 (4) including the
two frame factors, the omitted frequencies obey
$$
 \|(1-\Pi_4)G_*(s)\|_2
 \le C(a_0^2+b_1^{-2}+\delta_p)E_G(U)
 \quad (s\in U^\iota).
$$
The flat spatial symbol vanishes quadratically and decays rapidly.
Choose an interior time $s$ in the half with
$\|d_x(G_*)_{\rm sp}(s)\|_2\le4 F_{G_*}(U^\iota)/|U|$ by $dt$
averaging, including zero integral. Set $w_1=\Pi_1(G_*)_0(s)$ in
the coordinate time row and
$\widehat w_0=-\mathrm i|\xi|^{-2}\xi\cdot
\widehat{\Pi_3(G_*)_{\rm sp}(s)}$ on the band, zero outside.
By $|\xi\wedge z|^2=|\xi|^2|z|^2-|\xi\cdot z|^2$ the in-band
transverse error is at most
$$
 \frac{4 F_{G_*}(U^\iota)}{a_0\lambda |U|}
 \le C(F_G(U)+\mathcal I(U)E_G(U)).
$$
The final $C$ is independent of the band. A prescribed face lacks
this averaging argument. In contrast (O9) works at every such
choice of $s$, even when $t_*\notin U$. For the data there,
$\|D_0^{-i}d\|_2\le C a_0^{-i} E_G(U)$ for $i=1,2$.
Apply (O3) from $s$ both ways to $R=G_*-d\psi_f$ with
$\mathcal L R=\mathcal L G_*-(\square_{\mathbf g}\psi_f,0)$.
Compact input support gives local $C^2$ of $\psi_f$, and (O8)
gives finite energy. In particular every curl of $G_*$ is kept.
With $\mathcal I(I)\le1$ the result of (O4), (O8)–(O9) is
$$
 \begin{aligned}
 \mathcal E_{U^\iota}(R)&\le C F_G(U)+\rho_* E_G(U),\\
 \rho_*&=C_b(a_0^2+b_1^{-2}+\delta_p+\mathcal I(I))
       +C_\vartheta\big(a_0^{-2}(E+\Delta_0)
       +a_0^{-1}(\Delta_0+\mathcal J+(\lambda/M)\mathcal J)\big).
 \end{aligned}                                                  \tag{O11}
$$
Here $C,C_b$ are independent of both band edges. The factors
depending on the smooth plateau multiply only the energy term.
Compare [L6-02 (C4)–(C8)](L6-02-transfer.md).

Cut a test interval into $n_s$ intervals $U$ of equal $F_G(U)$,
using equal lengths if the source vanishes. Accumulation is
continuous in $dt$, irrespective of observation atoms. Apply
(O10) on each half of a long piece with the scalar estimate after (O9)
and $\mathfrak S$ on $R$. Use Bernstein for both halves of short
pieces. The square of the ordinary mixed norm on a cover is at
most the sum of its squares for $p_t\ge2$, including closed faces.
After normalization and taking the supremum this gives
$$
 \mathfrak S\le C_{\rm band}\sqrt{2n_s}
   +C_S\big(\sqrt{2/n_s}+\sqrt{2n_s}\rho_*\big)\mathfrak S .
                                                               \tag{O12}
$$
The direct scalar observation costs only the first term since
$\|f\|_2\lesssim a_0^{-1}E_G(U)$. All constants multiplying
$\mathfrak S$ outside $\rho_*$ are band-independent.

Fix profiles for the chord and output, the finite exponents and
the preliminary small plane ball. Take $n_s$ so
$C_S\sqrt{2/n_s}\le1/6$. Take $a_0$ so
$2C_S C_b\sqrt{2n_s}a_0^2\le1/6$ and fix the plateau. Next choose
$\varepsilon,c_0>0$ small for L0–L6, the slope and Gram conditions
above and $\kappa\le a_0^2$. Require
$C_S\sqrt{2n_s}(\rho_*-2C_ba_0^2)\le1/6$ using
$\mathcal J\le(\lambda/M)\mathcal J\le c_0$ and
$\Delta_0\le c_0+c_0^2$. Decrease $\varepsilon$ and fix $\eta$
for (O5). These choices absorb at most half of $\mathfrak S$.
There are at most $2n_s$ scalar initializations per application
before taking the supremum. All use the original phases, and
(O11) charges each complete trace and wave error. Only the
observation is combined, so no source across a jump is posited.

## From the averaged columns to the positive sum

Use (O10) on $I$ for the actual columns with a refinement of its
error. At $2\le p_t\le3$ the local $L^2$ mean of $G_{\rm col}$,
viewed as a function of its center, costs at most
$$
 C\sum_{l\le j}\mu_l^{3/p_t} b_l(I)
 +C\lambda^{3/p_t}\sum_{l>j} b_l(I)
 \le C\lambda^{3/p_t}D_j(I)
$$
in $L^{p_x}_x$ by $|G_{\rm col}|\lesssim|\partial_xq|$,
Bernstein and convolution on the square. Its source mean costs
the same times $CB^2$ by the four-column formula. Thus the error
from L6-04 (6) carries
$\lambda^{3/p_t}D_j(I)((|p|+E)\omega_m+\mathcal I(W_m))$,
square summable in the cells after removing $\lambda^{3/p_t}D_j(I)$.
Use the second line of (O4) on the main term and the already
absorbed $\mathfrak S$ on each averaged column. Substituting
$E_{G_{\rm col}}(I)\lesssim D_j(I)$ directly in (O10) would fail
as $j\to\infty$ for a fixed nonzero field.

Freeze the outside matrices in $w,\Theta,\partial q$ **inside**
$\Pi_\lambda$ at $A_x,v_x$. The projection error gains the same
$(|p|+E)\omega_m$ by local Cauchy–Schwarz. Invert the three
spatial derivatives with $-\mathrm i\zeta_i/|\zeta|^2$,
$\zeta=\xi/\lambda$, smoothly enlarged on the annulus, to obtain
$\lambda q$ including its time component. For $|I|<d_\lambda$
use [L6-04 (18)](L6-04-result.md) and Bernstein. The slice bound
there follows on low slope inputs by one spatial derivative of
$C(q,\mathsf E)\partial_x s_j$, with
$\|\partial_x C\|_3\lesssim1$, and by absolute summation in
$L^2$ on high inputs. Interpolating that slice bound with the
$(3,6)$ observation using weight $3/p_t$ on the latter also gives
the ordinary mixed norm for $p_t>3$. All constants can therefore
serve $(2,\infty)$, $(3,6)$ and the finite list
$1/p_t\in\{7,8,9,11,12,13\}/28$, $1/p_x=1/2-1/p_t$.

With $V_j=(G_{\rm col},w,\Theta,\partial q,\lambda q)$, ordinary
time on $I$ gives $m_\lambda\le\min(|I|,\lambda^{-1})$ and
$$
 \begin{aligned}
 \|P_j V_j\|_{L^2_I L^\infty_x}
 &\lesssim\lambda\sqrt{\log(1+\lambda|I|)}D_j(I),\\
 \|P_j V_j\|_{L^{p_t}_I L^{p_x}_x}
 &\lesssim_{p_t}\lambda^{2/p_t}\min(1,\lambda|I|)^{1/p_t}D_j(I)
 \quad(2<p_t<\infty).
 \end{aligned}                                                  \tag{O13}
$$
The same estimates for $P_jG$ use $\mathcal E_I(G)$ for any
admissible form. At $j=0$ use fixed-scale Bernstein with cost
$C|I|^{1/p_t}$ on $\sum_l b_l(I)$, or on
$\mathcal E_I(G)$. No annular inverse acts on the ball.

For (O1), $\mathcal J_k(K)=\int_K\Lambda_k^2/M\lesssim X$ for
all $k$ by the convolution above. At fixed $j,k$ cut $K$ by
increments $c_0\le1$ of the additive charge
$$
 U(I)+V(I)+\mathcal I(I),\qquad
 U(I)=M^2|I|/\lambda,\qquad V(I)=(\lambda/M)\mathcal J_k(I).
$$
The length term makes accumulation strictly increasing. Every
piece satisfies (O6), since $D^2=U(I)V(I)$ and
$MP_M/\lambda=M/\lambda+U(I)\le2$. The number of pieces is at
most $1+c_0^{-1}(X+U(K)+V(K))$, including one concentrated burst
or any number of separated bursts. For $y=(\lambda^2 X/h)^{1/3}$
the choices and bounds are

| Case | Coarse scale | Upper bound for $U(K)+V(K)$ |
|---|---|---|
| $y<1$, including $X=0$ | $M=1$ | $C h/\lambda$ |
| $1\le y<\lambda$ | $y/2<M\le y$ dyadic | $C(\lambda h)^{1/3}X^{2/3}$ |
| $y\ge\lambda$ | $M=\lambda$ | $C X$ |

The last case uses $\lambda h\le X$. This proves (O1) with no
multiplicity requirement on $k(j)$. As a check, balancing instead
against $\mathcal J_k(K)$ as in [L7-04 (4)–(5)](L7-04-result.md)
gives a ratio $2^{3k-2j}h/\mathcal J_k(K)$ increasing by factors
$4$ to $16$. An interior last ratio at most one lies in $(1/16,1]$,
allowing at most two $j$ per $k$. That refinement is unnecessary
for (L12.2).

Add $p_t$-th powers in (O13) to get the finite-pair cost
$\lambda^{2/p_t}\min(N_j,\lambda h)^{1/p_t}$ on $D_j(K)$ or
$\mathcal E_K(G)$. This is at most
$C\lambda^{7/(3p_t)}h^{1/(3p_t)}
\min(1,(\lambda h)^{2/(3p_t)})$ by (O1).
For the mass divide the $\lambda q$ row by $\lambda$ before
squaring. The cuts have disjoint interiors and $dt$ ignores
shared faces. Concavity gives
$$
 \lambda\|q_j\|_{L^2_K L^\infty_x}^2
 \le C\lambda^{-\theta} c_j(K)^2 N_j
             \log(1+\lambda h/N_j),\qquad
 \theta=2\gamma-1=1/3+2\Delta .
$$
For the constant term of (O1) use
$\lambda^{-\theta}\log(1+\lambda h)\lesssim h^\theta$
uniformly for $1/3\le\theta\le1/2$. For the excess use
$\log(1+\lambda h)\lesssim1+j$. The ball costs $Ch b_0(K)^2$.
Consequently
$$
 \begin{aligned}
 X &\le C h^\theta H_\gamma(J)^2+
 C h^{1/3}X^{2/3}\sum_{j\ge1}(1+j)2^{-2\Delta j}c_j(K)^2\\
 &\le C_3' h^\theta e^2+C_\Delta h^{1/3}X^{2/3} e^2,
 \qquad C_\Delta\lesssim1+\Delta^{-1}.                        \tag{O14}
 \end{aligned}
$$
This uses (O5) and $\sup_{u\ge0}u e^{-2(\log 2)\Delta u}
\lesssim\Delta^{-1}$. Young with powers $3/2,3$ absorbs $X/2$
at price $C C_\Delta^3 h e^6$. Take $\varepsilon_*$ small so
$C C_\Delta^3\varepsilon_*^4\le1$, $C_E\varepsilon_*\le\varepsilon/2$,
$\varepsilon_*<\varepsilon$ and
$C_X\varepsilon_*^2\le\eta/2$ with $C_X=2(C_3'+1)$.
Here $h\le h^\theta$. We get
$$
 E\le\varepsilon/2,\qquad \mathcal I(K)\le C_X h^\theta e^2
 \quad\text{for all }K\subseteq J.
$$
For each fixed smooth solution the two bootstrap quantities
are continuous as the free face moves, by $C_tH^\infty$ and
Bernstein, and start at $e,0$. Strict improvement excludes a
first exit. The choices also give $Q(P)\ge3Q_p/4$. Arbitrarily
nested $K$ require no reinitialization of the global energy.

## Independent check of the smooth restart

Only order three is needed to apply the local existence statement
again. Here is a check from L0 and L1 alone. Write
$W=\mathbf D\Theta$, $Y=\mathbf D W$, and take the one-forms
$G_{abc,\nu}=Y_{\nu\alpha\beta\chi}e_a^\alpha e_b^\beta e_c^\chi$.
Codazzi gives
$\square_{\mathbf g}\Theta_{\beta\chi}
=[\mathbf D^\mu,\mathbf D_\beta]\Theta_{\mu\chi}$.
On commuting one more derivative the terms in
$\square_{\mathbf g}W$ are contractions of
$\mathbf D\mathbf R$ with $\Theta$ and of $\mathbf R$ with $W$.
Indeed the commutator of the wave operator with $\mathbf D_\alpha$
is $\mathbf D^\mu[\mathbf D_\mu,\mathbf D_\alpha]+
[\mathbf D^\mu,\mathbf D_\alpha]\mathbf D_\mu$, including the
curvature on the added index. The curl of $\mathbf D W$ costs
$C|\mathbf R||W|$ before frame differentiation. Gauss, including
$\mathbf{Ric}_{LL}=-H_q(\Theta(L,\cdot),\Theta(L,\cdot))$ on
exact null directions, gives
$$
 |\mathcal L G|\lesssim B^2 |Y|+|\Theta|^2|W|.
$$
All tensor norms here are positive. Only the three contracted
slots differentiate frame vectors.

Use the solved row and $\mathbf\Gamma=U_q\otimes\partial q$.
The terms of $Y$ have bounded coefficients multiplying spatial
derivatives of $q$ of orders $(3),(2,1),(1,1,1)$. Its entries
with first three indices spatial have leading term
$a_q\partial_{ijk}q_\chi$ for every $\chi$. Integration by parts
and Hölder give
$\|\partial_xq\|_6^2\lesssim\|q\|_\infty\|\partial_x^2q\|_3$ and
$\|\partial_x^2q\|_3^2\lesssim\|\partial_xq\|_6\|\partial_x^3q\|_2$
by testing the gradients against their fifth and second powers
in magnitude, respectively. Hence the last two product costs
in $L^2$ are $O((E+E^2)\|\partial_x^3 q\|_2)$. Fix the preliminary
$\varepsilon$ small for this order-three comparison. Then
$\|Y\|_2\simeq\|G\|_2\simeq\|\partial_x^3 q\|_2$.

The other source consists of spatial derivative orders $(2,1,1)$
or $(1,1,1,1)$. On ordering their input frequencies
$\mu_{k_1}\ge\mu_{k_2}\ge\cdots$, the product of derivative powers
is at most $\mu_{k_1}^2\mu_{k_2}\mu_{k_3}$. Put the top input
in $L^2$, sum the optional fourth in $L^\infty$ at cost $CE$ and
obtain
$$
 \||\Theta|^2|W|\|_2\lesssim
 \sum_l\mu_l^3\|q_l\|_2
 \left(\sum_{i\le l}2^{-(l-i)/2}\sqrt{\mu_i}\|q_i\|_\infty\right)^2
 \lesssim B^2\|q\|_{H^3}.
$$
This includes the ball and uses no frequency condition on the
output. Sum the stress energies for $G$ and $q$,
$\mathcal L q=0$. The mass is comparable to $\|q\|_{H^3}^2$
and its absolute derivative costs $C B^2$ times that mass.
Thus $\sup_J\|q\|_{H^3}\le C_3\|v\|_{H^3}$ with fixed $C_3$
under (O5) and the bootstrap.

By [L9-01 (C10), Restart and translation](L9-01-construction.md)
the actual height and slope at a time within
$c_* /(2(1+C_3\|v\|_{H^3}))$ of a putative maximal endpoint at
distance at most one give a local solution crossing it. The
coefficient ball and uniqueness on the overlap apply in both
directions. The restart length may shrink with the smooth data.
All estimates on the extended interval run from the original
face. No factor grows with the number of local constructions.
This proves the claimed two lines on both closed halves with
one lower threshold, independent of higher norms, tails and mesh.

## Short concentration on any allowed plane

Choose a fixed real Schwartz function $g$ supported in Fourier
space on an annulus with $\pi(D_x)g\ne0$ for the $P_j$ profile.
Prescribe a zero perturbation height and velocity
$d\lambda^{-\delta}g(\lambda x)$, $0<d\ll1$ fixed independently
of $\lambda$. Then $e\simeq d$, whereas
$\|v\|_{H^3}\simeq d\lambda^{3-r}$. In the same normalized
coordinates first solve with unscaled velocity
$d\lambda^{-\delta}g(x)$ by L9-04 (1). On a fixed time interval
the slope $\bar q$ has $H^3$ norm $O(d\lambda^{-\delta})$.
The solved row bounds $\partial_t\bar q$ in $L^2$ by the same
quantity. Thus by unit-frequency Bernstein,
$\|\pi(D_x)\bar q(t)\|_\infty\gtrsim d\lambda^{-\delta}$
for $0\le t\le c$ with a uniform small $c>0$.
Dilation of the perturbation height by
$\lambda^{-1}\bar F(\lambda t,\lambda x)$ preserves the exact
equation, the plane and the tilt. Its slope agrees with the
continued solution by local uniqueness. On $K=[0,c/\lambda]$
the one output $j$ gives
$$
 \mathcal I(K)\ge\lambda\|P_jq\|_{L^2_K L^\infty_x}^2
 \gtrsim d^2\lambda^{-2\delta}\simeq h^{2\gamma-1}e^2 .
$$
Hence there is no extra uniform positive power of $h$ in the
conclusion, even for compatible data on one annulus.

**Boundary.** This derivation uses no comparison between distinct
graphs. The remaining lines of (L12.1) and the rough physical
theorem require the other parts of the audit. At $\Delta=0$
the first unsupported step here would be the uniform bound on
$(1+j)2^{-2\Delta j}$ in (O14). The strict calculation gives no
endpoint conclusion. For manuscript review retain in particular
the uniform smooth paired comparison in (O8), the two stationary
modes in (O10), and the band-independent source constant in (O11).

## Local versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L12.md) | (L12.1)–(L12.2), item 1 | 2B72244F02A4 |
| [Conventions](../notes/notation.md) | Plane chart, measures, blocks | F19C3033D2F3 |
| [Frame](L0-01-geometry.md) | (G1)–(G7) | C4F7A45D3F07 |
| [Source](L0-02-energy.md) | (E1), (E6)–(E11) | 69B891CCC577 |
| [L0](L0-04-result.md) | (1)–(2), (5)–(8) | D3AA92EC7352 |
| [Current](L1-01-current.md) | (C1)–(C7) | 5E965E162F25 |
| [Reconstruction](L1-02-reconstruction.md) | (B1)–(B4), (B9)–(B13) | 3A8E1E07937E |
| [L1](L1-04-result.md) | (1)–(4), (11) | C6F2E0B6C6CA |
| [Chord profiles](L2.md) | A–B | 585378C78709 |
| [L2](L2-04-result.md) | (1)–(10), reassembly after (6) | D13B131FD99B |
| [L3](L3-04-result.md) | Choice zero, (1), (4)–(10) | 47582C77F0D3 |
| [L4](L4-04-result.md) | (1)–(3), (7)–(11) | 490EEDC2A1A4 |
| [Trace and error](L4-02-error.md) | (B3)–(B9) | 340891FE77CE |
| [L5](L5-04-result.md) | (1)–(9), full angular input | 4EC3D07D5F48 |
| [L6](L6-04-result.md) | (1)–(19), ordinary mixed norms | 314073B00788 |
| [Transfer](L6-02-transfer.md) | (C1)–(C8) | 875EDD822692 |
| [Recovery check](L6-03-audit.md) | (R1)–(R6) | 85E5218E619F |
| [L7](L7-04-result.md) | (2)–(8), unweighted strict range | 8BC8E2A85622 |
| [Local construction](L9-01-construction.md) | (C10), Restart and translation | 97745D9A1C3D |
| [L9](L9-04-result.md) | (1) and local coefficient ball | D3BEFDE71535 |
| [Shared arithmetic](../../tools/scales.py) | Powers at $s=65/24$, $\sigma=1/2$ | 3C2D7010F297 |
