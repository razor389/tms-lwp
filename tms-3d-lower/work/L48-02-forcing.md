# L48-02 · The full scalar wave error

26 December 2026 · [Card](L48.md) · [Integrated article through §8](../publication/main.tex)

Both forcing bounds follow from §§1–8. In particular, smallness
of $(\lambda/M)\mathcal J$ is unnecessary for these bounds.
The calculation uses the smooth amplitudes of
[§7](../publication/sections/rays.tex) and the first line of
(8.6) in [§8](../publication/sections/operators.tex). The later
comparison is checked separately below.

## Graph and scales

Use the smooth exact solution and slice-preserving chart of
[§2](../publication/sections/geometry.tex), (2.2)–(2.7), (2.10)–(2.11).
Thus $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$ and $E=\sup_J\|q\|_{H^{1+\gamma}}$ is small,
$2/3\le\gamma\le3/4$. For $M=2^k$, $k\ge0$, put
$A=\mathsf S_k F$, $v=dA$, $h=F-A$. Both slopes $v,q$ lie in
the coefficient ball with $Q(P(\cdot))\ge3Q_p/4$. The exact metric
is $\mathbf g_q$, with volume $(a_0/a_q)\,dt\,dx=n\,dt\,d\mu_g$.
Use positive component norms with $dt,dx$ and retain the shift.

On a closed $I\subseteq J$ of length $d>0$ take (7.1)–(7.6), (8.1),
$$
 \begin{gathered}
 \Lambda=\sum_{l\ge0}\min(M,\mu_l)\|P_lq(t)\|_\infty,\qquad
 \mathcal J=M^{-1}\int_I\Lambda^2\,dt,\qquad
 D=(Md\mathcal J)^{1/2},\\
 t_*\in I^\circ,\quad d\Lambda(t_*)^2\le2M\mathcal J,\qquad
 K=\Lambda(t_*)+M\mathcal J,\qquad R=\Lambda+K,\\
 \lambda=2^j\ge\max(2,M),\qquad
 \mathcal P_M=1+Md,\qquad M\mathcal P_M\le C_0\lambda .
 \end{gathered}
$$
Take $D$ small. Constants allow the plane bounds, $C_0$ and
fixed profiles with fixed annular support away from zero. They
are uniform for smooth approximants satisfying these hypotheses,
in both scales, at both faces with inward derivatives, and under
restriction using the original parameters and $t_*$. We use the
whole sphere. No aperture or interval count enters this local bound.

## Exact differentiation

Set $\zeta=\xi/\lambda$, $\eta=\epsilon\zeta$, $\epsilon=\pm1$.
Use the future branch of (7.8)–(7.9) at $\eta$ and abbreviate
$$
 Y=d\mathcal U,\quad V=H_vY,\quad S=(\mathbf D^v)^2\mathcal U,
 \quad \mathcal C=(\ell+v)(V),\qquad \widetilde{\mathcal U}=\mathcal U+h\mathcal C .
$$
Positive homogeneity in (7.21)–(7.22) gives
$\Phi_\epsilon=\epsilon\lambda \widetilde{\mathcal U}(t,x,\eta)$, including the
height correction at launch. This keeps $V$ future on each
label annulus. On the unit sphere $V=L'_v$, $b_vL'_v=T_v+N_v$.

Write $\mathcal T^\epsilon[G]$ for (8.5) at $\theta=1$ with
amplitude $\vartheta(\zeta)G(t,x,\eta)$ and the actual phase
$\Phi_\epsilon$. Here $\vartheta$ is smooth, real, radial and
supported on a compact annulus. Use $(2\pi)^{-3/2}d\xi$ in the
integral, $d\xi=\rho^2\,d\rho\,d\omega$. For
$f\in L^2_\xi\oplus L^2_\xi$ put
$\psi_f=\lambda^{-1}\sum_\epsilon\mathcal T^\epsilon[1]f_\epsilon$.
The cut-off input is in $L^1_\xi$ for each $\lambda$, so one can
differentiate on spacetime compact sets through the faces. There
is no derivative of the profile. In particular
$$
 \begin{aligned}
 d \widetilde{\mathcal U}&=Y+\mathcal C\,dh+h\,d\mathcal C,\\
 \partial_{\alpha\beta} \widetilde{\mathcal U}
 &=S_{\alpha\beta}+\mathcal C\partial_{\alpha\beta}F
 +h_\alpha\mathcal C_\beta+h_\beta\mathcal C_\alpha
 +h\mathcal C_{\alpha\beta},
 \end{aligned}
$$
where subscripts here denote ordinary partial derivatives. Indeed
$\partial_{\alpha\beta}\mathcal U=S_{\alpha\beta}+
\mathcal C A_{\alpha\beta}$ by the full coordinate connection
$\mathbf\Gamma^\rho_{v,\alpha\beta}=U_v^\rho A_{\alpha\beta}$,
including the time slots. On the exact graph
$H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$ and
$\square_{\mathbf g}=H_q^{\alpha\beta}\partial_{\alpha\beta}$ on
scalars. This removes the second derivatives of $h$. We use
neither an equation for $A$ nor the vertical linearization.

To check (7.24), project the ambient null vector
$\mathcal E_v V=\mathcal E_qV-Z(Vh)$ onto the exact tangent
space using (2.5). Its metric dual on that space is
$Y+\mathcal C\,dh$, its tangent coordinates are $V-(Vh)U_q$
and its normal component is $-a_q Vh$. Hence the tangent
squared length is $-a_q^2(Vh)^2$. Also
$\partial_\alpha V=H_v S_{\alpha\cdot}-U_v A_{\alpha V}$
by compatibility. Thus
$$
 \mathcal C_\alpha=S_{\alpha U_v}+a_v^2 A_{\alpha V},
 \qquad d\mathcal C(V)=a_v^2 A_{VV}
$$
since $1-(\ell+v)(U_v)=a_v^2$ and $S(V,\cdot)=0$ by
differentiation of the coarse eikonal equation. With this
contraction made before estimating, the exact identities are
$$
 \begin{aligned}
 P_*&=H_q(d\widetilde{\mathcal U},d\widetilde{\mathcal U})\\
 &=-a_q^2(Vh)^2+2h a_v^2 A_{VV}
     -2h(Vh)d\mathcal C(U_q)+h^2H_q(d\mathcal C,d\mathcal C),\\
 W_*&=\square_{\mathbf g} \widetilde{\mathcal U}
 =H_q^{\alpha\beta}(S_{\alpha\beta}
       +2h_\alpha\mathcal C_\beta+h\mathcal C_{\alpha\beta}),\\
 \lambda^{-1}\square_{\mathbf g}e^{\mathrm i\Phi_\epsilon}
 &=e^{\mathrm i\Phi_\epsilon}(-\lambda P_*+\mathrm i\epsilon W_*).
 \end{aligned}
$$
The factor two includes the mixed time and space slots and the
pure time product. The degrees of $P_*,W_*$ in $\eta$ are two
and one, so they already contain the radial weights.

## Smooth factors and the pure time derivative

Use $[\,\cdot\,]_9$ from (7.10) on a fixed enlarged label annulus.
For $\sigma=\vartheta(\zeta)G(t,x,\epsilon\zeta)$ the
seminorm of (8.4) for a column is
$$
 |\sigma|_{9,M}
 =\sum_{|\alpha|+l+|\kappa|\le9}
 \|(M^{-1}\partial_x)^\alpha\partial_z^l
             (M\partial_\xi)^\kappa\sigma\|_\infty
 \lesssim_{\vartheta,C_0}[G]_9 .
$$
Here $z\in[-2,2]$ is independent and all terms with $l>0$
vanish. On $G$ each $M\partial_\xi$ is
$\epsilon(M\mathcal P_M/\lambda)\mathcal P_M^{-1}\partial_\eta$.
On the cutoff it costs $M/\lambda$ per derivative. These
estimates precede any substitution of the rough height. By
Proposition 21, for a coefficient $\mathfrak a(t,x)$ outside the integral,
$$
 \|\mathfrak a\mathcal T^\epsilon[G] f_\epsilon\|_2
 \lesssim_\vartheta\|\mathfrak a\|_\infty [G]_9\|f_\epsilon\|_2 .
$$
All frequency returns, down to the ball and above $\lambda$,
are allowed. This uses left multiplication with no commutation
of a projection through $\mathfrak a$.

By Lemma 18, Proposition 19 and Lemma 20, (7.2), (7.11),
(7.23), we have
$$
 \begin{aligned}
 {}[V]_9+[\mathcal C]_9+[a_v^2]_9+[U_v]_9&\lesssim1,\\
 {}[S]_9&\lesssim K,\qquad [\partial^2A]_9\lesssim\Lambda,\qquad
 [d\mathcal C]_9\lesssim R,\\
 J_{\alpha\beta}
 &=\mathcal C_{\alpha\beta}
 -\delta_{\alpha0}\delta_{\beta0}a_v^2 V^0\partial_t^3 A,
 \qquad [J_{\alpha\beta}]_9\lesssim M R .
 \end{aligned}
$$
For the last row differentiate $\mathcal C_\alpha$ above.
The time derivative of $S$ costs $O(MK+R^2)$ by (7.15), using
$[S]_{10}$ on the advection term. All products differentiating
$U_v,a_v^2,V$ cost $O(R^2)$. The remaining third derivatives
of $A$ with a spatial index cost $O(M\Lambda)$ after the same
nine scaled derivatives. Here $R/M\lesssim E M^{1/2-\gamma}$
by (7.6).

The exceptional term $\partial_t^3A$ is
$\mathsf S_k\partial_t^2 q_{\rm t}$. In
[§4](../publication/sections/sources.tex), (4.1)–(4.3),
the differentiated solved equation reads
$$
 \partial_t^2q=\partial_i(A^i A^h\partial_hq)
  +dA^i[\partial_tq]\partial_iq-dA^i[\partial_iq]\partial_tq ,
$$
with $A^i=A^i(q)$ the evolution matrices. Moving the derivative
to the output gives $O(M\Lambda)$ for the divergence by the
kernel argument of (2.13) applied to $A^i A^h$ as in §4. In
the two remaining products substitute the solved equation.
Below or at $M$ they cost $O(\Lambda^2)$. For $E>0$ split at
$\mu_*=M^{3/2}E^{-3}$ and put $a_l^*=\mu_l^{1+\gamma}\|q_l\|_2$.
If the larger frequency $\mu_l>M$ and the smaller is at most
$\mu_*$, sum the smaller derivative in $L^\infty$ at cost
$C\min(\mu_l,\mu_*)\Lambda/M$. The $L^2$ kernel bound gives
$$
 M^{1/2}\Lambda\sum_{l>k}\mu_l^{-2/3}a_l^*\min(\mu_l,\mu_*)
 \lesssim M^{1/2}\Lambda E\mu_*^{1/3}=M\Lambda .
$$
This uses $\|(a_l^*)_l\|_{\ell^2}\lesssim E$ by finite overlap
and geometric summation on either side of $\mu_*$. For both
above $\mu_*$ the $L^\infty$ kernel costs
$CM^3(\sum_{\mu_l>\mu_*}\mu_l^{-2/3}a_l^*)^2
\lesssim M^3E^2\mu_*^{-4/3}=M E^6$.
Both orders of the inputs are included. Thus even at $M=1$,
$\|\partial_t^3 A\|_\infty\lesssim M(\Lambda+E^6)$, also
trivial for $E=0$.

## Operator sum

For each sign the forcing is the sum of $\mathfrak a\mathcal T^\epsilon[G]f_\epsilon$
in the following array, contracting the displayed indices.
The last columns give bounds up to uniform constants.
$$
 \begin{array}{c|c|c|c}
 \mathfrak a&G&[G]_9&\|\mathfrak a\|_\infty [G]_9\\ \hline
 \lambda a_q^2h_\alpha h_\beta&V^\alpha V^\beta&1&\lambda\Lambda^2/M^2\\
 -2\lambda h&a_v^2 A_{VV}&\Lambda&\lambda\Lambda^2/M^2\\
 2\lambda h h_\alpha U_q^\beta&V^\alpha\mathcal C_\beta&R&
                        \lambda\Lambda^2 R/M^3\\
 -\lambda h^2H_q^{\alpha\beta}&\mathcal C_\alpha\mathcal C_\beta&R^2&
                        \lambda\Lambda^2 R^2/M^4\\ \hline
 \mathrm i\epsilon H_q^{\alpha\beta}&S_{\alpha\beta}&K&K\\
 2\mathrm i\epsilon H_q^{\alpha\beta}h_\alpha&\mathcal C_\beta&R&\Lambda R/M\\
 \mathrm i\epsilon h H_q^{\alpha\beta}&J_{\alpha\beta}&MR&\Lambda R/M\\
 \mathrm i\epsilon h H_q^{00}\partial_t^3 A&a_v^2 V^0&1&
                            \Lambda(\Lambda+E^6)/M
 \end{array}
$$
Use $M\|dh\|_\infty+M^2\|h\|_\infty\lesssim\Lambda$ and bounded
coefficients on the exact graph. The product rule through total
order nine applies only in the smooth column. Since $R/M\lesssim1$
and $\Lambda\le R$, summing with
$\sum_\epsilon\|f_\epsilon\|_2\le\sqrt2\|f\|_2$ gives
$$
 \|\square_{\mathbf g}\psi_f(t)\|_2
 \lesssim_\vartheta
 (\lambda\Lambda^2/M^2+K+\Lambda R/M+E^6\Lambda/M)\|f\|_2 .
$$
The two branches also preserve reality for
$f_-(\xi)=\overline{f_+(-\xi)}$ since
$\Phi_-(t,x,-\xi)=-\Phi_+(t,x,\xi)$. By (7.6),
$$
 dK\le\sqrt2 D+D^2,\qquad
 M^{-1}\int_I\Lambda R\,dt\lesssim\mathcal J,\qquad
 M^{-1}\int_I E^6\Lambda\,dt\le E^6D/M .
$$
Here Cauchy–Schwarz and $\int_I R^2\,dt\lesssim M\mathcal J$
give the middle inequality. The principal term
$\lambda\Lambda^2/M^2$ integrates to $(\lambda/M)\mathcal J$. As
$\lambda\ge M$, this proves
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \lesssim_\vartheta (D+(\lambda/M)\mathcal J)\|f\|_2 .
$$
The same bound holds on restrictions by positivity, including
arbitrary concentrations of $\Lambda$ on $I$.

## Checks and use in the later comparison

On a tilted plane $q=0$ one has $S=h=d\mathcal C=0$ even when
$\mathcal C\ne0$. All terms vanish. In the local parallel test
at $p=0$ with $F,A$ profiles of $x\cdot\omega-t$, the generator
in this direction annihilates both profiles and is flat. Thus
$S=\mathcal C=Vh=0$ and the error vanishes for this direction.

Two shortcuts would leave gaps. Estimating $d\mathcal C$ before
contracting with $V$ costs $\lambda\Lambda K/M^2$ in addition
to the desired principal size. For example, at the level of
the scalar budgets take $d=M=1$, $\Lambda$ a small constant
on the first two thirds of $I$ containing $t_*$ and decreasing
to $\lambda^{-1/2}$ on the last face. The extra cost grows as
$\sqrt\lambda K$ there while the target stays bounded. This
tests the inference from the budgets only. Also, (7.25) does
not supply nine spatial derivatives of the full error. At
$M=1$ a slice $F=\varepsilon\nu^{-2-\gamma}\chi_1(x)\sin(\nu x_1)$
with $\chi_1$ a fixed smooth compact cutoff equal to one on
a ball and $\partial_t F=0$ has bounded small slope in
$H^{1+\gamma}$ while $\|\partial_1^9 h_1\|_\infty$ grows
like $\varepsilon\nu^{8-\gamma}$ as $\nu\to\infty$. Keeping the
rough factors outside avoids any such requirement.

For the [transfer calculation](../tex/transfer.tex), use
the labels of the Cauchy lift at the arbitrary time $s$ in
§3 of that module, equations `eq:trf-curl` through `eq:trf-comparison`.
On the data band $[a,b']$ in scaled radius, $0<a<1/4$, $b'>4$,
take the radial profile equal to one on the band. By the split
in the transfer argument
the nontrivial case has $a\lambda|P|\ge1$. The data satisfy
$\|d_s\|_2\lesssim a^{-1}E_G(P)$. Assuming the matching estimate
on the card with $\eta_*\le a^2$, one obtains
$$
 \|f_s\|_2\lesssim a^{-2}E_G(P),\qquad
 \|D_{\rm band}^{-2}d_s\|_2\lesssim a^{-3}E_G(P).
$$
So the complement and the forcing on the original $I$ give
$$
 \|d\psi(s)-(w_1,\partial_xw_0)\|_2
 +\|\square_{\mathbf g}\psi\|_{L^1_I L^2_x}
 \lesssim_{\rm band} (E+D+(\lambda/M)\mathcal J) E_G(P),
$$
the first line of `eq:trf-comparison`. The source coefficient stays
independent of the band since $4/(a\lambda|P|)\le4$ before
the lift.

Indeed $d\psi$ is locally $C^1$ and
$\mathfrak L(d\psi)=(\square_{\mathbf g}\psi,0)$ exactly.
The $L^2_x$ norm of $d\psi$ at each time is bounded by $C_\vartheta\|f\|_2$
using the same column estimate on the three terms of
$\mathrm i\epsilon(Y+\mathcal C\,dh+h\,d\mathcal C)$ with
$dh,h$ left outside.
[§3 of the article](../publication/sections/energy.tex), (3.2),
then gives continuity and applies to $G_*-d\psi$ in either
direction from $s$. The full frame bound (2.13) controls this
current and both curl slots in the transfer argument. A bound
only on the symmetric deformation of $e_0$ would omit the other
frame derivatives. No evolution of a projected scalar is used.

In `eq:trf-residual` and `eq:trf-absorb`, small $\mathcal I(I)$
controls the energy factor and small $(\lambda/M)\mathcal J$
is needed to shrink the coefficient multiplying $E_G(P)$ after
choosing the piece count and band. The first remaining
observation inequality is
$\mathcal O_{P^\iota}(\Pi d\psi)\lesssim_{\rm band} W_\sigma E_G(P)$,
the second line of `eq:trf-comparison`. It needs the separate
angular and spacetime argument. The forcing calculation above
does not use that inequality or the trace inverse.
