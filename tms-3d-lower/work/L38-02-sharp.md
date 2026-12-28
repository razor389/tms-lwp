# L38-02 · Sharp comparison orders on one plane

26 December 2026 · [Card](L38.md) · [Conventions](../notes/notation.md)
· [Tilt test in L35](../tex/flow.tex)

**Result.** Fix any admissible plane $p$, any $5/3\le r\le7/4$,
$\gamma=r-1$, and any positive smallness constant in (L38.1).
For each $a>\gamma$ neither of
$$
 \begin{aligned}
 \|dv(t_*)\|_{H^a}&\lesssim\|dv(0)\|_{H^a},\\
 \|(q^1-q^0)(t_*)\|_{H^a}&\lesssim\|(q^1-q^0)(0)\|_{H^a}
 \end{aligned}                                                        \tag{1}
$$
holds uniformly on the indicated smooth graphs, even with any
fixed higher initial order on the right. The same failures follow
for $X_a([-1,1])$. Here $0<|t_*|\le1$ is fixed. One compactly
supported smooth change of the low data, scaled by a scalar, suffices.
At weighted equality even an extra $(1+j)^{1/6}$ on the output
blocks of $H^\gamma$ is impossible. The tests leave (L38.1)
itself open. Section 6 gives a separate false slice estimate at
exactly $\gamma$.

Use the fixed slice-preserving chart $y=(t,x)=C_p X$ of
[L29 §1](../tex/comparison.tex), with $X=(\tau,z)$,
$\phi=p\cdot X+F(y)$, $q=dF$, $P=p+C_p^Tq$, $\ell=C_p^{-T}p$.
In particular $\partial_\tau=n_p\partial_t+D_p\beta_p\cdot\partial_x$
on a perturbation. Use $I=[-1,1]$, positive component norms
and $dt,dx$. A low change below means a fixed smooth cutoff
profile independent of the oscillation frequency.
Take $A_r,\epsilon_r$ from [L37 §1 and eq:ov-small](../tex/overview.tex).
Write $\lambda_j=2^j$, $w_j=\sqrt{1+j}$ and
$$
 \|U\|_{a,\alpha}=
 \left(\sum_{j\ge0}(1+j)^{2\alpha}\lambda_j^{2a}
                         \|P_j U\|_2^2\right)^{1/2}.
$$
At $\alpha=0$ this is equivalent to $H^a$ by finite overlap,
the sum of the multipliers being one. The sequence norm with
the supremum inside each block dominates every time trace.

## 1. The first estimates to test

Set $Z_v=a_qv$, $\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
with the Lorentzian contraction. By [L28 Lemmas 2–3](../tex/jacobi.tex),
$\square_{\mathbf g} Z_v=-\mathcal V Z_v$ and
$\sup_I(\|dZ_v\|_2+\|dv\|_2)\lesssim\|dv(0)\|_2$ for compact traces.
The cone argument in Section 3 gives compact support on each
slice for these variations by comparison with zero outside
the initial support enlarged by $2|t|$.
Here $Q\ge3Q_p/4$, $\varrho=a_0/a_q$, $a_0=Q_p^{-1/2}$,
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
The mass bound on each half and the small $H^r$ bound are from
[L27 Lemma 4](../tex/construction.tex).

First try mixed Hölder for the source on a unit half.
For two $P_i\Theta$ factors at $\lambda=2^i$ and $P_0 Z_v$,
use $L^4_tL^4_x$ twice, $L^\infty_{t,x}$ on the ball
by $\dot H^1_x\subset L^6_x$ and convolution, and the remaining
time factor of length one. In L28 eq:jac-block at $a=1/4$,
$W_i(1/4)=\lambda^{7/12}$, with $c_i$ square summable.
Thus even before other coefficients, charging an output
of order $\lambda$ gives the majorant
$$
 \lambda^\gamma\|(P_i\Theta)(P_i\Theta)(P_0Z_v)\|_{L^1_tL^2_x}
 \lesssim \lambda^{7/6-\gamma} c_i^2\sup_I\|dZ_v\|_2 .                \tag{2}
$$
The exponent is positive. This estimate covers low output
too, where the weight can be reduced. L28 eq:jac-kernel
itself would leave $\lambda^{\gamma-1/12}$ for the high
output. These are losses of majorants. They give no lower
bound for the signed source. In applying a spatial block
directly to $L_q$ one must also keep, for $A=a_qH$,
$$
 \begin{aligned}
 m_j&=-A^{0\beta}\partial_\beta P_jv-[P_j,A^{0\beta}]\partial_\beta v,\\
 \partial_t m_j
   &=\partial_i\big(A^{i\beta}\partial_\beta P_jv
                         +[P_j,A^{i\beta}]\partial_\beta v\big).
 \end{aligned}                                                        \tag{3}
$$
In particular $L_qP_jv=-\partial_\alpha([P_j,A^{\alpha\beta}]
\partial_\beta v)$ includes the time row. The energy of L28
uses the whole divergence in $L^1_tL^2_x$.

**Affine check.** At $q=0$ the operator is $a_0\square_m$.
Each $\|P_jdv(t)\|_2^2$ is conserved by the two wave rows and
integration by parts, including $P_0$ and real superpositions
of both signs. Therefore $\|dv\|_{X_a(I)}\simeq_a\|dv(0)\|_{H^a}$
for every real $a$. For the Fourier normalization, on the affine
chart $\mathbf g=m$ take $u_\omega=x\cdot\omega-t$,
$L'=L=\partial_t+\omega\cdot\partial_x$, $b=n=1$. A cap
$\kappa$ of aperture $\vartheta$ on a shell of radius $\lambda$
has a half-wave
$$
 \Psi_\pm f=(2\pi)^{-3/2}\int_\kappa\int_{\rho\sim\lambda}
    e^{\pm i\rho u_\omega}f(\pm\rho\omega)\rho^2\,d\rho\,d\omega.
$$
Differentiation gives the radial weight $\rho^3$ and the raised
covector $L'$. For a smooth tensor $U$ with finite indicated
flux on the one interval $I$, coarea in $u_\omega$, radial
Plancherel and angular Cauchy–Schwarz bound
$$
 \|U(\mathbf D\Psi_\pm f,\cdot)\|_{L^2(dt\,dx)}
 \lesssim\lambda\vartheta\,\||\xi| f\|_{L^2(\pm\kappa)}
 \sup_{\omega\in\kappa,\sigma}
 \|U(L,\cdot)\|_{L^2(\{u_\omega=\sigma\},dt\,d\mu_\gamma)} .
$$
Here the data norm is on the indicated conical shell. Indeed
$\rho^6d\rho\,d\omega\lesssim\lambda^2\rho^2\,d\xi$.
The triangle inequality over $O(\vartheta^{-2})$ caps costs
$O(\vartheta^{-1})$ by square summation of disjoint data,
removing the gain. Representing $dZ_v$ in a contraction with
$\Theta$ would require the $\Theta(L,\cdot)$ flux. Reversing
the two factors by representing a column of $\Theta$ instead
would require the $L(Z_v)$ flux. For two columns of $\Theta$
one needs the $L$ slot on the unrepresented column. This
calculation concerns the affine model only. With exact
nonconstant null phases one has $L'=b^{-1}L$ and coarea
$nb\,dt\,d\mu_\gamma\,du$, hence the squared weight $n/b$
after raising the covector. No variable metric representation
or angular almost orthogonality is assumed below.

## 2. An exact local family at any fixed plane

For a constant small chart slope $w$, put $P_w=p+C_p^Tw$,
$H_w=C_p(m+P_w\otimes P_w)^{-1}C_p^T$.
Fix $\omega\in\mathbb S^2$ and choose the positive root $c(w)$
of $H_w(\xi,\xi)=0$, $\xi=(-c(w),\omega)$. The two roots are close
to $\pm1$. For a covector $d_*$ differentiation at fixed
$\omega$ gives
$$
 c'=\partial_{d_*}c(w)=
 -\frac{H_w(\xi,\ell+w)\,H_w(\xi,d_*)}{H_w(\xi,dt)} .
                                                                    \tag{4}
$$
Indeed $d_w\mathbf g_w[d_*]=(\ell+w)\otimes d_*+d_*\otimes(\ell+w)$
and $H_w(\xi,dt)>0$. At $w=0$ this is
$-(\ell_0+\ell_{\rm sp}\cdot\omega)(d_{*0}+d_{*\rm sp}\cdot\omega)$.
For $p\ne0$ choose $\omega$ off the first zero set and take
either $d_*=dt$ or $d_*=(0,\omega)$. A change of spatial
direction with fixed length is also possible by taking small
$w=(0,\eta e)$ with $e\perp\omega$ and rotating $e$ toward
$\omega$. The derivative remains nonzero by continuity, with
the extra speed factor $\eta$ for a unit angular parameter.

For $p=0$, $w=0$ has zero first variation of the speed.
Take instead $w=(0,\eta e)$ with $0<\eta\ll\epsilon_r$,
$e$ a unit vector, $z_e=e\cdot\omega\in(0,1)$.
Now $c^2=1-\eta^2 z_e^2/(1+\eta^2)$. In directions $dt$
and $(0,d')$ with $d'\perp e$ the derivatives are respectively
$$
 -\frac{\eta z_e}{1+\eta^2},\qquad
 -\frac{\eta z_e(d'\cdot\omega)}{(1+\eta^2)c}.
$$
Take $d'\cdot\omega\ne0$. In all cases we have $c'\ne0$.
For a purely spatial change in physical variables when $p\ne0$
one can take $d_{*\rm sp}=\omega$,
$d_{*0}=-n_p^{-1}D_p\beta_p\cdot\omega$, avoiding also
$D_p\beta_p\cdot\omega=n_p$. The complement of the two zero
sets is nonempty since each is closed with empty interior.

Given a real profile $f$ with sufficiently small $\|f'\|_\infty$,
set $u=\xi\cdot y$, $s_f=f'$, and
$$
 F_w^{\rm loc}=w\cdot y+f(u),\qquad q_w^{\rm loc}=w+s_f(u)\xi .
                                                                    \tag{5}
$$
Write $D=m^{-1}(P_w,C_p^T\xi)$, $E_\xi=m^{-1}(C_p^T\xi,C_p^T\xi)$
and $Q_w=Q(P_w)$. The null equation is $Q_w E_\xi=D^2$.
For $P=P_w+s_f C_p^T\xi$,
$$
 Q(P)=Q_w(1+s_fD/Q_w)^2,\qquad
 Q(P)E_\xi-(D+s_f E_\xi)^2=0 .
$$
Thus $H_q(\xi,\xi)=0$ on (5), $Q(P)\ge3Q_p/4$ for small slopes,
and $\Theta=a_q f''(u)\xi\otimes\xi$ has zero trace. This proves
the full equation and $\mathcal V=0$. The phase $u$ is exact
with future $L'=H_q\xi$, $b^{-1}=-T(u)\simeq1$, $L=bL'$.
The lapse $n=(-H^{00})^{-1/2}\simeq1$ and the shift is
$n^2H^{0i}$. In particular $\Theta(L,\cdot)=0$. A profile
change along $\xi$ leaves the same speed, in accord with (4).

## 3. Launch, domain of dependence and smooth variations

Use finite sets $\mathcal J$ of positive indices separated by
at least four. Take positive $\delta_j$ and
$$
 \begin{aligned}
 f(\sigma)&=\sum_{j\in\mathcal J}
       \delta_j\lambda_j^{-r-1}\sin(\lambda_j\sigma),\\
 \|(\delta_j)\|_{\ell^2}+
   \mathbf1_{\{r=5/3\}}\|(w_j\delta_j)\|_{\ell^6}&\le 2\delta .
 \end{aligned}                                                       \tag{6}
$$
In particular $\|s_f\|_\infty+\|s_f'\|_\infty\lesssim
\delta\,2^{-\gamma\min\mathcal J}$. Choose $\zeta$ smooth,
one on $B_5$, supported in $B_6$. Use actual compact height and
velocity traces
$$
 \left(\zeta(w_{\rm sp}\cdot x+f(x\cdot\omega)),
       \ \zeta(w_0-c(w)s_f(x\cdot\omega))\right).
                                                                    \tag{7}
$$
The resulting slope has $A_r$ at most $C(|w|+\delta)$.
Indeed for a fixed compact smooth $\psi$, the transform of
$\psi e^{\pm i\lambda_j x\cdot\omega}$ is a Schwartz translate.
On $|l-j|\le3$ its projected $L^2$ norm is $O(1)$.
Otherwise it costs at most
$C_m\lambda_l^{3/2}\max(\lambda_l,\lambda_j)^{-m}$
for each $m$, including $l=0$. The derivative on $\zeta$ has
an extra $\lambda_j^{-1}$. After weighting, finite overlap
and a summable kernel in $|l-j|$ give both sequence bounds.
Choose $|w|,\delta\ll\epsilon_r$ so the threshold of the
card holds with room, also for nearby changes of the low
traces. All launches use the same $p$.

By L27 Lemma 4 we have smooth solutions on $I=[-1,1]$
with the stated margin. On $B_{5-2|t|}$ they agree with
(5). To see this directly, the difference obeys L29
eq:cmp-solved with smooth bounded coefficients on the cone.
For its symmetrizer $\mathsf S$ and every Euclidean unit
covector $\nu$, $|\mathsf S\mathsf A^i\nu_i|$ as a quadratic
form is bounded by $2\mathsf S$ by continuity from $q=0$.
The lateral term is therefore nonpositive in the difference
energy on the shrinking balls, in either time direction.
Gronwall gives equality. Heights agree by integrating the
time derivative. The same argument applies to the linearized
system, which has the same principal matrices.

We use smooth variations at fixed finite $\mathcal J$ only.
For a smooth compact trace path depending on $h$ near zero,
L27 bounds all integer norms uniformly in $h$ with constants
allowed to depend on the path. In L29 eq:cmp-solved the
difference of slopes is $O(|h|)$ in $C_I H^m$ for every
integer $m\ge0$. Indeed commute each spatial derivative
through order $m$, bounding coefficient derivatives through
$m$ in $L^\infty$ by the uniform $H^{m+4}$ bounds and the
solved time equation, then use the same symmetric energy.
For $v_h=(F_h-F_0)/h$, L29 eq:cmp-source and its Taylor
formula give $L_qv_h=O(|h|)$ in $L^1_I L^2_x$, using
$\partial_t(q_h-q)=O(|h|)$ in $C_I L^2_x$ too. L28
eq:jac-increment applied to $v_h-v_{h'}$ gives Cauchy
convergence of $dv_h$ in $C_I L^2$, since the initial
quotients converge. The heights are $L^6$ representatives
by compact traces and time integration. Interpolation
with the fixed-path bounds gives convergence in every
$C_IH^m$ for the derivatives. Integrate the limiting time
row from the limiting height trace. The flux equation and
the solved linear system give a smooth vertical $v$ with
$L_qv=0$. This argument asserts no differentiability in
the lower data topology.

## 4. One oscillation and a purely low change

Take $\mathcal J=\{j\}$, $\lambda=2^j$, and $\delta_j=\delta$
if $r>5/3$, $\delta_j=\delta/w_j$ otherwise. Vary $w$ by
$h d_*$ in (7). The velocity contains a high difference
$-\zeta(c(w+h d_*)-c(w))s_f$. First retain it. At time
$t_*$ the spatial component along $\omega$ of the slope
difference inside $B_3$ is
$$
 h\,d_{*\rm sp}\cdot\omega+
 \delta_j\lambda^{-r}
 \{\cos(\lambda u-\lambda(c(w+h d_*)-c(w))t_*)-\cos(\lambda u)\}.
                                                                    \tag{8}
$$
Choose $h=\tau_0/\lambda$ with fixed $\tau_0>0$ small so
$0<|\tau_0 c't_*|<\pi$. The linear variation has the same
low component divided by $h$, and oscillation
$t_* c'\delta_j\lambda^{1-r}\sin(\lambda u)$.

The multiplier $P_j$ kills constants and equals one at
$\pm\lambda\omega$. On $B_1$ replacing the full fields by
the local expressions for this projection costs $O_m(\lambda^{-m})$
in $L^2$ for every $m$. This follows from the Schwartz kernel
tail, the uniform global $L^2$ bounds from L27 and L28 and
the bounded explicit fields. In (8) the limiting sine of the
half phase difference is nonzero. The squared sine averages
to $1/2$ on $B_1$ by integration in the $\omega$ direction.
Thus the projected lower bounds are respectively
$c_*\delta_j\lambda^{-r}$ and $c_*\delta_j\lambda^{1-r}$
for large $j$, where $c_*>0$ may depend on $w,p,d_*,t_*,\tau_0$.

Now remove the high velocity change. In the finite comparison
the cost in $C_I L^2$ is $O(|h|\delta_j\lambda^{-r})$
by [L29 Lemma 1](../tex/comparison.tex) at the two nearby
traces. In the linear comparison the cost is
$O(\delta_j\lambda^{-r})$ by L28 eq:jac-increment on the
same graph. The bounded output projection preserves both
errors. The low height and velocity direction is exactly
$(\zeta d_{*\rm sp}\cdot x,\zeta d_{*0})$. For pure physical
spatial changes use instead the time trace
$-n_p^{-1}D_p\beta_p\cdot\partial_x(\zeta d_{*\rm sp}\cdot x)$
when $d_{*0}=-n_p^{-1}D_p\beta_p\cdot d_{*\rm sp}$.
This only changes data outside $B_5$, so the local tests and
kernel tail bounds persist. A rotation of fixed length uses
$w(h)=w+h d_*+O(h^2)$ with its corresponding smooth low
traces. Formula (8) then uses $w(h)-w$ in the constant term
and $c(w(h))$ in the phase, with the same limit.

For any finite fixed initial order $a'$ the slope direction
is bounded in $H^{a'}$, and the finite initial difference
has size $O_{a'}(|h|)$. The same holds for $A_r$. Both ratios
in (1), with $H^{a'}$ on the right, are bounded below by
$$
                   c_{a'}\delta_j\lambda^{a-\gamma}.                \tag{9}
$$
This proves the asserted power obstruction, including either
sign of $t_*$. In particular for $\gamma<a\le r$ a finite
estimate with a power $\beta>r-a$ of the initial distance
fails too. At $a=\gamma$ the lower bound (9) stays bounded.

## 5. A logarithmic test at weighted equality

The following exact correction keeps even the multi-frequency
linear input purely low. On (5) write $\bar\xi=(-\bar c,\omega)$
for the negative root of $H_w(\bar\xi,\bar\xi)=0$ and define
$$
 \begin{aligned}
 \bar u&=\bar\xi\cdot y+R(u),\qquad R(0)=0,\qquad
 R'(\sigma)=
 -\frac{H_{w+s_f(\sigma)\xi}(\bar\xi,\bar\xi)}
        {2H_{w+s_f(\sigma)\xi}(\xi,\bar\xi)},\\
 B_*'(\sigma+R(\sigma))
    &=\frac{a_{w+s_f(\sigma)\xi}\,c'\,s_f(\sigma)}{c-\bar c},\\
 W&=B_*(\bar u)-B_*(u+R(u)),\qquad v_{\rm cor}=a_q^{-1}W .
 \end{aligned}                                                       \tag{10}
$$
The denominator in $R'$ stays near four and $|R'|\lesssim|s_f|$,
so $\sigma+R(\sigma)$ is a global diffeomorphism.
Here $\bar u$ uses the past covector. Both $d\bar u$ and $du$
are null, and $\square_{\mathbf g}\bar u=R''H_q(\xi,\xi)=0$
by harmonic graph coordinates. Thus $\square_{\mathbf g}W=0$.
Since $\mathcal V=0$, L28 eq:jac-vertical gives
$L_q v_{\rm cor}=0$ locally. At zero its height vanishes and
its velocity is $c's_f(x\cdot\omega)$ by the factor
$c-\bar c$ in (10). Add this field to $\partial_{d_*}F_w^{\rm loc}$
to realize the purely low direction. Section 3 identifies
the sum with the actual vertical solution on $B_{5-2|t|}$.

Let $\varepsilon_f=\|s_f\|_\infty+\|s_f'\|_\infty$.
On the entire uncut model for $|t|\le1$,
$\|W\|_\infty+\|\partial W\|_\infty+\|\partial^2 W\|_\infty
\lesssim\varepsilon_f$. Indeed the two arguments differ by
$(c-\bar c)t$, and differentiating (10) bounds $B_*',B_*'',R''$
by $C\varepsilon_f$. Moreover $a_q^{-1}=\sqrt{Q_w}(1+s_fD/Q_w)$.
For the derivative of $v_{\rm cor}$ the terms with $\partial W$
therefore have $P_j$ supremum $O(\lambda_j^{-1})$ by the
first kernel moment. In $P_j(Ws_f'(u))$ move $W$ out at the
same cost. The separated indices give
$\|P_j s_f'(u)\|_\infty=\delta_j\lambda_j^{-\gamma}$ for
$j\in\mathcal J$. The local correction thus costs at most
$$
 C\varepsilon_f\delta_j\lambda_j^{-\gamma}+C\lambda_j^{-1}
                                                                    \tag{11}
$$
in each projected spatial component on $B_1$, plus the
arbitrarily decaying replacement error from Section 4.
No bound on the highest derivatives of $f$ enters (11).

At $r=5/3$ take multiples of four in $J\le j\le J^2$ with
$J$ a large integer. Set
$$
 D_J=\sum_{j\in\mathcal J}(1+j)^{-1}\simeq\log J,\qquad
 \delta_j=\delta D_J^{-1/6}(1+j)^{-2/3}.
$$
Then (6) holds since $\|(w_j\delta_j)\|_{\ell^6}=\delta$
and $\|(\delta_j)\|_{\ell^2}\le\delta$ for large $J$.
Both terms of (11) are $o(\delta_j\lambda_j^{-\gamma})$
uniformly on this set. The projected lower bound for the
linear slope at $t_*$ from Section 4 holds simultaneously
at all these indices. Consequently
$$
 \|dv(t_*)\|_{\gamma,1/6}
 \gtrsim\left(\sum_{j\in\mathcal J}(1+j)^{1/3}\delta_j^2\right)^{1/2}
 =\delta D_J^{1/3}.                                                  \tag{12}
$$
For finite data, use $h$ times the same low change in (7),
keeping the high traces fixed. At each fixed $J$ the
difference quotients from Section 3 converge on all the
finitely many tested projections. Hence for sufficiently
small nonzero $h=h_J$ their projected square sum has at
least half the lower bound in (12). Both graphs obey the
same weighted threshold. All larger logarithmic powers fail
as well. For this profile test the sequence map
$(w_j\delta_j)\in\ell^6\mapsto((1+j)^\alpha\delta_j)\in\ell^2$
is bounded for $\alpha<1/6$ by Hölder and
$\sum_j(1+j)^{3\alpha-3/2}<\infty$.

## 6. A failed energy bound at the tested order

Consider the slice estimate
$$
 \|\mathcal V Z_v(t)\|_{H^\gamma}
 \ \stackrel{?}{\lesssim}\ (1+B(t)^2)\|dZ_v(t)\|_{H^\gamma}.         \tag{13}
$$
Take first $p=0$, $F(0)=0$, $\partial_tF(0)=A\psi(\lambda x)$,
$\lambda=2^j$, $A=\delta_j\lambda^{1/2-\gamma}$ as in Section 4,
with fixed real nonconstant $\psi\in C_c^\infty(B_1)$.
The slope has $H^r$ size $O(A\lambda^{r-3/2})=O(\delta_j)$.
At equality the weighted $\ell^6$ trace is bounded by the
weighted $\ell^2$ trace of size $O(w_j\delta_j)$ by finite
overlap and $\log(2+\lambda|\xi|)\le\log\lambda+\log(2+|\xi|)$.
Choose $\delta$ small as before and launch by L27.
Use the vertical solution with traces $(\zeta,0)$.

On the initial slice $H^{00}=-a_q^2$, $H^{0i}=0$,
$H^{il}=\delta^{il}$ and $\Theta_{00}=\Theta_{il}=0$.
The mixed rows alone give
$$
 \mathcal V Z_v=-2a_q^5|\partial_x q_{\rm t}|^2,\qquad
 \|\mathcal V Z_v\|_{H^\gamma}\simeq A^2\lambda^{1/2+\gamma}.
$$
The rescaled profile after division by $A^2\lambda^2$
converges in every fixed Sobolev order to $-2|\partial\psi|^2$.
Its homogeneous $\gamma$ norm is positive. By dilation and the
product rule $\|dZ_v(0)\|_{H^\gamma}\lesssim
1+A^2\lambda^{\gamma-1/2}\lesssim1$, using $\partial_t a_q=0$.
Also $B(0)^2\lesssim A^2\lambda$ by the bounded convolution
kernels below $\lambda$ and derivative decay above. For any
other fixed $p$ the same calculation has leading profile
$-2a_0^3|\partial\psi|^2$ since $H_q=m^{-1}+O(A)$,
$\Theta_{00}=O(A^2\lambda)$ by the solved equation, and
$\Theta_{il}=0$. Then $\|dZ_v(0)\|_{H^\gamma}\lesssim
1+A\lambda^{\gamma-1/2}\lesssim1$, including the time row.
All rescaled coefficients are smooth in $A$ on the fixed
profile support. Since $A^2\lambda\to\infty$, the ratio
in (13) grows at least as $\lambda^{\gamma-1/2}$.

This is a failure of (13) for genuine homogeneous variations.
Even multiplying its source size by a time $\lambda^{-1}$
would give only $\delta_j^2\lambda^{1/2-\gamma}$. The slice
test supplies no time-integrated contradiction. The first
unsupported implication of the direct source argument is
the weighted spacetime bound
$$
 \left(\sum_{j\ge0}\lambda_j^{2\gamma}
    \|P_j(\mathcal V Z_v)\|_{L^1_I L^2_x}^2\right)^{1/2}
 \ \stackrel{?}{\lesssim}\ \|dv(0)\|_{H^\gamma}.
$$
That route would also have to control the metric commutators.
A corrected variable can avoid this implication. The present
calculation gives neither a proof nor a counterexample to
(L38.1) at its exact order on general backgrounds.

## Inputs and review

The exact correction and projected lower bounds above are
independent calculations with a self-check. Fresh review is
pending. The scaling script checked arithmetic only.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L38.md) | (L38.1), step 2 | D1300C4EAE11 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [L27](../tex/construction.tex) | §1.1, eq:sm-symmetric, Lemma 4, eq:sm-common | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | Lemmas 1–3, eq:jac-block, eq:jac-kernel, eq:jac-vertical, eq:jac-increment | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | §1 and Lemma 1, eq:cmp-solved through eq:cmp-remainder | 55FF8359763C |
| [L35](../tex/flow.tex) | §6.2, eq:fl-tilt through eq:fl-shift, single-wave precedent | 7D2DE3FFE08C |
| [L37](../tex/overview.tex) | eq:ov-norms, eq:ov-data, eq:ov-small | 8081BFC7CF03 |
