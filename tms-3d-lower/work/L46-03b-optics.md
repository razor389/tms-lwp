# L46-03b · Independent review of §7, Proposition 19 through the closing passage

26 December 2026

## Scope and verdict

I used the partial manuscript in
`review/2026-12-26-publication-05-submitted/`, SHA-256 of `sections/rays.tex`
`B4B9A3F5E1E077AB276E9E0B71940D3D15EF6448485AEAC04AEB3DDF5205E10B`.
Other SHA-256 prefixes below identify the same frozen text.
The inputs are `theorem.tex` 10–46 (`7BA10FD03844`), `geometry.tex`
34–138 and 156–180 (`13622645D624`), Lemma 18 as stated in
`rays.tex` 12–50, and elementary calculus and ODE arguments.
I use `introduction.tex` 106–162 (`69302F79E927`) to locate the operator
target and the shared `../tex/krs.sty` (`96D39B73944D`) for notation.
I read the statements before the two proofs and used a variation of
the lifted flow to check global inversion independently.

- **Proposition 19** (`rays.tex` 158–387) is supported, including uniform
  continuation on all of $\mathbb R^3$ and all orders of the stated norms.
- **Normalization and both signs** (389–438) are supported.
- **Lemma 20** (440–554) and **the closing passage** (556–570) are
  supported. These are phase and single exponential estimates.
- The first incomplete justification is the attribution at 275–276
  to the two antisymmetries alone. The identity holds here by 252–261.
  The precise repair is below. I found no unresolved estimate in the
  assigned statements. The next operator bound lies beyond this version.

## Quantifiers and integral tests

Take any plane in the stated bounded family with $Q_p\ge q_1$, in the
slice preserving chart of `geometry.tex` 38–65. Take a smooth exact graph
on $0<|J|\le1$, $q=dF\in C(J,H^\infty)$,
$E=\sup_J\|q\|_{H^r}$ small, $5/3\le r=1+\gamma\le7/4$.
For each $M=2^k$, $k\ge0$, and each closed $I\subseteq J$ of length
$d>0$, put $A=\mathsf S_k F$, $v=dA$, $h=F-A$,
$\Lambda=\sum_l\min(M,\mu_l)d_l$, $B_I=\int_I\Lambda^2=M\mathcal J$.
Use $D=\sqrt{dB_I}$ small. The averaging choice
$d\Lambda(t_*)^2\le2B_I$ works for one common interior time,
independent of position, label and sign. All arguments below work for
**every** such time. Set $K=\Lambda(t_*)+B_I$, $R=\Lambda+K$,
$\mathcal P_M=1+Md$.

By Cauchy–Schwarz, Lemma 18 and $B_I\le\sup_I\Lambda\int_I\Lambda$,
$$
 \int_I\Lambda\le D,\qquad dK\le\sqrt2D+D^2,\qquad
 dK^2\le(4+2D^2)B_I,\qquad
 \sup_I R/M\lesssim E M^{-(\gamma-1/2)}.
$$
Thus $\int_I R\lesssim D$, $\int_I R^2\lesssim B_I$ and
$\mathcal P_M K/M\lesssim E M^{-(\gamma-1/2)}+D$
(76–111). There is no division by $B_I$. At $B_I=0$, continuity
and the positive weights on every block force $q=0$ on $I$.
Then $F$ is constant there, $h=0$, $\mathbf g_v=m$ and
$S=\mathcal Z-I_3=0$. The bounds include $M=1$.

## Global rays before assuming an Eulerian phase

Write $\Pi(t,x,Y)=H_v(Y,Y)/2$. The future root for $Y=(-\mathcal H,\zeta)$
is $\mathcal H=n_v|\zeta|_{g_v^{-1}}-\beta_v\cdot\zeta$,
$V^0=|\zeta|_{g_v^{-1}}/n_v$ for $V=H_vY$. Differentiating $\Pi=0$
on this root gives $\mathcal H_\zeta=V^{\rm sp}/V^0$.
On the Hamilton curves from $(x_*,\eta)$, $\eta\ne0$,
$$
 \dot{\mathsf X}=\mathcal H_\zeta,\qquad
 \dot\zeta=-\mathcal H_x,\qquad
 \dot Y_\beta=-(\partial_\beta\Pi)(t,\mathsf X,Y)/V^0
$$
with the last partial taken at fixed $Y$. The time component follows
by cancellation in $d\mathcal H/dt$. Metric compatibility gives
$\mathbf D^v_WY=0$ along the curve, $W=V/V^0$.
Bounded speed and $|\dot\zeta|\lesssim\Lambda|\zeta|$ give global
existence on $I$, $|\zeta-\eta|\lesssim D|\eta|$, in either direction.
The position is invariant under positive rescaling of $\eta$.
Use a fixed slightly enlarged annulus for the remaining flow estimates.

Vary $x_*^i$ and write $E_i=(0,\partial_{x_*^i}\mathsf X)$,
$B_i=\mathbf D^v_iY$ with the connection pulled back to the parameter
space $(t,x_*)$. No inverse map has been used. Torsion freeness and
the covector commutator give
$$
 \mathbf D^v_t E_i=\frac{H_vB_i-W\partial_{x_*^i}V^0}{V^0},
 \quad
 \partial_{x_*^i}V^0=(H_vB_i)^0-\mathbf\Gamma^0_v(E_i,V),
 \quad
 (\mathbf D^v_t B_i)_\beta=-(\mathbf R_v)_{V\beta W E_i}.
$$
The last subscript denotes contraction with the four indicated slots.
Initially $E_i=\partial_{x_i}$ and $|B_i|\lesssim\Lambda(t_*)$ by the root
formula. Gauss for the immersion $A$ gives
$|\mathbf R_v|\lesssim\Lambda^2$, $|\mathbf\Gamma_v|\lesssim\Lambda$.
The coarse graph can have nonzero mean curvature, so the full
$(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)
-H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot))$ is retained.

Let $J_X=\partial_{x_*}\mathsf X$. Along each ray write
$X_*=\sup_I\|J_X\|$ and $B_*=\sup_I\max_i|B_i|$. Ordinary derivatives
in the preceding system yield
$$
 B_*\lesssim e^{CD}(\Lambda(t_*)+B_I X_*),\qquad
 \sup_I\|J_X-I_3\|\lesssim D X_*+d B_* .
$$
These suprema are finite on each curve by smooth ODE dependence.
Since $dB_I=D^2$, absorption gives $X_*\lesssim1$, $B_*\lesssim K$
and $\|J_X-I_3\|\le C D\le1/4$ after fixing the small threshold
on $D$. This argument is uniform over all
$x_*$ and works up to either face by integrating absolute values.

For each target $x$, the map $y\mapsto x-(\mathsf X(t;y,\eta)-y)$
is a contraction on complete $\mathbb R^3$. Local inversion gives a
smooth inverse. Euler homogeneity gives
$d(\zeta\cdot\delta\mathsf X)/dt=0$ for every initial position variation.
Hence $\mathcal U(t,\mathsf X,\eta)=x_*\cdot\eta$ has spatial
differential $\zeta$ and time component $-\mathcal H$.
For any competing smooth phase its nonvanishing future gradient
gives the same Hamilton curves back to $t_*$. Bounded speed prevents
escape to infinity, and the momentum estimate keeps the root regular.
Constancy along the curves gives uniqueness. The pullback identity
$B_i=S(E_i,\cdot)$ and $S(W,\cdot)=0$ now bound every entry of $S$ by
$CK$, including both time slots.

The manuscript's alternative bootstrap (204–317) also closes. On the
inverse interval the Riccati inequality under $|S|\le2C_1K$ costs
$C K(D+dK)$ beyond $C_1K$. This strictly improves for $K>0$ and
small $D$. The Jacobian obeys the improved bound by $\int R\lesssim D$.
At fixed $M$ the ODE coefficients on the annulus have bounded position
and momentum derivatives by Lemma 18. The variational ODE gives a
uniform bound on $\dot J_X$ there, sufficient to extend the uniform
inverse interval on the noncompact domain. Its preliminary bound may
grow with $M$ and never enters the final constants.

## Curvature wording and differentiated hierarchy

For the convention in `geometry.tex` 117, commute on $Y$ to obtain
$$
 (\mathbf D^v_V S)_{\alpha\beta}
 =-(S H_v S)_{\alpha\beta}-(\mathbf R_v)_{V\beta V\alpha}.
$$
The two antisymmetries give $(\mathbf R_v)_{V\beta V\alpha}
=(\mathbf R_v)_{\beta V\alpha V}$. Reaching $(\mathbf R_v)_{\alpha V\beta V}$
also uses pair symmetry, immediate from the product of the two
$\Theta_v$ factors in 252–261. A tensor
$(dx^0\wedge dx^2)\otimes(dx^0\wedge dx^1)$ has both antisymmetries
but for $V=\partial_0+\partial_3$, $\alpha=1,\beta=2$ the original
and desired entries are $1$ and $0$. This tests only the stated
reason. Replace “by the two antisymmetries” at 276 with
“by pair exchange and antisymmetry in each pair, as in the Gauss
formula above”. Both connection terms at 286–287 have positive sign
when converting the covariant derivative to coordinate transport.

Let $\mathcal L=\partial_t+\mathsf w\cdot\partial_x$ and use the scaled
norm of 148–154. Differentiation in the common label at fixed $x$
gives $\mathcal L\partial_\eta\mathcal U=0$, so
$\mathcal Z_{ij}=\partial_{x_j}(x_*)_i=(J_X^{-1})_{ij}$ evaluated
at the inverse point. Thus $\mathcal L\mathcal Z=-\mathcal Z\partial_x
\mathsf w$ with precisely the index order of 329.
At order zero $\partial Y=S+\mathcal C\partial^2 A$ gives the
$O(R)$ bound on coordinate derivatives of $Y,V,W$.

Assume the first two lines of 168–176 through order $l-1$, $l\ge1$.
For $Y_{\rm sp}$ remove one scaled spatial derivative from a purely
spatial product to gain $R/M$, or one label derivative when present
to gain $1/\mathcal P_M$ from $\mathcal Z$. Composition with $v$
and the root gives these bounds for every positive scaled order
through $l$ of $Y,V,W,\mathcal C,1/V^0$. A commutator on $G=S$ or
$\mathcal Z-I_3$ has the form
$(\mathcal D^a\mathsf w)\partial_x\mathcal D^{l-a}G$, $1\le a\le l$,
where $\mathcal D^a$ denotes a product of $a$ scaled derivatives.
It costs $C_l R_1[G]_l$, $R_1=R+M/\mathcal P_M$.
In particular $\int_I M/\mathcal P_M=Md/(1+Md)\le1$ even for
arbitrarily large $Md$.

Taking suprema after integrating on rays on each side of $t_*$ gives,
with integrals over the unoriented segment between $t_*$ and $t$,
$$
 [S]_l(t)\lesssim_l \Lambda(t_*)+
 \int(\Lambda^2+R_1 K+R_1[S]_l)\,ds .
$$
The launch bound uses $S_{ij}=-\mathcal C A_{ij}$ and $S(W,\cdot)=0$.
Gronwall gives $[S]_l\lesssim_l K$. Consequently
$[\partial Y]_l+[\partial V]_l+[\partial W]_l\lesssim_l R$ **before**
commuting the label matrix equation. Its zero launch difference yields
$$
 [\mathcal Z-I_3]_l(t)\lesssim_l
 \int(R+R_1 D+R_1[\mathcal Z-I_3]_l)\,ds\lesssim_l D
$$
by Gronwall. The unscaled first label derivative uses
$\partial_{\eta_i}Y_0=-\mathcal Z_{ij}\mathsf w^j$.
No higher order smallness is needed. A scalar test concentrating
$\Lambda$ at heights $H_j$ on disjoint times of lengths $\tau_j$
charges $\sum_j H_j^2\tau_j$ to $B_I$, including a single narrow
burst. The same integrated bound controls all rays with no factor
counting bursts. This is a budget test only.

## Normalization, signs and correction

For $|\eta|=1$, $b_v^{-1}=-T_vu=n_v V^0=|\nabla u|_{g_v}$,
$L'_v=V$, $L_v=b_vV=T_v+N_v$, $W=n_vL_v$.
Spatial coarea gives $n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}}$ and
$du$ raised against the flux removes $b_v$ upon using $L_v$.
The section form is $b_v S_{AB}$ by orthogonality.
The $C^1_\omega$ velocity estimate follows by composition from
$\zeta-\eta$ at the inverse point and $\mathcal Z-I_3$.
The two signs in $\partial_\xi\partial_x[\epsilon\mathcal U(t,x,
\epsilon\xi)]$ cancel. The raised time component retains sign
$\epsilon$ for the uncorrected phase. Restriction retains $t_*$ and
the original budget.

Metric compatibility and $\mathbf\Gamma_v=U_v\partial^2 A$ give
$$
 \partial_\alpha\mathcal C=S_{\alpha U_v}+a_v^2 A_{\alpha V},\qquad
 dc(V)=a_v^2 A_{VV}.
$$
The first label derivative costs $\mathcal P_M K+\Lambda$ here.
Also $[\partial_t S]_l\lesssim_l R^2+M K$ by restoring one spatial
derivative in the advection. All terms of
$\partial_{\alpha\beta}\mathcal C$ cost $O_l(MR)$ except the isolated
$\delta_{\alpha0}\delta_{\beta0}a_v^2 V^0\partial_t^3 A$.
Thus $d(hc)=c\,dh+h\,dc$ costs $\Lambda/M$ with one unscaled angular
derivative by $(\mathcal P_M K+\Lambda)/M\lesssim E+D$.

Independently, expand the two graph metrics with $q=v+dh$ to get
$\mathbf g_q(V,\cdot)=du+c\,dh+(Vh)(\ell+q)$.
Writing $\alpha=du+c\,dh$ gives $H_q\alpha=V-(Vh)U_q$ and
$\alpha(U_q)=(\ell+q)(V)-(Vh)(\ell+q)(U_q)=c+a_q^2(Vh)$.
Since $\alpha(V)=cVh$, the signed square is $-a_q^2(Vh)^2$.
Adding $h\,dc$ gives exactly 469–471. The contraction $dc(V)$ removes
a potential $\Lambda K/M^2$ cost where $\Lambda(t)\ll K$.
For the exact harmonic wave operator the $c$ terms in the coordinate
Hessian sum to $c\partial^2 F$, with zero $H_q$ trace. This gives
472–475, with the pure time exception costing
$\Lambda(\Lambda+E^6)/M$. The products yield 479–485 with all stated
scaled angular derivatives. No spatial derivative of the full error
or small $\lambda\|h\|_\infty$ is needed here.

For a tilted plane with $q=0$, $c$ may be nonzero but $h=0$ and
both errors vanish. As a local jet check let $r_0=d(x\cdot\omega-t)$,
$A,h$ profiles of its argument, and $V_f=m^{-1}r_0$. Then
$\mathbf g_v(V_f,\cdot)=(1+A'\ell(V_f))r_0$, so the linear phase has
$V=V_f/(1+A'\ell(V_f))$ for small slopes. Now $Vh=A_{VV}=0$,
$dc$ is proportional to $r_0$, and the wave and principal errors
vanish even at a tilt. At $p=0$ also $c=S=0$ as in 558–562.
Nonconstant plane profiles on the whole space are outside $H^r$.

## First estimate beyond §7

For $\rho\simeq\lambda\ge M$, 564–570 give for each fixed frequency
and either sign
$$
 \lambda^{-1}\|\square_{\mathbf g} e^{\mathrm i\Phi_\epsilon}
 \|_{L^1_I L^\infty_x}
 \lesssim (\lambda/M)\mathcal J+D+\mathcal J+E^6D/M.
$$
Here $\int\Lambda R\lesssim B_I$. The first further bound required in
`introduction.tex` 147–155 is
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \lesssim D+(\lambda/M)\mathcal J,\qquad
 \sum_\epsilon\|f_\epsilon\|_{L^2_\xi}^2=1
$$
on the specified small budget interval with full spatial output.
The single frequency estimate gives no summation in $L^2_\xi$.
A concrete further test is a uniform fixed time $L^2_\xi\to L^2_x$
bound for the two oscillatory integrals with their actual error
amplitudes, at costs $\Lambda^2/M^2$ and
$K+\Lambda R/M+E^6\Lambda/M$ before the radial powers. Integrating
such bounds would suffice. The closing passage correctly reserves
this step.
