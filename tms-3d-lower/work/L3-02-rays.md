# L3-02 · Rays from a common slice and return to the exact graph

24 December 2026 · [L3.B–C](L3.md) · [Conventions](../notes/notation.md)

**Conclusion conditional on (L3.1).** The bounds (L3.2) and (L3.3)
hold on one interval. Differentiation in the initial position and
label gives an induction along each ray. The change back to fixed
$(t,x)$ costs at most $Md_I/P_M$ per differentiated position arising
from a scaled label. For the first **unscaled** angular derivative of
the correction, (R13) below distinguishes two different rates.
The fixed-time $L^2$ estimate (R21) remains open here.

## Assumptions and one-interval bounds

Use the given smooth exact graph of L3 in the slice-preserving chart
$y=C_p X$, renamed $(t,x)$. Assume $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C(J,H^\infty)$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$, on a closed interval
$0<|J|\le1$. The equation is $H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$.
Use positive component norms, $dt,dx$ and one-sided derivatives at the
faces. Constants may depend on the plane bounds, fixed cutoffs, compact
label annulus away from zero, $C_0$ and displayed derivative orders.
The smallness of $\varepsilon,\eta_0$ is fixed at order zero.
All constants are uniform in the indicated $\gamma$, the frequencies,
the interval, either time direction and higher graph norms.

For a closed $I\subset J$ of length $d_I>0$ take $\lambda=2^j\ge2$,
$1\le M=2^k\le\lambda$, $P=P_M=1+Md_I$. Write
$a=\mathsf S_k F$, $v=da$, $h=F-a$, $J^a_{\alpha\beta}=\partial_{\alpha\beta}a$.
The optical metric is $\mathbf g_v$ and the exact metric is $\mathbf g_q$.
Use $\mathfrak b_M$ of L3.A and put
$$
 \mathcal J=\int_I\mathfrak b_M^2\,dt,\quad
 A=A_M=\min(\sqrt M\,\mathfrak b_M,E M^{1-\delta}),\quad
 D=\sqrt{Md_I\mathcal J},\quad\Delta=D+D^2 .
$$
Assume $MP\le C_0\lambda$, $D\le\eta_0$,
$\lambda\mathcal J/M\le\eta_0$. The aperture
$\min(1,(\lambda d_I)^{-1/2})$ gives radius
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim_{C_0} M^{-1}$
by $M\le\lambda$ and $M^2d_I\le C_0\lambda$.

Choose one interior $t_*$ with
$\mathfrak b_M(t_*)^2\le2\mathcal J/d_I$ by averaging, for all
labels and both signs. In the zero mass case any interior time works
by continuity. Put $K=A(t_*)+M\mathcal J$, $R=R_M=A+K$. Then
$$
 \begin{aligned}
 &\int_I A^2\le M\mathcal J,\qquad \int_I A\le D,\qquad
 d_I K\le \sqrt2 D+D^2,\qquad
 d_I K^2\le (4+2D^2) M\mathcal J,\\
 &\int_I R\lesssim\Delta,\qquad
 \int_I R^2\lesssim M\mathcal J,\qquad
 R/M\le 2E M^{-\delta}+\mathcal J,\qquad
 PK/M=K/M+d_I K\lesssim E M^{-\delta}+\mathcal J+\Delta .
                                                               \tag{R1}
 \end{aligned}
$$
Here $\mathcal J\le\eta_0$ and $A(t_*)^2\le 2M\mathcal J/d_I$.
Only this one interval is used, with no restarts.

At every $t$ use (L3.1) in the following form for every fixed $r\ge0$,
where $\partial$ is any spacetime coordinate derivative,
$$
 \|(M^{-1}\partial_x)^r(J^a,M^{-1}\partial J^a)\|_\infty
       \lesssim_r A,\qquad
 M\|dh\|_\infty+M^2\|h\|_\infty\lesssim A.                       \tag{R2}
$$
The second bound has no additional spatial derivatives.
By [L0, (G3)](L0-01-geometry.md), at each fixed $t$ we have
$\sum_l\|q_l(t)\|_\infty\le C E$ since $\delta\ge1/6$. In particular
$|q|+|v|\lesssim E$ and $|(M^{-1}\partial_x)^r v|\lesssim_r A/M$
for $r\ge1$ by (R2). For $s=q,v$, $Q(p+C_p^Ts)\ge q_1/2$,
$\mathbf g_s=m+O(E)$, $H_s=\mathbf g_s^{-1}=m^{-1}+O(E)$.
All coefficient functions of the slope below have bounded derivatives
on a fixed neighborhood of this range.

## Hamiltonian, orientation and inverse

Write $g_v$ for the spatial metric, $n_v=(-H_v^{00})^{-1/2}$,
$\beta_v^i=g_v^{ij}(\mathbf g_v)_{0j}$,
$T_v=n_v^{-1}(\partial_t-\beta_v)$. Here $n_v=1+O(E)$,
$\beta_v=O(E)$. In physical variables the normalized time derivative
is $n_p^{-1}(\partial_{X^0}-\beta_p\cdot\partial_{X^{\rm sp}})$.
The two shifts enter at different steps.

Let $Y=d_{t,x}\mathcal U$, $\zeta=Y_{\rm sp}$,
$r_v=|\zeta|_{g_v^{-1}}$. The null equation is
$r_v^2-n_v^{-2}(Y_0-\beta_v\cdot\zeta)^2=0$. On the branch
$T_v(\mathcal U)<0$,
$$
 \begin{aligned}
 -Y_0&=\mathcal H(t,x,\zeta)=n_v r_v-\beta_v\cdot\zeta,\qquad
 V=H_vY,\qquad V^0=r_v/n_v,\\
 W&=V/V^0=(1,w),\qquad
 w=\mathcal H_\zeta=-\beta_v+n_v g_v^{-1}\zeta/r_v .
                                                               \tag{R3}
 \end{aligned}
$$
Use $W$ also for $\partial_t+w^i\partial_i$.
Solve $\dot{\mathcal X}=\mathcal H_\zeta$, $\dot\zeta=-\mathcal H_x$
from $(\mathcal X,\zeta)(t_*)=(z,\eta)$ with $z\in\mathbb R^3$,
$1/2\le|\eta|\le2$. The derivatives of $\mathcal H$ here are taken
before substituting the ray. By (R2), $|\mathcal H_x|\lesssim A|\zeta|$.
Thus $|\zeta-\eta|\lesssim D|\eta|$ by integration on the unoriented
segment between $t_*$ and $t$. The velocity is bounded and the
momenta stay on a fixed enlarged annulus. This gives smooth rays
through both faces. At fixed cutoff the variational system has
uniformly bounded coefficients there, so $\partial_z\mathcal X$
is uniformly continuous in time over all $z,\eta$.

Start where $\sup_{z,\eta}\|\partial_z\mathcal X-I_3\|_{\rm op}<3/4$.
For each $x$ the equation $z=x-(\mathcal X(t,z,\eta)-z)$ is a
contraction on $\mathbb R^3$, giving a global smooth inverse.
Define $\mathcal U(t,\mathcal X(t,z,\eta),\eta)=z\cdot\eta$.
For any variation of the initial variables,
$$
 \frac d{dt}(\zeta\cdot\delta\mathcal X)
   =-\mathcal H_x\cdot\delta\mathcal X
      +\delta(\zeta\cdot\mathcal H_\zeta)
      -\delta\zeta\cdot\mathcal H_\zeta=0
$$
by homogeneity. Varying $z$ gives $\partial_x\mathcal U=\zeta$ on
the ray, and transport gives $\partial_t\mathcal U=-\mathcal H$.
Varying $\eta$ at fixed $z$ gives $\partial_\eta\mathcal U=z$ on
the ray since $\zeta\cdot\partial_\eta\mathcal X=0$. With a superscript
$\#$ for evaluation at $(t,\mathcal X(t,z,\eta),\eta)$,
$$
 \mathcal Z_{ij}=\partial_{\eta_i}\partial_{x^j}\mathcal U,\qquad
 \mathcal Z^\#=(\partial_z\mathcal X)^{-1},\qquad
 W(\partial_\eta\mathcal U)=0,\qquad W\mathcal Z=-\mathcal Z\,\partial_x w .
                                                               \tag{R4}
$$
The ray position is unchanged under positive rescaling of $\eta$,
while the momentum and phase scale linearly. Thus $\mathcal U$ extends
homogeneously to all nonzero labels.

## Full Hessian and continuation

Use the upward normal and the vertical vector $Z_{\rm amb}=(0,1)$.
For slope $s$, the tangent map and normal are
$\mathcal E_s X'=(C_p^{-1}X',(\ell+s)(X'))$,
$\nu_s=a_s(-m^{-1}(p+C_p^Ts),1)$. Pairing with tangents and normal
gives $Z_{\rm amb}=\mathcal E_s U_s+a_s\nu_s$,
$1-(\ell+s)(U_s)=a_s^2$, where $U_s=H_s(\ell+s)$.
Differentiating the coarse immersion twice gives
$Z_{\rm amb}J^a_{\alpha\beta}$. Hence
$\mathbf\Gamma_v^\rho{}_{\alpha\beta}=U_v^\rho J^a_{\alpha\beta}$,
$\Theta_v=a_v J^a$. Commuting the ambient derivatives of a tangent
and pairing the tangential part, using
$\bar m(\partial_\alpha\nu_v,\mathcal E_v\partial_\beta)
=-\Theta_{v,\alpha\beta}$, gives
$$
 \mathbf R^v_{\alpha V\beta V}
  =\Theta_{v,\alpha\beta}\Theta_v(V,V)
       -\Theta_v(\partial_\alpha,V)\Theta_v(\partial_\beta,V),\qquad
 \mathbf{Ric}_v(V,V)
   =(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)
      -H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot)).                 \tag{R5}
$$
These are signed contractions. The coarse trace is retained.

Put $S=(\mathbf D^v)^2\mathcal U$ and
$\mathcal C=(\ell+v)(V)$. Metric compatibility and the eikonal
give $S(V,\cdot)=0$ and $\mathbf D^v_V V=0$. In the convention
$\mathbf R^v_{\mu\nu\rho\alpha}
=\mathbf g_v(\partial_\mu,[\mathbf D^v_\rho,\mathbf D^v_\alpha]
\partial_\nu)$, the commutator acting on $Y_\beta$ contributes
$-V^\rho V^\mu\mathbf R^v_{\mu\beta\rho\alpha}
=-\mathbf R^v_{\alpha V\beta V}$. The other term is
$V^\rho\mathbf D^v_\alpha S_{\rho\beta}
=-(\mathbf D^v_\alpha V^\rho)S_{\rho\beta}$. Thus
$\mathbf D^v_V S=-S H_v S-\mathbf R^v_{\cdot V\cdot V}$.
In the null frame $L_v,\underline L_v,e_1,e_2$ on the sphere
the quadratic term $S H_v S$ reduces to
$\sum_{A=1}^2 S(\cdot,e_A)S(e_A,\cdot)$.
In coordinates both connection terms are needed,
$$
 \begin{aligned}
 V^0 W S_{\alpha\beta}
   &=-(S H_v S)_{\alpha\beta}-\mathbf R^v_{\alpha V\beta V}
       +J^a_{\alpha V}S_{\beta U_v}+J^a_{\beta V}S_{\alpha U_v},\\
 \partial_\alpha V&=H_v S_{\alpha\cdot}-U_v J^a_{\alpha V},
 \qquad \partial_\alpha Y_\beta=S_{\alpha\beta}+\mathcal C J^a_{\alpha\beta}.
                                                               \tag{R6}
 \end{aligned}
$$
Initially $S_{ij}=-\mathcal C J^a_{ij}$,
$S_{0i}=-w^j S_{ji}$ and $S_{00}=w^i w^j S_{ij}$.
Thus all slots cost $O(A(t_*))$, also after any fixed number of
scaled initial position and label derivatives, by (R2) and (R3).

Integrating (R6) on a ray over $I_t=[t_*,t]_*$ in either direction,
$$
 |S^\#(t)|\le C_1 K+
        C_1\int_{I_t}(A|S^\#|+|S^\#|^2)\,ds .
$$
The curvature costs $\int A^2\le M\mathcal J$. Under
$|S^\#|\le2C_1 K$ the integral with its prefactor costs at most
$C_1 K(2C_1D+4C_1^2d_I K)\le C_1 K/2$ by (R1) for small $\eta_0$.
Continuity closes at $3C_1K/2$, with the zero case by ODE uniqueness.
Now $|\partial W|\lesssim R$ in every spacetime slot by (R6).
Writing $G=\partial_x w$, $G^i{}_j=\partial_j w^i$,
$$
 (\partial_z\mathcal X)'=G^\#\partial_z\mathcal X,\qquad
 \|\partial_z\mathcal X-I_3\|_{\rm op}
 \le \exp(C\textstyle\int_I R)-1\lesssim\Delta,\qquad
 \|\partial_z\mathcal X-I_3\|_{\rm op}<1/2 .                    \tag{R7}
$$
This strictly improves the inverse condition. Uniform continuity of
the Hamiltonian variations at a proposed first exit extends the
inverse to both faces. Equations (R4) and (R7) also give
$|\mathcal Z-I_3|\lesssim\Delta$.

## Mixed derivatives in initial variables

Let $\mathscr D$ denote $M^{-1}\partial_z,P^{-1}\partial_\eta$
at fixed ray parameters, and $\mathcal D$ denote
$M^{-1}\partial_x,P^{-1}\partial_\eta$ at fixed Eulerian variables.
Let $B_z=\partial_z\mathcal X$, $B_\eta=\partial_\eta\mathcal X$.
In addition to (R7) the variation in label obeys
$$
 B_\eta'=G^\# B_\eta+
        (\mathcal H_{\zeta\zeta})^\#(\mathcal Z^\#)^T,\qquad
 B_\eta(t_*)=0 .                                               \tag{R8}
$$
Indeed $\partial_\eta w$ at fixed $x$ differentiates only
$\zeta=\partial_x\mathcal U$ in (R3). Here $\mathcal H_{\zeta\zeta}$
is evaluated at the ray momentum. Since $|G|\lesssim R$ and the
second term is bounded, $|B_\eta|\lesssim |t-t_*|$.

We prove for every product of length $l\ge0$,
$$
 \begin{aligned}
 |\mathscr D^l S^\#|&\lesssim_l K,&
 |\mathscr D^l(\partial W)^\#|&\lesssim_l R,\\
 |\mathscr D^l(B_z-I_3,\mathcal Z^\#-I_3)|&\lesssim_l\Delta,&
 |\mathscr D^l B_\eta|&\lesssim_l |t-t_*| .
                                                               \tag{R9}
 \end{aligned}
$$
The preceding argument proves order zero. Suppose (R9) holds through
$l-1$ with $l\ge1$.

1. For $1\le j\le l$, $|\mathscr D^j\mathcal X|\lesssim_l M^{-1}$,
   using $d_I/P\le M^{-1}$ for the label. Differentiating each
   composition at $\mathcal X$ gives
   $|\mathscr D^j v^\#|\lesssim_l A/M$ and
   $|\mathscr D^j (J^a)^\#|\lesssim_l A$. Each spatial derivative
   on the outer function is paired with one positive derivative of
   $\mathcal X$.

2. Write $F_{ij}^{\rm sp}=S_{ij}+\mathcal C J^a_{ij}$ for the
   spatial Hessian of $\mathcal U$. The two derivatives of the
   pulled-back momentum are exactly
   $$
    \partial_z\zeta^\#=(F^{\rm sp})^\# B_z,\qquad
    \partial_\eta\zeta^\#=(\mathcal Z^\#)^T+(F^{\rm sp})^\# B_\eta .
   $$
   Here $\zeta^\#$ means the momentum on the ray.
   Apply $j-1$ more scaled derivatives in increasing order of $j$.
   The factor $\mathcal C^\#$ is smooth in $(v^\#,\zeta^\#)$ and
   only its derivatives through order $j-1$ occur. One obtains
   $C_l R/M$ when starting with $M^{-1}\partial_z$ and
   $C_l(1+d_I R)/P$ when starting with $P^{-1}\partial_\eta$.
   Both are bounded by (R1). Thus all coefficients smooth in
   $(v^\#,\zeta^\#)$ have bounded scaled derivatives through $l$.

3. Along the ray, $\mathscr D$ commutes with $d/dt$. After division
   by $V^0$, (R6) is quadratic in $S,J^a$ with the coefficients
   just estimated. The absolute derivative in time of each order
   $l$ component of $S^\#$ is bounded by
   $C_l R\sum_{|\alpha|=l}|\mathscr D^\alpha S^\#|+C_l R^2$.
   The initial cost is $C_l A(t_*)$. Integrating the linear
   inequality along the ray costs a factor
   $\exp(C_l\int_I R)$ and gives $C_l K$ by (R1).
   Then (R6) gives $C_l R$ for $(\partial W)^\#$ at order $l$.

4. Differentiate (R7). The top term is $G^\#\mathscr D^l B_z$
   and the remaining terms cost $C_l R$ since the lower variations
   are bounded. The initial derivatives vanish, giving $C_l\Delta$.
   Differentiating $\mathcal Z^\# B_z=I_3$ gives the same bound
   for $\mathcal Z^\#-I_3$. Finally (R8) at order $l$ has top term
   $G^\#\mathscr D^l B_\eta$ and a source bounded by
   $C_l(1+|t-t_*|R)$. Integration on $I_t$ gives $C_l|t-t_*|$.
   This closes the induction for all mixed words.

For a component $f$, pulling back one Eulerian derivative gives
$$
 \begin{aligned}
 (M^{-1}\partial_{x^j}f)^\#
    &=\sum_i\mathcal Z^\#_{ij} M^{-1}\partial_{z^i} f^\#,\\
 (P^{-1}\partial_{\eta_k}f)^\#
    &=P^{-1}\partial_{\eta_k}f^\#
      -\frac MP\sum_{i,j}\mathcal Z^\#_{ij}(B_\eta)^j{}_k
                                M^{-1}\partial_{z^i} f^\# .
 \end{aligned}
$$
By (R9) every coefficient here has bounded $\mathscr D$ derivatives
of all fixed orders, because $Md_I/P\le1$. Repeated product rules
and surjectivity of the rays prove
$$
 |\mathcal D^l S|\lesssim_l K,\qquad
 |\mathcal D^l(\mathcal Z-I_3)|\lesssim_l\Delta,\qquad
 |\mathcal D^l\partial W|\lesssim_l R .                        \tag{R10}
$$
This is (L3.2), including the time derivative of $W$.

## Label derivatives and the vertical pairing

Euler's identity and (R4) imply
$$
 Y_{\rm sp}=\mathcal Z^T\eta,\qquad
 \partial_{\eta_i}Y_0=-(\mathcal Z w)_i,\qquad
 \partial_{\eta_i}Y_j=\mathcal Z_{ij}\quad (1\le j\le3).        \tag{R11}
$$
Put $Y_{\rm fl}=(-|\eta|,\eta)$, $V_{\rm fl}=(|\eta|,\eta)$,
$W_{\rm fl}=V_{\rm fl}/|\eta|$, $\mu=E+\Delta$.
By (R3), (R10), (R11) and the chain rule, for $r=0,1$,
$$
 |\mathcal D^l\partial_\eta^r(Y-Y_{\rm fl},V-V_{\rm fl},
             W-W_{\rm fl},\mathcal C-\ell(V_{\rm fl}))|
       \lesssim_l\mu .
$$
Indeed $v$ has scaled derivatives $O_l(E)$ and no label dependence.
In particular $|\mathcal D^l\partial_\eta\mathcal C|
\lesssim_l |p|+E$. Each subsequent unscaled label derivative costs
at most $P$. On $\mathbb S^2$ this also gives the first rotation
bounds for $\Omega_{ij}=\eta_i\partial_{\eta_j}-\eta_j\partial_{\eta_i}$
and $O_l(P^{l-1})$ for $l\ge1$ rotations of $Y,V,W,\mathcal C$.
For $\mathcal Z-I_3$ the bound from (R10) is $O_l(P^l\Delta)$.
Products of rotations expand in ordinary label derivatives of order
$1$ through $l$ with bounded coefficients on the annulus. Radial
differentiation by $\eta\cdot\partial_\eta$ multiplies homogeneous
fields by their degree, one for $Y,V,\mathcal C$ and zero for
$W,\mathcal Z$.

For $u=\mathcal U|_{\mathbb S^2}$, $V=L'_v$ is affine,
$b_v^{-1}=-T_v(u)=r_v=1+O(\mu)$, $V^0=(n_v b_v)^{-1}$,
$N_v=(0,g_v^{-1}\zeta/r_v)$ and
$L_v=b_v V=T_v+N_v$, $W=n_v L_v$. The deviations of
$n_v,b_v,V,L_v,N_v$ from $1,1,(1,\omega),(1,\omega),(0,\omega)$
are $O(\mu)$ in $C^1_\omega$ by the same calculation.
Their first spacetime derivatives cost $C_l R$ after $\mathcal D^l$
by (R2), (R6), (R10). Spatial coarea gives
$dV_{\mathbf g_v}=\varrho_v\,dt\,dx=n_v b_v\,dt\,du\,d\mu_{\gamma_v}$
with area measure on the two-dimensional sections.

By (R6) and $1-(\ell+v)(U_v)=a_v^2$,
$$
 \partial_\alpha\mathcal C=S_{\alpha U_v}+a_v^2 J^a_{\alpha V},
 \qquad
 |\mathcal D^l d\mathcal C|\lesssim_l R,\qquad
 |\mathcal D^l\partial^2\mathcal C|\lesssim_l M R .             \tag{R12}
$$
For the last bound one extra scaled spatial derivative gives
$|\mathcal D^l\partial_x S|\lesssim_l MK$.
Write $\partial_t S=W S-w^i\partial_i S$. By (R6) its scaled
derivatives cost $C_l(R^2+MK)$. Differentiating the pairing then
costs $C_l(R^2+MK+MA)$ including $\partial_t J^a_{00}$ in (R2).
This is $O_l(MR)$ by (R1).

A direct use of the scaled estimate in (R12) for the first label
derivative gives $PR$, which after division by $M$ includes
$d_I A(t)$. The scalar bounds (R1) alone allow an $A$ of order
$\eta_0\sqrt M$ on a pulse of width $M^{-1}$ when $d_I=1$ and
$\lambda$ is a fixed multiple of $M^2$, with sufficiently small
fixed prefactor. This is a test of the budget alone. Instead use
the identity in (R12). Only $S,V$ depend on the label, so
$$
 |\mathcal D^l\partial_\eta d\mathcal C|
     \lesssim_l PK+A\lesssim_l M,\qquad
 \|d(hc)(t)\|_{L^\infty_x C^1_\omega}
    \lesssim \frac AM+\frac{A}{M^2}(R+PK+A)\lesssim \frac AM ,
 \qquad c=\mathcal C|_{\mathbb S^2}.                           \tag{R13}
$$
Here we used the unscaled $\partial_\eta V$ from (R11) and (R1)
for $PK/M$. In particular $\widetilde u=u+hc$ has
$-T_q(\widetilde u)=1+O(\mu)$ and
$|\nabla\widetilde u|_{g_q}=1+O(\mu)$ on the exact graph.
It need not be optical there.

## Signed defects on the exact graph

The ambient null vector $\mathcal E_v V=(C_p^{-1}V,c)$ pairs with
$\mathcal E_q X'=\mathcal E_v X'+Z_{\rm amb}\,dh(X')$ to give
$(du+c\,dh)(X')$. Its pairing with the exact **spacelike**
unit normal is $-a_q Vh$, since
$\mathcal E_v V=\mathcal E_q V-Z_{\rm amb}Vh$. Removing the normal
component gives the signed identity, then adding $h\,dc$ gives
$$
 \begin{aligned}
 H_q(du+c\,dh,du+c\,dh)&=-a_q^2(Vh)^2,\\
 H_q(d\widetilde u,d\widetilde u)
   &=-a_q^2(Vh)^2+2hH_q(du+c\,dh,dc)+h^2H_q(dc,dc).
                                                               \tag{R14}
 \end{aligned}
$$
For the scalar wave operator, $H_q^{\alpha\beta}
\mathbf\Gamma_q^\rho{}_{\alpha\beta}
=U_q^\rho H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$.
By (R6),
$$
 \begin{aligned}
 \partial^2\widetilde u
   &=S+c\,\partial^2 F+dc\otimes dh+dh\otimes dc+h\,\partial^2 c,\\
 \square_{\mathbf g_q}\widetilde u
   &=H_q^{\alpha\beta}S_{\alpha\beta}
       +2H_q(dc,dh)+h H_q^{\alpha\beta}\partial_{\alpha\beta}c .
                                                               \tag{R15}
 \end{aligned}
$$
In particular the cancellation uses the exact equation for $F$.
The tensor $S$ in this formula is the **coarse** covariant Hessian.

Uniformly in $x,\omega$, (R1), (R2), (R10), (R12) give
$$
 \begin{aligned}
 |H_q(d\widetilde u,d\widetilde u)|
   &\lesssim (A/M)^2+AR/M^2+(AR/M^2)^2\lesssim AR/M^2,\\
 |\square_{\mathbf g_q}\widetilde u|
   &\lesssim K+ AR/M .
 \end{aligned}
$$
The same bounds hold with fixed products of $P^{-1}\partial_\eta$
on the homogeneous extensions on the annulus. These derivatives
leave $q,h,dh$ untouched. Since $\int_I AR\lesssim M\mathcal J$,
$$
 \begin{aligned}
 \lambda\int_I\sup_{x,\omega}|H_q(d\widetilde u,d\widetilde u)|\,dt
     &\lesssim \lambda\mathcal J/M,\\
 \int_I\sup_{x,\omega}|\square_{\mathbf g_q}\widetilde u|\,dt
     &\lesssim d_I K+\mathcal J\lesssim\Delta+\mathcal J .
                                                               \tag{R16}
 \end{aligned}
$$
This proves (L3.3).

### Sign checks

For an affine background $F$ constant, $v=q=0$ and $h=0$.
Then $\mathcal U=x\cdot\eta-(t-t_*)|\eta|$,
$\mathcal C=\ell(|\eta|,\eta)$ and $n_v=b_v=1$ on the sphere.
Both defects vanish even with nonzero physical shift $\beta_p$.
In particular the first label derivative of $\mathcal C$ can
have size one.

For the tilted parallel test let $s=x\cdot\omega_0-t$,
$\kappa=ds$, $V_0=m^{-1}\kappa$, $\alpha_0=\ell(V_0)$,
$F=f(s)$ and $a=f_c(s)$ with small slopes. A spatial convolution
preserves this form. Direct multiplication gives
$\mathbf g_{\tau\kappa}(V_0,\cdot)=(1+\alpha_0\tau)\kappa$
since $\kappa(V_0)=0$. Thus $H_q(\kappa,\kappa)=0$ and $F$ solves
the exact equation. At $\omega_0$,
$$
 u=s+t_*,\qquad V=V_0/(1+\alpha_0 f_c'),\qquad
 c=\alpha_0/(1+\alpha_0 f_c'),\qquad
 dc=-\alpha_0^2 f_c''\kappa/(1+\alpha_0 f_c')^2 .
$$
In particular $Vh=0$, $S=-c f_c''\kappa\otimes\kappa$ and
$\widetilde u$ is a function of $s$. Both (R14) and (R15) vanish
for the parallel direction even with $\alpha_0\ne0$. For the
untilted case $c=0$. These are local algebra tests, since a
nonconstant plane wave lacks transverse $L^2$ integrability.

## Signed frequencies and the first missing operator estimate

For $\epsilon=\pm1$, $\rho=|\xi|\simeq\lambda$ take
$\eta=\epsilon\xi/\lambda$ and set
$$
 U_\epsilon=\epsilon\lambda\mathcal U(t,x,\eta),\qquad
 C_\epsilon=\epsilon\lambda\mathcal C(t,x,\eta),\qquad
 \Phi_\epsilon=U_\epsilon+h C_\epsilon
   =\epsilon\rho\,\widetilde u(t,x,\epsilon\xi/\rho).
                                                               \tag{R17}
$$
For each sign $U_\epsilon(t_*)=x\cdot\xi$ and
$\partial_tU_\epsilon(t_*)=\beta_v\cdot\xi-\epsilon n_v|\xi|_{g_v^{-1}}$.
Thus the second sign reverses the covector orientation and the
label together. The mixed derivative has the same orientation
for both, since the two factors $\epsilon$ cancel.

Write $[\,\cdot\,]_l$ for the supremum of derivatives through order
$l$ in $M^{-1}\partial_x,M\partial_\xi$ on a fixed annulus in
$\xi/\lambda$. One $\partial_\xi$ on $\epsilon\lambda$ times an
extended field gives the unscaled $\partial_\eta$. Each further
$M\partial_\xi$ is $\epsilon(MP/\lambda)P^{-1}\partial_\eta$.
Equations (R10)–(R13) give for all fixed $l$,
$$
 \begin{aligned}
 [\partial_\xi\partial_x U_\epsilon-I_3]_l&\lesssim_l\Delta,&
 [(dU_\epsilon-(-\epsilon\rho,\xi))/\lambda]_l&\lesssim_l\mu,\\
 [\partial_\xi C_\epsilon]_l+[C_\epsilon/\lambda]_l&\lesssim_l 1,&
 [(\mathbf D^v)^2 U_\epsilon/\lambda]_l&\lesssim_l K,\\
 [dC_\epsilon/\lambda]_l&\lesssim_l R,&
 [\partial^2 C_\epsilon/\lambda]_l&\lesssim_l MR .
                                                               \tag{R18}
 \end{aligned}
$$
For the actual tail, (R13) yields
$|\partial_\xi d(h C_\epsilon)|+|d(h C_\epsilon)|/\lambda
\lesssim A/M$, also with additional scaled frequency derivatives
by the first estimate of (R13). In particular
$|\partial_\xi\partial_x\Phi_\epsilon-I_3|
\lesssim\Delta+A/M$. By homogeneity the latter holds for every
$\xi\ne0$. Thus $x\mapsto\partial_\xi\Phi_\epsilon$ is globally
invertible by the contraction argument of (R7). The same holds
for $\xi\mapsto\partial_x\Phi_\epsilon$ after extending by zero
at the origin. The displacement from identity has Lipschitz
constant below $1/2$ by integration on line segments, splitting
at the origin when necessary. Both inverses are smooth away from
zero frequency. There is no use of higher scaled spatial
derivatives of $dh$ or $H_q$. The correction itself may have only
the bound $|hC_\epsilon|\lesssim\lambda E M^{-1-\delta}$, which
need not be small in this budget.

For clarity take a smooth real radial cutoff $\vartheta(\xi/\lambda)$
supported in $1/2<\rho/\lambda<2$ and one on a fixed closed subannulus
$\mathcal B$ in $\xi/\lambda$. Use unitary Fourier normalization,
$d\xi=\rho^2\,d\rho\,d\omega$ and
$$
 T_\epsilon(t)f(x)=(2\pi)^{-3/2}\int e^{i\Phi_\epsilon}
          \vartheta(\xi/\lambda) f(\xi)\,d\xi,\qquad
 \psi=\lambda^{-1}\sum_{\epsilon=\pm1}T_\epsilon f_\epsilon .
                                                               \tag{R19}
$$
For a general amplitude $a_0$ the integrand after applying
$\square_{\mathbf g_q}$ and removing the exponential is
$$
 \square_{\mathbf g_q}a_0+2i H_q(da_0,d\Phi_\epsilon)
 +a_0\big(i\square_{\mathbf g_q}\Phi_\epsilon
             -H_q(d\Phi_\epsilon,d\Phi_\epsilon)\big).
$$
The first two terms vanish for the amplitude in (R19). The last
two phase factors are respectively $\epsilon\rho$ and $\rho^2$
times the corresponding scalar defects. Taking absolute values
therefore gives elementary bounds with
$F_1=\sum_\epsilon\|\mathbf1_{\lambda/2\le\rho\le2\lambda}f_\epsilon\|_{L^1_\xi}$,
$$
 \|(\lambda\psi,d\psi)\|_{L^\infty_{I,x}}\lesssim F_1,\qquad
 \|\square_{\mathbf g_q}\psi\|_{L^1_I L^\infty_x}
 \lesssim (\Delta+\mathcal J+\lambda\mathcal J/M) F_1 .         \tag{R20}
$$
The input $F_1$ costs up to $\lambda^{3/2}$
times the $L^2_\xi$ norm. The first uniform operator estimate
still needed is
$$
 \sup_{t\in I}\|T_\epsilon(t)\|_{L^2_\xi\to L^2_x}
       \stackrel{?}{\lesssim}1 .                               \tag{R21}
$$
The $L^1_I L^2_x$ forcing estimate at the small rate of (R20)
also requires uniform bounds with amplitudes from (R14)–(R15).

For initial inversion let $\mathcal A_t f=(\lambda\psi,i\partial_t\psi)(t)$
and $\Pi$ be the orthogonal projection on the two data rows to
$\xi/\lambda\in\mathcal B$. In the affine case the matrix has
columns $e^{-i\epsilon\rho(t-t_*)}(1,\epsilon\rho/\lambda)^T$
on this band. For $d=(d_0,d_1)=\Pi d$ the inverse there at $s_1\in I$ is
$$
 f_\epsilon(\xi)=\tfrac12 e^{i\epsilon\rho(s_1-t_*)}
    \big(\widehat d_0(\xi)+\epsilon(\lambda/\rho)\widehat d_1(\xi)\big).
$$
In the variable case, after removing each column's exponential,
the time row has entries $-\lambda^{-1}\partial_t\Phi_\epsilon$.
Their difference is $2\rho/\lambda+O(\mu)$ by (R18) and (R13).
Even at $t_*$
the factor $e^{ih C_\epsilon}$ remains. A projected right inverse
$\mathcal A_{s_1}^*\Pi(\Pi\mathcal A_{s_1}\mathcal A_{s_1}^*\Pi)^{-1}$
requires uniform invertibility on $\operatorname{ran}\Pi$.
The full gradient error, including output outside the band and
near zero, requires additional estimates. No such inverse, control
of output leakage, summation of caps or composition across intervals
is deduced here.

## Read-only inputs and comparisons

The argument uses the local chart and small slope bounds of L0,
the exact graph equation and the indicated hypothesis (R2).
The comparisons below supplied no operator theorem, time budget
or additional graph bound. The induction (R8)–(R10) uses initial
variables in place of commuting Eulerian transports.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L3 card](L3.md) | A–C, (L3.1)–(L3.3) | 58AE306DDD2A |
| [Local conventions](../notes/notation.md) | Physical and normalized slopes, Frames and signs | F19C3033D2F3 |
| [L0 geometry](L0-01-geometry.md) | (G1)–(G3) | C4F7A45D3F07 |
| [Parent conventions](../../notes/notation.md) | Graph, slice, and curvature, Optical functions | CC6E497A2751 |
| [Parent working note](../../notes/optics.md) | §§3–4, untilted correction | BCDFC94BB001 |
| [Parent optics](../../tex/optics.tex) | opt:budget, opt:operators, opt:cutoffs, opt:mixed, opt:riccati, opt:foot, opt:cdiff, opt:symbol, opt:defect, opt:inverse | E42C6EC3A7F5 |
| [Two-dimensional rates](../../tms-2d/tex/coarse.tex) | eq:rates, eq:coarse, eq:anchor, eq:budgets | E9FAC15607F0 |
| [Two-dimensional rays](../../tms-2d/tex/eikonal.tex) | eq:velocity, eq:riccati, eq:inverseflow, eq:labels, eq:commutator | ED071DBDCBFE |
