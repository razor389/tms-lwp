# L62-06 · Review of the grid, the two currents and the return estimate

28 December 2026 · Independent mathematical review of §§3, 5, 7

**Verdict.** Supported under the stated inputs. I find no unsupported formula in these sections. In particular (5.7) survives shrinking angular separation, and (7.1) pays the short observation cost even with a common source on all cubes. I checked implications up to the smooth continuation argument in §8.1. The comparison in §8.2 is a further consistency check. The remainder of Theorem 1 is outside this report. I use the integrated statements in §§2, 4, 6 as inputs and check their interfaces. This report does not replace proofs of those inputs or an independent review of their interiors.

## Reviewed text and inputs

Hashes are SHA256 of the raw files. The links give the reviewed locations.

| Section | Full hash |
|---|---|
| [§3, (3.1)–(3.4)](../endpoint/sections/grid.tex) | `0B536DF14BE8F75D448601932D49EB8FE98B8D597E4E9BB23C4B5F5D13C0404B` |
| [§5, (5.1)–(5.8)](../endpoint/sections/currents.tex) | `AF6957AACB21777F690BA0DA5366773CEB40107813AFC177DDA84907314074FE` |
| [§7, (7.1)–(7.2)](../endpoint/sections/observation.tex) | `1032D1E4A57DFC4FB8F6F8500FBA739418042E5CFB1B90DD01BEFA91D253174A` |

| Input or context | Locator | SHA256 prefix |
|---|---|---|
| [Endpoint](../endpoint/main.tex) | abstract, input order | `B018873F35A7` |
| [Introduction](../endpoint/sections/introduction.tex) | Theorem 1, §1.1 | `59F618C7924E` |
| [Inputs](../endpoint/sections/inputs.tex) | (2.1)–(2.8), Proposition 2 | `0CCCDFEEE2F2` |
| [Projections](../endpoint/sections/projections.tex) | Lemmas 4–5, (4.1)–(4.5), (4.9)–(4.13) | `74CF2294697C` |
| [Optics](../endpoint/sections/optics.tex) | Proposition 7, (6.1)–(6.3), §§6.3–6.5 | `A51524C4FC83` |
| [Evolution](../endpoint/sections/evolution.tex) | §§8.1–8.2, (8.1)–(8.3) | `75127DA60933` |
| [Companion I, edition 18](../publication/main.tex) | 27 December, input order | `49AAF1492E3A` |
| [I, geometry](../publication/sections/geometry.tex) | (2.2)–(2.14), Proposition 2 | `13622645D624` |
| [I, energy](../publication/sections/energy.tex) | Lemma 4, (3.1)–(3.5) | `64824FCC7B06` |
| [I, sources](../publication/sections/sources.tex) | (4.6), (4.11), (4.14) | `F56409F9D2C0` |
| [I, propagation](../publication/sections/propagation.tex) | Proposition 13, Lemmas 14–16, (6.1)–(6.3), (6.10)–(6.19) | `45392886B548` |
| [I, rays](../publication/sections/rays.tex) | (7.1), (7.4)–(7.6) | `36363F623BD7` |
| [I, operators](../publication/sections/operators.tex) | (8.1) | `DFD0B9C1B80E` |
| [I, waves](../publication/sections/waves.tex) | Proposition 22, (9.1)–(9.2) | `5A7BA2934920` |
| [I, dispersion](../publication/sections/dispersion.tex) | (10.1), (10.6)–(10.7) | `6EC186B24448` |
| [I, transfer](../publication/sections/transfer.tex) | Proposition 26, (11.1)–(11.2), §§11.1–11.3 | `81FD964BEF0F` |
| [I, counting](../publication/sections/counting.tex) | (12.3)–(12.4), Lemma 31, (12.8)–(12.10) | `E258BF827390` |
| [I, smooth](../publication/sections/smooth.tex) | Proposition 33, Lemmas 34–35 | `98B7E6FD008C` |
| [I, comparison](../publication/sections/comparison.tex) | Lemmas 37–38, (14.2)–(14.13) | `19407752ACB0` |

## Hypotheses and order of proof

The graph is exact and smooth in the fixed slice-preserving chart (2.1), $|p|\le A_1$, $Q_p\ge q_1$, $Q(P)\ge Q_p/2$, $q\in C(J,H^\infty)$, $0<|J|\le1$, $E\le\varepsilon$ at slope order $5/3$, $x_J\le1$. All constants below allow the plane bounds and fixed profiles. Take arbitrary closed $K\subset J$ of length $h>0$, either closed half $S$ and smooth complex one-form $W$ through its faces, $A_0=\mathcal E_S(W)<\infty$. No estimates on higher norms enter the constants. Write $m=1+j$, $\lambda=2^j=\nu^3$. Polynomial costs in $m$ always have fixed exponents.

* **Proposition 2, input supported.** Companion I (2.10) includes equality. With $\gamma=2/3$ the weight gaps for exponent $1/4$ are $1/12,5/12$. I (6.3) gives (2.6) on $J$ from either face. Restrict the individual suprema before convolution by the two summable geometric tails of exponents $1/3,2/3$. Hence $\sum c_l(K)^2\lesssim e_{\rm in}^2$. For $a=\mu_l$, the length variable of I §6 equals $1/a$. If $ah\ge1$, extend $S$ towards the other half by $1/(8a)$ inside $K$. With that enlargement on the input, I (6.17) controls the averaged columns on $S$ by $D_l(K)$ and their sources by $x_KD_l(K)$, with the density correction and both time orientations. I (2.13) controls the full frame derivative. These uses precede all observation estimates.
* **Lemmas 4–5, interfaces supported.** The moving fields use all of $S$. This is essential for summing sources once. For $l\in\mathcal B$ the large-$j$ regime gives $aR\gtrsim\nu m^{-89}$ and $ah\ge1$. The signed test uses $p_\gamma^*$ frozen separately for every $I,C$ whereas $V_\gamma$ is common. Spatial closedness of $q_l$ gives the exact two-sign identity by (4.2). For general $W$ the lost transverse component requires (4.10) and (4.5). Only the outer $P_j$ permits Bernstein there. No temporal curl trace is needed. The unsigned (4.11) is independent of this grid.
* **Logical order.** Proposition 3 is announced in §3. Only (3.2)–(3.4) enter Proposition 6. Proposition 7 uses the witness definition and Lemma 4. These two propositions and (4.5) give (3.1) in §7.1. Proposition 8 then uses (4.11), (2.7) and (3.1). There is no use of improved mass to deduce (3.1).

## §3 · Short transfer and costs

**(3.2) supported.** For observed frequency $a\ge2$ and dyadic cutoff $1\le L\le a$, on a piece $P$ put
$$
 U=L^2|P|/a,\qquad \mathcal V=aL^{-2}\int_P\Lambda_k^2,\qquad D^2=U\mathcal V.
$$
Subdivide by increments $\eta'\le\min(1,\eta)$ of $U+\mathcal V+x_P$, with $\eta$ from I (11.1). Then $L(1+L|P|)/a\le2$, $D\le\eta'$, and $E$ can be fixed below the threshold. The launch time in I (7.5) exists by averaging on each piece, even at $L=1,a$. In I (11.2) use the first line with output symbol $\chi(\xi/a)-\chi(2\xi/a)$, observation set and data interval both $P$, $p_t=2$. It allows arbitrary input frequencies and both sources. I (10.6) gives the squared factor $a^2\log(1+a|P|)$.

I §11.3 takes the supremum over all inputs, subintervals and observation sets at fixed output. Bernstein makes it finite before absorption. The average keeps the two connection errors, the conservative $R^0$ at both ends and the spatial divergence in (11.9). The sharp launch band acts on the flat average with multiplier bounded by $\min(|\xi/a|^2,|\xi/a|^{-2})$ up to a constant. Transverse inversion uses the spatial curls integrated over a window of size $1/a$. The wave uses both signs. The remainder in (11.17) includes all complementary output, with band-independent source coefficient. Thus in (11.18) one can first fix the source subdivision count, then the band, then smallness. None depends on the new angular aperture. At the longer cutoff the estimate allows $\mathcal V\gg1$. The proof applies the transfer only on pieces satisfying (11.1) at the chosen cutoff.

Summing squared norms uses $\mathcal E_P\le\mathcal E_D$ on the original interval $D$. The geometric sum $\sum_i\min(\mu_i,L)^2/\mu_i=3L-1$ gives the bound for $\Lambda_k^2$. Balancing yields $L^3\simeq a^2x_D/|D|$ with end costs $O(|D|/a)$ when clipped below and $O(x_D)$ above. Both are bounded, including $x_D=0$. The count in (3.2) follows.

**Small $h$, (3.3)–(3.4) supported.** The last piece costs $\log(1+\lambda h)/\nu\lesssim h^{1/3}$ after normalization. With $u=x_K/h^{1/3}$ the other cost divided by $h^{1/3}+x_K$ is bounded by $Cm h^{2/9}u^{2/3}/(1+u)$. For $h\ge m^{-9/2}$ and large $j$, $h/R\ge\nu m^{-11/2}$ justifies the equal grid. For heavy intervals $\sum d^{1/3}x_I^{2/3}\le(x_K/m^3)^{1/3}x_K^{2/3}$. The logarithm costs $O(m)$, so their normalized cost in units $\lambda^2 A_0^2$ is $O(\nu x_K)$. Otherwise $\nu d^{1/3}x_I^{2/3}\le m^3$, improved by $(a/\lambda)^{1/3}$ at the lower frequencies. The coarse budgets follow from $d M X_0\lesssim m^{-5}$ and $(\lambda/M)X_0\lesssim m^{14}$.

## §5 · Proposition 6

**Local energy and witness floor (5.3)–(5.5) supported.** For a real column metric compatibility gives
$$
 \mathbf D^\beta\mathbb S_{\beta\delta}
 =(\mathbf D^\beta V_\beta)V_\delta+V^\beta(dV)_{\beta\delta}.
$$
Contract with $-2e_0$, differentiate $e_0$ as well and multiply by $\varrho$. This gives the printed $F_V$. The time density times $dx$ is $2\mathbb S(T,e_0)d\mu_g$ since $T^\flat=-n\,dt$ and $\varrho\,dx=n\,d\mu_g$. In the orthonormal frame the spatial current has magnitude bounded by $2|V(e_0)||V(e_{\rm sp})|$ after removing $\varrho$. Hence $d_V\simeq |V|^2$, $|J_V|\le2d_V$ in the chart. Add real and imaginary stresses. Integrating $|F_V|$ costs $C(1+x_S)\mathcal E_S(V)^2$.

For a moving ball the boundary term is $\dot r\,d_V-J_V\cdot\mathbf n$ with Euclidean exterior normal $\mathbf n$. Expansion at speed two gives the persistent lower bound. Shrinking gives the upper bound by Gronwall on the square root, with exponent $Cx_I$. Time reversal changes $(J_V,F_V)$ to $(-J_V,-F_V)$. Sum the loss and $H_V^2$ by overlap and $\ell^2_C L^1_t\le L^1_t\ell^2_C$ in norm, then disjoint interiors. Summing all initial energies would cost the interval count.

Localize before applying (3.2). Both $H(d\chi_C,V)$ and $d\chi_C\wedge V$ cost $O(d/R)$ times the local energy norm. For the exterior convolution apply Cauchy–Schwarz with the absolute kernel. At a fixed input point, centers in the shell of lattice radius $n$ number $O((1+n)^2)$. The gap is at least $3R$ and grows proportionally to $nR$ for large $n$. Taking $N+4$ powers of decay bounds the sum of kernel suprema by $C_Na^3(aR)^{-N}$. This proves (5.4) uniformly for infinitely many cubes.

After squaring (4.12), the $z^*$ error is $O(m^C\nu^{-4/3})$ per nonheavy interval, negligible against $m^{-1000}/\nu$. The other errors, including $a(L_V-L_V^s+H_V^2)$ and $a^{-1}\mathcal R_{I,C}$ up to polynomial factors, cost $m^CaD_l^2$ summed over time with cube supremum. The exterior part uses $\sum d\le1$ and $aR\gtrsim\nu m^{-89}$. Thus the sum over the polynomial list is $\lesssim m^C\nu^{-2/3}\sum c_l(K)^2$. Dividing by half the threshold discards $\lesssim m^C\nu^{1/3}$ intervals independently of $W$. Every surviving witness forces $L^s_{V_\gamma}\gtrsim m^{-C}/(a\nu)$. Interchanging the cube supremum and time integral in the wrong direction would miss bursts in different cubes. The available (4.13) places the supremum inside.

**Shrinking separation and (5.7) supported.** The signed root has $\epsilon H\zeta_\epsilon$ future. Its spatial-to-time covector ratio equals $r_{\omega_\epsilon}$ for either sign. The time denominator has magnitude comparable to $|\xi|$. Lowering $Y_\omega$ gives a null form whose stress current is directed along $Y_\omega$. Subtracting the corresponding multiple with the given $V_0$ gives the stated quadratic difference estimate. At the same event the derivative of $v_\omega-\omega$ is $O(E)$, so its difference is $O(E\theta)$ even for antipodal points by arc-chord comparison. For distinct events the additional error is $O(E m^{-250/6})=o(\alpha)$ on the weight support. An absolute $O(E)$ velocity error on each field would fail this test.

Write $a'$ for either frequency and $B_\omega$ for the enlarged left symbol in §5.3. The symbol equality is
$$
 (p_\gamma U)_{\rm sp}-r_\omega(p_\gamma U)_0
       = B_\omega(p_\gamma U)_0 .
$$
It holds on arbitrary input rows because the output lies on the signed line. Composing with (4.9) costs $m^C(a')^{-1/2}B(t)$ in operator norm. Squaring and integrating uses $x_S\le1$. The replacement of the moving field uses (4.4). Small symbol values alone would not bound the variable operator. With the quadratic partition at length $\ell_1$, freezing costs $m^C\ell_1^{1/6}$ in $\ell^2_Q L^2$ by the common convolution majorant. Commuting the output cutoff to the input costs $m^C/(a'\ell_1)$ using the vector of cutoff differences. Plancherel now gives $Ca_0\alpha$ for the main term, independently of $a_0$ in $C$. Fix $a_0$, then the polynomial exponent of $\ell_1^{-1}$, then large $j$. The graph threshold stays fixed.

For $b(x)=\langle e_*\cdot(x-z)/R'\rangle^{-2}$ the kernel ratio differs from one by $O(s+s^2)$, $s=|x-y|/R'$, by expanding the two squares. The conjugation error $m^C/(a'R')$ is $o(a_0\alpha)$. The compact cutoff commutator after conjugation costs $m^C/(a'\ell_2)$ times the full norm, whose squared integral fits $m^C A_U^2/a'$. All errors admit majorants independent of the other point. This verifies both the order of quantization and the order of norms in (5.7).

**Product and summation (5.8), (5.2) supported.** On the common time axis the joint density is $d_V(x)d_{V'}(z)$, flux $(J_V(x)d_{V'}(z),d_V(x)J_{V'}(z))$ and source $F_Vd_{V'}+d_VF_{V'}$. Differentiating $\iint\Psi d_Vd_{V'}$ puts the plus sign on the $x$ flux and minus on the $z$ flux since $\Psi$ depends on $x-z$. Subtract the source and integrate on all of $S$. Spatial exhaustion is legitimate by the global energy and $L^1$ divergence. The two time faces and sources cost $m^C R A_0^2D_l^2$, as does the taper derivative since $\ell_2^{-1}=m^{250}$. For $Z=\iint w_*d_Vd_{V'}$, applying (5.7) first at fixed $z$ gives an error $Ca_0\alpha Z+Cb_V\sqrt Z\|V'\|_2$ after Cauchy–Schwarz in $z$. Repeat in reverse. Absorb the aperture errors into $c\theta Z$ by a fixed small $a_0$. Young's inequality gives
$$
 \int_S Z\lesssim m^C A_0^2D_l^2
 \left(R/\theta+(\lambda^{-1}+a^{-1})/\theta^2\right)
 \lesssim m^C R A_0^2D_l^2 .
$$
On $B_{72}^2$, $|x-z|\le144R\ll\ell_2$ and $R'=720R$. Bounded overlap on the product and persistence for every time on each $I$ give $\sum_{I,C} L_V^sL_{V'}^s\lesssim m^C A_0^2D_l^2$ after division by $R/2$. Thus separated high observations for each fixed pair use high squared energy $\lesssim m^C(1+\nu a^{-1/3}c_l^2)A_0^2$. This is $O(m^C\nu^{1/3}A_0^2)$, sufficient after the $O(m^4\lambda^2)$ short cost and polynomial label count. No coincidence of maximizing times was assumed.

**Sharpness checks.** In the plane chart $q=0$ even with tilted $p$, the two labels $(+,\xi)$ and $(-,-\xi)$ have equal velocity. Classifying by spatial direction alone would predict a spurious gain. A rank-one null profile on the untilted graph has $Q=1$ and annihilates its parallel null tangent, consistent with retention. This is an algebraic test since the uncut profile lacks finite spatial energy. On the flat graph test the unrestricted product with two unit gradient packets at frequencies $a'$, one per label, separated by $\theta\asymp\alpha$. Take smooth Fourier bumps of radius $\sigma=(a'\theta/R)^{1/2}$ about the corresponding carrier, initially centered at the origin. The group velocity spread is $O(\sigma/a')$. Differentiating the free Fourier solution gives spatial second moment about the central ray $O((\sigma^{-1}+t\sigma/a')^2)$ for each gradient. Up to $cR/\theta$ the width is $o(R)$ since $a'R\theta\to\infty$, and the centers stay within $cR$. Thus $\int Z\gtrsim R/\theta$ on a slab containing that time range. This tests the need for angular loss in a general current bound. The plane itself has no lower graph witness.

## §7 · Observation and bootstrap

**Proposition 7 interface supported.** A witness restricts retained centers to a single $10\alpha$ neighborhood, of bounded multiplicity by packing with fixed $a_0$ including both signs. With zero witnesses the two full signs are formed before launching. The sum in (6.2) covers both lists. The bad sets for the two conditions have measures at most $d/2$ and $d/4$. This gives a single interior time for the localized inputs, whose squared norms sum by overlap. The lower tests use all signed rows in $\mathcal B$. Failure of (5.1) costs at most $m^{-500}/\sqrt{\nu a}$ in the lower norm. Summing $O(m^{80})$ labels with weights $\min(M,a)$ costs $O(m^{-420}\sqrt{M/\nu})$. The off-band square sum has square root $O(m^{-40})$ after normalization. Nearby labels incur the signed null pairing $-\epsilon r_\epsilon r_*|\omega_{\epsilon,*}-\omega_\kappa|^2/2$, including both time rows. Thus the classification in §5 supplies precisely the alternatives used in §6.3. I (10.1) with a uniform constant cannot be assumed here. The longer-time dispersion and local source bounds are those of endpoint (6.1).

**Proposition 3, conclusion supported.** Use (3.2) on $W$ itself for removed intervals. On the rest use (4.5) once on $S$, giving error $m^C\lambda^2 A_0^2$ in squared observation before taking any cube sum. Apply (5.2) with polynomial Cauchy loss for the separated terms. The retained principal waves cost $C\lambda^2m A_0^2$ per interval with bounded multiplicity. For $Z=V_\kappa-d\psi$ the divergence source subtracts $\square_{\mathbf g}\psi$, the curl is unchanged. The two time orders shrink $B_{12}$ to $B_{10}$ and use only $B_{12}\subset B_{20}$ for forcing. The stationary cutoff to $B_9$ costs both sources with $d/R\le1$. For each common field, including either full sign, the squared local source norms sum first by overlap and Minkowski, then by disjoint time interiors. Thus only the launch mismatch and wave forcing in (7.1) pay the count $h/R$.

Use (3.2) on the localized residual without restricting its input band. The squared cost multiplier is $C\lambda^2m^4$. Outside $B_7$, the common fields use the preceding lattice estimate. The distinct waves use the squared exterior kernel norm $O_N(\lambda^3(\lambda R)^{-N})$ against the summed energies in (6.1). No infinite cube factor appears. Since $m^4m^{-5}=m^{-1}$ and $h/R\ge\nu m^{-11/2}$, retained terms together cost at most $C\lambda^2\nu h A_0^2$. Adding heavy, removed, return and separated terms costs at most $C\lambda^2(\nu x_K+m^C\nu^{1/3})A_0^2$. The latter polynomial term fits $\nu h^{1/3}$ uniformly. This pays exactly one logarithm per longer launch.

**Proposition 8 and §8.1 supported.** Apply (4.11) on both halves to $G_j$ when $\lambda h\ge1$, $j\ge1$. The power is $\lambda^{-1}\lambda^2\nu D_j^2=c_j^2$. For $\lambda h\le1$ including $j=0$, Bernstein gives $\lambda^2 hD_j^2=(\lambda h)^{2/3}h^{1/3}c_j^2$. Summing uses the separate suprema in Proposition 2. Fixing $C\varepsilon^2\le1/2$ absorbs $x_K$. For intervals crossing zero after construction split at zero and use $c_j(K_\pm)\le c_j(J_\pm)$ on the two unit halves $J_\pm$. No interval longer than one needs a fresh application of the bootstrap.

I Lemma 35 constructs a smooth exact solution on a data-dependent interval. On either prefix from zero the small $H^{5/3}$ bound gives $\|q\|_\infty\le\eta/4$ and $Q\ge3Q_p/4$. For $e_{\rm in}\le c_G$, (8.1) strictly improves $E,x_J$ to $\varepsilon/2,1/4$. Smoothness gives continuity including zero length. I Proposition 33 at $d=3,5$ and the low norm give the uniform-in-time smooth data bounds for restart. I Lemma 35 extends from an interior slice through either putative endpoint. No strict-index theorem is invoked at equality. For §8.2 the temporary I (12.3) now holds. I Lemmas 37–38 include $r=5/3$, with the $1/28$ shift yielding decay $2^{-(\max-\min)/12}$ and the constant height removed before the normal conversion. A fixed smooth segment has bounded $H^5$, so the quadratic increment error in $M$ subdivisions sums to $O_{\rm pair}(M^{-1})$ before passing to the uniform comparison.

## Editorial observations

No mathematical repair requested. In (3.3) the threshold $X_0$ shares notation with the ball contribution $X_0(q,K)$. A distinct symbol would help. In §5.3 the unit direction $e_*$ also resembles the frozen frame of §6.3. Naming it separately would make the sign calculation easier to follow. The abstract could describe the logarithm as a loss in summing the available per-interval upper bounds. No general impossibility theorem for other sums is needed here.
