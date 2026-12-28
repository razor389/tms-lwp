# A0-01 · Mixed phase derivatives on the affine graph

21 December 2026 · [Audit question](A0.md) · [Trace proof](A0-01.md) · [Conventions](../notes/notation.md)

We derive the optical inputs to the trace proof on a given smooth
Sobolev graph. The extra estimate is (D6) below. It keeps smallness
after differentiating the inverse ray Jacobian at the scales used
in the operator. It also avoids any interpolation of phase errors.

## Normalization and inputs

Use the slice-preserving linear map $y=C(t_{\rm orig},x_{\rm orig})$
of [L1-01 (2)](L1-01.md). In detail, for $|p|\le A_1$,
$Q_p=1+m^{-1}(p,p)\ge q_1>0$, set
$$
 D_p=(I+p_{\rm sp}p_{\rm sp}^T)^{1/2},\quad
 n_p=\sqrt{Q_p}/\det D_p,\quad
 \beta_p=p_0D_p^{-2}p_{\rm sp},\quad
 y=(n_p t_{\rm orig},D_p(x_{\rm orig}+\beta_p t_{\rm orig})).
$$
Then $C^TmC=m+p\otimes p$, $\det C=\sqrt{Q_p}$, with both maps
uniformly bounded. Write $y=(t,x)$, $\ell=C^{-T}p$,
$q=dF$, where the original height is
$\phi=p\cdot(t_{\rm orig},x_{\rm orig})+F(y)$.
For a slope $r$ put
$$
 \mathbf g_r=m+\ell\otimes r+r\otimes\ell+r\otimes r,\quad
 U_r=\mathbf g_r^{-1}(\ell+r),\quad
 a_{Z,r}=Q(p+C^Tr)^{-1/2},\quad Q(v)=1+m^{-1}(v,v).
$$
Indeed the embedding is $E_0 y+ZF(y)$ with
$E_0 y=(C^{-1}y,p(C^{-1}y))$ and $Z$ the ambient unit vertical.
At slope $r$ the tangent matrix is $H_r=E_0+Zr$ and
$Z=H_r U_r+a_{Z,r}\nu_r$ by orthogonal projection and the upward
graph normal. In particular $1-(\ell+r)(U_r)=a_{Z,r}^2$.
Second derivatives of the embedding give
$\Theta=a_{Z,q}\partial^2 F$ and $\mathbf\Gamma=U_q\partial^2 F$.
Use only the exact equation $\mathbf g_q^{\alpha\beta}F_{\alpha\beta}=0$
and $q\in C H^\infty$ on the given closed slab, with
$e=\sup_I\|q\|_{H^{7/4}_x}$ small. This gives harmonic coordinates
and the solved system $q_t=H^i(q)\partial_i q$ by
$\partial_t q_i=\partial_i q_0$ and $\mathbf g_q^{00}$ bounded
away from zero. Its matrices are analytic on a common small ball.

Take the scales of [A0](A0.md), $d_I=|I|>0$,
$M=2^{j_*}\simeq\lambda^{1/(1+\sigma)}$, $a=S_{j_*}F$, $h=F-a$,
$S_j=\rho(2^{-j}D_x)$ for a fixed smooth real even cutoff equal to
one through radius one and zero beyond two. Use $P_0=S_0$,
$P_j=S_j-S_{j-1}$ for $j\ge1$. Put
$$
 \begin{gathered}
 B_\sigma^2=\sum_{j\ge0}2^{2\sigma j}\|P_j q\|_\infty^2,\quad
 X=\int_I B_\sigma^2\,dt,\quad
 H=M^{1-\sigma},\quad P=1+Md_I,\quad D=H\sqrt{d_I X},\\
 d_I,X\le\delta\lambda^{-(1-\sigma)/(1+\sigma)},\quad
 D+\lambda M^{-2\sigma}X\lesssim\delta,\quad MP\lesssim\lambda .
 \end{gathered} \tag{D1}
$$
All constants allow the fixed affine bounds, scale comparabilities
and profiles. No high Sobolev norm enters a quantitative bound.

## Coarse and tail estimates

Write $A(t)=\min(H B_\sigma(t),eM^{3/4})$. For $r=2,3$,
$$
 \begin{aligned}
 \|\partial_x^k\partial_{t,x}^r a\|_\infty
     &\lesssim_k M^{k+r-2} A(t),\\
 M\|h\|_\infty+\|dh\|_\infty
     &\lesssim\min(M^{-\sigma}B_\sigma(t),eM^{-1/4}),\\
 \||\xi|^{11/4}\widehat h\|_2&\lesssim e,\qquad
 \int(M+|\xi|)|\widehat h(\xi)|\,d\xi\lesssim e M^{-1/4}.
 \end{aligned} \tag{D2}
$$
For the last two lines sum spatial inputs above the cutoff, using
an inverse spatial derivative on the height. In the Fourier integral
apply Cauchy–Schwarz above $M$, where
$\int_{|\xi|\ge M}|\xi|^{2-11/2}\,d\xi\lesssim M^{-1/2}$.
The time component of $dh$ uses the time component of $q$.

Here are details for all time slots in the first line. Write $q_m$
for the block at dyadic $m\ge1$, including the unit ball,
$u_m=m^{7/4}\|q_m\|_2$, $\sum u_m^2\lesssim e^2$. Then
$\|\partial_x q_m\|_\infty\lesssim\min(m^{1-\sigma}B_\sigma,
m^{3/4}u_m)$. For an analytic matrix $G(q)$ from the solved system,
$\|G(q)-G(0)\|_{H^{7/4}}\lesssim e$ by the convergent series
and the algebra bound from $\|\widehat q\|_1\lesssim e$.
In $S_{j_*}(G(q)\partial_i q)$ sum $m\le16M$ in $L^\infty$
at cost $C A$. For $m>16M$ the coefficient below $m/8$ with
the indicated cutoff gives zero by support. The remaining coefficient
costs $Ce m^{-7/4}$ in $L^2$. Applying the final kernel from
$L^2$ to $L^\infty$ costs in total at most
$$
 C M^{3/2}\sum_{m>16M} e m^{-7/4}
   \min(m^{1-\sigma}B_\sigma,e m^{3/4})
 \lesssim\min(e M^{3/4-\sigma}B_\sigma,e^2 M^{1/2}).
$$
This covers $r=2$. An extra spatial derivative costs $CM$.
For the remaining derivative use
$$
 q_{tt}=\partial_i(H^iH^l\partial_l q)
        +dH^i[q_t]\partial_i q-dH^i[\partial_i q]q_t .
$$
The first term costs $C M A$ after smoothing. In the products
substitute the solved equation and order the two differentiated
inputs $m\ge m'$. Through $m\le M$ sum in $L^\infty$ on both,
at cost $C\min(eB_\sigma M^{7/4-\sigma},e^2 M^{3/2})$.
For $m>M$ put the larger derivative in $L^2$ and use
$$
 M^{3/2}\sum_{m>M}m^{-3/4}u_m
    \sum_{m'\le m}\min((m')^{1-\sigma}B_\sigma,(m')^{3/4}u_{m'})
 \lesssim \min(eB_\sigma M^{7/4-\sigma},e^2 M^{3/2}).
$$
The first comparison sums $m^{1/4-\sigma}$, the second uses
the summable kernel $(m'/m)^{3/4}$ on the square sequence.
Coefficients outside these derivatives are bounded pointwise.
Both bounds fit $CM A$. This includes arbitrarily low product
output. Further spatial derivatives cost $C_k M^k$ by the cutoff.

Choose one interior $t_*$ with $B_\sigma(t_*)^2\le2X/d_I$ for
all directions. If $X=0$ the slope vanishes, and the flat
formulas apply. Set $K=A(t_*)+H^2X$, $E=A+K$. Then
$$
 \int_I A\le D,\quad \int_I A^2\le H^2 X,\quad
 d_I K\lesssim D+D^2,\quad \|E\|_{L^2_I}\lesssim H\sqrt X,\quad
 E/M\lesssim eM^{-1/4}+\delta M^{-\sigma}. \tag{D3}
$$
These comparisons use only (D1). In particular the estimate on the
initial Hessian uses the averaged slice even for concentrated bursts.

## Rays and covariant Hessian

Use $\mathbf g_a$ as shorthand for $\mathbf g_{da}$ and similarly
$U_a,a_{Z,a}$. Its second form and connection have the formulas
above with $F$ replaced by $a$. No equation is assumed for $a$.
For every fixed number of $M^{-1}\partial_x$ derivatives,
$\mathbf\Gamma_a$ costs $C A$, and $\mathbf R_a$ costs $C A^2$
by Gauss with $\Theta_a=a_{Z,a}\partial^2 a$.
This keeps the full curvature, in particular
$\mathbf{Ric}_a(V,V)=(\operatorname{tr}_{\mathbf g_a}\Theta_a)
\Theta_a(V,V)-\mathbf g_a^{-1}(\Theta_a(V,\cdot),\Theta_a(V,\cdot))$.

Extend $u$ homogeneously to $\mathscr U(t,x,\eta)$ with data
$x\cdot\eta$ at $t_*$, first for $\eta$ on a fixed unit annulus.
For $Y=d_{t,x}\mathscr U$ take the future branch
$$
 -Y_0=\mathcal H(t,x,Y_{\rm sp}),\qquad
 \mathcal H(t,x,\zeta)=n_a|\zeta|_{g_a^{-1}}-\beta_a\cdot\zeta .
$$
Here $g_a$ is the slice metric, $n_a=1+O(e)$,
$\beta_a=O(e)$ and $T_a=n_a^{-1}(\partial_t-\beta_a)$.
Write $V=\mathbf g_a^{-1}Y$, $W=V/V^0=(1,w)$,
$\mathcal L=\partial_t+w\cdot\partial_x$,
$S=\mathbf D_a^2\mathscr U$ and $\mathscr C=(\ell+da)(V)$.
On the unit sphere $L'_a=V$ is affine, $b_a^{-1}=-T_a(u)\simeq1$,
$L_a=b_aV=T_a+N_a$. In particular $V^0>0$.
The Hamilton equations $\dot x=\partial_\zeta\mathcal H=w$,
$\dot\zeta=-\partial_x\mathcal H$ imply $|\zeta-\eta|\lesssim D$
by $|\partial_x\mathcal H|\lesssim A|\zeta|$. Thus $V^0\simeq1$.
The momentum estimate holds in both time directions.

For completeness, these rays start with identity spatial Jacobian.
While the map from initial positions is invertible, transport the
initial phase along rays. Its differential in the initial position
is the final momentum paired with the differential of the position
because the time derivative of this pairing vanishes by homogeneity of
$\mathcal H$ and the Hamilton equations. Thus the spatial gradient
is $\zeta$, and transport gives the stated root. Differentiating
the eikonal gives $S(V,\cdot)=0$. Commuting one derivative on the
covector $Y$ gives
$$
 \begin{aligned}
 \partial_\mu Y_\nu&=S_{\mu\nu}+(\mathbf\Gamma_a)^\gamma_{\mu\nu}Y_\gamma,\\
 \mathbf D_{a,V}S&=-S\mathbf g_a^{-1}S-\mathbf R_a(\cdot,V,\cdot,V).
 \end{aligned} \tag{D4}
$$
Indeed the commutator on slot $\nu$ contributes
$-V^\rho(\mathbf R_a)^\gamma{}_{\nu\rho\mu}Y_\gamma$.
Initially $S_{ij}=-\mathscr C\,a_{ij}$ and all time slots follow
by $S(V,\cdot)=0$. Divide by $V^0$ and expand covariant derivatives
on both slots. On the segment of existence from the anchor,
$$
 |S|\le C K+C\int (A|S|+|S|^2)\,dt
$$
using the unoriented segment integral. A bound $2CK$ improves to
$3CK/2$ by (D3) for small $\delta$. By (D4),
$|\partial_x w|\lesssim E$. The spatial ray Jacobian differs from
identity by at most $\exp(C\int_I E)-1<1/2$. Its displacement is
then Lipschitz with constant less than $1/2$, so the ray map has a
global inverse by contraction. This continues the construction
through both ends of $I$. Indeed the Hamilton ODE has bounded speed,
momentum in a compact annulus and bounded coefficient derivatives
at each fixed cutoff. Its position derivative remains uniformly
invertible with this strict margin, including at a proposed first
exit. Only the continuation argument uses cutoff-dependent smoothness.

## Transporting the mixed derivative

Set $Z_i=\partial_{\eta_i}\mathscr U$ in this paragraph, distinct
from the ambient vertical $Z$. Differentiation of the eikonal gives
$\mathcal L Z_i=0$ with $Z_i(t_*)=x^i$. For the matrix
$B_{ij}=\partial_{x^j} Z_i$ one has
$$
 \mathcal L B=-B\,\partial_x w,\qquad
 (\partial_x w)_{ij}=\partial_{x^j}w^i,\qquad B(t_*)=I_3. \tag{D5}
$$
Use $\mathcal D^n$ for any product of $n$ derivatives from
$M^{-1}\partial_x,P^{-1}\partial_\eta$ on this annulus.
We claim at every fixed finite order
$$
 \boxed{\displaystyle
 |\mathcal D^n S|\lesssim_n K,\qquad
 |\mathcal D^n(B-I_3)|\lesssim_n D+D^2.} \tag{D6}
$$
Order zero follows from (D3)–(D5). Induct jointly on $n$. The
following order of operations prevents a loss of one derivative.

* At order $n\ge1$ first differentiate $Y_{\rm sp}$. With only
  spatial derivatives, use the first identity of (D4) at order $n-1$,
  costing $C_n E/M$. If a momentum derivative occurs, use
  $\partial_{\eta_i}Y_j=B_{ij}$ for spatial $j$ and order $n-1$
  on $B$. This costs $C_n/P$. The same two bounds hold for
  $Y_0,V,W,\mathscr C$ by smooth composition with $da,Y_{\rm sp}$,
  since positive scaled spatial derivatives of $da$ cost $C_n A/M$.
* Commute the coordinate equation for $S$ in (D4) through order $n$.
  Each transport commutator for a field $G$ has the form
  $M(\mathcal D^\beta w)(M^{-1}\partial_x)\mathcal D^{\alpha-\beta}G$,
  $0<\beta\le\alpha$, $|\alpha|=n$. The first factor including $M$
  costs $C_n(E+M/P)$. The last factor has order between one and
  $n$. The remaining terms in the equation are contractions of
  $\mathbf\Gamma_a W S$ on the two slots,
  $(V^0)^{-1}S\mathbf g_a^{-1}S$ and
  $(V^0)^{-1}\mathbf R_a(\cdot,V,\cdot,V)$. Thus the top derivatives
  of $S$ have coefficient $C_n(E+M/P)$ and source at most
  $C_n((E+M/P)K+A^2)$. Their initial size is $O_n(A(t_*))$ by
  the initial slot formulas. Since $M d_I/P\le1$, (D3) and Gronwall
  give $C_n K$.
* Now differentiate $\partial_x w$ to order $n$. It is a smooth
  linear combination of $S$ and $\partial^2 a$ with coefficients
  depending on $da,Y_{\rm sp}$ by (D4) and the root formula.
  Its cost is $C_n E$, including at the top order just obtained.
  In the commutator for $B$ the last factor always differentiates
  $B-I_3$. The top derivatives in (D5) therefore have coefficient
  $C_n(E+M/P)$ and source at most
  $C_n(E+(E+M/P)(D+D^2))$. They start at zero. Gronwall gives
  $C_n(D+D^2)$, proving (D6).

These are inequalities for the sum over the finitely many top
components along characteristics. The integral of $M/P$ need only
be bounded. Its contribution to the source for $B-I_3$ always
carries a small lower derivative. No order-dependent decrease of
the slab length is needed.

## Consequences for symbols

By homogeneity $Y_{\rm sp}=B^T\eta$. Thus
$\mathcal D^n(Y_{\rm sp}-\eta)=O_n(D+D^2)$, including pure spatial
derivatives. All scaled spatial derivatives of $da$ are $O_n(e)$ by
the cutoff kernel. Composition with the root and its spatial momentum
gradient gives
$$
 |\mathcal D^n(Y_0+|\eta|,w-\eta/|\eta|)|\lesssim_n e+D+D^2 .
$$
For a first unscaled momentum derivative, $\partial_\eta Y_0=-Bw$
by transport of the foot. Since $w=\partial_\zeta\mathcal H(t,x,Y_{\rm sp})$
and $\partial_{\eta_i}Y_j=B_{ij}$ for spatial $j$, the chain rule
with (D6) also gives
$\|w-\omega\|_{L^\infty_{t,x} C^1_\omega}\lesssim e+D+D^2$
on the sphere. The unscaled first $\eta$ derivatives of $Y,V,\mathscr C$
have bounded scaled derivatives of every fixed order. For an unscaled
spacetime derivative of $\mathscr C$,
$$
 d\mathscr C=S(U_a,\cdot)+a_{Z,a}^2\partial^2 a(V,\cdot),\qquad
 |\mathcal D^n d\mathscr C|\lesssim_n E,\quad
 |\mathcal D^n\partial^2\mathscr C|\lesssim_n M E. \tag{D7}
$$
Indeed $\mathscr C$ pairs $V$ with the differential of
$\ell(y)+a$, whose coarse covariant Hessian is
$(1-(\ell+da)(U_a))\partial^2a$. For the second derivative use (D4)
to bound $\mathcal D^n\partial_t S$ by
$C_n(MK+AK+K^2+A^2)\lesssim_n ME$, recovering the transport term
by one extra scaled spatial derivative of $S$. The spatial
derivatives cost $C_n MK$. Use (D2) for the third derivatives of
$a$ and (D4) for the derivatives of $Y$.
For later use, $|\partial_\eta d\mathscr C|\lesssim M$ even when
$PE$ is large. Indeed $\partial_x\partial_\eta Y$ costs $CM$ by
$(\partial_\eta Y_0,\partial_\eta Y_{\rm sp})=(-Bw,B)$, and
$\partial_t B= -w\cdot\partial_x B-B\partial_x w$ costs $CM$.
Also $|\partial_t w|\lesssim E$ by (D4). This gives the same $CM$
bound for $\partial_t\partial_\eta Y$ and hence for the mixed
derivative of $\mathscr C$. In particular
$$
 \|d(hc)\|_{L^\infty_x C^1_\omega}
      \lesssim\min(M^{-\sigma}B_\sigma,eM^{-1/4})
$$
on the sphere. Together with $Y$ close to the flat covector this
gives $-T(v),|\nabla v|_g\simeq1$ on the full graph.

For sign $\epsilon=\pm1$ define, now at actual frequency $\xi$,
$$
 U_\epsilon=\epsilon\mathscr U(t,x,\epsilon\xi),\qquad
 C_\epsilon=\epsilon\mathscr C(t,x,\epsilon\xi),\qquad
 \Phi_\epsilon=U_\epsilon+h C_\epsilon .
$$
Let $[\,\cdot\,]_m$ denote the supremum of all derivatives through
**total** order $m$ in $M^{-1}\partial_x,M\partial_\xi$ on any
fixed compact annulus in $\xi/\lambda$. For either sign suppress
$\epsilon$ on $U,C$ and write $dU_{\rm flat}=(-\epsilon|\xi|,\xi)$.
The bounds needed below are
$$
 \begin{aligned}
 [\partial_\xi\partial_x U-I_3]_{15}
       +[(dU-dU_{\rm flat})/\lambda]_{15}&\lesssim e+\delta,\\
 [\partial_\xi C]_{16}+[C/\lambda]_{15}
                      +[dU/\lambda]_{15}&\lesssim1,\\
 [dC/\lambda]_{15}&\lesssim E,\qquad
 [\partial^2 C/\lambda]_{15}\lesssim M E,\qquad
 [\mathbf D_a^2 U/\lambda]_{15}\lesssim K .
 \end{aligned} \tag{D8}
$$
The first term alone costs $C(D+D^2)$. On **all** nonzero rays
the following bounds hold by homogeneity,
$$
 |\partial_x^k\partial_\xi(\partial_x U-I_3\xi)|\lesssim_k
       (D+D^2)M^k\quad(0\le k\le16),\qquad
 |\partial_x^k\partial_\xi C|\lesssim_k M^k\quad(0\le k\le17).
 \tag{D9}
$$
Indeed take $\eta=\epsilon\xi/\lambda$. A first frequency derivative
of a degree-one field in actual frequency uses an unscaled first
derivative on the unit annulus. Each further scaled derivative
$M\partial_\xi$ costs at most $MP/\lambda\lesssim1$ on scaled
bounds there. The reflected sign gives the same spatial identity
matrix. Estimates (D6) through order 17 suffice for (D8)–(D9),
including the order 16 needed for $\partial_t S$ in (D7).
The first two lines of (D8), its $dC$ bound and (D9) suffice
for the traces. The second derivative bounds serve the wave error.

## Exact cancellation and two limiting cases

For the plus sign on the unit sphere the ambient vector $H_{da} V$
is null. Its difference from $H_q V$ is $-ZVh$, its normal
pairing on the full graph is $-a_{Z,q} Vh$ and its restriction
as a covector is $du+c\,dh$. Project out the normal and then
add $h\,dc$ for $dv$. With $p_{\mathbf g}(\zeta)=\mathbf g^{-1}(\zeta,\zeta)$
this gives
$$
 \begin{aligned}
 p_{\mathbf g}(dv)
 &= -a_{Z,q}^2(Vh)^2+2h\mathbf g^{-1}(du+c\,dh,dc)+h^2p_{\mathbf g}(dc),\\
 \square_{\mathbf g}v
 &=\mathbf g^{\alpha\beta}(S_{\alpha\beta}+2c_\alpha h_\beta)
                           +h\square_{\mathbf g}c .
 \end{aligned} \tag{D10}
$$
For the second line use $\partial^2 u=S+c\partial^2 a$ and
$\mathbf g^{\alpha\beta}F_{\alpha\beta}=0$. With the reflected
phase the principal defect retains its sign, and the scalar wave
term reverses sign after frequency reflection.

For $F=0$, $\mathscr U=x\cdot\eta-(t-t_*)|\eta|$ and
$\mathscr C=\ell(|\eta|,\eta)$. Thus $\partial_\eta\mathscr C$
can be order one. For the exactly parallel test take
$z=x\cdot\omega_0-t$, $F=f(z)$ and $a=a(z)$, with derivatives small.
Put $V_0=m^{-1}dz$ and $\alpha_0=\ell(V_0)$. At $\eta=\omega_0$,
$u=z+t_*$, $V=V_0/(1+\alpha_0 a')$,
$c=\alpha_0/(1+\alpha_0 a')$, $w=\omega_0$, $B=I_3$ and
$S=-c a''\,dz^{\otimes2}$. Indeed
$\mathbf g_a(V_0,\cdot)=(1+\alpha_0 a')dz$ and the same formula
holds with $f'$ for the full metric. Both errors in (D10) vanish
despite possibly nonzero $S$. This tests the local identities.
The one-dimensional profile need not have finite transverse
Sobolev norm on $\mathbb R^3$.
