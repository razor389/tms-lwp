# D06b · The differentiated coarse eikonal

22 December 2026 · [Inputs](D06-graph.md) · [Original §3](D01-waves.md)

## 1. Statement and normalizations

Use D06a (1), (2), (6) and (7). For $v=da$ write
$\mathbf g_a=\mathbf g_{da}$, $H=H_v$, $\mathbf D_a$ for its connection
and $g_a$ for the spatial metric. In this part put
$J_{\alpha\beta}=\partial_{\alpha\beta}a$.
The matrices of the solved equation in D06a will no longer occur.
We use the future solution $\mathcal U$ of
$$
 H(d\mathcal U,d\mathcal U)=0,\qquad
 \mathcal U(t_*,x,\eta)=x\cdot\eta,\qquad \eta\in\mathbb R^2\setminus\{0\}.
$$
Use the following notation, with $d$ acting in spacetime,
$$
\begin{aligned}
 Y&=d\mathcal U,\qquad V=HY,\qquad (1,w)=V/V^0,\qquad
 \mathcal T=\partial_t+w\cdot\partial_x,\\
 S&=\mathbf D_a^2\mathcal U,\qquad
 \mathcal C=(\ell+v)(V)=Y(U_v),\\
 Z_i&=\partial_{\eta_i}\mathcal U,\qquad
 B^*_{ij}=\partial_{x^j}Z_i,\qquad G^i{}_j=\partial_{x^j}w^i .
\end{aligned}
$$
Here $U_v=H(\ell+v)$ is the tangent component of the ambient vertical
in graph coordinates. The first index on $B^*$ is the label index.

**Claim.** The phase exists smoothly on the whole slab and is positively
homogeneous of degree one. On each fixed closed annulus in $\eta$,
for every word $\mathcal D^k$ of length $k\ge0$ in
$M^{-1}\partial_x,P^{-1}\partial_\eta$,
$$
 |\mathcal D^k S|\lesssim_k K,\qquad
 |\mathcal D^k(B^*-I_2)|\lesssim_k\Delta_1,\qquad
 |\mathcal D^k G|\lesssim_k E_1(t). \tag{1}
$$
The bounds are uniform in $x$ and include both time faces. Smallness
of the parameters will be fixed at order zero.

## 2. Hamiltonian and ray map

The shift in $\partial_t=n_a T_a+\beta_a$ is determined by
$\beta_a^i=g_a^{ij}(\mathbf g_a)_{0j}$. In particular
$$
 (\mathbf g_a)_{0j}=\ell_0 v_j+v_0\ell_j+v_0 v_j,\qquad
 n_a^2=1-2\ell_0v_0-v_0^2+|\beta_a|_{g_a}^2 .
$$
For a spatial covector $\zeta$ put $r=|\zeta|_{g_a^{-1}}$.
Since $H(Y,Y)=r^2-n_a^{-2}(Y_0-\beta_a\cdot\zeta)^2$
when $Y_{\rm sp}=\zeta$, the future branch gives
$$
 \mathcal H=n_a r-\beta_a\cdot\zeta,\qquad
 Y_0=-\mathcal H,\qquad V^0=r/n_a,\qquad
 w=-\beta_a+n_a g_a^{-1}\zeta/r . \tag{2}
$$
On $|\eta|=1$ write $u=\mathcal U|_{\mathbb S^1}$. Then
$L'_a=V$, $b_a^{-1}=-T_a(u)=r$,
$L_a=b_a V=T_a+N_a$ and $N_a=(0,g_a^{-1}\zeta/r)$.
Thus $\mathcal T=n_a L_a$. Spatial coarea at fixed label gives
$dV_{\mathbf g_a}=n_a b_a\,dt\,du\,d\mu_\gamma$ on regular sections.
All estimates below use the parameter $t$ along the ray.

Start $\dot X=\partial_\zeta\mathcal H$,
$\dot\zeta=-\partial_x\mathcal H$ at $(z,\eta)$ at $t_*$.
Since $|\partial_x\mathcal H|\lesssim A|\zeta|$ and
$\int_I A\,dt\le D_1$, the momentum remains in a fixed enlarged
annulus, $|\zeta-\eta|\lesssim D_1$. The velocity is bounded.
At fixed $M$ the first derivatives of this system in $(X,\zeta)$
are uniformly bounded there by D06a (2). This gives a smooth flow
to both faces and continuity in $t$ of the position derivative
$\partial_z X$ in the uniform norm.

Start on the interval around $t_*$ where
$\sup_{z,\eta}|\partial_z X-I_2|<3/4$ in matrix operator norm.
For each $x$ solve $z=x-(X(t,z,\eta)-z)$ by contraction on the
whole plane. Set $\mathcal U(t,X,\eta)=z\cdot\eta$.
For every variation in $z$,
$$
 \frac{d}{dt}(\zeta\cdot\delta X)
 =-\partial_x\mathcal H\cdot\delta X+
          \zeta\cdot\delta(\partial_\zeta\mathcal H)=0
$$
by homogeneity. Hence $\partial_x\mathcal U=\zeta$ and
$\partial_t\mathcal U=-\zeta\cdot\partial_\zeta\mathcal H=-\mathcal H$.
This constructs the desired phase while the strict bound holds.
Rescaling the initial momentum by a positive factor rescales the
momentum by that factor and preserves the position.

## 3. Transport of all Hessian components

Resolving the ambient second derivative $Z J_{\alpha\beta}$, with
$Z$ the ambient vertical, gives
$\mathbf\Gamma_a^\rho{}_{\alpha\beta}=U_v^\rho J_{\alpha\beta}$
and $\Theta_a=a_v J$. Thus $S=\partial Y-\mathcal C J$ and
$S(V,\cdot)=0$ by the eikonal equation. In the curvature convention
of the graph notes,
$$
\begin{aligned}
 \mathbf D_{a,V}S&=-S H S-\mathbf R_a(\cdot,V,\cdot,V),\\
 (\mathbf R_a)_{\alpha V\beta V}
   &=a_v^2\big(J_{\alpha\beta}J_{VV}-J_{\alpha V}J_{\beta V}\big).
\end{aligned} \tag{3}
$$
Indeed commute $\mathbf D_\rho$ past $\mathbf D_\alpha$ on
$Y_\beta$ for this connection. The contracted commutator equals
$-V^\rho V^\sigma(\mathbf R_a)_{\sigma\beta\rho\alpha}$.
Differentiating $V^\rho S_{\rho\beta}=0$ gives the quadratic term.
In a null frame $(L_a,\underline L_a,e)$ the signed contraction
$(SHS)_{\alpha\beta}$ reduces to $S_{\alpha e}S_{e\beta}$.
The Gauss term retains its full trace
$\mathbf{Ric}_a(V,V)=(\operatorname{tr}_H\Theta_a)\Theta_a(V,V)
-H(\Theta_a(V,\cdot),\Theta_a(V,\cdot))$.
No trace condition on the coarse graph has been used.

**Coordinate check.** Differentiate the inverse matrix, using
$1-(\ell+v)(U_v)=a_v^2$. This gives
$$
\begin{aligned}
 \partial_\alpha V&=H S_{\alpha\cdot}-U_v J_{\alpha V},\\
 \partial_\alpha\mathcal C&=S_{\alpha U_v}+a_v^2J_{\alpha V}.
\end{aligned} \tag{4}
$$
In $V^\rho\partial_\rho(\partial_\alpha Y_\beta-\mathcal C J_{\alpha\beta})$
use $V^\rho\partial_\rho Y_\beta=\mathcal C J_{\beta V}$.
The terms with third derivatives cancel by
$\partial_\alpha J_{\beta\rho}=\partial_\rho J_{\alpha\beta}$.
The remaining terms are
$$
 -(S H S)_{\alpha\beta}
 +J_{\alpha V} S_{\beta U_v}+J_{\beta V} S_{\alpha U_v}
 -a_v^2(J_{\alpha\beta}J_{VV}-J_{\alpha V}J_{\beta V}).
$$
The two middle terms account for the connection on both slots.
This also checks the sign in (3).

## 4. Continuation and the inverse label map

On the initial slice $S_{ij}=-\mathcal C J_{ij}$ and
$S_{0i}=-w^j S_{ji}$, $S_{00}=w^i w^j S_{ij}$.
Hence $|S(t_*)|\lesssim A(t_*)$ in all slots.
The connection and curvature are bounded by $CA$ and $CA^2$,
respectively, also after any fixed number of scaled spatial
derivatives with order-dependent constants. Indeed D06a (2)
controls $J$ and every positive scaled spatial derivative of $v$
costs $O_k(A/M)$. Divide (3) by $V^0\simeq1$ and integrate on
each ray between $t_*$ and $t$ in either direction. Since
$\int_I A^2\,dt\le M X_I$,
$$
 |S(t)|\le C_0 K+C_0\int_{\min(t,t_*)}^{\max(t,t_*)}
                              (A|S|+|S|^2)\,dl .
$$
If $K=0$ the graph perturbation has zero slope. Otherwise the
bound $2C_0 K$ improves to $3C_0K/2$ by D06a (7) for small
$\delta$. The initial values and continuity give $|S|\lesssim K$.
Equation (4) now yields $|\partial w|\lesssim E_1$, including time.

Along each ray $\frac{d}{dt}\partial_z X=G\partial_z X$, hence
$$
 |\partial_z X-I_2|\le\exp\left(C\int_I E_1\,dt\right)-1<1/2.
$$
This strictly improves the original $3/4$ bound. The uniform
continuity in time from §2 extends the construction to both faces.

Differentiate the Hamilton–Jacobi equation in the label once,
using $\partial_\zeta\mathcal H=w$. Then
$$
 \mathcal T Z_i=0,\qquad
 \mathcal T B^*=-B^*G,\qquad B^*(t_*)=I_2 . \tag{5}
$$
In particular $(Z_1,Z_2)(t,X,\eta)=z$ and
$B^*(t,X,\eta)\partial_z X=I_2$. Integration gives
$|B^*-I_2|\lesssim\Delta_1$. This proves (1) at order zero.

## 5. Mixed derivatives

Use $|f|_k$ for the maximum at a point of the component norms
over words of length exactly $k$, with $|f|_{\le k}$ for the
maximum through $k$. For the transport inequalities take maxima
over all such words on the same ray. Put
$$
 \Lambda=E_1+M/P,\qquad
 \int_I\Lambda\,dt\lesssim\Delta_1+\frac{Md_I}{1+Md_I}\lesssim1 .
 \tag{6}
$$
The second term may be close to one. Only its boundedness will
enter Gronwall.

Assume (1) through order $k-1$ for $k\ge1$. We first bound
the coefficients at order $k$. For a derivative of
$\zeta=Y_{\rm sp}$ of positive order $j\le k$, use one label
derivative if present. This gives $P^{-1}$ times a derivative
of $B^*$ of order $j-1$. For a purely spatial word use
$M^{-1}\partial_{x^i}Y_l=M^{-1}(S_{il}+\mathcal C J_{il})$.
The coefficients $Y_0,V,w,\mathcal C$ are smooth functions
of $(v,\zeta)$ on the compact ranges in §2. Applying the two
rules successively in increasing $j$ gives
$$
 \big|\mathcal D^j(\zeta,Y_0,V,w,\mathcal C)\big|
 \lesssim_k
 \begin{cases}
 E_1/M &\text{for purely spatial words},\\
 1/P &\text{for words containing a label derivative}.
 \end{cases} \tag{7}
$$
Indeed at least one factor in a product with a label derivative
has that derivative on $\zeta$, since $v$ is label independent.
All other scaled factors are bounded by D06a (7) and the lower
orders. In particular $M|w|_j\lesssim_k\Lambda$.

For a multi-index $\alpha$ of length $k$ the full commutator is
$$
 [\mathcal T,\mathcal D^\alpha] f
 =-\sum_{0<\beta\le\alpha}{\alpha\choose\beta}
  M(\mathcal D^\beta w)\cdot
                (M^{-1}\partial_x)\mathcal D^{\alpha-\beta} f .
 \tag{8}
$$
For $|\beta|=1$ the last factor is another word of length $k$.
It is included in $|f|_k$, even if a label derivative has been
replaced by a spatial derivative. For $|\beta|\ge2$ its order
is at most $k-1$. The coefficient in either case is bounded by
$C_k\Lambda$ by (7).

**Hessian.** The right side of the coordinate equation in §3
divided by $V^0$ is a sum of products of types $S^2,JS,J^2$
with smooth coefficients in $(v,\zeta)$. Equation (7) bounds
all coefficient derivatives through $k$. Terms with order $k$
on $S$ cost $C_k E_1 |S|_k$. Lower products cost
$C_k(E_1K+A^2)$. From (8),
$$
 \max_{|\alpha|=k}|\mathcal T\mathcal D^\alpha S|
 \lesssim_k \Lambda |S|_k+\Lambda K+A^2 .
$$
The slot formulas at $t_*$ give $|S(t_*)|_k\lesssim_k A(t_*)$
because $\zeta(t_*)=\eta$. Integrate the finite system of words
along the ray in either direction. Equation (6) and
$\int_I A^2\,dt\le M X_I\le K$ yield $|S|_k\lesssim_k K$.

**Velocity gradient.** Formula (4) expresses $\partial V$
algebraically in $S,J$ and functions of $(v,\zeta)$.
Differentiate $w=V^{\rm sp}/V^0$ once before applying the
scaled words. This proves $|\partial w|_k\lesssim_k E_1$ with
the new order of $S$, including $|G|_k$.

**Label matrix.** Write $R=B^*-I_2$ and commute
$\mathcal T R=-G-RG$. The term with no $R$ costs at most
$C_k E_1$ by the preceding step. All lower words of $R$ cost
$C_k\Delta_1$. Thus
$$
 \max_{|\alpha|=k}|\mathcal T\mathcal D^\alpha R|
 \lesssim_k\Lambda |R|_k+\Lambda\Delta_1+E_1 .
$$
The initial values vanish. Equations (6) and D06a (7) give
$|R|_k\lesssim_k\Delta_1$. In particular the $M/P$ coefficient
from (8) acts on a derivative of the difference $R$. It never
multiplies a free identity matrix. This closes (1) for every
fixed finite order without any further smallness assumption.
