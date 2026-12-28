# L23-03b · Angular geometry, the tilted examples and the D3 grid

25 December 2026 · Independent check for [L23](L23.md)

## Verdicts

* **Supported.** [Dispersion §1](../tex/dispersion.tex), including
  the revised parallel profile, and [L23-01 (1)–(9)](L23-01-cone.md).
  For $\mathcal V=(\lambda/M)\mathcal J$, $G=E M^{-\delta}$, a
  fixed bound on $G^2\mathcal V$ suffices at width $\lambda^{-1}$.
  The stronger sufficient condition in (8) also works, in the sense
  that it allows more forcing. The calculation below uses a transport
  at constant height parameter to check (8) independently.
* **Supported.** The exact tilted family [L23-01 (S1)–(S11)](L23-01-cone.md)
  gives the stated saddle, excess strip area and masked kernel.
  [L23-02b (1)–(4)](L23-02b-degenerate.md) gives a rank one
  Hessian after tuning the same data. This resolves the unmasked
  question left in L23-01 lines 798–807. **All three estimates
  fail in general with unrestricted forcing**, including the two
  observation bounds on full scalar input. For each prescribed
  smallness threshold one can fix a single graph, cutoff, good anchor
  and sign before sending $\lambda$ to infinity. This uses a plane
  family admitting a nonzero spatial tilt. Neither a horizontal
  obstruction nor failure for every anchor is inferred.
* **Supported through (4), conditional thereafter.** On the
  [D-04 (5)](M0.D-04-result.md) grid, [D-22](M0.D-22-grid.md)
  has the required geometry, fixed-time, lift, leakage and observation
  estimates at the original frequency. Its (5) suffices for the
  indicated L6 absorption with the quantifiers below. The first
  unproved bound on this route is (5) itself.

## Frame, volume and hypotheses

Use the [plane chart](../notes/notation.md) on the original physical
slices, $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$, $q=dF$,
$H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$. Assume the closed
intervals, smooth exact graph, dyadic scales, $\gamma$ range, small
$E,D$ and interior anchor of L23. Use $G=E M^{-\delta}$,
$P_M=1+Md$, $K=\Lambda(t_*)+M\mathcal J$, $R=\Lambda+K$,
$\sigma_0=E+D$. All upper bounds allow the plane family and fixed
cutoffs, and operator bounds allow the fixed profiles and scale
constant. They are uniform through both faces and signs, with
the original anchor and budgets on restrictions. Norms use
positive component sums in $dt,dx$, unitary Fourier normalization
and spherical area in $d\xi=\rho^2 d\rho\,d\omega$.

Use the upward immersion normal. On the coarse graph $v=dA$,
$T_v=-n_v H_vdt$, $\partial_t=n_v T_v+\beta_v$,
$V=L'_v=H_vdu$, $b_v^{-1}=-T_vu$, $L_v=b_vV=T_v+N_v$,
$\underline L_v=T_v-N_v$ with $N_v$ in the slice gradient direction.
Complete by an orthonormal section frame. Thus
$W=V/V^0=n_v L_v=(1,w)$ and
$dV_{\mathbf g_v}=n_v\,dt\,d\mu_{g_v}=n_vb_v\,dt\,du\,d\mu_\gamma$.
Here $n_v=1+O(E)$, $b_v=1+O(\sigma_0)$, $\beta_v=O(E)$.
The exact density is $\varrho_q=\sqrt{Q/Q_p}$ relative to $dt\,dx$.
Both timelike margins are at least $Q_p/2$ for $E$ small.
The vertical pairing is $c=(\ell+v)(V)$. The ambient tangent
$(C_p^{-1}V,c)$ pairs on the exact immersion with $du+c\,dh$.
The phase differential includes $h\,dc$. No characteristic flux
or null interpretation of $H_qd\widetilde u$ enters the angular proof.

## Independent derivation of the area estimate

Write $\mathcal U,\mathcal C$ for the homogeneous extensions,
$S=(\mathbf D^v)^2\mathcal U$, $Z=\partial_\eta\mathcal U$,
$\mathcal Z=\partial_x Z$ with label index first. Evaluate at
$\eta=\omega$. By the eikonal equation $WZ=0$, hence
$W\mathcal Z=-\mathcal Z\partial_xw$ and
$$
 C_1=\partial_\eta\mathcal C=\mathcal Z a,\qquad
 a=U_v^{\rm sp}-wU_v^0,\qquad
 d\mathcal C=S(\cdot,U_v)+a_v^2\partial^2A(\cdot,V).
$$
In particular $|dC_1|\lesssim P_M K+\Lambda$. The first label
derivative of $V$ costs one. This accounts for the absence of
$P_M$ on $\Lambda$. Using $P_MK/M\lesssim G+D$ gives
$\|d(hc)\|_{C^1_\omega}\lesssim\Lambda/M$. For $t>s$, integrate
on the straight segment at cost $(1+R_0/\tau)\int_s^t\Lambda/M$,
then take the minimum of the supremum and Cauchy–Schwarz bounds.
Thus $|\Delta h|+\|\Delta(hc)\|_{C^1_\omega}\lesssim S_0 e_{st}$.
At equal times integrate spatially. Exchange the events for $s>t$.

For $X_s=y$, $\dot X=w$, the integral equation and its first angular
variation give $\|X_t-y-\tau\omega\|_{C^1_\omega}\lesssim\sigma_0\tau$
since $\int|\partial_xw|\lesssim D$ and
$\|w-\omega\|_{C^1_\omega}\lesssim\sigma_0$. Let
$r=x-X_t$, $\overline{\mathcal Z}$ be the average on the last
spatial chord, and $Z_c=Z+h C_1$. Transport gives
$|\Delta Z_c-r|\lesssim D|r|+S_0e_{st}$. For the manuscript
improvement use the forward ray and $r_c=r+\Delta h\,a(t,x)$.
Then
$$
 \Delta Z_c=\overline{\mathcal Z}r_c+
 \Delta h(\mathcal Z(t,x)-\overline{\mathcal Z})a(t,x)
 +h(s,y)\Delta C_1 .
$$
Here $|WC_1|\lesssim R$ and $|\partial_x C_1|\lesssim MD+R$
by the transport identity and the ray bounds. The ray costs
$C\tau(Me_{st}+K)$ and the chord $C(MD+R(t))|r|$ in $\Delta C_1$.
Since the matrix difference costs $CMD|r|$,
$M(|\Delta h|+|h(s,y)|)\lesssim G$ and
$|r|\lesssim |r_c|+S_0e_{st}$, this gives
$$
 |\Delta Z_c-r_c|\lesssim \sigma_0 |r_c|+G S_0(e_{st}+K/M).
 \tag{R1}
$$
The terminal-ray version in TeX has the other endpoint and the
same sign for $\Delta h$. Use the better bound for the event pair,
independently of $\omega$. Either vector $Q_*=r,r_c$ satisfies
$$
 \|Q_*+\tau\omega-(x-y)\|_{C^1_\omega}\lesssim\sigma_0 S_0,\qquad
 |\Delta Z_c-Q_*|\lesssim\sigma_0|Q_*|+S_0 a_*
 \tag{R2}
$$
with the corresponding error $a_*=e_{st}$ or $G(e_{st}+K/M)$.

For $f=\Delta\widetilde u$, homogeneity gives $f=\omega\cdot\Delta Z_c$
and on each meridian $f'=\omega'\cdot\Delta Z_c$. For $\nu/S_0$
small, $R_0<\tau/2$ excludes the strip by value. Otherwise the map
to the direction of $Q_*+\tau\omega$ has denominator $\gtrsim S_0$
and Lipschitz constant $O(\sigma_0)$ in chord distance. At its
fixed pole $e$ write $Q_*(e)+\tau e=r_* e$. At angle $\theta$,
$Q_*=r_*e-\tau\omega+O(\sigma_0 S_0\theta)$. Value excludes
$\theta\ge2\pi/3$, and for $R_0\ge2\tau$ also $\theta\le\pi/6$.
In that outer region $-f'\gtrsim S_0\sin\theta$ on the strip.
Near the cone project $Q_*$ perpendicular and parallel to $\omega$.
Use (R2) to absorb $O(\sigma_0)|Q_*|$ and obtain
$$
 |Q_*|\lesssim S_0(\theta+a_*)+\nu,\qquad
 |f'+r_*\sin\theta|\lesssim \sigma_0(S_0\theta+\nu)+S_0a_* .
$$
Past the cap of radius $C(\nu/S_0+a_*)$ the same derivative bound
holds for either sign of $r_*-\tau$. Clipping $f$ to $[-\nu,\nu]$
on the remaining interval integrates $-f'$ on the strip to at most
$2\nu$. The strict derivative bound excludes positive-length edges.
Integrate $\sin\theta\,d\theta\,d\varphi$, add the cap area and use
the full sphere at large widths. This proves (5) and the TeX
estimate with $a_{st}=\min(e_{st},G(e_{st}+K/M))$. On the cone
$dK^2\lesssim M\mathcal J$ and $S_0\le3d$ give
$a_{st}^2\lesssim G^2\mathcal J/(MS_0)$. Full area covers
$\lambda S_0\le1$ at the requested widths. L23-01 lines 186–195
correctly isolate the failure of a value-only proof. The inserted
plateau has height $O(\Lambda)$ and angular derivative of order
$\sqrt\Lambda$ where it wipes out the flat difference.

### Check of the smaller cap by a separate transport

For $m_h=M\sup|h|$, $m_h\lesssim G$. If $Md\ge1$, apply the
one-dimensional fundamental theorem to $(Mh)^2$ at each fixed $x$
and average the starting value over $I$. This gives
$m_h^2\lesssim (1+(Md)^{-1})\mathcal J$, hence in all cases
$P_M m_h^2\lesssim E^2+D^2$. Freeze $z$ with $M|z|\le m_h$.
Use the following identities for $Z_z=Z+zC_1$,
$$
 \begin{aligned}
 T_z&=I+z\big(\partial_x a+
             \mathcal Z^{-1}(\partial_x\mathcal Z)a\big),&
 Y_z&=z\big(Wa-(\partial_xw)a\big),\\
 \partial_x Z_z&=\mathcal Z T_z,& W Z_z&=\mathcal Z Y_z,\qquad
 w_z=w-T_z^{-1}Y_z .
 \end{aligned}
 \tag{R3}
$$
The $i$th column uses $\partial_i\mathcal Z$. Thus
$(\partial_t+w_z\cdot\partial_x)Z_z=0$. In this calculation $T_z$
is a matrix. By the ray mixed bounds and
$\partial_\alpha V=H_vS_{\alpha\cdot}-U_v\partial^2 A(\partial_\alpha,V)$,
$$
 \begin{aligned}
 |T_z-I|+M^{-1}|\partial_xT_z|&\lesssim m_h\sigma_0,&
 |\partial_\omega T_z|&\lesssim m_h(\sigma_0+P_M D),\\
 |Y_z|+M^{-1}|\partial_x Y_z|&\lesssim |z|R,&
 |\partial_\omega Y_z|&\lesssim |z|(\Lambda+P_MK).
 \end{aligned}
$$
Indeed $|da|+|dw|\lesssim R$, one further spatial derivative
costs $M$, one label derivative costs $O(\Lambda+P_MK)$ in
place of $R$, and $|\partial_\omega\partial_x\mathcal Z|\lesssim
P_M MD$. In the derivative of $T_z^{-1}Y_z$ the large factor
is multiplied by $|Y_z|\lesssim m_hG$. Consequently
$\|w_z-\omega\|_{C^1_\omega}\lesssim\sigma_0$ and
$|\partial_x w_z|\lesssim R$ uniformly.

Transport with $z=h(s,y)$ from $(s,y)$ to time $t$. To compare
at the terminal event, set $z(l)=h(t,x)-l\Delta h$, $0\le l\le1$,
and move $x(0)=x$ by
$$
 x'(l)=\Delta h\,T_{z(l)}^{-1}a(t,x(l)),\qquad x^\sharp=x(1),
 \tag{R4}
$$
with all coefficients at $(t,x(l),\omega)$. This keeps
$Z_{z(l)}(t,x(l))$ constant. If $MS_0<1$ use instead
$I+z\partial_xa$ in place of $T_z$ in (R4). The resulting
error is at most $C|\Delta h|m_hD$ by (R3). The flow has
uniform spatial variation since $M|\Delta h|\lesssim m_h$.
Its angular displacement costs $C|\Delta h|(1+P_M m_hD)$
in $C^1$ in the full case, $C|\Delta h|$ in the reduced case.
In the former use $MS_0\ge1$ and $P_M m_h^2\lesssim E^2+D^2$
to bound it by $C\sigma_0 S_0$. Averaging $\partial_x Z_z$
between the transported point and $x^\sharp$ gives (R2) with
$$
 a_*=C\mathbf1_{\{MS_0<1\}}D m_h |\Delta h|/S_0.
 \tag{R5}
$$
This confirms L23-01 (8), including all widths for $MS_0\ge1$.
For $MS_0<1$ at the cone,
$\lambda S_0 a_*^2\lesssim D^2m_h^2(\lambda/M)
\min(\mathcal J,G^2)$. The same calculation explains the failed
unrestricted step. The full (R4) would need control of
$P_M D m_h|\Delta h|/S_0$ at arbitrarily short separations.
In (S6) the lower bound along the stationary direction has order
at least $c B_*\sigma^3 M^{1/10}=cB_*$ in the infinitesimal limit.
One can take $A_*$ small first to make this arbitrarily large.

In the submitted Taylor proof (7) the time derivative follows
from $\partial_t\mathcal Z=-w\partial_x\mathcal Z-
\mathcal Z\partial_x w$ with the first term contracted.
After $j=1,2$ spatial derivatives it costs
$C M^{j+1}\sigma_0$ even in the scaled angular norm. At a shifted
argument one extra spatial derivative costs at most $CM|z|$
after differentiating the shift. Thus the fixed-$z$ remainder
difference times $P_M$ costs $C S_0 P_M m_h^2\sigma_0$.
The varying-$z$ difference gives precisely the two cases of (R5).

### Kernel and profile tests

For equal signs put $\xi=\epsilon\lambda z\omega$. The radial
factor $z^2\vartheta(z)^2$ times either row and its conjugate
has two bounded derivatives, since the additional row factors are
$1,\mathrm i\epsilon z\,d\widetilde u$. The masks only restrict
area. Two integrations by parts then the strip sum with weights
$2^{-2l}$ give (9), using volume at coincidence. This controls
all spatial outputs. Signs can be added as separate inputs.
On a plane the opposite signs have zero phase difference at
$x=y,\ t+s=2t_*$, including times separated by many wavelengths.
For like signs on the cone $x-y=\tau\omega_0$, the cosine integral
is $(1-e^{-2\mathrm i\epsilon\lambda z\tau})/
(\mathrm i\epsilon\lambda z\tau)$ before azimuthal integration,
giving exactly the $1/(4\pi^2)$ factor of L23-01.

For a nontrivial parallel null jet put $\zeta=(-1,\omega_0)$,
$V_0=m^{-1}\zeta$, $\alpha_0=\ell(V_0)$, $D_a=1+\alpha_0 A'$.
The identity $\mathbf g_v(V_0,\cdot)=D_a\zeta$ gives
$V=V_0/D_a$, $c=\alpha_0/D_a$ and $W=V_0$. For a profile
with $A''\ne0$ and parallel $h$, $d\widetilde u$ is a multiple
of $\zeta$, null also for $\mathbf g_q$ with $F'$ in the same
formula. At that label $Z=x-(t-t_*)\omega_0$, and for a unit
tangent $e$, raising $(0,e)$ and normalizing gives
$\partial_e^\eta W=D_a(0,e)$. Transport gives
$\partial_{ee}^\eta\mathcal U=-(t-t_*)D_a$. Apply $U_v$ and
use $\zeta(U_v)=\alpha_0/D_a$ to get the spherical second
difference $-\tau(D_a+h\alpha_0^2 A''/D_a)$ on separation
$\tau V_0$. This verifies lines 332–348 and TeX lines 244–253.
The correction value can change on a tilt. This test is local.

## Audit of the exact examples

### Profiles, equation and time interval, (S1)–(S4)

Allow the right side of (S2) to be $\theta\in[1/2,2]$.
For a pure spatial plane $\ell' =p'/\sqrt{1+|p'|^2}$,
$a_0^2=1-|\ell'|^2$. Choose fixed $\ell_1>0,\ell_2\ne0,\ell_3=0$
within the plane bounds. The fourth moment prescription in (S1)
works by testing real even bumps against each nonzero quartic.
The low profile may change sign. There is no positivity constraint.
The free slope estimates, in units of $\sigma$, are

| packet | frequency | slice $L^2$ | peak scaled supremum through four derivatives | $L^2_t$ of this supremum |
|---|---|---|---|---|
| first | $M$ | $M^{-2}$ | $M^{-1/2}$ | $O(M^{-1})$ |
| second | $H$ | $O(B_*M^{-11/5})$ | $O(B_*M^{-2/5})$ | $O(B_*M^{-1})$ |
| third | $M$ | $O(A_*M^{-5/2})$ | $O(A_*M^{-1})$ | $O(A_*M^{-3/2})$ |

The frequency scale is up to fixed factors. Plancherel gives
the slice bounds. At scale $P$ two radial integrations bound
each supremum by its peak bound times
$(1+P|t-t_{\rm launch}|)^{-1}$, by splitting at
$|x-x_{\rm launch}|=|t-t_{\rm launch}|/2$ and integrating
in the cosine variable outside. The square is integrable
uniformly in rescaled time.

For the auxiliary metric, the flat first-order matrices on $r=df$
are symmetric and the nonlinear correction is only in the time
row, quadratic in $r$ times $\partial_x r$. With auxiliary inverse
$G_f$, the positive symmetrizer
$\operatorname{diag}(1,-G_f^{ij}/G_f^{00})$ makes the two
off-diagonal blocks transpose. The top pairing removes the sharp
projection because the temporal test has weight one and stays
in band. In the commutator of order eight there are at most nine
derivatives in total and eight on any factor. Every other factor
has order at most four. The chain rule and quadratic vanishing
then give the rate $H Z_1^2$ and the same source rate times $Y$
through order seven. In the time derivative of the symmetrizer
the projected nonlinear row costs $\lesssim H^{3/2}H Z_1^2Y$
before multiplication by $O(Z_1)$. This is allowed since
$H^{3/2}Y\lesssim\sigma M^{-1/5}$ and $Z_1\lesssim H^{3/2}Y$.
Thus the integrated rate is $O(\sigma^2 M^{-4/5})$ under the
two bootstrap bounds. First improve the energy by Gronwall,
then use the flat unitary group to obtain
$O(\sigma^3 M^{-14/5})$ for the scaled order seven difference.
The induced supremum error is $O(\sigma^3/M)$, strictly improving
the second bootstrap for large $M$. This works through time one.

At fixed $M$, the discarded source in $L^\infty_t L^2_x$
costs $O_M((1+L/H)^{-7})$ as the sharp radius $L\to\infty$.
In the unprojected difference energy, the coefficient difference
multiplies a uniformly bounded first derivative. This gives Cauchy
convergence in $C_tL^2_x$. At order $m\ge9$ all but a highest
commutator factor use at most $\lfloor(m+1)/2\rfloor\le m-3$
derivatives and are controlled by the preceding Sobolev order.
Induction and interpolation give convergence in each finite
spatial norm. The equation gives the time jets, and integrating
$r_{\rm t}$ recovers the height by the spatial equations.
The same subtraction with differing initial data gives continuity
in $\theta$ in these topologies, uniformly bounded at fixed $M$.
This justifies the order of limits in both examples.

For (S4), $d\zeta=I+(0,\ell')\otimes q$ and $\zeta^* df=q$.
Consequently $\zeta^*(m+a_0^2df\otimes df)=\mathbf g_q$.
The twice differentiated height identity has the factor
$1-\ell'\cdot r_{\rm sp}(\zeta)$ on the left, bounded away
from zero. Trace gives the exact graph equation. The spatial
inverse $z\mapsto z-\ell'f(t,z)$ has Jacobian $1+o(1)$.
Explicit data are the composition of the prescribed initial
height with its inverse spatial map and temporal slope
$r_{\rm t}(0,\zeta)/(1-\ell'\cdot r_{\rm sp}(0,\zeta))$.
All profiles have finite Sobolev norms at each fixed $M$.
All optical calculations are in the original slice chart.

### Cutoffs and anchor, (S5)–(S6)

The chain rule through order two costs $O(H^m\sigma M^{-2})$
in $H^m$ for $m=0,2$, putting a split first derivative in
supremum. Thus $E\lesssim H^{5/3}\sigma M^{-2}=\sigma$ at
$\gamma=2/3$ and $Q\ge Q_p/2$. Fourier Cauchy–Schwarz on the
gradient difference costs $O(H^{1/2}\sigma^3M^{-14/5})$ on
the height, so $\|F\|_\infty\lesssim \sigma M^{-3/2}$.
The displacement and denominator in (S4) give
$\|q-r\|_\infty\lesssim\sigma M^{-1/5}Z_1$.
For the unweighted sum of block suprema the part through $M^{24}$
costs a logarithm times this bound, and the rest costs
$O(\sigma M^{-4})$ by $\delta=1/6$. The projected nonlinear
difference $r-r^0$ costs $O(\sigma^3/M)$ after the block sum.
Multiplying by $M$ now bounds $D=\|\Lambda\|_{L^2_t}\lesssim\sigma$.
At $t_*$ the first two free packets cost
$O(\sigma(M^{-3/2}+B_*M^{-8/5}))$ in supremum. Only the third
contributes at order $\sigma/M$. Its slope passes the low cutoff
unchanged, with scaled spatial derivatives on the error controlled
by Bernstein.

At zero the displacement changes the height by $O(\sigma^2M^{-2})$.
The first profile lies above $2M$, the second has zero height
and the third passes. The second velocity at zero dominates the
slope and lies above $2M$. This yields (S6). The estimate on
$m_h$ gives $D\ge c_1\sigma$ with $c_1$ independent of the fixed
amplitudes for all sufficiently large $M$. Choose $C_3 A_*<c_1$
first, then $B_*(\theta)$ on the specified compact range. The
strict anchor test holds simultaneously, $K\lesssim\sigma$ and
$\mathcal J=D^2/M>0$. All little-oh bounds here are uniform in
$\theta$ after that choice.

### Label derivatives and sign, (S7)–(S11)

Along the ray from $(0,0,\mathbf e_1)$, $WY_j=\mathcal C Wv_j$
for $Y=d\mathcal U$, by $S(W,\cdot)=0$. Integration by parts
uses $v(t_*)=O(\sigma/M)$ and
$\int |v|\,|W\mathcal C|\lesssim\sigma^2/M$ by the $L^2_t$
bounds. Hence $|w-\mathbf e_1|\lesssim |v|+\sigma/M$
and $Z-y_*=O(\sigma/M)$. Differentiating $WZ=0$ gives the
source $-\mathcal Z\partial_{\eta_b}w$. Integrating backwards
gives the **positive** $t_*\mathbf e_b+O(\sigma)$ in (S7).
One more derivative costs $O(P_M)$, and the radial derivative
of $Z$ at the pole is zero.

For (S8) the initial spatial covariant Hessian is
$-\mathcal C A_{ij}$. The transported error includes both connection
terms and the full coarse curvature in the ray transport equation.
Its source through two scaled derivatives costs
$C(\Lambda^2+K^2)$ by Gauss and the mixed bounds. The commutator
rate $C(R+M/P_M)$ has bounded integral. The error starts at
zero and costs $O(\sigma^2)$ at those orders. In particular the
two unscaled label derivatives cost $O(P_M^2\sigma^2)$.

Differentiate $\partial_i\mathcal Z_{aj}=
\partial_{\eta_a}(S_{ij}+\mathcal C A_{ij})$ once more in the
label. At the final evaluation $(0,0)$ the extra term costs
$O(P_M\Lambda(0))=O(\sigma M^{11/6})$. In the transported
initial term the composed coefficient tends to $\ell_1$,
with first and second derivatives $O(1)$ and $O(1+M\sigma)$
by the anchor slope bounds. At the footpoint
$M(Z-y_*)=O(\sigma)$, so the even profile gives
$\partial_x^3 A=o(\sigma M)$, enough even against $O(M)$
from (S7). Only the fourth derivative paired with the two
first derivatives of $Z$ survives at scale $\sigma M^2$.
It contributes $-\ell_1 A_* t_*^2$ times the four second-axis
indicators of (S9), with the minus sign from the initial Hessian.

In (R3) now put $z=h$ and include the missing derivatives,
$\mathsf T=T_h+a\otimes\partial_x h$,
$\mathsf Y=Y_h+(Wh)a$. This gives (S10) exactly.
At the pole $\mathsf T=I+o(1)$,
$\mathsf T^{-1}\mathsf Y=\sigma M^{-2/5}(B_*\ell'+o(1))$
since $|h|R\lesssim \sigma^2 M^{-2/3}$.
The derivative of $\mathsf Y$ costs $O(|dh|+|h|(\Lambda+P_MK))$.
In $\partial_\eta\mathsf T$ the inverse-matrix derivative
times $\partial_x\mathcal Z$ costs $O(P_M M D^2)$ before
multiplication by $h$. The derivative on $a$ or $\partial_x a$
costs at most $O(MD+\Lambda+P_MK)$ there. The contribution of
(S9) to $\partial_{\eta_b}(w-\mathsf T^{-1}\mathsf Y)$
therefore has coefficient
$$
 -A_*B_*t_*^2\ell_1\ell_2^2\sigma^3 M^{2-3/2-2/5}=-\theta
$$
in the 22 slot, with all other corrections $o(1)$.
The inverse derivative enters with a plus sign. At the frozen
velocity the full gradient of the homogeneous differential is
zero by (S10), hence its value vanishes. The tangent Hessian
is $-(\mathcal Z\mathsf T\,\partial_\eta\widetilde w)_{\rm tan}$,
equal to $\operatorname{diag}(\theta-1,-1)+o(1)$.

### Consequences for the scalar row

At $\theta=2$ completing the square gives the claimed local
product coordinates with positive smooth area density. With
$T_0=\lambda^{-3/4}$, $L_0=\lambda T_0$, the differential
approximation costs $O_M(\lambda T_0^2)=o(L_0^{-1})$ in the
exponent. On the positive quadrant the portion below
$1/(2L_0)$ has area $\gtrsim_M L_0^{-1}\log L_0$. The angular
integral of the constant density has leading coefficient
$\mathrm i\epsilon J_0(0,0)/(z L_0)$ multiplying $\log L_0$.
For each summand $r_iJ_i$ of the remaining density integrate
in the other coordinate to get $O_M(L_0^{-1})$, uniformly on
the radial support. The radial leading factor
$\int z\vartheta(z)^2 dz$ is positive. This proves both
failures in the saddle example. The quadrant restriction matters
in this particular calculation.

For the rank one example the exact graph depends continuously
on $\theta$ by the energy argument above, the uniformly invertible
spatial map and the solved equation. Cutoff, characteristic
variations and inversion with Jacobian uniformly near identity
preserve continuity at each finite order. For large fixed $M$
the determinant changes sign and the 33 entry stays negative.
Fix a zero of the determinant. In orthonormal tangent coordinates
with the second axis in the kernel, the absolute differential is
$O_M(b_1^2+|b_2|^3)$ by Taylor's formula. This estimate includes
all mixed cubic terms. On $|b_1|\le c L_0^{-1/2}$,
$|b_2|\le c L_0^{-1/3}$ the phase times $\rho$ stays small
along $x=t\widetilde w_0$, $0\le t\le T_0$, on a fixed radial
subinterval of the plateau. Choose $c$ small at fixed $M$, then
$\lambda$ large. This gives area $\gtrsim_M L_0^{-5/6}$.

To check the full kernel independently, pair it along this path
with the constant time test. Fubini gives the nonnegative integral
$$
 (2\pi)^{-3}\int \vartheta(\xi/\lambda)^2
 \left|\int_0^{T_0}e^{\mathrm i\Phi_\epsilon(t,t\widetilde w_0,\xi)}
 dt\right|^2 d\xi
 \gtrsim_M T_0^2\lambda^3 L_0^{-5/6}.
$$
Subtract the initial phase inside the modulus. Restriction of this
positive integral to the preceding labels gives the bound. The
unmasked (L23.2) would give at most
$C T_0\lambda^2\log(1+L_0)$, a contradiction. This works for
either sign after relabelling.

For observation, use the normalized indicator of the same inputs
with the conjugate initial exponential. The basis of the spatial
box in L23-02b lines 80–90 is invertible by
$\partial_x\widetilde Z=\mathcal Z\mathsf T$ and homogeneity.
The second-order error in the spatial covector costs
$O_M(c^3 L_0^{-2/3+1/2})$ in the exponent, and the spacetime
Taylor error is $O_M(\lambda T_0^2)$. The output is bounded below
by $c_M\lambda^{3/2}L_0^{-5/12}$ on a moving volume
$\asymp_M \lambda^{-3}L_0^{5/6}$. The time measure has
$m_1=\lambda^{-1}$ and $m_T=T_0$. Thus the two norms dominate
$c_M\lambda L_0^{1/12}$ and
$c_{M,p_t}\lambda^{2/p_t}L_0^{1/(6p_t)}$ respectively, the
latter already at one dyadic level. Both contradict (L23.3)
with $\alpha=1$. The observation interval shrinks inside the
original optical interval. No reanchoring, propagation through
cuts or specialization to the actual slope input is used.

The moving center after [L23-03 (R15)](L23-03-audit.md) also works.
Keeping $Z_c(t,z(t),\mathbf e_1)$ constant kills the value and first
angular variation by Euler and leaves Hessian variation $O_M(t)$.
At $T_0=\lambda^{-1/4}$ its phase cost is $O_M(c^2 T_0 L_0^{1/3})
=O_M(c^2)$. In the current covector basis the spatial remainder is
$O_M(c^2 L_0/\lambda)=o(1)$, giving $\lambda L_0^{1/12}=\lambda^{17/16}$.

## D3, the original frequency and transfer

**D-22 (1)–(2).** Here $\nu=\lambda^{1/3}$, $m=1+j$,
$\nu^2/(2m^2)<M\le\nu^2/m^2$, $|J|,\mathcal I(J)\le1$.
The squared $\ell^2$ norm of $2^{-|l-k|/2}$ over $l\ge0$ is at
most three. The cut by $(1+B^2)dt$ therefore gives
$N_j\le1+2\nu/(c_0m)$, $d,\mathcal I(I)\le c_0m/\nu$,
$\mathcal J\le3c_0m/\nu$ on every piece, including a shorter
one at either end. Directly
$$
 D^2\le3c_0^2,\quad
 MP_M/\lambda\le (\nu m^2)^{-1}+c_0m^{-3},\quad
 \mathcal V\le6c_0m^3,\quad
 G^a\mathcal V\lesssim c_0 E^a m^{3+a/3}\nu^{-a/3}\quad(a=1,2).
$$
An interior anchor exists by averaging. In particular the residual
cap area in (R1) times $\lambda S_0$ is $o(1)$ uniformly. This
avoids the unsupported inference $e_{st}^2\lesssim1/(\lambda\tau)$
from $\mathcal V\lesssim m^3$ alone. No auxiliary frequency
or new anchor on a restriction is required.

Write $b_{\rm lo}$ for the lower band ratio called $a_0$ in
D-22, distinct from $Q_p^{-1/2}$. At the target annulus the
fixed-time estimates need nine scaled amplitude derivatives
and ten profile derivatives, with the full exponential and rough
coefficients outside. For either sign the smooth profile comparison
costs $O(D+G)$, the Cauchy row replacement $O_{\rm band}(E+D)$.
The sum over signs gives the projected Gram operator
$2D_0^2+O_{\rm band}(E+D)$, $D_0=\operatorname{diag}(1,|D_x|/\lambda)$.
For $\beta=\min(1,b_{\rm lo})$ take $\eta_*=C_{\rm band}(E+D)
\le\beta^2$. At every $s\in I$ the specified adjoint lift has
norm at most $\beta^{-1}\|d_s\|_2$,
$d_s=(\lambda w_0,\mathrm i w_1)$. All five projected rows match
and the full leakage is at most $\eta_*\beta^{-2}\|d_s\|_2$.
The incoming plateau extends beyond both sharp data edges.
Observation for these lifts follows from the scalar estimates
without a factor of $m$ beyond their original logarithm.
Indeed at $\alpha=1$ the paired kernel is bounded by
$C\lambda^3(1+\lambda|t-s|)^{-1}$. For a finite measure the
mass where the last factor exceeds $u$ is at most
$\min(m_T,Cm_1/u)$, $0<u<1$. Integration gives the Schur
bound of TeX §2. For $\beta'=2/p_t$ integrate the $\beta'$ power
on any set of mass $m'$ at cost $C_{\beta'}m_1^{\beta'}
(m')^{1-\beta'}$. Interpolation with the fixed-time $L^2$
bound and the nested level test there leave
$\sum_{i\ge l}2^{i+l}(m_i')^{\beta'}\le2\sum_i2^{2i}(m_i')^{\beta'}$.
The proof uses only mass and spatial continuity for sampling,
so closed shared faces and atoms cause no loss.

**D-22 (3)–(4).** For $\epsilon\rho\widetilde u$ the wave
multiplier after division by $\lambda$ is
$-\rho^2 H_q(d\widetilde u,d\widetilde u)/\lambda+
\mathrm i\epsilon\rho\,\square_{\mathbf g}\widetilde u/\lambda$.
The projection identities give
$$
 \begin{aligned}
 -H_q(d\widetilde u,d\widetilde u)
 &=a_q^2(Vh)^2-2h a_v^2\partial^2 A(V,V)
    +2h(Vh)dc(U_q)-h^2 H_q(dc,dc),\\
 \square_{\mathbf g}\widetilde u
 &=H_q^{\alpha\beta}
   (S_{\alpha\beta}+2\partial_\alpha h\partial_\beta c+
       h\partial_{\alpha\beta}c).
 \end{aligned}
$$
Here $S(V,\cdot)=0$ and $c\square_{\mathbf g}F=0$, without
any coarse minimality assumption. Both leading signs in (3)
are correct. For the next two real terms L22 gives integrated
cost bounded by
$$
 C_{\rm band}\int_I\lambda\Lambda^2 M^{-2}
       (R/M+(R/M)^2)\,dt
 \lesssim_{\rm band} (G+G^2)\mathcal V.
$$
For the imaginary term the cost is at most
$C_{\rm band}(K+\Lambda R/M+\Lambda E^6/M)$ per unit time
using $M^2\|h\|_\infty\lesssim\Lambda$ and the pure time row
$\|\partial_t^3 A\|_\infty\lesssim M(\Lambda+E^6)$.
Integrate by $dK+\int_I\Lambda\lesssim D$ and
$\int_I R^2/M\lesssim\mathcal J$. The weaker $\Lambda E^6$
in D-22 suffices too. These are bounds for operators on
$L^2_\xi$ by the amplitude split in L22, including returns
to every spatial frequency.

**Sufficiency of D-22 (5).** Require (5) uniformly for the
specified L22 lifts of all band data at all allowed launches on
each original piece, with the same family on both halves of
every source subinterval. This covers the traces arising from
arbitrary residual one-forms in the absorption. A test just on
the four original graph columns would leave that step open.
The small-$\mathcal V$ input of the old L6 statement must be
replaced in its proof.

Use $A'$ for a one-form here. For real columns let
$\mathscr S=A'\otimes A'-\mathbf g H_q(A',A')/2$,
$j^\alpha=-\mathscr S^\alpha{}_\beta e_0^\beta$ with the
projected frame, $f'=\mathbf D^\alpha A'_\alpha$, $\Omega=dA'$.
In coordinates and that orthonormal frame respectively,
$$
 \begin{aligned}
 \varrho_q^{-1}\partial_\alpha(\varrho_q j^\alpha)
  &=-A'(e_0) f'-A'^\alpha e_0^\beta\Omega_{\alpha\beta}
                 -\mathscr S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta\\
  &=-A'(e_0) f'-\sum_{i=1}^3 A'(e_i)\Omega(e_i,e_0)
     -\sum_{a=0}^3 m^{aa}\mathscr S(e_a,\mathbf D_{e_a}e_0).
 \end{aligned}
$$
Add real stresses for complex forms. The upper face has positive
sign, the lower negative, with density
$\varrho_q j^0dx=\mathscr S(T,e_0)d\mu_g$.
For $e_0=\tau_* T+v_* E_1$ in a slice orthonormal basis,
$\tau_*^2-v_*^2=1$, $z_*=A'(T)$, $z_i=A'(E_i)$, twice that
stress is
$(\tau_*+v_*)(z_*+z_1)^2/2+(\tau_*-v_*)(z_*-z_1)^2/2+
\tau_*(z_2^2+z_3^2)$. All components are controlled, using
$\|\mathbf D e\|_\infty\lesssim B^2$. The time-face estimate
costs $e^{C\mathcal I(I)}$ by the current lemma.

Let $P$ be a source subinterval of a closed $K'\subseteq I$,
$r=\lambda^{-1}$, $E_{A'}(P)=\sup_P\|A'\|_2$,
$\mathcal F_{A'}(P)=\|(f',\Omega)\|_{L^1_P L^2_x}$.
For $b_{\rm lo}\lambda|P|\ge1$ and $b_{\rm lo}<1/4$, average
on each half as in L6. Interior support, the projected chord
commutator and the two coframe terms of L18 give
$$
 E_{A'_*}(P^\iota)\lesssim E_{A'}(P),\qquad
 \mathcal F_{A'_*}(P^\iota)\lesssim
 \mathcal F_{A'}(P)+\mathcal I(P) E_{A'}(P).
$$
Indeed the commutator kernel majorant integrates at fixed shift
to $O(\mathcal I(P))$ after cancellation of the $r^4$ volume.
The flat spatial profile $-\Delta g_*$ gives omitted tails
$O(b_{\rm lo}^2+b_1^{-2})$, and the coordinate kernel and
frame comparison add $O(\delta_p)$ with $\delta_p=(|p|+E)E$.
Both transverse components on the band are controlled by
$|\xi|^2|z^\perp|^2=\sum_{i<l}|\xi_i z_l-\xi_l z_i|^2$.
Choose $s$ by averaging the spatial curl on the half. The error
is bounded by $4\mathcal F_{A'_*}/(b_{\rm lo}\lambda|P|)$,
with coefficient at most four. The longitudinal displacement
and full projected velocity cost $C b_{\rm lo}^{-1} E_{A'}(P)$
in the data norm. Thus (5) enters with coefficient
$C\delta_*/b_{\rm lo}$. The lift, leakage and (4) enter with
fixed band constants. For $A'_* -d\psi$ the exterior derivative
is unchanged and the divergence loses exactly $\square_{\mathbf g}\psi$.
By the current estimate the L6 (13) coefficient can therefore be
taken to be
$$
 \beta_* =
 C(b_{\rm lo}^2+b_1^{-2}+\delta_p+\mathcal I(I)+\delta_*/b_{\rm lo})
 + C_{\rm band}\big(E+D+\mathcal J+(G+G^2)\mathcal V\big).
$$
The other term $C\mathcal F_{A'}(P)$ has band-independent constant.

Projection recovery in L6 (3)–(9), (14) freezes the slope
and frame on cells of length $r$ and uses both zero speed modes
of the frozen matrix. Its lower annular bound follows from
$|\zeta|^2\cos(3/4)\cos(3/16)$ on $1/4\le|\zeta|\le3$
at the plane. The local variation, segment and source errors
use the recentered conserved density, frame products and
$\sum_m r^2\min_{W_m}\Lambda_j^2\lesssim\mathcal I(P)$ by
bounded overlap. These estimates do not use the optical error.
For shorter $P$ use Bernstein and total observation mass at most
$(1+1/b_{\rm lo})m_1$ on the piece. For the general case take
the finite normalized observation supremum of L6 (14)–(15),
including all subintervals and one-forms. Finiteness at fixed
$\lambda,I$ follows by Bernstein. A division into $N$ equal
source integrals, or equal lengths for zero source, gives
the coefficient $C(\sqrt{2/N}+\sqrt{2N}\,\beta_*)$ by square
covering the two halves. For Lorentz time the square-cover
bound is subadditivity of the mass power $2/p_t$. Choose
$N$, then the band and plateau, then $\delta_*,c_0,E$ and
finally the high-index threshold. This gives strict absorption.

For L6 (19) the L18 averaged columns cost
$(1+\mathcal I(I))D_j(I)$ in energy plus source. The local
recovery on the columns at spatial exponent $\infty$ uses
$\sum_{l\le j}\mu_l^{3/2}b_l+\lambda^{3/2}\sum_{l>j}b_l
\lesssim\lambda^{3/2}D_j$ before summing the cell errors.
Multiplication by the frozen outside matrices and spatial
inversion on the output annulus give the $\lambda q$ row.
Adding squared time costs on the disjoint interiors yields
$$
 X_j(J)\lesssim \lambda \sum_I \log(1+\lambda|I|)D_j(I)^2
 \lesssim (m N_j/\nu)c_j(J)^2\lesssim_{c_0} c_j(J)^2 .
$$
Finitely many low indices, including the ball, use Bernstein.
The sequence $c_j$ has summable convolution kernels of rates
$1/3,2/3$ on the lower and higher sides acting on
$(\mu_l^{2/3}b_l)_l$. The conclusion remains conditional.
The absolute majorant for (3) allows $C_{\rm band}\mathcal V$
on each piece, as large as order $m^3$ in the arithmetic.
This is the first unsatisfied comparison cost. The rank one
example uses a different choice of cutoff as $\lambda$ grows
and gives no counterexample to D-22 (5).

## Versions checked

SHA-256 prefixes refer to file bytes. The analysis used the
internal geometric and operator modules, elementary estimates
and the graph equation. No paper theorem was imported.

| File | Scope | SHA-256 prefix |
|---|---|---|
| [L23](L23.md) | Assumptions, (L23.1)–(L23.3) | D386656A3A27 |
| [Conventions](../notes/notation.md) | Plane chart, measures, blocks | F19C3033D2F3 |
| [Cone](L23-01-cone.md) | (1)–(9), (S1)–(S11), consequences | E2A8E866EAA1 |
| [Degenerate direction](L23-02b-degenerate.md) | (1)–(4), unmasked test | 7EC9B5B36965 |
| [Further test](L23-03-audit.md) | Moving center only, lines 686–705 | 4241E7E2D1AF |
| [Dispersion](../tex/dispersion.tex) | §1 lines 23–253, §2 application lines 255–385 | DB6E57711D97 |
| [D3 card](M0.D.md) | Count and target | DBA97E776ACF |
| [D-04](M0.D-04-result.md) | (5), last angular test | 2986E4120AC7 |
| [D-22](M0.D-22-grid.md) | (1)–(5), transfer | E0A3E91E59F0 |
| [Frame](../tex/frame.tex) | Lemma 1 and frame product as restated in L16 | B24472725A08 |
| [Current](../tex/current.tex) | eq:cur-frame, eq:cur-div, Lemma 1 | 726E074326D3 |
| [Chords](../tex/chords.tex) | eq:ch-profiles through eq:ch-coframe | B8FFB05CA7B9 |
| [Rays](../tex/rays.tex) | Lemmas 1–2, eq:ray-transport, eq:ray-label, eq:ray-c | 652A7846F055 |
| [Fixed time](../tex/fixedtime.tex) | eq:ft-jets, eq:ft-bounds as used in eq:err-ops | D1B68587F49D |
| [Cauchy rows](../tex/error.tex) | eq:err-ops through eq:err-leak, eq:err-signed through eq:err-cost | 8433DCA10741 |
| [Transfer](L6-04-result.md) | (3)–(19), adaptation of the absorption | 314073B00788 |
| [Sum](L7-04-result.md) | (3) at $\sigma=1/2$ | 8BC8E2A85622 |
