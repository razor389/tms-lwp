# L46 · The optical family on the physical slices

26 December 2026 · Independent derivation for [L46](L46.md)

**Result.** On the hypotheses of the card, assuming its cutoff estimates,
all three proposed bounds hold, with a single smallness threshold for
every fixed derivative order. The Hessian bound uses the full curvature
of the smoothed graph. A third time derivative of its height enters the
second derivative of the phase correction. The conclusion about the
wave error below concerns the integrand of the oscillatory representation.

**Inputs.** I used [article edition 04, 26 December 2026](../review/2026-12-26-publication-04-final/main.tex)
with the shared [KRS notation](../../tex/krs.sty) of 21 December.
Locators within that edition are §1, §2 and §4 as follows.

* [theorem.tex](../review/2026-12-26-publication-04-final/sections/theorem.tex)
  line 32 defines the blocks. [introduction.tex](../review/2026-12-26-publication-04-final/sections/introduction.tex)
  lines 106–162 specify the intended phase, budget and wave normalization.
  The estimates in that outline are targets.
* [geometry.tex](../review/2026-12-26-publication-04-final/sections/geometry.tex)
  lines 26–78 give the physical and normalized slices, lines 81–137
  give the vertical projection, connection, exact equation and curvature
  convention, and lines 159–234 give the smooth class and slope sizes.
* [sources.tex](../review/2026-12-26-publication-04-final/sections/sources.tex)
  lines 42–48 and 73–78 give the second inequality of
  `eq:acceleration-bounds` and `eq:cutoff-sums`.

No later results or external estimates enter. The checks below use
the Hamiltonian variation, curvature trace and explicit graph models.
Fresh review of the integrated article is separate.

## 1. Slab and estimates

Use the chart $(t,x)=C_p(\tau,z)$ with $|p|\le A_1$, $Q_p\ge q_1>0$.
It preserves every physical time slice. Take the smooth exact graph
on $J$, $0<|J|\le1$, of §2 with $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E=\sup_J\|q(t)\|_{H^{1+\gamma}}$ small.
All constants are uniform in this range, cutoff index, slab, plane
and higher norms, with dependence on $A_1,q_1$ and cutoff profile
understood. Put
$$
 M=2^k,\quad k\ge0,\qquad A=\mathsf S_kF,\quad v=dA,\quad h=F-A,
 \qquad A_{\alpha\beta}=\partial_\alpha\partial_\beta A .
$$
This includes the ball and leaves any additive constant in $A$.
Use $\Lambda=\Lambda_k$ of §2. On $I\subseteq J$ closed put
$$
 d=|I|>0,\quad \mathcal J=M^{-1}\int_I\Lambda^2\,dt,\quad
 D=(Md\mathcal J)^{1/2},\quad P_M=1+Md .
$$
Assume $D$ small. By continuity choose **one** $t_*\in\operatorname{int} I$
with $d\Lambda_*^2\le2M\mathcal J$, where $\Lambda_*=\Lambda(t_*)$.
With $K=\Lambda_*+M\mathcal J$ and $R=\Lambda+K$ one has
$$
 \begin{aligned}
 \int_I\Lambda\,dt&\le D,& dK&\le\sqrt2D+D^2,&
 dK^2&\le(4+2D^2)M\mathcal J,\\
 \int_I R\,dt&\lesssim D,&
 \int_I R^2\,dt&\lesssim M\mathcal J,&
 \int_I\Lambda R\,dt&\lesssim M\mathcal J,\\
 \sup_I R/M&\lesssim M^{-\delta}E,&
 P_M K/M&\lesssim M^{-\delta}E+D .
 \end{aligned} \tag{1}
$$
Indeed use Cauchy–Schwarz, $M\mathcal J\le D\sup_I\Lambda$
and $\Lambda\lesssim M^{1-\delta}E$. For $\mathcal J=0$,
$\Lambda\equiv0$ forces every block of $q$ to vanish, including the
ball. Thus $F$ is constant on $I$, $h=0$, and any interior anchor works.

For $\eta$ in $1/2\le|\eta|\le2$ let
$$
 [f]_l(t)=\sum_{|a|+|b'|\le l}
 M^{-|a|}P_M^{-|b'|}\sup_{x,\eta}
 |\partial_x^a\partial_\eta^{b'} f(t,x,\eta)|.
$$
Write $[f]_{l,\eta}$ when $a=0$ only. Norms use positive coordinate
lengths. Write $\partial$ for any spacetime derivative.
By the assumed cutoff bounds, spatial Bernstein on $v$ and its time
derivatives, and §4,
$$
 \begin{aligned}
 [v]_l&\lesssim_l E,& [\partial v]_l&\lesssim_l\Lambda,&
 [\partial_x\partial v]_l&\lesssim_l M\Lambda,\\
 [\partial_t^3 A]_l&\lesssim_l M(\Lambda+E^6),&
 M\|dh\|_\infty+M^2\|h\|_\infty&\lesssim\Lambda .
 \end{aligned} \tag{2}
$$
In particular $Q(P(v))\ge3Q_p/4$. For
$\delta_p=(|p|+E)E$, the deviations of $\mathbf g_v,H_v,n_v$,
the shift $\beta_v$ and $\varrho_v$ from their values at $v=0$
are $O_l(\delta_p)$ in $[\,]_l$ by the smooth coefficient formulas
of §2. The first derivatives are $O_l(\Lambda)$.

## 2. Both time directions and the global inverse

Set $g_v=\mathbf g_v|_{\Sigma_t}$,
$n_v=(-H_v^{00})^{-1/2}$, $\beta_v^i=n_v^2 H_v^{0i}$ and
$T_v=n_v^{-1}(\partial_t-\beta_v)$. For $\xi\ne0$ use
$$
 r_v(\xi)=\sqrt{g_v^{-1}(\xi,\xi)},\qquad
 \mathfrak h(t,x,\xi)=n_v r_v(\xi)-\beta_v\cdot\xi.
$$
In fact $H_v(\sigma\,dt+\xi,\sigma\,dt+\xi)=
r_v(\xi)^2-n_v^{-2}(\sigma-\beta_v\cdot\xi)^2$.
The choice $\sigma=-\mathfrak h$ gives $T_v(\mathcal U)=-r_v$.
With $V=H_vd\mathcal U$ the corresponding vector satisfies
$$
 V^0=r_v/n_v>0,\qquad W=V/V^0=\partial_t+w^i\partial_i,\qquad
 w=\mathfrak h_\xi=n_v g_v^{-1}\xi/r_v-\beta_v .
 \tag{3}
$$

For each initial position $y\in\mathbb R^3$ solve
$$
 \dot X=\mathfrak h_\xi(t,X,\Xi),\qquad
 \dot\Xi=-\mathfrak h_x(t,X,\Xi),\qquad
 (X,\Xi)(t_*)=(y,\eta).
$$
Here $X$ denotes the spatial ray in the normalized chart.
The bounds $|\dot X|\lesssim1$ and $|\dot\Xi|\lesssim\Lambda|\Xi|$
give existence on $I$ in both directions, with
$e^{-CD}\le|\Xi|/|\eta|\le e^{CD}$ and
$|\Xi-\eta|\lesssim D|\eta|$. The position is homogeneous of degree
zero and the momentum of degree one under positive rescaling of $\eta$.
For a fixed smooth graph and cutoff all derivatives of the vector
field are bounded uniformly in position on this enlarged momentum
annulus. The variational ODE therefore bounds $\partial_y X$ and
its time derivative uniformly on $I$ for this graph, without requiring
a cutoff independent bound at this step.

Work first on the connected time region from $t_*$ where
$\sup_{y,\eta}|\partial_y X-I_3|<1/2$ in matrix operator norm.
It contains a neighborhood by the preceding uniform time continuity.
For every $x$ the map $y\mapsto x-(X(t,y,\eta)-y)$ is a contraction
on all of $\mathbb R^3$. Its fixed point $Y(t,x,\eta)$ is the smooth
inverse. For every variation of the initial parameters,
$$
 \frac{d}{dt}(\Xi\cdot\delta X)
 =-\mathfrak h_x\cdot\delta X+
 \Xi\cdot(\mathfrak h_{\xi x}\delta X+\mathfrak h_{\xi\xi}\delta\Xi)=0
$$
by degree one homogeneity. Thus $\Xi\cdot\delta X=\eta\cdot\delta y$.
Defining $\mathcal U=Y\cdot\eta$ gives
$$
 \partial_x\mathcal U=\Xi(t,Y,\eta),\qquad
 \partial_\eta\mathcal U=Y,\qquad
 \partial_t\mathcal U=-\Xi\cdot\dot X=-\mathfrak h(t,x,\partial_x\mathcal U).
 \tag{4}
$$
In particular $\mathcal U(t_*)=x\cdot\eta$.
For $\mathcal Z_{ai}=\partial_{\eta_a}\partial_i\mathcal U$
we have $\mathcal Z=\partial_xY$, $WY=0$ and
$$
 W\mathcal Z=-\mathcal Z\,\partial_x w,\qquad
 \mathcal Z_* = I_3,\qquad
 (\partial_x w)^i{}_j=\partial_j w^i . \tag{5}
$$

## 3. Signed Hessian evolution and continuation

Use $S=(\mathbf D^v)^2\mathcal U$ and $c=(\ell+v)(V)=d\mathcal U(U_v)$.
By §2, $\mathbf\Gamma^\rho_{v,\alpha\beta}=U_v^\rho A_{\alpha\beta}$,
$\Theta_{v,\alpha\beta}=a_v A_{\alpha\beta}$. Thus
$$
 \partial_{\alpha\beta}\mathcal U=S_{\alpha\beta}+c A_{\alpha\beta},
 \qquad
 \partial_\alpha V^\rho=H_v^{\rho\beta}S_{\alpha\beta}
                           -U_v^\rho A_{\alpha\beta}V^\beta . \tag{6}
$$
The eikonal gives $S(V,\cdot)=0$ and $\mathbf D^v_V V=0$.
At the anchor $S_{ij}=-c A_{ij}$, $S_{0j}=-w^i S_{ij}$,
$S_{00}=w^iw^j S_{ij}$. In particular $[S(t_*)]_l\lesssim_l\Lambda_*$
even with all label derivatives there unscaled.

Commuting $\mathbf D^v_\mu,\mathbf D^v_\alpha$ on the covector
$\partial_\beta\mathcal U$ contributes
$-V^\mu V^\nu\mathbf R^v_{\nu\beta\mu\alpha}$ after contraction.
Differentiating $V^\mu S_{\mu\beta}=0$ gives the quadratic term.
With the slot order of §2 this yields
$$
 (\mathbf D^v_V S)_{\alpha\beta}
 =-(S H_v S)_{\alpha\beta}-\mathbf R^v_{\alpha V\beta V},
 \qquad
 \mathbf R^v_{\alpha V\beta V}
 =\Theta_{v,\alpha\beta}\Theta_v(V,V)
       -\Theta_v(\partial_\alpha,V)\Theta_v(\partial_\beta,V).
 \tag{7}
$$
The last formula follows by the tangential commutation in §2 for
the immersion with height $\ell\cdot(t,x)+A$. That commutation uses
only the immersion and its normal. Writing
$G_v=H_v^{\alpha\beta} A_{\alpha\beta}$ gives
$$
 \begin{aligned}
 V(\operatorname{tr}_{H_v}S)
 &=-\operatorname{tr}(H_v S H_v S)-\mathbf{Ric}_v(V,V),\\
 \mathbf{Ric}_v(V,V)
 &=a_v^2\big(G_v A_{VV}-H_v(A_{V\cdot},A_{V\cdot})\big)\\
 &=\Theta_v(V,V)\operatorname{tr}_{\gamma_v}\Theta_v
                -\sum_{A'=1}^2 \Theta_v(V,e_{A'})^2 .
 \end{aligned} \tag{8}
$$
Here $A_{VV}=A_{\alpha\beta}V^\alpha V^\beta$ and $e_{A'}$
is an orthonormal section frame. The last identity follows by tracing
(7)'s curvature in a null frame, since the mixed null slots vanish
by antisymmetry. The mean curvature $a_vG_v$ remains in the graph
formula. The Hessian trace square in (8) is $\sum_{A',B'}S_{A'B'}^2$
by $S(V,\cdot)=0$. The contraction of $A_{V\cdot}$ is signed.

In components the transport law is
$$
 WS_{\alpha\beta}
 =W^\mu\mathbf\Gamma^\rho_{v,\mu\alpha}S_{\rho\beta}
 +W^\mu\mathbf\Gamma^\rho_{v,\mu\beta}S_{\alpha\rho}
 -(V^0)^{-1}\big((S H_v S)_{\alpha\beta}
                         +\mathbf R^v_{\alpha V\beta V}\big). \tag{9}
$$
Its magnitude is bounded by $C(\Lambda|S|+|S|^2+\Lambda^2)$.
For $K>0$ and a bootstrap $\sup|S|\le B_0 K$ up to a time on
either side, integration gives
$\sup|S|\le C K+C B_0 K(D+B_0 dK)$.
First fix $B_0>4C$, then shrink the threshold on $D$ by (1)
to improve strictly to $B_0 K/2$. The zero case is flat.
The bounds and continuity needed for this argument on the inverse
region follow by differentiating the smooth Hamiltonian flow and
its inverse with the uniform inverse Jacobian bound $2$.
By (6), $|\partial W|\lesssim R$ and the integral of
$\|\partial_x w\|_\infty$ on the available portion costs $O(D)$.
Differentiating $\dot X=w(t,X,\eta)$ gives
$$
 \sup_{y,\eta}|\partial_y X-I_3|\le e^{CD}-1<1/4 .
$$
The uniform continuity from the original Hamiltonian ODE rules out
an interior stopping time on either side. Thus (3)–(9) hold on all
of $I$, including the faces with inward derivatives, and
$[\mathcal Z-I_3]_0\lesssim D$. All inverse Jacobians are uniformly
bounded. Reversing the integration direction has kept the same
future vector $V$.

## 4. Scaled derivatives and one free label derivative

For every integer $l\ge0$ we obtain
$$
 [S]_l\lesssim_l K,\qquad [\mathcal Z-I_3]_l\lesssim_l D,\qquad
 [\partial V]_l+[\partial W]_l\lesssim_l R . \tag{10}
$$
Suppose these hold through $l-1$, $l\ge1$. For a derivative of
$V$ containing a spatial derivative, (6) costs $O_l(R/M)$ after
scaling that derivative. For the pure label derivatives use
$$
 \partial_{\eta_a}d\mathcal U
    =(-(\mathcal Z w)_a,\mathcal Z_{a\cdot}),\qquad
 \partial_{\eta_a}V=H_v\partial_{\eta_a}d\mathcal U. \tag{11}
$$
These formulas give $[V]_l+[W]_l\lesssim_l1$ and
$[\partial_\eta w]_{l-1}\lesssim_l1$, since $V^0$ is bounded
away from zero. At order zero these sizes without derivatives follow
from (3)–(4).

For a product $Z^m$ of $m\le l$ scaled spatial or label derivatives,
each term from commuting through $W$ is a constant times
$(Z^a w)\partial_x Z^{m-a}f$ with $a\ge1$.
If the first factor contains a spatial derivative,
$M|Z^a w|\lesssim_l R$. Otherwise (11) gives
$M|Z^a w|\lesssim_l M/P_M$. Thus the commutators cost
$$
 C_l(R+M/P_M)[f]_l,\qquad
 \int_I M/P_M\,dt\le1 . \tag{12}
$$
This is the reason to retain one unscaled label derivative.
In (9) differentiated coefficients involving $V,W,H_v$ are bounded
at order $l$. The scaled connection costs $O_l(\Lambda)$ and the
curvature with the two vector insertions costs $O_l(\Lambda^2)$.
All products of lower Hessian derivatives cost $O_l(K^2)$.
Along either time direction the resulting integral inequality is
$$
 [S]_l(t)\le C_l\Lambda_*+
 C_l\int_{[t_*,t]_{\rm ord}}\!
  \big((R+M/P_M)[S]_l+\Lambda^2+R K\big)\,dt' ,
$$
where the integral uses ordered endpoints. By (1) and Gronwall
this costs $C_l K$. Equation (6) now gives the order $l$ bound for
$\partial V,\partial W$. In (5) commute on $f=\mathcal Z-I_3$,
so (12) multiplies the deviation, and the inhomogeneous term
$-\partial_x w$ costs $O_l(R)$. Zero initial deviation and (1)
give $[f]_l\lesssim_l D$. This closes the induction without a
smallness threshold depending on $l$.

For the flat phase $\mathcal U_0=x\cdot\eta-(t-t_*)|\eta|$ one gets
$$
 [d(\mathcal U-\mathcal U_0)]_l+
 [\partial_\eta d(\mathcal U-\mathcal U_0)]_l+
 [w-\widehat\eta]_l+[\partial_\eta(w-\widehat\eta)]_l
 \lesssim_l\delta_p+D . \tag{13}
$$
Indeed $\partial_x\mathcal U=\mathcal Z^T\eta$ by homogeneity,
then use (3), (4) and (11). Also
$W\partial_\eta Y=-\mathcal Z\,\partial_\eta w$. Subtracting the flat
expression and using (12) gives
$[\partial_\eta^2(\mathcal U-\mathcal U_0)]_l
\lesssim_l|t-t_*|(\delta_p+D)$.
The same bound with zero or one label derivative follows by integrating
the time derivative at fixed position in (13).
These estimates restrict to angular charts on $\mathbb S^2$ with
the same scale. The cost for further unscaled label derivatives
in general is a factor $P_M$ per derivative.

## 5. Normalizations and restriction

For a fixed label let $u=\mathcal U$ and use
$$
 L'=V,\quad b_v^{-1}=-T_v(u)=r_v(\partial_x u),\quad
 N_v=g_v^{-1}\partial_xu/r_v,\quad L=b_v L'=T_v+N_v,\quad
 W=n_v L .
$$
The affine generator is $L'$. We have $L(t)=1/n_v$,
$\mathbf D^v_L L=L(\log b_v)L$ and
$\chi_{A'B'}=b_v S_{A'B'}$. In (13)'s norms, including one free
label derivative, $b_v^{-1}-|\eta|$ and $N_v-\widehat\eta$
are $O_l(\delta_p+D)$. Their first spacetime derivatives in $[\,]_l$
cost $O_l(R)$ by (6) and (10). For section area $d\mu_{\gamma_v}$
at $u=s$, coarea gives
$$
 dV_{\mathbf g_v}=\varrho_v\,dt\,dx=n_v\,dt\,d\mu_{g_v}
               =n_v b_v\,dt\,d\mu_{\gamma_v}\,ds.
$$
For a current $J^\alpha$ the upper face of a strip $s_1\le u\le s_2$
carries $+\mathbf g_v(J,L)n_v\,dt\,d\mu_{\gamma_v}$, since
$du(J)=b_v^{-1}\mathbf g_v(J,L)$. The lower face has opposite sign.
Also
$n_v\,dt=n^{\rm phys}_{P(v)}\,d\tau$. The exact graph volume is
$\varrho_q\,dt\,dx$. These null identities use the coarse metric
and exact coarse phase.

Restriction to a subinterval keeps the same phase, $t_*,K,P_M,D$
and initial labeling, even when the anchor lies outside it. For
$I'\subset I$, the restricted square integral is bounded by
$2M\mathcal J_k(I')+2|I'|K^2$ for $R$, and the first integral by
$\sqrt{M|I'|\mathcal J_k(I')}+|I'|K$. If the same anchor is interior
and satisfies the shorter interval condition, the proof applies
again to this phase with the shorter parameters. In general those
parameters require a fresh anchor.

## 6. Height correction and the wave identity

By $1-(\ell+v)(U_v)=a_v^2$ and (6),
$$
 \partial_\alpha c=a_v^2 A_{\alpha V}+S_{\alpha U_v},
 \qquad V(c)=a_v^2 A_{VV}. \tag{14}
$$
Thus $[c]_l+[\partial_\eta c]_l\lesssim_l |p|+E$ and
$$
 \begin{aligned}
 [dc]_l&\lesssim_l R,&
 [\partial_\eta dc]_l&\lesssim_l\Lambda+P_M K,\\
 [\partial_x dc]_l&\lesssim_l M R,&
 [\partial_t^2 c]_l&\lesssim_l M(R+E^6).
 \end{aligned} \tag{15}
$$
For the last inequality (9) gives
$[\partial_t S]_l\lesssim_l M K+R K+\Lambda^2$
using $[\partial_x S]_l\lesssim_l M K$. In differentiating (14)
the exceptional term is $a_v^2 V^0\partial_t^3 A$ in
$\partial_t^2 c$. All other terms cost $O_l(M R)$ by (1), (2)
and (10). With one unscaled label derivative the last two bounds
hold with $R$ replaced by $\Lambda+P_M K$. Indeed in (9) that
derivative costs $O_l(1)$ on $V,W$ and $O_l(P_M K)$ on $S$.
At the anchor $(c,dc)$ have bounds $O_l(|p|+E,\Lambda_*)$
with every label derivative unscaled by the initial Hessian formula.

For a check on the trace, set $f_v=\ell\cdot(t,x)+A$. Then
$(\mathbf D^v)^2 f_v=a_v^2\partial^2 A$ and $c=H_v(df_v,d\mathcal U)$.
Commuting as in (7) gives
$\square_{\mathbf g_v}df=d\square_{\mathbf g_v} f+
\mathbf{Ric}_v(\,\cdot\,,H_vdf)$ for the rough wave on covectors.
The product rule yields
$$
 \square_{\mathbf g_v}c
 =V(a_v^2G_v)+U_v(\operatorname{tr}_{H_v} S)
 +2a_v^2 H_v^{\alpha\mu}H_v^{\beta\nu}A_{\alpha\beta}S_{\mu\nu}
 +2\mathbf{Ric}_v(U_v,V).
$$
In particular $H_v^{\alpha\beta}\partial_{\alpha\beta}c
=\square_{\mathbf g_v}c+G_v U_v(c)$.

Let $\widetilde{\mathcal U}=\mathcal U+hc$. The ambient null vector
$\mathcal E_v V=\mathcal E_q V-(Vh)Z$ restricts by metric duality
to $d\mathcal U+c\,dh$ on the true graph and has normal component
$-a_q Vh$. Its tangent vector is $V-(Vh)U_q$. Consequently
$$
 \begin{aligned}
 d\widetilde{\mathcal U}&=d\mathcal U+c\,dh+h\,dc,\\
 H_q(d\widetilde{\mathcal U},d\widetilde{\mathcal U})
 &=-a_q^2(Vh)^2+2h\big(a_v^2 A_{VV}-(Vh)U_q(c)\big)+h^2H_q(dc,dc),\\
 \partial^2\widetilde{\mathcal U}
 &=S+c\,\partial q+dh\otimes dc+dc\otimes dh+h\partial^2 c,\\
 \square_{\mathbf g_q}\widetilde{\mathcal U}
 &=H_q^{\alpha\beta}S_{\alpha\beta}+2H_q(dh,dc)
                        +hH_q^{\alpha\beta}\partial_{\alpha\beta} c .
 \end{aligned} \tag{16}
$$
The last line uses harmonicity and $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$
only on the exact graph. The corrected dual vector need not be null.
By (1), (2) and (15), label brackets alone give
$$
 \begin{aligned}
 [\partial_\eta\partial_x\widetilde{\mathcal U}-I_3]_{l,\eta}
 &\lesssim_l D+(\Lambda/M)(|p|+E+(\Lambda+P_MK)/M)
 \lesssim_l D+\delta_p,\\
 [H_q(d\widetilde{\mathcal U},d\widetilde{\mathcal U})]_{l,\eta}
 &\lesssim_l \Lambda^2/M^2,\\
 [\square_{\mathbf g_q}\widetilde{\mathcal U}]_{l,\eta}
 &\lesssim_l K+\Lambda R/M+E^6\Lambda/M .
 \end{aligned} \tag{17}
$$
In the defect bound one extra unscaled label derivative is allowed
by (14)–(15) since $(\Lambda+P_M K)/M\lesssim E+D$.
The correction does not supply arbitrary scaled spatial derivatives
on $q,h,dh$. Keep these as exterior factors in (16).

## 7. Interval costs, models and boundary of the result

For the intended annulus $\rho=|\xi|\simeq\lambda=2^j$, $j\ge1$,
$1\le M\le\lambda$, the two costs $U=M^2d/\lambda$ and
$\mathcal V=\lambda\mathcal J/M$ satisfy $D^2=U\mathcal V$.
The angular scale $(1+\lambda d)^{-1/2}$ times $P_M$ is bounded by
$1+\sqrt U$. The radius $\max(\lambda^{-1},\sqrt{d/\lambda})$
times $M$ is at most $\max(1,\sqrt U)$.
For $u=\mathcal U|_{|\eta|=1}$ and $\widetilde u$ defined likewise,
each signed exponential with spacetime independent amplitude satisfies
$$
 \square_{\mathbf g_q}e^{i\epsilon\rho\widetilde u}
 =e^{i\epsilon\rho\widetilde u}
  \big(i\epsilon\rho\,\square_{\mathbf g_q}\widetilde u
         -\rho^2 H_q(d\widetilde u,d\widetilde u)\big).
$$
For a spacetime amplitude $a$ the bracket is multiplied by $a$
and one adds $2i\epsilon\rho H_q(da,d\widetilde u)+\square_{\mathbf g_q}a$.
These extra terms vanish for the radial cutoff of §1.
Thus for the prefactor $\lambda^{-1}$ its error coefficient in
$L^1_I L^\infty_{x,\eta}$ costs
$O(D+\mathcal J+E^6D/M+\mathcal V)=O(D+\mathcal V)$.
The $E^6D/M$ comes from $h\,\partial_t^2 c$. There is no estimate
of $\partial_t^3 A$ by $M\Lambda$ alone here.

For fixed $(M,\lambda)$ cut at successive increments of size $\epsilon_0$
of the additive budget $U+\mathcal V+\mathcal I(q,I)$.
There are at most $1+(U+\mathcal V+\mathcal I(q,I))/\epsilon_0$
pieces and each $D_i\le\epsilon_0/2$. Fresh anchors give
$\sum_i D_i\le D$ by Cauchy–Schwarz,
$\sum_i\mathcal V_i=\mathcal V$ and
$\sum_i d_i K_i^2\lesssim M\mathcal J$ by (1).
These costs cover concentrated or separated contributions equally.
A uniform per-piece data cost would still recur once per piece.
Neither a uniform global data map nor the optimized frequency count
follows by adding scalar phase errors.

**Model checks.** At $q=0$ one gets $\mathcal U_0$,
$V=(|\eta|,\eta)$, $b_v=|\eta|^{-1}$, $\mathcal Z=I_3$,
$S=0$, constant $c=\ell(V)$ and $h=0$ even for a tilted plane.
For a parallel test take $s=x\cdot\omega-t$, $\zeta=ds$,
$L_0=m^{-1}\zeta$, $F=f(s)$ and $A=\alpha(s)$.
This is a local identity test with both slopes parallel. The full
plane wave also preserves this form under spatial smoothing, though
it need not be in the global Sobolev class. For small slopes
$\mathbf g_v L_0=(1+\alpha'\ell(L_0))\zeta$ and similarly at $q$.
Thus the exact trace vanishes, the Gauss tensors vanish and for
$\eta=\omega$ we have
$$
 \mathcal U=s+t_*,\quad V=L_0/(1+\alpha'\ell(L_0)),\quad
 c=\ell(L_0)/(1+\alpha'\ell(L_0)),\quad
 S=-c\,\alpha''\zeta\otimes\zeta,\quad dc=-c^2\alpha''\zeta .
$$
Both errors in (16) vanish since $Vh=0$ and $H_q(\zeta,\zeta)=0$.

For a sign test with nonzero curvature take the local immersion
$p=0$, $A=(a t^2+b_2 x_2^2)/2$, $t_*=0$, $\eta=(1,0,0)$.
This tests identities for a closed smoothed slope without any
realization claim about the cutoff. At the origin $V=\partial_t+\partial_1$,
$S=0$ and $\mathbf{Ric}_v(V,V)=(b_2-a)a+a^2=ab_2$.
On the initial slice $\mathcal U_t=-1$ by (3), independent of $x_2$.
Direct differentiation of $S_{22}=\partial_{22}\mathcal U-b_2 c$
gives $V(S_{22})(0)=-b_2a$ since $V(c)(0)=a$.
This agrees with $-\mathbf R^v_{2V2V}$ in (7).

**Initial data and first open estimate.** Use both signs
$\Phi_\epsilon=\epsilon\rho\widetilde u(t,x,\epsilon\xi/\rho)$,
with amplitude $(2\pi)^{-3/2}\lambda^{-1}\vartheta(\xi/\lambda)$
as in §1. Without $hc$ both anchor phases equal $x\cdot\xi$
and their time derivatives are $\beta_v\cdot\xi-\epsilon n_v r_v(\xi)$.
The two columns for $(\lambda\psi,\partial_t\psi)$ have pointwise
determinant $2i n_v r_v(\xi)/\lambda$ before the common cutoff.
In the flat case on $\vartheta=1$ the inverse is
$f_\pm=\tfrac12(\widehat{\lambda\psi_*}\pm
i\lambda\rho^{-1}\widehat{\partial_t\psi_*})$.
In general the anchor phases include $\epsilon\rho h_* c_*$.
The estimate $\lambda\Lambda_*/M^2\lesssim\sqrt{\mathcal V/U}$
from (1) gives no uniform smallness for this contribution.
Pointwise symbol inversion does not invert this data map.
On pieces with $U+\mathcal V+\mathcal I(q,I)\le\epsilon_0$ small,
even for unit interior amplitude the next operator estimate is
$$
 \left\|(2\pi)^{-3/2}\int_{\mathbb R^3}
   e^{i\Phi_\epsilon(t,x,\xi)}\vartheta(\xi/\lambda)f(\xi)\,d\xi
 \right\|_{L^\infty_I L^2_x}
 \ \stackrel{?}{\lesssim}\ \|f\|_{L^2_\xi}.
$$
Here $d\xi=\rho^2d\rho\,d\omega$ and the spatial output is unrestricted.
The bound, its amplitude versions, Cauchy inversion, leakage to low
and high output, and the superposed $L^1_I L^2_x$ wave error all
remain outside this optical calculation.
