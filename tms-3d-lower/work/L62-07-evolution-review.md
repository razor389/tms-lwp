# L62-07 · Review of the endpoint evolution and Cauchy theorem

28 December 2026 · Independent reading of §§8–10 through Theorem 1

## Scope and verdicts

I take Propositions 2 and 8 of the endpoint paper as hypotheses on **given smooth exact graphs**. In particular Proposition 2 includes every center of its decaying weight. I have not audited the derivations of those inputs here. I use the companion [I] of 27 December 2026 at the locators below and standard Sobolev, Fourier, interpolation and integration facts. The physical coordinates are $X=(\tau,z)$, the normalized coordinates $(t,x)$, and $r=5/3$ throughout.

| Claim | Verdict under those inputs |
|---|---|
| §8.1, (8.1), both closed halves of the smooth interval | Supported |
| §8.2, (8.2) forced vertical estimate and (8.3) fixed plane comparison | Supported |
| Proposition 9, (8.4)–(8.5), strong completion and continuity | Supported |
| Proposition 9, (8.6)–(8.7), two planes and arbitrary common faces of independent launches | Supported |
| §9, (9.1)–(9.3) and Lemma 10 for local competitors | Supported |
| §10, (10.1)–(10.4), physical assembly, comparison (1.2) and Theorem 1 | Supported |

I found no unsupported inference in this implication. The first dependence left to the earlier sections is (8.1) at evolution lines 36–42, followed by the centered estimate at lines 194–207. A mass estimate alone would leave (8.5) open. The following checks distinguish which inputs suffice.

## Sources checked

These SHA256 prefixes use the raw file bytes. E denotes the submitted first reading of 28 December 2026, snapshot `958F5E365E06`. The companion numbers use the order in its main file.

| Source | SHA256 prefix | Locator |
|---|---|---|
| [E main](../review/2026-12-28-endpoint-01-submitted/main.tex) | `B018873F35A7` | lines 17–48, section order |
| [E introduction](../review/2026-12-28-endpoint-01-submitted/sections/introduction.tex) | `59F618C7924E` | lines 3–53, Theorem 1 |
| [E inputs](../review/2026-12-28-endpoint-01-submitted/sections/inputs.tex) | `0CCCDFEEE2F2` | (2.1)–(2.4), lines 79–90, Proposition 2 |
| [E observation](../review/2026-12-28-endpoint-01-submitted/sections/observation.tex) | `1032D1E4A57D` | Proposition 8, (7.2) |
| [E evolution](../review/2026-12-28-endpoint-01-submitted/sections/evolution.tex) | `75127DA60933` | §8, lines 1–313 |
| [E uniqueness](../review/2026-12-28-endpoint-01-submitted/sections/uniqueness.tex) | `FA21E9741C0A` | §9, lines 1–138 |
| [E assembly](../review/2026-12-28-endpoint-01-submitted/sections/assembly.tex) | `F497B2F21280` | §10, lines 1–170 |
| [I main](../publication/main.tex) | `49AAF1492E3A` | lines 17, 41–61 |
| [I geometry](../publication/sections/geometry.tex) | `13622645D624` | (2.1)–(2.4), (2.6)–(2.11), (2.13) |
| [I energy](../publication/sections/energy.tex) | `64824FCC7B06` | Lemma 4, (3.1)–(3.5) |
| [I sources](../publication/sections/sources.tex) | `F56409F9D2C0` | (4.11), lines 295–304 |
| [I propagation](../publication/sections/propagation.tex) | `45392886B548` | (6.1) |
| [I counting](../publication/sections/counting.tex) | `E258BF827390` | (12.1), (12.3), Lemmas 30–31, (12.8)–(12.10) |
| [I smooth](../publication/sections/smooth.tex) | `98B7E6FD008C` | Proposition 33 and Lemmas 34–35, lines 48–468 |
| [I comparison](../publication/sections/comparison.tex) | `19407752ACB0` | Lemmas 37–38, lines 38–233, finite increments at (14.10)–(14.13) |
| [I completion](../publication/sections/completion.tex) | `61C5D5860187` | §15.1, lines 42–124, local facts (15.2)–(15.3) |

Full SHA256 values of the four review targets follow.

~~~text
introduction.tex  59F618C7924E6216A66AE400C3AD4C15C058F3601C20C171D63D36697D50D8B0
evolution.tex     75127DA609336D22DD19F0FF31E4AAB2CF582E64C73BD07D077211EDE4B51AF2
uniqueness.tex    FA21E9741C0A920BFEF2C015A6A9719A09AAC9A77884B0B93D6347456648ECEA
assembly.tex      F497B2F212805593ACF27B61252EFA041CCEF5545F8E49AAA11CDF06005EF58D
~~~

## Smooth interval and forced estimate

**Evolution lines 12–62.** At the normalized plane $H_0=m^{-1}$. On the small ball the symmetrizer is positive and the symmetrized principal matrices have mixed entries $(\mathsf M A^i)_{0j}=H^{ij}=(\mathsf M A^i)_{j0}$. Lemma 35 of [I] takes the smooth compatible trace with $\|v\|_\infty\le\eta/2$ and imposes no low height norm. In its regularization the time row of the mixed curl has error $(J_\Lambda^2-1)\partial_i(v_\Lambda)_{\rm t}$. The even real multiplier is self-adjoint. Its commutator with $\mathsf M$ costs $C\Lambda^{-1}\|\partial_x v_\Lambda\|_\infty$ in $L^2$ operator norm, cancelling the derivative on $J_\Lambda$. The equation error in [I] (13.19) tends to zero at fixed smooth datum. Thus the exact equation precedes any use of the geometric energy.

On an existing prefix from zero in either direction, $E\le\varepsilon$ implies $Q\ge3Q_p/4$ by the uniform slope ball and embedding. For $E\le\varepsilon$, $x_J\le1$, the unweighted estimate (2.6) and (7.2) yield $E\le\varepsilon/2$, $x_J\le1/4$ at the chosen trace threshold. Smoothness makes both running quantities continuous, including the zero length limit. This justifies the simultaneous improvement on each half.

[I] (2.10) includes equality and Proposition 33 is on this very class. In its commuted one-form the frame on each evaluated slot costs $\|\mathbf D e\|_\infty\lesssim B^2$ in divergence **and** curl. The cubic term in (13.11) uses the square of a convolution with the one-sided kernel $2^{-a/2}$, $a\ge0$. The slice bound (13.12) uses $8/5<5/3$ and $20/7<3$. Thus $d=3,5$ are available with $\exp(C_d x_J)$, and the zeroth order from (8.1) completes each inhomogeneous norm. A slice strictly within half the resulting $H^3$ existence time of a putative end has compatible data, slope supremum at most $\eta/4$ and a uniform restart length for this datum. Lemma 35 gives uniqueness on the overlap. This includes an end exactly at either unit face. The strict small-data assertion of [I] Proposition 32 would supply no positive threshold at equality.

**Evolution lines 64–100.** Direct differentiation gives $d_q\mathcal P=a_q H$. With $a=a_q$, $\varrho a=Q_p^{-1/2}$ and $\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ signed, [I] (2.9) gives
$$
 \partial_\alpha(a H^{\alpha\beta}\partial_\beta w)
 = a\square_{\mathbf g}w+2H(da,dw)
 =(\square_{\mathbf g}+\mathcal V)(a(w-c)).
$$
Here $\square_{\mathbf g}a=-\mathcal V a$ follows from the normal equation. No further density multiplies the vertical source. [I] Lemma 38 takes locally $C^2$ through the faces, one finite gradient trace and finite $L^1_tL^2_x$ forcing. Preliminary finiteness for that full class uses smooth coefficients, shrinking cutoffs and exhaustion in [I] comparison lines 191–215. For the increments $dw\in C L^2$ already. One spatial primitive in $L^6$ fixes $c$ at zero, and time integration gives an $H^1$ increment. The bounds on $d(a^{\pm1})$ in $L^\infty_t L^3_x$ use $H^{2/3}\subset L^3$ and the solved row, so both conversions in (14.9) hold.

On each half (8.1) gives [I] (12.3). [I] (4.11), (6.1) and (12.1) match $b_l,D_j,c_j$ here. Lemmas 30–31 and 37 allow $\gamma=2/3$ on this graph. For the two graph factors and $Z=a(w-c)$ the respective spatial reciprocals are $1/2-a_b$, with $\sum a_b=1$. At $(8,8,12)/28$ the three frequency powers $7a_b/3-(2/3,2/3,1)_b$ vanish. The transfer of $1/28$ to the smallest index yields $2^{-(\max-\min)/12}$, including ties. The $Z$ time reciprocal stays at least $11/28>1/3$ for the $L^6$ ball estimate. In particular the summed cost divided by $\mathcal E_J(dZ)$ for nonzero energy is bounded by
$$
 C|J|^{1/3}\sum_j\left(\sum_i2^{-|i-j|/24}c_i(J)\right)^2
 \lesssim e_{\rm in}^2.
$$
This covers returns of two high inputs to the ball. With $A=\sup_J\|dZ\|_2$, $F_*=\|\mathcal L_qw\|_{L^1L^2}$, $P_*=\||\Theta|^2 Z\|_{L^1L^2}$, the positive energy of [I] Lemma 4 and this sum give
$$
 A\lesssim\|dZ(0)\|_2+F_*+P_*,
 \qquad P_*\lesssim e_{\rm in}^2(A+F_*+P_*).
$$
The face uses $2S(T,e_0)d\mu_g$, $d\mu_g=(\varrho/n)dx$. Substitution and absorption give (8.2) uniformly for both orders of time.

**Evolution lines 102–134.** The fixed segment has a finite uniform $H^5$ bound, enough for three bounded spatial derivatives. Through two spatial commutations, at least one derivative hits the principal coefficient in the commutator. The solved row bounds its time variation. Thus $\|\zeta\|_{C H^2}+\|\partial_t\zeta\|_{C L^2}\le C_{\rm pair}\delta$. The flux remainder differentiated in $q$ retains two powers of $\zeta$, and differentiated in $\zeta$ retains one. In particular $\partial_t^2w$ is controlled in $L^2$ and costs $O_{\rm pair}(\delta)$ before multiplication. The vertical error summed over $M$ steps costs $C_{\rm pair}/M$ and vanishes with fixed endpoints. This independently permits (8.3) without invoking [I] Proposition 36 at $r=5/3$.

## Completion and physical comparison

**Evolution lines 136–235.** Dividing the kernel defining $c_j$ by the weight in (2.6) leaves $2^{-(j-l)/12}$ for $l\le j$ and $2^{-5(l-j)/12}$ for $l>j$. Cauchy–Schwarz controls both $c_j(J)^2$ and $\mu_j^{4/3} b_j(J)^2$ by the right side of (8.5). Equation (7.2) and monotonicity $c_j(K)\le c_j(J)$ allow the supremum over $K$ inside the frequency sum. The ball costs $|K|^{2/3} b_0(J)^2$ after normalization. For a crossing interval, $|K_-|^{1/3}+|K_+|^{1/3}\le2^{2/3}|K|^{1/3}$. Separate derivative suprema on the union cost at most the sum on the halves.

For an $H^r$ convergent family the squared tail beyond $j=M$ is bounded by a constant times
$$
 2^{-M/4}\|v\|_{H^r}^2+
 \sum_{l\ge M/2}\mu_l^{2r}\|P_lv\|_2^2 .
$$
The latter is uniformly small by compactness. At fixed $j$, (8.3) and Bernstein give $\mu_j^4 |K|^{2/3}\|\delta v\|_2^2$ for the normalized squared observation. The solved equation gives $C L^2$ convergence of the time row using the strong spatial derivatives and uniform coefficient convergence. Tails therefore give all the norms of Proposition 9, including $C^1 H^{r-1}$ for $q$. Contractive smoothing preserves compatibility and the closed trace ball. Passing the mixed curls, flux differences and pointwise margin recovers the stated graph. The slope determines the height only modulo a constant until $F_0$ is fixed. The low height block is integrated and positive blocks cost $\mu_j^{-1}$ for gradient inversion.

**Evolution lines 237–313.** With $x=D_p(z+\beta_p(\tau-\sigma))$, the normalized velocity is $n_p^{-1}(\partial_\tau f-\beta_p\cdot\partial_z f)$. The spatial Jacobian is $\det D_p$ and $\xi_z=D_p^T\xi_x$. The enlarged family $Q_p\ge q_1/2$ therefore admits one $D$ in the stated norms. On both original graphs, at every face,
$$
 \|d_X f^i\|_{H^r},\ \|d_X f^i\|_\infty
 \le C_0 c_B\le\min(c_*/2,\sqrt{2q_1}/4).
$$
For $\delta=|p^1-p^0|\ge\sqrt{2q_1}$, the two perturbations together cost at most $\delta/2$ pointwise. Otherwise the exact quadratic correction on the affine segment is $-\theta(1-\theta)m^{-1}(p^1-p^0,p^1-p^0)$, leaving $Q_{p_\theta}\ge q_1/2$. At the common comparison face the interpolated perturbation costs at most $c_*/2$.

[I] Proposition 40 requires strict regularity. Its local calculation (15.2) takes any two classical timelike solutions. In elapsed time $h$ with $\tau=\tau_*+\epsilon h$, the derivative of the integral of $\sqrt{Q(P^0)}\,\mathfrak j^0$ on $B_{R-h}$ has boundary term
$$
 -\int_{\partial B_{R-h}}\sqrt{Q(P^0)}
       (\mathfrak j^0+\epsilon\,\omega_i\mathfrak j^i)\,dS_z\le0 ,
 \qquad \omega=(z-z_*)/|z-z_*|.
$$
Indeed the stress current using $T$ is future causal or zero for the graph and hence for $m$. The time density is $S(T,T)d\mu_g$ as a measure. The interior error costs the two local Hessian suprema times the energy, sufficient for zero difference only. The extension in [I] (15.3) needs smooth traces near the closed ball. Poincaré after mean subtraction cancels the inverse radius of the radial cutoff. The reflected height differs by $O(\delta')$ in a seam of width $\delta'$, so the extra gradient cost tends to zero for each fixed smooth pair.

Fix this extension before choosing $M$. Its $H^r$ size divided by $M$ fits the remaining $c_*/2$, and the comparison cost after summing uses only its $L^2$ size. The intermediate launches reach the intended face for $d\le1$ since $n_p\le1$. Repeating on the original graphs costs at most $\lceil2/\inf n_p\rceil$ steps. Smoothing each physical perturbation at its own launch keeps the reserve. Strong convergence on finite balls passes (8.6) for every pair of common faces. The velocity integral uses the fixed final ball contained in every intermediate ball.

## Local identification and assembly

**Uniqueness lines 11–71.** The spatial chain rule, divergence equation and mixed curls on a compact cylinder give $\partial_\tau(\pi,w)=(-\operatorname{div}_z(w/\sqrt Q),\partial_z v)\in L^\infty_\tau L^2_z$ with $\pi=-v/\sqrt Q$. The inverse $v=-\pi\sqrt{(1+|w|^2)/(1+\pi^2)}$ is smooth on the bounded range. Local $L^2$ Lipschitz representatives therefore extend to included faces. Weak compactness preserves the $H^r$ bound on all slices. Interpolation with $3/2<b<r$ recovers uniform spatial continuity and the margin, and gives strong $H^1$ continuity. The spatial flux derivative is now continuous into local $L^2$. The inverse Taylor error after division by elapsed time is bounded by a constant times the supremum increment, tending to zero. Hence the full time derivative exists strongly in local $L^2$, one-sided at a face. Multiplying the inverse metric by $Q$ gives $-(1+|w|^2),vw_i,Q\delta_{ij}-w_iw_j$ in the three blocks. This verifies both the sign and the factor two in (9.1). Continuous first derivatives give the height representative with its prescribed trace.

In (9.2) dilation costs $R^{r-3/2}=R^{1/6}$. Center subtraction or one derivative on the low block gives the radial integral $\int_0^2\rho^{4-2r}\,d\rho<\infty$ after Cauchy–Schwarz. The high block controls its own center value by $H^r$ embedding. Integrating the centered gradient controls the height, and one more derivative on that gradient controls the cutoff error in $H^2$. The extension is compatible with no extra norm of a competitor.

**Uniqueness lines 75–138.** All launches use a common dilation before the plane charts. Fix $s$ and vary only the second launch. On $B_R$, $Y_s(s)=P(s)$ and (9.1) gives $\partial_\tau Y_s(s)=\partial_\tau P(s)$ in $L^2$. For either order of the endpoints and $s+\delta$ between them,
$$
 R-|s+\delta-\tau_*|-|\tau-s-\delta|=R-d.
$$
Apply (8.6) from $s+\delta$ and bound its base error on $B_R$ by $o_s(|\delta|)$. This uses only the one fixed tangent, with one-sided continuity at the ends. Testing against any fixed $L^2$ function gives constancy by the mean value theorem. On a buffered cone of dependence of an interior point take a common $R$ by finite covering. For a current radius $b\ge R$, the union of balls of radius $R-a$ about centers at distances at most $b-R$ is the open ball of radius $b-a$. With $a\le R/2$, iteration reaches the point. Continuity gives the side and tip. This argument needs no spacetime bound or strong top-order continuity of the competitor.

**Assembly lines 5–76.** The localized list in (10.1) follows by bounded overlap at orders zero and two, interpolation, then point evaluation at $r>3/2$. The height correction is linear in the spatial gradient by integration. The squared scaled norm is comparable to $R^{-3}\|G\|_2^2+R^{2r-3}\|G\|_{\dot H^r}^2$. Choose one $R$ for the bounds before any chart. Supply $C_p^{-T}E_i$ at $D_p^{-1}x$ and pull back by $C_p$ before restoring units. This cancels the shift in the trace. The volume change $R^4/\det C_p$ and test derivative $C_p^T/R$ give $R^3/\det C_p$ with the chart flux. On either time face $n_p\det D_p/\det C_p=1$ with the corresponding orientation. The patches agree by Lemma 10 on each overlap, with height constants fixed at the base. On $|\tau|\le R/2$ even radius $3R$ stays inside each patch. The glued margin is at least $3q_0/4$.

**Assembly lines 79–170.** For one input block $l$, bounded overlap precedes spatial projection. The square sum of cell norms dominates the mixed norm since the time exponents are $2,\infty$. For $j\le k+l$, the output kernel mass suffices, including $j=0$. For $j>k+l$, two derivatives of the cutoff product and annular inversion gain $2^{-2(j-k-l)}$. This gives precisely $k_b$ of (10.3) with both tails summable. Constants are restricted by the cell cutoff. Partition derivatives cancel in the full derivative series by equality on overlaps.

The spatial maps and inverses move indices a bounded distance on both sides. The time derivative includes $(D_p\beta_p)\cdot\partial_x$ and the normalized observation costs $n_p^{-1/2}h_*^{-1/6}=n_p^{-1/3}(n_ph_*)^{-1/6}$. For slope energy, full derivative and observation, the three powers of $R$ respectively are
$$
 3/2-r,\qquad -1+3/2-(r-1),\qquad 1/2-1/2-1/6 ,
$$
all $-1/6$. Taking the interval supremum separately for each block and then summing gives (10.4). Omitted cells tend to zero by (10.1). The same estimates on tails at fixed $R$, using the convergent input lists and the two summable kernels, are uniform for a converging sequence including its limit.

In scaled physical variables the longest comparison has duration one. Base balls of radius three have bounded overlap, target balls of radius at least two cover, and restoring height multiplies elapsed scaled time by $R$. This gives both lines of (1.2), even from one outer face to the other. Thus slopes converge in $C L^2$ and each fixed observation block costs at most $C\mu_j^2|J_0|^{1/3}\|\delta G\|_2$. Uniform tails give $X_r$ and $\mathcal N$ convergence. Equation (9.1) upgrades the time row first in $C L^2$, then by tails in $X_{r-1}$. Integrating the velocity from the given height trace and inverting the spatial gradient on positive blocks proves the claimed $C H^{r+1}\cap C^1 H^r$ topology for height, with slope in $C H^r\cap C^1 H^{r-1}$. Uniqueness identifies overlapping admissible local intervals, including after translation.

## Attempts to break the argument

- The exact planes $p^\pm=(\sqrt2,\pm2,0,0)$ have $Q=3$, physical inverse entry $H^{11}=-1/3$ and midpoint margin $-1$. They defeat both an unconditional physical symmetrizer of the form in §8.1 and an unguarded affine interpolation. The normalized chart and large separation branch in §8 cover them.
- Fix $0\le c<1$ and $0<d<R$, $d<1$. The exact null wave $\phi=\delta f(z_1-\tau)$ has $Q=1$. Choose a smooth bump supported strictly below $-R$ with $f'(-R-\epsilon)\ne0$ and $0<\epsilon<(1-c)d$. At time $d$ its slope is nonzero at $z=(d-R-\epsilon,0,0)$ inside $B_{R-cd}$. Multiply the two smooth traces by a compact cutoff equal to one on $B_{R+d+1}$ and take $\delta$ small for the plane construction. Classical agreement on the speed-one cone preserves this test. Base slopes vanish on $B_R$. This rules out slower uniform contraction and is consistent with (8.6).
- At the zero plane take $F_0=\delta\lambda^{-7/6}\psi(\lambda x)$, $F_1=0$, $\lambda=2^j$, with a real Schwartz profile supported in Fourier space where the unit annular multiplier is nonzero. The compatible slope has $H^r$ size comparable to $\delta$, $L^2$ size comparable to $\delta\lambda^{-5/3}$ and a fixed fraction of the weighted energy at $j$ on the initial face. The trace is timelike and $\delta$ may be fixed small. Thus bounded data plus low norm convergence cannot supply uniform top tails. Placing finitely many such blocks with disjoint time bumps gives a bounded running $H^r$ norm while $X_r$ grows as the square root of their number. This last array only tests the order of the norms. Equations (2.6), (8.5) and converging data supply the missing summability in the actual proof.

No repair to §§8–10 is indicated by these tests. This review leaves the validity of the two assumed estimates to their separate audits.
