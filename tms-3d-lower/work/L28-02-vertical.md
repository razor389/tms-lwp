# L28-02 · Vertical forcing and one finite Jacobi trace

25 December 2026 · [Card](L28.md) · [M0.A and C](M0.md)

**Finding.** (L28.2) and (L28.3) hold. One finite derivative
trace and an $L^6_x$ value there suffice for the normal equation.
The vertical equation needs only the derivative trace. The absolute
integrand in (M0.3) is allowed. The length power is attained at
fixed small lower norm up to constants. Independent calculation
for a given solution, subject to fresh review.

## 1. Slices and constants

Use $X=(\tau,z)$, $m=\operatorname{diag}(-1,1,1,1)$,
$\phi=c_0+p\cdot X+f$, $P=d_X\phi$, $Q(P)=1+m^{-1}(P,P)$,
$|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$. In the chart
of L27 §1, $y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x)$,
the physical slices and future orientation are unchanged.
Here $D_p^2=I_3+p_{\rm sp}p_{\rm sp}^T$ with $D_p$ positive,
$\beta_p=p_0D_p^{-2}p_{\rm sp}$, $n_p=\sqrt{Q_p}/\det D_p$.
Write $F=f\circ C_p^{-1}$, $q=dF$, $\ell=C_p^{-T}p$,
$P=p+C_p^Tq$, $a=a_q=Q(P)^{-1/2}$, $a_0=Q_p^{-1/2}$ and
$$
 \begin{aligned}
 \mathbf g&=m+\ell\otimes q+q\otimes\ell+q\otimes q,\qquad
 H=\mathbf g^{-1},\qquad U=H(\ell+q),\\
 T&=-nH\,dt,\quad n=(-H^{00})^{-1/2},\quad
 \partial_t=nT+\beta_{\rm sh},\qquad \beta_{\rm sh}^i=n^2H^{0i},\\
 \varrho&=a_0/a,\qquad dV_{\mathbf g}=\varrho\,dt\,dx
          =n\,dt\,d\mu_g,\qquad d\mu_g=(\varrho/n)\,dx .
 \end{aligned}
$$
The upward normal is $\nu=a(-m^{-1}P,1)$ for $\bar m=m+dw^2$.
Use the oriented orthonormal columns $e_b$ of L13 Lemma 1
with future $Y=e_0$, allowing $Y\ne T$. Use Greek indices
in $y$ and positive component norms with $dt,dx$.

Assume a smooth exact minimal graph, $Q(P)\ge Q_p/2$,
$q\in C(J,H^\infty)$, $0<|J|\le1$, $J$ closed,
$2/3\le\gamma\le3/4$ and $E=\sup_J\|q\|_{H^{1+\gamma}}$
sufficiently small. On any closed interval $K\subseteq J$ of length
$h>0$ use L25 (eq:cnt-sizes) including the ball and all four
derivatives in $b_j(K)$. Assume $\mathcal I(K)=\int_K B^2dt\le1$,
$B^2=\sum_{j\ge0}2^j\|P_jq\|_\infty^2$. L13 and L16 §1 give
$$
 \|\mathbf D e(t)\|_\infty\lesssim B(t)^2,\qquad
 |e-I_4|+|H-m^{-1}|+|\varrho-1|+|n-1|+|\beta_{\rm sh}|
 \lesssim\delta_p=(|p|+E)E .
$$
For either face $s$ of $K$, L19 (eq:pr-after) on $K$
with constant weight one has margin $1-\gamma\ge1/4$. Hence
$$
 H_\gamma(K)=\|(2^{\gamma j}b_j(K))_j\|_{\ell^2}
 \lesssim e^{C\mathcal I(K)}\|q(s)\|_{H^{1+\gamma}}\lesssim E .
 \tag{1}
$$
This justifies the time suprema inside the sum. Thresholds
and final estimate constants allow the plane bounds and fixed
cutoffs and profiles. They are uniform in $\gamma$, lengths,
direction, frequencies, truncations and higher graph norms.

## 2. Two checks of the operator

For a slope $r$ near zero set $P_r=p+C_p^Tr$ and
$\mathcal P(r)=C_p Q(P_r)^{-1/2}m^{-1}P_r$. The physical
equation becomes $\partial_\alpha\mathcal P^\alpha(q)=0$.
Its vertical derivative on a test height $v$ is the coordinate
divergence of $A\,dv$, since
$$
 A=d\mathcal P(q)=a C_p\big(m^{-1}
       -a^2(m^{-1}P)^{\otimes2}\big)C_p^T=aH .
$$
In a weak integral pulled back from $d\tau\,dz$ this flux
also carries $(\det C_p)^{-1}=a_0$. Thus $a_0A=\varrho a^2 H$.
For the strong coordinate equation there is no extra constant.

Write $\mathcal E_\beta=(C_p^{-1}\partial_\beta,
(\ell+q)_\beta)$ for the immersed tangent vectors.
The constant upward vertical vector is $\mathcal E_\beta U^\beta+a\nu$.
Since $\partial_\alpha\mathcal E_\beta=(0,\partial_\alpha q_\beta)$,
we get $\Theta_{\alpha\beta}=a\partial_\alpha q_\beta$,
$\mathbf\Gamma^\lambda_{\alpha\beta}=U^\lambda\partial_\alpha q_\beta$
and $\partial_\alpha\nu=-\Theta_\alpha{}^\beta\mathcal E_\beta$.
Differentiate the constant vector in its two projections to obtain
$$
 \mathbf D_\alpha U^\beta=a\Theta_\alpha{}^\beta,\qquad
 \partial_\alpha a=-\Theta_{\alpha\beta}U^\beta .
$$
Codazzi and the trace equation give $\mathbf D^\alpha
\Theta_{\alpha\beta}=0$ (L14 §1.2). Thus
$$
 \square_{\mathbf g}a=-a\mathcal V,\qquad
 \mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}
 =\Theta(T,T)^2-2\sum_i\Theta(T,E_i)^2+\sum_{i,l}\Theta(E_i,E_l)^2
 \tag{2}
$$
in a spatial orthonormal basis $E_i$. This is a signed contraction.
The product rule and $\varrho a=a_0$ give
$$
 \begin{aligned}
 (\square_{\mathbf g}+\mathcal V)(av)
    &=a\square_{\mathbf g}v+2H(da,dv)
      =\partial_\alpha(A^{\alpha\beta}\partial_\beta v),\\
 \varrho^{-1}\partial_\alpha(\varrho a^2H^{\alpha\beta}\partial_\beta v)
    &=a(\square_{\mathbf g}+\mathcal V)(av).
 \end{aligned}                                                     \tag{3}
$$
As a coordinate check, $\partial_\alpha\mathcal P^\alpha(q)
=aH^{\alpha\beta}\partial_\alpha q_\beta$ and
$dH_q[dv]=-U\otimes Hdv-Hdv\otimes U$.
Variation of $a$ multiplies the zero trace. Variation of $H$
gives $-2\Theta(U,Hdv)=2H(da,dv)$. The remaining second
derivatives give $a\square_{\mathbf g}v$ because the coordinates
are harmonic. A source $R$ in the second line of (3)
gives $F_Z=R/a$, whereas the first line already equals $F_Z$.

## 3. Full derivative and the representative

The solved rows of L27 (eq:sm-solved) give
$|\partial_tq|\lesssim|\partial_x q|$. By Bernstein,
$$
 \|\partial_xq\|_3\lesssim\sum_j2^{3j/2}\|P_j q\|_2\lesssim E
$$
since $\gamma-1/2\ge1/6$. Since $|U|\lesssim |p|+E$, $a\simeq1$,
the preceding identities give
$$
 \|a^{\pm1}-a_0^{\pm1}\|_\infty+\|d(a^{\pm1})\|_3\lesssim\delta_p.
 \tag{4}
$$
On a slice with $\partial_x v\in L^2$ there is a unique constant
$c$ such that $v-c\in L^6$. Indeed invert the curl free spatial
gradient by $-\mathrm i\xi\cdot/|\xi|^2$ on $1/R<|\xi|<R$.
The primitives are Cauchy in $L^6$ by the Sobolev inequality
and convergence of their gradients in $L^2$. The limiting
gradient identifies the primitive up to a constant. The slice
inequality $\|w\|_6\lesssim\|\partial_x w\|_2$ follows first for
compact smooth $w$ by bounding $|w|^4$ on each coordinate line
by $4\int |w|^3|\partial_i w|\,dx_i$, integrating the product
of their square roots by Cauchy–Schwarz in $x_1$ and then
$(x_2,x_3)$, and dividing by $\|w\|_6^{9/2}$ when nonzero.
Density gives the $H^1$ case. A cutoff on $|x|\le2R$ costs
$C\|w\|_{L^6(R<|x|<2R)}$ on its derivative for an $L^6$ representative.

Choose this $c$ at $s_0$ once and set $Z=a(v-c)$. Then (3)
holds with the same source. Wherever $Z(t)\in L^6$, Hölder
and (4) give
$$
 \|dZ-a_0\,dv\|_2\lesssim\delta_p\|dv\|_2,\qquad
 \|dv-a_0^{-1}dZ\|_2\lesssim\delta_p\|dZ\|_2 .                     \tag{5}
$$
Use $dZ=a\,dv+(v-c)da$ and $dv=a^{-1}dZ+Z\,d(a^{-1})$.
Both formulas include the time component. A time-dependent
subtraction would change it. With $v=c\ne0$ the unadjusted
field $av$ has $d(av)=c\,da$ and is outside $L^6$.
Subtracting a normal constant changes the source by a
multiple of $\mathcal V$.

## 4. From one trace to finite energy

Take a locally $C^2$ real scalar through the faces with
$Z(s_0)\in L^6$, $dZ(s_0)\in L^2$, $s_0\in K$ and
$F_Z=(\square_{\mathbf g}+\mathcal V)Z\in L^1_KL^2_x$.
Sum the two real currents for complex scalars. Put $G=dZ$ and
$$
 S=G\otimes G-\tfrac12\mathbf g H(G,G),\qquad
 \mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta,\qquad
 z_b=G(e_b).
$$
Metric compatibility and $dG=0$ give the coordinate and frame identities
$$
 \begin{aligned}
 \varrho^{-1}\partial_\alpha(\varrho\mathfrak j^\alpha)
   &=-Y(Z)(F_Z-\mathcal VZ)-S^{\alpha\beta}\mathbf D_\alpha Y_\beta\\
   &=-z_0(F_Z-\mathcal V Z)
     -\sum_{b,c=0}^3 m^{bb}m^{cc} S(e_b,e_c)
             \mathbf g(\mathbf D_{e_b}e_0,e_c),\\
 2\mathfrak j&=|z|^2 e_0-2z_0\sum_{i=1}^3z_i e_i .
 \end{aligned}                                                     \tag{6}
$$
The last vector is future causal or zero. Set
$d_*=2\varrho\mathfrak j^0$, $V_*=2\varrho\mathfrak j^{\rm sp}$.
Then $d_*\,dx=2S(T,Y)d\mu_g$. With $Y=\tau_*T+w E_1$,
$\tau_*^2-w^2=1$, $\tau_*>0$, $G_T=G(T)$, $G_i=G(E_i)$,
$$
 2S(T,Y)=\tfrac12(\tau_*+w)(G_T+G_1)^2+
 \tfrac12(\tau_*-w)(G_T-G_1)^2+\tau_*(G_2^2+G_3^2).
$$
Thus $d_*\simeq|G|^2$, and causality gives
$|V_*|\le(|\beta_{\rm sh}|+n\|g^{-1}\|_{\rm op}^{1/2})d_*
\le2d_*$ for small $E$.

To avoid assuming $\mathcal V Z\in L^1_KL^2_x$, use
$t=s_0+\sigma r$ for $\sigma=\pm1$, $r\ge0$ within $K$.
Let $\eta_r=\vartheta(|x|-R+2r)$, $R>3$, $\vartheta$ smooth
nonincreasing from one to zero on $[0,1]$, constant outside.
Set $M_R(r)=\int\eta_r d_*(t)\,dx$. The boundary term
$\int\vartheta'(2d_*+\sigma x\cdot V_*/|x|)\,dx$ is nonpositive.
By (6), with $D_R=\sqrt{M_R+\zeta^2}$ for $\zeta>0$,
$$
 D_R'\lesssim B^2D_R+\|F_Z(t)\|_2+
                 \|\sqrt{\eta_r}\mathcal V(t)Z(t)\|_2 .
$$
For this fixed smooth graph $C_*=\sup_K(\|\mathcal V\|_3+
\|\mathcal V\|_\infty)<\infty$ by the solved equation.
Since $\eta_r\le\eta_{r'}$ for $r'\le r$, the last term costs
$$
 C_*\left(\|Z(s_0)\|_6+C\int_0^r D_R(r')\,dr'\right)
$$
by integrating $\partial_tZ$ at fixed $x$. Apply Gronwall to
$D_R(r)+\int_0^r D_R(r')dr'$, then send $\zeta\downarrow0$,
$R\uparrow\infty$. This proves $A_Z=\sup_K\|dZ\|_2<\infty$.
The difference $Z(t)-Z(s_0)$ belongs to $H^1$ by integration
of the time derivative in $L^2$ and the two spatial traces.
Thus $Z(t)\in L^6$ throughout, with $\sup_K\|Z\|_6\lesssim A_Z$,
and $\mathcal VZ\in L^1_K L^2_x$. Discard the bound involving $C_*$.

Now (6) integrates globally, with upper face positive, lower
face negative. For $s<t$ in $K$,
$$
 \left[\int S(T,Y)d\mu_g\right]_s^t
 =-\int_{[s,t]\times\mathbb R^3}
 \left(Y(Z)(F_Z-\mathcal V Z)+\tfrac12 S^{\alpha\beta}
 {}^{(Y)}\pi_{\alpha\beta}\right)dV_{\mathbf g},
 \tag{7}
$$
where $ {}^{(Y)}\pi_{\alpha\beta}=\mathbf D_\alpha Y_\beta+
\mathbf D_\beta Y_\alpha$. A fixed cutoff now costs $O(h A_Z^2/R)$.
L16 Lemma 1 with $\mathcal L G=(F_Z-\mathcal V Z,0)$ gives
$dZ\in C(K,L^2)$ and, in either time direction,
$$
 A_Z\lesssim \|dZ(s_0)\|_2+\|F_Z\|_{L^1_KL^2_x}
                         +\|\mathcal VZ\|_{L^1_KL^2_x}.          \tag{8}
$$
The exponential in $\mathcal I(K)$ is bounded. This step uses
no energy on the complement of $K$.

## 5. Absorption and finite increments

Here is a short check of the needed (L28.1). Put
$\mathcal E=A_Z+\|\square_{\mathbf g}Z\|_{L^1_KL^2_x}$,
finite by §4. L25 Lemmas 1–2 and §3.1 at $\sigma=1/2$
use $N_j\lesssim1+(\lambda h)^{1/3}$ pieces, $\lambda=2^j$.
For the reciprocal time exponents $0<r<1/2$ below, spatial reciprocal $1/2-r$,
the cost in $L^{1/r}_K L^{1/(1/2-r)}_x$ is at most
$$
 h^{r/3}\lambda^{7r/3}\min(1,(\lambda h)^{2r/3})
 \begin{cases}
   \lambda^{-\gamma} c_j &\text{for }P_j U_i,\\
   \lambda^{-1}\mathcal E &\text{for }P_j Z .
 \end{cases}
$$
Here $U_i$ is any entry listed in (L28.1),
$c_j=\lambda^\gamma D_j(K)$, $\|c\|_{\ell^2}\lesssim H_\gamma(K)$
by L25 (eq:cnt-envelope). In the second line apply L25 to the
unrestricted $G=dZ$, then invert the projected spatial gradient
on the annulus by smooth multipliers of kernel $L^1$ norm $O(\lambda^{-1})$.
For $j=0$ use §3 and Bernstein from six, since $r\ge11/28$
for $Z$. Both temporal signs and the stationary modes enter
through L24. Ordinary time powers sum on each input's own
partition before multiplying.

In slot order $(U_1,U_2,Z)$ start with $(8,8,12)/28$. Move
$1/28$ from a largest index to a smallest, ordering ties by slot,
doing nothing for three equal indices. On the first two slots
$r\ge1/4$, so the minimum times $\lambda^{2/3-\gamma}$ costs
at most $h^{\gamma-2/3}$. Hölder in space then time gives
$h^{2\gamma-1} c_j c_l\mathcal E\,2^{-(\max-\min)/12}$
up to constants for indices $j,l,m$. The sum over $m$ costs
$C(1+|j-l|)2^{-|j-l|/12}$ for the kernel. Apply discrete Young.
All products, even those returning to the ball, sum absolutely.
Spatial partial sums converge in $L^6$ on each slice by the
smooth graph bounds and the representative, so Fatou identifies
the estimate. Bounded coefficients may be applied afterwards.

Write $P_Z=\||\Theta|^2 Z\|_{L^1_K L^2_x}$,
$f_Z=\|F_Z\|_{L^1_KL^2_x}$ and $\kappa=h^{2\gamma-1}H_\gamma(K)^2$.
Since $|\mathcal V|\lesssim|\Theta|^2$, (L28.1) gives
$P_Z\le C\kappa(A_Z+f_Z+P_Z)$. First take $C\kappa\le1/2$
using (1), then reduce the uniform slope threshold once more
to absorb the resulting coefficient of $A_Z$ in (8). With
$D_Z=\|dZ(s_0)\|_2+f_Z$ we have
$$
 \begin{aligned}
 A_Z&\lesssim D_Z,\qquad P_Z\lesssim\kappa D_Z,\\
 \int_{K\times\mathbb R^3}|\mathcal V Z\,Y(Z)|\,dV_{\mathbf g}
   &\lesssim P_Z A_Z\lesssim\kappa(A_Z+f_Z)A_Z .
 \end{aligned}                                                     \tag{9}
$$
The last line uses the first absorption and bounded $\varrho,Y$.
It proves absolute (M0.3) for $f_Z=0$ at $\gamma=2/3$ under
the mass assumption. The observation of the evolving third
factor does not give (M0.1).

By (3)–(5) and (9), for any locally $C^2$ vertical $v$
through both faces with finite right side,
$$
 \sup_K\|dv\|_2\lesssim\|dv(s_0)\|_2+
                  \|\partial_\alpha(A^{\alpha\beta}\partial_\beta v)
                    \|_{L^1_K L^2_x}.                              \tag{10}
$$
For $q,q+z$ small and exact at the same plane and $z=dv$, the source
equals $-\partial_\alpha\mathcal R^\alpha$ with
$\mathcal R=\mathcal P(q+z)-\mathcal P(q)-Az$. Taylor's formula
gives $|\partial\mathcal R|\lesssim |z||\partial z|+
|z|^2(|\partial q|+|\partial z|)$ with the time derivative
included. The corrected coordinate momentum is
$\pi_v-\mathcal R^0$ where $\pi_v=-A^{0\beta}\partial_\beta v
=(a/n)T(v)$. Its derivative is
$\partial_i(A^{i\beta}\partial_\beta v+\mathcal R^i)$.
For a compactly supported homogeneous vertical test $w$
on the slab, symmetry gives
$$
 \left[\int (v\pi_w-w(\pi_v-\mathcal R^0))dx\right]_s^t
     =\int_s^t\int\mathcal R^\alpha\partial_\alpha w\,dx\,dt' .
$$
The energy argument uses the full divergence in (10).

For the comparison in [L27-04 (3)](L27-04-result.md), take
the exact graphs on a smooth linear data segment with parameter
$\theta\in[0,1]$. Convexity of L27 (eq:sm-small) and its common
interval lemma supply the graph hypotheses on both halves
after a fixed threshold reduction. The first comparison step
reserved here for increments $z=q_{\theta+\delta}-q_\theta$ is
$$
 \sup_{0\le\theta\le1-\delta}
 \|\partial_\alpha\mathcal R^\alpha\|_{L^1_{[-1,1]}L^2_x}
                 \stackrel{?}{=}o_{\rm pair}(\delta).
 \tag{11}
$$
It suffices to control $\sup_t(\|z\|_{H^2}+\|\partial_t z\|_2)$
by $C_{\rm pair}\delta^\beta$ with $\beta>1/2$ using L27
smooth bounds for this fixed pair. Only the coefficient of
the initial increment in (10) must be independent of higher norms.
No differentiability of the solution map has been used.

## 6. Characteristic flux and the open cap estimate

For a regular optical phase $u$, use $b^{-1}=-Tu=|\nabla u|_g$,
$N=b\nabla u$, $L'=Hdu$ affine, $L=bL'=T+N$,
$\underline L=T-N$ and a section orthonormal pair $e_A$.
This pair can differ from the L13 columns. Coarea gives
$dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$. In the domain $u>r$
the outgoing flux on $u=r$ uses $-\mathfrak j(u)=b^{-1}S(L,Y)$,
hence measure $n\,dt\,d\mu_\gamma$. For a general real one-form
$G$ write $G_L=G(L)$ and similarly in other slots. Decompose
$Y=\tau_* T+yN+\sum_A z_Ae_A$ and put $d_\pm=\tau_*\pm y$.
Using $d_+d_-=1+|z|^2$, the exact squares are
$$
 2S(L,Y)=d_-\sum_A(G_A+z_A G_L/d_-)^2+G_L^2/d_- ,
 \tag{12}
$$
and the same with $\underline L,d_+$ in place of $L,d_-$.
Both $d_\pm\simeq1$. For $G=\Theta(\cdot,e_b)$ sum over all
four L13 columns. Formula (6) now uses $\mathbf D^\alpha G_\alpha$
in place of $F_Z-\mathcal VZ$ and adds $-G^\alpha Y^\beta
(dG)_{\alpha\beta}$ to the divergence. Both sources consist of
$\Theta$ times $\mathbf D e_b$ by L16 (eq:cur-codazzi).
Thus (12) controls $\Theta(L,\cdot)$ and $\Theta(e_A,\cdot)$.
It misses $\Theta_{\underline L\underline L}$ in
$$
 \mathcal V=\tfrac12\Theta_{LL}\Theta_{\underline L\underline L}
 +\tfrac12\Theta_{L\underline L}^2
 -2\sum_A\Theta_{LA}\Theta_{\underline L A}+\sum_{A,B}\Theta_{AB}^2 .
$$
In particular $\mathbf R_{L\underline L L\underline L}$
also needs the missing component. Gauss gives
$\mathbf{Ric}_{LL}=\Theta_{LL}\operatorname{tr}_\gamma\Theta-
\sum_A\Theta_{LA}^2$ without any vacuum assumption.

For a smooth approximate phase $\widetilde u$ set
$\alpha=-T\widetilde u$, $\beta=|\nabla\widetilde u|_g$,
assume $0<c\le\alpha,\beta\le C$ and use the null proxy with
$N=\nabla\widetilde u/\beta$. Put $p_*=\beta^2-\alpha^2$,
$d=\alpha+\beta$. Coarea uses $n/\beta$ in place of $nb$.
Then
$$
 -\mathfrak j(\widetilde u)=
 \tfrac d2 S(L,Y)-\tfrac{p_*}{2d} S(\underline L,Y).
$$
For $0\le W\le1$ with $0\le W'\le C\lambda$ evaluate $W,W'$
at $\widetilde u-r$. On a slab $[s,t]$ the weighted face
difference plus $\int W'(-\mathfrak j(\widetilde u))dV_{\mathbf g}$
equals $\int W\mathbf D_\alpha\mathfrak j^\alpha dV_{\mathbf g}$
by (7) with the general divergence. Consequently
$$
 \int W'\left(\tfrac d2 S(L,Y)+\tfrac{(p_*)_-}{2d}
 S(\underline L,Y)\right)dV_{\mathbf g}
 \lesssim (1+\mathcal I(K)+\lambda\|(p_*)_+\|_{L^1_KL^\infty_x})A_G^2
 +A_G\|\mathcal L G\|_{L^1_KL^2_x},                               \tag{13}
$$
where $A_G=\sup_K\|G\|_2$ and $K=[s,t]$. The estimate is
uniform in $r$ for globally regular phases with these bounds.
For an exact phase take $W'$ an approximate identity. Compact
coarea first on regular charts and exhaustion by nonnegative
cutoffs give the upper bound on every regular level. For a
defective phase (13) is an average. On $q=0$, $u=x^1-t$ gives
$n=b=1$, $L=L'=\partial_t+\partial_1$. With $G=du$, $Y=T$,
$\widetilde u=(1+\eta)x^1-t$ and $|\eta|<1/2$, the signed
density is $-\eta$ for $p_*=2\eta+\eta^2$. This checks both signs.

The principal contraction against $du^{\otimes2}$ selects
$b^{-2}\Theta_{LL}$. Squaring before exact coarea gives weight
$nb^{-3}$. Here is a flat check for both temporal signs. Let
$G_2$ be a free Hessian with Fourier amplitude
$(-\epsilon',\omega')^{\otimes2}f_2(\xi')$, $\omega'=\xi'/|\xi'|$,
phase $x\cdot\xi'-\epsilon' t|\xi'|$. On $x=(t+r)\sigma+y$,
$y\perp\sigma$, $\sigma=\epsilon\omega$, the Jacobian of
$\xi'\mapsto(\sigma\cdot\xi'-\epsilon'|\xi'|,\xi'_\perp)$
is $1-\epsilon'\sigma\cdot\omega'$ in absolute value. The
map is injective off the axis by strict monotonicity.
Plancherel on this sheet gives
$$
 \|G_2(L,L)\|_{L^2(dt\,dy)}^2=
 \int(1-\epsilon'\sigma\cdot\omega')^3|f_2(\xi')|^2\,d\xi' .
$$
Thus a velocity gap $\lesssim\theta$ costs $\theta^3$ in norm.
For the first Hessian at frequency $\lambda$ with amplitude
$f_1$ on a cap of aperture $\theta$, its radial integral
against $e^{\mathrm i\epsilon\rho r}\rho^2d\rho$ costs
$C\lambda\|f_1(\rho\omega)\|_{L^2(\rho^2d\rho)}$ in $L^2_r$.
Integrate directions over the cap by Cauchy–Schwarz to gain
another $\theta$. For one gap bin the signed product in
$L^2_{t,x}$ costs $C\lambda\theta^4\|f_1\|_2\|f_2\|_2$.
Indeed at fixed $\omega$ one may restrict the partner by the
gap inside its trace. A bounded overlap cap covering has
boundedly many neighbors per cap, so summing pairs costs only
Cauchy–Schwarz on both inputs. The dyadic powers sum but give
no small gain at transverse angles. This calculation supplies
no $L^1_tL^3_x$ endpoint.

For an exact graph a corresponding cap argument still needs,
for a partner contribution $\Theta_{\kappa'}$ with cap energy
$\mathcal E_{\kappa'}$ at velocity gap $O(\theta)$, a bound such as
$$
 \sup_r\left(\int_{u=r}nb^{-3}
             |(\Theta_{\kappa'})_{LL}|^2dt\,d\mu_\gamma\right)^{1/2}
       \stackrel{?}{\lesssim}\theta^3\mathcal E_{\kappa'} .
 \tag{14}
$$
The full current (13) gives no such power. A spatial cap
projection would also require its commutators with the
coefficients and the frame. For L22's corrected phase
$\widetilde u=u_{\rm c}+w c_{\rm c}$,
$A_{\rm c}=\mathsf S_kF$, $w=F-A_{\rm c}$, $v_{\rm c}=dA_{\rm c}$,
$V=H_{v_{\rm c}}du_{\rm c}$, $c_{\rm c}=(\ell+v_{\rm c})(V)$,
(eq:err-signed) gives
$$
 p_*=-a^2(Vw)^2+2w a_{v_{\rm c}}^2\partial^2 A_{\rm c}(V,V)
       -2w(Vw)dc_{\rm c}(U)+w^2H(dc_{\rm c},dc_{\rm c}).
$$
Even after charging (13), taking two coordinate derivatives
of $A_*e^{\mathrm i\rho\widetilde u}$ also costs the terms
$\partial^2 A_*+\mathrm i\rho(A_*\partial^2\widetilde u+
dA_*\otimes d\widetilde u+d\widetilde u\otimes dA_*)$ after
removing the exponential and the principal term. The contraction
$a^2 H\otimes H$ varies with $q$. Neither (14) nor estimates
on these errors after angular summation follow from a pointwise
defect. The proof of (9) uses only L24–L25 observations of
the actual fields and $dZ$ and bounded coefficients after the
product. It needs none of these additional cap estimates.

## 7. Exact tests

At the origin prescribe small compact smooth data agreeing nearby with
$$
 F_0=\tfrac12(A+B-D/2)(x^1)^2+\tfrac12 D(x^2)^2,\qquad
 F_1=(B-A)x^1 .
$$
L27 gives a smooth exact graph with the required margin and
small mass on either half for sufficiently small coefficients
(use its weighted case at equality). At this point $q=0$,
$H=m^{-1}$, $F_{tt}=A+B+D/2$ by the solved row. In the null
frame of $x^1-t$ the only possibly nonzero entries up to
symmetry are
$$
 (\Theta_{LL},\Theta_{\underline L\underline L},
 \Theta_{L\underline L},\Theta_{22})=a_0(4B,4A,D,D).
$$
Thus $\mathcal V=a_0^2(8AB+3D^2/2)$,
$\mathbf{Ric}_{LL}=4a_0^2BD$. Varying $A$ fixes all the
tangential slots in this null frame. The choice $A\ne0,B=D=0$
gives a nontrivial null jet with $\mathcal V=0$. For $p=0$
direct differentiation at $q=0$ gives
$\partial_{\alpha\beta}a=-m^{-1}(\partial_\alpha q,\partial_\beta q)$,
confirming (2) also for either sign of $AB$ at $D=0$.
These are initial jets of compact data and use no assertion of
agreement away from that face.

A null plane wave checks the time derivative in (5). Write
$u=x^1-t$, $F=f_\circ(u)$ with a small smooth profile and
$D=m^{-1}du$, $c=\ell(D)$. Then
$\mathbf gD=(1+cf_\circ')du$ and
$\varrho=1+cf_\circ'$ by the rank two determinant formula.
The graph is timelike, $H^{\alpha\beta}\partial_\alpha q_\beta=0$
and $\mathcal V=0$ since $H(du,du)=0$. On any tilt with
$c\ne0$, $a=a_0/(1+cf_\circ')$ can have nonzero time derivative.
Cut both data off outside the ball of radius three, identically
preserving them on the ball of radius two. L27 applies after
shrinking the profile amplitude. The exact solutions agree on
$|x|<2-2|t|$, $|t|<1$. Indeed the slope difference satisfies
the L27 symmetric system with a bounded zeroth order term on
this cone. In the $\mathsf S$ energy the speed in any unit
spatial direction is at most two by continuity from the
eigenvalues $0,\pm1$ at zero. The moving boundary contributes
nonpositively in either direction, so zero initial difference
propagates by Gronwall. This realizes $d(av)\ne0$ for a constant
vertical $v\ne0$ even on the finite energy graph.

For $\mathcal V(0)\not\equiv0$, dropping the $L^6$ representative
from (L28.3) fails even on this fixed graph. Take
$Z=1-t^2\mathcal V(0,x)/(2H^{00}(0,x))$. Then
$dZ(0)=0$ and $F_Z(0)=0$ by harmonic coordinates. Smoothness
and the solved equation give $F_Z=O_{L^2}(t)$, while
$\|\mathcal V Z\|_{L^1_{[0,h]}L^2_x}\gtrsim h$ for small $h$.

For the time power fix real nonzero $f_*\in C_c^\infty$,
$g_*=\epsilon_*\Delta f_*$ with $\epsilon_*>0$ small. On
any admissible plane take unscaled chart data $r(f_*,g_*)$,
$r>0$ small. L27 on $[-1,1]$ bounds the slope $q_r$ in each
fixed $C_tH^k_x$ by $O_k(r)$, also with any fixed number of
time derivatives by its solved system. Write $Z_r=a_{q_r}
\partial_t F_r/r$. Differentiating $\partial_\alpha\mathcal
P^\alpha(q_r)=0$ in $t$ and using (3) gives $F_{Z_r}=0$.
No variation of data is required. The integral
$$
 J_r(t)=\int (\mathcal V_r/r^2) Z_r\,\partial_t Z_r\,dx
$$
has uniformly bounded derivative by the $L^2,L^\infty,L^2$
bounds on the factors and their derivatives. Since
$\partial_t^2 F_r(0)=r\Delta f_*+O_{H^2}(r^2)$,
$$
 J_r(0)=a_0^4\epsilon_*\int
 \big((\Delta f_*)^2+|\partial_x^2 f_*|^2
 -2\epsilon_*^2|\partial_x\Delta f_*|^2\big)(\Delta f_*)^2 dx+O(r).
$$
Choose $\epsilon_*$ small, then $r$ small. This gives a
uniform positive lower bound for $|t|\le c_*$ with fixed
$c_*>0$ sufficiently small.

Take $\lambda=2^j\to\infty$, $r=\eta\lambda^{1/2-\gamma}$
with fixed small $\eta>0$, and
$$
 F_\lambda(t,x)=\lambda^{-1}F_r(\lambda t,\lambda x),\qquad
 Z_\lambda(t,x)=\lambda^{1/2}Z_r(\lambda t,\lambda x),\qquad
 K=J=[0,c_*/\lambda].
$$
These are exact by scaling, with the same timelike margin.
Here $\|P_lq_\lambda\|_\infty\lesssim
r\min((2^l/\lambda)^{3/2},(2^l/\lambda)^{-5/2})$
by Bernstein from the unscaled $L^2,\dot H^4$ bounds.
Thus $\mathcal I(K)\lesssim r^2$. The block suprema in space
sum to $O(r)$, so the L13 frame product and its Gram normalization
give $e=I_4+O(r)$, and $\varrho=1+O(r)$. Scaling Sobolev norms,
the nonzero initial profile and (1) give
$H_\gamma(K)\simeq E\simeq\eta$, $A_{Z_\lambda}\simeq1$.
Since $\mathcal V_\lambda=\lambda^2\mathcal V_r(\lambda t,\lambda x)$,
the powers of $\lambda$ cancel against $dt\,dx$ in the signed pairing.
The same three factor bounds control the error after replacing
the frame and density by the identity and one. Consequently
$$
 \int\mathcal V_\lambda Z_\lambda e_0(Z_\lambda)dV_{\mathbf g}
 =r^2\left(\int_0^{c_*}J_r(t')\,dt'+O(r)\right)
 \gtrsim h^{2\gamma-1}H_\gamma(K)^2 A_{Z_\lambda}^2 .
$$
The same holds on the negative half with increasing integration
limits. By (9) and slice Cauchy–Schwarz the power is also sharp
for the source bound. At equality only the given-graph mass
hypothesis is asserted after scaling.

## Inputs and boundary

The first comparison estimate left for a further module is
(11). The potential alone in (M0.1), the graph trace (14),
unweighted endpoint mass, localized and rough comparison remain
separate. Earlier work files were leads only.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L28](L28.md) | (L28.1)–(L28.3) | 4BC0D06CDBAF |
| [L13](../tex/frame.tex) | §1, Lemma 1 | B24472725A08 |
| [L14](../tex/source.tex) | §1.2 | 002E316EA05A |
| [L16](../tex/current.tex) | Lemma 1, eq:cur-codazzi | 726E074326D3 |
| [L19](../tex/propagation.tex) | eq:pr-after | 38C7D1A39BB5 |
| [L22](../tex/error.tex) | eq:err-signed | 8433DCA10741 |
| [L24](../tex/transfer.tex) | eq:trf-goal | CD946C94DD26 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, Lemmas 1–2, §3.1 | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | §1, Lemmas 3–4, eq:sm-common | CF0679C22C1B |
| [L27 verdict](L27-04-result.md) | (3) | BB5F7BAC5AE8 |
| [M0](M0.md) | A and C | BABAB7C2EDEA |
| [Earlier cap question](M0-06-result.md) | What is still needed on a graph | 5B80C7E86235 |
| [Prior product](M0-07-forcing.md) | (F1)–(F4) | 08701EE1F897 |
| [Earlier test](M0-08-audit.md) | Signed pairing | 90B65BC4559E |
| [Prior estimate](M0-09-result.md) | (1)–(4) | 7400816B4E6F |
| [Comparison lead](L9-02-comparison.md) | (4)–(6) | 1EE5B2996E5D |
