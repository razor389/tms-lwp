# L62-08 · Independent reader report on the endpoint article

28 December 2026

Theorem 1 is supported on the stated inputs with the interval convention used in the proof. I found one ambiguity with a concrete failure under a broader reading. I found no unresolved estimate for the theorem. This is a mathematical reading of the article and its imports, with no change to project status.

## Text examined

I used the [endpoint article](../review/2026-12-28-endpoint-01-submitted/main.tex), its [companion I, 27 December 2026](../publication/main.tex), the cited editions below and standard analysis. I did not use research notes or review reports as mathematical inputs. Replacing each TeX input by its contents, UTF-8 with LF and no added separators, gives the following expanded SHA256 values.

- Endpoint 958F5E365E06F4A3DB6C19C5B972071C25E20446D8EF632C1CFB0674BB819F13
- I CBE73A55E8C070E8A7184730099CFBBB3BADDBB88FFEE30912CF27BC7DD00D51

The table gives raw file SHA256 prefixes. Equation and line locators refer to this reading of **958F5E365E06**. I checked the portions of I used here, including the range of the hypotheses. I did not independently audit the entire strict Cauchy theorem.

| Source | Raw SHA256 | Locators | Disposition |
|---|---|---|---|
| [Main](../review/2026-12-28-endpoint-01-submitted/main.tex) | B018873F35A7 | 19–50, abstract and order | Supported as a description of the proof |
| [Introduction](../review/2026-12-28-endpoint-01-submitted/sections/introduction.tex) | 59F618C7924E | 21–53, Theorem 1 and (1.2) | Supported for the stated gradient bound and margin |
| [Inputs](../review/2026-12-28-endpoint-01-submitted/sections/inputs.tex) | 0CCCDFEEE2F2 | 62–87, 110–190, Proposition 2 | Supported on subintervals, see domain objection |
| [Grid](../review/2026-12-28-endpoint-01-submitted/sections/grid.tex) | 0B536DF14BE8 | 11–25, 29–114, Proposition 3 | (3.2)–(3.4) supported directly, (3.1) after §7 |
| [Projections](../review/2026-12-28-endpoint-01-submitted/sections/projections.tex) | 74CF2294697C | 92–284, 293–541, Lemmas 4–5 | Supported with the rescaled cap choice |
| [Currents](../review/2026-12-28-endpoint-01-submitted/sections/currents.tex) | AF6957AACB21 | 14–22, 93–117, 157–272, Proposition 6 | Supported, removal independent of the high field |
| [Optics](../review/2026-12-28-endpoint-01-submitted/sections/optics.tex) | A51524C4FC83 | 18–42, 165–303, 305–647, Proposition 7 | Supported on the nonheavy intervals |
| [Observation](../review/2026-12-28-endpoint-01-submitted/sections/observation.tex) | 1032D1E4A57D | 5–83, 87–117, Propositions 3 and 8 | Supported, including the ball and both halves |
| [Evolution](../review/2026-12-28-endpoint-01-submitted/sections/evolution.tex) | 75127DA60933 | 32–134, 151–313, Proposition 9 | Supported, including independent planes and launch times |
| [Uniqueness](../review/2026-12-28-endpoint-01-submitted/sections/uniqueness.tex) | FA21E9741C0A | 11–71, 75–138, Lemma 10 | Supported in the local distributional class |
| [Assembly](../review/2026-12-28-endpoint-01-submitted/sections/assembly.tex) | F497B2F21280 | 5–31, 35–133, 137–170 | Supported, including common time and both comparison faces |
| [References](../review/2026-12-28-endpoint-01-submitted/references.tex) | AB6B7164A4AC | 3–20 | Editions and scope consistent |

## First failure under a broader interpretation

In §2 line 62 “closed $K\subseteq J$” needs the subinterval convention signaled by the two halves, the heading of §7.2 and §8 lines 145–148. If this meant all closed subsets of positive measure, the first undefined operation would be division by $\int Z_0\,dV_{\mathbf g}$ at lines 124–125. Take the exact zero graph, $p=0$, $J=[0,1]$, dyadic $a\ge4$ and
$$
 K=[0,1/(256a)]\cup[1/2,1/2+1/a].
$$
Then $a|K|>1$ but at $t=0$ the entire support $1/(32a)<t'<1/(16a)$ is missing. This also defeats the assertion at lines 155–156 about sampling inside $K$. The repair is to specify closed **subintervals** at first use, including in the suprema in (8.4). For an interval the time available inward is at least $h/2\ge1/(2a)$ and I (6.12)–(6.13) give the denominator at least $1/2$. Every use in the argument passes this test.

I read the rescaled bumps of §4 lines 53–77 as a choice. Smoothness, support and overlap alone would allow arbitrary oscillations on overlaps and would not give the seminorms used in §6 lines 434–444. A maximal $a_0\alpha/3$ separated net with a fixed bump of the squared chord distance divided by $(a_0\alpha)^2$, one through normalized distance $1/2$ and zero by one, normalized by the sum, gives all the required derivatives. On rescaled frequency boxes each derivative of the direction of positive order has an $O(\alpha)$ factor. This disposes of the objection for the profiles used.

## Propagation, scales and directional recovery

The inputs are a smooth exact graph in the slice-preserving chart at an admissible plane, $|J|\le1$, $E\le\varepsilon$, $Q\ge Q_p/2$ and $x_J\le1$. The initial face for energy can be either end of $J$. I [§2](../publication/sections/geometry.tex) (2.10)–(2.16) includes $r=5/3$. Projection of successive immersion tangents has a normal increment, and Gram renormalization changes that increment by $O(d_i^2)$. In particular the full connection cost is $\sum d_i\Lambda_i\lesssim B^2$, including time and skew entries. I [§4](../publication/sections/sources.tex) (4.14) and [§6](../publication/sections/propagation.tex) Proposition 13 give gaps $1/12,5/12$ for the centered weights. Absolute summation after the time suprema costs the kernel $2^{-(l-i)_+/3-2(i-l)_+/3}$. In I Lemmas 14–16 use $a_{\rm I}=1/a$, $J_{\rm I}=K$, and $I_{\rm I}=S$. The enlarged interval is inside $K$. There is no use of a bound for $x_K$ stronger than the temporary one.

I [§11](../publication/sections/transfer.tex) (11.1)–(11.2) concerns output projection and all input frequencies. Its (11.15) charges transverse data to integrated spatial curl, and (11.17)–(11.18) choose the source subdivision before the band and then smallness. In (3.2) the two optical charges multiply to $|D'|\int_{D'}\Lambda_k^2$ on a piece. Clipping the balancing scale below one gives $a x_D\lesssim |D|/a$, and above $a$ gives $a|D|\lesssim x_D$. With $y=h^{1/3}$, $y x_K^{2/3}\le C y^{2/3}(y+x_K)$, so $m h^{2/9}\le1$ handles short $K$. The heavy contribution is at most $C\nu x_K$ by summing $|I|^{1/3}x_I^{2/3}$ before estimating. For nonheavy $I$ the excess count at frequency $a$ is at most $C m^3(a/\lambda)^{1/3}$. This is bounded on the lower band even at its upper edge.

For Lemma 4, on the frozen roots
$$
 e^T\zeta_\epsilon=\epsilon|\zeta_\epsilon(e_0)|(-1,\omega_\epsilon).
$$
The positive exponential in the kernel therefore selects the stated sign. At zero speed, $U_0=0$, the spatial cutoff requires $|\xi|\simeq a$ and the temporal argument is $O(E)$, outside the fixed support. Thus no loss $E/\alpha$ enters. The coordinate speed includes the shift. In (4.6), before dividing by $r$, the derivative of the coarse tangent contributes at most
$$
 C\big(B(t)^2rD+\Lambda_l(t) r D^2 b_r\big)\lesssim D^2 b_r^2 .
$$
The second summand uses the height remainder since the normal annihilates a tangent chord. Dropping this part of the projection on a tilted plane would leave a first order error. The endpoint tails cost $\sum_{i>l}(D b_r d_i+d_i^2)\lesssim D^2 b_r^2$. After spatial integration the differentiated kernel costs $r^{-2}$ times rapid decay in $\tau/r$ times $b_r^2$. Hence (4.7) integrates it at cost $O(m^C x_S)$, even for multiple bursts. Each time face has an integrable $r^{-1}$ profile. The identity (4.8) moves the whole time-density error to the endpoints and a spatial divergence. Convolution with the frozen group pays $|\tau|/r$ for that divergence. The unextended source costs $\sqrt{|\tau|}$ in $L^2_t$, and the homogeneous extension costs $O(\sqrt r)$ at the faces. The Jacobian $\varrho\det e=1$ fixes the multiplier normalization.

For (4.10) take the product of $\|Q^\perp U\|_2\lesssim A_U$ and $\|Q^\perp U\|_2\lesssim r\|(dU)_{\rm sp,sp}\|_2$. This avoids a squared curl norm in time. On the closed rows the sum of the two projections is exactly the identity. The integrated squared composition error costs $m^C r x_S A_U^2$. The outer annulus then costs $a^3$ in squared Bernstein. A persistent divergence-free spatial mode on the flat graph would evade a two-line reconstruction without this curl term.

Lemma 5 uses I (4.4)–(4.7) for both the scalar columns and the density-weighted source, and [I (5.3)–(5.6)](../publication/sections/reconstruction.tex) for the coefficient tail. The low subtraction is held fixed during evolution. In (4.16) the two kernels annihilate constants, and the low part in the frozen convolution misses the outer annulus. The remaining coefficient product costs $(rD_l)(r^{-1/2} B)=\sqrt r B D_l$, including the term with a derivative on the coefficient in $L^3$. The flat inverse has a strictly positive minimum singular value even on the two stationary modes. On exact frozen closed columns the group preserves $e^T\zeta_\epsilon$, so the first-index projection commutes with the inverse after restoring coordinates. The discrepancy on general columns factors through (4.10). Finally the second-index inverse gradient after normalization has $L^2$ kernel norm $O(a)$, so the squared integrated error costs $a^2 r D_l^2=a D_l^2$ up to the permitted polynomial for the signed estimate. In (4.11) the sharper integral $\int_S\delta_r^2\lesssim r x_K$ gives the extra $x_K$, with fixed profiles and no cap losses.

## Separated observations and comparison waves

For the currents of Proposition 6 I get $d_V\,dx=2\mathbb S[V](T,e_0)d\mu_g$, since $T^\flat=-n\,dt$ and $\varrho\,dx=n\,d\mu_g$. The source sign follows from $\mathbf D^\beta\mathbb S_{\beta\delta}=fV_\delta+V^\beta(dV)_{\beta\delta}$. Taking real and imaginary parts restores positivity. Speed two on the chart controls both shrinking and expanding balls. A test with a single wave repeated over many time intervals shows why one cannot sum $L_V$ in (5.3). The summed quantities actually used are $L_V-L_V^s$ and $H_V^2$, with $\ell_C^2 L^1_t$ bounded by $L^1_t\ell_C^2$. A supremum over cubes is taken before time integration for the recovery errors. The kernel from outside the cutoff has summable lattice majorant because the input is separated by at least a fixed multiple of $R$.

A witness must force (5.5) after the common removal. Indeed
$$
 R^{1/3}X_0=\nu^{-4/3}m^{13/3},\qquad
 \sum_{l\in\mathcal B}aD_l^2\le \sup_{l\in\mathcal B}a^{-1/3}\sum_l c_l^2
 \lesssim m^{30}\nu^{-2/3}.
$$
The first term beats the witness threshold even with a polynomial multiplier. The second divided by that threshold removes at most $m^C\nu^{1/3}$ intervals. Exceptional intervals are chosen using only lower fields.

For (5.6) the error on changing events is $O(E m^{-250/6})=o(\alpha)$, while at one event differentiation of the velocity difference pays $O(E\theta)$. The weighted line estimate (5.7) requires an operator constant independent of $a_0$ on the small leading term. At a frozen point Plancherel gives that constant by the smooth direction map and the size of the enlarged cap. Use a square partition at $\ell_1$ for the global norm, choosing its exponent after the symbol seminorms. The errors $m^C(\ell_1^{1/6}+1/(a'\ell_1))$ can then be made smaller than $a_0\alpha$ by increasing $j$. Conjugating by the decaying one-dimensional weight costs $O(m^C/(a'R))$. Commuting the compact cutoff costs $O(m^C/(a'\ell_2))$ on full energy, whose square is at most $m^C/a'$. All these comparisons remain valid in the lower band where $a'R\gtrsim\nu m^{-89}$. Choose $a_0$ using only the uniform leading constant. The mixed terms in the product identity cost $C\theta^{-1}\int b_V^2\|V'\|_2^2$ and its reverse after absorption. The two face terms and two source terms cost $m^C R A_0^2 D_l^2$. On $B_{72}\times B_{72}$ the weight is bounded below. Dividing by $R/2$ and then by the witness floor costs $m^C\nu a D_l^2\lesssim m^C\nu^{1/3}$ relative to $A_0^2$. This tests the case in which the two waves peak at opposite ends of each interval. Energy persists on the enlarged ball throughout, without synchronized peaks.

For Proposition 7, the common time $s$ exists by the $1/2+1/4$ exceptional fractions. In [I §7](../publication/sections/rays.tex), (7.2), (7.5)–(7.6), Proposition 19 and Lemma 20 apply with $h$ there equal to $h'$ here. In particular $V=H_vdu$ is affine, $V/V^0=n_v(T_v+N_v)$, and the Ricci trace contains $(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)$. Gauss gives the needed $O(\Lambda^2)$ without minimality after smoothing. One has
$$
 D^2\lesssim Md X_0\lesssim m^{-5},\quad
 M(1+Md)/\lambda\lesssim m^{-19},\quad
 \mathcal V\lesssim m^{14},\quad
 G^2\mathcal V\lesssim E^2\nu^{-2/3}m^{52/3}.
$$
A direct use of the old angular estimate with $\mathcal V$ bounded would fail. The replacement in (6.9)–(6.10) is decisive. From $\partial_\eta\mathcal C=\mathcal Z B_v$, transport of $\mathcal Z$ and the derivative of $B_v$ give $|\mathcal D C_1|\lesssim R_1$, avoiding a large fixed-coordinate label derivative. In (6.9) the two error terms are bounded by
$$
 C G\big((D+R_1(t')/M)|Q_0|+\tau(e'+K_0/M)\big).
$$
Insert $|Q_0|\le |Q_c|+CS_0 e'$ to obtain (6.10). When $r\sim\tau$, $dK_0^2\lesssim M\mathcal J$ gives $(a')^2\lesssim G^2\mathcal V/(\lambda S_0)$, so the omitted cap has area $O(\zeta/S_0)$. Outside it the clipped meridian derivative has one sign, even if one initially allows multiple components of the strip. For $r\ge2\tau$ the strip stays away from both poles. The equal event uses volume. Radial integration on either sign and Schur in time on each measurable sample bound the squared observation cost by a constant times $\lambda^2\log(1+\lambda d)$. The same bound holds for the spatial supremum by the finite list argument.

I also tried the nearly parallel lower wave and a tilted background. Merely estimating ray direction by $D$ would lose the required angular gain. Integration by parts of $\dot V=-U_v\dot v(V)$ gives the sharper $O(\delta_0)$ change because $\int_I\Lambda\lesssim D$. At launch one needs the signed shifted root. Differentiated factors in the scaled seminorm cost $G+M/\lambda=o(\alpha)$. In the frozen frame the exact contraction is $-\epsilon r_\epsilon r_*|\omega_{\epsilon,*}-\omega_\kappa|^2/2$. This gives zero at coincidence for either sign, consistently with a co-propagating null plane wave. Such a plane wave is a symbol test only, since it lacks spatial $L^2$ decay. The $00$ completion in (6.12) follows from the frozen null equation. Returning high inputs at this step cost at most $M^{3/2} E M^{-2/3}(\Lambda/M)=G\Lambda$. Near centers cost $\alpha^2\sqrt M B$. Far centers failing the witness test cost $m^{80} m^{-500}\sqrt{M/\nu}$. Outside the band Cauchy–Schwarz costs $m^{-40}\sqrt M B$. These estimates also cover the two full signs when all lower tests fail.

The exact normal component of the coarse null tangent is $-a_q Vh'$. Its squared tangential length and $dc(V)=a_v^2\partial^2 A(V,V)$ give the first two terms in (6.13). I checked that [I (8.1)–(8.6)](../publication/sections/operators.tex) assumes small $E,D$ with no bound on $\mathcal V$. The tail used in (8.16) is controlled by $E(\int_M^\infty r^{-4/3}dr)^{1/2}\lesssim G$. The four derivatives on the frequency cutoff and five box derivatives in (8.17)–(8.18) fit nine scaled derivatives. The local factors $h',dh',a_q,U_q,H_q$ and frozen contractions can all be taken outside the operator. The principal part then integrates to at most $C m^{14}(m^{-40}+G)$. The lower order part uses [I (9.6)](../publication/sections/waves.tex) and retains $E^6 D/M$ from the pure time derivative. Its total is $O(m^{-5/2})$, as required before squaring.

At trace time $\lambda\|h'\|_\infty$ need not be small. In (6.17) the adjoint is applied first with a fixed plateau, followed by the bounded row. The cap derivatives appear only in the small mismatch. The interpolated correction difference divided by $|x-y|$ costs $O(G)$ through ten label derivatives. Seven integrations by parts absorb the factor $\lambda|x-y|$ and leave an integrable sixth power. With the common anchor and overlap this gives $m^C(\delta_0^2+R^{1/3}+(\lambda R)^{-1})\lesssim m^C\nu^{-1/3}$ for the squared mismatch. There are boundedly many retained fields per cube. In the absence of witnesses the angular sum for each sign precedes the launch. Paying a polynomial per principal wave would invalidate the calculation.

## Return, construction and identification

In (7.1) the common sources are summed over cubes then intervals at cost controlled by the original $L^1_S L^2$ norm squared, by disjoint time interiors and overlap in space. Only the local forcing and initial mismatch carry $h/R$. After (3.2) the residual costs, in units of $\lambda^2 A_0^2$,
$$
 C m^4\big((m^{-5}+m^C\nu^{-1/3})h/R+m^C\big)\lesssim m h/R
$$
since $h/R\ge \nu m^{-11/2}$. The exterior kernel sum also converges for infinitely many cubes. The retained principal term is $Cmh/R=C\nu h$. Exceptional and separated pieces cost $m^C\nu^{1/3}$, bounded by $C\nu h^{1/3}$. Thus (3.1) uses no improved mass estimate. For $\lambda h\ge1$, (4.11) yields $\lambda\nu D_j^2=c_j(K)^2$. Otherwise $\lambda^2hD_j^2=(\lambda h)^{2/3}h^{1/3}c_j^2$ including the ball. Only here absorb $C e_{\rm in}^2x_K$. Choose the profiles, all finite orders and small angular constant, the large frequency threshold and the finite low frequency constants first. Then decrease $\varepsilon$, then $c_G$ for both strict improvements and linearized absorption.

In [I §13](../publication/sections/smooth.tex) Proposition 33 and Lemmas 34–35 suffice at equality. The approximate mixed curls have a defect until passage to the exact graph. Restart uses the exact $H^3$ bound and the strict slope margin. In [I §12](../publication/sections/counting.tex) (12.3), (12.8)–(12.10) and [I §14](../publication/sections/comparison.tex) Lemmas 37–38 the temporary hypotheses suffice at equality. Subtracting one height constant gives the $L^6$ representative on every slice. The signed potential comes from the height component $a_q$ of the normal, with $\varrho a_q=Q_p^{-1/2}$. The $1/28$ time reciprocal shift yields exactly $1/12$ on the extreme frequency gap, and summing over $j$ costs the squared $\ell^2$ norm of a summable convolution with $c$. In particular no logarithmic bound on the initial trace enters. For fixed smooth endpoints the $H^5$ estimate along the segment allows $O_{\rm pair}(\delta^2)$ even with two time derivatives on the height. Summing before passing to the limit removes this dependence. The same-plane bound (8.3) is uniform.

Dividing the $c_j$ kernel by the centered weights leaves at least $1/12$ decay. This yields (8.5) with the supremum taken separately per block. Disjoint temporal bursts would defeat replacing that operation by a single common supremum. The tail argument uses convergence of the data. Low blocks converge by (8.3) and Bernstein, and time derivatives converge by the solved equation. For (8.6), [I (15.2)–(15.3)](../publication/sections/completion.tex) supply only classical agreement and smooth extension. The side flux sign holds in either time order since physical graph causal vectors are also $m$-causal. For large plane differences the bound is pointwise by (8.7). Otherwise $Q_{p_\theta}\ge q_1-|p^1-p^0|^2/4$ and the enlarged family permits interpolation. Choose the extension first and the mesh second. Agreement and comparison on balls then pass by strong convergence separately on each original plane. For long segments the number of restarts is bounded using $\inf n_p>0$.

For Lemma 10, spatial chain rules recover $\partial_\tau(\pi,w)$ in local $L^\infty L^2$. Inversion, weak compactness and interpolation with $3/2<b<5/3$ give joint continuity. The inverse Taylor error divided by the time step tends to zero in local $L^2$, giving (9.1) on every face. The centered extension gains $R^{5/3-3/2}$ by separating the low Fourier difference and using the exact spatial gradient. The fixed target map in §9 lines 103–119 has increment $o_s(|\delta|)$ because the slopes and their time derivatives agree at $s$ on $B_R$ for the competitor and its launch $Y_s$. Compare at $s+\delta$ using $Y_{s+\delta}(s+\delta)=P(s+\delta)$ there. Pointwise differentiability at each $s$ and one-sided continuity suffice. No uniform modulus in $s$ or comparison estimate for a preexisting rough competitor is needed.

Finally (10.2) uses the physical shift in both directions. The volume Jacobian is $R^4/\det C_p$ and the test gradient costs $R^{-1}$. Spatial overlap controls the cell lists before projection, and the two output tails in (10.3) sum for $b=5/3,2/3,1/2$. The three net scaling powers are respectively $3/2-5/3$, $3/2-2/3-1$ and $1/2-1/2-1/6$. The block suprema and $R$ fixed for a convergent family preserve uniform tails. Radius three leaves radius two for the worst time separation. This proves (1.2) globally by bounded overlap and gives continuity, with the height ball estimated by time integration. The lifespan uses $M_0,q_0$ alone.

## Scope of other citations

[Ai–Ifrim–Tataru v2, Theorem 1.3 and (1.20)](https://arxiv.org/pdf/2110.15296v2#page=6) gives $s>5/2+1/4$ here. [Moschidis–Rodnianski v1, Theorems 3.2–3.3 and §4](https://arxiv.org/pdf/2504.01244v1#page=17) uses small data on the torus for existence and additional frame and norm conditions for geometric uniqueness. [KRS v3, §11, Remark 11.1](https://arxiv.org/pdf/1204.1767v3#page=74) motivates geometric bilinear estimates. None supplies the endpoint inequality. I read the abstract's logarithm as a loss in direct summation of a single-interval upper bound. The proof makes no claim of an obstruction for all exact slope observations, optimality of $8/3$, or external certification.
