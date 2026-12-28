# L62-11 · Independent review of the endpoint amendments

28 December 2026

**Verdict.** In the [second reader text](../review/2026-12-28-endpoint-02-audit/main.tex) I find (6.11), (6.12), (6.13), their use in (6.15), and (7.1) supported under the printed hypotheses. I found no remaining unsupported mathematical inference in the amendments. The first invalid reading of the [submitted text](../review/2026-12-28-endpoint-01-submitted/main.tex) was the unrestricted annular supremum at (6.11). The flat test below distinguishes the two statements. The revised proof works with the restricted supremum there and the global operator bound after extension. There is one useful clarification of that convention below.

## Scope and versions

I compared the TeX files directly. The only mathematical inputs beyond the reader text and standard estimates were the indicated results of [I, edition 18, 27 December 2026](../publication/main.tex), expanded SHA256 prefix **CBE73A55E8C0**. I checked applicability of the imports. This is neither a new proof of every result in I nor a literature audit. The introductory attributions supply no proof step here. I used no internal derivation or previous referee opinion.

For both endpoint texts of 28 December the expanded hash uses UTF-8 with LF, replacing each input command by the complete corresponding text including its terminal newline. The first expanded prefix is **958F5E365E06**, the second **C76A750B68A0**. The table gives SHA256 prefixes and locators in the second snapshot.

| Reader file | First | Second | Lines and change |
|---|---|---|---|
| [Master](../review/2026-12-28-endpoint-02-audit/main.tex) | B018873F35A7 | 3013D3AFBDC8 | 27–29, loss in a sum of known bounds |
| [Introduction](../review/2026-12-28-endpoint-02-audit/sections/introduction.tex) | 59F618C7924E | 09046252667F | 59–69, scope of previous theorems |
| [Inputs](../review/2026-12-28-endpoint-02-audit/sections/inputs.tex) | 0CCCDFEEE2F2 | 30C246FC7B66 | 52–64, Fourier convention and interval |
| [Grid](../review/2026-12-28-endpoint-02-audit/sections/grid.tex) | 0B536DF14BE8 | C396C1FA378C | 3–4, 81–92, interval and threshold |
| [Projections](../review/2026-12-28-endpoint-02-audit/sections/projections.tex) | 74CF2294697C | 0E067FB8DC91 | 10, 53–62, 138–161, 169–189, 288–293, cap derivatives, projection notation, exhaustion, labels |
| [Currents](../review/2026-12-28-endpoint-02-audit/sections/currents.tex) | AF6957AACB21 | 5A66941E3FB8 | 99, 136–245, threshold, direction and cap constant |
| [Optics](../review/2026-12-28-endpoint-02-audit/sections/optics.tex) | A51524C4FC83 | 34679B5201A1 | 5–6, 76, 336–352, 366, 381–382, 423, 450, 521, threshold, domains and solved equation |
| [Observation](../review/2026-12-28-endpoint-02-audit/sections/observation.tex) | 1032D1E4A57D | 7CD10BD683FD | 87–93, subinterval quantifier |
| [Evolution](../review/2026-12-28-endpoint-02-audit/sections/evolution.tex) | 75127DA60933 | 3634DE7B6657 | 10, 64, 136, subsection labels |
| [Uniqueness](../review/2026-12-28-endpoint-02-audit/sections/uniqueness.tex) | FA21E9741C0A | FA21E9741C0A | unchanged, (9.1)–(9.3) and Lemma 10 |
| [Assembly](../review/2026-12-28-endpoint-02-audit/sections/assembly.tex) | F497B2F21280 | F497B2F21280 | unchanged, (10.1)–(10.4) |
| [References](../review/2026-12-28-endpoint-02-audit/references.tex) | AB6B7164A4AC | 27645618B067 | 3–5, edition 18 specified |

An intervening working copy **3494AE55601F** retained the old threshold at optics lines 76, 366, 423 and 450. At line 76 the implication $\mathcal J\le3X_0$ would have lacked justification with $X_0$ read as the zero block of (2.3). I checked all four occurrences in **34679B5201A1**. They now use $x_{\rm cut}$, and $X_0(q,K)$ in evolution line 207 correctly denotes the ball.

## Hypotheses, interval count and moving projections

Fix any plane in $|p|\le A_1$, $Q_p\ge q_1>0$. In the slice-preserving chart (2.1) use an exact smooth graph on $0<|J|\le1$, with (2.4), in particular $E\le\varepsilon$ at slope order $5/3$ and $x_J\le1$. The quantifier is over every closed **interval** $K\subseteq J$ of length $h>0$ and either original half $S$. The graph estimate may use either initial face of $J$. The observed $W$ can be any smooth one-form through the faces with $A_0=\sup_S\|W\|_2+\|\mathcal L W\|_{L^1_S L^2}<\infty$. Only the lower fields in (5.1) must come from this same graph. The estimates use $dt\,dx$ with $\varrho$ inserted in the currents and chord integral. I allow constants depending on the plane bounds and fixed profiles, including the fixed cap constant after it is chosen.

* [I, Proposition 13 and Lemmas 14–16](../publication/sections/propagation.tex) apply to the full interval for propagation and to $K$ for the averages, with I's length $a=1/\mu_l$. In [I (4.14)](../publication/sections/sources.tex) the centered weight gives gaps $1/12,5/12$ at $\gamma=2/3$. Hence (2.6) controls $\sum_l c_l(K)^2$ after the separate time suprema. For $\mu_l h\ge1$ the inward extension of the half by $1/(8\mu_l)$ stays inside $K$. I (6.17) gives (2.7) for those columns, including all curl entries. The spatial and time bounds of [I (2.12)–(2.16)](../publication/sections/geometry.tex) give (2.8) by splitting at inverse distance. A disconnected closed set would not justify those time segments.
* For the adaptive estimate use [I, Proposition 26, (11.1)–(11.2)](../publication/sections/transfer.tex) with $p_t=2$ and the [cost in I (10.6)](../publication/sections/dispersion.tex). On each piece the two charges $L^2 d/a$ and $a\int\Lambda_k^2/L^2$ control the product $d\int\Lambda_k^2$ and $L(1+Ld)\le2a$. The additional charge $x$ supplies I's remaining hypothesis. Balancing the charges with $\Lambda_k^2\le3LB^2$ gives (3.2) including clipped costs $O(d/a)$ or $O(x)$. At $a=\lambda=\nu^3$, the normalized excess $m h^{1/3}x_K^{2/3}$ is at most $C m h^{2/9}(h^{1/3}+x_K)$. This handles $h<m^{-9/2}$. Otherwise $h/R\ge\nu m^{-11/2}$ for $R=m/\nu$. Heavy intervals have count at most $\nu x_K/m^4$ and total length at most $x_K/m^3$. Hölder gives summed cost $O(\lambda^2\nu x_K A_0^2)$. The nonheavy counts are $O(m^3)$ at $\lambda$ and $O(1)$ on $\mathcal B$.
* For (4.1) keep the shift. With $\zeta_\epsilon=(\beta_{\rm sh}\cdot\xi-\epsilon n|\xi|_{g^{-1}},\xi)$, $\epsilon H\zeta_\epsilon=|\xi|_{g^{-1}}T+\epsilon g^{-1}\xi$. Hence $\epsilon\widehat{(e^T\zeta_\epsilon)_{\rm sp}}=\omega_\epsilon$. The frozen group eigenvalue $-\zeta_{\epsilon,0}$ gives the positive exponential in the primed displacement. The transform in §4.1 selects exactly that sign. The stationary modes have a time coordinate $O(Ea)$ on the radial support, uniformly separated from the time profile for small $E$. The frozen Jacobian $\varrho\det e=1$ restores the projection without a scalar loss.
* For the revised exhaustion at (4.6)–(4.7) insert a spatial cutoff at radius $H'$ with gradient $O((H')^{-1})$. Its derivative acts against $U$ with the integrable kernel majorant in (4.6), tending to zero at fixed frequency. Trace and antisymmetrization leave only $\mathcal L U$ and frame terms bounded by $C B^2|U|$ by I (2.13). The negative terminal-minus-initial bracket follows by integrating $-e_c^{y'}$ by parts in $\varrho\,dt'\,dx'$. Its time integral costs $O(m^C)$ by the stated face majorant. This avoids assuming integrable individual derivatives of $U$. The full interval convolution and [I (3.2)](../publication/sections/energy.tex) justify taking the traces on both sides. The source estimate for the frozen group follows from convolution with an interval of length $|\tau|$ from $L^1_t$ to $L^2_t$. The density correction in (4.8) removes the time derivative of the coefficient difference.

For the lower recovery I checked the main algebra in (4.14)–(4.17). [I (4.4)–(4.7)](../publication/sections/sources.tex) allows both choices of density in the source increment. The subtracted $w^0$ has spatial support below $\mu_l/8$ so the product with the corresponding low coefficient misses $P_l$. The high coefficient costs $rD_l$ by two spatial derivatives of the increments in [I (5.3)–(5.6)](../publication/sections/reconstruction.tex), with $r=1/\mu_l$. Multiplying by $\|w^0\|_\infty\lesssim r^{-1/2}B$ fits the error. Both null lines are invariant under the frozen frame evolution since $M^\delta\zeta_\delta e^T\zeta=0$. The flat averaged matrix has smallest singular value at least $|\eta|^2\cos(3/4)\cos(3/16)$ on $1/4\le|\eta|\le3$, hence admits the indicated smooth inverse for small $E$. Thus moving a signed projection through the inverse on spatially closed columns is valid. For transverse columns, Plancherel gives $\|Q^\perp U\|_2^2\lesssim r\|U\|_2\|(dU)_{\rm sp,sp}\|_2$. Together with (4.9) this gives an integrated squared error $O(m^C rD_l^2)$ before applying $\sqrt{\mu_l}\mathcal J(D_x)$ of $L^2$ kernel norm $O(\mu_l)$. The resulting $O(m^C\mu_l D_l^2)$ is summable as required in (4.13).

## The separated contribution

The product current has density $d_V\,dx=2\mathbb S[V](T,e_0)d\mu_g$ and spatial component bounded by $2d_V$ in the normalized chart. The sign in the product identity follows from $\nabla_z\Psi=-\nabla_x\Psi$. At a common event $v_\omega-\omega$ is $O(E)$ in $C^1_\omega$. Between events the loss is $O(E m^{-250/6})=o(\alpha)$, where $\alpha=m^{-40}$. For (5.7) the leading coefficient in the symbol bound is independent of $\delta_{\rm cap}$ by smoothness of the direction map on a fixed radial enlargement. Freezing on $\ell_1=m^{-C_1}$ gives errors $m^C(\ell_1^{1/6}+(a'\ell_1)^{-1})$ by the vector-valued cutoff difference. Choose the cap constant small, then $C_1$ sufficiently large and finally $j$ large. Conjugation costs $m^C/(a'R')$ by two kernel moments. The remaining cutoff commutator squared is $O(m^C/a')$. Thus the velocity error absorbs into $c\theta Z$ for $\theta>10\alpha$ after Young's inequality. This proves the claimed integrated scale $m^C R A_0^2D_l^2$ in (5.8).

The freeze error per interval is $m^C R^{1/3}x_{\rm cut}=o(m^{-1000}/\nu)$. Every other lower error summed after the cube supremum costs at most $m^C\sum_{\mathcal B}\mu_l D_l^2\lesssim m^C\nu^{-2/3}$. Markov's inequality removes at most $m^C\nu^{1/3}$ intervals. On the rest the persistent witness energy is at least $m^{-C}/(\nu\mu_l)$. Persistence throughout $I$, bounded overlap of $B_{72}\times B_{72}$ and $|I|\ge R/2$ allow division of (5.8) by that length and by the witness floor. The factor is then $1+\nu\mu_lD_l^2\lesssim m^C\nu^{1/3}$. This deals in particular with observations in distinct short bursts inside one interval. The argument never multiplies the two time suprema.

## Retained directions and the two defects

**First attempted counterexample.** On the exact plane $q=0$, $V=(1,\epsilon\widehat\xi)$ and $V_*=(1,\omega_\kappa)$ in the plane chart. On the opposite direction the difference has Euclidean length two. Thus no uniform $O(\alpha)$ estimate holds for the full annulus. This plane has no witnesses, so this observation alone only tests the asserted norm. Even if a retained cap exists on another graph, the same opposite direction gives $2-O(E+D)$ by (6.5) and the launch normalization. The revision confines (6.11) to $B_{30}$ and $|\omega_{\epsilon,*}(\xi)-\omega_\kappa|\le20\alpha$. No such estimate is used on a full sign.

On a nonheavy $I$ take $M\asymp\nu^2m^{-10}$ and $R/2\le d\le R$. Then
$$
 \mathcal J\le3m^4/\nu,\qquad D^2=Md\mathcal J\lesssim m^{-5},\qquad
 M\mathcal P_M/\lambda\lesssim m^{-19},\qquad
 \mathcal V\lesssim m^{14}.
$$
The last bound prevents invoking the strict short-interval dispersion proof unchanged. [I, Proposition 19 and Lemma 20](../publication/sections/rays.tex) only require the common launch bound and small $E,D$. The two exceptional sets for the launch in (6.2) have total length at most $3d/4$ by (4.4) on the whole $S$, including both full signs. All cubes use this one time. The coarse generator is $V=L'_v=H_vdu$, $b_v V=T_v+N_v$ and $V/V^0=n_v(T_v+N_v)$. Its Hessian equation retains $\mathbf R_v(\cdot,V,\cdot,V)$ and the full Ricci trace of the smoothed graph.

**Propagation at cap accuracy.** Rays from $B_{30}$ stay in $B_{40}$. Put $\delta_0=E(R^{1/6}+M^{-1/6})$ and $G=EM^{-1/6}$. Along the ray the connection gives $\dot V=-U_v\dot v(V)$. Integrating the derivative of $U_v(v-q_*)(V)$ bounds the change of $V$ by $C\delta_0(1+\int_I\Lambda)$, which is $o(\alpha)$. The coarse launch at $\omega=\epsilon\xi/\rho$ equals $\epsilon H_*\zeta_{\epsilon,*}/\rho+O(\delta_0)$. The normalization for $V_*$ fixes the length of the spatial **covector**, so the value estimate holds throughout the enlarged region. A positive spatial order alone costs $O(R_1/M)=O(G)$ in the rescaled norm. For $b\ge1$ frequency derivatives, also with scaled spatial derivatives through total order nine, the bound by I (7.11) is
$$
 C_b(M/\lambda)^b\mathcal P_M^{b-1}\lesssim M/\lambda.
$$
One label derivative is free, and the homogeneous direction map supplies the powers of $\lambda^{-1}$. The cutoffs from $B_{20}$ to $B_{30}$ and $10\alpha$ to $20\alpha$ cost powers of $(MR)^{-1}$ and $M/(\lambda\alpha)$, both small. They are inserted after differentiation. This proves (6.11).

**Rescaled lower symbols.** In a signed lower patch use the central spatial unit direction $\sigma_\gamma$ obtained by lowering $e_*(1,\omega_\gamma)$ and normalizing its spatial part with sign $\epsilon$. In an orthonormal basis of $\sigma_\gamma^\perp$ put $\xi=\mu_l(s\sigma_\gamma+\alpha z)$, $s$ in a fixed positive compact interval, $|z|\lesssim1$. The frame direction equals a smooth function of $\alpha z/s$ with value $\omega_\gamma$ at zero. Dividing its difference from $\omega_\gamma$ by $\alpha$ gives bounded derivatives by the integral mean value formula, including longitudinal derivatives. The same holds relative to $\omega_\kappa$ for centers within $20\alpha$. Normalizing the bump sum in §4.1 leaves uniformly bounded rescaled derivatives at fixed $\delta_{\rm cap}$ by bounded overlap and a positive lower bound on the denominator. The rescaled row in $p_\gamma^*=\zeta_{\epsilon,*}b'$ satisfies $\|\mu_l b'\|_{C^4}\lesssim1$ by homogeneity and the fixed spectral gap. Compact support and two applications of $1-\Delta_{s,z}$ give an integrable majorant $(1+|y|^2)^{-2}$ for the transformed kernel. The linear rescaling preserves the $L^1$ norm. This also verifies the uncontracted estimate for distant labels.

For each sign, writing $\epsilon H_*\zeta_{\epsilon,*}=r_\epsilon e_*(1,\omega_{\epsilon,*})$ gives
$$
 \zeta_{\epsilon,*}(V_*)=-\epsilon r_\epsilon r_*|\omega_{\epsilon,*}-\omega_\kappa|^2/2,\qquad
 \mathcal D_*(\xi)(b'\zeta_{\epsilon,*})=\mathrm i b'\zeta_{\epsilon,*}^{\otimes2}.
$$
The $00$ entry follows from $H_*(\zeta,\zeta)=0$ with the mixed term counted twice. The two gains in the same rescaled $C^4$ bounds are $\alpha^2,\alpha^4$. The cutoffs of $M(1-\mathsf S_k)$ and $\mathcal D_*\mathsf S_k$ cost at most $w_l=\min(M,\mu_l)$, since the transition only occurs at $\mu_l\asymp M$. On a flat packet of frequency $\mu_l$ tilted by angle $\alpha$ from $\omega_\kappa$ with aperture $\alpha/10$, the two contractions attain those powers before the cutoff factors. Reversing the sign and spatial frequency together leaves the direction unchanged. A parallel profile of $x\cdot\omega-t$ at $p=0$ has $Q=1$ and Hessian of rank at most one with both contractions zero. These are tests of the symbols only.

For (6.12) the near contribution is $O(\alpha^2\sqrt M B)$ since the number per scale is bounded. Outside $\mathcal B$ the square sum of $w_l/\sqrt{M\mu_l}$ is $O(m^{-80})$. For all remaining centers the negation of (5.1) gives $m^{-500}/\sqrt{\nu\mu_l}$ in $L^2_I L^\infty(B_{50})$. There are $O(m^{80})$ centers per scale, so this costs $O(m^{-420}\sqrt{M/\nu})$ after summing $w_l/\sqrt{\mu_l}$. The tails are negligible since $\mu_lR\gtrsim\nu m^{-89}$. This calculation includes a full sign when every test fails. Finally [I (2.7)](../publication/sections/geometry.tex) is the solved equation for $q$. The high return in the commutator for $\partial_t^2 A$ costs
$$
 M^{3/2}\|\partial_x(q-v)\|_2\|q-v\|_\infty
 \lesssim M^{3/2} E M^{-2/3}\Lambda/M=G\Lambda.
$$
The kernel derivative and low coefficient derivative cost $O(\Lambda^2/M)$ and freezing costs $O(\delta_0\Lambda)$. All fit $m^{-40}\sqrt{Mx_{\rm cut}}$ in $L^2_I$.

**Defects and operator bound.** Formula (6.13) is independent of the smallness gains. The ambient null tangent has normal coefficient $-a_q Vh'$ and projected coordinates $V-(Vh')U_q$. Squaring the projection gives $-a_q^2(Vh')^2$. Adding $h'dc$ gives the positive cross term $2h'a_v^2\partial^2 A(V,V)$ by $S_v(V,\cdot)=0$, the negative mixed term and the signed square in (6.13). The exact trace kills $c\partial^2F$. Both signs have principal coefficient $-\rho^2/\lambda$ and wave coefficient $\mathrm i\epsilon\rho/\lambda$.

[I (8.1)–(8.6)](../publication/sections/operators.tex) permits large $\mathcal V$. Apply its global estimate to the cut-off smooth differences, taking $h',dh',H_q$ and the frozen contractions outside as output multipliers. The integrated principal cost is
$$
 \frac{\lambda}{M^2}\int_I
 ( Z^2+\Lambda Z+\Lambda^2 R_1/M+\Lambda^2 R_1^2/M^2 )
 \lesssim m^{14}(m^{-40}+G)=O(m^{-26}).
$$
By I (7.23) and [I (9.6)](../publication/sections/waves.tex) the wave row costs $O(D+\mathcal J+E^6D/M)$, including the separated pure third time derivative. This is $O(m^{-5/2})$ for the norm in (6.15), with no output projection.

**Optional precision at (6.14).** Say explicitly that the norm in (6.14) is global on the supporting annulus. The restricted norm just used for (6.11) could not bound that global operator for a symbol supported entirely outside $B_{30}$. The text already specifies the extension by cutoffs in lines 348–352 and invokes the full estimate in lines 480–496. This clarification changes no application.

For the alternative strip proof I checked the shift of the pole in (6.9). The identity $C_1=\mathcal Z B_v$ and transport of $\partial_\eta\mathcal U$ give an error bounded by $C\sigma|Q_c|+CS_0 G(e'+K_0/M)$, using $M(|h'_+|+|\Delta h'|)\lesssim G$. In the near-cone case $S_0\asymp\tau$, the squared additive angular error is $O(G^2\mathcal V/(\lambda S_0))\lesssim\zeta/S_0$. The clipped meridian derivative on the remaining strip integrates against $\sin\theta\,d\theta$ with cost $O(\zeta/S_0)$. At $r\ge2\tau$ the strip avoids both poles. Two radial integrations in $d\xi=\rho^2 d\rho\,d\omega$ give the kernel $C\lambda^3/(1+\lambda S_0)$, hence the squared observation cost $C\lambda^2m$ by time Schur. The measurable sample argument uses only a single sign.

## Reproduction and (7.1)

At launch the frozen line range gives $p_\kappa^*=\mathrm i\zeta_{\epsilon,*}\beta_\kappa/\lambda$. The row has bounded values and polynomial seminorms. Its support lies within the input cap or in the full sign. The adjoint with a fixed radial plateau before row multiplication costs $O(1)$ by (6.14). Although $\lambda\|h'\|_\infty$ can be large, the derivative of the paired correction in (6.18) costs $O(G\lambda|x-y|)$ through ten label derivatives. Seven integrations by parts absorb that one growing factor. Schur gives a squared $m^C\delta_0^2$ mismatch on the local data. Combined with (6.16) this is at most $m^C\nu^{-1/3}A_0^2$ after overlap. Packing at a single witness bounds the number retained per cube, and with no witness the sum is formed before launch. A loss of $\alpha^{-2}$ on the principal waves would invalidate the count.

For $Z=V_\kappa-d\psi_{C,\kappa}$ define $B_Z=\|\mathbf1_{B_{12}}Z(s)\|_2$, $F_V=\|\mathbf1_{B_{12}}\mathcal L V_\kappa\|_{L^1_I L^2}$ and $F_\psi=\|\square_{\mathbf g}\psi\|_{L^1_I L^2(B_{20})}$. The two shrinking balls from $s$ reach $B_{10}$ in either time order, since $d\le R$ and $|J_V|\le2d_V$. Reversing time changes both current and divergence signs in the spatial evolution. Gronwall costs $\exp(C x_I)$, uniformly bounded. Thus
$$
 \mathcal E_I(\eta_C Z)
 \lesssim (1+d/R)(B_Z+F_V+F_\psi)
$$
including both new cutoff sources. For the first and third terms use (6.1) **per interval** and count at most $Ch/R$ of them. For each fixed global label the second satisfies
$$
 \sum_{I,C} F_V^2
 \lesssim\sum_I\left(\int_I\|\mathcal L V_\kappa(t)\|_2\,dt\right)^2
 \le \|\mathcal L V_\kappa\|_{L^1_S L^2}^2.
$$
The first inequality is Minkowski in the cube index and bounded overlap. The second uses disjoint interiors even for many separated bursts. Summing the polynomial list of global labels by (4.4) gives exactly (7.1),
$$
 \sum_{I,C,\kappa}\mathcal E_I(\eta_C Z)^2
 \lesssim ((m^{-5}+m^C\nu^{-1/3})h/R+m^C) A_0^2.
$$
The adapted residual cost is at most $\lambda^2m^4$ times this sum. The exterior on $B_3$ costs $C_Nm^C\lambda^3d(\lambda R)^{-N} A_0^2$ per interval by the common-field kernel sum and (6.1) for individual waves. Since $h/R\ge\nu m^{-11/2}$ and $\lambda R=m\nu^2$, these costs fit $C\lambda^2 m(h/R)A_0^2$. Applying (4.5) once on the whole half before the cube sum also avoids a factor $h/R$. Together with separated, removed and heavy intervals the squared cost divided by $\lambda^2 A_0^2$ is $O(\nu x_K+\nu h+m^C\nu^{1/3})$, bounded by $C\nu(x_K+h^{1/3})$. The zero field is immediate.

## Consequence and limits of this check

At $\lambda h\ge1$ the two halves of (4.11) with the observed $G_j$ give $\lambda\nu D_j^2=c_j(K)^2$. For $\lambda h\le1$ the ball and annuli cost $\lambda^2 hD_j^2=(\lambda h)^{2/3}h^{1/3}c_j(K)^2$ by Bernstein. Summing gives $x_K\le C e_{\rm in}^2(h^{1/3}+x_K)$ with a constant independent of $K$. Smallness is chosen after that constant is fixed. The improvement in (8.1) is strict on smooth prefixes. The later blockwise supremum in (8.5) uses the weight at each center, then monotonicity $c_j(K)\le c_j(J)$ and splitting at zero. No exchange of a sum and an unrestricted time supremum is needed.

The downstream hypotheses remain compatible with [I, Proposition 33 and Lemmas 34–35](../publication/sections/smooth.tex) and [I, Lemmas 37–38](../publication/sections/comparison.tex) on a given smooth graph at $r=5/3$. The local cone and extension facts in [I (15.2)–(15.3)](../publication/sections/completion.tex) are used only where the initial comparison is classical. The strict global construction for $r>5/3$ is never passed to the limit in $r$. The unchanged rough identification and patching depend on the comparison of the new constructions, with physical speed one. My verdict covers the amendments and their use in the observation and propagation argument. It leaves the project status and any external specialist assessment to the coordinator.
