# L51-01 · Counting optical intervals and summing the observations

27 December 2026 · [Card](L51.md) · [Edition 09](../review/2026-12-27-publication-09-final/main.tex)

Both counts in L51 follow on the given graph. The common interval in
the crossing argument must stay fixed as the output varies. The coarse
mass at the fixed cutoff must remain visible for the short comparisons.
I derived the estimates from edition 09 before checking the later uses.
The tests below are internal to this derivation. Fresh review of the
integrated article remains separate.

## Hypotheses and a direct test

Use [§2, lines 34–76 and 156–232](../review/2026-12-27-publication-09-final/sections/geometry.tex).
The graph is smooth and exact with $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C(J,H^\infty)$ in the slice-preserving chart (2.2),
$0<|J|\le1$, $5/3\le r=1+\gamma\le7/4$. Assume temporarily
$$
 E=\sup_J\|q\|_{H^r}\le\varepsilon,\qquad \mathcal I(q,J)\le1.
$$
The bound $\sum_l d_l(t)\lesssim E$, $d_l=\|P_l q(t)\|_\infty$,
puts $q$ and every $v=\mathsf S_kq$ in the ball of (2.3), so
$Q(p+C_p^Tv)\ge3Q_p/4$, also at $v=q$. Keep the shift in
$\partial_t=nT+\beta_{\rm sh}$. The graph volume is
$\varrho_q\,dt\,dx=n\,dt\,d\mu_g$. Use positive component norms
and $dt,dx$ below. All constants are uniform in the admissible planes,
orders in the stated range, higher norms, faces and frequencies for
fixed $A_1,q_1$, profiles and the finite list of exponents below.

Fix a **closed subinterval** $K\subseteq J$ of length $d>0$ and any
measurable $S'\subseteq K$ of length $d'$. Write $\mu_l=2^l$,
$$
 X_l=\mu_l\|P_lq\|_{L^2_KL^\infty_x}^2,\qquad
 X=\sum_{l\ge0} X_l=\mathcal I(q,K),\qquad
 c_j(K)=\mu_j^\gamma\mathfrak D_j(K).
$$
By [§4, lines 294–303](../review/2026-12-27-publication-09-final/sections/sources.tex)
and [§6, lines 12–45, 621–630](../review/2026-12-27-publication-09-final/sections/propagation.tex),
$\mathfrak D_j(K)=\sum_l\min(1,\mu_l/\mu_j)b_l(K)$ includes
$\mu_l\sup_K\|P_lq\|_2$ and all four derivative suprema in $b_l$.
The kernel for $c_j$ on $\mu_l^\gamma b_l$ has tails
$2^{-(1-\gamma)(j-l)}$ for $l\le j$ and $2^{-\gamma(l-j)}$
for $l>j$. Thus for either original face $t_0$ of $J$,
$$
 \begin{aligned}
 \|c(K)\|_{\ell^2}&\lesssim H_{\gamma,1}(K)
     \le H_{\gamma,1}(J)\lesssim e,\qquad e=\|q(t_0)\|_{H^r},\\
 c_j(K)&\le c_j(J)\lesssim C_j,\qquad
 C_j^2=\sum_{l\ge0}2^{-|j-l|/4}\mu_l^{2r}\|P_lq(t_0)\|_2^2,
 \qquad \|C\|_{\ell^2}\lesssim e .
 \end{aligned}                                                    \tag{1}
$$
Here the centered weights in §6 have margin at least $1/8$.
The suprema precede summation. No new small trace is required on $K$.

First, mixed Hölder in time and Bernstein in space give
$\|P_jq\|_{L^{1/a}_{S'}L^z_x}\lesssim(d')^a\lambda^{3a-r} C_j$
for $\lambda=\mu_j$, $a+1/z=1/2$. At $a=1/2$ this costs
$d\lambda^{4-2r} C_j^2$ for $X_j$. The power $4-2r>0$ prevents
summation from (1). The same test for a projected one-form costs
$(d')^a\lambda^{3a}\sup_K\|G\|_2$. This suffices at short times.

## Choosing the pieces

For $j\ge1$, $0\le k\le j$, take $M=2^k$ and
$\Lambda_k=\sum_l\min(M,\mu_l)d_l$. For a closed interval $I$
of length $h$ put
$$
 \mathcal J_k(I)=M^{-1}\int_I\Lambda_k^2\,dt,\quad
 U(I)=M^2 h/\lambda,\quad \mathcal V(I)=\lambda\mathcal J_k(I)/M .
$$
Keep the scale constant in (8.1) fixed at $2$ and the bound in
(10.1) fixed at $1$. Fix the output profile and the time reciprocals
$a=1/2,1/3$ and $i/28$ for $i=7,8,9,11,12,13$.
Inside [§11, lines 420–480](../review/2026-12-27-publication-09-final/sections/transfer.tex)
choose the source subdivision first, then the broad band
$0<b_0<1/4$, $b_1>4$ and its smooth plateau. Only then take the
smallness thresholds for the graph and budgets. In particular impose
$C_\vartheta(E+D)\le b_0^2$ in [§9, lines 187–215](../review/2026-12-27-publication-09-final/sections/waves.tex).
Take the minimum threshold over this finite family and §§2–10
including the margin in (1). Choose $\varepsilon$ and the cutting
allowance $0<c_*\le1$ below the resulting bounds. These choices
do not use $j,k,d$ or the sign of propagation.

From either end of $K$ cut successive masses $c_*$ in
$$
 \left(M^2/\lambda+\lambda\Lambda_k^2/M^2+B^2\right)dt,
 \qquad B^2=\sum_{l\ge0}\mu_l d_l^2 .
$$
The accumulation is continuous and strictly increasing in length.
Take closed pieces with disjoint interiors, including a positive
remainder only. Thus
$$
 N_{j,k}=\left\lceil\frac{U(K)+\mathcal V(K)+X}{c_*}\right\rceil
 \le1+c_*^{-1}\left(M^2d/\lambda+\lambda\mathcal J_k(K)/M+X\right).
                                                                    \tag{2}
$$
For each such $I$,
$$
 D^2=M h\mathcal J_k(I)=U(I)\mathcal V(I),\quad D\le c_*/2,\quad
 \mathcal V(I),\mathcal I(q,I)\le c_*,\quad
 \frac{M\mathcal P_M}{\lambda}=\frac M\lambda+U(I)\le2,
 \qquad \mathcal P_M=1+Mh .
$$
In particular $\lambda\ge\max(2,M)$ and $m_*=\lambda/\mathcal P_M\ge M/2$.
The aperture $\min(1,(\lambda h)^{-1/2})$ has transverse radius
$\max(\lambda^{-1},\sqrt{h/\lambda})\le M^{-1}$. The scale constraint
is independent of smallness of the other three costs. These are
[§7, lines 77–111](../review/2026-12-27-publication-09-final/sections/rays.tex),
[§8, lines 12–26](../review/2026-12-27-publication-09-final/sections/operators.tex),
[§10, lines 3–13](../review/2026-12-27-publication-09-final/sections/dispersion.tex)
and [§11, lines 12–53](../review/2026-12-27-publication-09-final/sections/transfer.tex).

Choose one $t_*\in I^\circ$ with $h\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$,
valid for all initial points and directions. At zero integral every
interior time works. For $v=d\mathsf S_kF$ take the future optical family
of $\mathbf g_v$ with $u(t_*,x,\omega)=x\cdot\omega$,
$L'_v=H_vdu$, $b_v^{-1}=-T_vu$, $L_v=b_vL'_v=T_v+N_v$.
By [§7, lines 158–178, 391–451](../review/2026-12-27-publication-09-final/sections/rays.tex),
$n_v=1+O(E)$, $b_v=1+O(E+D)$. Use
$$
 \Phi_\epsilon=\epsilon\rho\,\widetilde u(t,x,\epsilon\xi/\rho),
 \quad \widetilde u=u+(F-\mathsf S_k F)(\ell+v)(L'_v),
 \quad \rho=|\xi|,\quad \epsilon=\pm1 .
$$
The data time $s\in I$ can be chosen on either half. It leaves $t_*$
and the original bounds unchanged even on restrictions. The correction
is present already at launch. Section 9, lines 268–281, charges the
full leaked energy and integrated error in both directions, including
the spatial ball. Different pieces can have different wave families.

For clarity, [§9, lines 9–39](../review/2026-12-27-publication-09-final/sections/waves.tex)
uses $\lambda^{-1}(2\pi)^{-3/2}d\xi$ with $d\xi=\rho^2d\rho\,d\omega$,
and $\ell^2_\epsilon L^2_\xi$ data. After a first derivative, or
multiplication by $\lambda$, the amplitude on $\rho\simeq\lambda$
is $O(1)$. On a cap of aperture $\theta$ the row bound by
Cauchy–Schwarz is $C\lambda^{3/2}\theta$ times the input norm,
from volume $O(\lambda^3\theta^2)$. The angular sum in
[§10, lines 24–29, 165–206](../review/2026-12-27-publication-09-final/sections/dispersion.tex)
uses the same sign in the row and adjoint. Two radial integrations
and the angular strip bound yield, for $S_0=|t-s|+|x-y|>0$,
$$
 C\lambda^3\sum_{l\ge0}2^{-2l}\min(1,2^l/(\lambda S_0))
 \lesssim\lambda^3/(1+\lambda S_0).
$$
At coincidence use the volume. Add the two sign estimates after this
step. No inter-piece angular orthogonality or characteristic flux
estimate is needed. The coarse current against $L_v$ would carry
$n_v\,dt\,d\mu_{\gamma_{AB}}$ by §7. The corrected phase need not
be null for the exact metric. The comparison here uses the spacelike
one-form energy [§3, lines 27–34](../review/2026-12-27-publication-09-final/sections/energy.tex).

## Fixed and optimized cutoffs

The exact identity
$M^{-1/2}\Lambda_k=\sum_l2^{-|k-l|/2}\sqrt{\mu_l}d_l$
in [§7, lines 68–75](../review/2026-12-27-publication-09-final/sections/rays.tex)
gives by positivity and weighted Cauchy–Schwarz
$$
 X_k\le \mathcal J_k(K)\lesssim\sum_l2^{-|k-l|/2}X_l,\qquad
 \sum_k\mathcal J_k(K)\simeq X.                                    \tag{3}
$$
First take $k_j=\lfloor2j/3\rfloor$. Then
$\lambda^{2/3}/2<M\le\lambda^{2/3}$. Equation (2) yields
$$
 N_{j,k_j}\lesssim1+\lambda^{1/3}(d+\mathcal J_{k_j}(K)).            \tag{4}
$$
Here $X\le1$ was used only for the additive $X$ in (2).

For optimization, if $X=0$ take $k=0$, $R_j=0$. Otherwise all
$\mathcal J_k(K)>0$. Put $H_k=2^{3k}d/\mathcal J_k(K)$.
Since $\Lambda_k\le\Lambda_{k+1}\le2\Lambda_k$,
$\mathcal J_{k+1}/\mathcal J_k\in[1/2,2]$ and $H_{k+1}/H_k\in[4,16]$.
Take the last $k\le j$ with $H_k\le4^j$ if it exists.

* If none exists, $k=0$ gives $\mathcal V(K)<U(K)=d/\lambda$.
* If $k=j$, $U(K)=\lambda d\le\mathcal V(K)=\mathcal J_j(K)\lesssim X$.
  This includes equality. In both cases take $R_j=0$.
* Otherwise $0\le k<j$ and $H_k\le4^j<H_{k+1}\le16H_k$.
  Hence $U(K)\le\mathcal V(K)<16U(K)$. Both costs are controlled by
  $C(U(K)\mathcal V(K)^2)^{1/3}=C\lambda^{1/3}R_j$ with
  $R_j=d^{1/3}\mathcal J_k(K)^{2/3}$.

The half-open range contains at most two powers $4^j$ for each $k$.
The upper endpoint belongs to the next crossing. Thus
$$
 \begin{aligned}
 \sum_{j\ge1}R_j^{3/2}&\le 2 d^{1/2}\sum_k\mathcal J_k(K)
                          \lesssim d^{1/2}X,\\
 N_j=N_{j,k(j,K)}&\lesssim1+\lambda^{1/3}R_j
                        \lesssim1+(\lambda d)^{1/3}.
 \end{aligned}                                                     \tag{5}
$$
This proves the requested $\ell^{3/2}$ estimate. The multiplicity
argument concerns only the third case. The zero choices may repeat.

## Restrictions and summation

Take a fixed smooth output $\Pi=\pi(D_x/\lambda)$ supported on
$1/2\le|\xi|/\lambda\le2$, including $P_j$. Use the following pairs
$(Y,A_K)$ from [§11, lines 12–53](../review/2026-12-27-publication-09-final/sections/transfer.tex),
$$
 \begin{aligned}
 Y=V_j&=\big((\Theta(\cdot,e_b))_{b=0}^3,w,\Theta,\partial_{t,x}q,\lambda q\big),
 &A_K&=\mathfrak D_j(K),\\
 Y&=G,
 &A_K&=\mathcal E_K(G)=\sup_K\|G\|_2+
             \|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_KL^2_x}.
 \end{aligned}
$$
Here $G$ is a locally $C^1$ complex one-form through the faces of $K$,
of finite indicated norm and unrestricted input support. In either
case $A_I\le A_K$. For either count let $N$ be its actual value.
Closed piece overlaps have time measure zero, and $d_I'=|S'\cap I|$
satisfies $\sum_I d_I'=d'$. Sum only the original fields. By §11
and [§10, lines 143–151](../review/2026-12-27-publication-09-final/sections/dispersion.tex),
$$
 \begin{aligned}
 \|\Pi Y\|_{L^2_{S'}L^\infty_x}^2
  &\lesssim\lambda^2 A_K^2\sum_I\log(1+\lambda d_I')
    \le\lambda^2 A_K^2 N\log(1+\lambda d'/N),\\
 \|\Pi Y\|_{L^{1/a}_{S'}L^z_x}
  &\lesssim\lambda^{2a}A_K
         \left(\sum_I\min(1,\lambda d_I')\right)^a
    \le\lambda^{2a}\min(N,\lambda d')^a A_K,\quad 0<a<1/2 .
 \end{aligned}                                                     \tag{6}
$$
The first line uses concavity. The second sums ordinary $1/a$ powers
before taking the root. Both estimates vanish at $d'=0$. The first
factor $N\log(1+\lambda d'/N)$ increases with $N$ by
$\log(1+x)\ge x/(1+x)$. The count itself still uses the whole $K$.
At $j=0$ use $P_0$, $\lambda=1$ and cost $(d')^a A_K$ for both
rows by [§11, lines 641–650](../review/2026-12-27-publication-09-final/sections/transfer.tex).

Taking $S'=K$ and dividing the last row of $P_jV_j$ by $\lambda$ gives
$$
 X_j\lesssim\lambda^{3-2r} c_j(K)^2 N\log(1+\lambda d/N),
 \qquad X_0\lesssim d\, b_0(K)^2 .                                \tag{7}
$$
Use (1) for the requested $C_j$ bound. At $\gamma=2/3$,
(4) and (7) in particular give, before strict improvement,
$$
 X_j\lesssim(1+j)c_j(K)^2
      \big(\lambda^{-1/3}+d+\mathcal J_{\lfloor2j/3\rfloor}(K)\big).   \tag{8}
$$
This includes the ball by the separate bound. For arbitrary output
sets $U\subseteq\{0,1,\ldots\}$ put $\vartheta=2r-3$, $\Delta=r-5/3$.
With (5), $\log(1+\lambda d/N)\le\log(1+\lambda d)\lesssim1+j$,
and Hölder against $R$ on $U$ one gets
$$
 \sum_{j\in U}X_j\lesssim
 \sum_{j\in U}\mu_j^{-\vartheta}\log(1+\mu_jd)C_j^2+
 d^{1/3} X^{2/3}
 \|(\sqrt{1+j}\,\mu_j^{-\Delta} C_j)_{j\in U}\|_{\ell^6}^2 .         \tag{9}
$$
Here $\log(1+d)\simeq d$ at the ball. The full $X$ remains on the
right, since the coarse masses use all inputs. The constant part
retains its logarithm even when only a tail is observed.

For $a<1/2$, (5) and (6) on $K$ give cost $W_j(a) A_K$ with
$$
 W_j(a)=d^{a/3}\min(1,(\mu_jd)^{2a/3})\mu_j^{7a/3}.                 \tag{10}
$$
Indeed $\min(1+y^{1/3},y)\lesssim y^{1/3}\min(1,y^{2/3})$
at $y=\mu_jd$. Also $W_0(a)=d^a$. For the fixed fields
$Z=\Theta(\cdot,e_b),w,\Theta,\partial_{t,x}q$ this gives
$$
 \|Z\|_{L^{1/a}_K L^z_x}\lesssim_a d^{a/3}H_{\gamma,1}(K)
 \qquad(\gamma\ge7a/3,\quad 0<a<1/2,\quad 1/z=1/2-a).              \tag{11}
$$
For a single additional exponent take its own §11 threshold.
Strict inequality permits absolute summation with a gap cost.
At equality use $\|Z(t)\|_z^2\lesssim_z\sum_j\|P_jZ(t)\|_z^2$
and the triangle inequality in $L^{1/(2a)}_K$, then (1).
For the spatial inequality telescope $\|\mathsf S_j Z\|_z^z$
starting with the ball. For $j\ge1$ the integrated quadratic
remainder is $O_z(\|Z\|_z^{z-2}\|P_j Z\|_z^2)$ by Hölder and
uniform cutoff bounds. Write $P_j Z$ in the linear term as
$\mu_j^{-1}$ times a divergence using the enlarged annular inverse
gradient. Moving the derivative to
$|\mathsf S_{j-1} Z|^{z-2}\mathsf S_{j-1} Z$ costs at most
$$
 C_z\|Z\|_z^{z-2}\|P_j Z\|_z\sum_{l<j}2^{l-j}\|P_l Z\|_z .
$$
Apply sequence convolution, let $\mathsf S_j Z\to Z$ in $L^z$,
then divide for $\|Z\|_z>0$. These operations follow by spatial
approximation since all listed fields belong to $L^2\cap L^\infty$
on each smooth slice by (5.1)–(5.3) and bounded frame coefficients.
The ball uses bounded convolution. There is no such decaying
$c_j$ factor for general $G$. For $q$ itself first divide by $\mu_j$.
At $a=1/3$ the differentiated block cost still has a positive power
$7/9-\gamma$, in particular $1/9$ at equality in the slope order.

## Checks against the modules and later applications

* [L25, lines 174–227, 289–319, 335–378](../tex/counting.tex)
  and [L36, lines 94–146](L36-05-result.md) agree at optical weight
  $1/2$. Equation (6) uses only the ordinary time result of §11.
  Equation (9) retains the output restriction needed in
  [completion, lines 206–280, 506–529](../tex/completion.tex).
  The sharper local $c_j(K)$ in (7) permits a change of order there.
* [Higher energy, lines 420–449, 553–623](../tex/higher.tex)
  uses $W_j(a)/\mu_j$ after derivative inversion. The ordered
  reciprocals $(11,8,9)/28$ sum to one and the spatial reciprocals
  sum to $1/2$. The powers after inversion on the highest input and
  extracting $d^\Delta$ on each graph input are $-1/12,0,1/12$.
  [Jacobi, lines 153–217](../tex/jacobi.tex) starts at $(8,8,12)/28$
  and moves $1/28$ from highest to lowest. This uses exactly the six
  listed multiples of $1/28$ and yields $2^{-(\max-\min)/12}$.
  In both cases $2a/3\ge\Delta$ on the graph inputs, giving total
  $d^{1/3+2\Delta}$. The Jacobi ball for a primitive needs its own
  $L^6_x$ estimate. Equation (6) applies to its differential.
* [Short comparisons, lines 455–598](../tex/uniqueness.tex) use
  (1), (3), (8) on smooth segments of length $d\le(1+m)^{-1}$ at
  $r=5/3$. For $2/3<\alpha<1<\beta<3\alpha/2$,
  $Y_*=\max_{n\le\alpha m}(1+n)X_n$ and $l\le\beta m$, (3) gives
  $\mathcal J_{\lfloor2l/3\rfloor}\lesssim
  Y_* /(1+l)+2^{-(\alpha-2\beta/3)m/2}X$.
  Use $1+l\lesssim(1+n)(1+|n-\lfloor2l/3\rfloor|)$ below the split.
  Hence $X_l\lesssim c_l^2(1+Y_*)$ there. Replacing this coarse
  mass by $X$ too early would leave $(1+l)X$. These estimates
  require neither a sixth-power competitor norm nor a rough optical
  construction.

## Countertests and limits

1. On any admissible plane $q=0$. Choosing $M=\lambda$, $h=1$
   gives $D=\mathcal V=\mathcal I=0$ but $M\mathcal P_M/\lambda=1+\lambda$.
   Cutting by the first cost is essential for this scale choice.
   Conversely optimization chooses $M=1$ and $O(1)$ pieces. If $K$
   were an arbitrary closed set, a union of arbitrarily many disjoint
   intervals of fixed total length would contradict that partition
   bound. The measurable observation set in (6) has no such restriction.
2. For scalar sizes concentrated at $k\in4\mathbb N$, $k>0$, set
   $j_0=7k/4$, $d_k=2^{k-j_0}$, other $d_l=0$ on $K$.
   Then $X=d\,2^{-k/2}$, $\mathcal J_k=X$, $\mathcal J_{k+1}=X/2$,
   $H_k=4^{j_0}$ and $H_{k+1}=4^{j_0+2}$. Outputs $j_0,j_0+1$
   share $k$, while $j_0+2$ moves to $k+1$. Counting the upper
   endpoint twice would give three outputs. Replacing the constant
   profile by one pulse or many separated smooth pulses of identical
   total squared integral leaves every count unchanged, though the
   cuts move. This tests the numerical count only.
3. For a wave test on the exact horizontal plane let
   $\psi=\lambda^{-1}(2\pi)^{-3/2}\int
   e^{\mathrm i(x\cdot\xi-\epsilon(t-t_*)|\xi|)}f(\xi)\,d\xi$ and
   $G=d\psi$. Then $\mathfrak L G=0$ and $\mathcal E_K(G)\simeq1$
   for unit $L^2_\xi$ data in a narrow fixed radial band near
   $|\xi|/\lambda=1$. Take a nonnegative smooth bump of angular
   aperture $\theta=c\min(1,(\lambda d)^{-1/2})$ about $\omega_0$,
   of $L^1_\xi$ size comparable to $\lambda^{3/2}\theta$.
   The block symbol is positive and bounded below near the unit
   sphere. On $x=\epsilon(t-t_*)\omega_0+y$ with
   $|y\cdot\omega_0|\le c/\lambda$ and $|y_\perp|\le c/(\lambda\theta)$
   the phase is $O(c+c^2)$ on the support. The projected time component
   therefore has size at least $c'\lambda^{3/2}\theta$. Its ordinary
   mixed norm on $K$ is bounded below by a constant times
   $\lambda^{3a}\theta^{2a}d^a\simeq\lambda^{2a}\min(1,\lambda d)^a$.
   Both signs and both directions from the launch work. This tests
   the single-piece power for $a<1/2$ and the short length at two.
   It supplies no logarithmic lower bound or inter-piece saturation.

No missing implication arose for (1)–(11). The unrestricted estimate
$\mathcal I(q,J)\lesssim e^2$ at $r=5/3$ is still unsupported by
(9). Its last factor there contains $\sqrt{1+j}C_j$ in $\ell^6$.
This calculation assumes a given smooth exact graph throughout.
