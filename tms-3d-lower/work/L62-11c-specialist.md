# L62-11c · Specialist reading of the two research drafts

28 December 2026 · Independent internal mathematical review using reader materials

**Verdict.** I find [Theorem 1](../review/2026-12-28-endpoint-03.html#thm:main) supported under its stated hypotheses. I found no failed equation in the chain it needs. This is a bounded adversarial reading, with no change to claim status. The strongest pressure point is the passage from the displaced ray to an angular strip in E (6.9)–(6.10). Using I (10.2) unchanged on the longer intervals would leave a gap. The new displacement does supply the missing factor, as checked below. I found no indispensable new mathematical input.

Here E denotes the 28 December endpoint edition 03 (expanded TeX A36768CF0620), I the 27 December companion edition 18 (CBE73A55E8C0). I used the TeX, the two MathML copies, the guide, cited literature for attribution and standard analysis. The review concerns the E proof including the assertions it takes from I. It does not adjudicate the independent maximal flow and higher regularity claims of I.

## What is supported

For each finite slope bound and positive margin there is a common **closed** symmetric interval, independent of the low frequency height norm. For real data on $\mathbb R^3$ of orders $8/3,5/3$ satisfying these bounds, the proof gives the distributional solution with margin $3q_0/4$, the displayed strong time regularity and continuity, uniqueness in the stated local class, and (1.2) in either time order for constructed solutions with the common bounds. The frequency assertion also follows, with individual interval suprema in (8.4), (10.4). These conclusions concern the physical slices. The change $t=n_p\tau$, $x=D_p(z+\beta_p\tau)$ preserves them.

* **E Proposition 2 and (3.2) are supported.** The inputs are I (2.10), (2.13), (3.2)–(3.5), (4.7), (4.14), (5.2), (6.3), (6.17) and Proposition 26. They admit $\gamma=2/3$. The weight $2^{-|l-j|/4}$ leaves gaps $1/12,5/12$. In I (2.16) the derivative of the new slope increment cancels before the full connection is estimated. The second time derivative in I (4.2) places a spatial derivative outside the principal product. For the large return in the remainder, the two-$L^2$ estimate at $\mu_*=M^{3/2}E_t^{-3}$ costs $M^3E_t^2\mu_*^{-4/3}=ME_t^6$. Thus the time row does not assume the truncated graph solves the equation. In I (6.17) the incoming profile misses both time faces, the density correction has zero commutator mean, and the two half tests match in norm by (6.26)–(6.28).
* **Short transfer includes general curl.** I (9.8) gives the projected two-row Gram matrix $2\operatorname{diag}(1,|\xi|^2/\lambda^2)+O(E+D)$, from the sum over equal-sign pairings. I (9.9) also pays for the complementary output. In (11.15) the inverse transverse derivative costs $O(\lambda^{-1})$ after the spatial average and the time density costs $O(\lambda)$. This leaves a band-independent coefficient of the curl integral. The supremum in (11.18) is finite first by Bernstein, allowing the order of choices there. At the clipping ends in E §3.1 the two charges sum to $O(|D|/a)$ or $O(x_D)$. In the interior one balances $L^2|D|/a$ against $a x_D/L$. Their product before majorization is $|D|\int_D\Lambda_k^2$. This verifies the short hypotheses and gives (3.2), independently of E (3.1).

## From projections to the two currents

**E Lemmas 4–5 are supported.** At a frozen point, $D^\alpha\zeta_{\epsilon,\alpha}\zeta_\epsilon=0$. The group of the conservative system on that eigenline contributes $e^{\mathrm i\tau\zeta_{\epsilon,0}}$. Spatial translation contributes the positive spatial exponential. Substitution $z=r e(y)\eta$ cancels $r^{-4}\varrho(y)$ since $\det e=\varrho^{-1}$. The resulting multiplier uses precisely the positive, unnormalized four-dimensional transform in E §4.1. There is no unitary spatial Fourier factor left in this multiplier. The time cutoff excludes the transverse zero eigenvalue uniformly. In the separate inward average of §4.2 the flat spatial multiplier is $|\eta|^2\int g_*(z)\cos(z\cdot\eta)\,dz$. The time multiplier at each eigenvalue $0,\pm|\eta|$ has real part at least $\cos(3/16)$ on $|\eta|\le3$, with either orientation. This verifies the inverse including the zero modes.

For the unbounded kernel in (4.3), the derivative of the coarse tangent projection pairs its normal only with the height remainder. Above level $l$ the projected increments sum at cost $O(D^2 b_r^2)$ by the quadratic Gram difference in I (6.9). The boundary mass $r^{-1}(1+|t-t_f|/r)^{-N}$ integrates to a constant at each face. In (4.8), replacing $Z$ by $Z'$ removes $\partial_tR^0$, returning both signed endpoint terms. At fixed displacement $\tau$, (4.7) gives $O((r+|\tau|)^{1/2}A_U)$ for the coefficient errors before the rapidly decaying time integral, allowing the polynomial $|\tau|/r$ on a spatial divergence. The forcing gives $\sqrt{|\tau|}\|\mathcal H\|_{L^1L^2}$. Only the homogeneous group crosses the faces. Squaring after integrating these bounds costs $O(m^C r A_U^2)$.

A test of the time order is the normalized flat plane with a smooth divergence-free spatial row of unit $L^2$ norm at frequency $a$, zero time row, multiplied by a fixed bump rescaled to time $r=1/a$. Both mixed and spatial curls cost $O(1)$ in $L^1L^2$. The transverse energy can be one on a slice and its squared time integral has order $r$. This rules out demanding a small transverse trace and is consistent with (4.10). That estimate follows by multiplying the energy and the annular inverse curl bounds. In §4.2, $C^\delta\zeta_\delta(e^T\zeta)=0$ for both roots, so the inverse preserves the two lines on closed columns. Returning the second index by $e^{-1}$ mixes columns only. The commutator on general columns thus factors through the transverse projection. The $\sqrt a\,\mathcal J$ kernel has $L^2$ norm $O(a)$, converting the integrated squared error $m^C rD_l^2$ to $m^C aD_l^2$. For (4.11) retain $\int\delta_r^2\lesssim r x_K$ before this step. These two error sizes have different uses.

**E Proposition 6 is supported.** The current $-2\varrho\mathbb S^\sharp e_0$ has face $2\mathbb S(T,e_0)d\mu_g$ and spatial frame entries $-2\varrho V(e_0)V(e_i)$ per real row. The signed divergence retains $V^\beta\Omega_{\beta\delta}e_0^\delta$. A speed-two expanding ball gives the lower bound at all times, while a shrinking one bounds the local energy from above. Only the loss of initial energy and the squared localized sources in (5.3) sum directly. If two observations concentrate at opposite ends of $I$, persistence still gives the product lower bound over its entire interior.

For (5.7), freeze on $\ell_1$ after fixing the cap constant. The error $m^C(\ell_1^{1/6}+(a'\ell_1)^{-1})$ can be made $o(\delta_{\rm cap}\alpha)$ since $a'\gtrsim\nu^2m^{-90}$. The frozen multiplier norm follows from its value, without angular derivative losses. Conjugation by the noncompact weight contributes $m^C/(a'R')$ to this small coefficient. The compact cutoff instead contributes $m^C/(a'\ell_2)$ to an absolute error whose square fits $m^C/a'$. Across events the additional velocity error is $O(E m^{-250/6})=o(\alpha)$. Discarding the common frame and charging $O(E)$ would fail for fixed small $E$.

The signed product derivative is $\nabla_x\Psi\cdot(J_V d_{V'}-d_VJ_{V'})$ in $dt\,dx\,dz$. Each mixed error is bounded by a quarter of $c\theta Z$ plus $C b_V^2\|V'\|_2^2/\theta$ or its exchange. This uses a uniform majorant in the other variable. The cutoff derivative costs $R/\ell_2$. The witness errors summed **after** the cube supremum cost $m^C\sum a^{-1/3}c_l^2\lesssim m^C\nu^{-2/3}$. Hence the exceptional count is $m^C\nu^{1/3}$. On remaining intervals the lower bound (5.5) converts (5.8) divided by $R/2$ into the cost $m^C(1+\nu aD_l^2)A_0^2$. Even at the bottom of the band this is $O(m^C\nu^{1/3}A_0^2)$, leaving room for both angular sums.

## The longer comparison and closure

**E Proposition 7 is supported.** In the near cone regime $\tau\asymp S_0$, the unshifted argument would only give $\lambda S_0(e')^2\lesssim\mathcal V$, which can grow as $m^{14}$. At (6.9), differentiating $\mathcal C=U_v^\beta\partial_\beta\mathcal U$ and transporting $Z_0$ gives $C_1=\mathcal Z B_v$. Inserting $Q_0=Q_c-\Delta h' B_{v,-}$ gives exactly the displayed signs. In particular the remainder after $\overline{\mathcal Z}Q_c$ costs
\[
 C G\left[\tau(e'+K_0/M)+(D+R_1(t')/M)|Q_0|\right].
\]
Here $M|\Delta h'|+M|h'_+|\lesssim G$ at the two endpoints. Replacing $|Q_0|$ by $|Q_c|+O(S_0e')$ proves (6.10). Consequently $\lambda S_0(a')^2\lesssim G^2\mathcal V\lesssim E^2\nu^{-2/3}m^{52/3}$. This is the critical test. The pole uses only $C^1$ control of the displaced position. Euler homogeneity gives the meridional derivative from the value of $\Delta Z_c$, avoiding differentiation of its remainder. Clipping works on each retained meridian. For equal times and $r>0$ the strip stays away from the poles. The kernel uses $\lambda^3 z^2\,dz\,d\omega/(2\pi)^3$ with the same sign at the two events. Opposite signs can coincide at reflected times even on a plane. Separate Schur estimates and measurable sampling suffice here.

On a retained cap, integrating the equation for $V$ by parts against $v-q_*$ yields $O(\delta_0(1+\int\Lambda))$, crucial since $D$ alone need not be $O(\alpha)$. I (7.11), (7.18) supply the additional derivatives in (6.11). In (6.12) the squared tail weights divided by $M\mu_l$ sum to $O(m^{-80})$. Far labels cost $m^{80}m^{-500}\sqrt{M/\nu}$. For nearby labels the lowered null contraction is $-\epsilon r_\epsilon r_*|\omega_{\epsilon,*}-\omega_\kappa|^2/2$, gaining $\alpha^2$ and $\alpha^4$ for one and two slots. The anisotropic rescaling keeps the kernel masses uniform. A local check is the exact graph $\phi=f(x^1-t)$ at $p=0$ with $Q=1$ and $L=\partial_t+\partial_1$. Both contractions vanish for aligned profiles. This tests the algebra only, since the uncut graph lacks transverse decay.

I (7.13) retains the signed Ricci term of the smoothed graph. I (8.6) needs only the small ray deformation and the scale condition in addition to small $E$. In its proof the rough chord coefficient acts by two modulations of total cost $\tau$ in I (8.3). The local absorption (8.16) uses the same integrable weight on both sides. Four frequency derivatives give summable separation in three dimensions, and five box derivatives suffice in eight variables. E (6.13) uses the negative squared normal component and $dc(V)=a_v^2\partial^2A(V,V)$. After removing rough output multipliers before taking derivatives, the principal error integrates to $O(m^{14}(m^{-40}+G))$, and the remaining row costs $O(D+\mathcal J+E^6D/M)$. This yields (6.15) with all output frequencies.

The common launch satisfies (6.2) by the two measure exclusions. The two factors $(2\pi)^{-3/2}$ in (6.6), (6.17) give the spatial multiplier kernel $(\lambda/(2\pi))^3d\eta$ with amplitude $\mathrm i(d\Phi_\epsilon/\lambda)\beta_\kappa$. The two height corrections occur as a difference. Seven integrations by parts can pay the extra $\lambda|x-y|$ and leave six powers of decay. Thus (6.16)–(6.18) reproduce **both** traces of one line. Packing bounds the retained list when a witness exists. Without witnesses, combining the two lists by sign before launching keeps just two terms.

**E Propositions 3 and 8 are supported.** In (7.1) the squared source cost for each common field is incurred once on $S$, by bounded overlap and $\ell_C^2L_I^1\le L_I^1\ell_C^2$. The comparison error and launch mismatch instead pay $h/R$ times. Multiplying by $m^4$ for short observations still leaves $O(m h/R)$ including the principal wave. The heavy pieces cost $O(\nu x_K)$, and $m^C\nu^{1/3}\ll\nu h^{1/3}$ for $h\ge m^{-9/2}$. Below that range $m h^{2/9}\le1$. The projected return is estimated globally before the cube sum. Finally $\lambda\nu D_j^2=c_j^2$, and at $\lambda h\le1$ the Bernstein factor is $(\lambda h)^{2/3}$. Fix the analytic constants first, absorb $C e_{\rm in}^2 x_K$ and then decrease the data ball to improve both running bounds in (8.1).

## Evolution, rough traces and return to the lattice

**E Proposition 9 is supported.** The restart uses I Proposition 33, Lemmas 34–35 on each smooth solution. The regularization in I (13.16) preserves the spatial curls and leaves a mixed defect that vanishes in (13.19). The integrated common estimates start only on the exact solution. The $H^3$ norm controls the restart length separately for each smooth datum. I (12.3), (12.8)–(12.10) and Lemmas 37–38 allow $r=5/3$. In particular with $Z=a_q(w-c_w)$ the signed potential satisfies
\[
 \int_J\!\int |\Theta_{\alpha\beta}\Theta^{\alpha\beta}Z e_0(Z)|\,
                  \varrho\,dx\,dt
 \lesssim \sup_J\|dZ\|_2\,\||\Theta|^2 Z\|_{L^1_JL^2_x}.
\]
The finite time reciprocals shifted by $1/28$ give a frequency gap of $1/12$, including the $Z$ ball by $1/p_t>1/3$. At fixed output $j$ the majorant is the square of a geometric convolution with $c$, so summing in $j$ costs $\|c\|_2^2$ up to constants. Conversion uses $\varrho a_q=Q_p^{-1/2}$ and $d(a_q^{\pm1})\in L^\infty L^3$. This gives (8.2) without the strict comparison theorem. The preliminary $H^5$ estimates leave a pair-dependent $O(M^{-1})$ after summing $M$ increments. Taking this limit for the fixed pair gives the uniform (8.3).

For (8.6), the physical cone current has side density $\sqrt Q(d\tau+\epsilon\,d|z-z_*|)(\mathfrak j)$ against Euclidean area and elapsed time. It has the right sign in both time orders. Only the classical zero difference argument uses Hessian suprema. I (15.2)–(15.3) are local facts proved there without a strict regularity assumption. The affine segment loses at most $|p^1-p^0|^2/4$ in margin. The reserve (8.7) handles this loss for close planes and gives direct volume comparison for the others. The extension is fixed before dividing by $M$, so no uniform $H^r$ extension estimate is required. On a longer segment each new comparison starts from the original graphs, with at most $\lceil 2/\inf n_p\rceil$ segments. Contractive smoothing at the independent launches and the tails in (8.5) give the comparison at arbitrary common faces.

**E Lemma 10 and Theorem 1 are supported.** On the competitor only, time integrate $(\pi,w)$ in local $L^2$, then invert $v=-\pi\sqrt{(1+|w|^2)/(1+\pi^2)}$. Weak compactness and interpolation at $3/2<b<5/3$ give joint continuity. The difference quotients of this inverse converge locally in $L^2$ since the coefficient increments tend uniformly to zero. Thus (9.1) is available with one-sided endpoint derivatives, without imposing (10.4) on the competitor. The centered data cost $R^{1/6}$ by homogeneous scaling, the zero-frequency subtraction and integration of the spatial gradient. On the fixed target ball the identity
$R-|s+\delta-\tau_*|-|\tau-s-\delta|=R-d$
holds for either ordering of the original faces with $s+\delta$ on the segment. The $o_s(|\delta|)$ comparison suffices for zero derivative at every interior launch and continuity at the ends. The buffer argument and continuity recover the cone boundary and tip.

For (10.3) the two powers are $2-b,b>0$ from two derivatives at high output and kernel mass below, including the ball. Inserting $b=5/3,2/3,1/2$ with the external derivative or interval normalization as applicable gives $R^{-1/6}$ in each case. Cell constants use their own finite $l=0$ contribution after localization. The identity for the derivative series uses patch agreement. A convergent family gives uniformly small tails by (10.1) and convolution in (8.5), then (10.3) with fixed $k$. Bounded families alone would fail that test, as seen by concentrating the initial velocity of size $2^{-5j/3}$ in $L^2$ on a single moving annulus. Physical comparison on each radius-three ball covers radius two after any elapsed scaled time at most one. This proves both estimates in (1.2) and supplies the low blocks for continuity. The low height is recovered by time integration.

## Reader use and scope of the claims

The title, abstract, theorem, E introduction and guide agree on the scalar equation, dimension and unweighted exponent. The logarithm describes a loss in adding upper bounds. There is no demonstrated lower bound on the actual graph observation and no claim that $8/3$ is optimal for the equation. The main expositional risk is I §1.3 saying that the unrestricted equality case remains open. That sentence records the reach of the earlier argument. I would put a dated clarification in the guide that E §§3–7 replace the equality summation after I (12.12). I would also call the launch in E §1.1 a common **launch time**, since the inputs depend on the cube and retained sign. These are editorial recommendations. The proof does distinguish the cases.

I checked the contextual attributions against [Ai–Ifrim–Tataru v2, Theorem 1.3, pp. 6–7](https://arxiv.org/pdf/2110.15296v2#page=6), [Moschidis–Rodnianski v1, Theorems 3.2–3.3, pp. 17–18](https://arxiv.org/pdf/2504.01244v1#page=17) and [KRS v3, Remark 11.1, p. 74](https://arxiv.org/pdf/1204.1767v3#page=74). The distinctions about limits of smooth solutions, the balanced gauge and matching normal frames are accurate. The KRS comparison motivates the use of directional products. E neither transfers a norm across time foliations nor invokes a vacuum flux bound.

Both MathML copies have distinct internal IDs and resolving internal targets. The guide anchors resolve, including (6.9) by number. I checked the source annotations for the projection and launch normalizations. The article citations to I point to its bibliography entry, so keeping the companion open separately helps. The highest value additional links would go to [I (6.17)](../review/2026-12-27-publication-18.html#eq:average-current), [I (8.6)](../review/2026-12-27-publication-18.html#eq:op-bounds), [I Proposition 26](../review/2026-12-27-publication-18.html#prop:transfer) and [I (14.2)](../review/2026-12-27-publication-18.html#eq:jac-size). I did not examine native typesetting or test a browser rendering. A human specialist reading remains outstanding.

## Version evidence

Direct substitution of each input file in the two main sources with LF text yielded the expanded prefixes above. The entries below are the first twelve uppercase hexadecimal digits of SHA-256 on individual raw files.

| File | Location | Raw SHA-256 prefix |
|---|---|---|
| [review/2026-12-28-endpoint-guide.md](../review/2026-12-28-endpoint-guide.md) | Five reading tests | `45AC4FA9A034` |
| [review/2026-12-28-endpoint-03.html](../review/2026-12-28-endpoint-03.html) | E, 28 Dec 2026 | `0F4A5B01CD82` |
| [review/2026-12-27-publication-18.html](../review/2026-12-27-publication-18.html) | I, 27 Dec 2026 | `F2B72932F2A1` |
| [endpoint/main.tex](../endpoint/main.tex) | Title and abstract | `41EF62AA0385` |
| [endpoint/references.tex](../endpoint/references.tex) | [1]–[4] | `27645618B067` |
| [endpoint/sections/introduction.tex](../endpoint/sections/introduction.tex) | E §1 | `5DAF4FAB1E7E` |
| [endpoint/sections/inputs.tex](../endpoint/sections/inputs.tex) | E §2 | `30C246FC7B66` |
| [endpoint/sections/grid.tex](../endpoint/sections/grid.tex) | E §3 | `C396C1FA378C` |
| [endpoint/sections/projections.tex](../endpoint/sections/projections.tex) | E §4 | `3BA3D75C42D7` |
| [endpoint/sections/currents.tex](../endpoint/sections/currents.tex) | E §5 | `717619C4BC43` |
| [endpoint/sections/optics.tex](../endpoint/sections/optics.tex) | E §6 | `34679B5201A1` |
| [endpoint/sections/observation.tex](../endpoint/sections/observation.tex) | E §7 | `7CD10BD683FD` |
| [endpoint/sections/evolution.tex](../endpoint/sections/evolution.tex) | E §8 | `3634DE7B6657` |
| [endpoint/sections/uniqueness.tex](../endpoint/sections/uniqueness.tex) | E §9 | `FA21E9741C0A` |
| [endpoint/sections/assembly.tex](../endpoint/sections/assembly.tex) | E §10 | `F497B2F21280` |
| [publication/main.tex](../publication/main.tex) | Companion and order | `49AAF1492E3A` |
| [publication/references.tex](../publication/references.tex) | Companion references | `8A60E3F5EC12` |
| [publication/sections/theorem.tex](../publication/sections/theorem.tex) | I §1.1 | `A8DBA564D826` |
| [publication/sections/introduction.tex](../publication/sections/introduction.tex) | I §§1.2–3 | `881A23000B04` |
| [publication/sections/geometry.tex](../publication/sections/geometry.tex) | I §§2.1–3 | `13622645D624` |
| [publication/sections/traces.tex](../publication/sections/traces.tex) | I §2.4 | `651A0D6CA847` |
| [publication/sections/energy.tex](../publication/sections/energy.tex) | I §3 | `64824FCC7B06` |
| [publication/sections/sources.tex](../publication/sections/sources.tex) | I §4 | `F56409F9D2C0` |
| [publication/sections/reconstruction.tex](../publication/sections/reconstruction.tex) | I §5 | `49DC7541BDA3` |
| [publication/sections/propagation.tex](../publication/sections/propagation.tex) | I §6 | `45392886B548` |
| [publication/sections/rays.tex](../publication/sections/rays.tex) | I §7 | `36363F623BD7` |
| [publication/sections/operators.tex](../publication/sections/operators.tex) | I §8 | `DFD0B9C1B80E` |
| [publication/sections/waves.tex](../publication/sections/waves.tex) | I §9 | `5A7BA2934920` |
| [publication/sections/dispersion.tex](../publication/sections/dispersion.tex) | I §10 | `6EC186B24448` |
| [publication/sections/transfer.tex](../publication/sections/transfer.tex) | I §11 | `81FD964BEF0F` |
| [publication/sections/counting.tex](../publication/sections/counting.tex) | I §12 | `E258BF827390` |
| [publication/sections/smooth.tex](../publication/sections/smooth.tex) | I §13 | `98B7E6FD008C` |
| [publication/sections/comparison.tex](../publication/sections/comparison.tex) | I §14 | `19407752ACB0` |
| [publication/sections/completion.tex](../publication/sections/completion.tex) | I §15.1 | `61C5D5860187` |
| [publication/sections/short.tex](../publication/sections/short.tex) | I §16, version only | `B8DE50AA7F2C` |
| [publication/sections/cones.tex](../publication/sections/cones.tex) | I §17, version only | `853F372CE3E7` |
| [publication/sections/assembly.tex](../publication/sections/assembly.tex) | I §18, version only | `93D1647589AA` |
| [publication/sections/flow.tex](../publication/sections/flow.tex) | I §19, version only | `A80940747C9A` |
