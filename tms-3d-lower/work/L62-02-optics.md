# L62-02 · Comparison waves at the endpoint

28 December 2026 · [G-16](M0.G-16-audit.md), task 2 · Derivation and input audit for a fresh referee

**Object.** [Section 6 of the companion](../endpoint/sections/optics.tex), Proposition op:comparison through op:square. Raw SHA-256 **A51524C4FC83BF1A7125743AB658402B7B3353599406F079071F4A0D12651FA0**. The locators below for I refer to the 27 December 2026 [unified paper](../publication/main.tex). I checked the printed numbers against [edition 18](../review/2026-12-27-publication-18.html). The older optical modules are parallel calculations, independent of the statement imported from I. No external paper estimate is used in this section.

## 1. Precise implication

I obtain op:square assuming the following inputs. On the smooth exact graph of eq:chartpde and eq:bootstrap use the original slices in $(t,x)=C_p(\tau,z)$, $|p|\le A_1$, $Q_p\ge q_1>0$, $Q\ge Q_p/2$, $E=\sup_J\|q\|_{H^{5/3}}$ sufficiently small, $x_J\le1$, $0<|J|\le1$. Use positive norms in $dt,dx$. Keep both moduli in eq:modulus and a smooth complex one-form $W$ of finite $\mathcal E_S(W)=A_0$ on the entire chosen half of $K$. The time variable is unchanged apart from the constant plane rescaling. The frame $e$ used for labels may differ from the frame of $T=-nHdt$.

* Use the grid eq:grid for $h=|K|\ge m^{-9/2}$ and sufficiently large $j$. The proposition concerns one $I\subset S$, $R/2\le d\le R$, $x_I\le X_0$.
* Use the integrated $L^2_{t,x}$ square in pr:bounds, including the two sums by sign, the bounded values and polynomial smooth norms of $p_\kappa$, and its range on all inputs. On spatially closed $q_l$ the starred $\Pi_\gamma^*$ sum to the identity for $l\in\mathcal B$. No instantaneous small error is assumed at a prescribed face. No angular inversion on a spatially transverse input is required.
* For each cube use exactly the sign and direction test of G-05 (3), eq:witness of the companion. A failure gives $\|\Pi_\gamma^*q_l\|_{L^2_I L^\infty(B_{50})}\le m^{-500}(\nu\mu_l)^{-1/2}$. At a witnessed cube retain centers within $10\alpha$ of all witnesses. With no witnesses use both full signs. Section 6 uses this definition only. The estimate discarding other labels and the derivation of pr:bounds are separate obligations.

The result on each $I$ matches the retained signed fields in $B_{12}$ at one common $s\in I^\circ$. The sum of squares over the retained pairs costs $O(A_0^2)$ for both input norms and the wave energies, $O(\lambda^2m A_0^2)$ for observation, $O(m^{-5}A_0^2)$ for the local forcing and $O(m^C\nu^{-1/3}A_0^2)$ for the trace mismatch. The optical family is global in space at each sign. Neither a spatial cutoff of the scalar wave nor a new family on a subinterval is used.

## 2. Rechecking the inputs from I

**Graph cutoff and time slot.** I uses $5/3\le r=1+\gamma\le7/4$ in eq:smooth-class. Its §7.1 Lemma 18, (7.2), is available at equality. To check the least routine term write $\partial_t q=A^i(q)\partial_i q$. After a second derivative the divergence part is $\partial_i(A^i A^j\partial_j q)$ and the rest is $dA^i[\partial_tq]\partial_iq-dA^i[\partial_iq]\partial_tq$. The projected divergence costs $M\Lambda$. Indeed above $M$ moving the inner derivative to the kernel costs $M d_l$, and moving it to the coefficient costs $CM\|\partial_xq\|_3d_l$ by the $L^{3/2}$ kernel. The remaining products have bounded coefficients and two spatial derivatives of slopes after substitution. Order their frequencies $a\le b$. Both low cost $\Lambda^2$. Above $M$ let $L=M^{3/2}E^{-3}$ when $E>0$. For $a\le L$ the lower derivatives sum to at most $C\min(b,L)\Lambda/M$ and the other derivative has $L^2$ norm $\lesssim b^{-2/3}E$. The $L^2$ kernel gives $CM^{1/2}\Lambda E L^{1/3}=CM\Lambda$ after geometric summation in $b>M$. Both above $L$ cost $CM^3 E^2L^{-4/3}=CM E^6$ by the supremum kernel. Thus $\|\partial_t^3 A\|_\infty\lesssim M(\Lambda+E^6)$ even with a time tilt. This check of I §4.1 needs no vanishing of the high return.

**Ray and jets.** The common anchor discards at most $3d/4$ by the two averages. With the notation of op:budget the strict ray hypothesis (7.4) is $D\ll1$. The fixed-time scale condition (8.1) is $M\mathcal P_M\lesssim\lambda$. They follow from
$$
 D^2\lesssim(\nu^2m^{-10})(m/\nu)(m^4/\nu)=m^{-5},
 \qquad \frac{M\mathcal P_M}{\lambda}\lesssim
 \nu^{-1}m^{-10}+m^{-19}.
$$
The Hamiltonian $n_v|\xi|_{g_v^{-1}}-\beta_v\cdot\xi$ keeps the momentum in a fixed annulus because $\int_I\Lambda\le D$. The future affine tangent is $V=L'_v$, with $V/V^0=n_v(T_v+N_v)$. Coarea is $dV_{\mathbf g_v}=n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}}$. All wave integrals here use $d\xi,dx,dt$, so there is no flux density replacement. The covector commutator gives the negative $\mathbf R_v(\cdot,V,\cdot,V)$ in (7.14), whose trace includes both terms for the possibly nonminimal coarse graph. The initial time entries of $S_v$ follow from $S_v(V,\cdot)=0$. With $\int\Lambda^2=M\mathcal J$, the ray inequality is $|S_v|\le C K_0+C\int(\Lambda|S_v|+|S_v|^2)$. The bound $2C K_0$ improves to $3C K_0/2$ for small $D$ by (7.6), with the flat case separate. Integrating $\partial_x\mathsf w=O(R_1)$ improves the ray Jacobian distance from $1/2$ to $1/4$. Its global inverse is obtained by contraction on all of space.

For commuted (7.15), (7.17), pure spatial derivatives at scale $M^{-1}$ of a velocity coefficient cost $O(R_1/M)$ by lowering one derivative. A derivative containing a scaled label costs $O(1/\mathcal P_M)$ by $\mathcal Z=J_X^{-1}$ and the Hamiltonian time root. Restoring a spatial derivative in the commutator leaves $O(R_1+M/\mathcal P_M)$ with integral $O(D+1)$. At each order first propagate $S_v$, then recover the differentiated velocity, then propagate $\mathcal Z-I_3$. The last source costs $O(R_1+D M/\mathcal P_M)$ at lower orders. Thus Gronwall requires no additional smallness depending on the order. In $dc=S_v(\cdot,U_v)+a_v^2\partial^2 A(\cdot,V)$ the free label derivative costs $\mathcal P_M K_0+\Lambda$, with no $\mathcal P_M$ on the second term. A further coordinate derivative leaves only $a_v^2 V^0\partial_t^3 A$ outside $O(MR_1)$ in the $00$ slot. The calculation uses $\partial_t S_v=O(MK_0+R_1^2)$ and holds after the nine derivatives of op:fixed, by $M\mathcal P_M/\lambda\lesssim1$.

**Fixed-time operator.** The first assertion of (8.6), Proposition 21, is the one used. Here is my check of the argument that permits the large correction. At fixed time write $\Phi=\Psi+h'C$ with $C=\epsilon\rho c$, $\tau_h=(2\pi)^{-3/2}\int(M+|\xi|)|\widehat{h'}|$. Fourier Cauchy gives $\tau_h\lesssim E(\int_M^\infty r^{-4/3}\,dr)^{1/2}\lesssim G$. For the difference at $x,y$ put $z=Mh'(x)/\tau_h,w=Mh'(y)/\tau_h$ (zero when the denominator vanishes). In (8.8) the increment in the chord frequency is
$$
 p_c=\langle\partial_x\Psi-\xi\rangle+
          \tau_h w M^{-1}\langle\partial_x C\rangle+a C(x,\xi).
$$
Hold $a$ independent until inserting $a=\langle\partial_x h'\rangle$. Its Fourier expansion in two endpoint modulations costs $\tau_h$ in operator norm. At fixed $a$ the frequency Jacobian increment is $O(D+\tau_h+|a|)$, including the scaled spatial derivatives, by (8.7). For $\Xi=\xi+\theta p_c$ the derivative in $\theta$ of $e^{\mathrm i(x-y)\cdot\Xi}\det\partial_\xi\Xi$ is the frequency divergence with vector $\operatorname{adj}(\partial_\xi\Xi)p_c$ times the exponential. This follows by the alternating column formula and equality of mixed derivatives. Each determinant in the identity is affine in $a$, since every column increment is parallel to $a$.

On a cube of side $M^{-1}$ let $H_*$ be the supremum of the squared column norm with weight $\sqrt{W_\lambda}$, $W_\lambda=(1+|\xi|^2/\lambda^2)^{-2}$. It is finite by Hilbert--Schmidt before absorption. The divergence identity against $W_\lambda$ is justified by the vanishing end terms $O(L^3W_\lambda(L))$. After dividing out $W_\lambda$ the two return amplitudes have constant terms $O(D+\tau_h)$ and linear coefficients $O(1)$ through five derivatives in the two boxes of dimension four. In the box Fourier expansion one bounds the weighted coefficient square sum at each fixed $\xi$, with weight $\langle n,n'\rangle^{10}$. Cauchy there gives the two summable weights $\langle n\rangle^{-5},\langle n'\rangle^{-5}$ on the two adjoint norms after integrating in frequency. This yields $H_*\le1+C(D+\tau_h)H_*$, uniformly in the interpolation. For cubes with indices separated by $L\gg1$ keep both heights independent throughout the phase. Its derivative $M\partial_{\xi,e}$ along the center difference divided by $L$ is $1+O(D+(1+\tau_h)/L)$ on enlarged boxes. Four integrations by parts before substitution leave $O(L^{-4})$ times the nine derivative norm through five box derivatives. The box estimate then gives a pair bound summable in dimension three. Exhausting finite unions after the adjoint product gives op:fixed, including the ball. This checks §§8.2–8.4 without using a small $\lambda h'$ or (10.1).

## 3. New estimates and attempts to break them

The estimate (10.1) of I cannot be inferred on $I$. Keeping just the undisplaced endpoint label in (10.4) permits a discarded angular area of order $\mathcal J/(M\tau)$ near the cone, too expensive by $m^{14}$ at the smallest strip. In op:move the derivative of the vertical coefficient in the homogeneous label is exactly $\mathcal Z B_v$. It has ray derivative of size $R_1$ and spatial derivative of size $MD+R_1$. For $Q_0=X_{t'}-y$ the displaced vector is $Q_c=Q_0+\Delta h' B_{v,-}$. Before replacing $Q_0$ the error obeys
$$
 |\Delta Z_c-Q_c|\lesssim
 D|Q_c|+G(D+G)|Q_0|+G\tau(e'+K_0/M).
$$
Substitute $|Q_0|\le |Q_c|+C S_0e'$. The moved pole has $C^1$ error $O((D+E)S_0)$, and the remaining area at $\tau/2\le |x-y|<2\tau$ is $O(G^2\mathcal J/(M\tau))$. The factor $G^2\mathcal V=O(E^2\nu^{-2/3}m^{52/3})$ suffices. The meridian derivative is taken with the two events fixed. Clipping uses monotonicity only on the strip. At equal times only the far region or coincidence remains. Two radial integrations use the normalized gradient $i\epsilon z\,d\widetilde u$ times the fixed profile. The two signs give separate adjoint products. On the plane, at times symmetric about launch with $x=y$, opposite signs give identical phases, so combining them inside the kernel could invalidate decay.

A second failed line is $|V-V_*|\lesssim D+\alpha$ as a route to $\alpha$ accuracy. Integrating $\dot V=-U_v\dot v(V)$ by parts against $v-q_*$ replaces $D$ by $O(\delta_0(1+D))$. The lower cap calculation uses $M(1-\mathsf S_k)$ on the slope and the completed frozen Hessian on $\mathsf S_k q$. When completing its time entry, the high derivative in the coefficient costs $M^{3/2} E M^{-2/3}\Lambda/M=G\Lambda$. On either lower root the contraction of the covector with the normalized future $V_*$ is $-\epsilon r_\epsilon r_*|\omega_{\epsilon,*}-\omega_\kappa|^2/2$. Four rescaled derivatives preserve the gains $\alpha^2,\alpha^4$. The distant rows are already projected, so the spatial tail gains arbitrary powers of $(\mu_lR)^{-1}$. For full signs every test fails. No cap loss multiplies the final wave energy in that case.

Projecting the coarse ambient tangent onto the exact graph gives $H_q(du+c\,dh')=V-(Vh')U_q$. Its squared length is $-a_q^2(Vh')^2$. Add $h'dc$ and use $dc(V)=a_v^2\partial^2 A(V,V)$ before taking norms. The trace of $c\partial^2 F$ vanishes only on the exact graph. These identities yield op:defects. The operator applies once to each smooth product. All rough coefficients and frozen contractions are output multipliers. Spatial cutoffs are inserted after differentiation. With $\|Z\|_{L^2_I}\lesssim m^{-40}\sqrt{MX_0}$, the integrated principal contribution is $O((\lambda/M)X_0(m^{-40}+G))=O(m^{-26})$. The second row costs $O(D+\mathcal J+E^6D/M)$ after time integration. For $q=0$ both defects vanish. For parallel profiles in $z=x\cdot\omega-t$, let $L_0=m_{\rm flat}^{-1}dz$. Algebraically $V=L_0/(1+A'\ell(L_0))$ and $c=\ell(L_0)/(1+A'\ell(L_0))$. The corrected phase is a function of $z$ plus the anchor constant. The exact inverse also makes $dz$ null, so both defects vanish on this local test even when $c$ is nonzero.

## 4. Launch, residual and restart audit

A single $s$ gives the input square sum by spatial overlap. For each signed symbol $p_\kappa^*$ the row factor is $-i\lambda\zeta_{\epsilon,*}^T p_\kappa^*/|\zeta_{\epsilon,*}|_{\rm Eucl}^2$, bounded in value on its fixed annulus. It acts on the adjoint at the corrected phase after the fixed-time estimate. This uses the exact range on all inputs. One sign alone could not match two independent Cauchy rows. The launch formula for $V$ is algebraic, including the shift. Its Hessian constraint recovers $dc$ even in the time slot at cost $O(\Lambda(s))$ through ten unscaled label derivatives. Interpolation of the difference of the endpoint corrections costs $G\lambda|x-y|$ through the same derivatives. Seven integrations by parts leave six integrable powers after this loss. The amplitude replacement costs $m^C\delta_0$. Hence the mismatch by Schur and overlap costs $m^C(\delta_0^2+R^{1/3}+(\lambda R)^{-1})A_0^2$ in square. No single-cube cutoff is taken through the phase derivative.

For the downstream use in §7 propagate from $s$ in both orders on balls shrinking at speed two. The radius stays at least $10R$. The source is $\mathcal L V_\kappa-(\square_{\mathbf g}\psi,0)$ with every curl. Cutting the residual only afterwards between $B_7$ and $B_9$ costs $O(d/R)$ times its local energy. The fixed high list charges $\lesssim m^C A_0^2$ once for squared localized sources over all $I,C$, by Minkowski in time and disjoint time interiors. The forcing and initial errors in op:square instead cost once per $I$. The resulting square is bounded by
$$
 C\big((m^{-5}+m^C\nu^{-1/3})h/R+m^C\big)A_0^2.
$$
For the short transfer of I §11 one needs all four smallness conditions in (11.1). The additive subdivision of eq:adaptive supplies these on $O(m^3)$ children. Indeed the product of the first two charges bounds squared deformation, and the second charge alone is the principal budget. Single or repeated bursts have the same count. Internally (9.8)–(9.9) use a direct sum of signs with Gram matrix $2D_0^2+O(E+D)$ on the full band. The transverse estimate (11.15) retains low outputs by quadratic vanishing of the mean and the time integral of spatial curl. In (11.18) choose the source count large, band edges next, smallness last. This fixed choice charges a constant independent of $m$. For the fixed localized residual, children cost at most $C\lambda^2m^4$ in squared observation. Wave observations cost $C\lambda^2m h/R$ times $A_0^2$ directly. The exterior tail per interval costs $m^C\lambda^3 d(\lambda R)^{-20}A_0^2$ by the separated kernel, using squared input mass for waves and summing kernel suprema for each common field. Since $h/R\ge\nu m^{-11/2}$ all these terms fit the stated wave cost. No linear sum of optical errors over restarts is asserted.

**Boundary.** This is a self-check of Section 6 with the explicit inputs in §1. A new referee is needed on the actual joined text. The first external obligations here are the integrated signed projection estimate and the disposal of the separated labels, followed by the local residual argument. This calculation alone gives no construction, uniqueness or continuous dependence. The shared scale diagnostic at $s=8/3$ and four rational jets passed. A read-only KaTeX 0.18.10 pass parsed the 385 formulas of Section 6, including 45 displays. Native layout was not checked. The coordinator owns the project checks.

## Raw input versions

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Assignment](M0.G-16-audit.md) | Task 2 | 66B4CD70D3DC |
| [Observation calculation](M0.G-05-optics.md) | §§1–5, (2), (3), (5)–(7) | 2BF796B1A8E4 |
| [Directional calculation](M0.A-21f-optics.md) | §§1–5 | 0A71011FD08F |
| [Earlier review](M0.G-14h-high.md) | §§1–5, comparison only | 429BF29B40B2 |
| [Local conventions](../notes/notation.md) | Graph and blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Signs, null directions and measure | CC6E497A2751 |
| [I](../publication/main.tex) | Date and section order | 49AAF1492E3A |
| [Graph](../publication/sections/geometry.tex) | Smooth class | 13622645D624 |
| [Time derivative](../publication/sections/sources.tex) | §4.1 | F56409F9D2C0 |
| [Rays](../publication/sections/rays.tex) | §§7.1–7.4, Lemmas 18, 20 and Proposition 19 | 36363F623BD7 |
| [Fixed-time estimate](../publication/sections/operators.tex) | §§8.1–8.4, Proposition 21 | DFD0B9C1B80E |
| [Scalar amplitudes](../publication/sections/waves.tex) | §9.1 Proposition 22, §9.2 Lemma 23 for children | 5A7BA2934920 |
| [Strict dispersion](../publication/sections/dispersion.tex) | (10.1)–(10.8), comparison and children only | 6EC186B24448 |
| [Short transfer](../publication/sections/transfer.tex) | (11.1)–(11.2), (11.13)–(11.18) | 81FD964BEF0F |
| [Offline I](../review/2026-12-27-publication-18.html) | Printed locators | F2B72932F2A1 |
| [Earlier ray module](../tex/rays.tex) | Lemma 1 and pure time term | 652A7846F055 |
| [Earlier operator module](../tex/fixedtime.tex) | §2, chord and separated cubes | D1B68587F49D |
| [Earlier error module](../tex/error.tex) | §3 through eq:err-cost | 8433DCA10741 |
| [Earlier angular module](../tex/dispersion.tex) | §1 through eq:disp-sub and eq:disp-move | DB6E57711D97 |
| [Scale diagnostic](../../tools/scales.py) | Height order 8/3 | 3C2D7010F297 |
| [Jet diagnostic](../../tools/algebra.py) | Four samples, seed 11 | 7D8E1AB302BF |
| [Graph inputs at this check](../endpoint/sections/inputs.tex) | eq:bootstrap and eq:modulus | 0CCCDFEEE2F2 |
| [Grid at this check](../endpoint/sections/grid.tex) | eq:grid, eq:adaptive, eq:children | 0B536DF14BE8 |
| [Projections at this check](../endpoint/sections/projections.tex) | pr:roots, pr:bounds, frozen symbols | 74CF2294697C |
| [Currents at this check](../endpoint/sections/currents.tex) | eq:witness and retention rule only | AF6957AACB21 |
