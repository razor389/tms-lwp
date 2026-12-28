# L23-01 · Two events and an angular saddle on an exact graph

25 December 2026 · [Card](L23.md) · [Conventions](../notes/notation.md)

**Result for review.** Equations (L23.1) and (L23.2) hold for bounded
$(\lambda/M)\mathcal J$, with constants allowed to depend on that bound.
The all-width estimate with the extra $e_{st}^2$ holds for small $E,D$
alone. A smaller excluded area gives more room at large forcing.
For unrestricted forcing the estimate without the extra area can fail
on an exact smooth graph with a nonzero spatial tilt. The counterexample
uses the actual corrected phase, one allowed anchor, and for (L23.2)
one fixed measurable angular sector. It leaves the unmasked kernel
and the observation norm at unrestricted forcing separate.

## One interval and the correction

Use the original slices $(t,x)=C_p X$ of the chart in
[the conventions](../notes/notation.md),
$\phi=c_0+p\cdot X+F(C_p X)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$\ell=C_p^{-T}p$. On a given smooth exact minimal graph,
$q=dF\in C(J,H^\infty)$, take
$$
\begin{aligned}
 &I\subset J\text{ closed},\quad 0<d=|I|\le|J|\le1,\quad
 2/3\le\gamma\le3/4,\quad \delta=\gamma-1/2,\quad
 E=\sup_J\|q\|_{H^{1+\gamma}},\\
 &\lambda=2^j\ge\max(2,M),\quad M=2^k\ge1,\quad
 P_M=1+Md,\quad MP_M\le C_0\lambda,\\
 &A=\mathsf S_kF,\quad v=dA,\quad h=F-A,\quad
 \Lambda=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty,\quad
 \mathcal J(U)=\int_U\Lambda^2/M\,dt,\quad \mathcal J=\mathcal J(I),\\
 &D=\sqrt{Md\mathcal J},\qquad \mathfrak F=(\lambda/M)\mathcal J,
 \qquad K=\Lambda(t_*)+M\mathcal J,\quad R=\Lambda+K .
\end{aligned}
$$
Assume small $E,D$ and use any common interior anchor with
$d\Lambda(t_*)^2\le2M\mathcal J$. Keep these constants and phases on
all restrictions. The aperture is $\min(1,(\lambda d)^{-1/2})$
and transverse radius $\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}
M^{-1}$. Use coordinate $dt,dx$, positive component norms, and surface
area on $\mathbb S^2$. Constants allow the plane bounds, fixed annuli,
cutoffs, $C_0$ and indicated profiles, uniformly through the faces,
both signs, angular sets, scales and higher graph norms. Dependence
on $\mathfrak F$ is indicated separately.

For $\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$ use
$H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$a_v=Q(p+C_p^T v)^{-1/2}$. Let $\mathcal U(t_*,x,\eta)=x\cdot\eta$
be the homogeneous future eikonal launch on $\mathbf g_v$.
Write $Y=d\mathcal U$, $V=H_vY$, $W=V/V^0=(1,w)$,
$\mathcal C=(\ell+v)(V)$, $S=(\mathbf D^v)^2\mathcal U$,
$Z=\partial_\eta\mathcal U$, $\mathcal Z=\partial_x Z$ with label
index first. Lowercase $u,c$ denote the unit-label restrictions of
$\mathcal U,\mathcal C$. There
$$
 V=L'_v,\quad b_v^{-1}=-T_vu,\quad b_vV=L_v=T_v+N_v,\quad
 W=n_v L_v,\quad T_v=n_v^{-1}(\partial_t-\beta_v).
$$
By [the ray lemma](../tex/rays.tex), $Q(p+C_p^T v),Q(p+C_p^T q)
\ge q_1/2$, $n_v,b_v=1+O(E+D)$ and $\beta_v=O(E)$.
Coarea gives $dV_{\mathbf g_v}=n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}}$.
The angular argument uses graph time and involves no null flux.

The coarse ambient null tangent $(C_p^{-1}V,c)$ pairs with the
exact graph tangent as $du+c\,dh$. On the corrected exponential,
$\widetilde u=u+hc$ and $d\widetilde u=du+c\,dh+h\,dc$. The last
term matters even at fixed events. The estimates from the ray lemma
used first are, with $\varepsilon_0=E+D$,
$$
\begin{aligned}
 &M^2|h|+M|dh|\lesssim\Lambda\lesssim EM^{1-\delta},\qquad
 \int_I R\,dt\lesssim D,\qquad
 (\Lambda+P_MK)/M\lesssim \varepsilon_0,\\
 &\|w-\omega\|_{C^1_\omega}\lesssim\varepsilon_0,\quad
 |\partial_x w|\lesssim R,\quad WZ=0,\quad
 |\mathcal Z-I_3|\lesssim D,\quad
 \|c\|_{C^1_\omega}\lesssim1,\\
 &d\mathcal C=S(\cdot,U_v)+a_v^2\partial^2 A(\cdot,V),\qquad
 |d\mathcal C|+|\partial_\eta d\mathcal C|\lesssim\Lambda+P_M K .
\end{aligned}                                                     \tag{1}
$$
In the last bound $\partial_\eta S$ costs $P_M K$ and
$\partial_\eta V$ costs one. Multiplying $\Lambda$ also by $P_M$
would require uniform control of $d\Lambda(t)$, unavailable from the
budgets. For example a scalar pulse of height $\alpha_0\sqrt M$
and width $1/M$ on $d=1$, $\lambda=C_*M^2$ with fixed admissible
dyadic $C_*$, has $D=O(\alpha_0)$, $\mathfrak F=O(C_*\alpha_0^2)$.
The actual bound gives
$\|d(hc)\|_{C^1_\omega}\lesssim\Lambda/M$.

Take $s\le t$ by exchanging the events if needed. Let
$\tau=t-s$, $R_0=|x-y|$, $S_0=\tau+R_0>0$ and
$\Delta G=G(t,x)-G(s,y)$. Integrating on the straight spacetime
segment gives
$$
 |\Delta h|+\|\Delta(hc)\|_{C^1_\omega}\lesssim S_0 e_{st},\qquad
 e_{st}=\min\big(EM^{-\delta},
        \sqrt{\mathcal J([s,t])/(M\tau)}\big).                    \tag{2}
$$
For $\tau>0$ use Cauchy–Schwarz on $\int_s^t\Lambda/M$ with
the factor $1+R_0/\tau$. At equal times retain only the first
entry and integrate spatially. The argument allows any number of
concentrations on the segment.

## Angular area

Launch $X_l$ from $X_s=y$ using $\dot X_l=w(l,X_l,\omega)$
of the original family. On a unit tangent $e$ of the sphere,
$J_l=\partial_e X_l$ solves $\dot J_l=(\partial_x w)J_l+\partial_e w$,
$J_s=0$. First $|J_l|\lesssim l-s$, then
$|J_t-\tau e|\lesssim\varepsilon_0\tau$ by (1). Hence
$$
 X_t=y+\tau\omega+r(\omega),\qquad
 \|r\|_{C^1_\omega}\lesssim\varepsilon_0\tau,\qquad
 \Delta Z=B_0(x-X_t),\quad |B_0-I_3|\lesssim D .                  \tag{3}
$$
Use $WZ=0$ and average $\mathcal Z$ along the spatial segment from
$X_t$ to $x$ at time $t$. This step includes $\tau=0$.

For $f=\Delta\widetilde u$ and
$G=\Delta\partial_\eta(\mathcal U+h\mathcal C)$ on the sphere, we
use a slightly general formulation
$$
 G=B_0 Q_*+r_1,\quad Q_*=x-y-\tau\omega+r_0(\omega),\quad
 \|B_0-I_3\|_\infty+S_0^{-1}\|r_0\|_{C^1_\omega}\le b_*,
 \quad \|r_1\|_\infty\le a_* S_0                                \tag{4}
$$
for small $a_*,b_*$. Equations (2)–(3) apply with
$r_0=-r$, $b_*=C\varepsilon_0$ and $a_*=C e_{st}$, because the
homogeneous label gradient combines the angular derivative and the
value times $\omega$. Euler's identity and differentiation at the
fixed events give
$$
 f=\omega\cdot G,\qquad \partial_\theta f=\omega'\cdot G
$$
on each unit speed meridian. No derivative of $B_0$ enters.

Take $0<\nu<c_0 S_0$ for small fixed $c_0$. Since
$f=(x-y)\cdot\omega-\tau+O((b_*+a_*)S_0)$, the strip $|f|\le\nu$
is empty for $R_0<\tau/2$. At $R_0\ge2\tau$ it lies in
$|z|<3/4$ for $z=(x-y)\cdot\omega/R_0$. This excludes both poles.
At fixed azimuth $\partial_z f\ge R_0/2$ throughout this middle
region using $|\partial_z\omega|\le2$ and
$\partial_z\omega\cdot\omega=0$. Its area is $O(\nu/S_0)$ since
$d\omega=dz\,d\varphi$. This covers equal times.

In $\tau/2\le R_0<2\tau$ choose $\omega_0$ as the fixed point of
the direction of $x-y+r_0(\omega)$. The denominator is at least
$R_0/2$, and the map is a contraction in chord distance since the
arc distance is at most $\pi/2$ times chord distance. Write
$x-y+r_0(\omega_0)=r_*\omega_0$, $r_*\simeq S_0$. On the meridian
$\omega(\theta)=\omega_0\cos\theta+e\sin\theta$, $e\perp\omega_0$
unit, we have
$$
 Q_*=r_*\omega_0-\tau\omega+O(b_*S_0\theta),\qquad
 |Q_*-(\omega\cdot Q_*)\omega|\lesssim S_0\theta .
$$
The value excludes $\theta\ge 2\pi/3$. On the strip,
$|\omega\cdot Q_*|\le\nu+b_*|Q_*|+a_* S_0$.
Absorption now gives, for either sign of $r_*-\tau$,
$$
 |Q_*|\lesssim \nu+S_0(a_*+\theta),\qquad
 |\partial_\theta f+r_*\sin\theta|
 \lesssim b_*(\nu+S_0\theta)+a_* S_0 .
$$
Delete the cap $\theta<C_1(\nu/S_0+a_*)$ at cost
$O((\nu/S_0)^2+a_*^2)$. For large fixed $C_1$ and small
$c_0,a_*,b_*$ the remaining strip satisfies
$-\partial_\theta f\gtrsim S_0\sin\theta$. Clip $f$ to
$[-\nu,\nu]$ on this remaining meridian up to $2\pi/3$.
The derivative of the clipped function vanishes off the strip
and equals $\partial_\theta f$ in the interior. The two boundary
levels have measure zero by the strict sign there. The integral
of the negative derivative is at most $2\nu$. Integrating also
in azimuth gives, using full area for $\nu\ge c_0 S_0$,
$$
 |\{|f|\le\nu\}|\lesssim\min\left(1,\frac{\nu}{S_0}+
    \mathbf1_{\{\tau/2\le R_0<2\tau\}} a_*^2\right).              \tag{5}
$$
This proves the proposed all-width bound with $a_*=C e_{st}$.
Near the cone $e_{st}^2\lesssim\mathcal J([s,t])/(M S_0)$,
so bounded $\mathfrak F$ suffices when $\nu\ge\lambda^{-1}$.
For $\lambda S_0\le1$ full area suffices at those widths and
for $S_0=0$ the whole sphere has zero phase difference.

A value-only replacement in (2) fails as a logical implication.
Take artificial scalar budgets $I=[0,1]$, $M=1$,
$\Lambda=\alpha_0\lambda^{-1/2}$ constant for small fixed $\alpha_0$.
With $z=1-\omega\cdot\omega_0$, add $t z\chi_0(z/\Lambda)$ to
the flat phase, where $\chi_0=1$ on $[0,1]$ and zero on $[2,\infty)$
with a smooth transition. Its segment values satisfy (2), but its
time row has angular derivative of size $\sqrt{\Lambda}$ at
$z=\Lambda/2$. For $s=0,t=1,x-y=\omega_0$ the phase difference
vanishes on area $2\pi\Lambda\gg1/\lambda$. This artificial addition
does not arise from the prescribed graph construction.

## A smaller excluded cap for the actual correction

Here and below use $a=U_v^{\rm sp}-w U_v^0$ and
$\widetilde Z=\partial_\eta(\mathcal U+h\mathcal C)$.
Since $\mathcal C=U_v^\alpha Y_\alpha$ and $WZ=0$,
$$
 \widetilde Z=Z+h\mathcal Z a,\qquad
 |a|+|\partial_\eta a|\lesssim1,\qquad
 \|da\|_{C^1_\omega}+\|dw\|_{C^1_\omega}\lesssim\Lambda+P_MK.     \tag{6}
$$
For the last bound differentiate
$\partial_\alpha V=H_v S_{\alpha\cdot}-U_v\partial^2 A(\partial_\alpha,V)$
in the label and divide by $V^0\simeq1$ for $w$. Here
$|dU_v|\lesssim\Lambda$. These estimates also hold for homogeneous
label derivatives on the unit annulus.

Set $m_h=M\sup_{I,x}|h|$. We have
$$
 m_h\lesssim E M^{-\delta},\qquad P_M m_h^2\lesssim E^2+D^2 .
$$
For $Md\ge1$ choose a length $1/M$ subinterval containing any
prescribed time. Some point there has $\Lambda\le M\sqrt{\mathcal J}$.
Use (1) there and integrate $|\partial_t h|\lesssim\Lambda/M$
to get $m_h\lesssim\sqrt{\mathcal J}$. Since
$P_M\mathcal J=\mathcal J+D^2\le2D^2$, this suffices.
For $Md<1$ use $P_M<2$.

Write $\|G_1\|_*=\sup|G_1|+P_M^{-1}\sup|D_\omega G_1|$.
At fixed $|Mz|\le m_h$ define
$$
 \mathscr R(t,x,z)=Z+z\mathcal Z a-Z(t,x+z a,\omega).
$$
By integral Taylor expansion in $x$,
$$
 \|\mathscr R\|_*\lesssim D M z^2,\quad
 \|\partial_z\mathscr R\|_*\lesssim D M |z|,\quad
 \|d_{t,x}\mathscr R\|_*\lesssim M^2 z^2\varepsilon_0 .           \tag{7}
$$
Indeed the integrand for the first estimate uses $\partial_x\mathcal Z$
at $x+lza$ applied to $za$ twice with weight $1-l$, $0\le l\le1$.
For the second estimate subtract the two $\mathcal Z$ matrices and
apply to $a$. The ray lemma gives
$\|\partial_x^j\mathcal Z\|_*\lesssim_j M^jD$ for $1\le j\le3$.
From $\partial_t\mathcal Z=-w\cdot\partial_x\mathcal Z-
\mathcal Z\partial_xw$ we get
$\|\partial_t\partial_x^j\mathcal Z\|_*\lesssim_j M^{j+1}
\varepsilon_0$ for $j=1,2$, using the scaled $\partial_xw$ bounds.
A label derivative on a displaced point costs at most $C|z|$
times one additional spatial derivative. The spacetime derivatives
of $a$ satisfy (6). This verifies (7) including the time component.

Repeat (3) at endpoints displaced by their respective $ha$,
separately for each label. The ray increment still has error
$O_{C^1_\omega}(\varepsilon_0\tau)$. Its label variation now has
an initial term of size $O(m_h/M)$, whose extra contribution to the
increment is bounded by $C(m_h/M)\tau\sup_I R$ by the variation
equation. The new chord average $B'$ satisfies
$\|B'-I_3\|_*\lesssim D$, since the moving arguments have label
derivative $O(\tau+m_h/M)$ and $M\tau\le P_M$.
Also $\|\Delta(ha)\|_{C^1_\omega}\lesssim\varepsilon_0 S_0$
by (2), (6) and $m_h\lesssim E$.

Change $z=h(s,y)$ to $h(t,x)$ at the final event in the remainder,
and change the event separately at the fixed $z=h(s,y)$.
The two differences cost respectively $O_*(D m_h|\Delta h|)$
and $O_*(S_0 m_h^2\varepsilon_0)$ by (7), where the star denotes
the scaled angular norm just defined. The latter, after multiplication
by $(B')^{-1}$, has ordinary $C^1_\omega$ size at most
$C S_0 P_M m_h^2\varepsilon_0\ll S_0$. Put it inside $r_0$ in (4),
together with the displacement difference and the negative ray error,
using $B'$ in place of $B_0$. The former difference can also be
put there when $MS_0\ge1$, since $|\Delta h|\le2m_h/M$.
In all these substitutions one differentiates the original phase
at its fixed endpoints before displacing the arguments. Therefore
(5) holds also with
$$
 a_*= C\,\mathbf1_{\{MS_0<1\}}D m_h\,|\Delta h|/S_0.             \tag{8}
$$
Consequently $D^2m_h^2\mathfrak F\lesssim1$ suffices uniformly
for (L23.1)–(L23.2). For $MS_0\ge1$ no forcing bound is needed.
An attempt to absorb the final difference for every smaller pair
would require $P_M D m_h|\Delta h|\ll S_0$ in this argument.
The example (S6) below violates this at infinitesimal separation,
and (S9)–(S11) test the actual angular derivatives.

## Kernel, signs and comparison costs

For $\rho=|\xi|$ and $\epsilon=\pm1$ use the unitary convention
$d\xi=\rho^2d\rho\,d\omega$,
$\Phi_\epsilon=\epsilon\rho\,\widetilde u(t,x,\epsilon\xi/\rho)$,
$$
 T_\epsilon g=(2\pi)^{-3/2}\int e^{\mathrm i\Phi_\epsilon}
                   \vartheta(\rho/\lambda)g(\xi)\,d\xi
$$
with smooth real radial annular profile one on $b_0\le\rho/\lambda\le b_1$.
For any two rows among $T_\epsilon,\lambda^{-1}\partial_{t,x}T_\epsilon$
take possibly different angular input multipliers of modulus at most
one, supported on area at most $4\pi\alpha^2$, $0<\alpha\le1$.
The kernel relative to $dy$ of the first row at $t$ composed with
the adjoint of the second at $s$ has phase $\epsilon\lambda z f$
for $\xi=\epsilon\lambda z\omega$. The row factors are
$\vartheta(z)(1,\mathrm i\epsilon z\,d\widetilde u)$.
The product with the second conjugated, including $z^2$, has two
uniformly bounded radial derivatives by (1). The angular masks
require no derivative.

Integrate twice by parts in $z$ for $\lambda|f|>1$ and use volume
elsewhere. The bound inside the angular integral is
$C_\vartheta(1+\lambda|f|)^{-2}$ with prefactor $(2\pi)^{-3}\lambda^3$.
By (5) on doubling widths and
$\sum_{l\ge0}2^{-2l}\min(1,2^l/(\lambda S_0))
\lesssim(1+\lambda S_0)^{-1}$,
$$
 |K_{\mathcal T(t)\mathcal T'(s)^*}(x,y)|
 \lesssim_\vartheta\lambda^3
 \min\big(\alpha^2,(1+\lambda S_0)^{-1}
                  +\mathbf1_{\{\tau/2\le R_0<2\tau\}}a_*^2\big). \tag{9}
$$
Either choice of $a_*$ works. Use volume on the diagonal.
Exchanging the events exchanges the rows and conjugates the kernel.
Angular partitions whose squares sum to one recombine inside the
paired integral. All spatial outputs, including low returns, remain.
Combine the signs by the triangle inequality. A cross-sign analogue
fails on a plane at $x=y$, $t+s=2t_*$ for distinct times. The
full scalar kernel then equals
$(2\pi)^{-3}\lambda^3\int_{\mathbb R^3}\vartheta(|\zeta|)^2d\zeta$.

On a plane, $x-y=\tau\omega_0$, $t>s$ gives strip area
$2\pi\nu/\tau$ for $\nu\le2\tau$ and same-sign scalar kernel
$$
 \frac{\lambda^2}{4\pi^2\mathrm i\epsilon\tau}
 \int_0^\infty z\vartheta(z)^2
       (1-e^{-2\mathrm i\epsilon\lambda\tau z})\,dz .
$$
Indeed the cosine variable runs from $-1$ to $1$. The order is sharp
for $\lambda\tau$ large. For a local parallel profile
$F=f_0(z_0)$, $A=A_0(z_0)$, $z_0=x\cdot\omega_0-t$,
$V_0=m^{-1}dz_0$, $\alpha_0=\ell(V_0)$, $D_a=1+\alpha_0 A_0'$,
one has $\mathbf g_v(V_0,\cdot)=D_a dz_0$ and the analogous exact
identity. At that label $u=z_0+t_*$, $V=V_0/D_a$, $c=\alpha_0/D_a$,
so the corrected defect vanishes. For unit $e\perp\omega_0$,
$\partial_e^\eta W=D_a(0,e)$ since raising $(0,e)$ gives
$(0,e)-\ell(0,e)A_0'V_0/D_a$. Transport gives
$Z=x-(t-t_*)\omega_0$ there and
$\partial_{ee}^\eta\mathcal U=-(t-t_*)D_a$. Applying $U_v$
to the latter yields $\partial_{ee}^\eta\mathcal C$.
On separation $\tau V_0$ the value and first angular derivatives of
$\Delta\widetilde u$ vanish, and the spherical second derivative
equals $-\tau(D_a+h\alpha_0^2 A_0''/D_a)$ using
$dz_0(U_v)=\alpha_0/D_a$. This checks the local quadratic sign for
small $|A_0'|+|hA_0''|$. A nonconstant such profile has infinite
transverse volume.

For the unmasked $\lambda\psi_f=\sum_\epsilon T_\epsilon f_\epsilon$
and $\mathcal A_s f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(s)$
use the sharp two-row band projection $\Pi_2$ on data,
$\beta=\min(1,b_0)$, $\eta_*=C_\vartheta(E+D)\le\beta^2$.
By [the Cauchy module](../tex/error.tex) the right inverse at any
trace time on this range is
$$
 f_s=\mathcal A_s^*\Pi_2
    (\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2)^{-1}d_s,\qquad
 \Pi_2\mathcal A_s f_s=d_s,\qquad
 \|f_s\|_2\le\beta^{-1}\|d_s\|_2 .
$$
The complementary energy including the ball costs at most
$\eta_*\beta^{-2}\|d_s\|_2$. Keep the smooth extension beyond
both sharp edges. The fixed-time comparison uses nine scaled
amplitude derivatives and ten profile derivatives with rough
spacetime multipliers placed on the left.

The wave multiplier on the exponential divided by $\lambda$ is
$-(\rho^2/\lambda)H_q(d\widetilde u,d\widetilde u)
+\mathrm i\epsilon(\rho/\lambda)\square_{\mathbf g}\widetilde u$.
The radial profile has no spacetime derivatives. Projection of the
coarse ambient null vector gives
$H_q(du+c\,dh)=V-(Vh)U_q$ with signed square $-a_q^2(Vh)^2$.
Thus (1) and the exact equation give
$$
\begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
 &=-a_q^2(Vh)^2+2h a_v^2\partial^2 A(V,V)
     -2h(Vh)dc(U_q)+h^2H_q(dc,dc),\\
 \square_{\mathbf g}\widetilde u
 &=H_q^{\alpha\beta}(S_{\alpha\beta}
   +2\partial_\alpha h\,\partial_\beta c+h\partial_{\alpha\beta}c).
\end{aligned}
$$
The separate operator estimate of that module gives
$\|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
\lesssim_\vartheta(D+\mathfrak F)\|f\|_2$.
Comparison to an existing wave also retains $e^{C\mathcal I(I)}$.
The extra freedom in (8) does not reduce that forcing cost.
One interval uses one family, zero restarts and no inverse products.
With fresh independent inputs one must sum squared $L^2_t$ costs
on disjoint pieces, charging each lift and its full forcing anew.

## A saddle when the forcing budget is unrestricted

Here is the obstruction for the specified phase. The large term is
$h(Wh)\partial_\eta\partial_x\mathcal Z$ contracted twice against a
spatial tilt. The high time derivative of the height perturbation
and the fourth spatial derivative of the launch height occur at
different events. I give the graph construction so that all constants
in this test can be checked independently of the high frequency $\lambda$.

### Three prescribed profiles

Take an admissible pure spatial tilt with $\ell_1>0$, $\ell_2\ne0$,
$\ell_3=0$ in the chosen axes. Write $\ell'$ for the spatial part,
$a_0^2=1-|\ell'|^2=Q_p^{-1}$. Fix $I=J=[0,1]$, $t_*=1/2$,
$y_*=t_*\mathbf e_1$, $\gamma=2/3$, and let
$$
 M=2^{5l}\longrightarrow\infty,\qquad H=M^{6/5},\qquad
 \sigma=M^{-1/30}.
$$
Here $\sigma$ is a scalar size, separate from an observation measure.
Write $\mathfrak d=|D_x|$. Choose real even Schwartz profiles $f_1,f_2$
of Fourier support $3<|\xi|<4$ with $f_i(0)=1$. Choose real even
Schwartz $f_3$ of Fourier support $1/8<|\xi|<1/4$ with
$\partial_x^4 f_3(0)=\mathbf e_2^{\otimes4}$. The fourth moment map
on real even test functions on the annulus is onto symmetric tensors.
A tensor annihilating its range has a quartic polynomial vanishing
on that open set and hence vanishes. This proves existence with the
unitary Fourier normalization.

Use the free height
$$
\begin{aligned}
 f^{\rm lin}=\sigma\bigg(&M^{-3/2}\cos(t\mathfrak d) f_1(M\,\cdot)
 +B_* M^{-2/5}\frac{\sin(t\mathfrak d)}{\mathfrak d} f_2(H\,\cdot)\\
 &+A_* M^{-2}\cos((t-t_*)\mathfrak d)
                 f_3(M(\,\cdot-y_*))\bigg).
\end{aligned}                                                     \tag{S1}
$$
The fixed number $A_*>0$ will be sufficiently small for the anchor.
Choose $B_*>0$ so that
$$
 A_*B_*t_*^2\ell_1\ell_2^2=2 .                                    \tag{S2}
$$
All asymptotic estimates below allow constants depending on these
two fixed numbers. The limit in $M$ precedes the choice of $\lambda$.

### An elementary existence and comparison estimate

Construct an auxiliary scalar $f$ with the data of (S1) at $0$
for the metric $m+a_0^2 df\otimes df$, solving the zero trace
Hessian equation in graph coordinates. We use this scalar only to
prescribe an exact tilted graph below. Set $r=df$, $r^0=df^{\rm lin}$
(the superscript denotes the free field), and
$\|u_1\|_{H_H^m}=\|\langle D_x/H\rangle^m u_1\|_2$.
We claim
$$
\begin{aligned}
 Y=\|r\|_{H_H^8},\qquad
 Z_1=\sum_{|\beta|\le4}H^{-|\beta|}\|\partial_x^\beta r\|_\infty,
 \qquad
 \sup_J Y&\lesssim \sigma M^{-2},\qquad
 \|Z_1\|_{L^2_J}\lesssim \sigma/M,\\
 \sup_J\|r-r^0\|_{H_H^7}&\lesssim\sigma^3 M^{-14/5}.
\end{aligned}                                                     \tag{S3}
$$
For (S1) alone, the three initial slope $L^2$ costs are bounded by
$C\sigma$ times $M^{-2},M^{-11/5},M^{-5/2}$. This includes the
third packet propagated from $t_*$. At frequency $P=M,H,M$,
respectively, their scaled slope suprema are bounded by $C\sigma$
times $M^{-1/2},M^{-2/5},M^{-1}$ times
$(1+P|t-t_{\rm launch}|)^{-1}$, with launches $0,0,t_*$.
Indeed after rescaling, radial integration twice bounds the absolute
angular integral of the resulting radial integrals by a constant times
$\int_{\mathbb S^2}(1+|z\cdot\omega\pm s|)^{-2}d\omega$
at rescaled displacement $(s,z)$. Use $|z|\le |s|/2$ or integrate
in the cosine variable. Derivatives scaled by $H$ cost a bounded
factor. This proves the first line of (S3) for $r^0$, and also
$\sup_J\|f^{\rm lin}\|_\infty\lesssim \sigma M^{-3/2}$ by the
frequency support.

For details of the nonlinear estimate let $G$ be the inverse auxiliary
metric. The solved slope system has temporal row
$-2(G^{0i}/G^{00})\partial_i r_{\rm t}
 -(G^{ij}/G^{00})\partial_i r_{{\rm sp},j}$
and spatial rows $\partial_i r_{\rm t}$. Write it as
$\partial_t r=\mathcal D r+\mathcal N(r)$ with flat acoustic part
$\mathcal D$. Only the temporal row of $\mathcal N$ is nonzero.
Its coefficients multiplying $\partial_x r$ vanish quadratically at
zero. Project $\mathcal N$ sharply onto $|\xi|\le L$, $L\ge 8H$.
At fixed $L$ this gives a locally Lipschitz band ODE in $L^2$
by Bernstein. The initial data lie in the band. Use
$\mathcal S=\operatorname{diag}(1,-G^{ij}/G^{00})$ on the small
slope ball. It symmetrizes the full matrices by their off-diagonal
blocks and has $\mathcal S-I=O(|r|^2)$.

While $H^{3/2}Y\ll1$ put $G_1=H Z_1^2$. Fourier Cauchy–Schwarz gives
$Z_1\lesssim H^{3/2}Y$. For the projected solution,
$$
 \|\mathcal N(r)\|_{H_H^7}\lesssim G_1Y,\qquad
 |\partial_t \mathscr E^2|\lesssim G_1\mathscr E^2,\qquad
 \mathscr E^2=\sum_{|\beta|\le8} H^{-2|\beta|}
 \int(\partial_x^\beta r)^T\mathcal S\,\partial_x^\beta r\,dx
 \simeq Y^2 .
$$
Indeed the source and differentiated commutators have at most nine
derivatives with at most eight on one factor. Leave a highest factor
in $L^2$ and the others of order at most four in scaled supremum.
Quadratic vanishing gives two factors of $Z_1$, with one power of $H$
for the extra derivative. In the principal pairing the projection
drops out because the temporal test is in the band and its weight
is one. Symmetry and integration by parts then cost $O(G_1)$ in
the energy rate. The projected nonlinearity in $\partial_t\mathcal S$
costs at most $C H^{3/2} G_1 Y$ in supremum before multiplication by
$d\mathcal S$, so $\|\partial_t r\|_\infty\lesssim H Z_1$ as required.

Bootstrap the two first-line bounds (S3) with large fixed constants
on $[0,t]$. Then $H^{3/2}Y\lesssim \sigma M^{-1/5}$ and
$\int G_1\lesssim \sigma^2 M^{-4/5}$. Gronwall improves the energy.
The flat group is unitary on the component norm. Duhamel gives the
second line of (S3) with the bootstrap constants. The resulting
contribution to $Z_1$ is bounded uniformly in time by
$C H^{3/2}\sigma^3 M^{-14/5}=C\sigma^3/M$. This strictly improves
the $L^2$ bound by the free estimate, choosing the constants first
and then $M$ large. This proves continuation to $1$ for every $L$.

At fixed $M$, the residual of the unprojected system tends to zero in
$L^\infty_J L^2_x$ by the $H_H^7$ source bound. Subtract two such
systems and use the first symmetrizer. The coefficient difference
costs the slope difference in $L^2$ times a bounded first derivative
of the second field. Gronwall gives Cauchy convergence in $C_J L^2$.
The higher energies are bounded uniformly in $L$ by induction, since
for order $m\ge9$ all but one commutator factor have order at most
$\lfloor(m+1)/2\rfloor\le m-3$, bounded in supremum by $H^{m-1}$.
Interpolation and the equation give smooth convergence at each finite
order. Integrate the temporal row of the slope from the initial height,
using the spatial equations to recover $df=r$. In particular (S3)
holds for this exact solution.

### Physical slope, anchor and endpoint

On the prescribed chart define the scalar $F$ by
$$
 F(t,x)=f(t,x+\ell' F(t,x)),\qquad
 \zeta(t,x)=(t,x+\ell' F(t,x)),\qquad
 q=\frac{r\circ\zeta}{1-\ell'\cdot r_{\rm sp}\circ\zeta}.           \tag{S4}
$$
This is a contraction by (S3). Each spatial map is a diffeomorphism
with inverse $z\mapsto z-\ell' f(t,z)$ and Jacobian $1+o(1)$.
The formula supplies graph data on the same physical slices.
All subsequent cutoffs, rays, observations and norms are in $(t,x)$.
In fact $\mathbf g_q=(d\zeta)^T(m+a_0^2 r\otimes r)(\zeta)d\zeta$
since $|\ell'|^2+a_0^2=1$. Twice differentiating (S4) gives
$(1-\ell'\cdot r_{\rm sp}\circ\zeta)\partial^2 F
 =(d\zeta)^T(\partial^2 f)(\zeta)d\zeta$.
Contraction proves the exact graph equation. Hence $\phi=c_0+p\cdot X+
F(C_pX)$ is a minimal graph with $Q\ge Q_p/2$ for large $M$.
No extension of infinite-volume profiles is used.

From (S3)–(S4),
$\sup_J\|q\|_{H^m}\lesssim H^m\sigma M^{-2}$ for $m=0,2$.
For the second derivative put one derivative of $r$ in supremum
when two first derivatives occur and use $\|\partial_x r\|_\infty
\lesssim H Z_1$. Higher derivatives are finite by the same smooth
composition. Interpolation gives $E\lesssim\sigma$.
Also $\sup_J\|f-f^{\rm lin}\|_\infty\lesssim
H^{1/2}\sigma^3 M^{-14/5}$ by Fourier Cauchy–Schwarz with
$|\xi|^{-1}\langle\xi/H\rangle^{-7}$ on the spatial gradient.
Both heights are in $L^2$ at fixed $M$ by time integration.
Thus $\|F\|_\infty\lesssim\sigma M^{-3/2}$ and pointwise in time
$$
 \|q-r\|_\infty\lesssim
 \big(Z_1+H\sigma M^{-3/2}\big)Z_1\lesssim\sigma M^{-1/5} Z_1 .
$$
For $q-r$ sum the spatial block suprema through $\mu_j\le M^{24}$
at cost $C\log M$ times this bound. The higher sum is
$O(\sigma M^{-4})$ by $H^{5/3}$ and Bernstein. For $r-r^0$ sum
by (S3) with
$\sum_j\mu_j^{3/2}(1+\mu_j/H)^{-7}\lesssim H^{3/2}$.
The free fields have finite annular overlap. At $t_*$ the first two
free slope suprema are $O(\sigma M^{-3/2}+\sigma M^{-8/5})$ and
$Z_1(t_*)=O(\sigma/M)$. We obtain
$$
\begin{aligned}
 D=\|\Lambda\|_{L^2_J}&\lesssim\sigma,\qquad
 \|v\|_{L^2_J L^\infty_x}\lesssim \sigma/M,\qquad
 \Lambda(t_*)\le C_3 A_*\sigma+o(\sigma),\\
 q(t_*,x)&=A_*\sigma M^{-1}
       (0,\partial_x f_3(M(x-y_*)))+o_{L^\infty_x}(\sigma/M).
\end{aligned}                                                     \tag{S5}
$$
Here $\partial_x f_3$ denotes the profile gradient evaluated at the
indicated argument. $C_3$ depends on that profile and fixed cutoffs
alone. Applying $\mathsf S_k$ to the last line preserves the leading
term, with the same error under any fixed number of scaled spatial
derivatives.

At $(0,0)$,
$$
 h=(1+o(1))\sigma M^{-3/2},\qquad
 dh=(B_*\,dt+o(1))\sigma M^{-2/5}.                                \tag{S6}
$$
Indeed $\|F(0)-f^{\rm lin}(0)\|_\infty=O(\sigma^2 M^{-2})$
by the displacement times the initial spatial derivative. The first
packet is removed by $\mathsf S_k$ and the third is inside its plateau.
The second has zero height there. For the temporal derivative the
second packet dominates, and
$\|q(0)-r(0)\|_\infty=o(\sigma M^{-2/5})$ by (S4) and the free data.
The same estimates apply after the bounded low cutoff.

In a time segment of length $1/M$ starting at zero some point has
$\Lambda\le\sqrt M D$. Using $M^2|h|\lesssim\Lambda$ there and
$M|\partial_t h|\lesssim\Lambda$ on the segment gives
$|h(0,0)|\lesssim M^{-3/2}D$. Thus $D\ge c_1\sigma$ by (S6),
with $c_1>0$ independent of $A_*,B_*$ for all sufficiently large
$M$. Choose $C_3 A_*<c_1$ and then (S2). This verifies the required
anchor inequality. In particular $K\lesssim\sigma$ and $D^2=o(\sigma)$.

### Transport of the launch derivative

For the homogeneous extension write $Y=d\mathcal U$,
$\mathcal C=(\ell+v)(H_v Y)$, $Z=\partial_\eta\mathcal U$,
$\mathcal Z=\partial_x Z$ with label index first.
Here $W=\partial_t+w\cdot\partial_x$ is the coarse transport.
Evaluate at $(0,0,\eta=\mathbf e_1)$, unless arguments are displayed.
We first need the accuracy
$$
 Z=y_*+O(\sigma/M),\qquad
 \partial_{\eta_b} Z=t_*\mathbf e_b+O(\sigma)\quad(b=2,3),\qquad
 |\partial_\eta^2 Z|\lesssim M.                                  \tag{S7}
$$
Along the coarse characteristic ending at the anchor, $Z$ is its
anchor position. The identity $W Y_j=\mathcal C W v_j$ follows from
$S(W,\cdot)=0$, with $S=(\mathbf D^v)^2\mathcal U$.
Integrate by parts from the anchor using (S5),
$|W\mathcal C|\lesssim R=\Lambda+K$ and $\|R\|_2\lesssim \sigma$.
Thus along this ray $|Y_{\rm sp}-\mathbf e_1|
\lesssim |v|+\sigma/M$. The root formula gives the same estimate
for $|w-\mathbf e_1|$. Integration gives the position accuracy.
For the derivatives use
$W\partial_{\eta_b}Z=-\mathcal Z\partial_{\eta_b} w$ with zero
initial value and $\mathcal Z=I_3+O(D)$,
$\partial_{\eta_b}w=\mathbf e_b+O(E+D)$ there.
After one more derivative the source has size $O(P_M)$ by the
mixed bounds of the ray lemma. This proves (S7).

For spatial indices $i,j$ the transported Hessian satisfies
$$
 S_{ij}=-\mathcal C(t_*,Z,\eta)\,\partial_{ij} A(t_*,Z)
                   +\mathcal R_{ij},\qquad [\mathcal R]_{2}
                    \lesssim \sigma^2 .                          \tag{S8}
$$
The brackets use $M^{-1}\partial_x,P_M^{-1}\partial_\eta$ as in
the ray lemma. The first term solves the homogeneous transport
equation with the correct initial value. By (ray-transport) of
[the ray module](../tex/rays.tex), the source of the difference
(including division by $V^0$) has scaled derivatives through order
two bounded by $C(\Lambda^2+K^2)$. Commuting the scaled derivatives
with $W$ costs a rate $C(R+M/P_M)$ on the same orders. Indeed a
differentiated $w$ costs $O(R/M)$ if purely spatial and $O(1/P_M)$
if a label derivative occurs, with one extra spatial derivative on
the transported function. Integrating from zero error at the anchor
gives (S8), since this rate is integrable with a uniform bound and
$\int(\Lambda^2+K^2)\lesssim\sigma^2$.

For $a=1,2,3$, $b=2,3$, (S5) and (S7) imply
$$
 \partial_{\eta_b}\partial_{x_i}\mathcal Z_{aj}
 =-\ell_1 A_* t_*^2 \sigma M^2\,
       \delta_{a2}\delta_{b2}\delta_{i2}\delta_{j2}
       +o(\sigma M^2).                                           \tag{S9}
$$
Indeed $\partial_{x_i}\mathcal Z_{aj}
=\partial_{\eta_a}(S_{ij}+\mathcal C\partial_{ij}A)$.
The last term after two label derivatives costs $O(P_M\Lambda(0))$
which is $o(\sigma M^2)$ by $E\lesssim\sigma$ and the coarse bound.
In (S8) the launch coefficient equals $\ell_1+o(1)$ and has first
and second label derivatives after composition of size $O(1)$ and
$O(1+M\sigma)$ by the smooth root at the anchor and (S5)–(S7).
In two label derivatives of the launch Hessian, the term with
$\partial_\eta^2 Z$ is potentially of order $\sigma M^2$ under the
crude last bound of (S7). Here
$\partial_x^3 A(t_*,Z)=o(\sigma M)$ because $f_3$ is even and
$M(Z-y_*)=O(\sigma)$. This makes that term $o(\sigma M^2)$.
The term with two first derivatives of $Z$ uses
$\partial_x^4 A(t_*,Z)=A_*\sigma M^2\mathbf e_2^{\otimes4}
+o(\sigma M^2)$. For $a=1$ the radial derivative of $Z$ vanishes
by degree zero. Finally the differentiated remainder in (S8) costs
$O(P_M^2\sigma^2)=o(\sigma M^2)$. This gives the asserted sign.

### The stationary direction of the corrected differential

Set $a=U_v^{\rm sp}-w U_v^0$ and use
$\partial_\eta\mathcal C=\mathcal Z a$, which follows from $WZ=0$.
For the corrected label gradient
$\widetilde Z=\partial_\eta(\mathcal U+h\mathcal C)$ we therefore have
$$
\begin{aligned}
 \widetilde Z&=Z+h\mathcal Z a,\qquad
 \partial_x\widetilde Z=\mathcal Z\,\mathsf T,\qquad
 W\widetilde Z=\mathcal Z\,\mathsf Y,\\
 \mathsf T_{\cdot i}
 &=\mathbf e_i+a\,\partial_i h+
 h\big(\partial_i a+\mathcal Z^{-1}(\partial_i\mathcal Z)a\big),\\
 \mathsf Y&=(Wh)a+h(Wa-(\partial_x w)a).
\end{aligned}                                                     \tag{S10}
$$
The last identity uses $W\mathcal Z=-\mathcal Z\partial_x w$.
At the event, $a=\ell'+o(1)$, $\mathsf T=I_3+o(1)$ and
$\mathsf T^{-1}\mathsf Y=\sigma M^{-2/5}(B_*\ell'+o(1))$
by (S6), $|\partial_x\mathcal Z|\lesssim MD$ and
$|da|+|dw|\lesssim R$. Define
$\widetilde w=w-\mathsf T^{-1}\mathsf Y$ locally in the label.
It satisfies $(\partial_t+\widetilde w\cdot\partial_x)\widetilde Z=0$
at this event. This is an identity for the differential of the phase.
It requires no null interpretation of the corrected gradient.

For $b=2,3$ the differentiated estimates needed in (S10) are
$$
 |\partial_{\eta_b}\mathsf Y|
 \lesssim |dh|+|h|(\Lambda+P_MK)=o(1),\qquad
 \partial_{\eta_b}\mathsf T_{\cdot i}
 =h\,\mathcal Z^{-1}
       (\partial_{\eta_b}\partial_i\mathcal Z)a+o(1)+o(|h|\sigma M^2).
$$
The first uses $|\partial_\eta da|+|\partial_\eta dw|
\lesssim\Lambda+P_MK$ from the differentiated $V$ identity.
In the second, $\partial_\eta\mathcal Z^{-1}$ costs $O(P_M D)$
so its product with $\partial_i\mathcal Z$ is $O(P_M M D^2)
=o(\sigma M^2)$. The terms with $\partial_\eta a$ and
$\partial_{\eta_b}\partial_i a$ satisfy the displayed error by the
same bounds. Differentiating the inverse with its minus sign now gives
$$
\begin{aligned}
 \partial_{\eta_b}\widetilde w
 &=\partial_{\eta_b}w-\mathsf T^{-1}\partial_{\eta_b}\mathsf Y
   +\mathsf T^{-1}(\partial_{\eta_b}\mathsf T)
                        \mathsf T^{-1}\mathsf Y\\
 &=\mathbf e_b
   -A_*B_*t_*^2\ell_1\ell_2^2\,\delta_{b2}\mathbf e_2+o(1),
\end{aligned}                                                     \tag{S11}
$$
since (S9) is multiplied by $h$ and $\sigma M^{-2/5}$ and
$\sigma^3 M^{2-3/2-2/5}=\sigma^3 M^{1/10}=1$.

Freeze $\widetilde w_0=\widetilde w(\mathbf e_1)$ and put
$$
 f_\circ(\omega)=
 (\partial_t+\widetilde w_0\cdot\partial_x)\widetilde u(0,0,\omega).
$$
The full homogeneous gradient at $\mathbf e_1$ is zero by (S10),
so the value is zero by Euler's identity. Its spherical Hessian is
the restriction of the homogeneous Hessian there. Differentiating
the identity for $\widetilde Z$ with the variable $\widetilde w$
shows that the Hessian on tangent indices $a,b=2,3$ equals
$-(\mathcal Z\mathsf T\partial_{\eta_b}\widetilde w)_a$.
Thus by (S2) and (S11) it is $\operatorname{diag}(1,-1)+o(1)$.
This is a saddle on the label sphere for every sufficiently large $M$.

### Consequences at a fixed graph and fixed angular sector

Fix any such $M$ and the resulting exact graph and anchor. There
are smooth local angular coordinates $(r_1,r_2)$ centered at the
saddle with $f_\circ=r_1r_2$ and $d\omega=J_0(r_1,r_2)dr_1dr_2$,
$J_0(0,0)>0$. Indeed after rotating a tangent coordinate system
Taylor's formula gives $A'X_1^2+2B'X_1X_2-C'X_2^2$ with smooth
$A',C'>0$ locally. Complete the square and take the sum and
difference of the two resulting linear expressions with variable
coefficients. Their differential is invertible at zero.

For dyadic $\lambda\to\infty$ take
$s=0,y=0,t=\tau=\lambda^{-3/4},x=\tau\widetilde w_0$ and
$L_0=\lambda\tau$. Here $MP_M\le C_0\lambda$, $S_0\simeq\tau$,
$MS_0<1$, and $(\lambda/M)\mathcal J\to\infty$.
Smoothness at fixed $M$ gives
$\Delta\widetilde u=\tau f_\circ+O_M(\tau^2)$ uniformly on
a small square $0<r_1,r_2<\delta_0$. Its portion with
$r_1r_2\le 1/(2L_0)$ has area $\gtrsim_M L_0^{-1}\log L_0$
and belongs to $|\Delta\widetilde u|\le1/\lambda$.
This disproves (L23.1) without control of the forcing budget.

For (L23.2) take the scalar row with the indicator of this entire
fixed square at both occurrences, in the relabelled direction
$\omega=\epsilon\xi/|\xi|$, with $\alpha=1$. For radius
$z=|\xi|/\lambda$ on the fixed profile support,
$$
 \int_{(0,\delta_0)^2}
 e^{\mathrm i\epsilon z L_0 r_1r_2} J_0(r_1,r_2)\,dr_1 dr_2
 =\frac{\mathrm i\epsilon J_0(0,0)}{z L_0}\log L_0+O_M(L_0^{-1}).
$$
To see this, decompose $J_0-J_0(0,0)=r_1J_1+r_2J_2$ with smooth
factors and integrate in the other variable once to bound each
error. The constant integral after one integration is
$(\mathrm i\epsilon z L_0)^{-1}\int_0^{z L_0\delta_0^2}
(e^{\mathrm i\epsilon u}-1)\,du/u$.
The exponential tail from $1$ is bounded by integration by parts.
The actual phase replacement costs $O_M(\lambda\tau^2)=o(L_0^{-1})$
in this angular integral. Multiplication by
$(2\pi)^{-3}\lambda^3 z^2\vartheta(z)^2$ and integration give a
nonzero leading coefficient times $\lambda^3 L_0^{-1}\log L_0$.
Thus one fixed sector suffices for failure. No assertion about
cross-interval observation follows from this lower bound.

## Boundary and versions

The saddle tests one permitted anchor on families containing the
stated tilt. The unmasked estimate
$$
 |K_{T_\epsilon(t)T_\epsilon(s)^*}(x,y)|
 \stackrel{?}{\lesssim}_\vartheta \lambda^3(1+\lambda S_0)^{-1}
 \quad\text{for small } E,D\text{ and arbitrary }\mathfrak F
$$
is a distinct first open line at large forcing. In the saddle chart
the signs of the logarithmic terms switch between neighboring
quadrants. The application with bounded forcing can use (9).
Observation norms, transfer to actual graph columns and sums
across intervals require separate arguments. This derivation
awaits independent review. No external result is invoked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L23.md) | (L23.1)–(L23.2) | D386656A3A27 |
| [Conventions](../notes/notation.md) | Chart and spatial blocks | F19C3033D2F3 |
| [Rays](../tex/rays.tex) | eq:ray-coarse, eq:ray-integrals, eq:ray-mixed, eq:ray-root, eq:ray-riccati, eq:ray-transport, eq:ray-label, eq:ray-lapse, eq:ray-c | 652A7846F055 |
| [Fixed time](../tex/fixedtime.tex) | eq:ft-bounds via eq:err-ops | D1B68587F49D |
| [Cauchy module](../tex/error.tex) | eq:err-chart through eq:err-leak, eq:err-wave, eq:err-signed, eq:err-energy | 8433DCA10741 |
| [Angular lead](L5-01-angular.md) | (A3)–(A12), rechecked above | BD52410CC847 |
| [Audit lead](L5-03-audit.md) | (R1)–(R5), scalar obstruction and parallel profile | 9A00E12B78FF |
| [Dispersion lead](L5-04-result.md) | (2)–(6), signs and amplitude | 4EC3D07D5F48 |
| [Graph construction lead](M0-01-slope.md) | (B7)–(B8), projected energy and limit, with direct packet bounds here | B243BBADBE83 |
