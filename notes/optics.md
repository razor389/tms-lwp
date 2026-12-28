# Null traces, focusing, and a corrected phase

**Working note.** The focusing argument tests one proposed geometric input and remains separate. The graph correction and its slab estimates are worked out in [O1-01](../work/O1-01.md). The [operator calculation](../work/O1-01-operator.md) and [one-form estimate](../work/O1-01-oneform.md) give the a priori argument used in the [small-data endpoint construction](../work/H1-01.md). For an affine background the [normalized correction](../work/L1-01-optics.md) uses the ambient vertical pairing $c=(\ell+da)(V)$ and a common anchor with $K_0=A(t_*)+H^2X$. See [L1-01](../work/L1-01.md) for the resulting smooth estimate.

Work in the graph coordinates of [the convention sheet](notation.md). Write $\phi$ for the height,
$\mathbf g=m+d\phi\otimes d\phi$,
$Q=1+m^{-1}(d\phi,d\phi)>0$, and
$\Theta_{\alpha\beta}=Q^{-1/2}\partial_{\alpha\beta}\phi$.
Use the sign of the phase in [Szeftel, sharp Strichartz, §2](https://arxiv.org/pdf/1301.0112#page=5). In the flat model $u=-t+x\cdot\omega$, and $L'=\mathbf g^{-1}du$ is affine when $u$ is optical. The normalized $L=bL'=T+N$ need not be affine. All component norms use a positive definite frame norm. Reserve $b$ for the null lapse.

## 1. Flat null trace · calculation to check

Take $f=e^{-it|D|}f_0$ on $\mathbb R^{1+3}$, $y=(x^2,x^3)$, and $w(t,y)=f(t,t,y)$. For the tangential Fourier variables $(-\tau,\eta)$ set
$\rho=|\xi|$, $\tau=\rho-\xi_1$, $\eta=\xi_\perp$. Then
$|\partial_{\xi_1}\tau|=\tau/\rho$ and $|\eta|^2=\tau(\rho+\xi_1)$.
Iterated homogeneous Sobolev in dimensions one and two, followed by Plancherel, gives

$$
\begin{aligned}
\|w\|_4^2
&\lesssim \||D_t|^{1/4}|D_y|^{1/2} w\|_2^2\\
&\simeq\int_{\mathbb R^3}\rho\,\tau^{-1/2}|\eta|\,|\widehat f_0(\xi)|^2\,d\xi
\lesssim\|f_0\|_{\dot H^{3/4}}^2.
\end{aligned}
$$

Start with Fourier support away from the grazing ray and zero frequency, then pass by density. The opposite sign follows by reflection. Apply this separately to all Hessian components of a free wave $v$ with data in $\dot H^{11/4}\times\dot H^{7/4}$. Gauss gives $L^2$ on the flat plane for the quadratic term in $\mathbf R$. The argument uses a flat Fourier change of variables. A nonlinear trace on an evolving null sheet requires a new estimate.

## 2. Focusing despite small flux · proposed obstruction, unreviewed

**Claim to audit.** Smooth graphs with arbitrarily small endpoint data and small full $L^2$ curvature on every smooth embedded achronal null graph can have arbitrarily short null conjugacy times. The time is measured from a suitable vertex on the initial slice. This would preclude a uniform lower bound on that radius from those two norms alone.

**Why this matters.** [KRS §2, Remark 2.12](https://arxiv.org/pdf/1204.1767#page=15) and [Szeftel III, Theorem 2.18](https://arxiv.org/pdf/1204.1770#page=16) explain the use of regular optical hypersurfaces in vacuum. On a minimal graph the Ricci term survives. In the sign convention where affine Raychaudhuri reads $\vartheta'+\tfrac12\vartheta^2=-|\widehat\chi_{\ell}|^2-\mathbf{Ric}(\ell,\ell)$ for expansion $\vartheta$ along $\ell=d/ds$, Gauss gives

$$
\mathbf{Ric}(\ell,\ell)
=\sum_{A=1}^2
\big(\Theta_{\ell\ell}\Theta_{AA}-\Theta_{\ell A}^2\big)
$$

in an orthonormal screen. Here $\widehat\chi_\ell$ is the shear of the affine null congruence.

### Signed integral on one ray

Choose a real, smooth compact-data free wave $v$ with $L_0v(0,0)\ne0$, $L_0=\partial_t+\partial_1$. Define
$F(y)=\int_{\mathbb R}|L_0v(t,t,y)|^2\,dt$.
Decay of derivatives of free waves gives an integrable majorant for the integrand and its first two transverse derivatives. By finite propagation and dominated convergence $F$ tends to zero at spatial infinity. It is positive somewhere. By the strong maximum principle $\Delta_y F(y_*)<0$ at some point. Along $(t,t,y_*)$, integration by parts in $L_0$ gives

$$
\int_{\mathbb R}\big[(L_0^2 v)\Delta_yv-|\nabla_y L_0v|^2\big]\,dt
=-\tfrac12\Delta_y F(y_*)=:c_*>0 .
$$

The sign here is crucial. A bound on the integral of the absolute value would not prove focusing.

### Passage to an exact graph

Use data $\varepsilon v[0]$ for the exact solution $\phi_\varepsilon$. [Lindblad, (2.16)–(2.19)](https://arxiv.org/pdf/math/0210056#page=4) and time reversal give high Sobolev bounds $O(\varepsilon)$ uniform in time, and
$|\partial\phi_\varepsilon|+|\partial^2\phi_\varepsilon|\lesssim\varepsilon/(1+|t|)$.
Here the profile is fixed. The weighted norms in this theorem are used before concentration.

Choose the exact null geodesic through $(0,0,y_*)$, with $dt/ds=1$ there and direction converging to $L_0$. Write $\ell_\varepsilon$ for its affine tangent. Small slope bounds its spatial speed relative to $t$. Since $|\Gamma|\lesssim\varepsilon^2(1+|t|)^{-2}$, the geodesic equation bounds $|d\log(dt/ds)/dt|$ by the same quantity. Thus $dt/ds=1+O(\varepsilon^2)$ throughout, with $s=0$ at $t=0$. Extend the ray both ways by the smooth ODE.

On compact sets smooth dependence gives $\varepsilon^{-1}\phi_\varepsilon\to v$ in $C^2$ and convergence of the rays and tangents. The scaled Ricci contraction is dominated by $C(1+|s|)^{-2}$ by Gauss. For $S=K\varepsilon^{-2}$ and $q(s)=(1-|s|/S)_+$ this yields

$$
\int_{-S}^S q^2\,\mathbf{Ric}(\ell_\varepsilon,\ell_\varepsilon)\,ds
=\varepsilon^2(c_*+o(1)).
$$

If the ray has no conjugate point to $-S$ on this interval, the vertex Jacobi matrix defines a symmetric optical tensor up to $S$. Multiplying affine Raychaudhuri by $q^2$ and integrating gives
$\int q^2\mathbf{Ric}(\ell_\varepsilon,\ell_\varepsilon)\,ds\le2\int |q'|^2 ds=4/S$
by completing the square. The vertex boundary term vanishes because $\vartheta\sim 2/(s+S)$. This argument is along one geodesic and does not require global injectivity of the cone. Choose $K>4/c_*$ to obtain a contradiction for small $\varepsilon$.

### Flux and concentration

Finite propagation gives $|x|\lesssim 1+|t|$ on curvature support, so $|\mathbf R|\lesssim\varepsilon^2(1+|x|)^{-2}$. Each smooth achronal null piece is a time graph over a subset of space because $\partial_t$ is timelike. The null gradient condition gives spatial slope comparable to one. By coarea the measure $dt\,d\mu_{P_{t,u}}$ is comparable to $dx$. Thus the squared flux is bounded by $C\varepsilon^4\int_{\mathbb R^3}(1+|x|)^{-4}dx$. This statement counts an embedded sheet once and says nothing about multiplicities after caustics.

Let $t_-$ be the time at the left vertex. For $D\gg1$ put
$\phi^{(D)}(t,x)=D^{-1}\phi_\varepsilon(t_-+Dt,Dx)$,
$\varepsilon=\delta D^{-1/4}$, with fixed small $\delta>0$. The endpoint data norm scales at most as $D^{1/4}\varepsilon$, the curvature $L^2$ norm on slices and on these null graphs as $D^{1/2}\varepsilon^2$, and the conjugacy time is at most $C\delta^{-2}D^{-1/2}$. The last exponent coincides with the limiting interval exponent in [AIT §11.4, (11.15)–(11.18)](https://arxiv.org/pdf/2110.15296#page=113). This comparison alone gives no lower bound on the loss in a dispersive estimate.

**Review requests.** Check the Ricci sign against the screen Jacobi equation, uniformity in the translated slice, and the flux measure. Determine precisely which all-direction smooth phase hypotheses this excludes. Frequency-dependent phases can avoid following the full geodesic through the focus.

## 3. A graph correction to the optical function

The [O1 calculation](../work/O1-01.md) starts the eikonal on a common slice $t_*$ with $B(t_*)^2\le 2X_I/|I|$. It proves normalization, defect and transport bounds and applies the [uniform block flux](../work/F2-01.md). With only local smoothness of the original graph the exact spatial Fourier cutoff has a [time regularity limitation](../work/O1-01-regularity.md).

Set $a=P_{<M}\phi$, $h=\phi-a$, $\mathbf g_a=m+da\otimes da$. Take any smooth optical $u$ for $\mathbf g_a$ on $I$, with $V=\mathbf g_a^{-1}du=L'_a$. Put $c=V(a)$ and $\widetilde u=u+ch$. There is no assumption that $a$ is minimal.

The ambient vector $(V,c)$ is null, and its covector restricts to $du+c\,dh$ on the full graph. Its component along the spacelike unit normal $(-m^{-1}d\phi,1)/\sqrt Q$ is $-V(h)/\sqrt Q$. Subtract the normal projection to obtain, with $p(\xi)=\mathbf g^{-1}(\xi,\xi)$,

$$
\begin{aligned}
p(du+c\,dh)&=-Q^{-1}(Vh)^2,\\
p(d\widetilde u)&=-Q^{-1}(Vh)^2
+2h\,\mathbf g^{-1}(du+c\,dh,dc)+h^2p(dc).
\end{aligned}
$$

Use the second line when estimating the true defect. In graph harmonic coordinates $\Box_{\mathbf g}=\mathbf g^{\alpha\beta}\partial_{\alpha\beta}$ and $\Box_{\mathbf g}\phi=0$ by [AIT (1.7)–(1.8)](https://arxiv.org/pdf/2110.15296#page=3). Since $(\Gamma_a)^\gamma_{\alpha\beta}=(\mathbf g_a^{-1}da)^\gamma\partial_{\alpha\beta}a$, the exact scalar transport error is

$$
\Box_{\mathbf g}\widetilde u
=\mathbf g^{\alpha\beta}
\left((\mathbf D_a^2 u)_{\alpha\beta}+2\partial_\alpha c\,\partial_\beta h\right)
+h\Box_{\mathbf g}c .
$$

This removes a raw $\partial^2 h$ term. It leaves the second derivatives of $c$ and the angular dependence of the correction. For a paradifferential wave, track the extra operator errors separately.

## 4. Conditional frequency budget

For this calculation write $B(t)=\|\partial\phi(t)\|_{B^{1/2}_{\infty,2}}$ and $X_I=\int_I B^2\,dt$. Assume bounded slopes, quantitative timelikeness, normalized $du$ bounded above and away from zero, and
$\|dc\|_{L^2_I L^\infty_x}\lesssim(M X_I)^{1/2}$.
Spatial dyadic bounds give

$$
\|dh\|_{L^2_I L^\infty_x}+M\|h\|_{L^2_I L^\infty_x}
\lesssim M^{-1/2} X_I^{1/2},\qquad
\|h\|_{L^\infty_{t,x}}\lesssim M^{-1}.
$$

The defect formula then yields $\lambda\|p(d\widetilde u)\|_{L^1_I L^\infty_x}\lesssim(\lambda/M)X_I$. If also $\|\partial^2 a\|_{L^2_I L^\infty_x}^2\lesssim M X_I$, Gauss gives the same bound $M X_I$ for the $L^1_I L^\infty_x$ curvature of $\mathbf g_a$. Control of $\partial_t^2 a$ requires the graph equation and a commutator estimate.

Try imposing $M|I|X_I\ll1$ for coarse Jacobi evolution and $(\lambda/M)X_I\ll1$ for the defect. Under an a priori unit-scale bound on $\int B^2$, splitting by both length and mass costs $O(M^{1/2}+\lambda/M)$ intervals. Balancing gives $M\sim\lambda^{2/3}$, window length at most a constant times $\lambda^{-1/3}$ and a putative $L^2_t$ summation cost $\lambda^{1/6}$. At the longest window the packet width $\sqrt{|I|/\lambda}$ is of order $M^{-1}$.

**Reviewed scope.** The [derivative calculation](../work/O1-01-derivatives.md) gives $\|h\Box_{\mathbf g}c\|_{L^1_I L^\infty_x}\lesssim X_I$. The endpoint energy alone gives only $\lambda\|h\|_\infty\lesssim\epsilon\lambda M^{-5/4}$, which can grow like $\lambda^{1/6}$. [The fixed-time proof](../work/O1-01-operator.md) estimates frequency differences, and [the dispersive proof](../work/O1-01-dispersion.md) uses angular sublevels. [Projected initialization](../work/O1-01-initialization.md) works even away from $t_*$. These proofs use the graph phase directly.

## 5. Improved slope regularity

[S1-01 (A2)–(A12)](../work/S1-01-scales.md) changes the cutoff only after $B_\sigma=\|d\phi\|_{B^\sigma_{\infty,2}}$ has an $L^2_t$ bound. Take $M\simeq\lambda^{1/(1+\sigma)}$, $|I|,\int_I B_\sigma^2dt\le\delta\lambda^{-(1-\sigma)/(1+\sigma)}$. The near-cone correction for $|x-y|\le2|t-s|$ then obeys
$$
 \|(hc)(t,x,\cdot)-(hc)(s,y,\cdot)\|_{C^1_\omega}
 \lesssim M^{-\sigma}\sqrt{|t-s|}\|B_\sigma\|_{L^2_I}
 \lesssim \sqrt{\delta |t-s|/\lambda}.
$$
Integration along the straight segment is essential to this estimate. The iteration $1/2\to4/7\to11/18$ gives a summable power for $\Theta$ in $L^3_tL^6_x$ while the F0 frame and the spatial transfer at $1/\lambda$ retain their original estimates.

## 6. Affine trace audit

On the normalized smooth Sobolev branch [joint transport (D5)–(D6)](../work/A0-01-phase.md) controls both the coarse covariant Hessian and the inverse ray Jacobian $B=\partial_\eta\partial_x\mathscr U$. Every fixed finite number of scaled derivatives of $B-I_3$ costs $O(D+D^2)$, $D=M^{1-\sigma}\sqrt{|I|X_{\sigma,I}}$. In the affine case $\partial_\xi C$ can have size one. [The paired proof (P5)–(P10)](../work/A0-01-operator.md) uses the difference $C(x,\xi)-C(x,\xi')$ and expands only in the small chord of $h$.

For a smooth annular input profile [A0-01 (1)–(2)](../work/A0-01.md) gives an $O_\chi(e+\delta)$ matrix error, arbitrary-time projected inversion and an $O_\chi(\delta)$ integrated residual. A [concentrated exact graph](../work/A0-01-tests.md) shows why the input must extend beyond a sharp data band for uniform inversion in this construction.

## 7. Affine dispersion audit

Let $\tau=|t-s|$ and $R=|x-y|$. The [angular proof (G1)–(G8)](../work/A1-01-geometry.md) uses transport of $\partial_\eta\mathscr U$ to estimate the value and first meridian derivative separately. For $R\ge\tau/2$ a contraction chooses a pole for each pair of points. Near the cone the contribution of the correction to the excluded cap area costs at most $C M^{-2\sigma}X_{\sigma,I}/\tau\lesssim\delta/(\lambda\tau)$. Thus the sublevel of width $\nu\ge\lambda^{-1}$ has area $O(\min(1,\nu/(\tau+R)))$ for $\tau+R>0$.

[A1-01 (1)–(2)](../work/A1-01.md) gives $C_\chi\lambda^3/(1+\lambda(\tau+R))$ for every same-sign row kernel and both spacetime estimates of L1 (6). The [plane tests](../work/A1-01-tests.md) show that the $L^2_t L^\infty_x$ logarithmic loss is necessary and that opposite signs can have no time decay.
