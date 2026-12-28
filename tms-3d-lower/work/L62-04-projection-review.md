# L62-04 · Independent review of the endpoint energy inputs and directional projections

28 December 2026 · Reader's report on §§2 and 4

I checked the TeX against the 27 December companion, edition 18. The only proof inputs are statements of that companion in their stated domains and standard Fourier, integration and Sobolev estimates. I used §3 for the scale definitions alone. This review concerns the estimates on a given smooth graph.

**Reviewed SHA256, raw bytes**

- §2 · 0CCCDFEEE2F21DE321EC18D16387701F973DBE79C9CD95E6B93AED93A22D2791
- §4 · 74CF2294697C763039C1CB7BF73C2F06100B4F1260AA095AB601592FB8F31598

| Text | Locator and use | Raw SHA256 prefix |
|---|---|---|
| [Endpoint master](../endpoint/main.tex) | lines 15–17, 39–50, version and order | B018873F35A7 |
| [Introduction](../endpoint/sections/introduction.tex) | lines 3–53, 77–129, equation and target | 59F618C7924E |
| [Inputs](../endpoint/sections/inputs.tex) | lines 1–190, (2.1)–(2.8) | 0CCCDFEEE2F2 |
| [Grid](../endpoint/sections/grid.tex) | lines 3–24, 72–121, (3.3) and cube conventions | 0B536DF14BE8 |
| [Projections](../endpoint/sections/projections.tex) | lines 1–541, (4.1)–(4.17) | 74CF2294697C |
| [References](../endpoint/references.tex) | lines 3–5, identity of [I] | AB6B7164A4AC |
| [Shared style](../../tex/krs.sty) | lines 4–9, 28–31, macros and counters | 96D39B73944D |
| [Companion master](../publication/main.tex) | lines 15–17, 41–63, version and order | 49AAF1492E3A |
| [Companion theorem](../publication/sections/theorem.tex) | lines 29–49, Fourier and block conventions | A8DBA564D826 |
| [Companion geometry](../publication/sections/geometry.tex) | (2.2)–(2.8), (2.10)–(2.16), Proposition 2 and lines 270–352 | 13622645D624 |
| [Companion energy](../publication/sections/energy.tex) | §3.1, Lemma 4, (3.2) and lines 115–119 | 64824FCC7B06 |
| [Companion source increments](../publication/sections/sources.tex) | (4.3)–(4.7), (4.11)–(4.14), Proposition 7 | F56409F9D2C0 |
| [Companion reconstruction](../publication/sections/reconstruction.tex) | (5.3)–(5.6), Lemma 11 | 49DC7541BDA3 |
| [Companion propagation](../publication/sections/propagation.tex) | (6.1)–(6.19), Proposition 13, Lemmas 14–16 | 45392886B548 |
| [Companion transfer](../publication/sections/transfer.tex) | (11.7)–(11.11), (11.19)–(11.22), comparison of formulas only | 81FD964BEF0F |

## Findings

| Claim | Verdict |
|---|---|
| Chart, Proposition 2 and (2.8) | Supported for closed **time intervals** as used throughout. Make the convention explicit at line 62. |
| Lemma 4, including the two sums by sign and the return of a general one-form | Supported for the stated smooth inputs on the two closed halves, using the rescaled smooth partition described in §4. |
| Lemma 5, (4.11) | Supported for every such interval with $ah\ge1$, either half, no grid or optical hypothesis. |
| Lemma 5, (4.12)–(4.13) | Supported at the stated grid scales. The suprema in the errors are uniform in the cube before integration. |

**First ambiguity with a mathematical consequence.** At §2 line 62, “closed $K\subseteq J$” can literally include disconnected sets. The first undefined formula on that reading is the quotient defining $\mathcal T_l^\iota$ at lines 122–125. Take the exact plane $q=0$, $J=[0,1]$, $a=2$, $r=a^{-1}$, and $K=[0,r/2]\cup[5r/8,9r/8]$. Its measure is $r$. For $t=r/2$ on the earlier half and $\iota=+1$ the entire time support lies in the gap. Both masses vanish, even for a small interval of such $t$ immediately to the left. The smallest repair is “For a closed subinterval $K\subseteq J$ of length $h>0$”. This is already the interpretation suggested by the two closed halves, their common face and the grid. I found no unsupported estimate under that convention.

## Chart, weights and columns

Fix the stated plane family and a smooth exact perturbation with $q\in C(J,H^\infty)$, $0<|J|\le1$, $Q(P)\ge Q_p/2$, $E\le\varepsilon$, $x_J\le1$. Constants below allow the plane bounds and the chosen profiles, uniformly in all higher norms, frequencies, grid intervals and either orientation. I use positive norms in $dt\,dx$. The density in an integral over the graph is $\varrho=\sqrt{Q(P)/Q_p}$.

The mixed column of $C_p^TmC_p$ is $D_p^2\beta_p=p_0p'$, and its time coefficient is $-n_p^2+\beta_p^TD_p^2\beta_p=p_0^2-1$. Thus $\det C_p=\sqrt{Q_p}$ and $c_1\le n_p\le1$. Conjugating the derivative of the physical flux by $C_p,C_p^T$ gives $a_qH$. Projecting the vertical vector onto the tangent and upward normal gives $U_q$ and $a_q$, respectively. This gives the displayed $\mathbf\Gamma,\Theta$ and harmonic scalar operator since $H^{\alpha\beta}\partial_\alpha q_\beta=0$. Solving $T=-nHdt$ gives $\beta_{\rm sh}^i=n^2 H^{0i}$, and $n\sqrt{\det g}=\varrho$. These checks include a nonzero initial shift. The normalized chart of a tilted exact plane is flat.

The hypothesis [I] (2.10) includes the closed endpoint. At $\gamma=2/3$ take $\nu_\pm=1/4$ even for the constant weight. Then $\eta_+=1/12,\eta_-=5/12$. Squaring [I] (6.3) gives (2.6) at either face, with the same $b_i$ by [I] (4.11). The exponential is bounded. Put $f_i=\mu_i^{2/3} b_i(J)$. For every $K$,
$$
 c_l(K)\le\sum_{i\le l}2^{-(l-i)/3} f_i+
                \sum_{i>l}2^{-2(i-l)/3} f_i .
$$
Young and the constant weight in (2.6) suffice with the individual time suprema already taken. The ball is included.

For the last estimate of (2.7), [I] uses a length equal to $r=1/a$. Apply [I] Lemma 16 with its whole interval equal to $K$, its subinterval equal to $S$, and $I'=S+\iota[0,r/8]$. Even when $r=h$, $I'\subset K$ and the support stays strictly inside $K$ at both faces. The denominator is at least $1/2$ by [I] (6.13). The graph-volume mean and the commutator mean vanish by [I] (6.14). Each intervening time occurs for a set of $t$ of length at most $r/8$. Hence the term $r^{-1}x_{[t,t+\iota r/8]_*}$ integrates to at most $x_K/8$. Formula (6.17) there yields $\sup_S\|G_l\|_2\lesssim D_l(K)$ by bounded coframe change and $\|\mathcal L G_l\|_{L^1_SL^2}\lesssim x_K D_l(K)$. The latter includes both differentiated slots and all curls. The other two claims of (2.7) use the full [I] (2.13).

For (2.8), $d_i\lesssim E\mu_i^{-1/6}$ by spatial Bernstein. Summing on either side of $\mu_l$ gives the stated powers $5/6,-1/6$. Cauchy–Schwarz with $\sqrt{\mu_i}d_i$ gives the alternative $1/2,-1/2$ powers with $B(t)$. The frame product and Gram normalization give an $O(d_i)$ step, and
$$
 |\partial e^{(l)}|\lesssim|\partial s_l|+\sum_{i\le l}d_i\Lambda_i
 \lesssim (1+E)\Lambda_l
$$
by [I] (2.6), (2.12)–(2.13). Split at reciprocal distance and integrate the truncated derivative, using the $E$ bound along a spacetime segment. At distance above one use differences from the flat values. Smooth composition gives $H$. The causal speed bound follows from $|\beta_{\rm sh}|+n\|g^{-1}\|^{1/2}\le2$.

## The sign and the moving projection

Work on the entire $S$ with $\mathcal E_S(U)\lesssim A_U$, also for complex forms and finite arrays. On a covector $(s,\xi)$ the quadratic form is $-(s-\beta_{\rm sh}\cdot\xi)^2/n^2+|\xi|_{g^{-1}}^2$. Thus $\zeta_\epsilon(T)=-\epsilon|\xi|_{g^{-1}}$ and $\epsilon H\zeta_\epsilon=|\xi|_{g^{-1}}T+\epsilon g^{-1}\xi$ is future. This gives (4.1) and the labels $\epsilon\widehat\xi$ at $q=0$. The first row of $(D^\delta\zeta_\delta)\zeta$ is $-\varrho H(\zeta,\zeta)$ and the last three cancel. At eigenvalue zero one has $U_0=0$, $H^{ki}\xi_k U_i=0$. Uniform separation on the unit sphere gives bounded spectral projections. Resolving $(h_0,\xi v)$ in the two root vectors gives (4.2) directly.

On a root the arguments of the two radial factors for the correct sign both equal $|\zeta(e_0)|/a=(1+O(E))|\xi|/a$. The other sign has negative time argument. On the stationary branch the spatial support forces $|\xi|\simeq a$, so the time argument is $O(E)$. It misses the fixed positive support for sufficiently small $E$ independent of $\alpha$. For a rescaled partition, each fixed number of differentiations costs at most a fixed power of $\alpha^{-1}=m^{40}$. The number of labels is $O_{a_0}(\alpha^{-2})$ and summation for each sign replaces the angular cutoff by one.

### Simultaneous derivative and both faces

Write $b_r=b_r(t,t')$ as in §4, $D=1+|y'-y|/r$. The path estimates for the coarse slope come from the two costs
$$
 |x'-x|r^{-1/2} B(t)+(|t'-t|/r)^{1/2}x_{[t,t']_*}^{1/2}\lesssim Db_r .
$$
Integrating $B^2$ costs at most $Db_r^2$. For the height remainder integrate $s_l-v$ and $q-s_l$ along this same path. The latter time integral is bounded by $\sqrt{r|t'-t|}\sqrt{x_{[t,t']_*}}$. This gives $O(rD^2 b_r)$ in total.

The signed extraction $\mathcal P=m^{-1}M_l(y)^T\bar m$ satisfies $\mathcal P J_v=(e^{(l)})^{-1}$, $\mathcal P\nu_v=0$. In $r(e_c^y+e_c^{y'})\vartheta$, differentiation of $\mathcal P$ costs
$$
 C\big(|y'-y|B(t)^2+r^{-1/2}B(t)\,rD^2b_r\big)\lesssim D^2 b_r^2
$$
because the normal pairs with the height remainder times $a_v$. With $\mathcal P$ now fixed the coarse frame difference costs $\int(B^2+Db_r|\partial s_l|)\,ds$. Each higher step of the unnormalized ambient frame adds $a_{s_i}\nu_{s_i} q_i^T Y_{i-1}$. The Gram change is the **negative** square of the removed normal coefficient. After normalization the projected tail at either endpoint is bounded by $C\sum_{i>l}(Db_r\,d_i+d_i^2)\lesssim D^2b_r^2$. Thus the extension from a compact displacement in [I] to all $D$ loses only polynomial factors. Since $|r\vartheta-(y'-y)|\lesssim E|y'-y|$, Schwartz decay gives (4.6).

Integration by parts in $dV_{\mathbf g}$ yields $+A\operatorname{div}_{\mathbf g}e_c$ and the **negative** upper-minus-lower face term with $\varrho e_c^0$. The connections on the input frame and the output coframe cost $B(t')^2$ and $B(t)^2$, respectively, after the trace and curl. The two face kernels cost $C_Nm^C r^{-1}(1+|t-t_f|/r)^{-N}$ each in spatial mass, integrable uniformly even when $|S|<r$. For fixed $\tau$, the time mass in (4.7) is bounded by $C(r+|\tau|)x_S$ by counting the intervening times. Hence the differentiated kernel costs at most
$$
 C_Nm^C A_U x_S\int r^{-2}(1+|\tau|/r)^{-N}(r+|\tau|)\,d\tau .
$$
The undifferentiated bound has spatial mass $C_Nm^C r^{-1}(1+|\tau|/r)^{-N}$. This proves the energy and source part of (4.4).

### Comparison with the frozen operator and return

Freezing the matrix kernel in coordinate volume costs $C_Nm^C r^{-4}D^{-N} b_r$. The two arguments in the mean value estimate remain within $O(E|z|/r)$ of $z/r$. The coefficient and frame errors use the path bound and the two endpoint tails. Minkowski with (4.7) gives $C m^C\sqrt r A_U$ in spacetime $L^2$.

For the time comparison keep $M^\delta=\mathcal M^\delta(y)$ fixed in **both** variables of the input equation. With $R^\delta=(\mathcal M^\delta-M^\delta)Z$, writing $M^0 Z'=M^0 Z+R^0$ gives (4.8). For $Z=U$ the forcing is $(-\varrho\mathbf D^\beta U_\beta,(dU)_{0i})$. Smoothness up to the faces, a finite energy on one slice and $\mathcal L U\in L^1_S L^2$ give strong $L^2$ traces by [I] Lemma 4. In the evolved identity for $Z$, the initial correction is $+(M^0)^{-1}R^0(t)$ inside the group and the final one is $-(M^0)^{-1}R^0(t+\tau)$ outside. This holds for negative $\tau$ as well.

In $r\xi$ variables the group derivatives are bounded by $C_k(1+|\tau|/r)^k$, by differentiating the exponential in integral form using the bounded group on all subsegments. This avoids differentiating spectral projections at zero. The spatial transform of the partial kernel is $r^{-1}$ times a Schwartz function of $(\tau/r,r\xi)$ uniformly up to $m^C$. Thus spatial majorization is uniform in the frozen point even after one scaled derivative. For each $\tau$ the endpoint and divergence errors together have time $L^2$ cost, before integrating in $\tau$, at most
$$
 C_Nm^C A_U r^{-1}(1+|\tau|/r)^{-N}
 (1+|\tau|/r)\sqrt{(r+|\tau|)x_S}.
$$
Indeed apply (4.7) at each intermediate displacement and pay $r^{-1}$ for the spatial divergence. The source has the same outside kernel factor with $\sqrt{|\tau|}$ in place of the last two factors by time Young. The omitted homogeneous tails give squared time cost $O(m^CrA_U^2)$ since $\int_S(1+\operatorname{dist}(t,\partial S)/r)^{-2}\,dt\le2r$. The frozen evolution on each root has phase $z\cdot\zeta_\epsilon$. The substitution $z=r e(y)\eta$ has $\varrho\det e=1$, so the positive transform in §4 gives precisely $p_\gamma$. This proves the remaining part of (4.4).

For (4.9), the first spatial kernel has half moment $O(m^C\sqrt r)$ in $L^1$. The parameter derivative of the second has a common $L^1$ majorant $O(m^C)$. Apply (2.8) between the two outputs. In (4.10), bound one transverse factor by energy and the other by $Cr\|(dU)_{\rm sp,sp}\|_2$ using the Fourier wedge with $\xi$. On the support of $P_l$, $1-\sum p_\gamma$ annihilates the closed rows, so it factors on the right through the enlarged transverse multiplier even when the zero eigenspace differs from the Euclidean transverse plane. Composition, the integrated curl estimate and (4.4) now give (4.5). The outer $P_l$ permits squared Bernstein cost $Ca^3$, yielding $m^C a^2 A_U^2$. This argument allows unrestricted input frequencies.

**Test of the time loss.** On the flat exact graph choose $U=(0,a^{3/2}f(ax)\psi((t-t_*)/(\delta r)))$ with a nonzero divergence-free Schwartz vector field $f$ supported in Fourier space near the unit sphere where the unit-scale annular symbol is bounded below, and a smooth compact time bump equal to one near zero. Put its support inside $S$. Then $\mathcal E_S(U)\lesssim1+\delta$ by integrating both types of curl. The two summed kernels by sign have spatial mass $O(r^{-1})$, so $\|\sum V_\gamma(t)\|_2\lesssim\delta$ on the pulse. For fixed small $\delta$ the left of (4.5) is bounded below by $c\delta r$, and after spatial Bernstein the analogous lower bound is $c\delta a^2$ by scaling of $P_l[f(a\,\cdot)]$ and the smallness of the projected error. This excludes an extra frequency gain here. Independently, an annular homogeneous flat gradient on a half of length $\delta r$ has the same small integrated kernels despite zero source. The homogeneous time tails at faces cannot be discarded by invoking the curl.

## Recovery at slope size

Fix $t\in S$, $r\le h$, $W_t=K\cap[t-r,t+r]$. Fubini and Cauchy–Schwarz give
$$
 \int_S\delta_r(t)^2\,dt\le 6r x_K,\qquad
 r^{-1}\int_{W_t}b_r(t,s)\,ds\lesssim \delta_r(t).
$$
Here $W_t$ may cross the half boundary. The available scalar columns $w$ are defined throughout $K$.

Using the two frame derivatives from [I] (4.4) with negated trace gives exactly $\mathcal S'$ at §4 lines 333–339. By [I] Proposition 7, time differences of each $w$ increment, its high pass and the scaled spatial derivative of its low pass cost $C\min(1,r\mu_i)b_i(K)$ each. For the projected source apply the spatial bracket to the **density included** increment with $\rho_*=\varrho$ below $l$ and use the undifferentiated bound above. These give (4.14), including $l<4$ where the minimum is at least $1/8$.

The uncorrected kernel error at $x'$ is $O(r^{-4}b_r(t,t+z^0))$ relative to freezing there. Its signed integral costs $O(\delta_r(t))$ and the denominator is bounded below. Moving the parameters from $x'$ to $x$ adds $O(B(t)|x-x'|^{1/2})$ in the scaled profile. This proves (4.15). Both kernels have zero mean, so apply their difference on $w^0$ to $w^0(x'+z')-w^0(x')$, of norm $O(r\|\partial_xw^0\|_2)$. The frozen convolution on $w^0$ vanishes after the outer $P_l$ with the parameters held fixed. This gives (4.16) in spatial energy.

For the second application of (4.8), $\partial_\delta C^\delta$ involves only $\partial_\delta(\varrho e_c^\delta)=\varrho\operatorname{div}_{\mathbf g}e_c$. The exact equation has the terms $\varrho\mathcal S'+(\partial_\delta C^\delta)Z-C^k\partial_k w^0$ since $w^0$ is held fixed. The last term loses its constant part under $P_l$. Use the enlarged annulus group on the first two projected products and the group times $P_l$ on the others. For $|\tau|\le r$ the scaled symbols and their derivatives are uniformly bounded on this annulus. Both endpoint corrections and the integrated divergence and low-pass source cost in $L^2_x$ at most
$$
 C D_l\left(b_r(t,t)+b_r(t,t+\tau)+r^{-1}\int_{W_t} b_r(t,s)\,ds\right).
$$
The remaining source costs $C D_l x_{W_t}$. Averaging in $\tau$ gives $O(D_l\delta_r(t))$ since $x_K\le1$. No small optical budget from [I] (11.1) has entered.

At the flat parameters the spatial transform of $g_1$ is at least $|\eta|^2\cos(3/4)$ on $1/4\le|\eta|\le3$ by evenness and the support. Each eigenvalue of the time average of the unitary group has real part at least $\cos(3/16)$ for either inward sign, including the stationary modes. Thus the inverse exists with uniform parameter derivatives near flatness on this compact annulus. Compose it before taking a spatial supremum. Moving $e^T$ past $P_l$ and the inverse costs $O(\sqrt r B D_l)$, as does extracting $A'$ on $Z(t)$. On $w^0$, the product of the two low passes has frequency at most $a/4$. The complement of the coefficient costs $CrD_l$ by [I] Lemma 11 and $\min(1,z^2)\le z\min(1,z)$. Integrating by parts on $\mathsf F\partial_x(q-q(t,x))$ in the low convolution gives
$$
 \|w^0\|_\infty\lesssim r^{-1/2}B(t)(1+\|\partial_x\mathsf F\|_3).
$$
The half moments of the differentiated kernel in $L^1$ and the original kernel in $L^{3/2}$ both scale as $r^{-1/2}$. The last derivative norm is bounded by [I] (5.6) and spatial Sobolev embedding. This verifies (4.17) with the displayed matrix order.

Contracting the second index of $\partial q_l$ by $\mathcal J$ recovers $q_l$ by closedness, including its time entry. The kernel of $\sqrt a\,\mathcal J$ has $L^1,L^2$ norms $O(a^{-1/2}),O(a)$. Thus the squared error in (4.11) costs $Ca^2D_l^2\int_S\delta_r^2\lesssim aD_l^2 x_K$. All profiles used in this unsigned calculation are fixed.

### Preservation of the two lines and localization

On the frozen root $\zeta$,
$$
 (M^\delta\zeta_\delta)e^T\zeta
 =\varrho\big(-H(\zeta,\zeta),
   \zeta(e_0)\zeta(e_i)-\zeta(e_i)\zeta(e_0)\big)=0.
$$
Hence $\mathcal A$ acts by a scalar on $e^T\zeta$ for each root, as does $\mathcal R$. The right multiplication by $e^{-1}$ in $\mathcal D$ only mixes columns. On the closed rows the two lines span and $p_\gamma$ commutes with $\mathcal D$, with the bump inserted once. On general columns the commutator factors through $Q^\perp$ on the annulus, so its squared spacetime energy on $P_lG_l$ is at most $C m^C r D_l^2$ by (4.10) and (2.7). The same budget covers (4.17), both directions of (4.9), composing through $P_l$ and the use of (4.4) on $G_l$ over the whole half.

This proves the asserted $E_\gamma$ bound at lines 511–516. Passing the first-index symbol through $\sqrt a\,\mathcal J$ costs $C m^C a\sqrt r\, B(t)D_l$ by its spatial $L^2$ half moment and the symbol's parameter derivative majorant. Together with $Ca\|E_\gamma(t)\|_2$ the squared time cost is $O(m^C aD_l^2)$. These bounds preceded any cube restriction. The kernel tail at distance $R$ costs $C_N a(aR)^{-N}$ in $L^2$. Its squared cost on the energy supremum is allowed already for $N=2$, since $aR\gtrsim\nu m^{-89}$, $a\lesssim\nu^2m^{70}$ and $|S|\le1$. The near part costs $Ca^{-1/2}$ in spatial mass and reaches only $B_{51}$ from $B_{50}$. The three errors above supply a cube-independent $z_{I,C}$, integrated once using disjoint interiors.

Finally the difference of the starred and output symbols on $B_{50}$ has kernel mass $O(m^C ER^{1/6})$ by (2.8) with the fixed parameter derivative majorant. Take $z^*_{I,C}=C m^C ER^{1/6}\sqrt a\,d_l(t)$ there. This gives the second bound of (4.13) by $a d_l^2\le B^2$. The exact starred sum on $q_l$ follows from spatial closedness and the common freezing point. No projection was interchanged with a cube cutoff.

## Remaining editorial points

- At §4 lines 53–79 specify a separated covering with a partition obtained by normalizing rescaled bumps. Then $\|\partial^k\chi_\gamma\|_\infty\lesssim_k(a_0\alpha)^{-k}$ is explicit. Bounded overlap alone would allow arbitrary oscillations inside overlaps. The text already invokes rescaled bumps at line 77.
- At §4 lines 165–182 read the separate input derivative integrals with spatial exhaustion as explained after the display. Finite divergence and curl need not control individual component derivatives in global $L^2$. Placing this qualification before the display would eliminate a possible literal reading as unrestricted Lebesgue integrals.
- The letter $\mathcal P$ denotes the chart flux in §2 and the ambient tangent projection at §4 line 136. The local definition resolves it, though a subscript $y$ on the latter would keep the two uses distinct. The parameter $a_0$ for the cap radius can likewise be distinguished from $a_v$ at $v=0$.

I did not use any later endpoint estimate, the strict Cauchy theorem, or an internal proof note. The downstream current, optical and nonlinear arguments lie outside these verdicts.
