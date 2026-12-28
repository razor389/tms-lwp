# L47 · Independent fixed-time operator and box summation

26 December 2026 · Analyst calculation for [L47](L47.md)

**Verdict.** On the smooth graphs and intervals below all three bounds in L47 follow. The box argument spends four frequency derivatives and five derivatives in eight independent box variables. The sum of the Fourier coefficients has to be estimated at each frequency before integration. The argument estimates the entire output of an operator with one input annulus.

## Inputs and conventions

I used the partial manuscript of 26 December 2026 in [publication-05-final](../review/2026-12-26-publication-05-final/main.tex), the statements on the card and elementary Fourier analysis. The notation package is the 21 December 2026 version of [krs.sty](../../tex/krs.sty). Precise locators in that copy follow.

- §1, `sections/theorem.tex` lines 26–45, unitary Fourier transform and `eq:blocks`. The target for the later time integration is in `sections/introduction.tex` lines 130–155.
- §2, `sections/geometry.tex` lines 35–78 and 154–180, `eq:chart`, `eq:coefficients`, `eq:slices`, `eq:smooth-class`, `eq:frame-sizes`.
- §7, `sections/rays.tex` lines 12–33 and 78–110 for the cutoff, smallness and launch, lines 139–178 for `eq:optical-fields`, `eq:ray-norm`, `eq:ray-estimates`, lines 426–466 for the two signs, height correction and vertical derivatives, lines 566–572 for the superposition issue.

The SHA-256 of `sections/rays.tex` is
`bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77`.
This is an independent derivation from the specified statements. Fresh review of the integrated §8 is separate.

Take $|p|\le A_1$, $Q_p\ge q_1>0$ and the chart $C_p$ of §2 preserving the physical time slices. All operators act on one such slice in $x$ with measure $dx$. At fixed physical time the spatial Jacobian is $\det D_p$, bounded above and below uniformly. Keep the shift. The graph is exact and smooth with $q=dF\in C(J,H^\infty)$, $0<|J|\le1$, $E=\sup_J\|q\|_{H^{1+\gamma}}$, $2/3\le\gamma\le3/4$. Use the §7 family on $I\subset J$ of length $d>0$ with
$$
 M=2^k\ge1,\quad \lambda=2^j\ge\max(2,M),\quad
 \mathcal P_M=1+Md,\quad M\mathcal P_M\le C_0\lambda,\quad
 D=(Md\mathcal J)^{1/2}.
$$
Take $E,D$ sufficiently small and keep the same interior $t_*$ and original parameters on restrictions. Constants may depend on the plane bounds, fixed cutoffs, annulus and $C_0$. There is no smallness hypothesis on $(\lambda/M)\mathcal J$. Fix any $t\in I$ and either $\epsilon=\pm1$. Suppress these labels and write $\rho=|\xi|$, $C=\epsilon\rho c(t,x,\epsilon\xi/\rho)$, $\Phi=\Psi+hC$, $\Phi_s=x\cdot\xi+s(\Phi-x\cdot\xi)$ for $0\le s\le1$.

Use $[\cdot]_l$ for the L47 amplitude seminorm with all derivatives through total order $l$ in
$$
 \mathscr X=(M^{-1}\partial_x,M^{-1}\partial_y,\partial_z,\partial_w),
 \qquad \mathscr D=M\partial_\xi ,
$$
omitting absent variables. Use $|\cdot|_{l,\Box}$ for the same bound with $\mathscr X$ alone. The real variables $z,w$ are independent in $[-2,2]$ until evaluation. Annular amplitudes are smooth and supported in $a\lambda\le\rho\le b_0\lambda$ with fixed $0<a<b_0<\infty$.

Write $U_s[\sigma]$ for synthesis with phase $\Phi_s$, factor $(2\pi)^{-3/2}$ and amplitude $\sigma(x,z_x,\xi)$, and $\mathcal K_s[B]$ for the paired kernel on the card. We show
$$
 \begin{aligned}
 \|\mathcal K_s[B]\|_{L^2_x\to L^2_x}&\lesssim [B]_9,\\
 \|U_s[\sigma]\|_{L^2_\xi\to L^2_x}&\lesssim[\sigma]_9,\\
 \|\mathcal K_s[G(\xi/\lambda)]-G(D_x/\lambda)\|_{2\to2}
 &\lesssim(D+\tau)\|G\|_{C^{10}},\qquad D_x=-\mathrm i\partial_x .
 \end{aligned}
$$

### First test by Hölder

For an annular cap of radius $\theta\le1$ on $\mathbb S^2$, $d\xi=\rho^2d\rho\,d\omega$ gives
$$
 \|U_s[\sigma]f_{\rm cap}\|_\infty
 \lesssim\lambda^{3/2}\theta\|\sigma\|_\infty\|f_{\rm cap}\|_2 .
$$
On a plane, with amplitude one on the support, take the normalized cap indicator times the conjugate phase at a chosen point. This realizes the power there. Summing $O(\theta^{-2})$ disjoint caps by Cauchy–Schwarz loses $\theta^{-1}$. Hölder on a cube of side $M^{-1}$ then costs $(\lambda/M)^{3/2}$, unbounded in the permitted range. No time exponent helps at a single fixed time. The proof below uses the full sphere. For a common amplitude one may sum the inputs to the proved $L^2$ bound by disjointness or bounded overlap, with no output orthogonality assumed. There is no characteristic flux in either representation here. Both are slice operators, with no second wave or restriction to an optical sheet.

## Height and coarse jets

The Fourier transform of the tail $h=(1-\mathsf S_k)F$ vanishes on $\rho\le M$. Off zero, recover $\widehat F$ from $\widehat q_{\rm sp}$ by inverting the spatial gradient. The cutoff annihilates distributions supported at zero. Thus
$$
 \begin{aligned}
 \tau&=(2\pi)^{-3/2}\int(M+|\zeta|)|\widehat h(\zeta)|\,d\zeta\\
 &\lesssim \int_{|\zeta|\ge M}|\widehat q_{\rm sp}(\zeta)|\,d\zeta
 \lesssim E\left(\int_M^\infty r^{-2\gamma}\,dr\right)^{1/2}
 \lesssim E M^{1/2-\gamma}.
 \end{aligned}
$$
This includes the ball $M=1$. In particular $M\|h\|_\infty+\|\partial_x h\|_\infty\le\tau$. Set $z_x=Mh(x)/\tau$, or $0$ when $\tau=0$. Then $|z_x|\le1$. No spatial derivative will be taken on this normalized height.

For $\xi\ne0$ put $\mathfrak p=\partial_x\Psi-\xi$ and regard spatial derivatives of scalar functions here as columns. The following jets hold with every fixed number of scaled derivatives $(M^{-1}\partial_x,(\lambda/\mathcal P_M)\partial_\xi)$ on the annulus,
$$
 \lambda^{-1}|\mathfrak p|+|\partial_\xi\mathfrak p|\lesssim D,\qquad
 \lambda^{-1}|C|+|\partial_\xi C|\lesssim1 .
$$
Indeed $\partial_{\xi_i}\mathfrak p_j=\mathcal Z_{ij}-\delta_{ij}$ with the indices as in §7. Also $C=\epsilon\mathcal C(t,x,\epsilon\xi)$ by homogeneity, so $\partial_{\xi_i}C=(\partial_{\eta_i}\mathcal C)(t,x,\epsilon\xi)$. Both signs cancel in these first derivatives. Scale $\eta=\epsilon\xi/\lambda$ in the §7 bounds. Euler's identity recovers the degree-one quantities. One further $M^{-1}\partial_x$ on the $C$ estimates is allowed. On the annulus the same bounds hold with $\mathscr D$ since $M\mathcal P_M/\lambda\le C_0$. With only scaled spatial derivatives the bounds with $\lambda$ replaced by $\rho$ are valid on all $\xi\ne0$. In particular these bounds do not charge $\mathcal P_M$ for the first frequency derivative.

## The chord and divergence

Write $X=x-y$, $\overline f=\int_0^1 f(y+\theta X)\,d\theta$ for fixed frequency, and $H_{\rm av}=\overline{\partial_x h}$. Define
$$
 R_0=\overline{\mathfrak p}+\frac{\tau z}{M}\overline{\partial_x C},\qquad
 R_c=R_0+C(y,\xi)H_{\rm av},\qquad \kappa_s=\xi+s R_c .
$$
At $z=z_x$ we have $\Phi_s(x,\xi)-\Phi_s(y,\xi)=X\cdot\kappa_s$. This uses $h(x)(C(x)-C(y))+C(y)(h(x)-h(y))$. In this calculation $H_{\rm av}$ is a free vector until evaluation. The frequency matrix has rows indexed by components of $\kappa_s$,
$$
 (\mathsf J_s)_{ji}=\partial_{\xi_i}(\kappa_s)_j
 =\delta_{ji}+s\left(
 \overline{\partial_{\xi_i}\mathfrak p_j}
 +\frac{\tau z}{M}\overline{\partial_{x_j}\partial_{\xi_i}C}
 +(H_{\rm av})_j\,\partial_{\xi_i}C(y,\xi)\right).
$$
In particular $\partial_s\kappa_s=R_c$. At actual heights and average, $|\mathsf J_s-I_3|\lesssim D+\tau$ and $|R_c|\lesssim(D+\tau)\rho$ everywhere away from zero. The determinant is positive. Extending by zero at the frequency origin, $\kappa_s-\xi$ is Lipschitz with small constant by integration on segments, splitting at zero if needed. Even global inversion follows by contraction, though no change of frequency is needed.

Let $\mathsf A_s=\operatorname{cof}\mathsf J_s$ denote the matrix of signed minors, and $F_s^{\rm div}=\mathsf A_s^T R_c$. Each component $(F_s^{\rm div})_i$ is the determinant obtained on replacing column $i$ of $\mathsf J_s$ by $R_c$. Every column of either determinant has a smooth part and a scalar times the **same** vector $H_{\rm av}$. Choosing this vector twice gives zero, including in the minors with the same rows removed. Thus $\det\mathsf J_s$, every cofactor and the entire flux are affine in $H_{\rm av}$.

Write $\delta_*=D+\tau$. In $1-\det\mathsf J_s$ and $F_s^{\rm div}/\rho$ the constant coefficients have $|\cdot|_{5,\Box}\lesssim\delta_*$ and each coefficient of $(H_{\rm av})_j$ has $|\cdot|_{5,\Box}\lesssim1$, uniformly on all nonzero frequencies. The same assertions hold for $[\cdot]_9$ on the fixed annulus. Indeed $R_0/\rho,\partial_\xi R_0$ have the first size, $C(y,\xi)/\rho,\partial_\xi C(y,\xi)$ the second. Segment derivatives introduce only $\theta,1-\theta$ before the scaled spatial derivatives. Apply the product rule to the determinants before evaluation. No derivative hits $H_{\rm av}$.

The mixed frequency partials of $\kappa_s$ commute, so $\sum_i\partial_{\xi_i}(\mathsf A_s)_{ji}=0$ by cancellation of paired terms in each row of signed minors. Using $\mathsf J_s\mathsf A_s^T=(\det\mathsf J_s)I_3$ gives
$$
 \partial_s\!\left(e^{\mathrm i X\cdot\kappa_s}\det\mathsf J_s\right)
 =\operatorname{div}_\xi\!\left(e^{\mathrm i X\cdot\kappa_s} F_s^{\rm div}\right).
$$
The derivative on the exponential on the right gives $\mathrm i X\cdot R_c\det\mathsf J_s$, with the exponential understood. The other term is $\sum_{ji}(\mathsf A_s)_{ji}\partial_{\xi_i}(R_c)_j=\partial_s\det\mathsf J_s$. In particular replacing $\mathsf A_s^T$ by $\mathsf A_s$ would fail even for a shear $R_c=\varepsilon\xi_2 e_1$.

For a weight $a(\xi)$, integration gives the kernel identity after evaluating heights and average,
$$
 \mathcal K_s[a]-\mathcal K_0[a]
 =\mathcal K_s[a(1-\det\mathsf J_s)]
 -\int_0^s\mathcal K_\alpha[\partial_\xi a\cdot F_\alpha^{\rm div}]\,d\alpha .
 \tag{1}
$$
We use it for compact annular $a$ and for
$$
 \mathscr W(\xi)=(1+\rho^2/\lambda^2)^{-2},\qquad
 \rho|\partial_\xi\mathscr W|\le4\mathscr W,\qquad
 \int\mathscr W\,d\xi\simeq\lambda^3 .
$$
For the latter integrate first between radii $r,R$ and in $\alpha$. The two boundary terms are $O(\delta_* r^3)$ and $O(\delta_*\lambda^4/R)$ as $r\downarrow0$, $R\uparrow\infty$. All bulk terms in (1) are bounded by a constant times $\mathscr W$ under the frequency integral. This argument avoids differentiating an untruncated integral against $\rho\mathscr W$, which is not integrable in dimension three.

## A finite local norm and the two Fourier sums

Tile by $Q_m=M^{-1}(m+[-1/2,1/2)^3)$, $m\in\mathbb Z^3$, and let $1_m$ be its indicator. Put
$$
 \mathfrak A=\sup_{m,\ 0\le s\le1}
 \|1_m U_s[\sqrt{\mathscr W}]\|_{2\to2}^2
 \le (2\pi)^{-3}M^{-3}\int\mathscr W\,d\xi
 \lesssim(\lambda/M)^3<\infty .
$$
This is a Hilbert–Schmidt bound for each fixed pair of scales before any absorption. The heights in the phases are the actual ones. We claim for every pair of indices
$$
 \|1_m\mathcal K_s[\mathscr W a]1_n\|_{2\to2}
 \lesssim \mathfrak A\,|a|_{5,\Box}.
 \tag{2}
$$
The right side need only use enlarged boxes. The amplitude may be merely measurable in $\xi$.

Use the two groups of variables $(Mx-m,z)$, $(My-n,w)$ in dimension four each. Multiply by fixed cutoffs equal to one on the required boxes and $|z|,|w|\le1$, with support inside $(-3/2,3/2)^4$ in each group. Extend periodically with period four. For Fourier coefficients $a_{\nu\mu}(\xi)$, $\nu,\mu\in\mathbb Z^4$, Plancherel at each $\xi$ gives
$$
 \sum_{\nu,\mu}\langle(\nu,\mu)\rangle^{10}|a_{\nu\mu}(\xi)|^2
 \lesssim |a|_{5,\Box}^2,\qquad
 \langle v\rangle=(1+|v|^2)^{1/2}.
$$
The series converges absolutely since $10>8$. This permits insertion in the localized kernel by integrability of $\mathscr W$. Evaluate $z=z_x,w=z_y$. The two Fourier factors are unit modulus functions $e_\nu(x)$ and $e_\mu(y)$ on the respective cubes.

For the pairing against $f$ on $Q_m$ with input $g$ on $Q_n$, write
$$
 f_\nu=(1_m U_s[\sqrt{\mathscr W}])^*(\overline{e_\nu} f),\qquad
 g_\mu=(1_n U_s[\sqrt{\mathscr W}])^*(e_\mu g).
$$
The form is the integral of $\sum_{\nu,\mu}a_{\nu\mu}(\xi)\overline{f_\nu(\xi)}g_\mu(\xi)$. Cauchy–Schwarz at fixed $\xi$ and
$\langle(\nu,\mu)\rangle^{-10}\le\langle\nu\rangle^{-5}\langle\mu\rangle^{-5}$
bound its absolute integrand by
$$
 C|a|_{5,\Box}
 \left(\sum_\nu\langle\nu\rangle^{-5}|f_\nu|^2\right)^{1/2}
 \left(\sum_\mu\langle\mu\rangle^{-5}|g_\mu|^2\right)^{1/2}.
$$
Now use Cauchy–Schwarz in $\xi$, the definition of $\mathfrak A$ and $\sum_{\mathbb Z^4}\langle\nu\rangle^{-5}<\infty$. This proves (2). The same test at four box derivatives would leave a logarithm. One cannot replace the pointwise argument by $\sum_{\nu,\mu}\sup_\xi|a_{\nu\mu}(\xi)|\lesssim |a|_{5,\Box}$. For example on a torus assign one character of size $\langle(\nu,\mu)\rangle^{-5}$ to each of finitely many disjoint frequency regions, with smooth bumps of disjoint supports. The five box derivatives are bounded and the proposed sum diverges along increasing finite sets.

The average has the exact representation
$$
 (H_{\rm av})_j=(2\pi)^{-3/2}
 \int_0^1\!\int \mathrm i\zeta_j\widehat h(\zeta)
 e^{\mathrm i\theta x\cdot\zeta}
 e^{\mathrm i(1-\theta)y\cdot\zeta}\,d\zeta\,d\theta .
 \tag{3}
$$
It is a superposition of products of two unitary multiplications with total variation at most $\tau$. They commute with the box indicators. Thus inserting $(H_{\rm av})_j$ outside a smooth amplitude in (2) costs at most $\tau$ times that bound. This argument also applies to any global paired bound below by testing compactly supported functions first.

On $Q_m\times Q_m$, apply (1) with $a=\mathscr W$. The left operator before subtracting the flat part is exactly the composition of $1_m U_s[\sqrt{\mathscr W}]$ with its adjoint. The flat part has norm at most one by Fourier inversion. Divide the remaining amplitudes by $\mathscr W$, using $\rho|\partial_\xi\mathscr W|/\mathscr W\le4$ and the affine coefficient estimates. Equations (2) and (3) give
$$
 \mathfrak A\le 1+C(D+\tau)\mathfrak A .
$$
The coefficient is at most $1/2$ for sufficiently small $E,D$, so $\mathfrak A\le2$. This is absorption of a finite quantity, uniform in the scales.

## Separated cubes and exhaustion

For $|m-n|\le20$, use (2) with $a=B/\mathscr W$, which has $|a|_{5,\Box}\lesssim[B]_9$ on its support. For $l=|m-n|>20$ keep independent heights in
$$
 \begin{aligned}
 \varphi_s&=X\cdot\xi+s\left(\Psi(x,\xi)-\Psi(y,\xi)-X\cdot\xi
 +\frac{\tau}{M}(z C(x,\xi)-w C(y,\xi))\right),\\
 F_{\rm sep}&=\frac{M}{l}\partial_\xi\varphi_s .
 \end{aligned}
$$
On the enlarged boxes $|X|\simeq l/M$. By the mixed jets,
$$
 \left|F_{\rm sep}-\frac{M}{l}X\right|\lesssim D+\tau/l ,
 \qquad |F_{\rm sep}|\simeq1 .
$$
All derivatives $\mathscr X^\alpha\mathscr D^\beta F_{\rm sep}$ for $|\alpha|\le5,\ |\beta|\le4$ are uniformly bounded on the annulus. For the coarse phase difference use $\partial_\xi(\Psi(x)-\Psi(y)-X\cdot\xi)=(\partial_\xi\overline{\mathfrak p})^T X$ in matrix notation with rows indexed by components of $\mathfrak p$. A scaled derivative on $X$ costs $M^{-1}$. For the two height terms use the unscaled first frequency derivative of $C$ and $|z|,|w|\le2$. This estimate never uses closeness of the independent heights. The restriction to separated boxes matters here.

The operator
$$
 \mathscr L=\frac1{\mathrm i l}\frac{F_{\rm sep}}{|F_{\rm sep}|^2}\cdot\mathscr D
$$
fixes $e^{\mathrm i\varphi_s}$. Four integrations by parts move its formal transpose, with the divergence on the whole product, to $B$. There are no boundaries since $B$ is smooth with compact annular support. The resulting amplitude $B_4$ satisfies $|B_4|_{5,\Box}\lesssim l^{-4}[B]_9$ on the enlarged boxes. At most four $\mathscr D$ and five $\mathscr X$ derivatives fall on $B$ in total. Evaluate the heights and apply (2) with $a=B_4/\mathscr W$. Combining both ranges gives
$$
 \|1_m\mathcal K_s[B]1_n\|_{2\to2}
 \lesssim\langle m-n\rangle^{-4}[B]_9 .
$$
On a dyadic shell of radius $R\ge1$ the sum of this weight is $O(R^{-1})$ in three dimensions. Three integrations by parts would leave a logarithm by this test. For finite unions of cubes apply the triangle inequality on each output cube, then convolution by this $\ell^1(\mathbb Z^3)$ sequence on the $\ell^2$ sequence of input norms. The bounds are independent of both finite unions. Exhaust the outputs for compactly supported inputs and use density in the input. This defines the global paired operator and agrees with its kernel on compact tests.

For a finite union of output cubes the restricted synthesis operator is Hilbert–Schmidt. Its product with its adjoint is the correspondingly restricted paired operator with amplitude $\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$ of seminorm at most $C[\sigma]_9^2$. Exhaust the outputs for each $f\in L^2_\xi$ using monotone convergence of the squared norms. This proves the synthesis estimate without a prior global boundedness assumption. Low spatial outputs are retained. Both signs are covered separately and a sum of two signs costs at most the two-input Cauchy–Schwarz constant.

## Multiplier comparison and tests

Use (1) afresh with $a=G(\xi/\lambda)$. The flat kernel is exactly $G(D_x/\lambda)$. The constant and linear coefficients in the two error amplitudes have $[\cdot]_9$ at most $C\delta_*\|G\|_{C^{10}}$ and $C\|G\|_{C^{10}}$, respectively. In the second term pair $F_\alpha^{\rm div}/\rho$ with $\rho\partial_\xi G(\xi/\lambda)$, whose nine scaled derivatives cost at most the indicated ten profile derivatives since $M/\lambda\le1$. Apply the global paired bound and (3), then integrate over $0\le\alpha\le s$. This proves the comparison, with no inverse determinant in the amplitude.

On every affine plane $q=0$, the additive time term in $\Psi$ cancels in the paired phase for either sign, and (1) has zero remainder. For a separate slice test take a nonzero purely spatial tilt, $M=1$, and launch data $F=\alpha f$, $\partial_t F=0$ with real Schwartz $f$, $\operatorname{supp}\widehat f\subset\{3<|\zeta|<4\}$ and $f(0)>0$. For small $\alpha$ the slice is uniformly timelike, $v=0$, $h=\alpha f$, $C=\ell_{\rm sp}\cdot\xi$. At launch $\lambda\|h\|_\infty$ grows with $\lambda$. Take a fixed Fourier bump translated to $\lambda\omega_0$ with $\ell_{\rm sp}\cdot\omega_0\ne0$, and an annular cutoff equal to one there in rescaled variables. If the original inverse transform is $g$ with $fg\ne0$, the first term of positive degree in the Taylor expansion of the correction has output norm
$$
 \alpha\|f(\lambda(\ell_{\rm sp}\cdot\omega_0)g
          +\ell_{\rm sp}\cdot D_x g)\|_2
 \gtrsim\alpha\lambda
$$
for large $\lambda$. This rules out a uniform absolute Taylor bound from the slice sizes. The full exponential at launch acts by composition with $x\mapsto x+h(x)\ell_{\rm sp}$, uniformly invertible for small $\alpha$. This test is confined to the data slice and makes no existence assertion for a time interval.

**First step beyond this report.** The comparison estimates an annular multiplier. A two-sign inverse matching the value and time derivative on the chosen launch slice still needs proof. The first integrated superposition estimate left open here, in the notation of §1, is
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \ \lesssim\ \left(D+\frac{\lambda}{M}\mathcal J\right)
 \left(\sum_{\epsilon=\pm1}\|f_\epsilon\|_2^2\right)^{1/2}.
$$
It requires a decomposition of the actual error amplitudes. The scalar bounds of §7 alone give no nine scaled spatial derivatives of the full tail. No assertion on that step, a subsequent time sum or the endpoint follows from the fixed-time result alone.
