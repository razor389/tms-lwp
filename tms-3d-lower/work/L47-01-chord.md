# L47.01 · Fixed-time superpositions and the spatial chord

26 December 2026 · Independent calculation for [L47, lines 9–37](L47.md). Review by a fresh reader is pending.

## Inputs and claim

All article locators below refer to the [26 December 2026 partial manuscript](../review/2026-12-26-publication-05-final/main.tex) in review/2026-12-26-publication-05-final, with [krs.sty](../../tex/krs.sty) dated 21 December. I used the following parts of that edition and elementary calculus, Fourier analysis and Hilbert space facts.

* [§1, theorem.tex, 28–47](../review/2026-12-26-publication-05-final/sections/theorem.tex) fixes the projections and unitary transform. [introduction.tex, 106–161](../review/2026-12-26-publication-05-final/sections/introduction.tex) specifies the intended wave and time costs. Its projected conclusions are targets.
* [§2, geometry.tex, 21–78, 95–115, 156–178](../review/2026-12-26-publication-05-final/sections/geometry.tex) gives the chart, margin, equation and smooth class.
* [§7, rays.tex](../review/2026-12-26-publication-05-final/sections/rays.tex), SHA256 bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77. Use Lemma 18 and lines 21–111 for the scales, lines 115–197 and Proposition 19 for the coarse jets, lines 391–454 for signs and restriction, Lemma 20 and lines 456–572 for the height correction and the single-wave errors.

Work on a smooth exact graph with $|p|\le A_1$, $Q_p\ge q_1>0$, in the fixed chart $C_p$ of §2. This preserves the physical slices. We use $dx$ and $d\xi$, with $d\xi=\rho^2d\rho\,d\omega$. The physical spatial Jacobian on a slice is $\det D_p$, uniformly comparable to one. The exact and smoothed metrics are $\mathbf g_q,\mathbf g_v$, $q=dF$, $v=dA$, $A=\mathsf S_k F$, $h=F-A$. Both enjoy $Q(P(\cdot))\ge 3Q_p/4$. On $J$ of normalized length at most one, assume $q\in C(J,H^\infty)$, $5/3\le r=1+\gamma\le7/4$, $E=\sup_J\|q(t)\|_{H^r}$ small.

Fix $I\subset J$ closed of length $d>0$ and use
$$
\begin{gathered}
 M=2^k\ge1,\qquad \lambda=2^j\ge\max(2,M),\qquad
 \mathcal P_M=1+Md,\qquad M\mathcal P_M\le C_0\lambda,\\
 \Lambda=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty,\qquad
 \mathcal J=M^{-1}\int_I\Lambda^2dt,\qquad
 D=\sqrt{Md\mathcal J}\ll1,\\
 U=M^2d/\lambda,\qquad \mathcal V=(\lambda/M)\mathcal J,\qquad
 D^2=U\mathcal V.
\end{gathered}
$$
No separate smallness of $\mathcal V$ or $\mathcal I(q,I)$ is needed here. Keep the common $t_*$ with $d\Lambda(t_*)^2\le2M\mathcal J$, $K=\Lambda(t_*)+M\mathcal J$, $R(t)=K+\Lambda(t)$, and all original parameters on restrictions. The aperture $\theta=\min(1,(\lambda d)^{-1/2})$ has transverse radius $(\lambda\theta)^{-1}=\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$ and $\theta\mathcal P_M\le1+\sqrt{C_0}$. The fixed-time proof uses the entire sphere.

Use the symbols $\tau,z_x,\Phi_s,\mathcal K_s$ of L47. Here $\tau$ is the height-tail norm, $s\in[0,1]$ the interpolation parameter. Denote the single integral on line 18 of the card by $\mathcal T_s[\sigma]f$. For smooth amplitudes supported in a fixed compact annulus of $\xi/\lambda$, and $G$ supported in the same annulus in its argument, I obtain
$$
\begin{aligned}
 \|\mathcal K_s[B]\|_{L^2_x\to L^2_x}&\lesssim[B]_9,\\
 \|\mathcal T_s[\sigma]\|_{L^2_\xi\to L^2_x}&\lesssim[\sigma]_9,\\
 \|\mathcal K_s[G(\xi/\lambda)]-G(D_x/\lambda)\|_{L^2_x\to L^2_x}
 &\lesssim (D+\tau)\|G\|_{C^{10}}.
\end{aligned} \tag{1}
$$
Brackets here sum suprema through the indicated **total** order in $M^{-1}\partial_{x,y},\partial_z,\partial_w,M\partial_\xi$ before evaluating $z=z_x,w=z_y$, on $|z|,|w|\le2$, dropping unused variables. Constants can depend on $A_1,q_1$, fixed profiles, annulus, $C_0$ and indicated derivative orders. The smallness thresholds for $E,D$ are uniform in the frequencies. All three estimates hold on each slice, either sign, including both faces, with the complete spatial output.

## Coarse jets, orientation and tail

With $\rho=|\xi|$, $\omega=\epsilon\xi/\rho$, $\epsilon=\pm1$, use
$$
 \Psi=\epsilon\mathcal U(t,x,\epsilon\xi),\qquad
 C=\epsilon\mathcal C(t,x,\epsilon\xi)=\epsilon\rho c(t,x,\omega),
 \qquad \Phi=\Psi+hC .
$$
For $\mathcal U$ at $\omega$ the affine generator is $L'_v=H_vdu$, $b_v^{-1}=-T_vu$, $L_v=b_v L'_v=T_v+N_v$. The time component of $H_v d\Psi$ has sign $\epsilon$. By §7 the correction to $d\Psi/\rho$ is $O(\Lambda/M)$ and the metric perturbation $H_q-H_v$ is $O(\Lambda/M)$, so the time sign persists at $s=1$ even though the corrected phase may fail the eikonal equation. Both $\Psi$ start at $x\cdot\xi$. The chain rule cancels the two signs in
$$
 \partial_{\xi_i}\partial_{x_j}\Psi=\mathcal Z_{ij}(t,x,\omega),\qquad
 \partial_{\xi_i} C=\partial_{\eta_i}\mathcal C(t,x,\omega).
$$

Write $|\,\cdot\,|_{l,\mu}$ for the same jets as the brackets with $M\partial_\xi$ replaced by $(\mu/\mathcal P_M)\partial_\xi$ on $|\xi|\simeq\mu$, for any $\mu>0$. By homogeneity apply Proposition 19 on the fixed annulus after scaling $\xi=\mu\eta$. Euler's identity gives $\partial_x\Psi-\xi=(\mathcal Z-I_3)^T\xi$. With $\partial$ a spacetime derivative we get
$$
\begin{aligned}
 \mu^{-1}|\partial_x\Psi-\xi|_{l,\mu}
 +|\partial_\xi(\partial_x\Psi-\xi)|_{l,\mu}&\lesssim_l D,\\
 \mu^{-1}|G_1|_{l,\mu}+|\partial_\xi G_1|_{l,\mu}
 &\lesssim_l 1 \qquad(G_1=\partial\Psi,C),\\
 \mu^{-1}|\partial C|_{l,\mu}&\lesssim_l R,\\
 |\partial_\xi\partial C|_{l,\mu}&\lesssim_l\mathcal P_M K+\Lambda .
\end{aligned} \tag{2}
$$
The last two use Lemma 20, vertical jets. In particular $R/M\lesssim E M^{1/2-\gamma}$ and $(\mathcal P_M K+\Lambda)/M\lesssim E M^{1/2-\gamma}+D$. The first label derivative in (2) is unscaled. Subsequent angular derivatives on the unit sphere cost at most $\mathcal P_M$ each by the chain rule. At $\mu=\lambda$ these jets control the brackets since $M\mathcal P_M/\lambda\le C_0$.

The high pass kills a possible constant of $F$. Off zero,
$$
 \widehat h(\zeta)=(1-\chi(\zeta/M))
 \frac{\zeta\cdot\widehat q_{\rm sp}(\zeta)}{\mathrm i|\zeta|^2}.
$$
This is a distributional identity globally on extending the multiplier by zero near zero. Thus
$$
 \tau=(2\pi)^{-3/2}\int(M+|\zeta|)|\widehat h(\zeta)|\,d\zeta
 \lesssim E\left(\int_{|\zeta|\ge M}\langle\zeta\rangle^{-2r}d\zeta\right)^{1/2}
 \lesssim E M^{1/2-\gamma}.
$$
Here $2r-3\ge1/3$, including at $M=1$. We have $|z_x|=|Mh(x)/\tau|\le1$ with $z_x=0$ at $\tau=0$. No scaled spatial derivatives of this variable are used.

## Chord and determinant

Set $X_a=y+a(x-y)$, $0\le a\le1$, and
$$
\begin{aligned}
 H_{\rm av}&=\int_0^1 \partial_x h(X_a)\,da,\\
 \mathfrak a_0(x,y,z,\xi)&=\int_0^1\left(\partial_x\Psi(X_a,\xi)-\xi
                  +(\tau z/M)\partial_x C(X_a,\xi)\right)da,\\
 \mathfrak a&=\mathfrak a_0+H_{\rm av} C(y,\xi),\qquad
 \Xi_s=\xi+s \mathfrak a .
\end{aligned}
$$
The identity $h(x)C(x)-h(y)C(y)=h(x)(C(x)-C(y))+(h(x)-h(y))C(y)$ gives
$$
 \Phi_s(x,\xi)-\Phi_s(y,\xi)=(x-y)\cdot\Xi_s\qquad(z=z_x).
$$
Each component of $H_{\rm av}$ is a superposition of the products
$e^{\mathrm i a x\cdot\zeta}e^{\mathrm i(1-a)y\cdot\zeta}$
with measure $(2\pi)^{-3/2}\mathrm i\zeta_i\widehat h(\zeta)\,d\zeta\,da$ of total variation at most $\tau$. This is the only rough coefficient needed in the chord calculation.

Use the convention $(\partial_\xi\Xi_s)_{ij}=\partial_{\xi_j}(\Xi_s)_i$. Then
$$
 B_s^\circ:=\partial_\xi\Xi_s=I_3+s\partial_\xi \mathfrak a_0+
             s H_{\rm av}\otimes\partial_\xi C(y,\xi).
$$
In $\partial_\xi \mathfrak a_0$ the integrand is $\mathcal Z^T-I_3+(\tau z/M)\partial_\xi\partial_x C$, with spatial index first. The chain rule in $X_a$ introduces only factors $a,1-a$, so (2) gives
$$
 \mu^{-1}|\mathfrak a_0|_{l,\mu}+|\partial_\xi \mathfrak a_0|_{l,\mu}\lesssim_l D+\tau .
$$
Thus $|\Xi_s-\xi|/|\xi|+\|B_s^\circ-I_3\|\lesssim D+\tau$, pointwise uniformly in all $x,y,z,s,\xi\ne0$. The perturbation extends by zero at the origin with Lipschitz constant below $1/2$ by integrating along line segments, splitting at zero when necessary. For fixed endpoints the frequency map is a global bijection by contraction, smooth off zero with positive determinant by continuity from $s=0$. Spatial differentiation of $H_{\rm av}$ would require second derivatives of $h$ and is unnecessary.

Let $J_s=\det B_s^\circ$, $F_s=\operatorname{cof} B_s^\circ$ (signed minors, without transpose) and $p_s=F_s^T \mathfrak a$. Each of
$$
 J_s-1,\qquad F_s-I_3,\qquad p_s/\mu
$$
is a smooth coefficient of $|\,\cdot\,|_{l,\mu}$ size $O_l(D+\tau)$ plus a sum of components of $H_{\rm av}$ times smooth coefficients of size $O_l(1)$. In a minor, two columns containing the same restricted vector $H_{\rm av}$ give zero. For $(p_s)_j$ replace column $j$ by $\mathfrak a$ and apply the same argument, which rules out the apparent quadratic rough term. Bounds follow by the product rule and (2).

For $\Delta_s^\circ=(x-y)\cdot\Xi_s$ the identity with this choice of transpose is
$$
 \partial_s(e^{\mathrm i\Delta_s^\circ}J_s)
     =\operatorname{div}_\xi(e^{\mathrm i\Delta_s^\circ}p_s). \tag{3}
$$
Indeed the row divergences $\sum_j\partial_{\xi_j}(F_s)_{ij}$ vanish by cancellation of mixed derivatives in the alternating minors. Hence $\operatorname{div}_\xi p_s=\partial_s J_s$. Also $B_s^\circ p_s=J_s \mathfrak a$, giving the phase derivative with positive sign. With $W=(1+|\xi|^2/\lambda^2)^{-2}$ or $W=G(\xi/\lambda)$, integrate on an annulus and then in $s$, evaluate the heights and pass to the frequency endpoints. This yields
$$
 \mathcal K_s[W]-W(D_x)
 =\mathcal K_s[(1-J_s)W]-
    \int_0^s\mathcal K_{s'}[p_{s'}\cdot\partial_\xi W]\,ds' . \tag{4}
$$
Boundary terms at radius $R_0$ are bounded by $C R_0^3\sup_{|\xi|=R_0}|W|$, tending to zero at both ends for each fixed $\lambda$. The volume terms after integration are dominated by $C(|W|+\rho|\partial_\xi W|)$ in $L^1_\xi$. For the weight $\rho W$ itself need not be integrable, so differentiating the untruncated integral first would be unjustified.

## Local bound before absorption

Write $W$ for the positive weight in (4), $Q_a=M^{-1}(a+[-1/2,1/2)^3)$ for $a\in\mathbb Z^3$, and
$$
 \mathfrak N=\sup_{s,a}
 \|\mathbf1_{Q_a}\mathcal T_s[\sqrt W]\|_{L^2_\xi\to L^2_x}.
$$
This is finite at fixed frequencies by the Hilbert–Schmidt bound
$\mathfrak N^2\le (2\pi)^{-3} M^{-3}\int W\,d\xi\lesssim(\lambda/M)^3$.

The following summation fact is useful even for nonadjacent boxes. Let $B_0$ have up to five bounded derivatives in $(Mx-a,z,My-b,w)$ on a fixed enlargement of $Q_a,Q_b$ (take twice their sides), $|z|,|w|\le2$, uniformly in $\xi\ne0$, sum of bounds $H_0$. Then
$$
 \|\mathbf1_{Q_a}\mathcal K_s[W B_0]\mathbf1_{Q_b}\|_{2\to2}
 \lesssim H_0\mathfrak N^2. \tag{5}
$$
Proof. Cut off on this enlargement by a fixed smooth function equal to one on the original boxes and $|z|,|w|\le1$. Expand periodically on a larger fixed box in the eight scaled variables. For each frequency the Fourier coefficients obey
$$
 \sum_{\alpha,\beta\in\mathbb Z^4}
 \langle(\alpha,\beta)\rangle^{10}|c_{\alpha\beta}(\xi)|^2
 \lesssim H_0^2
$$
by Parseval. In particular the series is absolutely summable uniformly at each $\xi$. Evaluate the heights after expansion. The two exponentials are unitary multiplications $m_\alpha(x),m_\beta(y)$ independent of $\xi$. For tests $f,g$ define
$$
 F_\beta=\mathcal T_s[\sqrt W]^*(\mathbf1_{Q_b}m_\beta f),\qquad
 G_\alpha=\mathcal T_s[\sqrt W]^*(\mathbf1_{Q_a}\overline{m_\alpha} g)
$$
using the local adjoints. The absolute sum at **fixed** $\xi$ of $c_{\alpha\beta} F_\beta\overline{G_\alpha}$ is bounded by
$$
 C H_0\left(\sum_\beta\langle\beta\rangle^{-5}|F_\beta|^2\right)^{1/2}
 \left(\sum_\alpha\langle\alpha\rangle^{-5}|G_\alpha|^2\right)^{1/2}
$$
by Cauchy–Schwarz and $\langle(\alpha,\beta)\rangle^2\ge\langle\alpha\rangle\langle\beta\rangle$. Integration in $\xi$, Cauchy–Schwarz and $\sum_{\mathbb Z^4}\langle\alpha\rangle^{-5}<\infty$ prove (5). This avoids interchanging a supremum in frequency with a square sum. The same bound gains a factor $\tau$ for an additional component of $H_{\rm av}$ by its unitary product representation and integration in total variation.

Apply (4) on a single box with this $W$. The coefficients of $1-J_s$ and $p_{s'}\cdot\partial_\xi W/W$ satisfy (5) with size $C(D+\tau)$ after the separated rough term is included, since $\rho|\partial_\xi W|\le4W$ and the coefficient bounds above hold on every radius. By the local $TT^*$ identity and $\|W(D_x)\|_{2\to2}\le1$,
$$
 \mathfrak N^2\le1+C(D+\tau)\mathfrak N^2 .
$$
Taking $E,D$ small enough makes the last coefficient at most $1/2$. This uses only the already finite norm. No large-frequency Taylor expansion enters.

## Separated boxes and full output

For bounded separation $|a-b|\le16$, use (5) with $B_0=B/W$, since $W$ is bounded below on the annulus. Otherwise set $m_0=|a-b|$, $e=(a-b)/m_0$. For this step keep both endpoints independent and let
$$
\begin{aligned}
 \Delta_s={}&(x-y)\cdot\xi+s\left(\Psi(x,\xi)-\Psi(y,\xi)
    -(x-y)\cdot\xi+\frac{\tau}{M}(z C(x,\xi)-w C(y,\xi))\right),\\
 \kappa={}&m_0^{-1}M\partial_{\xi,e}\Delta_s .
\end{aligned}
$$
The linear term in $\kappa$ is $M(x-y)\cdot e/m_0=1+O(2\sqrt3/m_0)$ on twice-sized boxes. For the coarse difference integrate $\mathcal Z^T-I_3$ along the segment, gaining size $O(D)$ through total order nine in the brackets because $M(x-y)/m_0$ and its scaled derivatives are bounded. The height terms cost $O(\tau/m_0)$ by (2). Thus $\kappa\ge1/2$ for small $E,D$ and $\kappa^{-1}$ has bounded jets through order nine here. No inverse of a rough chord average occurs.

Integrate by parts four times using $M\partial_{\xi,e}e^{\mathrm i\Delta_s}=\mathrm i m_0\kappa e^{\mathrm i\Delta_s}$. Each step contributes $m_0^{-1}$ and replaces the amplitude $B'$ by $-M\partial_{\xi,e}(B'/(\mathrm i\kappa))$. The new amplitude after four steps divided by $W$ has five box derivatives bounded by $C[B]_9$ and compact annular support. Insert the endpoints and use (5). In all cases
$$
 \|\mathbf1_{Q_a}\mathcal K_s[B]\mathbf1_{Q_b}\|_{2\to2}
 \lesssim \langle a-b\rangle^{-4}[B]_9.
$$
The sequence is summable in three dimensions. For finite unions of boxes the $\ell^2$ triangle inequality for translates gives (1) for the paired operator, independent of the finite sets. Exhaust the output for input supported on a finite union and then use input density. The same bound holds with an extra factor $\tau$ for a component of $H_{\rm av}$ multiplying a smooth amplitude, by conjugating on the two sides by the separated modulations.

For the single integral restrict its output first to a finite union of boxes. This is Hilbert–Schmidt, and its product with its adjoint is the restricted paired kernel with amplitude $\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$, of bracket size $O([\sigma]_9^2)$. Exhaust the output by monotone convergence. There is no projection on the output, including the low frequencies.

Finally (4) for $W=G(\xi/\lambda)$ has first error of smooth bracket size $O((D+\tau)\|G\|_{C^9})$ and rough coefficients of size $O(\|G\|_{C^9})$. In the second error, $p_{s'}/\lambda$ has the same small and bounded decomposition, while $\lambda\partial_\xi W$ costs $\|G\|_{C^{10}}$ through order nine since $M/\lambda\le1$. Use the global paired estimate and the modulation factor $\tau$ for each rough coefficient. Integrating the bounded forms over $[0,s]$ proves the last line of (1).

## Launch, intervals and checks

For a scalar branch let $\mathcal A=\mathcal T_1[\vartheta(\xi/\lambda)]$ at $t_*$, with $\vartheta=1$ on an inner annulus and $P$ the orthogonal Fourier projection there. Then $P\mathcal A\mathcal A^*P=P+O_{2\to2}(D+\tau)$ and $(1-P)\mathcal A\mathcal A^*P=O_{2\to2}(D+\tau)$ by (1) with $G=|\vartheta|^2$. Neumann inversion on the range gives a bounded right inverse $\mathcal A^*P(P\mathcal A\mathcal A^*P)^{-1}$ for $P\mathcal A$ there. Its full image under $\mathcal A$ has leakage of the same small size. This is a scalar check. The launch phase includes $h C$ and one must still match both Cauchy entries of the wave.

For fixed $\lambda,M$ on a longer interval $K_0$, partitioning the additive mass $U+\mathcal V+\mathcal I$ at level $\eta$ takes at most $1+(U(K_0)+\mathcal V(K_0)+\mathcal I(q,K_0))/\eta$ pieces. Each has $D\le\eta/2$, $M\mathcal P_M/\lambda\le1+\eta$. This counts a single burst and any number of separated bursts by their combined mass, without counting their supports. For fixed-time estimates alone one can use the additive mass $U+(\alpha U+\alpha^{-1}\mathcal V)/2$ with $\alpha=\sqrt{\mathcal V(K_0)/U(K_0)}$ if $\mathcal V(K_0)>0$, otherwise just $U$. Its total is $U(K_0)+D(K_0)$ and it dominates both costs $U,D$ on every piece. A new launch requires its own common time. Restrictions within an existing family cost nothing. The piecewise $L^\infty_tL^2_x$ bound costs the maximum of the input norms and an $\ell^p$ sum of equal estimates costs the piece count to power $1/p$. Repeated inversion constants cannot simply be multiplied with a claim of uniform control. No restart estimate for propagated data or optimized choice of $M$ is used. Two signs cost at most $\sqrt2$ relative to the paired input norm. A bounded-overlap cap decomposition of a single input may be recombined before applying (1) by pointwise Cauchy–Schwarz in frequency. No orthogonality between different output bands is required or asserted.

On an affine plane $q=0$ both $C$ and the shift in physical coordinates can be nonzero, but $h=0$, $\Psi=x\cdot\xi-\epsilon(t-t_*)\rho$, $\Xi_s=\xi$ and (4) is exact with zero errors. For the local parallel wave in §7 lines 560–564 at $p=0$, $Vh=0$ and $c=0$ on the aligned ray. This checks orientation only, since an infinite transverse plane wave need not have finite spatial Sobolev norm.

Smallness of $\lambda\|h\|_\infty$ already fails for fixed $M$ on any permitted launch with $h\ne0$, since $\lambda$ has no upper bound. For a direct absolute-series test take $p=(1/2,0)$, $M=1$, $\partial_t F(0)=0$, and $F(0)=F_{\rm in}$ real Schwartz, small and nonzero, with smooth Fourier support in $3<|\zeta|<4$. Then $v(0)=0$, $h(0)=F_{\rm in}$ and $C(0)=\epsilon\rho\ell_0$. Take $t_*=0$ on a sufficiently short symmetric interval by continuity of $\Lambda$ and $\Lambda(0)>0$. For inputs $\widehat f_0(\xi-\lambda e_1)$ with $\widehat f_0$ smooth compactly supported, $F_{\rm in} f_0\ne0$, and a cutoff equal to one near $e_1$, the first Taylor term of $e^{\mathrm i h C}$ has output norm asymptotic to $\lambda|\ell_0|\|F_{\rm in}f_0\|_2$ by Plancherel after modulation. Absolute summation of operator norms therefore fails. Even $\mathcal V$ can be made small by shrinking $d$ with $\lambda$.

For completeness these data have a smooth exact realization without invoking a later existence claim. In §2, geometry.tex, 109–115, the solved system has analytic matrices $A^i(q)$ near zero (the inverse metric and time denominator are nonsingular rational functions). For $0\le t\le(2L_0)^{-1}$ put $a(t)=1-L_0 t$, $Y=L^1_\zeta\cap L^2_\zeta$ with sum norm. Solve its integral equation by contraction with norm
$$
 \left\|\sup_t e^{a(t)|\zeta|}|\widehat q(t,\zeta)|\right\|_Y+
 L_0\left\|\int |\zeta|e^{a(t)|\zeta|}|\widehat q(t,\zeta)|dt\right\|_Y .
$$
The free constant-in-time term costs at most twice the initial exponential norm. A time primitive of $f$ costs at most $2\|\int e^{a(t)|\zeta|}|\widehat f(t,\zeta)|dt\|_Y$ by integration of $L_0|\zeta|e^{-L_0(t-s)|\zeta|}$ for $t\ge s$. For each monomial $q^m\partial_i q$ use submultiplicativity of the weight and convolution in $Y$, placing the time integral on the differentiated factor and suprema on all others. On a ball of radius $b_0$ this costs $C^{m+1} b_0^{m+1}/L_0$ before coefficients, and differences cost $C^{m+1}(m+1)b_0^m/L_0$ times the distance. Small $b_0$, then large $L_0$ and small initial data give a contraction in the complete intersection of the two weighted spaces (use essential suprema). The same holds backwards. Since $a\ge1/2$, the integral equation gives continuity in every spatial Sobolev norm and then smoothness by differentiation. The spatial rows give $q=dF$ on integrating the temporal entry from $F_{\rm in}$. This verifies the exact graph and margin for the test.

## Boundary of this calculation

The paired, single and smooth multiplier estimates (1) are proved above on the stated smooth graphs. Separate tasks are a two-sign Cauchy data construction and the integrated error. In particular, with $\psi_f=\lambda^{-1}\sum_\epsilon\mathcal T_1^\epsilon[\vartheta(\xi/\lambda)]f_\epsilon$, the first forcing estimate still to justify is
$$
 \|\square_{\mathbf g_q}\psi_f\|_{L^1_I L^2_x}
 \ \stackrel{?}{\lesssim}\ (D+\mathcal V)
      \left(\sum_\epsilon\|f_\epsilon\|_{L^2_\xi}^2\right)^{1/2}.
$$
The single-wave multiplier is $-\rho^2 H_q(d\widetilde u,d\widetilde u)+\mathrm i\epsilon\rho\,\square_{\mathbf g_q}\widetilde u$ at $\omega=\epsilon\xi/\rho$. For the time-independent, spatially constant cutoff there are no amplitude derivative terms. Lemma 20's pointwise errors do not themselves furnish nine independent-variable jets of a full error amplitude. One must separate rough factors before applying (1).
