# Independent referee report on Theorem 1

27 December 2026

**Version reviewed.** *The Cauchy problem for timelike minimal graphs in three space dimensions*, research draft dated 27 December 2026, frozen publication 17 final. I obtained the expanded SHA-256
**3C3A05C8C0E3D28695EA494A4467441B91E1D7D305EA817E7C7F0AE81E215334**
by replacing the input commands in the raw driver bytes with the corresponding raw TeX bytes. All line references below are to the individual frozen files, with the first line numbered one. The manifest is at the end.

## Recommendation and scope

**Theorem 1 is supported under the stated inputs.** I could reconstruct the argument. I found no unsupported inference needed for the theorem and no counterexample to its conclusions. I recommend minor expository revisions. This is an independent mathematical opinion about this version.

I read the theorem before the proofs, then read the entire driver, all included files and the notation package. I used the project conventions as directed for notation only. My mathematical inputs were the frozen paper and ordinary analysis. The cited geometric and wave results enter as context in introduction lines 1–70. I found no step requiring their conclusions, any gauge transfer from them, or a separate low regularity solution theorem. I have not adjudicated the historical comparisons, priority, or the accuracy of the bibliography against the external editions. I did not consult working proofs or previous assessments, compile the paper, or run project checks.

My first question about the scope of an estimate arose in counting lines 235–273. The observation budget had been chosen for a finite list of exponents at lines 58–68. A short interpolation given below proves the displayed continuum assertion with that same budget. Even if that paragraph were removed, comparison lines 81–130 use only the listed exponents. There is no missing mathematical input at that point. The first formula for which I would **decline an extension** is counting lines 302–325 with $\Delta=0$ and no extra weight. The paper explicitly leaves that case open for existence.

### What the conclusions quantify

For each $8/3<s<\infty$, $a=s-1$, $r=\min(a,7/4)$, and each bounded slope radius $M$ and margin $q_0>0$, the same two-sided physical time works for all real compatible data of theorem lines 49–99. At fixed $r$ it costs neither a higher slope norm nor the height ball. The stronger of two solutions in the cone argument may use any $5/3<r\le7/4$. The competing slope needs only local $L^\infty_\tau H^{5/3}_z$ and a locally uniform positive margin through included faces. This distinction is essential.

| Assertion | Verdict | Decisive steps |
|---|---|---|
| Distributional existence, traces, $Q(P)\ge3q_0/4$ | Supported | completion 190–334, assembly 112–176 and 323–339 |
| $X_r,X_a$ for the slope, full derivatives one order lower, $\mathcal I^{1/2}$ and $X_s$ for the height | Supported | propagation 550–647, counting 275–390, comparison 432–504, completion 237–312, assembly 249–342 |
| Uniqueness against the stated local competitors in both time directions | Supported | traces 7–57, short 37–124 and 169–345, cones 241–416 |
| Dependence in every stated norm | Supported | completion 221–334, flow 12–114 |
| Continuous local flow and openness of its domain | Supported | flow 187–243 |
| Persistence on the same maximal interval and the limit at either finite endpoint | Supported | flow 118–183 and 245–264 |

The logical order matters. The estimates on a given smooth graph first assume small slope and bounded mass. The projection argument propagates the separate frequency suprema under this hypothesis. The optical estimate and count then improve the hypothesis. A separate regularized construction supplies exact smooth graphs on which this reasoning can be used. Integer energies extend them. Comparison, convergence of tails, and localization produce the solution. The endpoint comparison of an arbitrary competitor only needs these estimates on short smooth launches. Nowhere did I need the mass estimate on that competitor.

## Geometry, energy and propagation

**Chart and signs.** In geometry lines 21–151 the shear in $C_p$ preserves the slices. Direct multiplication gives $D_p^2\beta_p=p_0p'$ and $-n_p^2+|D_p\beta_p|^2=-1+p_0^2$. Thus $\det C_p=\sqrt{Q_p}$, $0<n_p\le1$, and the normalized density is $\varrho=\sqrt{Q(P(q))/Q_p}=a_0/a_q$. In particular $n\,dt\,d\mu_g=\varrho\,dt\,dx$ and $T=-nHdt$. The shift in the normalized equations has sign $+n^2H^{0i}$. The time covector stays timelike even for physical $|p_0|>1$ with a sufficiently large spatial tilt. In that example the physical inverse spatial block can have a negative eigenvalue. Smooth lines 272–292 use the positive normalized block, so the example is covered.

Projecting $Z=(0,1)$ gives $Z=\mathcal E_v U_v+a_v\nu_v$. On any closed slope the connection and graph form are therefore $U_v^\rho\partial_\alpha v_\beta$ and $a_v\partial_\alpha v_\beta$. The Gauss tensor in the stated slot order gives
$$
\mathbf{Ric}_v(V,V)=(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)
 -H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot)).
$$
Only the exact solution has zero trace. Both terms appear in rays 252–265. The normal identity $\square_{\mathbf g}\nu=-\Theta_{\alpha\beta}\Theta^{\alpha\beta}\nu$ and $\varrho a_q=a_0$ give the same cross term $2H(da_q,dv)$ on expanding the two sides of geometry 148–152. This checks the normalization of the vertical linearization, including its source measure.

**Frame.** I checked the full difference in geometry 270–352. Write $v=s_j$, $v_-=s_{j-1}$ and $w=q_j$. Differentiating $R_j=I-U_v\otimes w$ gives
$$
\partial R_j+(U_v\otimes\partial v)R_j
 =U_v\otimes\partial v_--a_v^2H_v\partial v\otimes w .
$$
The $R_jD_-$ subtraction then contributes $U_v-R_jU_{v_-}=a_{v_-}^2 H_vw$ in the first term. This removes the unpaired $\partial w$ for each coordinate derivative. The Gram change is negative because the discarded normal is spacelike. Differentiation of the normalizing matrix uses $\partial G_j=D_j^T\mathbf g_vY_j+Y_j^T\mathbf g_v D_j$. Its increment is controlled since $\|D_-\|_\infty\lesssim E\Lambda_j$ and the coefficients change by $O(d_j)$. The sum is bounded by the convolution of $\sqrt{\mu_j}d_j$ with $2^{-|j-l|/2}$ paired with itself. This proves the full $O(B^2)$ covariant derivative and allows both differentiated frame entries in the scalar curl.

The high input term in $\partial_t s_j$ at geometry 248–260 costs $\mu_j d_k$ for $k>j$. Moving a spatial derivative to the kernel costs $\mu_j$ in $L^1$. Moving it to the coefficient uses $L^3$ there and $L^{3/2}$ on the original kernel. This also covers $j=0$. No solved equation is imposed on $s_j$.

**Currents and increments.** Energy 47–120 gives $\mathbf D^\alpha S_{\alpha\beta}=fG_\beta+G^\alpha\Omega_{\alpha\beta}$ with $\Omega=dG$. Since $T^\flat=-n\,dt$, the face density is $2\varrho\mathfrak j^0\,dx=2S(T,e_0)d\mu_g$. The shrinking cutoff has boundary factor $\vartheta'(2D\pm V\cdot x/|x|)\le0$. This works from a single finite trace, before assuming integrability of the global flux. After exhaustion, the difference between the square root of this energy and the Euclidean frame norm is $O(\delta_p)\|G\|_2$. The leading constant one used at propagation 377–379 is justified. The separate area current at energy 171–204 has coordinate divergence zero with no extra density. It has positive Hessian in its energy component even though the quadratic term of the area itself has a Lorentzian sign.

For the second time derivative in sources 52–119 I obtained for inputs $n\le k$, $k>j$, $M=2^j$,
$$
 M^{3/2}\mu_k^{-\gamma} f_k\sqrt{\mu_n}c_n
 =M^{3/2}\mu_k^{-(\gamma-1/2)} f_k\,2^{-(k-n)/2}c_n .
$$
The sum is at most $CM^{3/2-\delta}E_t B$. For the estimate independent of $B$, the split $\mu_*=M^{3/2}E_t^{-3}$ gives $M^{1/2}\Lambda_j E_t\mu_*^{1/3}=M\Lambda_j$ and $M^3 E_t^2\mu_*^{-4/3}=M E_t^6$. This prevents an uncontrolled pure time derivative in the phase correction. At sources 207–283 the connection increment contains the undifferentiated $q_j$ in every summand. A second time derivative lands only on truncated slopes in the supremum bracket. The algebraic Hessian row of lines 143–161 and the actual time derivative in $K_j$ serve different purposes.

In sources 322–360 the time integration of the source difference is at fixed displacement. At higher input $l>j$ in reconstruction 185–206 the separated product uses $L^1$ and the output kernel in $L^2$. The weight before the $\omega$ ratio gives
$$
 \mu_j^{\gamma+\delta+3/2}\mu_l^{-1-\gamma}\mu_l^{-\gamma}
 =(\mu_j/\mu_l)^{1+2\gamma}.
$$
For lower inputs the exponent is $3/2-\gamma$ in the opposite direction. Both remain summable at the allowed weight boundaries. The ball of $q$ uses the time row integrated from a trace. Plancherel inversion of the spatial gradient is used only on annuli.

**Spacetime average.** Propagation 74–175 is a key cancellation. Put $S=\sqrt a(B(t)+B(t'))+\mathcal I(q,[t,t']_*)^{1/2}$. The normal part of the derivative of the projecting frame pairs with $a_v\epsilon_F$, where $|\epsilon_F|\lesssim aS$. It costs $O(\sqrt a B(t) S)$ before division by $a$. With the projection fixed, the derivative of the moving ambient frame has projected normal part $O(S|\partial s_j|)$, with path integral $O(S^2)$. The two endpoint tails each cost $\sum_{l>j}(S d_l+d_l^2)\lesssim S^2$. These estimates first compare the frames at two points and only then divide by the scale.

For $\xi=q(y')-v$ the Jacobian of $y'\mapsto\theta_j$ is $a^{-4}\varrho_v(1+\xi(U_v))$. The ratio of graph volume to $a^4\,d\theta_j$ has square $1+a_v^2H_v(\xi,\xi)/(1+\xi(U_v))^2$. The signed correction is quadratic. The subtraction in propagation 197–206 still matters because a small nonzero mean would multiply the entire low frequency field. The adjoint in graph volume gives the plus sign on $\operatorname{div}_{\mathbf g}e_c$ at lines 226–231. Both the average and commutator kill constants. The supports strictly avoid the input time faces, including the case $a=|J|$ at the midpoint. This legitimizes the integration by parts and the source estimate at lines 332–379.

In the short flat comparison at propagation 454–481, exchanging $\partial_t(C\partial_i q_l)$ for $\partial_i(C\partial_tq_l)$ and two products puts the expensive derivative on the output for $l>j$. Each product uses $L^3_x$ and $L^2_x$ in space and convolution from $L^{6/5}$ to $L^2$. The two flat tests in lines 503–544 have equal norms because opposite temporal profiles conjugate each scalar eigenvalue on the two sound modes while leaving the transverse modes unchanged. All three eigenvalues stay away from zero on the observed annulus. For $\mu_j|J|<1$ and for the ball, the direct flat comparison suffices. The data leakage exponents at lines 562–579 exceed the weight losses. The only frequency sum needing the positive gap $\kappa$ is the displacement estimate. A common partition by mass absorbs it before iteration. Centering the weight at the observed block leaves $\kappa\ge1/8$, so the envelope in lines 621–630 follows with the supremum inside each block.

## Rays, oscillatory operators and counting

**The optical interval.** With the notation of rays 77–111, $D^2=d\int_I\Lambda^2$, $dK\le\sqrt2 D+D^2$, and $\int_I R^2\lesssim M\mathcal J$. The common interior launch is needed for the initial spatial Hessian $S_{ij}=-\mathcal C A_{ij}$. The future root has $Y_0=\beta_v\cdot Y_{\rm sp}-n_v|Y_{\rm sp}|_{g_v^{-1}}$, $V^0=|Y_{\rm sp}|_{g_v^{-1}}/n_v>0$. This yields $L'_v=V$, $L_v=b_vL'_v=T_v+N_v$ on the sphere and the graph time transport $W=n_v L_v$. Coarea uses $n_v b_v\,dt\,du\,d\mu_\gamma$. Contracting with the normalized generator would leave $n_v\,dt\,d\mu_\gamma$ for the flux.

The Hessian evolution at rays 267–319 follows by differentiating $S(V,\cdot)=0$. The differentiated vector contributes $-S H_v S$. The commutator on the covector contributes $-V^\rho V^\sigma(\mathbf R_v)_{\sigma\beta\rho\alpha}=-(\mathbf R_v)_{\alpha V\beta V}$. Neither a sign assumption on Ricci nor an optical foliation of the exact graph is needed. Starting on the invertible interval, the Riccati estimate closes since $\int\Lambda+dK=O(D)$ and the curvature integral costs $O(K)$. It implies $\|\partial_{x_*}\mathsf X-I\|\lesssim D<1/4$, improving the assumed $1/2$ uniformly. Continuity at fixed cutoff and contraction on the whole spatial slice then exclude a first failure. Differentiating the transported initial labels gives $\mathcal Z=(\partial_{x_*}\mathsf X)^{-1}$. In the induction at lines 337–388, a derivative on velocity costs $R/M$ or $1/(1+Md)$ before restoring a spatial factor $M$. The integral of $M/(1+Md)$ is at most one. Thus the high derivative Gronwall constants may grow with order without shrinking the basic time interval.

**Correction.** The ambient null vector $\mathcal E_vV$ has component $-a_q Vh$ along $\nu_q$. Hence the squared length of its tangent projection is $-a_q^2(Vh)^2$, and the projected vector in coordinates is $V-(Vh)U_q$. Differentiating the vertical component of the lift gives $dc=S(\cdot,U_v)+a_v^2 A_{\cdot V}$, whence $dc(V)=a_v^2 A_{VV}$. This removes the potentially larger $K$ from the cross term linear in $h$. The second derivative of $u+hc$ contains $c\,\partial^2 F$, whose $H_q$ trace vanishes. It uses the exact graph equation. These checks recover rays 469–555. In particular $\widetilde u$ is used with its defect throughout.

**Attempt to break the fixed-time bound.** The dangerous regime is $\lambda/M\gg1$ with $\lambda\|h\|_\infty$ large. Smallness of $\|dh\|_\infty$ alone would leave a spatially rough Jacobian in an argument by repeated integration by parts. The paper provides the needed Fourier integrability in operators 40–52. Indeed $|\xi|\widehat h$ is bounded in absolute value by a constant times $|\widehat q_{\rm sp}|$ on $|\xi|\ge M$, and
$$
 \left(\int_M^\infty r^{2-2(1+\gamma)}\,dr\right)^{1/2}
 \lesssim M^{-(\gamma-1/2)} .
$$
Consequently the chord average $a_h$ acts on kernels by an integral of left and right modulations of total variation at most $\tau$.

I checked the two distinct steps in operators 142–418.

1. The map $\Xi_\theta$ has differential $A_\theta$ in frequency. The identity $\partial_\theta(e_\theta\det A_\theta)=\operatorname{div}_\xi(e_\theta\operatorname{adj}(A_\theta)p_c)$ uses divergence-free columns of the adjugate. Replacing a column by $p_c$ in Cramer's rule shows that each determinant is affine in the independent vector $a$, since two columns from the increment would both be parallel to $a$. Thus exactly one rough chord factor at most is needed. For $W_\lambda=(1+|\xi|^2/\lambda^2)^{-2}$ the boundary term at radius $L$ is $O(L^3 W_\lambda(L))\to0$ at both ends. The compressed operator norm squared has a finite prior bound $(\lambda/M)^3/(8\pi)$ by polar integration. Parseval on eight box variables at order five allows the two separate summable weights $\langle n\rangle^{-5}$ and $\langle n'\rangle^{-5}$ on $\mathbb Z^4$. This is Cauchy–Schwarz at fixed frequency before integration. A sum of suprema of the Fourier coefficients would require an additional argument. The estimate on the actual substitution suffices for $H_*\le1+C(D+\tau)H_*$. There is no growing annulus in this absorption.
2. For separated spatial boxes the independent endpoint heights contribute $O(\tau/R_0)$ to the normalized frequency derivative, while the coarse mixed derivative contributes $O(D)$. The lower bound $1/2$ in lines 357–373 holds on the enlarged boxes. Four integrations by parts followed by the five box derivatives require nine derivatives on the amplitude. The resulting $R_0^{-4}$ sums in dimension three. The final profile comparison uses ten derivatives on $G$ since one derivative occurs in the divergence identity. It applies to the complete spatial output. Substitution of the true heights takes place after the smooth box estimates.

**Cauchy rows and wave error.** Waves 44–178 take $h,dh,H_q,U_q$ and other rough coefficients outside the smooth amplitude operators. At each slice the four principal contributions are bounded by $C\lambda\Lambda^2/M^2$, using $R/M\lesssim1$. The pure third time derivative costs $C\Lambda(\Lambda+E^6)/M$. The integrated error is therefore $O((\lambda/M)\mathcal J+D)$, with no output truncation. Local smoothness on compact spatial sets follows by compact frequency support. The lemma in energy lines 27–120 gives strong continuity of the gradient. In waves 187–266 the flat columns are $(1,\epsilon|\zeta|,\mathrm i\zeta)^T$. Pairing each with its own first two rows and summing cancels the odd entries. Thus $\mathcal G_s=2D_0^2+R_s$ has lower bound $\beta_0^2$ when $\|R_s\|\le\beta_0^2$. The relation $(2I+D_0^{-2}R_s)y=D_0^{-2}d_s$ gives the stated leakage into the whole complementary output. This holds at an arbitrary $s$ using the original launch time. The anti-linear symmetry sending $(\epsilon,\xi)$ to $(-\epsilon,-\xi)$ recovers the real solution.

**Dispersion.** For $s\le t$ the backward characteristic satisfies $X_s=x-(t-s)\omega+O_{C^1}((E+D)(t-s))$. Transport of $\partial_\eta\mathcal U$ gives the stronger label error $O(D|X_s-y|)$ at dispersion 54–83. Replacing it by $O(D S_0)$ would be problematic when the events nearly lie on one ray. For $r\asymp t-s$ the remaining correction satisfies $\lambda S_0 e_{st}^2\le3\mathcal V$. A cap of angular radius $C(\nu/S_0+e_{st})$ then has area $O(\nu/S_0)$ for $\nu\ge\lambda^{-1}$. On the rest of the strip the meridian derivative is at most $-c S_0\sin\theta$. Clipping to the strip proves the area bound even without global meridian monotonicity. For $r\ge2(t-s)$ the strip is uniformly away from the pole, also at equal times. For $r<(t-s)/2$ it is empty when $\nu/S_0$ is small.

Two radial integrations yield $O(\lambda^3/(1+\lambda S_0))$ for equal signs. Opposite signs are added after estimating the columns separately. On a measurable observation set of length $d'$ Schur gives $C\lambda^2\log(1+\lambda d')$. Maximizing over a finite list and exhausting a dense set justifies $L^\infty_x$ in this argument. For $p_t>2$ the reciprocal relation gives $\beta=2/p_t=2/p_x'-1$. The spatial level sum interpolates with power $\beta$, and $p_t'(2-\beta)=2$ yields the summable time-level kernel of dispersion lines 265–275. The small-set bound is $\lambda^{3/p_t}(d')^{1/p_t}$. These estimates incur no retarded endpoint substitution.

**Transfer.** I tested two potential losses in transfer lines 89–305 and 307–633. First, freezing the slope separately at every cell without square summability would cost the square root of the number of cells. Instead, with $a=\lambda^{-1}$, the relative area current has time component $|q-v|^2/(2Q_p)+O(E|q-v|^2)$. The derivative of the weight costs $C/a$ over at most $9a$. This transfers the minimum $\omega_C=a\Lambda_j(s_C)$ to all local weighted means with $\sum_C\omega_C^2\lesssim\mathcal I(q,K)$. For the frame, summation by parts in lines 127–149 costs the total variation of the matrices $M_l$, bounded by the sums of $d_l$ on the two slices. No factor counting projections survives. Freezing in the spatial convolution at the evaluation point $x$ keeps the projected system conservative. In particular $U'=U+(M^0)^{-1}R^0$ absorbs the time derivative of the coefficient error. Only the spatial derivative on the right in lines 252–255 costs $a^{-1}$. The inverse frozen multiplier is uniformly Schwartz after enlargement, since even its transverse eigenvalues are nonzero on $1/4\le|a\xi|\le3$.

Second, the remainder after subtracting a scalar wave need not have annular data. The supremum $\mathfrak S$ ranges over unrestricted inputs on all subintervals and is finite at fixed frequency by Bernstein. The longitudinal inverse costs $\lambda/|\xi|$, paid by $p_*(a\xi)$ at zero. The transverse multiplier bound $|p_*(a\xi)|/|\xi|\lesssim a$ offsets the time average of the curl. Its coefficient in the error stays independent of the auxiliary band. Dividing into $N$ pieces of equal source mass therefore yields the coefficient
$$
C\big(\sqrt{2/N}+\sqrt{2N}\,\beta_*\big)
$$
on $\mathfrak S$. Choosing $N$, then the band, then the small budget in that order closes the estimate. For the slope block, subtracting the time-independent $w^0=\mathsf S_{j-4}w(t)$ removes the large low input before differentiating $C^\alpha Z$. At lines 597–620 the product with $w^0$ uses both
$\|(1-\mathsf S_{j-4})A'\|_2\lesssim L_p a\mathfrak D_j(K)$
and $\|w^0\|_\infty\lesssim a^{-1}\omega_C$. The latter follows by parts against $q-v$ and the weighted exponents $1/6+1/3+1/2=1$. Thus the cell error retains $\omega_C$. Indices $j<4$ require no subtraction. The ball uses Bernstein directly.

**Counting and strict improvement.** At counting 136–163 I get $4\le A_{k+1}/A_k\le16$ from $\Lambda_k\le\Lambda_{k+1}\le2\Lambda_k$. A half-open crossing interval contains at most two powers of four, even when the ratio is sixteen. The costs at the two endpoint choices of $k$ are bounded independently of $j$. Interior crossings give $\sum R_j^{3/2}\lesssim d^{1/2}X$. The logarithmic observation sums by concavity on the actual piece lengths. With $\rho=2r-3$ the worst remaining power is $\lambda^{1/3-\rho}=\lambda^{-2\Delta}$. The $\ell^{3/2},\ell^3$ pairing and Young give
$$
 X\lesssim d^\rho e_{\rm in}^2+\Delta^{-3}d^{3\rho} e_{\rm in}^6.
$$
For $e_{\rm in}\le c\sqrt\Delta$ the worst contribution is $O(c^6)$, and the energy bound is $O(c\sqrt\Delta)$. The continuous moving-face argument at lines 361–390 strictly improves both bounds. The later radius uses $c\Delta^{3/4}$ so that $\Delta^{-3}e_{\rm in}^4$ stays bounded.

To clarify counting lines 235–273, set $a_*=9/28$. The case $0<a\le3\gamma/7$ has $a\le a_*$. At each output interpolate $L^\infty_tL^2_x$ at cost $\mathfrak D_j(K)$ with the estimate at $a_*$ using parameter $a/a_*$. The former follows from transfer lines 529–542 and the ball estimate. The factor is exactly $\mathcal W_j(a_*,d)^{a/a_*}=\mathcal W_j(a,d)$. Spatial square summation in finite $p_x$ and Minkowski in $L^{p_t/2}$ now give the displayed full-field estimate for the entire range.

## Construction, stability and strong limits

**Uniformity in the differentiability order.** In smooth lines 62–118 the commutator on $\Theta$ has one action giving $-\Theta H\Theta H\Theta$ and the other giving its opposite minus $\operatorname{tr}(H\Theta H\Theta)\Theta$. The derivative slot in the wave commutator contributes the Ricci term. Thus at order $d$ the error has three positive orders adding to $d+1$. Ordering the inputs and keeping one derivative on each of the next two after the largest gives the convolution square in smooth 169–180, including negative indices. For $\dot P_l$, $l\le0$, inserting $q_0+q_1=\mathsf S_1q$ is valid on its support.

The reverse comparison in smooth 182–249 avoids a smallness condition of the form $C_d E<1$. Normalize $D_d=1$ by dilation. The integral $\sup_x\int|\partial_xq(y)||x-y|^{-2}\,dy$ is invariant and finite by $L^{10/3}$ near and $L^2$ far. At each center at least half the directions have bounded line integral. Integrating the connection along these directions and averaging to radius $R$ gives a kernel of size $|x-y|^{-2}$ on $|x-y|\le2R$. Young's inequality from $p_{h+1}=2d/(h+1)$ to $p_h=2d/h$ needs reciprocal kernel exponent $1-1/(2d)>2/3$. The homogeneous factor is $R^{1-3/(2d)}$. The competing term has strictly negative exponent even for $h=1,d=2$. Hence each lower norm is bounded by a positive power of $Y_d$. The identity for ordinary spatial derivatives forces $Y_d$ bounded below at this normalization, independently of an order-dependent smallness hypothesis. The comparison constants can depend on $d$.

The regularization at smooth 308–468 honors a cutoff with either sign. Its symmetric energy uses $\mathsf M A^i=(\mathsf M A^i)^T$ in the normalized chart. The kernel first moment gives $R^{-1}\|\partial_xv\|_\infty$ against the $O(R)$ differentiated cutoff. The resulting time is bounded below by $c_*/(1+M_3)$ with uniform higher norms at fixed smooth data. The mixed time curl defect of the regularization disappears in the strong limit, as does the $O(R^{-1})$ residual in $L^2$. Exact-graph estimates are used on the resulting solution. The bound on $H^3$ at smooth 476–506 makes a restart possible before either putative end of length at most one.

**Energy and negative comparison.** For $(U_1,U_2,Z)$ in comparison lines 53–137 the time reciprocals before shifting are $(8,8,12)/28$. The smallest frequency receives $+1/28$ and the largest $-1/28$. After using $\min(1,(\mu h)^{2a/3})\le(\mu h)^{\gamma-2/3}$ on the two graph factors, the time power becomes $2\gamma-1$ and the remaining frequency factor is
$$
2^{-(\max(i,l,j)-\min(i,l,j))/12}
\le 2^{-(|i-j|+|l-j|)/24}.
$$
This sums absolutely against the two $\ell^2$ sequences. In particular there is no loss at $\gamma=2/3$. The smallest reciprocal on $Z$ is $11/28>1/3$, so its ball uses $L^6$ followed by convolution into the higher spatial exponent. The spatial primitive with $L^2$ gradient has a unique representative in $L^6$ modulo constants, obtained by truncating away from frequency zero and infinity. Subtracting this one constant before multiplication by $a_q$ leaves the source unchanged. The preliminary estimate at comparison 191–215 justifies finiteness before the two absorptions at lines 217–231. Only those preliminary constants can involve a high graph norm.

For a step of length $\delta$ in the compatible data path, the symmetric $H^2$ estimate costs $C_{\rm pair}\delta$ and the divergence-form Taylor residual costs $C_{\rm pair}\delta^2$ in both $L^1L^2$ and $L^1L^{6/5}$. The first comparison survives summation because $N(1/N)^2\to0$ for each fixed pair. For the second, $A_q=a_qH$ is symmetric and its momentum $\pi_q(v)=-A_q^{0\beta}\partial_\beta v$ includes the shift. Multiplication by the entries and by $1/A_q^{00}$ acts on $\dot H^{-1}$ by testing against $\dot H^1$ and using the spatial $L^3$ derivative. Thus the full negative norm is equivalent to $\|v\|_2+\|\pi_q(v)\|_{\dot H^{-1}}$ once the constant of $v$ is fixed. The current $wA_qdv-vA_qdw$ has time row $v\pi_q(w)-w\pi_q(v)$ and divergence $w\mathcal L_qv-v\mathcal L_qw$ in coordinate volume. The terminal perturbation uses the already proved $L^2$ comparison from the observation time. Its error tends to zero for fixed tests before taking the dual suprema. This proves both lines of comparison 21–28 without a differentiable solution map or a separately assumed linear evolution.

**Tails and limiting data.** Splitting the trace at the output index in comparison 453–504 yields decay $2^{-2(k-a)(j-l)}$ from the integer estimate for $l\le j$ and $2^{-2(1+a)(l-j)}$ from the negative comparison for $l>j$. For the latter $\|P_0v\|_2\lesssim\|v\|_{\dot H^{-1}}$ is valid. The input tail starts outside the unit ball, so even at $j=0$ its negative norm is finite. In completion 247–273 differentiating the telescoped solved equation gives the exponents $k+1-b$ and $b-1$ with positive signs on their respective decays. They are positive at both orders of the theorem. The uniform vanishing tails in completion 290–312 retain the factor $h^\rho$ even across zero. On finite outputs the cost $h^{1-\rho}\mu_{J_0}^4$ stays bounded as $h\downarrow0$. Consequently the approximations are Cauchy in the strong norms, including the mass of the difference. Contractive smooth cutoffs used for density keep the threshold when the given profile has norm larger than one. The flux differences pass in $C L^2$ on the fixed coefficient ball. Closedness recovers the prescribed spatial gradient and integration of the time derivative recovers the height.

For physical cones, completion 42–93 gives $A^2-D^2=Q^{-1}(P_{\rm t}-\epsilon P'\cdot\omega)^2$ and $A>0$. With the inward normal $N=-\epsilon\nabla s_z/D$, the side contribution subtracted from the current has coefficients $(A+D)/4,(A-D)/4,A/2$, all nonnegative. This works also in the characteristic case $A=D$. The $C^2$ agreement implication only uses zero initial difference. For the stronger smooth comparison on physical balls the extension in lines 95–124 is made once, then divided by a sufficiently large path length in steps. The segment of planes has margin at least $q_1/2$ when $|p^1-p^0|<\sqrt{2q_1}$. In the complementary case pointwise comparability to the plane difference suffices. The estimate on different planes thus avoids any global norm of their constant difference.

## Uniqueness at the competing regularity

**Traces.** In traces 21–56 the pair $(\pi,w')=(-v/\sqrt Q,\partial_z\phi)$ has a local $L^\infty_\tau L^2_z$ derivative by the divergence equation and mixed derivatives. The inverse $v=-\pi\sqrt{1+|w'|^2}/\sqrt{1+\pi^2}$ is Lipschitz on the bounded range. Weak compactness then retains the endpoint Sobolev bound on every face. Interpolation yields strong continuity above $3/2$ at an order below $5/3$. This makes differentiation of the inverse in $L^2$ valid and supplies the solved physical equation. The choice of an interior average for the height fixes the additive constant. Thus the local smoothed slope used later really is differentiable at every observation time, including one-sided faces.

**Smoothing and a sharp test.** In short 47–112, for $k\le l$ with the derivative on the lower block the $L^{6/5}$ bound is $Ce^2m_km_l\mu_k^{-2/3}\mu_l^{-7/6}$. For $l\le j$, division by $e^2\eta^{11/6}$ leaves $2^{-(j-l)/6-(l-k)/3}$. For $l>j$ one gets at least $2^{-|j-k|/3-7(l-j)/6}$. Putting the derivative on the product handles the other placement because the sum of $L^4$ block norms is $O(e\eta^{11/12})$. Multiplication by $d\mathsf A^i$ uses the same dual product estimate as in the momentum argument. No frequency exclusion at low output is needed.

I tested the exponents with a physical plane $p=(0,P,0,0)$, $P\ne0$, and an initial perturbation $V=(v,0,0,0)$ with
$$
 v(z)=\epsilon N^{-1/6}w(Nz),\qquad N=2^j,\qquad
 w\in C_c^\infty(\mathbb R^3)
$$
for a nonconstant real profile. This is compatible, $\|V\|_{H^{5/3}}\asymp\epsilon$, and $Q=1+P^2-v^2$ stays uniformly positive. The only varying entry is the velocity. The first mixed coefficient of the physical solved equation is exactly $2Pv/(1+P^2)$. It follows that
$$
 (f_j)_{\rm t}=\frac{P}{1+P^2}\partial_1\big(S(v^2)-(Sv)^2\big).
$$
Choose $w$ varying in a translate of a region of positive kernel density. The variance profile $\kappa*w^2-(\kappa*w)^2$ is nonzero and compactly supported, so its first derivative in direction one cannot vanish identically. Scaling the derivative gives
$$
 \|f_j\|_2\asymp\epsilon^2 N^{-5/6},\qquad
 \|f_j\|_{\dot H^{-1}}\asymp\epsilon^2 N^{-11/6}.
$$
This saturates both trace estimates in the allowed plane family. It also explains why the small gap between $16/9$ and $11/6$ must be respected. This test is on compatible initial traces, with no assertion of loss of uniqueness.

**Short smooth evolutions.** For an explicit feasible choice in short 133–136, take $\theta=9/5$, $\sigma_0=67/100$, $\sigma_1=673/1000$, $\sigma_2=1003/1000$. Then $2/3<\sigma_0<\sigma_1<3\theta/8$ and $1<\sigma_2<3\sigma_0/2$. The propagated envelope withstands the ratio $\sqrt{1+|l-n|}\,2^{|l-n|/32}$. For $l\le\sigma_2j$ the coarse index $\lfloor2l/3\rfloor$ is a distance at least $(\sigma_0-2\sigma_2/3)j$ below $\sigma_0j$. Consequently the term involving the coarse mass in short 216–243 costs $Y/(1+l)$ plus an exponentially small multiple of the full mass. The weight through $\sigma_0j$ gives $Y\lesssim R_j(v)^2(1+Y)$. For $l>\sigma_2j$ the factor $(1+j)2^{-(\sigma_2-1)j/16}$ is bounded. The constants can be large but are independent of $j$. The temporary hypotheses improve on every segment from zero of length at most $h_j$. The short $L^2$ comparison precedes the short negative comparison. The latter uses a smaller admissible launch radius so the terminal test can restart on the same time scale.

**The moving ball.** In cones 30–131 the primitive modulo its mean is essential for the spatial row. The four reflection coefficients have
$$
 \sum c_i=1,\quad \sum(-i)c_i=1,\quad
 \sum i^2c_i=1,\quad \sum c_i/i=-1 .
$$
The last identity cancels the velocity test trace after including the radial Jacobian. The first three imply matching through order two, giving an $H^3$ height extension and $H^2$ slope extension. At derivative order three the smoothing correction in the outer collar still tends to zero in $L^2$ by its shrinking volume. The extension block losses $2^{-(l-k)/3}$ upwards and $2^{-5(k-l)/3}$ downwards dominate the window ratios. The approximation in the collar therefore preserves admissibility with the slack used at cones 168–186 and 328–335.

The common plane on a small physical cone uses joint continuity of both slopes and $R^{b-3/2}$ from the centered cutoff estimate at cones 191–235. It may depend on the two solutions for uniqueness. It plays no role in the uniform existence radius. On a segment with $D(a)\le2^{-\theta j}$, the negative norm after extension recovers the middle weight through $\sigma_1j$ at cost $\sqrt{1+j}\,2^{(8\sigma_1/3-\theta)j}=o(1)$. Above that range the middle weight is bounded. Smoothing and the extension control the last weight independently. The reference uses its strictly higher slope order for the middle weight. This is the only place requiring that asymmetry of regularities in this step.

In cones 337–388 it is the target ball that stays fixed while the launch time varies. At fixed $a,j$ the extra collar allows either sign of the difference quotient at interior times. The derivative of the local mismatch is precisely $\epsilon f_j(a)$, which has only a velocity component. The remainder is $o_{a,j}(|h|)$ in local $L^2$ and hence in the local negative norm. This proves continuity and the bound on the upper right derivative without a uniform collar or differentiability of the extensions. Subtracting a linear function of slightly larger slope rules out a positive final value by the minimum principle. Thus there is one amplification factor per interval of length $h_j$, independent of the number of times used to compare launches within it. The cumulative error is at most
$$
 C_4^{1+(1+j)a_*} a_*\,2^{-11j/6}=o(2^{-\theta j})
$$
after $a_*\log_2 C_4<11/6-\theta$. This excludes first contact. Exhausting smaller balls and subdividing the cone finitely gives equality up to the side and both included faces. No spacetime estimate for the competitor was used.

## Assembly and the maximal flow

At assembly 53–108 the centered trace gains $R^{r-3/2}$ uniformly per cell. In the square sum the plane values themselves cost $\|G(R\,\cdot)\|_{H^b}$ by the translated cutoff estimate and $b>3/2$. For the cutoff on the primitive one needs at most $\lceil b\rceil-1\le b$ derivatives of the slope. The uniform radius chosen in lines 128–136 is consequently independent of the upper order. In the chart pullback the physical flux against a test gradient acquires $C_p$ and the constant $R^3/\det C_p$. The graph volume is $R^4\sqrt{Q/Q_p}\,dt\,dx$. The two formulas are consistent. Agreement is on cones of physical speed one, with partition supports strictly inside even at the terminal times.

At assembly 192–243 the products have bounded spatial overlap **before** projection. A derivative of order $d>b$ costs $(\mu_l/R)^d$. Writing $R=2^{-k}$, the resulting convolution kernel has decay $d-b$ above $j=k+l$ and $b$ below it. Bounded overlap of the projected functions would not be justified. For the energy the scaling factor is $R^{3/2-b}$, and for a full derivative it is $R^{-1}R^{3/2-(b-1)}$, the same. The observation at order $1/2$ has factor $R^{1/2-1/2}=1$. Since $\rho=2r-3$, $(|K|/R)^\rho R^{2r-3}=|K|^\rho$. The derivative of the partition cancels in the full sum because the slope is common on overlaps. The low height uses $\|P_0\phi_0\|_2$ and the integrated velocity. On annuli it follows from the spatial gradient. At the one fixed radius $R_*$ the terms $R_*^{-b}\|G\|_2$ in $D_b$ cost only the allowed constants. These computations give precisely theorem lines 60–76.

In flow 32–114, changing the compatible extensions to retain the limiting planes adds only $\chi_*\delta p_{i,0}$ and $\partial_y(\chi_*\delta p_i'\cdot y)$. Their square sum tends to zero by the trace estimate on differences. Each cell then uses a fixed linear chart. Strong convergence on a finite set of cells plus uniformly vanishing square tails yields convergence in all stated norms after the same synthesis. The comparison on cones justifies this choice of extension independently of the one used to construct each solution.

For persistence when $a<7/4$, flow 134–183 reuses the original small $H^r$ threshold and higher trace convergence with $k=\lfloor b\rfloor+1$. Both kernels in the differentiated tail estimate remain summable. A naive application of completion at the new order could impose larger lower-order data requirements. The proof avoids this. For the flow, the slope is continuous into $C_0$, so the infimum of $Q$ is continuous on the state path. A finite mesh with strict bounds gives openness and joint continuity. Restart and comparison glue the solutions on overlaps and give the group law. Higher-order states persist by iterating the same lower-order mesh. A failure of the stated **limit** at either finite endpoint would supply a sequence with bounded $H^r$ norm and margin bounded away from zero. The same two-sided time at every such slice contradicts maximality, with no hypothesis on the height ball or the upper norm along the sequence.

## Additional attempts to falsify the argument

* **Tilted null wave.** In the normalized chart let $u=x\cdot\omega-t$, $\alpha=du$, $L_0=m^{-1}\alpha$ and $F=f(u)$. Then $\mathbf g_q L_0=(1+f'\ell(L_0))\alpha$, and $Q(P(q))/Q_p=(1+f'\ell(L_0))^2$. For small $f'$ the graph is timelike and $H_q(\alpha,\alpha)=0$, hence $H_q:\partial^2 F=0$. The graph form has rank one and the curvature vanishes. On a tilt the coordinate connection and even the covariant Hessian of this optical function can be large. This tests the distinction between connection and curvature. For the uncut profile, a spatial low pass preserves dependence on $u$ and the corrected phase in that direction is again a function of $u$. To test local concentration take $f(u)=\epsilon N^{3/2-r}N^{-1}f_*(Nu)$ with $f_*\in C_c^\infty$ and $f_*''(0)\ne0$, and cut off the perturbation height and velocity on the initial physical slice by a bump equal to one on $B_{1/N}$ and supported on $B_{2/N}$. The perturbation slope has $H^r$ norm $O(\epsilon)$ by scaling and the margin stays positive. At unit rescaled size the smooth data have uniformly small $H^3$ norm. The smooth local argument therefore gives a fixed rescaled time, and smooth cone agreement recovers the exact example on $|z|<1/N-|\tau|$ for $|\tau|\le c/N$ with $0<c<1$. A second derivative of size $\epsilon N^{5/2-r}$ is compatible with the hypotheses. Cutoff destroys the global plane-wave identity for nonlocal multipliers. The example only tests the local geometry and causal argument.
* **Separate bursts.** Place unit weighted block sizes on $L$ mutually disjoint time intervals. The supremum of the slice square norm is one, whereas taking the supremum in each block first gives $\sqrt L$. This is a norm test. The proof at propagation 562–619 and assembly 218–243 keeps the more expensive ordering. It uses the cheaper norm only for individual coefficient estimates or after deriving a bound for the stronger norm.
* **Unweighted existence endpoint.** A sparse sequence of $H^{5/3}$ block sizes $d^*_{2^m}=1/m$ is square summable and has unbounded $\sqrt{1+j}\,d^*_j$. This rules out obtaining the displayed weighted endpoint input by a general $\ell^2$ embedding. Such a sequence can be modeled by velocity data with Fourier supports near the indicated dyadic radii and zero spatial slope, scaled down for a timelike margin. No ill-posedness follows. The theorem assumes a strict gap for construction and obtains the endpoint only in the comparison class.

## Editorial recommendations

1. Add the one-line interpolation at counting 235–243 to explain the fixed budget for the continuum of reciprocals.
2. At operators 308–333 call out that the whole-space integrable weight is the reason the same $H_*$ occurs on the right. At transfer 461–481 make the analogous quantifier order explicit near the proposition statement. Both mechanisms are proved in the text and are particularly easy to miss in a long paper.
3. Near short 133–145 include a concrete choice of the four exponents and explain that the small margin permits very large fixed comparison constants. The displayed trace test above would also motivate the specific power $11/6$.

I have no remaining proof objection for Theorem 1. These suggestions do not enlarge the theorem, supply an unproved auxiliary estimate or resolve existence at $s=8/3$.

## Raw input manifest

The prefixes below use the first twelve uppercase hexadecimal digits of SHA-256 on the original bytes. Locator ranges are inclusive.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [main.tex](../review/2026-12-27-publication-17-final/main.tex) | lines 1–65 | 3E142EB18A4E |
| [theorem.tex](../review/2026-12-27-publication-17-final/sections/theorem.tex) | lines 1–99 | 7BA10FD03844 |
| [introduction.tex](../review/2026-12-27-publication-17-final/sections/introduction.tex) | lines 1–221 | 702644CE278D |
| [geometry.tex](../review/2026-12-27-publication-17-final/sections/geometry.tex) | lines 1–354 | 13622645D624 |
| [traces.tex](../review/2026-12-27-publication-17-final/sections/traces.tex) | lines 1–57 | 651A0D6CA847 |
| [energy.tex](../review/2026-12-27-publication-17-final/sections/energy.tex) | lines 1–211 | 64824FCC7B06 |
| [sources.tex](../review/2026-12-27-publication-17-final/sections/sources.tex) | lines 1–457 | F56409F9D2C0 |
| [reconstruction.tex](../review/2026-12-27-publication-17-final/sections/reconstruction.tex) | lines 1–253 | 49DC7541BDA3 |
| [propagation.tex](../review/2026-12-27-publication-17-final/sections/propagation.tex) | lines 1–652 | 45392886B548 |
| [rays.tex](../review/2026-12-27-publication-17-final/sections/rays.tex) | lines 1–572 | BCADC91BEE7B |
| [operators.tex](../review/2026-12-27-publication-17-final/sections/operators.tex) | lines 1–424 | 399F9EAFDD49 |
| [waves.tex](../review/2026-12-27-publication-17-final/sections/waves.tex) | lines 1–281 | 5A7BA2934920 |
| [dispersion.tex](../review/2026-12-27-publication-17-final/sections/dispersion.tex) | lines 1–280 | 6EC186B24448 |
| [transfer.tex](../review/2026-12-27-publication-17-final/sections/transfer.tex) | lines 1–650 | 5B2DAD19D718 |
| [counting.tex](../review/2026-12-27-publication-17-final/sections/counting.tex) | lines 1–390 | 740662B9B540 |
| [smooth.tex](../review/2026-12-27-publication-17-final/sections/smooth.tex) | lines 1–512 | 98B7E6FD008C |
| [comparison.tex](../review/2026-12-27-publication-17-final/sections/comparison.tex) | lines 1–525 | 19407752ACB0 |
| [completion.tex](../review/2026-12-27-publication-17-final/sections/completion.tex) | lines 1–369 | 61C5D5860187 |
| [short.tex](../review/2026-12-27-publication-17-final/sections/short.tex) | lines 1–345 | E49073CD95F2 |
| [cones.tex](../review/2026-12-27-publication-17-final/sections/cones.tex) | lines 1–416 | 000FA001E00B |
| [assembly.tex](../review/2026-12-27-publication-17-final/sections/assembly.tex) | lines 1–342 | 93D1647589AA |
| [flow.tex](../review/2026-12-27-publication-17-final/sections/flow.tex) | lines 1–264 | A80940747C9A |
| [references.tex](../review/2026-12-27-publication-17-final/references.tex) | lines 1–41 | 8A60E3F5EC12 |
| [krs.sty](../../tex/krs.sty) | lines 1–31 | 96D39B73944D |



