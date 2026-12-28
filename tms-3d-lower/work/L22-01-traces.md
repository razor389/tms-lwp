# L22-01 · Two Cauchy rows on a graph slice

25 December 2026 · [Card](L22.md) · [Conventions](../notes/notation.md)
· [Coarse rays](../tex/rays.tex) · [Fixed time](../tex/fixedtime.tex)

**Result.** (L22.1)–(L22.2) hold. The rows are Lipschitz in
operator norm with constant $C_\vartheta\lambda$. The smooth
plateau permits exact projected matching at either face and at
every interior time. A coincident sharp input edge can obstruct
even bounded projected matching, at either radius. I give a
refinement at zero tilt and exact tests of leakage into the ball.
This is a derivation and self-check pending independent review.

## Graph, scales and orientation

Use the slice-preserving chart $(t,x)=C_pX$ of the card on the
original graph, $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$,
$\phi=c_0+p\cdot X+F(C_p X)$. Assume a smooth exact graph
$q=dF\in C(J,H^\infty)$, $0<|J|\le1$, and take closed
$I\subseteq J$, $d=|I|>0$. Write
$$
\begin{gathered}
2/3\le\gamma\le3/4,\quad\delta=\gamma-1/2,\quad
E=\sup_J\|q\|_{H^{1+\gamma}},\quad
M=2^k\ge1,\quad\lambda=2^j\ge\max(2,M),\\
A=\mathsf S_kF,\quad v=dA,\quad h=F-A,\quad
\Lambda=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty,\quad
\mathcal J=\int_I\Lambda^2/M\,dt,\quad D=\sqrt{Md\mathcal J},\\
P_M=1+Md,\qquad MP_M\le C_0\lambda,\qquad m_*=\lambda/P_M .
\end{gathered}
$$
Use the cutoffs of the conventions, including $P_0$. For small
$E,D$ the two metrics $\mathbf g_z=m+\ell\otimes z+z\otimes\ell+
z\otimes z$ at $z=q,v$ have $Q(p+C_p^T z)\ge Q_p/2$.
Write $H_z=\mathbf g_z^{-1}$. The exact volume is
$(Q(p+C_p^Tq)/Q_p)^{1/2}dt\,dx=n\,dt\,d\mu_g$.
All operator norms use positive components, $dx$ and unitary
Fourier transform with $d\xi=\rho^2d\rho\,d\omega$, $\rho=|\xi|$.
Constants may use plane bounds, cutoffs, $C_0$, fixed annuli,
profiles and derivative orders. They are uniform in higher
norms, frequencies and times through both faces.

Choose a common interior anchor by averaging,
$d\Lambda(t_*)^2\le2M\mathcal J$. For $K=\Lambda(t_*)+M\mathcal J$,
$R=\Lambda+K$, L20 and Cauchy–Schwarz give
$$
\begin{aligned}
 M^2\|h\|_\infty+M\|dh\|_\infty&\lesssim\Lambda,\qquad
 \Lambda/M\lesssim E M^{-\delta},\\
 \int_I\Lambda\,dt&\le D,\qquad dK\le\sqrt2D+D^2,\qquad
 \mathcal J\le D\sup_I\Lambda/M,\qquad R/M\lesssim E M^{-\delta}.
\end{aligned}                                                     \tag{1}
$$
Keep this anchor, $D,K,P_M$ on restrictions. The aperture
$\min(1,(\lambda d)^{-1/2})$ has transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$.
The proof uses the whole annulus, with no cap summation.
It imposes no smallness on $(\lambda/M)\mathcal J$ or
$\lambda\|h\|_\infty$.

On $\mathbf g_v$ take the future eikonal of L20 with
$u(t_*)=x\cdot\omega$, $V=L'_v=H_vdu$, $b_v^{-1}=-T_vu$,
$L_v=b_vV=T_v+N_v$, $c=(\ell+v)(V)$. Thus with shift $\beta_v$
and lapse $n_v$,
$\partial_t u=\beta_v\cdot\partial_xu-n_v|\partial_xu|_{g_v^{-1}}$.
Use
$$
 (\Psi,C)=\epsilon\rho(u,c)(t,x,\epsilon\xi/\rho),\qquad
 \Phi_\epsilon=\Psi+hC,\qquad \epsilon=\pm1.
$$
The coarse raised gradients have time sign $\epsilon$.
The same sign holds for $H_qd\Phi_\epsilon$ by (1) and the
derivative bounds below. Only $\Psi$ must start at $x\cdot\xi$.

## Rectangular product

Set $\zeta=\xi/\lambda$, $\vartheta_\lambda=\vartheta(\zeta)$
with the smooth real radial plateau of the card. The scalar
amplitude is $\lambda^{-1}\vartheta_\lambda$ with no spacetime
dependence. Write $T_\epsilon[\sigma]f_\epsilon=(2\pi)^{-3/2}
\int e^{\mathrm i\Phi_\epsilon}\sigma f_\epsilon\,d\xi$ and
$\psi_f=\lambda^{-1}\sum_\epsilon T_\epsilon[\vartheta_\lambda]f_\epsilon$.
The input norm squared is $\sum_\epsilon\|f_\epsilon\|_2^2$.
Compact frequency support makes the integrals locally
differentiable through the faces by Cauchy–Schwarz. The five
rows $\mathcal B_t=(\lambda\psi,\mathrm i\partial_t\psi,\partial_x\psi)$
use the column $\vartheta_\lambda r_\epsilon$ below, and
$\mathcal A_t$ keeps the first two.
$$
 r_\epsilon=(1,-\partial_t\Phi_\epsilon/\lambda,
                 \mathrm i\partial_x\Phi_\epsilon/\lambda)^T,\qquad
 r_\epsilon^0=(1,\epsilon|\zeta|,\mathrm i\zeta)^T .
$$
Use $[\ ]_9$ for mixed suprema through total order nine in
$M^{-1}\partial_x,M\partial_\xi$ on a fixed enlarged annulus.
In the stronger L21 seminorm the frequency field is
$m_*\partial_\xi$, corresponding to $\epsilon P_M^{-1}\partial_\eta$
at homogeneous label $\eta=\epsilon\xi/\lambda$. This includes
the scaled angular derivatives, with $M/m_*\le C_0$.
By L21, eq:ft-jets,
$$
 \lambda^{-1}[d\Psi-(-\epsilon\rho,\xi)]_9\lesssim E+D,\qquad
 [C/\lambda]_9\lesssim1,\qquad [dC/\lambda]_9\lesssim R.
$$
The differential is $d\Phi_\epsilon=d\Psi+C\,dh+h\,dC$.
Keep $dh,h$ as output multipliers, applying the column bound
of L21, eq:ft-bounds, only to the coarse factors times
$\vartheta_\lambda$. Products satisfy the same derivative
count by Leibniz and $M\le\lambda$. Use superscript $0$ for
the replacement $r_\epsilon\mapsto r_\epsilon^0$ in the
**same exponential**. This gives
$$
 \|\mathcal B_t^0\|\lesssim_\vartheta1,\qquad
 \|\mathcal B_t-\mathcal B_t^0\|
 \lesssim_\vartheta E+D+\Lambda/M+\Lambda R/M^2
 \lesssim_\vartheta E+D.                                         \tag{2}
$$
This step uses the operator estimate even for a coefficient
small in spatial supremum. There is no expansion in $hC$.

The direct sum on the input side pairs equal signs only.
For the first two entries $a_\epsilon^0$ of $r_\epsilon^0$ the
product $\mathcal B_t^0(\mathcal A_t^0)^*$ is the sum of the
two L21 paired operators with respective smooth profiles
$G_\epsilon=\vartheta^2 r_\epsilon^0(a_\epsilon^0)^*$.
Fubini on compact spatial tests followed by bounded extension
justifies the identity. Apply L21 separately to each entry
with ten profile derivatives. The cost is
$C_\vartheta(D+\tau)$ with
$\tau=(2\pi)^{-3/2}\|(M+|\zeta'|)\widehat h(\zeta')\|_1
\lesssim E M^{-\delta}$. Only the resulting multipliers have
identical phases for the sign cancellation. By (2) in both factors,
$$
\begin{aligned}
 \mathcal M(\zeta)&=\sum_\epsilon G_\epsilon(\zeta)
 =2\vartheta(\zeta)^2
 \begin{pmatrix}1&0\\0&|\zeta|^2\\\mathrm i\zeta&0\end{pmatrix},\\
 \sup_I\|\mathcal B_t\|&\lesssim_\vartheta1,\qquad
 \sup_I\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|
 \le\eta_*=C_\vartheta(E+D).
\end{aligned}                                                     \tag{3}
$$
All outputs enter. Repeating the argument with $r_\epsilon^0$
in both slots yields
$\|\mathcal B_t\|^2=2\|\vartheta(\zeta)^2(1+|\zeta|^2)\|_\infty+
O_\vartheta(E+D)$, since the vectors $(1,0,\mathrm i\zeta)^T$
and $(0,|\zeta|,0)^T$ are orthogonal.

## Whole-space continuity

In fact $\|\partial_\alpha\partial_\beta\psi_f(t)\|_2
\lesssim_\vartheta\lambda\|f\|_2$ for every coordinate pair.
The product $-\lambda^{-1}\partial_\alpha\Phi_\epsilon
\partial_\beta\Phi_\epsilon$ costs $C_\vartheta\lambda$ by the
same factorization as (2). For $\mathrm i\partial^2\Phi_\epsilon/\lambda$
use
$$
 \partial^2\Phi_\epsilon=\partial^2\Psi+dh\otimes dC+dC\otimes dh
                          +h\partial^2 C+C\partial^2 h .
$$
By L20, eq:ray-riccati, the coarse Hessian is the covariant
Hessian plus $c\partial^2 A$ before sign and radial scaling.
Hence $[\partial^2\Psi/\lambda]_9\lesssim R$. L21 gives
$[\partial^2 C/\lambda]_9\lesssim MR+E^6M$, retaining the
exceptional time derivative. The first four costs together
are bounded by $C_\vartheta(R+\Lambda R/M+E^6\Lambda/M)
\lesssim_\vartheta\lambda$.
For the last term, spatial Bernstein, then the solved equation
of L13 and the bounded spatial cutoff, give
$$
 \|\partial_xq\|_3\lesssim\sum_l 2^{-\delta l}
          2^{(1+\gamma)l}\|P_lq\|_2\lesssim E,\qquad
 \|\partial^2h\|_3=\|(1-\mathsf S_k)\partial q\|_3\lesssim E .
$$
The column $T_\epsilon[\vartheta_\lambda C/\lambda]$ has
$L^2_\xi\to L^\infty_x$ norm $O_\vartheta(\lambda^{3/2})$
by annular volume and $L^2_\xi\to L^2_x$ norm $O_\vartheta(1)$
by L21. Thus its $L^6_x$ bound costs $C_\vartheta\lambda$.
Hölder handles the rough Hessian without higher norms.

Integrate each time derivative on spatial balls by the local
formula and Minkowski, then exhaust space. Together with (3),
$$
 \|\mathcal B_t-\mathcal B_s\|\lesssim_\vartheta
                 \min(1,\lambda|t-s|).                           \tag{4}
$$
In particular $\psi_f\in C(I,H^1_x)\cap C^1(I,L^2_x)$ with
inward derivatives, by integrating the continuous velocity row
on all space. The adjoints are norm continuous as well.
The scale $\lambda$ is necessary already for the affine phase.
On one input sign the first row difference has norm
$\|\vartheta(\zeta)(e^{-\mathrm i\epsilon\lambda(t-s)|\zeta|}-1)\|_\infty$,
bounded below by $c\lambda|t-s|$ at small positive scaled separation.

## Inversion, real structure and leakage

Let $\Pi_l$ act on $l$ spatial components by the sharp multiplier
$P=\mathbf1_{\mathcal B}(D_x/\lambda)$,
$\mathcal B=\{b_0\le|\zeta|\le b_1\}$, $0<b_0<b_1$.
On $\operatorname{ran}\Pi_2$ put
$D_0=\operatorname{diag}(1,|D_x|/\lambda)$,
$\beta=\min(1,b_0)$ and $\kappa=\eta_*/\beta^2$.
For arbitrary $s\in I$,
$$
 S_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2=2D_0^2+\mathcal H_s,\qquad
 \|\mathcal H_s\|\le\eta_* .
$$
Here $\mathcal H_s$ denotes the compressed error. Thus
$(2-\kappa)D_0^2\le S_s\le(2+\kappa)D_0^2$ as forms.
For $\kappa<2$ the self-adjoint operator is onto the band
with bounded inverse by closed range and trivial kernel.
For $d_s=(\lambda w_0,\mathrm i w_1)=\Pi_2 d_s$, set
$$
\begin{aligned}
 g_s&=S_s^{-1}d_s=(2I+D_0^{-2}\mathcal H_s)^{-1}D_0^{-2}d_s,\qquad
 f_s=\mathcal A_s^*\Pi_2 g_s,\qquad \Pi_2\mathcal A_s f_s=d_s,\\
 \|g_s\|_2&\le (2-\kappa)^{-1}\|D_0^{-2}d_s\|_2,\\
 \frac{\|D_0^{-1}d_s\|_2^2}{2+\kappa}
 &\le\|f_s\|_2^2=\langle d_s,S_s^{-1}d_s\rangle
 \le\frac{\|D_0^{-1}d_s\|_2^2}{2-\kappa}.
\end{aligned}                                                     \tag{5}
$$
Left multiplication gives the indicated order in $g_s$.
The form estimate uses inversion of $D_0^{-1}S_sD_0^{-1}$.
Neither requires commutation. The lift is perpendicular to
$\ker(\Pi_2\mathcal A_s)$, so it is the unique minimum norm
lift and uses only labels in $\operatorname{supp}\vartheta_\lambda$.
The resolvent identity and (4) give norm continuity of the
lift operator in $s$ at a fixed positive margin $2-\kappa$.

The antiunitary involution $f_\epsilon(\xi)\mapsto
\overline{f_{-\epsilon}(-\xi)}$ conjugates the wave because
$\Phi_{-\epsilon}(t,x,-\xi)=-\Phi_\epsilon(t,x,\xi)$.
On the data rows it induces $(a,b')\mapsto(\bar a,-\overline{b'})$,
commuting with $\Pi_2$. Real physical data are fixed. Uniqueness
of the minimum norm lift then makes $\psi_{f_s}$ real throughout.

Since $\partial_x$ commutes with $P$ on $H^1$,
$\Pi_5\mathcal B_s f_s=(d_s,\partial_x w_0)$ exactly.
Writing $\mathcal R_s=\mathcal B_s\mathcal A_s^*-\mathcal M(D_x/\lambda)$
for the operator error, the full discrepancy is
$$
 \mathcal B_s f_s-(d_s,\partial_x w_0)
       =(1-\Pi_5)\mathcal R_s\Pi_2 g_s .                        \tag{6}
$$
This uses the spatial rows of (3) directly. Differentiating
an unrestricted two-row error would lose control at high
output. Formula (6) includes the ball down to zero and every
high return. For $\kappa\le1$, (5)–(6) give (L22.2) including
$\|f_s\|_2\le\beta^{-1}\|d_s\|_2$. This margin is sufficient.
For the energy $G=(\partial_xw_0,w_1)$ one has
$\|D_0^{-1}d_s\|_2=\|(\lambda/|D_x|)G\|_2$ and
$\|D_0^{-2}d_s\|_2\le\max(b_0^{-1},b_0^{-2})\|G\|_2$.

There is a further gain in (6). Put $a=\|D_0^{-2}d_s\|_2$,
$r=\|\mathcal H_sg_s\|_2$. The first two projected rows of
$\mathcal R_s\Pi_2g_s$
already consume squared norm $r^2$. Since
$2\|g_s\|_2\le a+\beta^{-2}r$, completing the square gives
$$
 \|(1-\Pi_5)\mathcal R_s\Pi_2g_s\|_2^2
 \le \eta_*^2\|g_s\|_2^2-r^2
 \le \tfrac14(\eta_*a+\kappa r)^2-r^2
 \le \frac{\eta_*^2a^2}{4-\kappa^2}\qquad(\kappa<2).             \tag{7}
$$
No optimal graph threshold is asserted.

## Affine and parallel tests

On $q=0$ both signs have phase $x\cdot\xi-\epsilon(t-t_*)\rho$,
also on a physically shifted plane in the normalized chart.
The minimum lift on the band, extended by zero, is
$$
 (f_s)_\epsilon=\tfrac12e^{\mathrm i\epsilon(s-t_*)\rho}
      \big(\lambda\widehat w_0+\mathrm i\epsilon
                              \lambda\widehat w_1/\rho\big).
$$
Hence $\|f_s\|_2=2^{-1/2}\|D_0^{-1}d_s\|_2$ and leakage is zero.
The exact norm relative to $\|d_s\|_2$ is $1/(\sqrt2\beta)$,
with lower ratio $1/(\sqrt2\max(1,b_1))$. Relative to
$\|G\|_2$ the extremal ratios are $1/(\sqrt2 b_0)$ and
$1/(\sqrt2 b_1)$ by concentration at the edges. These are
also optimal limiting constants in (5) as $\kappa\to0$.
A single complex sign forces the second projected row to equal
$\epsilon |D_x|/\lambda$ times the first, missing every nonzero
velocity-only datum. Taking a real part would reintroduce
the reflected sign.

Locally let $z=x\cdot\omega_0-t$, $F=f(z)$, $A=f_c(z)$,
$V_0=m^{-1}dz$. Then $\mathbf g_v(V_0,\cdot)=
(1+f_c'\ell(V_0))dz$, also with $f'$ for the exact metric.
In direction $\omega_0$, $u=z+t_*$ and $c=\ell(V_0)/(1+f_c'\ell(V_0))$.
Thus the corrected phase depends only on $z$ and has both
defects zero by $H_q(dz,dz)=0$ and harmonicity. This is a local
identity with infinite transverse volume for nontrivial profiles.

## Both sharp input edges

Repeat L21, eq:ft-data, with **either** sign $\sigma$ in
$$
 F(0)=\alpha\chi_0(x)(\sin(x_1/2)+\sigma\sin(8x_1)),\qquad
 \partial_tF(0)=0,\quad M=1,\quad p=(0,A_1,0,0).
$$
This plane is allowed for any nonempty stated family.
The real Schwartz function $\chi_0$ has Fourier radius $1/8$
and value one at zero. The two terms give $A,h$ respectively.
L13, sec:frame-series, applies with fixed support radius nine,
as in L21. Its linear matrices at zero are symmetric in this
chart and the rational coefficients have a uniform expansion
by the plane bounds. Thus the data yield a smooth exact graph
with $E\lesssim\alpha$ and $Q\ge Q_p/2$ near zero. At fixed
small $\alpha>0$, take $I=J$ centered at zero with
$d=\lambda^{-2}$ for large dyadic $\lambda$. Continuity and
$\Lambda(0)>0$ give the anchor zero, $D\lesssim\alpha d$
and $\lambda\mathcal J\lesssim\alpha^2/\lambda$.

At this anchor the coarse shift vanishes, and both phases
are $\varkappa(x)\cdot\xi$ with
$$
\begin{aligned}
 \varkappa&=x+h g_v^{-1}(\ell_{\rm sp}+\partial_x A),\qquad
 l=A_1/\sqrt{1+A_1^2},\\
 D\varkappa(0)&=\operatorname{diag}(1+\sigma\nu,1,1),\qquad
 \nu=\frac{8\alpha(l+\alpha/2)}{1+l\alpha+\alpha^2/4}>0 .
\end{aligned}
$$
This includes $l=0$. The map fixes zero and
$\|D\varkappa-I\|_\infty\lesssim\alpha$, so contraction gives
a global inverse. For $Ww=w\circ\varkappa$ the adjoint is
$W^*w=(w\circ\varkappa^{-1})\det D\varkappa^{-1}$.
Take $b_e=b_0$ for $\sigma=+1$, $b_e=b_1$ for $\sigma=-1$,
and set
$$
 \zeta_o=b_e(1+\sigma\nu/2)\mathbf e_1,\qquad
 \zeta_i=\zeta_o/(1+\sigma\nu),\qquad
 w_\lambda=\lambda^{3/4}a(\sqrt\lambda x)
                      e^{\mathrm i\lambda x\cdot\zeta_o}
$$
for a compact smooth unit $L^2$ bump. For small $\alpha$,
$\zeta_o$ is strictly inside and $\zeta_i$ strictly outside
the band in both cases. The bump derivative divided by
$\lambda$ costs $O_\alpha(\lambda^{-1/2})$, the inverse
Jacobian derivative $O_\alpha(\lambda^{-1})$, and the
transformed phase gradient divided by $\lambda$ differs
from $\zeta_i$ by $O_\alpha(\lambda^{-1/2})$ on the support.
Thus
$$
 \|(D_x/\lambda-\zeta_o)w_\lambda\|_2+
 \|(D_x/\lambda-\zeta_i)W^*w_\lambda\|_2
 \lesssim_\alpha\lambda^{-1/2}.
$$
By the positive gaps and Plancherel,
$\|Pw_\lambda\|_2\to1$ and $\|P W^*P w_\lambda\|_2\to0$.
The sharp two-sign adjoint on $(Pw_\lambda,0)$ therefore
has norm $\sqrt2\|P W^*P w_\lambda\|_2\to0$. The compressed
value Gram differs from $2P$ by at least $2-o_\alpha(1)$.
This precludes a uniform right inverse, and sending $\alpha$
to zero after $\lambda\to\infty$ defeats a small comparison
error. Real tests follow by separating real and imaginary
parts, since $P,W^*$ preserve reality.

The same argument works with just the offending edge sharp
and a bounded profile zero immediately beyond that edge.
Reversing $\sigma$ at a given edge instead puts $\zeta_o$
outside and $\zeta_i$ inside, giving the reverse uncompressed
discrepancy by the same test and $\|W^*w_\lambda\|_2=1+O(\alpha)$.
Sharp restrictions of bounded columns retain upper bounds.
Even a wider sharp label band with a fixed collar permits a
bounded lift by inserting a smooth plateau supported inside
that band. No estimate uniform in a shrinking collar follows.

## Dependence on tilt

A refinement of (3) replaces $E+D$ by
$$
 (|\ell|+E)(E+D)+D^2 .                                           \tag{8}
$$
Here are details since the improvement requires the paired
comparison as well as the columns. Write $\sigma_0=|\ell|+E$.
Take L20's scaled mixed derivatives at $\eta=\epsilon\xi/\lambda$
through any fixed order $r$ and denote their seminorm by
$[\ ]_{r,*}$. Use $Y,V,W,S,\mathcal C,\mathcal Z$ of L20,
eq:ray-mixed, for the homogeneous labels in this paragraph.
The metric difference costs $O_r(\sigma_0 E)$ and its first
derivatives $O_r(\sigma_0\Lambda)$ by the graph formula.
$[\mathcal C]_{r,*}+[\partial_\eta\mathcal C]_{r,*}\lesssim_r\sigma_0$
by the single unscaled label bound. L20, eq:ray-transport,
then gives
$$
 [S]_{r,*}\lesssim_r \sigma_0\Lambda(t_*)+M\mathcal J .
$$
Indeed the spatial initial entries are $-\mathcal C A_{ij}$
and $S(W,\cdot)=0$ supplies the rest. The curvature costs
$C_r\Lambda^2$. All other terms are bounded by $C_r R[S]_{r,*}$
using the already proved $[S]_{r,*}\lesssim_r K$. Commutators
cost $C_r(R+M/P_M)[S]_{r,*}$ since a differentiated speed
costs $O_r(R/M)$ for a purely spatial scaled derivative and
$O_r(1/P_M)$ when there is a label derivative. This coefficient
is integrable with integral $O_r(1)$ by (1). Gronwall on either
side of the anchor proves the claim.

Hence $[\partial_x W]_{r,*}\lesssim_r
\sigma_0 R+M\mathcal J$ by the root formula and
$\partial Y=S+\mathcal C\partial^2 A$. Commute L20,
eq:ray-label, on $\mathcal Z-I$ with zero initial data.
The same integrable rate and source $C_r[\partial_x W]_{r,*}$
give
$$
 [\partial_\xi\partial_x\Psi-I]_{r,*}
 \lesssim_r \sigma_0 D+D^2,\qquad
 [\partial_\xi C]_{r,*}\lesssim_r\sigma_0 .
$$
Euler and the negative root now give the coarse differential
error in (2) with (8). The rough costs there are
$O(\sigma_0\Lambda/M+\Lambda R/M^2)$, also admissible.

For the comparison, in the L21 chord (eq:ft-chord) at $j'=0$
the normalized displacement and its frequency Jacobian
increment through order nine cost
$O(\sigma_0 D+D^2+\sigma_0\tau)$ by these two bounds, using
one further scaled spatial derivative for the $w$ term.
Their coefficients of $j'$ cost $O(\sigma_0)$. In the determinant
polynomials of eq:ft-return each constant error has a small
increment and each linear coefficient has one factor
$O(\sigma_0)$, with $B_s$ there divided by $\lambda$ against
the profile derivative. Affinity follows since the increment
columns are all multiples of $j'$. L21's general paired bound
and eq:ft-average at cost $\tau$ therefore give the same
$O_\vartheta(\sigma_0 D+D^2+\sigma_0\tau)$ comparison error.
This proves (8) using the original smallness hypotheses.

### A real low return from band data

There are graphs with leakage of order $E$ at any fixed
nonzero tilt and $E^2$ on the horizontal plane, with
$D=o(E^2)$ and $\tau(0)=0$. Fix $M=1$ and a sufficiently
large **fixed** dyadic $\lambda$ so that $b_0\lambda>5$ and
the scale condition holds. Use a real Schwartz $w$ supported
in Fourier space strictly inside the data band.
Take
$$
 F(0)=\alpha B_0,\qquad \partial_t F(0)=\alpha a,\qquad
 I=J=[-\alpha^2/2,\alpha^2/2].
$$
Here $B_0$ is zero or real Schwartz with Fourier radius $1/4$,
and $a$ is real Schwartz with compact Fourier support above
two, specified below. L13's series applies with fixed radius.
$E\simeq\alpha$, $D=O(\alpha^3)$ and zero is a good anchor for
small $\alpha$. Indeed the fixed-radius series bounds $q$ in
each fixed spatial Sobolev order by $C_\lambda\alpha$ on
this interval, and the solved equation gives the same for
$\partial_tq$. Thus $\Lambda(t)=\Lambda(0)+O_\lambda(\alpha^3)$
with $\Lambda(0)\simeq\alpha$.

At zero $h=0$, $\partial_t h=\alpha a$, $\Phi_\epsilon=x\cdot\xi$.
If $\ell_{\rm sp}\ne0$, take $B_0=0$. The velocity amplitude
after removing the cutoff is exactly
$$
 \epsilon|\zeta|-\alpha a(\ell_{\rm sp}\cdot\zeta+
                                      \epsilon\ell_0|\zeta|).
$$
Set $a=\ell_{\rm sp}\cdot\partial_x w/\lambda\ne0$ and
$d_s=(w,0)$. The first Gram column in the velocity row on $w$
is $-2\alpha a\,\ell_{\rm sp}\cdot D_x w/\lambda
=2\mathrm i\alpha a^2$. By (5), $g_s=d_s/2+O_{L^2}(\alpha)$.
In (6) the correction to $d_s/2$ thus costs $O(\alpha^2)$.
The sharp projection $P_{\rm low}$ onto $|\xi|\le1$ of the
velocity discrepancy is
$\mathrm i\alpha P_{\rm low}(a^2)+O_{L^2}(\alpha^2)$,
nontrivial since $\widehat{a^2}(0)>0$.

For $\ell_{\rm sp}=0$, $\ell_0\ne0$, use $B_0=0$, $a=w\ne0$
and $d_s=(0,\mathrm i w)$. The second diagonal Gram entry is
$2(1-\alpha\ell_0a)U(1-\alpha\ell_0a)$ with
$U=(|D_x|/\lambda)^2\vartheta(D_x/\lambda)^2$.
Enlarge the fixed $\lambda$ so $P_{\rm low}U=0$. In (6) use
$g_s=D_0^{-2}d_s/2+O_{L^2}(\alpha)$. The low velocity
discrepancy is $-\mathrm i\alpha\ell_0 P_{\rm low}(w^2)
+O_{L^2}(\alpha^2)$.

Finally let $\ell=0$ and choose
$a=\partial_x B_0\cdot\partial_xw/\lambda\ne0$. For example
take low and band real odd profiles with parallel nonzero
gradients at zero, using modulated even bumps. At launch
$v=(0,\alpha\partial_xB_0)$ and the coarse shift is zero.
The velocity column is
$$
 \epsilon|\zeta|_{g_v^{-1}}-
       \alpha^2 a(g_v^{-1}\partial_x B_0)\cdot\zeta .
$$
With $d_s=(w,0)$ the sign sum and $g_v^{-1}=I+O(\alpha^2)$
give low velocity discrepancy
$\mathrm i\alpha^2 P_{\rm low}(a^2)+O_{L^2}(\alpha^4)$,
using (8) for both the Gram and the inverse correction.
These examples test the $E$ dependence of (3), (6), (8) at
fixed profiles and frequencies. They do not establish the
optimal power of $D$ alone. In particular $D+\tau$ from
the value comparison cannot bound the full product.

## Cuts and remaining estimate

There is one lift on $I$ and no restart under restriction.
For separate constructions at fixed $\lambda,M$ with
$\mathcal J(J)=\int_J\Lambda^2/M\,dt$ and
$d_{\max}=(C_0\lambda/M-1)/M>0$ stop at $d_{\max}$,
$D_i=\eta$ or optionally $(\lambda/M)\mathcal J_i=\eta'$.
Disjoint interiors give a count bounded by
$$
 1+\frac{|J|}{d_{\max}}+
 \frac{\sqrt{M|J|\mathcal J(J)}}{\eta}+
 \frac{\lambda\mathcal J(J)}{M\eta'} .
$$
Omit the last term without the optional stop. This follows
from additivity and $\sum_iD_i\le\sqrt{M|J|\mathcal J(J)}$
for a single concentration or arbitrarily many bursts.

For clarity, if restarting by projection at each of $m-1$
cuts with the same band, let $d_i$ be the entrance datum,
$f_i$ its lift, $d_{i+1}=\Pi_2\mathcal A_{\rm exit}^{(i)}f_i$,
$a_i=\|D_0^{-1}d_i\|_2$ and $\kappa_i=\eta_{*,i}/\beta^2\le1$.
By the two Gram bounds in (5),
$$
 a_{i+1}\le\sqrt{(2+\kappa_i)/(2-\kappa_i)}\,a_i,\qquad
 \sup_i a_i\le e^{C\sum_i\kappa_i}a_1 .
$$
At exit decompose $f_i$ into the minimum lift there of
$d_{i+1}$ on family $i$ and an orthogonal kernel vector $r_i$.
Then
$$
 \|r_i\|_2^2\le a_i^2/(2-\kappa_i)-a_{i+1}^2/(2+\kappa_i).
$$
Subtract half the telescoping difference and sum to bound
$\sum_{i<m}\|r_i\|_2^2\lesssim e^{C\sum_i\kappa_i}a_1^2$.
The two minimum lifts agree on the projected five rows.
By (3), (6) the jump in the five rows costs at most
$C_\vartheta\|r_i\|_2+
\beta^{-1}(\eta_{*,i}+\eta_{*,i+1})a_{i+1}$.
Consequently the sum of jumps costs at most
$C_\vartheta e^{C\sum_i\kappa_i}
(\sqrt{m-1}+\sum_i\kappa_i)a_1$.
This bookkeeping gives no small jump bound. A forcing cost
per input on each piece would also have to be multiplied by
$\|f_i\|_2\le a_i$ and summed. No sharp projection has been
commuted through a wave operator.

The first subsequent estimate outside this derivation is
the signed scalar wave bound (L22.3),
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \stackrel{?}{\lesssim}_\vartheta
 (D+\mathcal J+(\lambda/M)\mathcal J)\|f\|_2 .
$$
The generic Hessian bound preceding (4) alone would cost $\lambda d$.
Beyond the wave estimate, at distinct times the local
angular measure of
$|(u+hc)(t,x,\omega)-(u+hc)(s,y,\omega)|\le a$ for
$a\ge\lambda^{-1}$ still requires analysis. No propagation
of a graph solution or mass closure is used here.

## Local versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L22.md) | Scope and (L22.1)–(L22.3) | 9806B1AA0853 |
| [Conventions](../notes/notation.md) | Plane chart, signs and blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | eq:frame-solved, sec:frame-series | B24472725A08 |
| [L20](../tex/rays.tex) | eq:ray-coarse, eq:ray-integrals, eq:ray-mixed, eq:ray-root, eq:ray-riccati, eq:ray-transport, eq:ray-label, eq:ray-c | 652A7846F055 |
| [L21](../tex/fixedtime.tex) | eq:ft-sign, eq:ft-jets, eq:ft-tail, eq:ft-bounds, eq:ft-chord, eq:ft-return, eq:ft-average, eq:ft-affine, eq:ft-data–eq:ft-sharp | D1B68587F49D |
| [Early claim](L4.md) | Part B, lead only | 26B8928326BA |
| [Early calculation](L4-02-error.md) | (B4)–(B5), (B8)–(B9), rechecked | 340891FE77CE |
| [Early review](L4-03-audit.md) | (R9), (R11), rechecked | 4F01751EE2A4 |
| [Early result](L4-04-result.md) | (8), (10)–(11), rechecked | 490EEDC2A1A4 |
