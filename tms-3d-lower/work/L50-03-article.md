# L50-03 · Independent reading of the transfer to one-forms and slopes

27 December 2026

**Verdict.** Section 11 is supported by the earlier statements in the submitted paper. I found no unsupported inference in either lemma, either estimate of the proposition, or the consequences for $P_j$ and the ball. The opening of §9 is accurate. The one editorial objection to the status paragraph is resolved in the amendment checked below. This review takes the preceding results as inputs. It does not certify the Cauchy theorem or the unrestricted endpoint.

I used the article in **review/2026-12-27-publication-09-submitted/**, the shared **../tex/krs.sty** and elementary analysis. Line numbers refer to this copy, with section filenames relative to **sections/**. I read the proposition and its input statements before the transfer proof.

## Scope and first outstanding statement

Use the slice-preserving chart of geometry.tex lines 35–78, with $|p|\le A_1$, $Q_p\ge q_1>0$. The graph is smooth and exact, $q=dF\in C(J,H^\infty)$, $0<|J|\le1$, $5/3\le r\le7/4$, $E=\sup_J\|q\|_{H^r}$. The measures are $dt,dx$ for norms and $\varrho\,dt\,dx=n\,dt\,d\mu_g$ in the graph average. Component norms are positive. The divergence uses $H=\mathbf g^{-1}$.

For $I\subseteq J$ closed, $d=|I|>0$, take $1\le M=2^k\le\lambda=2^j$, $j\ge1$, $M(1+Md)\le C_0\lambda$. Require simultaneous smallness of $E,D=(Md\mathcal J_k(I))^{1/2},\mathcal V=(\lambda/M)\mathcal J_k(I),\mathcal I(q,I)$. Fix the smooth output multiplier $\Pi$ of transfer.tex lines 12–15 and $2\le p_t<\infty$, $1/p_x=1/2-1/p_t$. Constants may depend on these exponents, the profiles, plane bounds and $C_0$. Both conclusions apply to every closed positive-length $K\subseteq I$ and measurable $S'\subseteq K$, including null sets. The first accepts every locally $C^1$ complex one-form through the faces with finite $\mathcal E_K$, at arbitrary input frequencies. The second uses the separate block suprema in sources.tex lines 294–301 and propagation.tex lines 17–26.

**One editorial objection, resolved.** The submitted introduction.tex lines 212–217 describe §11 on optical intervals. Read in isolation, line 215 could suggest that the budget supplies the scale condition as well. Take the exact plane $q=0$ even with a nonzero physical shift, $M=\lambda$, $|I|=1$. All four small quantities vanish and $M(1+Md)/\lambda=1+\lambda$. Thus the budget alone cannot invoke operators.tex lines 12–25. This tests an implication between hypotheses. The plane satisfies the flat wave estimate.

**Amendment check.** The only textual change in publication/sections/introduction.tex against the submitted introduction replaces line 215 by lines 215–216 naming the scale condition eq:op-scales and the smallness assumptions eq:transfer-budget. This matches transfer.tex lines 26–53. The amended file has raw SHA-256 ccf3bd39db2622466db789b8a6238b87adf77f35346469915a44c71a84801d01.

The first further estimate needed for the outline is the count in introduction.tex lines 164–175,
$$
 N_j\lesssim1+\lambda^{1/3}R_j,\qquad
 \|R\|_{\ell^{3/2}}\lesssim d^{1/3}\mathcal I(q,K)^{2/3}.
$$
The final paragraph explicitly reserves it. A check on a future derivation is that each piece obey both scale and budget bounds, including choices at $M=1,\lambda$. At interior crossings one can test multiplicity using $\mathcal J_{k+1}/\mathcal J_k\in[1/2,2]$ when positive, directly from rays.tex lines 23–33. The quantity $(M^3d/\mathcal J_k)^{1/2}$ then grows by a factor between two and four. No count is needed inside §11.

## Local means and the two conservative systems

**Freezing lemma, transfer.tex lines 55–162.** Write $a=\lambda^{-1}$ and $X=L^2(\Gamma_x\,dy)$. For $|K|\ge a$ even a cell touching a face at a single point has $a\le|W_C|\le9a$. Hence $\omega_C^2\le a\int_{W_C}\Lambda_j^2$. Bounded overlap and rays.tex lines 69–74 support the claimed square sum, also across scales on a common interval. Thus a burst near a face incurs its integrated cost.

Hold $v=s_j(s_C,x)$ fixed. The relative area current in lines 109–112 obeys
$$
 \partial_\alpha\mathfrak h^\alpha
 =(\partial_0q_\alpha-\partial_\alpha q_{\rm t})\partial_{q_\alpha}R_v
 -(q-v)_0\partial_\alpha\partial_{q_\alpha}R_v=0 .
$$
The Hessian of $\varrho$ at zero is $Q_p^{-1}m^{-1}$ by energy.tex lines 171–201. Subtracting the time row in the current gives positive leading density $|q-v|^2/(2Q_p)$. The weighted energy has absolute derivative bounded by $C/a$ times itself. The initial tail and first spatial moment at $s_C$ both cost $O(\omega_C)$ in $X$. Propagation in either direction for at most $9a$ and convolution give the slope bounds.

In the frame product, summing by parts in the differences of partial slopes costs
$$
 \left(\|M_n\|_\infty+\sum_{l<n}\|M_{l+1}-M_l\|_\infty\right)
 \sup_{l\le n}\|\Delta s_l\|_X
 \lesssim (|p|+E)\sup_{l\le n}\|\Delta s_l\|_X .
$$
Indeed adjacent changes use $q_{l+1}$ on the first slice and $q_l$ on the second. The separate change of $U$ costs $O(E)$ times the same supremum. This uses geometry.tex lines 186–216, 221–233 and 281–284. For $l<j$, $\mathsf S_l\mathsf S_j=\mathsf S_l$ and the uniform pointwise bound on $\Delta s_j$ avoid moving a wide kernel across $\Gamma_x$. Finer kernels are bounded in $X$. The spatial variation and tail on $s_C$ follow from reconstruction.tex lines 80–95. This accounts for the whole product even at $p=0$.

**Recovery lemma, transfer.tex lines 164–305.** For fixed evaluation point $x$, freeze $v,A$ before projecting in the running spatial variable. The coordinate system has source $(-\varrho f,\Omega_{0i})$ by the coordinate divergence formula. The scalar system uses the negative frame trace and the $0i$ frame curls. Both time matrices are $I_4+O(\delta_p)$. In the chord of propagation.tex lines 49–55 integrate $q(P+\sigma h)-s_j(P)$ on the segment. The translated $X$ bound gives $\|\epsilon_F\|_X\lesssim a\omega_C$. Since $(\det A)^{-1}=\varrho_v$, the frozen kernels have masses zero and one. The normalization $\mathcal N_0\ge1/2$ and support margins in propagation.tex lines 186–241 give error $O(a^{-4}L_p\omega_C)$ in $X$, including the two coframes. Spatial Cauchy–Schwarz at fixed $h$ and integration in $z$ leave exactly $a^{-1}\int_W\mathcal A_a Z(s)\,ds$ times $O(L_p\omega_C)$.

Set $B_0=(M^0)^{-1}R^0$ for the projected coefficient error of lines 245–249. Direct integration gives
$$
\begin{aligned}
 U(s)-\mathcal U(s-t)U(t)
 &=\mathcal U(s-t)B_0(t)-B_0(s)\\
 &\quad+\int_t^s\mathcal U(s-r')(M^0)^{-1}
 \left[\Pi\mathcal H(r')+\partial_l(M^lB_0(r')-R^l(r'))\right]\,dr' .
\end{aligned}
$$
This is an oriented integral, valid also for $s<t$. The projected conservative field $U+B_0$ has distributional derivative in $L^1_K L^2_x$ by compact output support and the equation. Its continuous representative therefore has the required traces at both faces. The end at $t$ costs $O(L_p\omega_C\mathcal A_a Z(t))$. The end at $s$ gets integrated against density $O(1/a)$ in the time average. Only the spatial divergence pays $a^{-1}$ in the evolution. The enlarged group kernel and its scaled gradient have bounded weighted $L^1$ norms for $|s-t|\le a$, by smoothness on the fixed rescaled annulus.

At the plane, $-M^l\eta_l$ has eigenvalues $0,0,\pm|\eta|$ with orthogonal projections. The two transverse modes receive $p_*(\eta)$ and the others $p_*(\eta)Z_*(\pm\iota|\eta|)$, using propagation.tex lines 486–525. On $1/4\le|\eta|\le3$ the lower singular bound $|\eta|^2\cos(3/4)\cos(3/16)$ persists up to a fixed factor for small $E$. Smoothly cutting off the inverse gives a kernel dominated by $C\Gamma_x$ at evaluation. No commutation with a variable inverse is necessary.

Two elementary tests isolate possible errors. In the scalar time equation $\partial_t(c(t)Z)=0$ with $c>0$ and frozen coefficient one, the projected solution is $U(t)=c(t)^{-1}U_0$. The difference $U(s)-U(t)$ equals $(c(t)-1)U(t)-(c(s)-1)U(s)$. Omitting either term fails for general endpoint values. Also take $\pi(\eta_0)\ne0$, $Z=e^{\mathrm i\Lambda x_1}z$ with $\widehat z$ supported close to zero and $\Lambda\gg\lambda$. Multiplication by $e^{\mathrm i(\lambda\eta_0\cdot x-\Lambda x_1)}$ returns this input to the observation band although $\Pi Z=0$. These are tests of algebraic shortcuts. The proof keeps the product inside $\Pi$ in every $R^\alpha$.

For a local null-wave check put $\theta=d(t-x^1)$ and $q=f(t-x^1)\theta$. Direct multiplication gives $\mathbf g_q m^{-1}\theta=(1+f m^{-1}(\ell,\theta))\theta$. Thus $H_q(\theta,\theta)=0$ and the solved trace vanishes. The squared density is $(1+f m^{-1}(\ell,\theta))^2$, positive for small $f$ uniformly in the plane family. The relative current has the same sign as above. This checks the local tilted identities only. Nonzero such waves lack the spatial $L^2$ hypothesis.

## Full one-form estimate and §9

**Transfer.tex lines 307–375.** Restoring the coframe as in propagation.tex lines 360–375 costs $B^2$ on each side. At fixed displacement the commutator coefficients in propagation.tex lines 227–240 integrate to $O(\mathcal I(q,P))$, including $A_a$. This yields the three bounds of lines 335–341 without differentiating the input source. For any cell the norm of the local mean costs $\lambda^{3/p_t}$ from $L^2_x$. Multiplication by $\min(a,d')^{1/p_t}$ gives at most a constant times $W_{p_t}(d')$ from dispersion.tex lines 143–151, also when $p_t=2$ and $\lambda d'\ll1$. Since $p_t/2\ge1$, sum the squares over cells and use $\sum_C\mathcal F_G(W_C)\lesssim\mathcal F_G(P)$. Disjoint time bursts cause no factor equal to the number of cells.

**Flat data and launch times, lines 377–441.** At each $s$ of either closed half, the flat average uses the inward shifts $s+\iota av$. Its multiplier satisfies
$$
 |p_*(a\xi)|\lesssim\min((a|\xi|)^2,(a|\xi|)^{-2}),
 \qquad |p_*(a\xi)|/|\xi|\lesssim a .
$$
The second inequality controls $\lambda w_0$ uniformly in both band limits. The first bounds the omitted data by $C(b_0^2+b_1^{-2})E_G(P)$. For the transverse part, the spatial curl identity in lines 407–409 and Plancherel give
$$
 \|\mathsf P_\perp H_{*,{\rm sp}}(s)\|_2
 \lesssim a\int \zeta(v)\|\Omega_{\rm sp}(s+\iota av)\|_2\,dv
 \lesssim \mathcal F_G(P).
$$
The null exceptional set for the slice curl stays null under either affine substitution. The argument uses only $L^2$ for the sharp projection. As a test on $q=0$, use $G=(0,\chi_1((t-s)/h)z_\Lambda(x))$ with a smooth bump equal to one at zero and a divergence-free Schwartz vector of unit $L^2$ norm supported in Fourier space at $|\xi|\simeq\Lambda\gg\lambda$. For $h\ll\Lambda^{-1}$ the source costs $O(1+\Lambda h)$, while $a\|\Omega_{\rm sp}(s)\|_2\simeq a\Lambda$. The submitted averaging avoids this false pointwise replacement.

The distinction at waves.tex lines 3–7 holds. The common optical time in rays.tex lines 87–95 stays fixed. The lift in waves.tex lines 187–216 and 268–281 works at any $s$, with both signs, for $d_s=(\lambda w_0,\mathrm i w_1)$ once $C_\vartheta(E+D)\le b_0^2$. Dispersion.tex lines 153–163 applies on the observation subset with $\mathcal V\le1$. Only smooth $\Pi$ acts on the wave. The error is charged in all frequencies, including the ball.

**Absorption, lines 443–481.** The remainder is locally $C^1$ and has source $\mathfrak L G_*-(\square_{\mathbf g}\psi,0)$. Energy.tex lines 27–45 in both directions gives
$$
 \mathcal E_{P^\iota}(R)
 \le C\mathcal F_G(P)+
 [C(b_0^2+b_1^{-2}+\delta_p+\mathcal I(q,I))
       +C_{\rm band}(E+D+\mathcal V)] E_G(P).
$$
The band-dependent term multiplies only the energy because the data bound is independent of the curl. For fixed $\lambda,I$ the supremum $\mathfrak S$ is finite by Bernstein, including as $d'\downarrow0$. It admits the full remainder on each half. Equal source integrals exist by absolute continuity. Squaring across the $2N$ halves gives source coefficient $C\sqrt{2/N}$ and energy coefficient $C\sqrt{2N}\,\beta_*$. Short pieces obey the same inequality by Bernstein. Choose $N$, then the band and profile, then $\eta$. The coefficient can be made strictly less than $1/2$ independently of the graph and frequency. This avoids a retarded estimate and any restriction of input support.

## Slope and the ball

**Transfer.tex lines 483–583.** Freeze $w^0$ at the evaluation time. From sources.tex lines 129–141, 166–189 and 294–301 the near-time difference, high pass and scaled low derivative each cost $\sum_l\min(1,a\mu_l)b_l(K)=D_j$. For $\Pi(\varrho\mathcal S)$ the same argument gives $B(s)^2D_j$ using a spatial derivative for $l\le j$ and the full increment for $l>j$. This includes arbitrarily high returns. In the scalar system the product rule yields precisely
$$
 \partial_\alpha(C^\alpha Z)=
 \varrho\mathcal S'_b+(\partial_\alpha C^\alpha)Z-C^l\partial_l w^0_{\cdot b}.
$$
Here $\partial_\alpha(\varrho e_c^\alpha)=\varrho\operatorname{div}_{\mathbf g}e_c=O(B^2)$. The frozen last term projects to zero. The unfrozen difference costs $L_p\omega_C\mathcal A_a(\partial_xw^0)$ in the first mean and integrates over at most $2a$. For $\Pi\mathcal T w^0$, subtract the frozen kernel before using both zero masses. The remaining displacement gains $a$ against the same derivative. These are separate cancellations.

**Lines 585–650.** On each half, propagation.tex lines 315–329 apply with $I'=K^\iota+\iota[0,a/8]\subseteq K$. Thus the first estimate applies to $e^{-T}\mathcal T w_{\cdot b}$ at cost $O(D_j)$. Freezing the exterior frame and $A'$ on $w-w^0$ costs $O(\lambda^{3/p_t}L_p\omega_C D_j)$. For $j\ge4$ the low product has radius at most $\lambda/4$. The other product requires both
$$
 \|(1-\mathsf S_{j-4})A'\|_2\lesssim L_p a D_j,\qquad
 \|w^0\|_\infty\lesssim a^{-1}\omega_C .
$$
Reconstruction.tex lines 48–95 give the first by $\min(1,x^2)\le x\min(1,x)$ with $x=a\mu_l$. For the second, integrate $\mathsf F(q,e)\partial_x(q-v)$ by parts with fixed $v$. The weighted derivative kernel in $L^2$ scales as $a^{-4+3/2+3/2}$, the weighted kernel in $L^6$ as $a^{-3+3/2+1/2}$. Both equal $a^{-1}$. Use $\partial_x\mathsf F\in L^3$ and the local slope bound. Replacing $\omega_C$ throughout by $E$ would lose the square sum on long intervals. The short interval needs only $E$ and Bernstein. For $j<4$ the low part vanishes.

Smooth annular gradient inversion is bounded even at $p_x=\infty$. The cell errors sum by $\sum_C\omega_C^2\lesssim\mathcal I(q,K)$ and $\sum_C\mathcal I(q,W_C)\lesssim\mathcal I(q,K)$. At $p_t=2$ dividing by $\lambda$ after squaring the $\lambda q$ estimate yields precisely line 638. With propagation.tex lines 621–630 under the temporary energy budget, the power is $\lambda^{1-2\gamma}=\lambda^{3-2r}$. At the ball one uses $\mathfrak D_0=\sum_l b_l(K)$ directly. No annular inverse or optical assumption enters there.

## Submitted sources

The table uses raw SHA-256 on each file before the separate amendment.

| Source | SHA-256 |
|---|---|
| main.tex | dd17f201d8286700bc84c3ef00db1ee6f714670023d95a39d850c984a34d9d2c |
| references.tex | 8a60e3f5ec123c01beb0ac3c776070a633a9c88b291ad20fd6949343d80584e0 |
| sections/dispersion.tex | 6ec186b244487a32a000a658f0e44891e7530229e7bbf1b348c6c87b1e97f23e |
| sections/energy.tex | 64824fcc7b0689e2a6d83305e36bb3a06b30ea88ab387385fd60ec0198e9a15a |
| sections/geometry.tex | 13622645d6242a7455ba0a327ca405a9aaa0d4b455ebdf43a0b345541a9a6596 |
| sections/introduction.tex | d905602c9c58df475f32f23d026815884a0de623b4e7f3b487c06be983742afb |
| sections/operators.tex | 399f9eafdd490d76b80b4388a11d02298d6b6e64d0443c362e1180435e916dbe |
| sections/propagation.tex | 45392886b5482e7221304b1301b251859432b79a8c92c3499c1aa18deadac8f6 |
| sections/rays.tex | bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77 |
| sections/reconstruction.tex | 49dc7541bda3abcc341a08f514cea27f4c600031bebf4c3bf44216a98d775c29 |
| sections/sources.tex | f56409f9d2c002f9a96a6d311ff1bb7f76259c1ea343e0382b8fd8d294e517e8 |
| sections/theorem.tex | 7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff |
| sections/traces.tex | 651a0d6ca84714419324aa1beb1823f8b0da3c630dc177e7600c29d88f2f89b6 |
| sections/transfer.tex | 5b2dad19d7183fdfa86aa3abc11ee41f90b836356f8906d777e6a8ef95e64ccd |
| sections/waves.tex | 5a7ba2934920b33768384b244d898c97ba36753da349bcd5705078c645662c81 |
| krs.sty | 96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0 |
