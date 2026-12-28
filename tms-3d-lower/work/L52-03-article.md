# L52-03 · Independent review of the integrated §13

27 December 2026

**Verdict.** I find the four assertions in §13 supported under their stated hypotheses and the precise earlier results cited below. I found no unsupported line in this section. The argument proves the smooth common interval in the normalized chart. The opening expressly leaves the comparison and rough Cauchy problem unfinished.

I used the submission `review/2026-12-27-publication-11-submitted/`, the shared style and elementary background. Line numbers below refer to `sections/smooth.tex` unless another file in `sections/` is named. Earlier propositions are inputs to this review. I checked how §13 uses earlier results. Reproving the dispersive sections was outside this review.

| Assertion | Scope and finding |
|---|---|
| `prop:integer`, lines 48–118, 254–268 | Supported for every integer $d\ge0$, either direction from any $s_0\in K$, on an exact smooth graph with $E\le\varepsilon$, $5/3\le r\le7/4$. One $\varepsilon$ works for all $d$. No mass threshold enters. |
| `lem:integer-slice`, lines 122–252 | Supported for all $d\ge2$, including the time slots and arbitrarily low homogeneous frequencies. |
| `lem:local-construction`, lines 270–468 | Supported on $\lvert t\rvert\le c_*/(1+M_3)$ for smooth compatible data with $\lVert q_*\rVert_\infty\le\eta/2$. The stated uniqueness class is timelike $C^2$ solutions with slopes in $C H^3$. |
| `prop:smooth`, lines 10–40, 474–512 | Supported for $5/3<r\le7/4$ and $e_{\rm in}\le c\sqrt{\Delta}$. The estimates apply separately from zero on both closed halves. Only the height norm requires $F_0\in L^2$. |

## Curvature, columns and energy

I used `geometry.tex` 34–77, 95–133, 156–217 and `energy.tex` 12–79, 84–119, 129–169, 171–205. Here $H=\mathbf g^{-1}$, $\Theta_{\alpha\beta}=a_q\partial_\alpha q_\beta$, and $\mathbf R_{\lambda i\mu\alpha}=\Theta_{\lambda\mu}\Theta_{i\alpha}-\Theta_{\lambda\alpha}\Theta_{i\mu}$. Codazzi and $\mathbf D^\nu\Theta_{\nu\beta}=0$ reduce $\square_{\mathbf g}\Theta_{\alpha\beta}$ to the action of $H^{\mu\nu}[\mathbf D_\mu,\mathbf D_\alpha]$ on the $\nu,\beta$ slots. With $C=\Theta H\Theta H\Theta$ and $S=\operatorname{tr}(H\Theta H\Theta)$, those two terms are respectively

$$
 -H^{\mu\nu}\mathbf R^\rho{}_{\nu\mu\alpha}\Theta_{\rho\beta}
 =-C_{\alpha\beta},\qquad
 -H^{\mu\nu}\mathbf R^\rho{}_{\beta\mu\alpha}\Theta_{\nu\rho}
 = C_{\alpha\beta}-S\Theta_{\alpha\beta}.
$$

For a covariant $Z$ the commutator with $\mathbf D_\alpha$ has the two terms

$$
 H^{\mu\nu}\big((\mathcal R_{\mu\alpha}\mathbf D Z)_{\nu I}
 +(\mathbf D_\mu(\mathcal R Z))_{\nu\alpha I}\big).
$$

The derivative slot in the first contributes $+\mathbf{Ric}^\rho{}_\alpha\mathbf D_\rho Z_I$. In the second the covariant derivative acts on curvature as well as $Z$. Since $\mathbf D H=0$, going from $V_h$ to $V_{h+1}$ increases the triple order from $h+2$ to $h+3$, including $V_1V_2V_h$. Thus $W=V_{d-1}$ contributes order $d+1$. The curl of $\mathbf D W$ has the same total order from $\mathcal R W$. Differentiating each of the $d$ evaluated slots once costs $C_d B^2|G|$ by the full connection bound, including $\mathbf D_{\partial_t}e$. The free index carries its one-form connection. This gives lines 70–74 without an assumption on second derivatives of $e$.

**Sign tests.** Take $p=0$, $F_0=0$, $F_1=\epsilon x_1$ near zero with a smooth compact cutoff. The independent local lemma realizes these data for small $\epsilon$. At the initial origin $q=0$ and only $\Theta_{01}=\Theta_{10}=\epsilon$ survive, so $S=-2\epsilon^2$. Independently, at such a zero slope differentiating $H^{\mu\nu}\partial_{\mu\nu}F=0$ twice gives $\square_m(\partial^2 F)=2C$. The two differentiated connection terms in $\square_{\mathbf g}\Theta$ contribute $-2C$, while $\square_m a_q=-S$. This checks the sign even for a negative contraction. The cut-off data $F_0=\epsilon x_1^2/2$, $F_1=-\epsilon x_1$ near zero give the null plane wave jet $\Theta=\epsilon(-dt+dx^1)^{\otimes2}$ at the origin by the time row. Then $S=0$ despite nonzero positive component norm. Both tests use only the initial point.

## Homogeneous comparison

The equation $\partial_t q=A^i(q)\partial_i q$ also holds for the temporal component. On $\partial_x^s q$ it produces $\partial_x^s(A^i(q)\partial_i q)$, preserving the claimed positive spatial derivative counts with the order raised by one. Every connection adds one such derivative. The spatial identity $\partial_i q_\nu=a_q^{-1}(V_1)_{i\nu}$ used in reverse still includes $\nu=0$.

For $l\le0$, $\dot P_l\mathsf S_1=\dot P_l$. Thus $\dot d_l\lesssim 2^{3l/2}\|q\|_2$ and independently $\dot d_l\lesssim d_0+d_1$. The two estimates give the negative tails of $\sum\dot d_l$ and $\sum 2^l\dot d_l^2$. For $l\ge1$ the first sum has the uniform gap $r-3/2\ge1/6$ and the second is part of $B^2$. These arguments use no sign of the symbol.

For the upper comparison order the first two input indices $k\ge l$. After assigning $2^{hk}\|\dot q_k\|_2\lesssim_h D_h$, at least one derivative remains on the second input in the form $2^{l-k}$. Summing in $k\ge l$ first gives the bound $C_hD_h E^{b-1}$ for $b\ge2$. For total order $d+1$ with at least three factors, the ordered top indices $k\ge l\ge m$ leave

$$
 D_d\,2^{l+m-k}\dot d_l\dot d_m
 =D_d\,2^{-(k-l)/2-(k-m)/2}\eta_l\eta_m .
$$

All extra factors cost at most $C_d E^{b-3}$ after summation. The squared convolution over $k$ costs at most $(1-2^{-1/2})^{-2}\|\eta\|_2^2$. On $N$ equal consecutive entries it grows only linearly in $N$. This includes ties and products returning to zero output. For concentrated compatible data $q_*=(\epsilon R^{3/2-r}\psi(Rx),0)$ with $\psi$ a nonzero real Schwartz function with annular Fourier support and dyadic $R\gg1$, $D_d\asymp\epsilon R^{d-r}$ and $B^2\asymp\epsilon^2 R^{4-2r}$ initially. The product with derivative counts $d-1,1,1$ has the matching scale $\epsilon^3 R^{d+4-3r}$. No bound for $B$ by the lower slice norm is used.

The possible loss of a $d$-dependent smallness condition is at lines 182–249. The direct upper estimate in reverse would require absorbing $C_d E D_d$. The actual descent avoids this. The near kernel $|x|^{-2}$ belongs to $L^{10/7}$ on the unit ball and the far kernel to $L^2$. Bernstein costs $2^{8l/5}$ for $\partial_x q_l$ in $L^{10/3}$, leaving a gap at least $1/15$. Thus the supremum of the polar integral in lines 188–191 is bounded by $CE$. It is invariant under $q(x)\mapsto q(\rho x)$, as are $\|q\|_\infty$, $\|\partial_xq\|_3$ and $\|q\|_{\dot H^{3/2}}$. Both $\|V_h\|_2$ and $D_h$ scale by $\rho^{h-3/2}$. Normalizing $D_d=1$ is legitimate for $D_d>0$. The rescaled inhomogeneous norm need never be small.

In the rescaled variables $\|V_1\|_3\lesssim1$ by the solved equations. For $2\le h<d$, interpolation of $D_h$ between $3/2$ and $d$ gives $\|V_h\|_2\lesssim_h1$. For each $x$, at least half the directions have bounded integral of $|\partial_x q|$ on the full ray. The spatial restriction of the connection therefore costs at most $\exp(C_d)$ in integrating $V_h$ back to $x$. Averaging over this set and $R<s<2R$ gives the two positive kernels $R^{-3}\mathbf1_{|y|\le2R}$ and $|y|^{-2}\mathbf1_{|y|\le2R}$ up to constants. Young's inequality for the second uses reciprocal exponent $1-1/(2d)>2/3$, including $d=2$. With $p_h=2d/h$, $Y_h=\|V_h\|_{p_h}$, $z_1=3$ and $z_h=2$ for $2\le h<d$ this gives

$$
 Y_h\lesssim_d R^{-3(1/z_h-1/p_h)}+R^{1-3/(2d)}Y_{h+1}.
$$

Both powers have strictly positive magnitudes. Optimizing, or taking $R\to\infty$ if $Y_{h+1}=0$, bounds every lower $Y_h$ by a positive power of $Y_d$ times a constant. Expanding $d-1$ spatial derivatives of $a_q^{-1}V_1$ gives products of order $d$, with $\sum_i1/p_{h_i}=1/2$. Since $D_d=1$, $Y_d$ is bounded below by a positive $d$-dependent constant. Undoing dilation proves the inverse estimate. $D_d=0$ needs no division.

Consequently $\|\mathfrak L G\|_2\lesssim_d B^2\|G\|_2$ and all traces and sources required by `energy.tex` 27–45 are finite on the given smooth graph. With the stress notation of `energy.tex` the density is $2S(T,e_0)\,d\mu_g$ with $T=-nHdt$ and $d\mu_g=(\varrho/n)dx$. The integrated divergence bounds the absolute derivative by $C_dB^2\mathcal E$ for the sum of the positive energies. Gronwall in either direction gives `eq:integer`. Orders zero and one use `eq:basic-energy` directly.

## Cutoff and exact limit

At the affine tilt $p_0=\sqrt2$, $p'=(2,0,0)$ one has $Q_p=3$ and the physical inverse spatial block has eigenvalue $-1/3$. The chart of `geometry.tex` 34–66 gives $\mathsf M(0)=I$. The product $\mathsf M A^i$ has first row $(2H_v^{0i},H_v^{ij})$ and first column $(2H_v^{0i},H_v^{li})^T$. This proves symmetry with the shift. The radius $\eta$ follows by uniform continuity on the bounded plane family.

For $J'=J_R$, the initial error is bounded by $C M_3(\int_{|\xi|\ge R}|\xi|^{-6}\,d\xi)^{1/2}$. For fixed $R$, subtraction in the ball gives the Lipschitz cost $C R(1+R^{3/2}D)$ in the real band-limited $L^2$ space. This suffices for contraction and continuation away from the boundary. The bootstrap starts for all sufficiently large $R$, including sign-changing cutoffs.

For $w=\partial^\alpha v$, the principal energy term splits exactly as

$$
 2\langle J'(\mathsf M w),A^i\partial_i J'w\rangle
 =-\langle J'w,\partial_i(\mathsf M A^i)J'w\rangle+
 2\langle[J',\mathsf M]w,A^i\partial_i J'w\rangle .
$$

Self-adjointness follows from the real even profile in `theorem.tex` 29–37. Idempotence is unnecessary. The kernel first moment contributes $C R^{-1}U$ against $C R$, where $U=\|\partial_xv\|_\infty$. Both coefficient derivatives cost $C U$ since $\|\partial_t v\|_\infty\lesssim U$. In the differentiated coefficient terms the interpolation recurrence $Y_j^2\le C_b Y_{j-1}Y_{j+1}$ follows by integration by parts and Hölder. Subtracting $j(b-j)\log(C_b)/2$ from $\log Y_j$ gives convexity. The two top fractions $(j-1)/(b-1)$ and $(b-j)/(b-1)$ add to one, yielding $C_b U D_b(v)$ for $b>1$. At $b=1$ use the coefficient derivative in $L^\infty$, and the commutator vanishes at $b=0$. Thus $|E_b'|\lesssim_b U E_b$ homogeneously. Through order three, $\int U\lesssim K_0 c_*$ in either direction, so choosing $K_0$ first and $c_*$ second gives strict improvement for $M_3>0$. The zero slope stays zero. Higher orders use the same time.

In particular the mixed defect is $((J')^2-1)\partial_l v_{\rm t}$. Earlier exact graph estimates would be unjustified at this point. Instead the error in lines 408–414 costs $C R^{-1}(U D_1(v)+D_2(v))$. For two cutoffs the coefficient segment lies in the convex ball. Symmetrizing the difference by $\mathsf M(v)$ gives an integrable coefficient bounded by $C(U+\widetilde U)$ and a source of size $\|f-\widetilde f\|_2$. Regularizing the square root and integrating yields the Cauchy property in $C L^2$. Interpolation with the next higher uniform energies gives $C H^b$ convergence for every fixed $b$. One additional derivative removes each cutoff in the equation. Smooth coefficients converge uniformly with their fixed spatial derivatives, and the differentiated slope factor converges in $L^2$. The integrated equation and time differentiation recover smoothness. The spatial rows give $dF=q$ by direct integration from $F_0$, and the time row gives the exact graph equation.

For an exact competitor the same difference identity holds until a first exit. Continuity into $H^3$ controls first spatial derivatives in $L^\infty$ and the solved equation controls $\partial_t q$ continuously in $L^2$ while in the ball. Equality up to a potential exit and the constructed $3\eta/4$ margin exclude that exit. The trace of the height fixes the integration constant. These are sufficient continuity and uniqueness statements for the restart.

## Common interval and the limit of the claim

`counting.tex` 11–49, 359–390 assumes a smooth exact timelike graph with $q\in C(J,H^\infty)$ on an existing closed interval of length at most one. Its smallness hypothesis is on the trace at either face. Its proof supplies the temporary bounds by strict improvement. Thus it applies to each existing half from zero before the common interval has been obtained. By `sources.tex` 296–302, 379–384 and `propagation.tex` 17–25, $\mu_j^\gamma b_j$ contains $\mu_j^r\sup\|P_jq\|_2$ and all four $\mu_j^\gamma\sup\|\partial_\alpha P_j q\|_2$. The square sum is taken after these suprema. Disjoint time peaks at $N$ frequencies would invalidate replacing it by the supremum of a slice norm.

For $e_{\rm in}\le c\sqrt\Delta$ the mass is at most $C(c^2\Delta+c^6)$ and $E\le Cc\sqrt\Delta$. One uniform decrease of $c$ ensures mass at most one, $E\le\varepsilon$ and $\|q\|_\infty\le\eta/4$. The integer bound from zero through order three gives

$$
 \|q(t)\|_{H^3}^2=\sum_{d=0}^3\binom3d D_d(t)^2\le C_3^2 M_3^2 .
$$

A slice within $c_*/(2(1+C_3 M_3))$ of a putative maximal end at distance at most one has compatible exact data and at least twice that much restart time. Uniqueness identifies the overlap. No convergence at the putative end is assumed. Each closed half has physical length $1/n_p$. The ball of $F$ uses its integrated time component, while the annuli satisfy $\mu_j\|P_jF\|_2\le2\|P_j q^{\rm sp}\|_2$. All uniform thresholds allow $A_1,q_1$ and fixed cutoffs. No higher norm or integer order enters $c$.

**Remaining boundary.** The first additional inference one might try beyond §13 would be a comparison uniform in the lower norms from lines 420–440. That calculation retains $\int U\,dt$. For example, on the horizontal background the static heights $F=\epsilon R^{-3/2}\psi(Rx)$ with a nonzero real Schwartz function $\psi$ with annular Fourier support have $\|q\|_{X_r}\asymp\epsilon R^{r-2}$ and $\mathcal I^{1/2}\asymp\epsilon$ on a unit interval, yet $\int U\,dt\asymp\epsilon R^{1/2}$. These are closed slopes testing a norm implication only. They need not solve the equation. A discriminating further test is a difference or variation estimate on exact solutions with coefficients controlled by the lower norms and no Lipschitz integral. The text itself draws this boundary at lines 470–472 and `introduction.tex` 198–216. The full flow, distributional uniqueness and data dependence of `theorem.tex` 49–92 remain outside this result. No repair to a stated §13 assertion is required.

## Raw SHA256

TeX filenames are relative to the submission directory. The shared style path is relative to `tms-3d-lower`. Hashes are of file bytes with line endings preserved.

| Filename | SHA256 |
|---|---|
| `main.tex` | `028df2a2c3e726efbbe6e456706e4cf1d341357c4637e6be6c2774734b49c84b` |
| `references.tex` | `8a60e3f5ec123c01beb0ac3c776070a633a9c88b291ad20fd6949343d80584e0` |
| `sections/counting.tex` | `740662b9b540b3206a293e6fd5d117eb0e451a1d50a03871dc0193e640c5aaa6` |
| `sections/dispersion.tex` | `6ec186b244487a32a000a658f0e44891e7530229e7bbf1b348c6c87b1e97f23e` |
| `sections/energy.tex` | `64824fcc7b0689e2a6d83305e36bb3a06b30ea88ab387385fd60ec0198e9a15a` |
| `sections/geometry.tex` | `13622645d6242a7455ba0a327ca405a9aaa0d4b455ebdf43a0b345541a9a6596` |
| `sections/introduction.tex` | `7d39e8daab8f008de18f6d35948575bdd669d9be86d81d336211b9e4af2f008c` |
| `sections/operators.tex` | `399f9eafdd490d76b80b4388a11d02298d6b6e64d0443c362e1180435e916dbe` |
| `sections/propagation.tex` | `45392886b5482e7221304b1301b251859432b79a8c92c3499c1aa18deadac8f6` |
| `sections/rays.tex` | `bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77` |
| `sections/reconstruction.tex` | `49dc7541bda3abcc341a08f514cea27f4c600031bebf4c3bf44216a98d775c29` |
| `sections/smooth.tex` | `98b7e6fd008c403c1df9058a04bf7f12148c609ed67a663691fd1ef3440e8f36` |
| `sections/sources.tex` | `f56409f9d2c002f9a96a6d311ff1bb7f76259c1ea343e0382b8fd8d294e517e8` |
| `sections/theorem.tex` | `7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff` |
| `sections/traces.tex` | `651a0d6ca84714419324aa1beb1823f8b0da3c630dc177e7600c29d88f2f89b6` |
| `sections/transfer.tex` | `5b2dad19d7183fdfa86aa3abc11ee41f90b836356f8906d777e6a8ef95e64ccd` |
| `sections/waves.tex` | `5a7ba2934920b33768384b244d898c97ba36753da349bcd5705078c645662c81` |
| `../tex/krs.sty` | `96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0` |
