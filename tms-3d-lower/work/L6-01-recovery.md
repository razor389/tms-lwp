# L6-01 · Local oscillation and annular recovery

24 December 2026 · [Card A and B](L6.md) · [Conventions](../notes/notation.md)

**Result.** (L6.1) and (L6.2) hold on a given graph, the latter
for all $2\le z\le\infty$. Both use the fixed L2 profiles and
small $E$. The optical budgets and the smallness of $\mathcal I(I)$
are unused in these two steps. Under the full card hypotheses,
**assuming (L6.3)** on arbitrary one-forms, the same observation
bounds hold for $\Pi_\lambda(w,\Theta,\partial q,\lambda q)$ with
input $D_j(J)$. The last section gives this separate implication.

## Graph, time windows and frames

Keep $y=C_pX$ renamed $(t,x)$ and the physical slices. Take
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$ and
$q=dF\in C(J,H^\infty)$ on a smooth exact minimal graph, with
$0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$. Set
$L_p=|p|+E$, $\delta=\gamma-1/2$, $\delta_p=L_p E$.
The constants and threshold depend on the plane bounds and fixed
cutoffs and profiles, uniformly in this range, frequencies, intervals,
signs, observation points and higher norms.

Use the upward normal, $\Theta=a_q\partial q$, $\ell=C_p^{-T}p$ and
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad
 H_v=\mathbf g_v^{-1},\quad U_v=H_v(\ell+v),\quad
 \varrho_v=\sqrt{Q(p+C_p^Tv)/Q_p}.
$$
Write $\mathbf g=\mathbf g_q$, $T=-nH_q dt$,
$n^{-2}=-H_q^{00}$, $\partial_t=nT+\beta_{\rm sh}$,
$\beta_{\rm sh}^i=g^{ij}\mathbf g_{0j}$. Use the oriented orthonormal
columns $e_a$ of [L0](L0-01-geometry.md), $dt(e_0)>0$, and the
partial matrices $e^{(l)}$ for $\mathbf g_{s_l}$, $s_l=\mathsf S_lq$.
The time axis of this frame can differ from $T$. The spacetime and
future face densities for a vector field $\mathfrak j$ are
$$
 dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g,\qquad
 -\mathbf g(T,\mathfrak j)d\mu_g=\varrho_q\mathfrak j^0\,dx .
$$
On regular future optical levels use $L'=H_qdu$, $b^{-1}=-T(u)$,
$L=bL'=T+N$, $N=\nabla u/|\nabla u|_g$ and
$dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$. The estimates below use
time faces only and positive component norms in $dt,dx$.

Let $K\subseteq I\subseteq J$ be closed intervals,
$r=\lambda^{-1}=2^{-j}\le|K|$, $j\ge1$. For a grid of adjacent
closed $r$-cells $C_m$ meeting $K$ put
$$
 W_m=K\cap(C_m+[-4r,4r]),\quad
 B^2=\sum_{l\ge0}\mu_l\|q_l\|_\infty^2,\quad
 \eta_m^2=\int_{W_m}B^2\,ds,\qquad q_l=P_lq,\quad \mu_l=2^l .
$$
Then $r\le |W_m|\le9r$ even for a cell touching a face at one point,
and $\sum_m\eta_m^2\le10\mathcal I(K)$ by overlap. Smoothness
gives continuity of $B$ by uniform convergence of the sum. Fix
a minimizing $s_m\in W_m$, so $\sqrt r B(s_m)\le\eta_m$.
For a fixed observation point $x$ put
$$
 v=v_x=s_j(s_m,x),\qquad A=A_x=e^{(j)}(s_m,x),\qquad
 w_x(y)=r^{-3}(1+|x-y|/r)^{-12},\qquad
 [f]_x=\left(\int w_x(y)|f(y)|^2\,dy\right)^{1/2}.
$$
Thus $[f]_x=\|f\|_{x,r}$ in the card. Hold $v,A$ constant in
space and time up to the evaluation at $x$.

## Coarse bounds including time

At one time let $d_l=\|q_l\|_\infty$,
$\Lambda_k=\sum_l\min(\mu_l,\mu_k)d_l$. By spatial Bernstein
in three dimensions and finite overlap including the ball,
$$
 d_l+\|\partial_xq_l\|_3
 \lesssim \mu_l^{-\delta}\mu_l^{1+\gamma}\|q_l\|_2,\quad
 \sum_{l\ge k}d_l\lesssim E\mu_k^{-\delta},\quad
 \mu_k^{-1/2}\Lambda_k
  =\sum_l2^{-|l-k|/2}\sqrt{\mu_l}d_l\lesssim B .
$$
In particular $|s_l|+|q|\lesssim E$. In this small ball
$|U_v|\lesssim L_p$, $|d_vU_v|\lesssim1$,
$|d_v\mathbf g_v|+|d_vH_v|+|d_v\varrho_v|\lesssim L_p$.
Here $d_v$ denotes a coefficient derivative. These bounds follow
from the displayed graph formula and
$\det\mathbf g_v=-\varrho_v^2$. We have
$n,\varrho_q,a_q\simeq1$ and $|\beta_{\rm sh}|\lesssim\delta_p$.

Use [L0-01, (G2)–(G10)](L0-01-geometry.md). The time equation
$\partial_tq=\sum_i A^i(q)\partial_iq$ uses the exact slope.
For $l>k$ the term $\mathsf S_k(A^i(q)\partial_iq_l)$ splits into
$\partial_i\mathsf S_k(A^i(q)q_l)$ and
$-\mathsf S_k((\partial_i A^i(q))q_l)$. They cost
$C\mu_kd_l$ and $C\mu_k E d_l$ in $L^\infty$, respectively, by
the $L^{3/2}$ kernel bound and $\|\partial_x q\|_3\lesssim E$.
For $l\le k$ use $C\mu_l d_l$. This checks the actual time
derivative through $k=0$, including two large inputs at low output.

The projection and Gram identities with $Y_{-1}=I_4$,
$\mathsf G_{-1}=m$ and $e^{(-1)}=I_4$ are
$$
 \begin{aligned}
 Y_l&=(I_4-U_{s_l}\otimes q_l)Y_{l-1},\qquad
 \mathsf G_l=Y_l^T\mathbf g_{s_l}Y_l,\qquad
 \mathsf C_l=(m^{-1}\mathsf G_l)^{-1/2},\qquad e^{(l)}=Y_l\mathsf C_l,\\
 \mathsf G_l-\mathsf G_{l-1}
 &=-a_{s_l}^2(q_lY_{l-1})^T(q_lY_{l-1}).
 \end{aligned}
$$
Here $q_l$ acts as a row. The product bound
$\|Y_l\|_\infty\le\exp(C L_p\sum d_k)$ and the smooth square root
near the identity give
$$
 e^{(l)}-e^{(l-1)}=-(U_{s_l}\otimes q_l)e^{(l-1)}+\mathsf E_l,\qquad
 |\mathsf E_l|=|Y_l(\mathsf C_l-\mathsf C_{l-1})|\lesssim |q_l|^2 .
 \tag{A1}
$$
Consequently $|e^{(l)}-I_4|+|e-I_4|\lesssim\delta_p$,
$A^T\mathbf g_v A=m$ and $\det A=\varrho_v^{-1}$ by orientation.

For every coordinate index $\alpha$, (G7)–(G9) give
$\|\mathbf D^{s_l}_\alpha e^{(l)}\|_\infty
 \lesssim\sum_{k\le l}d_k\Lambda_k\lesssim E\Lambda_l$.
The coordinate derivative subtracts
$(U_{s_l}\otimes\partial_\alpha s_l)e^{(l)}$ in every column. Hence
$$
 \|\partial_{t,x}s_l\|_\infty\lesssim\Lambda_l,\qquad
 \|\partial_{t,x}e^{(l)}\|_\infty\lesssim L_p\Lambda_l .          \tag{A2}
$$
These estimates include the antisymmetric part and both one-sided
time derivatives. For $l\le j$, integrate first on the slice $s_m$
from $x$ to $y$, then in time at $y$ to $s\in W_m$.
The spatial cost is at most $C r^{-1/2}|y-x| B(s_m)$ and
$r^{-1/2}\int_{W_m}B\le3\eta_m$. Thus
$$
 \begin{aligned}
 |s_l(s,y)-s_l(s_m,x)|&\lesssim\eta_m(1+|y-x|/r),\\
 |e^{(l)}(s,y)-e^{(l)}(s_m,x)|&\lesssim L_p\eta_m(1+|y-x|/r).
 \end{aligned}                                                   \tag{A3}
$$
For $l=j$ both bounds are square integrable with $w_x\,dy$ at
the stated costs. Also
$\sum_{l>j}d_l(s_m)\lesssim\sqrt r B(s_m)$ by Cauchy–Schwarz.
This gives $[q(s_m)-v]_x\lesssim\eta_m$.

## Propagating the local slope and recovering the frame tail

For this fixed $v$ define the relative density and current
$$
 h=q-v,\qquad R_v(q)=\varrho_q-\varrho_v-d\varrho_v[h],\qquad
 Z^\alpha=\partial_{q_\alpha}R_v,\qquad
 \mathfrak h^\alpha=\delta^\alpha_0 R_v-h_{\rm t} Z^\alpha,
 \qquad h_{\rm t}=h(\partial_t).
$$
Indeed for $P=p+C_p^Tq$,
$$
 d\varrho_q=\frac{C_p m^{-1}P}{\sqrt{Q_p}\sqrt{Q(P)}},\qquad
 d^2\varrho_q=\varrho_q a_q^2 H_q .
$$
For the Hessian differentiate the first formula and use
$H_q=C_p(m^{-1}-m^{-1}P\otimes m^{-1}P/Q(P))C_p^T$.
The exact equation gives $\partial_\alpha Z^\alpha=0$ because the
subtracted vector is constant. Since $dh=0$,
$$
 \partial_\alpha\mathfrak h^\alpha
  = Z^\alpha(\partial_t h_\alpha-\partial_\alpha h_{\rm t})=0,
 \qquad
 \mathfrak h^0=\frac{|h_{\rm t}|^2+|h_{\rm sp}|^2}{2Q_p}
                  +O(E|h|^2),\qquad
 |\mathfrak h^i|\lesssim |h|^2 .                                \tag{A4}
$$
The expansion follows by integrating the Hessian on $[v,q]$,
where it equals $Q_p^{-1}m^{-1}+O(E)$. Each of the four squares
is controlled uniformly. This recenters [L1-01, (C8)–(C10)](L1-01-current.md)
in the same coordinates.

For $\mathfrak j=\mathfrak h/\varrho_q$ the frame identity is
$\sum_a m^{aa}\mathbf g(\mathbf D_{e_a}\mathfrak j,e_a)=0$.
The positive face flux is
$-\mathbf g(T,\mathfrak j)=
(nR_v+h_{\rm t}\mathbf g(T,Z))/\varrho_q=n\mathfrak h^0/\varrho_q$.
For $s_1<s_2$ the upper face minus the lower face gives
$$
 \left[\int w_x\mathfrak h^0\,dy\right]_{s_1}^{s_2}
   =\int_{s_1}^{s_2}\int (\partial_iw_x)\mathfrak h^i\,dy\,ds .
$$
Although $h$ can have a nonzero constant at infinity, the weight
is integrable and $h$ is bounded. Spatial cutoffs of radius $R$
cost $O(R^{-1})$ as $R\to\infty$. The Lipschitz weight has
$|\partial_iw_x|\le12w_x/r$ almost everywhere. The only bulk cost
is bounded by $C/r$ times the weighted energy. Gronwall from $s_m$
in either direction costs at most $\exp(9C)$ and yields
$$
 \sup_{s\in W_m}[q(s)-v]_x\lesssim\eta_m .                      \tag{A5}
$$
There is no optical defect term.

By translation $[f(\cdot+z)]_x\le (1+|z|/r)^6[f]_x$. Thus a
convolution with kernel $k$ costs at most
$\int |k(z)|(1+|z|/r)^6dz$ in this norm, bounded uniformly for
$\mathsf S_j$ and $P_l$ with $l>j$. These annular projections kill
constants. It follows that for every $s\in W_m$
$$
 [q-s_j]_x+\sup_{l>j}[q_l]_x\lesssim[q-v]_x\lesssim\eta_m .
$$
Directly summing the separate local estimates in (A1) would leave
an unbounded count of levels. At the same $(s,y)$ replace
$U_{s_l},e^{(l-1)}$ there by $U_q,e$. The pointwise changes cost
at most $C E\mu_l^{-\delta}$ and $C L_p E\mu_l^{-\delta}$,
respectively, by the absolute tail and (A1). Since
$|q_l|\lesssim E\mu_l^{-\delta}$, for every $j<a\le\infty$
$$
 e^{(a)}-e^{(j)}
 =-(U_q\otimes(s_a-s_j))e+\sum_{j<l\le a}\mathsf R_l,\qquad
 |\mathsf R_l|\lesssim E\mu_l^{-\delta}|q_l|,                    \tag{A6}
$$
where $e^{(\infty)}=e$, $s_\infty=q$. The term $s_a-s_j$ has
local norm $O(\eta_m)$ by the convolution bound. Sum
$\sum_{l>j}\mu_l^{-\delta}\lesssim1$ uniformly since $\delta\ge1/6$.
Combining with (A3) proves
$$
 \sup_{s\in W_m}\sup_{j\le a\le\infty}
 [e^{(a)}(s)-A]_x\lesssim L_p\eta_m .                          \tag{A7}
$$
This and (A5) prove (L6.1). If $L_p=0$ then $e=A=I_4$.
No supremum of $B$ on $W_m$ was used.

## The chord at one observation point

Take $t\in C_m\cap K^\iota$ with $\iota=+1$ on the first closed
half and $-1$ on the second. Both choices work at the midpoint.
Now write $P=(t,y)$, $h=(\tau,z)$, $R=P+h$.
Use exactly [L2.B](L2.md),
$$
 \begin{aligned}
 K^\iota(\theta)&=\zeta(\iota\theta^0)\psi(\theta_{\rm sp}),
 &K_*^\iota(\theta)&=\zeta(\iota\theta^0)g_*(\theta_{\rm sp}),
 &\psi&=-\Delta g_*,\\
 \epsilon_F&=F(R)-F(P)-s_j(P)(h),&
 r\vartheta&=e^{(j)}(P)^{-1}(h+U_{s_j(P)}\epsilon_F),&
 r\vartheta_0&=A^{-1}h .
 \end{aligned}
$$
Here $\zeta,g_*$ are smooth nonnegative unit masses supported
respectively in $(1/32,1/16)$ and $|z|<1/4$, and $g_*$ is even.
As in [L2-04, (4)](L2-04-result.md),
$|r\vartheta-h|+|r\vartheta_0-h|\lesssim\delta_p|h|$, by
$|\epsilon_F|\lesssim E|h|$ and (A1). For small enough $E$ all
supports lie in
$$
 \mathcal H^\iota=\{h: |h|<r/3,\quad r/64<\iota\tau<r/8\}.
$$
Indeed each relative distortion can be made $\le1/64$, whereas
$|\theta|\le\sqrt{17}/16$ on the profile support. Thus $t+\tau$
lies strictly inside both faces of $K$ and in $W_m$, even for
$r=|K|$. Only this set of shifts is used below.

Let $\alpha(P)$ be the quotient of the integrals of
$\varrho_q(R) K^\iota(\vartheta)$ and
$\varrho_q(R) K_*^\iota(\vartheta)$ in $r^{-4}dh$.
The dimensionless scalar and matrix kernels in these coordinates are
$$
 \begin{aligned}
 k(P,h)&=\varrho_q(R)(K^\iota(\vartheta)-\alpha(P)K_*^\iota(\vartheta)),\\
 k_G(P,h)&=k(P,h)e(P)^{-T}e(R)^T,\qquad
 k_0(h)=\varrho_v K^\iota(A^{-1}h/r).
 \end{aligned}
$$
Their actions integrate against $r^{-4}dh$ on the input at $R$.
Thus $k$ gives $\mathcal T=\mathcal T_j^\iota$ and $k_G$ gives
$G_*^\iota=e^{-T}\mathcal T(e^T G)$. Denote the frozen scalar
action of $k_0$ by $\mathcal C_0$. Both $k$ and $k_0$ have zero
integral. In particular, $\varrho_v\det A=1$ makes the frozen
numerator zero and the frozen denominator one by a linear change
of integration variables. The actual denominator is $1+O(\delta_p)$
by the uniform distortion bound, smoothness and
$\varrho_q=1+O(\delta_p)$.

For each fixed $h\in\mathcal H^\iota$ we have
$$
 [k(P,h)-k_0(h)]_x+[k_G(P,h)-k_0(h)I_4]_x\lesssim L_p\eta_m .
 \tag{B1}
$$
In fact
$\epsilon_F=\int_0^1(q(P+\theta h)-s_j(P))(h)\,d\theta$,
so $[\epsilon_F]_x\lesssim r\eta_m$ by (A3), (A5) and bounded
translation of the weight. This gives
$[\vartheta-\vartheta_0]_x+[\varrho_q(R)-\varrho_v]_x
\lesssim L_p\eta_m$. Apply smoothness to the profiles and integrate
the numerator difference to obtain $[\alpha]_x\lesssim L_p\eta_m$.
Finally both frame factors and their inverses are bounded, and
$[e(P)-A]_x+[e(R)-A]_x\lesssim L_p\eta_m$ by (A7). This proves
(B1) at fixed $t$ with the local norm in the variable $y$.

## Project first, then evolve

For a locally $C^1$ coordinate one-form $G$ as in [L6](L6.md),
real or complex, write $(f,F^{\rm curl})=\mathcal L G$ with
$f=\mathbf D^\alpha G_\alpha$, $F^{\rm curl}=dG$.
Assume $E_G(K)=\sup_K\|G\|_2$ and
$\mathcal F_G(K)=\int_K\|\mathcal L G\|_2\,ds$ finite. The system uses
$\partial_\alpha(\varrho_q H_q^{\alpha\beta}G_\beta)=\varrho_q f$
and $\partial_tG_i-\partial_iG_0=F^{\rm curl}_{0i}$. In the full
frame the same sources are
$\sum_a m^{aa}(e_aG(e_a)-G(\mathbf D_{e_a}e_a))$ and
$e_aG(e_c)-e_cG(e_a)-G([e_a,e_c])$. In particular no condition
is imposed on the three spatial curls. Set
$$
 \begin{aligned}
 \mathsf R(q)G&=(-\varrho_q H_q^{0\beta}G_\beta,(G_k)_{k=1}^3),\\
 \mathsf B^i(q)G&=(\varrho_q H_q^{i\beta}G_\beta,(\delta^i_kG_0)_{k=1}^3),\\
 \partial_t(\mathsf R(q)G)-\partial_i(\mathsf B^i(q)G)
  &=(-\varrho_q f,(F^{\rm curl}_{0k})_{k=1}^3).
 \end{aligned}                                                  \tag{B2}
$$
The density has the minus sign only in the first row of
$\mathsf R$. Both matrices are $O(\delta_p)$ from the values at
$q=0$. Their changes from the values at $v$ have local norm
$O(L_p\eta_m)$ by (A5).

We detail the calculation for either (B2) or the frame system
used below. Denote the variable matrices by $R_s,B_s^i$, the frozen
matrices by $\bar R,\bar B^i$, the column
by $V$ and the source by $H$. Throughout, both pairs are within
$O(\delta_p)$ of the flat matrices
$$
 R_{\rm flat}=I_4,\qquad
 B_{\rm flat}^i V=(V_i,(\delta^i_k V_0)_{k=1}^3),
 \qquad [R_s-\bar R]_x+\sum_i[B_s^i-\bar B^i]_x\lesssim L_p\eta_m .
$$
Write $\mathcal D_0=\bar R^{-1}\bar B^i\partial_i$ and
$\mathsf D_0(\kappa)=\bar R^{-1}\bar B^i\kappa_i$.
With $\partial_s(R_sV)-\partial_i(B_s^iV)=H$ put
$$
 Z=\bar R^{-1}R_sV=V+E_s V,\qquad
 J_s^i=\bar R^{-1}(B_s^i-\bar B^i\bar R^{-1}R_s),\qquad
 [E_s]_x+\sum_i[J_s^i]_x\lesssim L_p\eta_m .
$$
Apply $\Pi=\Pi_\lambda=\pi(rD_x)$ on each component, $\pi$ smooth
supported on $1/2\le|\kappa|\le2$. The exact equation is
$$
 (\partial_s-\mathcal D_0)\Pi Z
   =\partial_i\Pi(J_s^i V)+\bar R^{-1}\Pi H .                   \tag{B3}
$$
The projection acts on the whole flux. In particular two high
inputs with a much lower output are included at the derivative
cost $r^{-1}$. No estimate for a differentiated coefficient is
needed here.

Let $U_0(\tau)=\exp(\tau\mathcal D_0)$ on the output band.
For the signed time shifts just obtained, Duhamel gives
$$
 \begin{aligned}
 \Pi V(t+\tau)={}&U_0(\tau)\Pi V(t)
     +U_0(\tau)\Pi(E_tV(t))-\Pi(E_{t+\tau}V(t+\tau))\\
   &+\int_t^{t+\tau}U_0(t+\tau-s)
       \big(\partial_i\Pi(J_s^iV(s))+\bar R^{-1}\Pi H(s)\big)\,ds .
 \end{aligned}                                                  \tag{B4}
$$
For (B2) this holds at **every** time, including the two faces.
Indeed the projected equation has $L^1_s L^2_x$ right side
including $\mathcal D_0\Pi Z$, by the annular cutoff, bounded
coefficients, the energy supremum and integrable source.
Local continuity and uniform $L^2$ bounds give weak $L^2$ continuity
of $R_s V$ by compact approximation of test functions. Hence the
absolutely continuous representative of $\Pi Z$ agrees with each
actual trace. The same reasoning applies to the smooth frame
column used below. After projection, spatial evaluation is continuous
on the band by Bernstein, so the equalities of projected functions
hold pointwise for each frozen parameter pair.

## Inverting the frozen average

Insert just the first term of (B4) into $\Pi\mathcal C_0 V(t)$.
The multiplier on $\Pi V(t)$ at $\kappa=r\xi$ is
$$
 M(\kappa)=\varrho_v\int_{\mathbb R^4} K^\iota(A^{-1}a)
       e^{\mathrm i a_{\rm sp}\cdot\kappa}
       \exp(\mathrm i a^0\mathsf D_0(\kappa))\,da.              \tag{B5}
$$
The positive spatial sign comes from $y+z$.
At the plane $A=I_4$, $v=0$, $\mathsf D_0$ has the entries
$(\kappa\cdot V_{\rm sp},\kappa V_0)$. Its orthogonal eigenspaces
are the two lines $(1,\pm\kappa/|\kappa|)$ of eigenvalues
$\pm|\kappa|$ and the two-dimensional space
$\{(0,V_{\rm sp}):\kappa\cdot V_{\rm sp}=0\}$ of eigenvalue zero.
The multipliers checked in [L2-04, (7)](L2-04-result.md) are
$$
 |\kappa|^2\left(\int g_*(z)e^{\mathrm i z\cdot\kappa}\,dz\right)
 \begin{cases}
  \displaystyle\int\zeta(s)e^{\pm\mathrm i\iota s|\kappa|}\,ds
      &\text{on the two lines},\\
  1 &\text{on the stationary space}.
 \end{cases}
$$
On $1/3\le|\kappa|\le5/2$ the spatial integral is at least
$\cos(5/8)$, and both time factors have real part at least
$\cos(5/32)$. Thus the least singular value is bounded below on
this larger annulus. All derivatives in $\kappa$ of each fixed
order in (B5) stay bounded, by compact support and the matrix
exponential series. The changes of the parameters from the flat
values cost $O(\delta_p)$ there. Therefore a smooth inverse
$$
 \mathcal R(\kappa)=\chi_1(\kappa) M(\kappa)^{-1}
$$
exists for small $E$, with $\chi_1$ supported in the open larger
annulus and equal to one on $\operatorname{supp}\pi$. Extend
$\mathcal R$ by zero elsewhere. The derivative bounds are uniform.

For $|\tau'|\le r$, the kernels of $\mathcal R(rD_x)$, also when
composed with $U_0(\tau')$, $\Pi$ or both and a translation by
$|z|\le r$, are bounded in absolute value at $(x,y)$ by $Cw_x(y)$.
A spatial derivative of the convolution kernel adds $C/r$ in
place of $C$. This follows by integration by parts in $\kappa$
using $|\tau'/r|\le1$. In particular a product $ab$ under any
undifferentiated kernel costs at most $C[a]_x[b]_x$ at $x$.
The bounds hold with parameters chosen at $x$ **after** forming
the projected operators. No parameter depends on $y$ inside
these convolutions. The main operator on $\Pi G_*^\iota$ is bounded
on every $L^z$ by the common integrable envelope, even after that
evaluation.

For clarity set $W(t)=K\cap[t-r,t+r]\subseteq W_m$. Apply
$\mathcal R(rD_x)$ to the frozen average of (B4). Then
$$
 \begin{aligned}
 |\Pi V(t,x)-(\mathcal R(rD_x)\Pi\mathcal C_0V(t))(x)|
 &\lesssim L_p\eta_m
  \left([V(t)]_x+r^{-1}\int_{W(t)}[V(s)]_x\,ds\right)
      +\int_{W(t)}[\Pi H(s)]_x\,ds .
 \end{aligned}                                                  \tag{B6}
$$
Indeed the $E_t,E_{t+\tau}$ terms cost the indicated fixed value
and time average since the $z$ integral costs $O(r^3)$ against
$r^{-4}dh$. The derivative on $J_s^iV$ gives $r^{-1}$ and the
total absolute mass in $h$ is bounded. The source can retain
$\Pi$ on the input as written. It can also be left unprojected
with $\Pi$ absorbed into the kernel. In particular for an extra
source $a(s)b(s)$ one can add
$C\int_{W(t)}[a(s)]_x[b(s)]_x\,ds$ to the bound, by linearity.

For (B2) use $V=G$ and this last option for the bounded density
times the sources. Replace $\mathcal C_0 G$ by $G_*^\iota$ in
(B6). The projected difference at $x$ costs at most
$$
 C\int_{\mathcal H^\iota} r^{-4}
  [k_G(P,h)-k_0(h)I_4]_x [G(t+\tau,\cdot+z)]_x\,dh
 \lesssim L_p\eta_m\, r^{-1}\int_{W(t)}[G(s)]_x\,ds
$$
by (B1). Thus the absolute recovery error at $x$ is bounded by
$$
 C L_p\eta_m\left([G(t)]_x+r^{-1}\int_{W(t)}[G(s)]_x\,ds\right)
        +C\int_{W(t)}[\mathcal LG(s)]_x\,ds.                    \tag{B7}
$$
In passing to norms use
$\|[f]_x\|_{L^2_x}\lesssim\|f\|_2$ by Fubini and
$\|[f]_x\|_{L^\infty_x}\le r^{-3/2}\|f\|_2$. Minkowski takes the
time integrals outside these norms. Interpolating the two estimates
on the error alone and using the main operator bound gives
$$
 \|\Pi G(t)\|_z\lesssim\|\Pi G_*^\iota(t)\|_z+
 \lambda^{3(1/2-1/z)}
       \left(L_p\eta_m E_G(K)+\mathcal F_G(W_m)\right).
 \tag{B8}
$$
This is (L6.2), with powers $0,1,3/2$ for $z=2,6,\infty$.
In particular no $L^2_x$ norm of a pointwise time supremum was used.

## Plane, null jet and low output tests

* At $q=0$ on every admissible plane the chart has
  $\mathbf g=m$, $T=\partial_t$, $\varrho=1$, $e=I_4$.
  The physical shift can be nonzero. For $u=x\cdot\omega-t$,
  $n=b=1$ and $L'=L=\partial_t+\omega\cdot\partial_x$.
  Equation (B2) gives $\partial_tG_0=\partial_iG_i-f$,
  $\partial_tG_i=\partial_iG_0+F^{\rm curl}_{0i}$.
  A stationary transverse column has eigenvalue zero in $\mathsf D_0$
  and retains the entire spatial multiplier in (B5).
* For a nonzero null jet take $p=0$, $u=x^1-t$, $\xi=du$,
  $q=\kappa(u)\xi$, $\kappa\kappa'\ne0$. With flat sharp,
  $\varrho=1$, $\Theta=\kappa'\xi\otimes\xi$,
  $H_q=m^{-1}-\kappa^2\xi^\sharp\otimes\xi^\sharp$,
  $n=(1+\kappa^2)^{-1/2}$,
  $\beta_{\rm sh}=-n^2\kappa^2\partial_1$, $L'=\xi^\sharp$,
  $b=n^{-1}$. This is an exact local graph. For $v=a\xi$ the
  affine subtraction gives $R_v=0$, $Z=(\kappa-a)\xi^\sharp$
  and $\mathfrak h=(\kappa-a)^2\xi^\sharp$ in (A4).
  The nilpotent matrix $D=\xi^\sharp\otimes\xi$ has $D^2=0$.
  For collinear cutoff steps $s_l=\kappa_l\xi$,
  $Y_l=I_4-\frac12(\kappa_l^2+\sum_{i\le l}(\kappa_i-\kappa_{i-1})^2)D$
  by multiplication, with $\kappa_{-1}=0$. The Gram correction
  cancels the sum of squares and $e^{(l)}=I_4-\kappa_l^2D/2$.
  The full connection cancels its coordinate derivative since
  $U_{s_l}\otimes\partial_\alpha s_l=\kappa_l\partial_\alpha\kappa_l D$.
  For $G=dt$, $\mathsf R(q)G=(1+\kappa^2,0,0,0)$ and
  $\mathsf B^1(q)G=(-\kappa^2,1,0,0)$. Their differentiated first
  entries in (B2) both equal $-2\kappa\kappa'$. For
  $G=h(u)dx^2$ the divergence is zero while
  $F^{\rm curl}_{02}=-h'$ and $F^{\rm curl}_{12}=h'$.
  These are sign tests without a finite-energy assertion.
* At $\kappa=0$ the multiplier (B5) vanishes identically because
  the spatial profile has zero integral. Inverting it on a ball
  would fail even at the plane. At scale one on $|K|\le1$ the
  direct spatial ball bound $\|P_0G(t)\|_z\lesssim\|G(t)\|_2$
  suffices for the corresponding observation powers. For
  $|K|<r$ the bound $\|\Pi G(t)\|_z\lesssim
  \lambda^{3(1/2-1/z)}E_G(K)$ works directly since $m_r=\sigma(K)$.

## Conditional localization on the Codazzi columns

Now take **all** [L6](L6.md) hypotheses including [L5-04, (1)](L5-04-result.md),
the fixed anchor on $I$ and $\mathcal I(I)\le\eta_0\le1$.
Assume (L6.3) on every closed subinterval of $I$ for the same
$\lambda,\Pi$, graph and phases. Let $\sigma$ be a finite nonzero
positive measure on $K$, $m_r=\sup_a\sigma(K\cap[a,a+r])$ and
$\mathcal O=\Pi_\lambda(w,\Theta,\partial q,\lambda q)$ with
$w_{ab}=\Theta(e_a,e_b)$, $\partial=(\partial_t,\partial_x)$.
Use the global quantities
$$
 b_l=\mu_l\sup_J\|q_l\|_2+\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_l\|_2,
 \qquad D_j=D_j(J)=\sum_{l\ge0}\min(1,\mu_l r)b_l .
$$
We claim, on this **one** $K$,
$$
 \begin{aligned}
 \|\mathcal O\|_{L^2(d\sigma)L^\infty_x}
   &\lesssim\lambda^{3/2}\sqrt{m_r\log(1+\sigma(K)/m_r)}\,D_j,\\
 \|\mathcal O\|_{L^3(d\sigma)L^6_x}
   &\lesssim\lambda\,m_r^{1/3}\,D_j .
 \end{aligned}                                                  \tag{C1}
$$
Substituting the unaveraged column into (B8) would leave its full
energy in the error. A low spatial subtraction before the conservative
equation will retain $D_j$.

### Fixed low part at the observation time

Fix one column $b$, write $w_a=w_{ab}$, and for each observation
time $t$ keep
$$
 w^\circ=\mathsf S_{j-4}w(t)\quad(j\ge4),\qquad
 w^\circ=0\quad(j<4),\qquad V(s)=w(s)-w^\circ .
$$
The support of $w^\circ$ is in $|\xi|\le\lambda/8$.
Use [L0-02, (E1)](L0-02-energy.md) and
[L0-04, (1)](L0-04-result.md) for the telescoping increments of
$w$ and of the densitized frame source $\varrho_q\mathcal S$.
Here $\mathcal S$ consists of $m^{ca}e_c w_a$ and $e_cw_a-e_aw_c$
from [L0-01, (G16)](L0-01-geometry.md), with both moving slots.
Then
$$
 \sup_{s\in W(t)}\|V(s)\|_2+r\|\partial_x w^\circ\|_2\lesssim D_j,
 \qquad \|\Pi(\varrho_q\mathcal S)(s)\|_2\lesssim B(s)^2D_j .
 \tag{C2}
$$
In detail the $l$th increment of $w$ costs $C b_l$ in $L^2$
and $C\mu_l b_l$ after one spatial or time derivative.
The time difference over $|s-t|\le r$ costs
$C\min(1,r\mu_l)b_l$ by taking the smaller of the two bounds.
On the same increment $1-\mathsf S_{j-4}$ and
$r\partial_x\mathsf S_{j-4}$ cost this much by the multiplier
bounds $C\min(1,r|\xi|)$, allowing a fixed factor $16$.
For $j<4$ one has $\min(1,r\mu_l)\ge 1/8$. For the projected
source use the spatial version of the same comparison with $\Pi$
and the factor $B(s)^2$. All these computations include $l=0$ and
large $l$ returning to low output. They require no Fourier support of
the nonlinear increments. In particular
$\|\Pi w(t)\|_2\lesssim D_j$ at all times.

### Conservative equation for the scalar frame entries

Define matrices acting on a column $Z$ by
$$
 \mathsf P^\alpha Z=\varrho_q
 \left(e_0^\alpha Z_0-\sum_{a=1}^3e_a^\alpha Z_a,\quad
       (e_0^\alpha Z_k-e_k^\alpha Z_0)_{k=1}^3\right).
$$
Then $\mathsf P^\alpha\partial_\alpha w=
\varrho_q(-\mathcal S_{\rm tr},(\mathcal S_{0k})_{k=1}^3)$,
where $\mathcal S_{0k}=e_0w_k-e_kw_0$. The divergence of the
matrix satisfies
$\|\partial_\alpha\mathsf P^\alpha\|_\infty\lesssim B^2$ by
$\partial_\alpha(\varrho_q e_a^\alpha)=
 \varrho_q\operatorname{div}_{\mathbf g}e_a$ and L0.
Set $R_s=\mathsf P^0$, $B_s^i=-\mathsf P^i$ at time $s$.
Freeze them at $(v,A)$ to define $\bar R,\bar B^i$ in (B3)–(B6).
The flat values are identical to those of (B2). Their local
changes satisfy the required estimates by (A5), (A7).
Since $w^\circ$ is fixed in $s$,
$$
 \begin{aligned}
 \partial_s(R_s V)-\partial_i(B_s^i V)
  &=H_1+ \bar B^i\partial_i w^\circ+
                (B_s^i-\bar B^i)\partial_i w^\circ,\\
 H_1&=\varrho_q(-\mathcal S_{\rm tr},(\mathcal S_{0k})_k)
          +(\partial_\alpha\mathsf P^\alpha)V,\qquad
 \|\Pi H_1(s)\|_2\lesssim B(s)^2D_j \quad(s\in W(t)).
 \end{aligned}                                                  \tag{C3}
$$
The last bound follows from (C2) and the matrix divergence.
The constant part $\bar B^i\partial_i w^\circ$ disappears after
projection for each frozen parameter. For the remaining product
use the last option in (B6), costing
$C L_p\eta_m r[\partial_x w^\circ]_x$. By (C2) and the two local
norm bounds following (B7), the errors in (B6) at the selected
parameters have $L^z_x$ norm at most
$C\lambda^{3(1/2-1/z)}(L_p\eta_m+\eta_m^2)D_j$. Keep the operator
$\mathcal R(rD_x)\Pi\mathcal C_0$ in the main term until replacing
the frozen chord.

Because $\Pi w^\circ=0$, one has
$\Pi\mathcal C_0 V(t)=\Pi\mathcal C_0 w(t)$. Use (B1) for the
scalar kernels to replace $\mathcal C_0 w$ by $\mathcal T w$
under $\mathcal R(rD_x)\Pi$. On $V$ repeat (B7) with (C2).
On $w^\circ$ both kernels annihilate constants, so at each $y$
one can replace $w^\circ(y+z)$ in their difference by
$w^\circ(y+z)-w^\circ(y)$. For each fixed $|z|\le r$ this has
$L^2$ norm at most $r\|\partial_x w^\circ\|_2\lesssim D_j$.
Apply the weighted product bound before integrating in $h$,
then Minkowski as for (B7). Both replacements cost at most
$C\lambda^{3(1/2-1/z)} L_p\eta_m D_j$.

The remaining main operator $\mathcal R(rD_x)$ on $\Pi\mathcal T w$
has the integrable envelope following (B5). Define
$G_b^\iota=e^{-T}\mathcal T w$. By the audited [L2.3](L2-04-result.md),
using interval $K$ and $r\le|K|$,
$$
 E_{G_b^\iota}(K^\iota)\lesssim D_j,\qquad
 \mathcal F_{G_b^\iota}(K^\iota)\lesssim\mathcal I(K)D_j .
 \tag{C4}
$$
Here $D_j(K)\le D_j(J)$. The smooth graph, interior supports and
positive denominator yield locally $C^1$ forms up to both faces.
For the main norm use
$$
 (\Pi\mathcal T w)(t,x)=A_x^T(\Pi G_b^\iota)(t,x)+
 \big(\Pi((e^T-A_x^T)G_b^\iota)\big)(t,x).
$$
The second term costs $C L_p\eta_m[G_b^\iota(t)]_x$ by (A7).
Consequently for the full array of columns
$$
 \|\Pi w(t)\|_z\lesssim
 \sum_b\|\Pi G_b^\iota(t)\|_z+
 \lambda^{3(1/2-1/z)}(L_p\eta_m+\eta_m^2)D_j .
 \tag{C5}
$$

### Returning to the coordinate tensors and the slope

Write $C(q,e)w=(\Theta,\partial q)$ via
$\Theta=e^{-T}w e^{-1}$, $\partial q=a_q^{-1}\Theta$, and
$w=\mathsf F(q,e)\partial_x q$ via the solved time row in
[L1-02, (B1)–(B2)](L1-02-reconstruction.md). These formulas now use
the full matrix $w$. By (A5), (A7) and $|d_v a_v|\lesssim L_p$,
$[C(q,e)-C(v,A)]_x\lesssim L_p\eta_m$. Applying $\Pi$ to
$C(q,e)(w-w^\circ)$ therefore costs $C|\Pi w(t,x)|$ at $x$
plus $C L_p\eta_m[V(t)]_x$, with the latter handled by (C2).

To estimate $\Pi(C(q,e)w^\circ)$ assume $j\ge4$. Its part with
$\mathsf S_{j-4} C$ vanishes since the two input supports add to
$|\xi|\le\lambda/4$. For $C_{\rm hi}=(1-\mathsf S_{j-4})C$ we have
$$
 \|C_{\rm hi}(t)\|_2
 \lesssim L_p\sum_l\min(1,(\mu_l r)^2)\|q_l(t)\|_2
 \lesssim L_p r D_j .                                           \tag{C6}
$$
Indeed [L1-02, (B4)](L1-02-reconstruction.md) bounds the $l$th
increment of $C$ in $L^2$ by $C' L_p\|q_l\|_2$ and after two
spatial derivatives by $C' L_p\mu_l^2\|q_l\|_2$. The high cutoff
annihilates the constant and costs the smaller bound with the
second multiplied by $O(r^2)$. For $\mu_l\le\lambda$ the factor
$r^2\mu_l^2$ equals $r\mu_l\min(1,r\mu_l)$. Above $\lambda$ the
last expression is at least one. Both derivatives in (B4) are
useful for the low inputs here.

We also have the uniform bound
$$
 \|w^\circ\|_\infty\lesssim r^{-1}\eta_m .                      \tag{C7}
$$
To see this, (B3) of L1-02 gives
$\|\mathsf F\|_\infty\lesssim1$ and
$\|\partial_x\mathsf F\|_3\lesssim L_p E$ by Bernstein and summing
$\mu_l^{3/2-(1+\gamma)}$ on the nonconstant part. At each $x$,
integrate by parts in $\mathsf S_{j-4}(\mathsf F\partial_x q)(t,x)$,
writing $\partial_y q(t,y)=\partial_y(q(t,y)-v_x)$ inside the integral.
For its Schwartz kernel $k_{j-4}(x-y)$ at scale $16r$,
$$
 \|w_x^{-1/2}\partial_y k_{j-4}(x-\cdot)\|_2
   +\|w_x^{-1/2} k_{j-4}(x-\cdot)\|_6\lesssim r^{-1}.
$$
These costs are $r^{3/2-4+3/2}$ and $r^{3/2-3+1/2}$, respectively.
Apply Cauchy–Schwarz to the kernel derivative and Hölder with
$2,3,6$ to the coefficient derivative, using (A5). This proves
(C7) at the actual observation time. In particular even a large
$B(t)$ causes no extra term.

Combining (C6) and (C7), the output kernel from $L^2$ to $L^z$
costs $\lambda^{3(1/2-1/z)}$, giving the same error as in (C5).
Finally $\Pi\lambda q$ is recovered from $\Pi\partial_xq$ by the
multipliers $-\mathrm i\kappa_i|\kappa|^{-2}\chi_1(\kappa)$,
$\kappa=r\xi$, summed over $i$. Their kernels are uniformly in
$L^1$. This proves (C5) also for $\mathcal O$.

### Observation norms

Apply (L6.3) with the restricted measure on each half to (C4).
A zero measure contributes zero. For the other halves both
$m_r$ and the total mass can only decrease. The function
$a\log(1+b/a)$ is increasing in $a,b>0$, so using the global
values costs at most a constant after adding the two halves.
A midpoint atom can occur twice. For the errors in (C5) take
$(p_{\rm obs},z)=(2,\infty),(3,6)$. Each cell has measure at
most $m_r$, and
$$
 \left(\sum_m\sigma(C_m\cap K)(L_p\eta_m+\eta_m^2)^{p_{\rm obs}}
       \right)^{1/p_{\rm obs}}
 \lesssim m_r^{1/p_{\rm obs}}\big(L_p\sqrt{\mathcal I(K)}
                                      +\mathcal I(K)\big)
$$
by overlap and $\ell^2\subseteq\ell^{p_{\rm obs}}$. Closed grid
edges only duplicate an atom a bounded number of times.
This proves (C1) since $\log(1+\sigma(K)/m_r)\ge\log 2$.

When $|K|<r$ use $\|\Pi w\|_2\lesssim D_j$ from (C2).
For $\Pi\Theta$ use $\|C(q,e)V(t)\|_2\lesssim D_j$ by (C2).
If $j\ge4$ also use (C6) with
$\|w^\circ\|_\infty\lesssim r^{-1} E$ obtained as in (C7)
from $[q]_x\lesssim E$ with $v_x=0$. For $\Pi\partial q$ and
$\Pi\lambda q$ finite overlap with the $q_l$ gives the bound
directly. Bernstein and $m_r=\sigma(K)$ finish this case.
For the ball with $\lambda=1$ and $P_0$ in place of $\Pi$ use
$\sup_J(\|q\|_2+\|\partial q\|_2+\|\Theta\|_2+\|w\|_2)
\lesssim D_0$ by absolute summation and the pointwise inverse
formulas. Again $m_1=\sigma(K)$.

The remaining hypothesis for (C1) in this calculation is precisely
(L6.3) for the one-forms in (C4). No observation bound is used
to establish (L6.1) or (L6.2). There is no count of dispersive
intervals, estimate of $\mathcal I(J)$ from a trace, or construction
of a graph here.

## Sources

The inputs are local. Versions below are SHA-256 prefixes.

| File | Locator | Version |
|---|---|---|
| [L6](L6.md) | Setting, A–C | 8A59FCCD6F83 |
| [Notation](../notes/notation.md) | Slopes, frames and spatial blocks | F19C3033D2F3 |
| [L0 geometry](L0-01-geometry.md) | (G2)–(G10), (G16) | C4F7A45D3F07 |
| [L0 energy](L0-02-energy.md) | (E1) | 69B891CCC577 |
| [L0 synthesis](L0-04-result.md) | (1)–(2), (6)–(7) | D3AA92EC7352 |
| [L1 current](L1-01-current.md) | (C1)–(C4), (C8)–(C10) | 5E965E162F25 |
| [L1 blocks](L1-02-reconstruction.md) | (B1)–(B4) | 3A8E1E07937E |
| [L2](L2.md) | A–B, profiles and (L2.3) | 585378C78709 |
| [L2 synthesis](L2-04-result.md) | (4)–(7) and the proof of (L2.3) | D13B131FD99B |
| [L5 synthesis](L5-04-result.md) | Scope and (1), only for the conditional application | 4EC3D07D5F48 |
