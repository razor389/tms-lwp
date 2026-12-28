# D44 · Comparison at a time face

24 December 2026 · [Question](D44.md) · [Section 28](../review/D44.pdf#page=181) · [TeX](../tex/facecomparison.tex) · [Next calculation](D45.md)

## Result and hypotheses

[Propositions 28.1 and 28.2](../review/D44.pdf#page=181)
prove [(27.27)](../review/D44.pdf#page=180) and compare
the two norms at the midpoint. Work on the given smooth
graph of [§21](../review/D44.pdf#page=84) in normalized
harmonic coordinates. Assume $|p|\le A_1$, $Q_p\ge q_1>0$,
$0<|J|\le1$, $\mathcal I(J)=\int_J B^2\le1$,
$E=\sup_J\|q\|_{H^{4/3}}\le e_*$ and
$$
 0<\eta<1/16,\qquad
 \delta_{\rm t}=E(|\ell_0|+E)\le c\eta,\qquad
 \delta_p=E(|p|+E).
$$
For $j\ge1$ use $r=2^{-j}$, $d=\eta r$,
$D_j=\mathfrak d(r)$ from [(23.1)](../review/D44.pdf#page=104).
If $8d\le |J|$, take the positive sign on the earlier
closed half and the negative sign on the later closed half.
For $w_{ab}=\Theta(e_a,e_b)$ write $V_j^\iota=\mathcal T_j^\iota w$,
$U_j=\Psi_r w$ and $U_j^\iota(t)=\int k(b)U_j(t+\iota db)\,db$.
The spatial convolution $\Psi_r$ uses $\psi$ with zero integral.
Use positive norms in $L^2(dx)$, summing all ordered entries.

There is a common correction on each slice satisfying
[(28.21)](../review/D44.pdf#page=190),
$$
\begin{aligned}
 \sup_J(\|C_j\|_2+r\|\partial_x C_j\|_2)&\lesssim\delta_p D_j,\\
 \sup_{J^\iota}\|V_j^\iota-U_j^\iota-C_j\|_2&\lesssim\eta\delta_p D_j,\\
 \sup_{J^\iota}\|U_j^\iota-U_j\|_2&\lesssim\eta D_j .
\end{aligned}
$$
At the midpoint each field difference across signs costs
$C\eta D_j$. Each difference of norms costs $C\eta\delta_p D_j$,
including the square roots of the two stress masses by
[(28.4)](../review/D44.pdf#page=182). For $8d>|J|$ the same
two orders apply respectively to differences of $P_jw$
and of their norms at any two times. The time suprema
precede the square sum with weights $\mu_j^\sigma$.
By (28.6) one replaces $D_j$ by $H_\sigma$, uniformly
for $1/3\le\sigma\le7/8$. The sum of absolute mass
differences with weights $\mu_j^{2\sigma}$ costs
$C\eta\delta_p H_\sigma^2$. Constants depend on the
plane bounds, cutoffs and profiles.

## Derivation and failed estimates

1. The implication $\delta_{\rm t}\lesssim\eta\Rightarrow
   \delta_p\lesssim\eta$ fails on a fixed spatially tilted
   plane. Taking absolute values of the time profile
   difference alone can also lose $1/\eta$. Fix $P=(t,x)$
   and $z=y-x$. For $R=(t+\tau,y)$ use the time row
   $\zeta_\tau$ of the chord in [(28.11)](../review/D44.pdf#page=185).
   On the term with $w(t,y)$ integrate in time first.
   As $\tau$ goes from $0$ to $3\iota d$, $b=\iota\zeta_\tau/d$
   covers the support in $[1,2]$ once. The absolute Jacobian
   is $d/\lambda_\tau$, $\lambda_\tau=\partial_\tau\zeta_\tau
   =1+O(\delta_{\rm t})$. Use the volume $\varrho\,ds\,dy$
   once. Replacing $\varrho f(Z_\tau/r)/\lambda_\tau$
   by its value at $\tau=0$ costs $C(\eta\delta_p+\beta_t(y))$,
   $\|\beta_t\|_2\lesssim d\delta_p$ by
   [(28.15)](../review/D44.pdf#page=186). Recompute the
   quotient so both kernels have zero integral. Use
   Cauchy–Schwarz for $\beta_t$ and the translation
   estimate at fixed $z$. This gives $C_{\rm sp}$ in
   [(28.16)](../review/D44.pdf#page=187).

2. On each full column put $\mathcal D=\mathrm i A(D_x)$
   with $A(\xi)$ real symmetric, $A(\xi)(h,v)=(\xi\cdot v,h\xi)$.
   Solving the signed divergence and the $0i$ curl equations
   with both connection slots gives
   $\mathcal R=\partial_t w-\mathcal D w=C^i\partial_i w+G w$,
   $\|C^i\|_\infty+\|\partial_x C^i\|_2\lesssim\delta_p$,
   $\|G\|_2\lesssim E^2$. In [Lemma 28.3](../review/D44.pdf#page=183)
   the bounds for testing $\partial_t w,\mathcal R$ are
   $M r^{-1}D_j$ and $M\delta_p r^{-1}D_j$ up to constants.
   The derivative on the upper spatial tail is moved onto
   the coefficients and kernel. The $L^1$ to $L^2$ kernel
   cost is $O(r^{-1})$ even at low output. The kernel
   condition includes Schwartz projections.

3. For $w(t+\tau,y)-w(t,y)$ hold the test at the original
   endpoints. With $S=\zeta_0$ replace [(28.17)](../review/D44.pdf#page=188)
   by $K_\tau^*=(k(\iota(\tau+S)/d)-k(\iota\tau/d))\psi(z/r)$
   at cost $C\eta\delta_p D_j$. The derivative of
   $(\zeta_\tau-\tau-S)/d$ in $y$ is controlled by the
   time difference of $q_{\rm sp}$ divided by $d$ times
   $\mathsf b^0$. Its $L^2$ norm is $O(\delta_{\rm t})$.
   The test sizes for $K_\tau^*$ and its spatial derivative
   are $O(\delta_{\rm t}/\eta)$ and $O(\delta_{\rm t}/d)$
   by [(28.13)](../review/D44.pdf#page=185). In
   [(28.18)](../review/D44.pdf#page=189) the residual and
   the iterated time integral together cost at most
   $C(\delta_{\rm t}/\eta)(\eta\delta_p+\eta^2)D_j$.
   One integration by parts in $y$ suffices for the latter.
   The first moment $\int\tau K_\tau^*\,d\tau/d=-S\psi(z/r)$
   is independent of the sign. This gives $C_{\rm t}$ and
   $C_j=C_{\rm sp}+C_{\rm t}$. Both kernels have zero mass
   after moving the derivative off $w$. Differentiate at
   fixed $y$ before subtracting $w(t,x)$.

4. The two multipliers $M_j^\iota=\int k(b)\exp(\mathrm i\iota db A)\,db$
   have conjugate eigenvalues in the same orthonormal basis,
   including the zero mode of $A$. Duhamel and
   $\|(I-M_j^\iota)C_j\|_2\le 2d\|\partial_x C_j\|_2$
   give [(28.24)](../review/D44.pdf#page=191) with the
   common input $U_j+C_j$. This avoids dividing by a
   possibly vanishing output. For the stress, the matrix
   at the common center is $I_3/2+O(\delta_p)$.
   Use [(28.25)](../review/D44.pdf#page=192) and coercivity,
   treating two zero fields separately. Comparing each
   correction separately by its norm would lose the factor
   $\eta$ at the midpoint.

## Tests on exact smooth graphs

Use $j=1$, $J=[-4d,4d]$ and fixed real Schwartz data
with compact Fourier support, scaled by $a$.
[Section 21.4](../review/D44.pdf#page=88) supplies smooth
graphs with $E\simeq D_j\simeq H_\sigma\simeq a$,
$\mathcal I(J)\lesssim da^2$ and $Q\ge Q_p/2$.
The periodic means below are realized with a broad
Schwartz envelope fixed before reducing $a,\eta$.
Expansion in signed length through one derivative avoids
an inverse thickness in the error.

- [Pure time displacement](../review/D44.pdf#page=194).
  On the horizontal plane take zero height and velocity
  supported in $2<r|\xi|<3$ away from $\xi_1=0$, $a=\eta^2$.
  The field loss is attained. Equal height and velocity
  give a difference of order $\eta D_j$ even for the
  norms of the $11$ entry. The complete column comparison
  with $U_j$ has a separate $\eta^2 D_j$ loss from the
  positive variance of $k$.
- [Proposition 28.4](../review/D44.pdf#page=195).
  On each fixed plane the full array tests attain both
  $\delta_p D_j$ for the gap between graph and flat norms
  at either sign and $\eta\delta_p D_j$ across signs for
  each pair of norms. For $p\ne0$ the two harmonics in
  [(28.33)](../review/D44.pdf#page=198) distinguish transport
  at the center from transport under the average. In the
  purely spatial case $a=c_1\sqrt{\eta}$ permits
  $\delta_p/\eta\to\infty$.
- [Horizontal stress test](../review/D44.pdf#page=200).
  Write $df=A\,dS+B\,d\underline S$ with $S=x^1+t$,
  $\underline S=x^1-t$. With signature $(-,+,+)$ the
  contraction is $4AB$, giving $\varrho=1+2a^2 AB+O(a^4)$.
  The density cancels the corresponding cubic residual
  and the quotient contributes at the leading order.
  [(28.41)](../review/D44.pdf#page=203) gives a nonzero
  mass derivative. The stress lower bound is proved only
  for $p=0$. These tests concern the comparison estimates
  and give no obstruction to well-posedness at lower regularity.

## Independent review and checks

Three independent AI derivations treated the kernels, the
evolution of the columns and the tilted tests. Three fresh
AI referee passes checked the upper estimates, the pure
and tilted tests and the horizontal calculation. The
review supported the estimates under the local hypotheses.
The draft now specifies skew-adjointness of $\mathcal D$,
restricts the evenness assertion to the coordinate frame
matrices and corrects a sign in the displayed contraction
to $+4AB$. The subsequent density calculation already used
the positive sign. No new external estimate was used.

A [finite check](../tools/check.py) detected a missing
higher order contribution in the auxiliary check of the
stress mean. In the notation of (28.39)–(28.41), after
division by $4m_1K_0\gamma_1^2$, the graph contribution
to the coefficient of $a^4$ in the signed length derivative
is $16n_2(1+2\epsilon^2)+8\epsilon$. The fixed center adds
$-(1+4\epsilon+2\epsilon^2)$. Their sum is
$$
 (16n_2-1)(1+2\epsilon^2)+4\epsilon .
$$
The last summand had been omitted in the auxiliary formula.
The independent recalculation agrees with the corrected
test. Since $K_0=\epsilon\lambda^3/8$, the extra term
is within the $O(\epsilon^2)$ remainder in (28.41).

The [204-page PDF](../review/D44.pdf) was printed from
the [offline reader](../review/D44.html). All 198 earlier
section and subsection starts and all 42 new equation
locations were checked. Native LaTeX compilation remains
untested. Human verification is pending.

## First remaining estimate

[D45](D45.md) starts with [(28.42)](../review/D44.pdf#page=204).
For either face $t_0$ prove
$$
 W_\sigma\lesssim \|q(t_0)\|_{H^{1+\sigma}}
         +(\delta_p+\mathcal I(J)^{1/2})H_\sigma .
$$
The variation of the mass on each half is available in
[(27.6)](../review/D44.pdf#page=166). Reconstruction,
absorption and subdivision remain to be combined with
the midpoint bound. Control of the integrated norm from
the data and the rough data argument are further steps.
