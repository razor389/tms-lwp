# L20-01 · Linear ray variations before inversion

25 December 2026 · [Card](L20.md) · [Conventions](../notes/notation.md)

**Result.** Under the first line of (L20.1), (L20.2) holds with
small $E$ and $D$ alone. A linear system for variations at fixed
graph time proves invertibility before constructing the phase.
The third time derivative enters the subsequent scalar wave row.
The fixed-time operator test (15) below remains separate.

## One interval

Use $y=C_p X=(t,x)$ on the original slices, $|p|\le A_1$,
$Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ on a smooth exact graph,
$0<|J|\le1$ closed. Assume $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$. For $M=2^k$, $k\ge0$,
write $A=\mathsf S_kF$, $v=dA$, $J^A=\partial^2 A$,
$h_{\rm tail}=F-A$, $\Lambda=\sum_l\min(M,2^l)\|P_lq\|_\infty$.
Use positive component norms in $dt,dx$ and one-sided derivatives
at the faces. Constants depend on the plane bounds, cutoff and
indicated derivative orders. They are uniform in $\gamma$, higher
graph norms, frequencies, directions of time and signs.

For $I\subset J$ closed, $d=|I|>0$, put
$$
 P_M=1+Md,\qquad M\mathcal J=\int_I\Lambda^2\,dt,\qquad
 D=\sqrt{Md\mathcal J}\le\eta_0,\qquad \Delta=D+D^2 .
$$
Continuity follows from the smooth Sobolev bounds and convergence
of the dyadic tails. If $\mathcal J=0$ every block is zero on $I$,
so the affine formulas below hold at any anchor. Otherwise fix one
interior $t_*$ by averaging, $d\Lambda_*^2\le2M\mathcal J$,
$\Lambda_*=\Lambda(t_*)$, the same for all labels. For
$K=\Lambda_*+M\mathcal J$, $R=\Lambda+K$,
$$
 \begin{aligned}
 \int_I\Lambda&\le D,&
 \mathcal J&\le D\|\Lambda\|_\infty/M\lesssim ED M^{-\delta},\\
 dK&\le\sqrt2D+D^2,&
 dK^2&\le(4+2D^2)M\mathcal J,\\
 \int_I R&\lesssim\Delta,&\int_I R^2&\lesssim M\mathcal J,\\
 R/M&\lesssim EM^{-\delta},&
 P_M K/M&\lesssim EM^{-\delta}+\Delta .
 \end{aligned}                                                     \tag{1}
$$
For the second inequality use $\int\Lambda^2\le\|\Lambda\|_\infty
\int\Lambda$. Here and below the spacetime cutoff bounds in (L20.1)
are stipulated. The rays use only $|J^A|\lesssim\Lambda$ with any
fixed number of $M^{-1}\partial_x$ derivatives and
$\Lambda\lesssim EM^{1-\delta}$. Each positive scaled spatial
derivative of $v$ costs $O_l(\Lambda/M)$.

## Geometric inputs

Use the [frame module](../tex/frame.tex), Section 1, with
$\ell=C_p^{-T}p$, $P(v)=p+C_p^Tv$,
$a_v=Q(P(v))^{-1/2}$ and $\varrho_v=Q_p^{-1/2}/a_v$. Then
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad
 H_v=\mathbf g_v^{-1},\quad U_v=H_v(\ell+v),\quad
 \mathbf\Gamma_v=U_v\otimes J^A,\quad \Theta_v=a_vJ^A .
$$
The small slope estimate $|q|+|v|\lesssim E$ follows from
eq:frame-slope. In particular $Q(P(v)),Q(P(q))\ge Q_p/2$.
Smooth coefficient functions of $v$ below have uniformly bounded
derivatives. In the convention
$\mathbf R^v_{\alpha\beta\mu\nu}
=\mathbf g_v(\partial_\alpha,[\mathbf D^v_\mu,\mathbf D^v_\nu]
\partial_\beta)$, Gauss gives
$$
 \begin{aligned}
 \mathbf R^v_{\alpha\beta\mu\nu}
 &=a_v^2(J^A_{\alpha\mu}J^A_{\beta\nu}
                   -J^A_{\alpha\nu}J^A_{\beta\mu}),\\
 \mathbf{Ric}_v(V,V)
 &=(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)
             -H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot)).
 \end{aligned}                                                     \tag{2}
$$
Indeed the tangent map is
$\mathcal E_v Z=(C_p^{-1}Z,(\ell+v)(Z))$.
Its derivative is the ambient vertical times $J^A$. The upward
normal $\nu_v=a_v(-m^{-1}P(v),1)$ satisfies
$\bar m(\partial_\mu\nu_v,\mathcal E_v\partial_\alpha)
=-\Theta_{v,\mu\alpha}$. Commuting the ambient derivatives of
$\mathcal E_v\partial_\beta$ and taking the tangent part gives (2).
The coarse trace stays in the signed contraction. The connection
and curvature cost $C_l\Lambda$ and $C_l\Lambda^2$, respectively,
through $l$ scaled spatial derivatives.

Let $g_v$ be the spatial metric,
$n_v=(-H_v^{00})^{-1/2}$, $\beta_v^i=g_v^{ij}(\mathbf g_v)_{0j}$,
$T_v=n_v^{-1}(\partial_t-\beta_v)$. Then
$g_v=I_3+O(E)$, $n_v=1+O(E)$, $\beta_v=O(E)$.
Here $\partial_t=n_p^{-1}(\partial_{X^0}-\beta_p\cdot
\partial_{X^{\rm sp}})$ in physical variables. Both shifts matter.
For a spacetime covector $\pi=(\pi_0,\zeta)$ put
$\rho_v=(g_v^{ij}\zeta_i\zeta_j)^{1/2}$ and
$2\mathfrak p=H_v(\pi,\pi)=\rho_v^2-n_v^{-2}(\pi_0-\beta_v\cdot\zeta)^2$.
The future root $\pi(T_v)<0$ gives
$$
 \begin{aligned}
 \pi_0&=-\mathcal H,\quad \mathcal H=n_v\rho_v-\beta_v\cdot\zeta,\quad
 V=H_v\pi,\quad V^0=\rho_v/n_v,\quad r=(V^0)^{-1},\\
 W&=rV=(1,w),\qquad w=\mathcal H_\zeta
        =-\beta_v+n_vg_v^{-1}\zeta/\rho_v .
 \end{aligned}                                                     \tag{3}
$$

## The linear system on rays

Solve $\dot{\mathcal X}=\mathcal H_\zeta$, $\dot\zeta=-\mathcal H_x$
from $(z,\eta)$ at $t_*$ for all $z\in\mathbb R^3$,
$1/2\le|\eta|\le2$. A dot denotes ordinary graph time along
$Y=(t,\mathcal X)$. Since $|\mathcal H_x|\lesssim\Lambda|\zeta|$,
$|\zeta-\eta|\lesssim D|\eta|$ in either direction. Momentum stays
in an enlarged compact annulus and speed stays bounded. Smooth
ODE solutions and their parameter derivatives therefore exist
through both closed faces. The same reasoning works on a slightly
larger launch annulus.

For now $V,W$ are fields along $Y$. Differentiating
$\mathfrak p(y,-\mathcal H,\zeta)=0$ in $y$ at fixed $\zeta$
gives $\partial_y\mathfrak p=V^0\partial_y\mathcal H$, the left
derivative taken at fixed $\pi$. Also $\dot\pi_0=-\mathcal H_t$
by Hamilton's system. Thus
$\dot\pi_\alpha=-r\partial_\alpha\mathfrak p
=\tfrac r2\partial_\alpha(\mathbf g_v)_{\mu\nu}V^\mu V^\nu$.
This is $\mathbf D^v_t\pi=0$ along $Y$, hence
$\mathbf D^v_t V=0$ and $\dot Y=W$.

For each component $a$ of the initial position or label define
$A_a=\partial_a Y$ and $B_a=\mathbf D^v_a V$ along the parameter
map, with $A_a^0=0$. These letters with subscripts denote ray
variations. Differentiating $\dot Y=rV$, using
$\partial_a V=B_a-\mathbf\Gamma_v(A_a,V)$ and commuting covariant
derivatives on $V$ yields the exact system
$$
 \begin{aligned}
 \dot A_a&=r(I_4-W\otimes dt)
             \big(B_a-\mathbf\Gamma_v(A_a,V)\big),\\
 \dot B_a&=-\mathbf\Gamma_v(W,B_a)
                  -rH_v\mathbf R^v_{\cdot V A_a V}.
 \end{aligned}                                                     \tag{4}
$$
Indeed $\mathbf D^v_t B_a=[\mathbf D^v_t,\mathbf D^v_a]V$
has lower components $\mathbf R^v_{\cdot V W A_a}$, explaining
the sign. No invertibility of the position map entered (4).
The projection in the first row accounts for parametrization by $t$.

Let $A_{\rm in}$ denote the initial position matrix
$\binom{0}{I_3}$, and write $\mathscr D$ for $M^{-1}\partial_z$
or $P_M^{-1}\partial_\eta$. We claim for all words of fixed length
$l\ge0$,
$$
 \begin{aligned}
 |\mathscr D^l(A_z-A_{\rm in})|&\lesssim_l\Delta,&
 |\mathscr D^lB_z|&\lesssim_l K,\\
 |\mathscr D^lA_\eta|&\lesssim_l |t-t_*|,&
 |\mathscr D^lB_\eta|&\lesssim_l 1 .
 \end{aligned}                                                     \tag{5}
$$
At launch $A_\eta=0$. The initial $B_z,B_\eta$ cost $\Lambda_*,1$
respectively through all these orders. This follows by differentiating
(3) at $(t_*,z,\eta)$ and adding $\mathbf\Gamma_v(A_a,V)$.

At order zero the four blocks of the system matrix in (4) cost
$C\left(\begin{smallmatrix}\Lambda&1\\\Lambda^2&\Lambda\end{smallmatrix}\right)$.
Assume $\mathcal J>0$, so $\Delta,K>0$. On the position columns apply
Gronwall to $((A_z-A_{\rm in})/\Delta,B_z/K)$. The matrix and the source
from $A_{\rm in}$ are bounded componentwise by
$$
 C\begin{pmatrix}\Lambda&K/\Delta\\
                  \Delta\Lambda^2/K&\Lambda\end{pmatrix},
 \qquad
 C\binom{\Lambda/\Delta}{\Lambda^2/K}.
$$
All entries have bounded integrals by (1) and $M\mathcal J\le K$.
On the segment of length $s=|t-t_*|>0$ ending at the evaluation
time, hold $s$ fixed and use $(A_\eta/s,B_\eta)$. The off-diagonal
rates are $C/s,Cs\Lambda^2$, again integrable with bounded cost.
This proves (5) at order zero using unoriented integrals.

Suppose (5) holds through $l-1$, $l\ge1$. For $1\le j\le l$,
$|\mathscr D^j\mathcal X|\lesssim_l 1/M$ since $d/P_M\le1/M$.
Thus the pullbacks of $v,\mathbf\Gamma_v,\mathbf R^v$ have positive
order derivatives through $l$ bounded by
$C_l\Lambda/M,C_l\Lambda,C_l\Lambda^2$. Each derivative on the
outer field is paired with a positive derivative of $\mathcal X$.
Now $\partial_a V=B_a-\mathbf\Gamma_v(A_a,V)$ gives derivatives
of $V$ in increasing order $j$ through $l$, using only lower
orders of $V,A_a,B_a$. Starting with a position or label derivative
gives respectively $C_l R/M$ or $C_l(1+d\Lambda)/P_M$. Both are
bounded by (1). Consequently the same bounds for the four
coefficient blocks in (4) hold through order $l$ with constants
$C_l$. Differentiating the two rescaled systems commutes with
$d/dt$. Each differentiated coefficient multiplies only a lower
order rescaled variation, bounded on the whole segment by induction.
The previous integrable majorants thus prove (5) through order $l$.
Only order zero determines the smallness thresholds.

## Inversion, phase and signed Hessian

Take $\eta_0$ so small that
$\sup_{t,z,\eta}\|\partial_z\mathcal X-I_3\|_{\rm op}
\le C\Delta<1/4$ by (5). For each $x$ the equation
$z=x-(\mathcal X(t,z,\eta)-z)$ is a strict contraction on all
of $\mathbb R^3$. The unique inverse is smooth by the inverse
function theorem, with one-sided versions at the faces.
Define $\mathcal U(t,\mathcal X,\eta)=z\cdot\eta$.
For any variation of the launch parameters, Euler homogeneity gives
$$
 \frac d{dt}(\zeta\cdot\delta\mathcal X)
 =-\mathcal H_x\cdot\delta\mathcal X+
    \delta(\zeta\cdot\mathcal H_\zeta)-\delta\zeta\cdot\mathcal H_\zeta=0.
$$
Varying $z$, then $t$ and $\eta$, gives on the ray
$$
 d\mathcal U=\pi,\quad \partial_\eta\mathcal U=z,\quad
 \mathcal Z_{ij}=\partial_{\eta_i}\partial_{x_j}\mathcal U,\quad
 \mathcal Z^\#=(\partial_z\mathcal X)^{-1}.                        \tag{6}
$$
Here a superscript $\#$ denotes evaluation at $(t,\mathcal X,\eta)$.
In particular $W(\partial_\eta\mathcal U)=0$,
$W\mathcal Z=-\mathcal Z\partial_x w$, with
$(\partial_x w)^i{}_j=\partial_jw^i$. Positive rescaling of the
label fixes $\mathcal X$ and rescales momentum and phase linearly.
Any smooth solution on this branch with the prescribed data agrees
along the same Hamilton rays by differentiation of its eikonal
equation and uniqueness of the characteristic ODE.

Now $V=H_vd\mathcal U$, $S=(\mathbf D^v)^2\mathcal U$,
$\mathcal C=(\ell+v)(V)$. Differentiating the null equation gives
$S(V,\cdot)=0$. Metric compatibility gives
$$
 \begin{aligned}
 S_{i\beta}^\#&=(\mathbf g_v)_{\beta\rho}^\#
              (B_{z_a})^\rho\mathcal Z^\#_{ai},\qquad
 S_{0\beta}=-w^i S_{i\beta},\\
 \partial_\alpha(d\mathcal U)_\beta&=S_{\alpha\beta}+\mathcal C J^A_{\alpha\beta},
 \qquad \partial_\alpha V=H_v S_{\alpha\cdot}
                                   -U_v J^A_{\alpha V}.
 \end{aligned}                                                     \tag{7}
$$
In particular $S_{ij}(t_*)=-\mathcal C J^A_{ij}(t_*)$, including
the connection even though the initial phase is linear in space.

The full signed Riccati equation follows also by commuting on
$d\mathcal U$. The commutator contributes
$-V^\rho V^\sigma\mathbf R^v_{\sigma\beta\rho\alpha}
=-\mathbf R^v_{\alpha V\beta V}$ and differentiating
$V^\rho S_{\rho\beta}=0$ supplies the quadratic term. Thus
$$
 \begin{aligned}
 \mathbf D^v_V S&=-S H_v S-\mathbf R^v_{\cdot V\cdot V},\\
 V^0 W S_{\alpha\beta}
 &=-(S H_v S)_{\alpha\beta}-\mathbf R^v_{\alpha V\beta V}
          +J^A_{\alpha V} S_{\beta U_v}
          +J^A_{\beta V} S_{\alpha U_v}.
 \end{aligned}                                                     \tag{8}
$$
Here $W$ acts on coordinate components in the second row.
Equations (5)–(7) bound the $\mathscr D$ derivatives of
$S^\#,(\mathcal Z-I_3)^\#,(\partial_{t,x} W)^\#$ by
$C_l K,C_l\Delta,C_l R$. For the inverse matrix use
$\mathcal Z^\#-I_3=-\mathcal Z^\#(\partial_z\mathcal X-I_3)$
and differentiate the inverse identity.

For a scalar component $f$ the pullbacks of scaled derivatives are
$$
 \begin{aligned}
 (M^{-1}\partial_{x_j}f)^\#&=\mathcal Z^\#_{ij} M^{-1}\partial_{z_i} f^\#,\\
 (P_M^{-1}\partial_{\eta_a}f)^\#
 &=P_M^{-1}\partial_{\eta_a}f^\#
   -\frac M{P_M}\mathcal Z^\#_{ij}\partial_{\eta_a}\mathcal X^j
                          M^{-1}\partial_{z_i} f^\# .
 \end{aligned}
$$
All coefficients have bounded $\mathscr D$ derivatives by (5) and
$Md/P_M\le1$. Iteration and surjectivity prove, for the supremum
through total order $l$ in $M^{-1}\partial_x,P_M^{-1}\partial_\eta$,
$$
 [S]_l\lesssim_l K,\qquad
 [\mathcal Z-I_3]_l\lesssim_l\Delta,\qquad
 [\partial_{t,x} W]_l\lesssim_l R.                               \tag{9}
$$
This proves (L20.2) through both faces with a strict inverse margin.

## Labels, normalizations and measures

Write $Y_{\rm fl}=(-|\eta|,\eta)$, $V_{\rm fl}=(|\eta|,\eta)$,
$W_{\rm fl}=V_{\rm fl}/|\eta|$. Equations (3) and (6) give
$$
 (d\mathcal U)_{\rm sp}=\mathcal Z^T\eta,\qquad
 \partial_{\eta_i}(d\mathcal U)_0=-(\mathcal Z w)_i,\qquad
 \partial_{\eta_i}(d\mathcal U)_j=\mathcal Z_{ij}.
$$
The first identity uses homogeneity. Hence for $m'=0,1$,
$$
 \left[\partial_\eta^{m'}\big(
 d\mathcal U-Y_{\rm fl},V-V_{\rm fl}, W-W_{\rm fl},
 \mathcal C-\ell(V_{\rm fl})\big)\right]_l\lesssim_l E+\Delta . \tag{10}
$$
Use the identities first on the spatial row, then on smooth
functions of $v$ and this row. In particular
$[\partial_\eta^{m'}\mathcal C]_l\lesssim_l |p|+E$ even on a tilt.
Each further ordinary label derivative costs at most $P_M$.
On the sphere the $j$th angular derivatives for $j\ge1$ in (10)
before applying $\partial_\eta^{m'}$ cost
$O_j(P_M^{j-1}(E+\Delta))$ for the differences. This follows by
expanding rotations in ordinary derivatives with bounded coefficients.
For $\mathcal Z-I_3$ use $O_j(P_M^j\Delta)$. The radial derivative
$\eta\cdot\partial_\eta$ multiplies homogeneous fields by their degree.

For $u=\mathcal U|_{\mathbb S^2}$, $L'_v=V$ is affine with
$dt/ds_{\rm aff}=V^0$. On a section $u=\text{constant}$,
$$
 \begin{aligned}
 b_v^{-1}&=-T_v u=\rho_v,\quad N_v=(0,g_v^{-1}\zeta/\rho_v),\quad
 L_v=b_vL'_v=T_v+N_v,\quad W=n_v L_v,\quad V^0=(n_v b_v)^{-1},\\
 dV_{\mathbf g_v}
 &=\varrho_v\,dt\,dx=n_v\,dt\,d\mu_{g_v}
      =n_v b_v\,dt\,du\,d\mu_{\gamma_v}.
 \end{aligned}                                                     \tag{11}
$$
Here $d\mu_{g_v}=\sqrt{\det g_v}\,dx$ and $\gamma_v$ is the
two-dimensional section metric. The last equality uses spatial
coarea. The null norm measure is $dt\,d\mu_{\gamma_v}$, and
normalized $L_v$ flux carries $n_v\,dt\,d\mu_{\gamma_v}$ up to
orientation. The exact spacetime density is $\varrho_q$.
The lapses, $N_v,L_v$ have errors $O_l(E+\Delta)$ from their
flat values $1,1,(0,\omega),(1,\omega)$ through the same derivatives
as (10). Their first spacetime derivatives cost $C_l R$ in $[\,]_l$
by (7) and (9).

As a sign check, $S(V,\cdot)=0$ reduces $S H_v S$ to the sum over
the two orthonormal section directions. Writing
$\chi_{AB}=\mathbf g_v(\mathbf D^v_{e_A}L_v,e_B)=b_v S_{AB}$,
the trace of (8) gives
$$
 L_v(\operatorname{tr}\chi)+\tfrac12(\operatorname{tr}\chi)^2
 = L_v(\log b_v)\operatorname{tr}\chi
          -|\widehat\chi|^2-\mathbf{Ric}_v(L_v,L_v).
$$
In fact the full trace of $S$ is $b_v^{-1}\operatorname{tr}\chi$.
The Ricci term is also
$\Theta_v(L_v,L_v)\operatorname{tr}_{\gamma_v}\Theta_v
-\sum_A\Theta_v(L_v,e_A)^2$ by (2).

## The next derivatives

The vertical projection identity $1-(\ell+v)(U_v)=a_v^2$
and (7) give, for ordinary coordinate derivatives,
$$
 \begin{aligned}
 \partial_\alpha\mathcal C&=S_{\alpha U_v}+a_v^2 J^A_{\alpha V},\\
 [d\mathcal C]_l&\lesssim_l R,\qquad
 [\partial_\eta d\mathcal C]_l\lesssim_l P_M K+\Lambda,\\
 [\partial_{\alpha\beta}\mathcal C
    -{\bf1}_{\alpha=\beta=0}a_v^2 V^0\partial_t^3 A]_l
 &\lesssim_l M R .
 \end{aligned}                                                     \tag{12}
$$
Only $S,V$ in the first row depend on the label. Applying (10)
to $V$ avoids $P_M\Lambda/M$ which includes $d\Lambda(t)$.
That last quantity can grow even for positive scalar budgets
with $d=1$ and one pulse $\Lambda=c\sqrt M$ of width $M^{-1}$,
$c$ small. This numerical test alone makes no assertion about
realization by a graph. For the last row of (12), use
$[\partial_x S]_l\lesssim_l MK$ from (9) at order $l+1$ and
$[\partial_t S]_l\lesssim_l MK+C_l R^2$ by (8).
Differentiating a coefficient or $V$ costs $O_l(R)$ and
$R^2\lesssim MR$ by (1). Every third derivative of $A$ left
after the indicated subtraction has a spatial index. In the
geometric calculation through (11), scaled spatial derivatives
of $J^A$ suffice even for the full time row of $S$.

**Exact test.** At $\ell_0=0$ the [source module](../tex/source.tex),
eq:src-mixed, gives $[\partial_t^3 A]_l\lesssim_l M\Lambda$
by output Bernstein. For each admissible $\ell_0\ne0$ use the
same module's eq:src-test and eq:src-obstruction with high
frequency $L\ge8M$ and amplitude $\alpha=e M^{3/2}L^{-1-\gamma}$
for fixed small $e$. The exact solution on both sides of zero
has $E\lesssim e$, $F(0)=0$ and
$\partial_t F(0)=f=\alpha\psi(Mx)\cos(Lx_1)$.
Choose $I$ about zero sufficiently short that zero is a good
anchor, $D$ is small and $M\mathcal J\le\Lambda(0)\simeq M\alpha$,
using continuity. At zero $v=0$, $J^A$ has only the $00$ entry
$\mathsf S_k(\ell_{\rm sp}\cdot\partial_x(f^2))=O(M\alpha^2)$.
Thus curvature vanishes on the slice, $S=0$ there by (7) at
launch and $\partial_t S=0$ by (8). From (12),
$$
 \partial_t^2\mathcal C(0,0,\omega)
  =2Q_p^{-1}\ell_0\alpha^2 L^2+O(M^2\alpha^2).
$$
Indeed $V=(1,\omega)$ at launch, $\partial_t^3 A(0,0)$ is
the value in eq:src-obstruction and the spatial derivative of
$J^A_{00}$ costs $O(M^2\alpha^2)$. Derivatives of $a_v^2,V$
cost $O(M\alpha^2)$ by (7). The ratio to $MR(0)$ grows at least
as $c_p e L^{1-\gamma}/\sqrt M$ for fixed $M$ and $L\to\infty$.
Hence a pure $MR$ bound for this component fails. On this slice
the height tail vanishes, so this test alone gives no wave error
lower bound.

**Pointwise consequence for the correction.** On the sphere write
$c=\mathcal C|_{\mathbb S^2}$, $h=h_{\rm tail}$, $\widetilde u=u+hc$.
Equations (1), (10), (12) give
$\|d(hc)\|_{L^\infty_x C^1_\omega}\lesssim\Lambda/M$
by (L20.1). The ambient null vector $\mathcal E_v V$ pairs with
$\mathcal E_q$ to give $du+c\,dh$, and with $\nu_q$ to give
$-a_q Vh$. Removing the spacelike normal projection and then
adding $h\,dc$ yields
$$
 \begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
 &=-a_q^2(Vh)^2+2h H_q(du+c\,dh,dc)+h^2 H_q(dc,dc),\\
 \square_{\mathbf g_q}\widetilde u
 &=H_q^{\alpha\beta}\big(S_{\alpha\beta}
                 +2\partial_\alpha c\,\partial_\beta h
                 +h\partial_{\alpha\beta}c\big).
 \end{aligned}                                                     \tag{13}
$$
The second identity uses $\partial^2u=S+cJ^A$ and the exact
harmonic graph equation $H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$.
Using also the third-time bound in (L20.1), the absolute costs
in order are
$C\Lambda R/M^2$ and
$C(K+\Lambda R/M+E^2M^{-2\delta}\Lambda)$.
The last term retains $|h|\lesssim\Lambda/M^2$.
The integrated $L^1_I L^\infty_{x,\omega}$ costs are therefore
$C\mathcal J/M$ and $C(\Delta+\mathcal J)$ respectively.
The same bounds hold for products of coarse seminorms $[\,]_l$
in the expansions, using only ordinary suprema on $q,h,dh$.

## Signs, launch and interval costs

Write $\Psi_\epsilon=\epsilon\mathcal U(t,x,\epsilon\xi)
=\epsilon|\xi|u(t,x,\epsilon\xi/|\xi|)$ for $\epsilon=\pm1$,
$C_\epsilon=\epsilon\mathcal C(t,x,\epsilon\xi)$ and
$\Phi_\epsilon=\Psi_\epsilon+h C_\epsilon$.
The metric dual of $d\Psi_\epsilon$ has direction $\epsilon V$
at the corresponding unit label. Both signs give future $W$ on
division by the time component. At the coarse anchor
$$
 \Psi_\epsilon=x\cdot\xi,\qquad
 \partial_t\Psi_\epsilon=\beta_v\cdot\xi
                        -\epsilon n_v|\xi|_{g_v^{-1}}.          \tag{14}
$$
On $|\xi|\simeq\lambda$, the mixed matrix
$\partial_\xi\partial_x\Psi_\epsilon$ is $\mathcal Z$ at
$\epsilon\xi/\lambda$ and differs from $I_3$ by $O_l(\Delta)$
in the scales $M^{-1}\partial_x,(\lambda/P_M)\partial_\xi$.
The two signs cancel. For the corrected matrix the pointwise
error is $O(E+\Delta)$ by the first label bound for $d(hc)$.
No higher scaled spatial derivative of $h$ is inferred.

For an affine graph $q=0$, $n_v=b_v=1$ in the normalized
coordinates, $\Psi_\epsilon=\Phi_\epsilon=x\cdot\xi-
\epsilon(t-t_*)|\xi|$, $\mathcal C=\ell(V_{\rm fl})$ and
$S=\mathbf R^v=0$. In physical coordinates the shift can be
nonzero. For the parallel profile $F=f(z')$ with
$z'=x\cdot\omega_0-t$, the coarse height is $A=f_c(z')$.
With $V_0=m^{-1}dz'$ one has
$\mathbf g_v(V_0,\cdot)=(1+\ell(V_0)f_c')dz'$.
Thus $u=z'+t_*$ in that direction, and $V=V_0/(1+\ell(V_0)f_c')$.
The same identity on the exact graph makes both defects of
the corrected profile zero. This is a sign check with infinite
transverse volume.

For clarity, an elementary launch operator follows only at the
coarse anchor here. Take an annular band $B_\lambda$ with fixed
scaled radii, smooth annular $\vartheta(\xi/\lambda)=1$ there and
time-independent amplitude $\vartheta(\xi/\lambda)/(i|\xi|)$,
with unitary Fourier normalization. Use the two phases
$\Psi_\epsilon$ on inputs supported in $B_\lambda$ and output
rows $(i|D_x|\psi,\partial_t\psi)$. At $t_*$ the Fourier matrix is
$\left(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\right)$ plus
an operator of $L^2$ norm $O(E)$, after Fourier transforming the
output. Indeed the perturbed second-row symbols in (14) divided
by $|\xi|$ differ from their flat values by $O_l(E)$ in every
scaled frequency derivative. Cut off smoothly on a fixed enlarged
scaled annulus and periodize on a larger cube. Four integrations
by parts give coefficient suprema $O(E\langle m\rangle^{-4})$
for $m\in\mathbb Z^3$. Each exponential acts by a translation
before bounded multiplication. Absolute summation proves the claim
for all spatial outputs. Orthogonal projection onto the same band
and a Neumann series give bounded inverse on that band, with
$O(E)$ leakage per unit datum to all other frequencies together.
This applies at (14). Even there $\Phi_\epsilon$ has the extra
height term and $\lambda\|h\|_\infty$ need not be small by (1).

Restricting one anchored family to a subinterval preserves its
original constants. In particular $D$ cannot generally be replaced
in (9) by that of the subinterval. For example at $p=0$ take
small $F(0)=0$, $\partial_tF(0)=f$ Schwartz of Fourier support
inside the unit ball with $\partial_x(f^2)\ne0$ somewhere.
The frame module, eq:frame-series, realizes this on both sides
of zero. At $M=1$ choose a short $I$ about zero with good anchor
zero by continuity. Then $w(0)=\sqrt{1-f^2}\,\omega$,
$\partial_t\mathcal Z(0)=-\partial_xw(0)$ is nonzero somewhere
and $\mathcal Z-I_3$ is nonzero at a fixed nearby time.
Shrinking a restriction around that time sends its own $D$ to
zero. Reanchoring constructs a different phase.

For comparison with the later packet scales take $M\le\lambda=2^j$,
$MP_M\le C_0\lambda$, $(\lambda/M)\mathcal J\le\eta_0$ also.
The aperture $\min(1,(\lambda d)^{-1/2})$ gives transverse
radius $\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$.
For a fixed $M<C_0\lambda$ a sufficient number of pieces on $J$
is bounded by
$$
 1+D(J)/\eta_0+\frac{M^2|J|}{C_0\lambda-M}
                 +\frac{\lambda\mathcal J(J)}{M\eta_0}.
$$
Take the union of the three greedy partitions at the thresholds.
For the first, $\sum_i D(I_i)\le D(J)$ by Cauchy–Schwarz, the
other two costs are additive. The argument permits arbitrary
concentrations. For $M\simeq\lambda^{2/3}$ and bounded
$\mathcal J(J)$ this is $O(\lambda^{1/3})$ at high frequency.
An $L^2_t$ sum of equal per-piece bounds could thus cost
$O(\lambda^{1/6})$. No projected inverse is iterated. Count alone
controls neither transition errors nor products of inverses.

**First open operator test in this derivation.** For a smooth
amplitude $\sigma$ supported on $|\xi|\simeq\lambda$, with
$|\sigma|_{15}$ the supremum through order 15 in
$M^{-1}\partial_x,M\partial_\xi$, one still needs, for each sign,
$$
 \left\|(2\pi)^{-3/2}\int e^{i\Phi_\epsilon(t,x,\xi)}
      \sigma(t,x,\xi)f(\xi)\,d\xi\right\|_{L^2_x}
 \stackrel{?}{\lesssim} |\sigma|_{15}\|f\|_{L^2_\xi}.           \tag{15}
$$
At the stated time-independent scalar amplitude the integrand
of the wave error has multiplier
$-H_q(d\Phi_\epsilon,d\Phi_\epsilon)+i\square_{\mathbf g_q}\Phi_\epsilon$,
with factors $|\xi|^2,\epsilon|\xi|$ on the rows of (13).
For variable amplitude add $2iH_q(d\sigma,d\Phi_\epsilon)
+\square_{\mathbf g_q}\sigma$ to $\sigma$ times that multiplier.
The coefficient bounds precede the frequency integral. The
corrected projected launch at an arbitrary time, dispersion, transfer
and mass improvement require further arguments.

## Inputs and checks

The primary calculation uses (4) before (6). Equation (8) and
the limit tests provide self-checks. Independent review is left
to the separate referee. No paper assertion is used.

| Local file | Locator and role | SHA-256 prefix |
|---|---|---|
| [Card](L20.md) | (L20.1) stipulated, (L20.2) tested | CA1FBC96FBFC |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, frames | F19C3033D2F3 |
| [Parent conventions](../../notes/notation.md) | Optical functions and flux | CC6E497A2751 |
| [Frame](../tex/frame.tex) | eq:frame-chart, eq:frame-metric, eq:frame-vertical, eq:frame-symbols, eq:frame-slope, eq:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-mixed, eq:src-test, eq:src-obstruction for (12) | 002E316EA05A |
| [Old card](L3.md) | A–C, questions only | 58AE306DDD2A |
| [Old rays](L3-02-rays.md) | (R3)–(R16), comparison only | FE54294C0B8B |
| [Old synthesis](L3-04-result.md) | (4)–(12), operator question, comparison only | 47582C77F0D3 |
| [Optical notes](../../notes/optics.md) | Sections 3–4, sign and scale questions | BCDFC94BB001 |
| [Scale script](../../tools/scales.py) | powers at $s=8/3$, $\alpha=1/3$, $\beta=2/3$, arithmetic only | 3C2D7010F297 |
