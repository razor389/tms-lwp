# L59-03 · Construction, comparison and maximal flow

27 December 2026 · Independent audit of the frozen publication-17-final article, §§13–19 and Theorem 1

**Verdict.** I find Propositions 32, 33, 36, 39–41, 43, 44, 47 and Lemmas 34, 35, 37, 38, 42, 45, 46, 48–50 supported under the article inputs specified below. They imply all assertions of Theorem 1 for finite $s>8/3$. No extra regularity of the competing solution or higher norm in the common time enters this deduction. I found no failed implication within this scope. This verdict is conditional on the earlier estimates. In particular I have not established the wave construction and its transfer to the actual graph fields in §§7–12.

The strict inequality is used twice. It permits a common interval for the reference graph and it bounds the weighted portion of its trace in the uniqueness argument. A short smooth launch at order $5/3$ requires a scale-dependent trace norm. It gives no common time for unrestricted initial slopes at that order.

## Sources and scope

Line numbers refer to the TeX files, counted from one. The hashes identify the inputs, including the places where I used only notation or a statement. The only other inputs are elementary analysis, Fourier and Sobolev estimates, and basic differential identities. No literature theorem, previous research calculation or prior verdict is an input.

| Input | Locator | SHA256 prefix |
|---|---|---|
| [main.tex](../review/2026-12-27-publication-17-final/main.tex) | Document order and abstract | 3E142EB18A4E |
| [krs.sty](../../tex/krs.sty) | 1–31, notation and shared numbering | 96D39B73944D |
| [theorem.tex](../review/2026-12-27-publication-17-final/sections/theorem.tex) | 10–99, Theorem 1 | 7BA10FD03844 |
| [introduction.tex](../review/2026-12-27-publication-17-final/sections/introduction.tex) | 72–221, envelope and normalization | 702644CE278D |
| [geometry.tex](../review/2026-12-27-publication-17-final/sections/geometry.tex) | 21–217, 219–233, chart, Jacobi and Proposition 2 | 13622645D624 |
| [traces.tex](../review/2026-12-27-publication-17-final/sections/traces.tex) | 7–19, Lemma 3 | 651A0D6CA847 |
| [energy.tex](../review/2026-12-27-publication-17-final/sections/energy.tex) | 12–138, 162–169, Lemma 4 and Proposition 5 | 64824FCC7B06 |
| [sources.tex](../review/2026-12-27-publication-17-final/sections/sources.tex) | 292–302, 362–384, norms | F56409F9D2C0 |
| [reconstruction.tex](../review/2026-12-27-publication-17-final/sections/reconstruction.tex) | 11–59, block and tensor conventions | 49DC7541BDA3 |
| [propagation.tex](../review/2026-12-27-publication-17-final/sections/propagation.tex) | 12–45, 621–630, Proposition 13 and envelope | 45392886B548 |
| [rays.tex](../review/2026-12-27-publication-17-final/sections/rays.tex) | 158–178, 446–484, phase conventions for normalization check | BCADC91BEE7B |
| [operators.tex](../review/2026-12-27-publication-17-final/sections/operators.tex) | 28–37, 64–76, Fourier normalization | 399F9EAFDD49 |
| [waves.tex](../review/2026-12-27-publication-17-final/sections/waves.tex) | 9–42, data normalization | 5A7BA2934920 |
| [dispersion.tex](../review/2026-12-27-publication-17-final/sections/dispersion.tex) | 17–30, 143–198, observations and signs | 6EC186B24448 |
| [transfer.tex](../review/2026-12-27-publication-17-final/sections/transfer.tex) | 12–53, 635–650, Proposition 26 and ball | 5B2DAD19D718 |
| [counting.tex](../review/2026-12-27-publication-17-final/sections/counting.tex) | 11–68, 108–134, 170–233, 277–331, 359–390, Proposition 29 and Lemmas 30–31 | 740662B9B540 |
| [smooth.tex](../review/2026-12-27-publication-17-final/sections/smooth.tex) | 1–512, §13 | 98B7E6FD008C |
| [comparison.tex](../review/2026-12-27-publication-17-final/sections/comparison.tex) | 1–525, §14 | 19407752ACB0 |
| [completion.tex](../review/2026-12-27-publication-17-final/sections/completion.tex) | 1–369, §15 | 61C5D5860187 |
| [short.tex](../review/2026-12-27-publication-17-final/sections/short.tex) | 1–345, §16 | E49073CD95F2 |
| [cones.tex](../review/2026-12-27-publication-17-final/sections/cones.tex) | 1–416, §17 | 000FA001E00B |
| [assembly.tex](../review/2026-12-27-publication-17-final/sections/assembly.tex) | 1–342, §18 | 93D1647589AA |
| [flow.tex](../review/2026-12-27-publication-17-final/sections/flow.tex) | 1–264, §19 | A80940747C9A |
| [references.tex](../review/2026-12-27-publication-17-final/references.tex) | 1–41, bibliography only | 8A60E3F5EC12 |

The assigned style file is at the link above. From this nested copy of main.tex the relative path in line 3 alone would look in the subproject's tex directory. I read the repository style directly. This is a source audit, with no TeX build or bibliography verification.

### Grants to reconcile with the earlier sections

1. **§2.** The physical variables are $X=(\tau,z)$, $P=d_X\phi$, $Q=1+m^{-1}(P,P)$. At $|p|\le A_1$, $Q_p\ge q_1>0$, use only the slice-preserving chart $C_p$ of lines 38–48. Here $P=p+C_p^Tq$, $q=dF$, $H=\mathbf g^{-1}$, $a_q=Q(P)^{-1/2}$, $\varrho=a_0/a_q$, $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$. Use the uniform coefficient ball, solved system, connection, Gauss, Codazzi, harmonic scalar wave and vertical Jacobi identity at lines 53–152. Proposition 2 supplies a smooth bounded orthonormal frame with bounded inverse, future $e_0$ and **all** $\|\mathbf D e\|_\infty\lesssim B^2$. The smooth class has $q\in C(J,H^\infty)$, $0<|J|\le1$, $E=\sup_J\|q\|_{H^r}\le\varepsilon$, $5/3\le r=1+\gamma\le7/4$. Lemma 3 separately supplies local $C^1$ height representatives, weak $H^r$, strong $H^\sigma$ for $\sigma<r$, and $C^1 L^2$ slope traces, with the physical solved system up to included faces. Only this latter statement is used for a rough competitor.
2. **§3.** Use the stress identity with $\mathfrak L G=(\mathbf D^\alpha G_\alpha,dG)$, the causal bound $|V|\le2D$ for exhaustion, Lemma 4 from a single finite trace with $L^1L^2$ source in either direction, and Proposition 5 at orders zero and one. These estimates on smooth graphs permit arbitrary finite $\mathcal I$.
3. **§§4–6.** Use $b_l=\mu_l\sup\|P_l q\|_2+\sum_{\alpha=0}^3\sup\|P_l\partial_\alpha q\|_2$, $\mathfrak D_j=\sum_l\min(1,\mu_l/\mu_j)b_l$, $H_\gamma=\|(\mu_l^\gamma b_l)_l\|_2$. The consequences of Proposition 13 needed here are exactly §12 lines 212–233 under $E\le\varepsilon$, $\mathcal I(q,J)\le1$. They give $E+H_\gamma(J)\lesssim e_{\rm in}$ and
   $$
   c_j(K)=\mu_j^\gamma\mathfrak D_j(K)\lesssim C_j,\qquad
   C_j^2=\sum_l 2^{-|j-l|/4}\mu_l^{2r}\|P_l q(t_0)\|_2^2,\qquad
   \|c(K)\|_2\lesssim H_\gamma(K).
   $$
   Here $K\subseteq J$ and $t_0$ is either face of $J$. Suprema precede the square sum. No propagation at arbitrary higher weights is presumed.
4. **§§7–12.** Use Lemma 31 with exactly the output arrays in Proposition 26, including $w,\Theta,\Theta(\cdot,e_b),\partial_{t,x}q,\lambda q$, and also locally $C^1$ one-forms with all input frequencies, arbitrary finite $\mathcal E_K(G)$ and both signs accounted for. The finite time reciprocal list at §12 lines 58–68 suffices. At $j=0$ use §11 lines 641–650. With $X_l=\mu_l\|P_lq\|_{L^2_KL^\infty}^2$, $X=\sum_l X_l$, use the fixed count, local bound for $\mathcal J_k$, rough estimate and restricted tail in §12 lines 112–134, 277–326. In the strict case use Proposition 29 on **existing** smooth exact intervals from either face. The proof below never grants that proposition at $\Delta=0$. No direct inference from phase defect to an operator estimate is used.

These are the dependencies of the deduction. The first substantive earlier input for the integer argument is the full frame estimate. For the comparison it is essential that §12 lines 190–194 apply separately to full graph entries and to $dZ$ with unrestricted input. A scalar wave observation alone would leave the estimate in §14 lines 84–92 unsupported.

## §13. First exact graph and propagation of the smooth norms

**Lemma 35.** The top row $(-2H^{0i}/H^{00},-H^{ij}/H^{00})$ and bottom row $(\delta_l^i,0)$ give the stated symmetric product with $\mathsf M=\operatorname{diag}(-H^{00},H^{lj})$. Uniform positivity is local about $H_0=m^{-1}$. For example the admissible physical plane $p=(2,2,0,0)$ has $Q_p=1$ and physical inverse spatial eigenvalue $-3$ along the tilt. Using the normalized matrix is essential.

For the band limited ODE the Fourier tail is bounded by $C(\int_R^\infty u^{-4}\,du)^{1/2}M_3$. The two terms after subtraction of its right sides cost $CR$ and $CR^{5/2}D$ on an $L^2$ ball of radius $D$. The real even cutoff need neither be positive nor idempotent. In the order $b$ energy the commutator with the symmetrizer costs $R^{-1}\|\partial_xv\|_\infty$ and the differentiated inner cutoff costs $R$. The differentiated coefficient commutator costs $\|\partial_xv\|_\infty\|\partial_x^b v\|_2$ by applying the interpolation inequality to $\partial A$ and $\partial J_Rv$ with derivative fractions $(j-1)/(b-1),(b-j)/(b-1)$ for $b>1$. Their sum is one. At $b=1$ use $L^\infty$ on $\partial A$, at zero there is no commutator. The interpolation proof has the correct sign since the second difference of $j(b-j)$ is $-2$.

Thus $|E_b'|\lesssim_b U E_b$ for $U=\|\partial_x v\|_\infty\lesssim\|v\|_{H^3}$. Choosing $K_0$ first and then $c_*$ gives $\int U\lesssim K_0c_*$ on either side and strict improvement of both the $H^3$ and pointwise bounds. This choice uses only $b\le3$. Each higher $b$ has its own finite multiplier. For $M_3=0$ the solution slope is zero.

The spatial rows still have mixed defect $(J_R^2-1)\partial_l v_{\rm t}$. In particular the first exact solution enters **after** the limit. The residual of the full first-order system is bounded by
$$
C R^{-1}\big(\|\partial_xv\|_\infty\|\partial_xv\|_2+
                     \|\partial_x^2v\|_2\big)
$$
by placing one derivative on the removed projection's argument. The two-cutoff difference energy uses $\mathsf M(v)$ and $\|\partial_{t,x}v\|_\infty+\|\partial_x\widetilde v\|_\infty$, uniformly integrable. This proves $C L^2$ convergence. Interpolation with one or more higher uniform estimates gives every $C H^b$. Products converge by putting the differentiated inner factor in $L^2$ and all coefficients and their fixed derivatives in $L^\infty$. One extra spatial order removes the outer cutoff. The limiting spatial rows give $\partial_i(F_0+\int_0^t q_{\rm t})=q_i$ and the time row gives the exact equation. Smooth uniqueness in the stated $H^3$ class holds until a possible exit, excluded by the $3\eta/4$ bound and equality. This uses no global norm of the height.

**Proposition 33 and Lemma 34.** Write $V_h=\mathbf D^{h-1}\Theta$. With the given curvature slots, contraction of $[\mathbf D_\mu,\mathbf D_\alpha]\Theta_{\nu\beta}$ by $H^{\mu\nu}$ gives $-\Theta H\Theta H\Theta$ on $\nu$ and $\Theta H\Theta H\Theta-\operatorname{tr}(H\Theta H\Theta)\Theta$ on $\beta$. Commuting the wave with the next derivative includes its derivative slot and the derivative of curvature, of types $\Theta^2\mathbf D Z$ and $\Theta\,\mathbf D\Theta\, Z$. Hence $\square_{\mathbf g}V_h$ has triple order $h+2$. Taking $G=(\mathbf D V_{d-1})(\cdot,e_A)$, the curl curvature contributes orders $(1,1,d-1)$. Differentiating each frame argument in the divergence and curl costs $C_d B^2|G|$, including the time direction. No sign condition on the trace contraction is used.

On expanding in spatial derivatives via the solved system, the indices of every derivative product are positive. For homogeneous annuli put $\dot d_l=\|\dot P_l q\|_\infty$, $\eta_l=2^{l/2}\dot d_l$. Negative indices and zero use $\dot P_l(q_0+q_1)$ with $q_j=P_jq$. This costs $O(2^{3l/2}E)$ for the absolute sum and $O(2^{l/2}B)$ for $\eta_l$. Positive indices use $r-3/2\ge1/6$. Thus $\|\dot d\|_1\lesssim E$ and $\|\eta\|_2\lesssim B$. Order the largest three indices $k\ge l\ge m$. For total order $h$ and at least two factors, reserving one derivative at $l$ leaves $2^{l-k}D_h$ after placing the largest input in $L^2$. For the triples the total is $d+1$ and one keeps derivatives at $l,m$. This leaves
$$
 D_d\,2^{l+m-k}\dot d_l\dot d_m
 =D_d\,2^{-(k-l)/2-(k-m)/2}\eta_l\eta_m.
$$
Sum in $l,m\le k$, then in $k$ by squared convolution, with remaining factors costing $O_d(E^{b-3})$ for $b$ factors. This includes the $(1,2,2)$ case at $d=4$, ties and arbitrary low output. The single expansion of $V_h$ gives $\|V_h\|_2\lesssim_h D_h$.

For the reverse estimate the tempting absorption $C_d E<1$ would lose the common threshold. The line integration at smooth.tex 182–249 avoids it. Indeed the radial integral of $|\partial_xq|$ averaged over directions is bounded at each center by its $L^{10/3}$ norm near the center and its $L^2$ norm far away. The dual radial singularity has power $20/7<3$ and the Bernstein cost is $2^{8l/5}$, strictly below $2^{5l/3}$. This bound and $\|q\|_{\dot H^{3/2}}$ are unchanged under the dilation making $D_d=1$. For $h=1$ the available norm is $L^3$, for $2\le h<d$ use $L^2$ from interpolation of $D_h$. On at least half the directions line Gronwall costs $\exp(C_d)$, with no order-dependent smallness. Averaging and Young at $p_h=2d/h$ use a kernel $|x|^{-2}$ truncated to $2R$ in $L^{2d/(2d-1)}$. Its norm scales as $R^\sigma$, $\sigma=1-3/(2d)$. The other term costs $R^{-b_h}$ with $b_1=\sigma$ and $b_h=3(d-h)/(2d)$ for $h\ge2$. Even at $d=2$ both exponents are $1/4$. Optimization makes each $Y_h=\|V_h\|_{p_h}$ bounded by a constant times a strictly positive power of $Y_d$. Spatially differentiating $a_q^{-1}(V_1)_{i\nu}$ gives products with $\sum h_i=d$, hence $\sum 1/p_{h_i}=1/2$. Their sum controls $1=D_d$, so $Y_d\gtrsim_d1$. Undo the dilation. The zero case follows from the upper estimate.

With $d\mu_g=(\varrho/n)dx$, the stress energy for this array is equivalent to $D_d^2$ and $|\mathcal E'|\lesssim_d B^2\mathcal E$. All source integrals are finite on the given smooth graph. This proves the integer assertion in either direction, with orders zero and one from Proposition 5.

**Proposition 32.** Start by Lemma 35. On every existing exact half interval of length at most one Proposition 29 gives $E+H_\gamma\lesssim e_{\rm in}$ and $\mathcal I\lesssim c^2\Delta+c^6$ for $e_{\rm in}\le c\sqrt\Delta$. The first term of $b_l$ and its derivative terms give both required path norms. Choose $c$ for the slope ball, margin, $\mathcal I\le1$ and the single threshold of Proposition 33. Then $H^3$ stays bounded by $C_3M_3$. Restarting within $c_* /(2(1+C_3M_3))$ of a proposed end gives a strict extension. This works through the closed faces and higher orders use the same $c$. For the height integrate the velocity on $P_0$ and use $\mu_j\|P_jF\|_2\le2\|P_jq^{\rm sp}\|_2$ for $j\ge1$.

## §14. Jacobi source and smooth comparison

**Lemma 37, mixed Hölder first.** On $K$ of length $h\le1$ with $\mathcal I(q,K)\le1$, take $K$ as the whole interval in §12. Write $Y(a)=L^{1/a}_K L_x^{1/(1/2-a)}$. For a graph factor the projected cost is
$$
 \mu_i^{7a/3-\gamma}h^{a/3}
 \min(1,(\mu_i h)^{2a/3})c_i(K).
$$
For $Z$ replace $\gamma$ by one and $c_i$ by $\mathcal E_K(dZ)$. This uses the entire input $dZ$ with curl zero, followed by inversion of the projected spatial gradient on each annulus. At zero use $\|Z\|_6\lesssim\|\partial_x Z\|_2$ and a fixed ball convolution, valid since the $Z$ reciprocal will exceed $1/3$. The time factor here is $h^a$. No $L^2$ bound on $Z$ is needed.

The equal triple $(1/3,1/3,1/3)$ would cost $\mu^{1/9}$ on each high graph factor at $\gamma=2/3$. Instead start with $(8,8,12)/28$ for the two graph factors and $Z$. The spatial reciprocals sum to $1/2$. Give the smallest index an additional $1/28$ and subtract it from the largest, breaking ties by position. These six possible shifted exponents are available. On each graph factor use $\min(1,y^{2a/3})\le y^\Delta$ since $2a/3\ge1/6>\Delta$ and $\gamma=2/3+\Delta$. The net time power is $1/3+2\Delta=2\gamma-1$. The starting frequency powers $7a/3-2/3,7a/3-2/3,7a/3-1$ vanish. The two shifts give
$$
 2^{-(\max(i,l,j)-\min(i,l,j))/12}
 \le 2^{-(|i-j|+|l-j|)/24}.
$$
Consequently summing in $i,l$ first gives a squared convolution summable in $j$ at cost $C\|c(K)\|_2^2$. This is absolute summation of input products in $L^1_K L^2(dx)$ with all outputs. In particular $i=l\gg j$ gains $2^{-(i-j)/12}$, and $i=l=j$ uses only $\sum_i c_i^2$. Partial products converge on each slice in $L^2$ via three $L^6$ limits. The absolute sum therefore equals the stated product. The result is $\kappa\mathcal E_K(dZ)$ up to constants, $\kappa=h^{2\gamma-1}H_\gamma(K)^2\lesssim\varepsilon^2$.

**Angular normalization check.** The preceding Hölder proof needs no characteristic trace input. To check the normalization separately, in §§8–9 one sign has $d\xi=\rho^2d\rho\,d\omega$, $\xi=\epsilon\rho\omega$, phase $\epsilon\rho\widetilde u$ independent of radius after division by $\epsilon\rho$, amplitude $(2\pi)^{-3/2}\lambda^{-1}\vartheta(\xi/\lambda)$, $\rho\simeq\lambda$. On a cap $A$ of aperture $\alpha\le1$, Fourier Cauchy–Schwarz gives
$$
 \|\psi_A\|_\infty\lesssim\lambda^{1/2}\alpha\|f_A\|_2,\qquad
 \|d\psi_A\|_\infty\lesssim
 \|d\widetilde u\|_\infty\lambda^{3/2}\alpha\|f_A\|_2 .
$$
The frequency volume is $O(\lambda^3\alpha^2)$. A flat single sign with $f_A$ constant on a subannulus where the cutoff is one, normalized in $L^2_\xi$, attains these powers at the origin using $\partial_t$ for the second. On a bounded-overlap partition $\sum_A |A|^{1/2}\|f_A\|_2\lesssim\|f\|_2$, exhausting the angular factor. Summing the two signs costs at most a further $\sqrt2$. No remaining gain from that sum enters Lemma 37.

For comparison, if a single gradient were represented by an **exact** optical phase $u$, contracting against a one-form $G$ would use $H(du,G)=b^{-1}G(L)$, $L=bHdu=T+N$. Coarea $dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$ and radial Plancherel after differentiation give cap cost
$$
 C\lambda |A|^{1/2}\|f_A\|_2
 \sup_{\omega\in A,v}
 \left(\int_{u^\omega=v} n b^{-1}|G(L)|^2\,dt\,d\mu_\gamma\right)^{1/2}
$$
in $L^2(dV_{\mathbf g})$ on a regular foliation. Indeed the radial square integral has weight $\lambda^{-2}\rho^6\lesssim\lambda^2\rho^2$. Representing the other gradient would require the displayed trace of the first one. This calculation gives no such replacement for the corrected phase with nonzero defect. The only cone boundary flux used below comes from the physical stress current.

**Lemma 38.** The vertical density is $A_q=a_q H$, integrated against $dt\,dx$. Since $\varrho a_q=a_0$, $\partial_\alpha(A_q^{\alpha\beta}\partial_\beta v)=a_q\square_{\mathbf g}v+2H(da_q,dv)$. The signed potential is $\mathcal V_q=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$, and $\mathcal J_q a_q=0$. Thus subtracting the constant determined by inversion of the initial spatial gradient is legitimate. The annular primitives are Cauchy in $L^6$ since their gradients converge in $L^2$. The remaining distribution with zero spatial gradient is constant. On a slice $d(a_q w)$ and $dw$ have equivalent $L^2$ norms for $w\in L^6$, using $\|d(a_q^{\pm1})\|_3\lesssim (|p|+E)E$ and the product rule in both directions.

Preliminary finiteness follows by local exhaustion with $2D\pm V\cdot x/|x|\ge0$ and the integrable coefficient $B^2+\|da_q\|_\infty$ on the fixed smooth graph. The source for $dv$ is then in $L^1 L^2$. Time integration puts $v(t)-v(s_0)$ in $H^1$, so the same constant works throughout. This gives bounded $L^6$ for $Z=a_q(v-c_*)$ and finiteness of $P_Z=\||\Theta|^2 Z\|_{L^1 L^2}$ by smoothness. Now use only uniform estimates. With $A=\sup\|dZ\|_2$, $B_F=\|\mathcal J_qZ\|_{L^1 L^2}$, Lemmas 4 and 37 give
$$
 A\le C(\|dZ(s_0)\|_2+B_F+P_Z),\qquad
 P_Z\le C\kappa(A+B_F+P_Z).
$$
Absorb $P_Z$ in the second and then the multiple of $A$ in the first. The absolute work integral with $e_0$ costs $C A P_Z$ since $\varrho,e_0$ are bounded. The finite preliminary constants disappear.

**Proposition 36.** For a fixed pair, convex combination of the compatible data preserves the lower threshold. Orders zero and five of Proposition 33 bound $H^5$ along the segment, hence three spatial derivatives in $L^\infty$. Differentiating the difference equation through order two costs $C_{\rm pair}\|z\|_{H^2}$ on the right after removing the common principal part. The symmetric energy and solved time row give $\|z\|_{C H^2}+\|\partial_t z\|_{C L^2}\le C_{\rm pair}\delta$. The flux $\mathcal P=a_q C_p m^{-1}P(q)$ has differential $A_q$. Its Taylor remainder obeys
$$
 \mathcal L_qv=-\partial_\alpha\mathcal R^\alpha,\qquad
 |\partial\mathcal R|\lesssim |z||\partial z|+|z|^2|\partial q|.
$$
Use one undifferentiated factor in $L^\infty$ or $L^3$ and the derivative in $L^2$, including time. Both $L^1 L^2$ and $L^1 L^{6/5}$ errors are $O_{\rm pair}(\delta^2)$. The vertical bound on each half produces $C\delta\|[q_*]\|_2+C_{\rm pair}\delta^2$. The mesh sum removes $C_{\rm pair}/N$ before any endpoint varies.

For $\dot H^{-1}$ choose the initial primitive in $L^2$ modulo constants. The multipliers $A_q^{0\beta}$ and $1/A_q^{00}$ preserve $\dot H^{-1}$ by the $L^\infty$ and spatial derivative $L^3$ test bound. Hence $\|dv\|_{\dot H^{-1}}\simeq\|v\|_2+\|\pi_q(v)\|_{\dot H^{-1}}$, $\pi_q(v)=-A_q^{0\beta}\partial_\beta v$. At terminal $s$ choose $f_1=-(g_*+A_q^{0i}\partial_i f)/A_q^{00}$. Shrink the original lower threshold once so the background at $s$ has half the radius already established for $L^2$ comparison. The exact perturbed quotient $w$ reaches zero with $\sup\|dw\|_2\lesssim N_*=\|\partial_x f\|_2+\|g_*\|_2$ and $\mathcal L_q w=O_{q,s,f,g_*}(\eta)$ in $L^1 L^{6/5}$ by the fixed segment to $\eta_0$.

The current $wA_qdv-vA_qdw$ has time component $v\pi_q(w)-w\pi_q(v)$ and divergence $w\mathcal L_qv-v\mathcal L_qw$. Its spatial integral through an exhaustion is valid since the heights are in $C H^1$ and the gradients in $C L^2$. The orientation is $\int_0^s$ even for $s<0$. The initial pairing costs $CN_*\|z(0)\|_{\dot H^{-1}}$, the first bulk term $C_{\rm pair}\delta^2 N_*$ and the second tends to zero for fixed tests and step. Take $\eta\to0$ before both test suprema, then sum **slopes** on the mesh. There is no uniformity requirement on the test perturbation size, nor an addition of momenta from different backgrounds.

## §§14–15. Low outputs, physical comparison and completion

**Proposition 39.** Write $\sigma$ for its arbitrary real order $>-1$, $k>\max(\sigma,0)$ an integer. Allow the norm of the cutoff in the trace threshold. At each output $j$ construct the solution with smoothed **input** $\mathsf S_j q_*$. The discarded input has finite $\dot H^{-1}$ even when $q_*$ does not. The output estimate $\|P_j Z\|_2\lesssim\mu_j\|Z\|_{\dot H^{-1}}$ also holds for the ball. The input square bounds are
$$
 \begin{aligned}
 \mu_j^2\|(1-\mathsf S_j)q_*\|_{\dot H^{-1}}^2
 &\lesssim\sum_{l>j}2^{-2(l-j)}\|P_l q_*\|_2^2,\\
 \mu_j^{-2k}\|\mathsf S_j q_*\|_{\dot H^k}^2
 &\lesssim_k\sum_{l\le j}2^{-2k(j-l)}\|P_l q_*\|_2^2.
 \end{aligned}
$$
The second controls the smoothed solution's projected output for $j\ge1$ by integer propagation. Use order zero on $P_0q_*$ for $j=0$. These bounds use finite overlap of **input** Fourier blocks before evolution. Multiplication by $\mu_j^{2\sigma}$ yields exponents $2(1+\sigma)$ and $2(k-\sigma)$ against the squared weighted input. Summing first over $j\ge J_0$ gives precisely comparison.tex 484–490. The height uses inversion off zero and time integration at zero. An input concentrated at $l=L$ tests the lower-output sum. With only $L^2$ comparison at $\sigma=0$ the numerical cost would be $L$ copies of the input square. Here it is bounded by $\sum_{v\ge1}2^{-2v}$. At $\sigma=-1$ this particular argument would again fail, outside the stated range.

**Proposition 40.** In physical coordinates $\square_{\mathbf g^0}W=(H_0-H_1)\partial_X^2\phi^1$, $H_0-H_1=H_0(dW\otimes P^1+P^0\otimes dW)H_1$. Use $T$ as multiplier, with time density $\sqrt Q\,\mathfrak j^0\,dz=S(T,T)d\mu_g$. On the side write $\alpha=d\tau+\epsilon ds_z$, $A=(1-\epsilon\beta\cdot\omega)/n$, $D=|\nabla s_z|_g$, $N=-\epsilon\nabla s_z/D$. Then $-H_0\alpha=AT+DN$, $A>0$ as $|\beta|<1$ and
$$
 A^2-D^2=Q^{-1}(P^0_{\rm t}-\epsilon(P^0)'\cdot\omega)^2 .
$$
Differentiating on shrinking balls subtracts the flux with density
$$
 \sqrt Q\left(\frac{A+D}{4}|LW|^2+
 \frac{A-D}{4}|\underline L W|^2+
 \frac A2\sum_i |E_i W|^2\right)
$$
against Euclidean surface measure and elapsed time, for either sign. At $A=D$ this is precisely $\tfrac12 n(|LW|^2+\sum_i |E_iW|^2)d\mu_\gamma$ per unit time since $d\mu_\gamma=D\sqrt{\det g}\,dS$. The flat graph saturates $A=D=1$. No bound for $\underline L W$ is obtained there. The bulk coefficient includes both Hessians, finite on a compact smooth cone. Only coincidence for zero initial slope difference uses this argument.

For a uniform constant, if $|p^1-p^0|\ge\sqrt{2q_1}$, both difference lengths are comparable to the plane separation and the final volume decreases. Otherwise along the straight plane segment $Q\ge q_1-|p^1-p^0|^2/4\ge q_1/2$. The shifted perturbation velocity is $n_p^{-1}(\partial_\tau f-\beta_p\cdot\partial_z f)$ and $n_p\le1$. At an arbitrary starting face both perturbations use at most half the available comparison radius after one uniform reduction. The ball extension of the **increment** subtracts the mean, uses Poincaré at cost $R$, reflection with angular stretch in $[1/3,1]$ and cutoff derivative $O(R^{-1})$. At the seam the height mismatch is $O(\delta)$ so the correction gradient and extended velocity cost $O_{R,\mathrm{data}}(\sqrt\delta)$ in $L^2$. Divide this fixed compatible extension by a sufficiently large mesh count to fit the remaining $H^r$ radius. At each step compare at the same plane by Proposition 36, and identify the modified solution with the next one on the cone by smooth coincidence. Summation cancels the mesh count. Send the extension error to zero. For elapsed time above one use two steps of half length. Integrating velocities on the final ball proves the height increment estimate. This avoids any global energy of a nonzero plane difference.

**Proposition 41.** Common contractive smooth Fourier cutoffs preserve all rows' compatibility even at the closed smallness radius. The initial height has bounded continuous gradient, hence at most linear growth up to the selected constant. The initial ball converges in $L^2$ when prescribed. For a Cauchy family of traces, Proposition 39 gives uniformly vanishing tails at $b=r,a$. Write $d_j^b(U)=\mu_j^b\sup\|P_jU\|_2$. On telescoping $A^i(s_l)\partial_i s_l$, the distinguished $P_lq$ is in $L^2$, truncated factors in $L^\infty$ with derivative cost $\mu_l$ per order. For derivative count $u=0,k$, with $k>b$, the difference costs $C_k\mu_l^{1+u}\sup\|P_lq\|_2$. Invert $k$ derivatives only above $l$. This gives
$$
 d_j^{b-1}(\partial_t q)\lesssim_k
 \sum_{l<j}2^{-(k+1-b)(j-l)}d_l^b(q)
 +\sum_{l\ge j}2^{-(b-1)(l-j)}d_l^b(q).
$$
Both kernels are summable down to the ball. Splitting at $J_0/2$ preserves uniform tails. Finite slope outputs converge by $L^2$ comparison, then the derivatives by the solved equation since slope differences now converge uniformly and in $C H^1$. This proves $X_a$ and full derivative $X_{a-1}$ convergence with actual time suprema.

The restricted §12 mass estimate with $X\le1$ costs $h^\rho(1+\Delta^{-1})\sum_{j\ge J_0}C_j^2$, where $\rho=2r-3$. Summing the envelope gives the kernel $2^{-(J_0-l)_+/4}$. The low part for differences divided by $h^\rho$ costs $C h^{1-\rho}2^{4J_0}\|[q_*]\|_2^2$ by Bernstein and comparison. Take $J_0$ large at fixed $\Delta>0$, then take the data limit. For intervals crossing zero split once, retaining each part's length bounded by the original $h\le2$. This proves continuity even in the supremum over shrinking intervals. The bound itself retains both $h^\rho e^2$ and $\Delta^{-3}h^{3\rho}e^6$, $3\rho=1+6\Delta$.

The limit is closed as a one-form, has the initial trace, and the bounded derivative of $\mathcal P$ gives $C L^2$ convergence of the flux after subtracting $\mathcal P(0)$. Time integration fixes the height. Gradient inversion at $j\ge1$ and integration on the ball give the height topology. Interleaving and diagonal approximation give a unique continuous extension. The negative comparison passes by common smoothing and restricting the output to $|\xi|\ge\delta$ before monotone convergence. For physical transfer, $\xi_z=D_p^T\xi_x$, $dx=(\det D_p)dz$, $dt=n_p d\tau$. Only boundedly many neighboring indices meet, also at zero. Restricting the affine differences to fixed balls and integrating the velocities passes Proposition 40 to limits. At this point comparison still concerns limits of smooth solutions.

## §§16–17. The competitor at slope order $5/3$

**Lemma 42.** Spatial smoothing at $\eta=2^{-j}$ is local, with a probability kernel supported in the ball of radius $\eta$. At $Z=p+SV$, $\delta_y=V(\cdot-y)-SV$, the covariance is $\langle d\mathsf A^i(Z)[\delta_y]\partial_i\delta_y\rangle$, plus a remainder bounded by $\langle|\delta_y|^2|\partial V_y|\rangle$. The spatial rows vanish. For $e=\|V\|_{H^{5/3}}$, $m_k=\min(1,\mu_k\eta)$, each difference block costs $C e m_k\mu_k^{-5/3}$ in $L^2$. The savings after Bernstein are $\eta^{1/6}$ in $L^\infty$, $\eta^{11/12}$ in the sum of $L^4$ norms and $\eta^{2/3}$ in $L^6$ or for one derivative in $L^2$. Also $\|\partial V\|_3\lesssim e$. Thus $L^\infty,L^2$ and $L^\infty,L^6,L^3$ give $O((|p|+e)e^2\eta^{5/6})$ in $L^2$.

For $\dot H^{-1}$ the remainder takes $L^4,L^4,L^3$. The coefficient $d\mathsf A^i(Z)$ multiplies $\dot H^{-1}$ at cost $C(|p|+e)$ by duality. For two blocks $k\le l$, move a derivative from the high factor to the whole product and the low factor. Total derivatives use the $L^4$ sum twice. The other term in $L^{6/5}$ costs $C e^2 m_k m_l\mu_k^{-2/3}\mu_l^{-7/6}$. Dividing the numerical part by $\eta^{11/6}$ leaves
$$
 \begin{cases}
 2^{-(j-l)/6-(l-k)/3}, & k\le l\le j,\\
 2^{-(j-k)/3-7(l-j)/6}, & k\le j<l,\\
 2^{-2(k-j)/3-7(l-j)/6}, & j<k\le l.
 \end{cases}
$$
All sums are finite uniformly including $k=0$ and two comparable inputs returning arbitrarily low. In particular $k=l=j$ costs the full stated power. The smoothed physical path is $C^1$ in time locally after convolution by Lemma 3, including the one-sided derivatives. On an interior ball the extension enters only at the given time. Differentiation of a time-dependent exterior extension would require a separate justification.

**Proposition 43.** For $h\le h_j=(1+j)^{-1}$ bootstrap $E\le\varepsilon$, $X\le1$. The unweighted trace propagation at $r=5/3$ gives $\|c\|_2+E\lesssim\|v\|_{H^{5/3}}$ and $d_l^*(q)\le c_l$ since $b_l$ appears in $\mathfrak D_l$. The squared ratio of the window weights costs $(1+|l-n|)2^{|l-n|/16}$, leaving $(1+|l-n|)2^{-3|l-n|/16}$ in the envelope. Hence $\omega_{jl}c_l\lesssim R_j(v)$.

With $k_l=\lfloor 2l/3\rfloor$, §§11–12 give $X_l\lesssim (1+l)c_l^2(2^{-l/3}+h+\mathcal J_{k_l})$. The ball uses Bernstein. Put $Y=\max_{n\le\sigma_0j}(1+n)X_n$. For $l\le\sigma_2j$ the weighted convolution for $\mathcal J_{k_l}$ costs
$$
 C(1+l)^{-1}Y+C 2^{-(\sigma_0-2\sigma_2/3)j/2}X .
$$
Indeed $(1+l)/(1+n)\lesssim1+|n-k_l|$ on the first range. The gap in the exponent is positive. Multiplying by $1+l$ and using $(1+l)h\lesssim1$ gives $X_l\lesssim c_l^2(1+Y)$. Only on $l\le\sigma_0j$ do we need $\omega_{jl}\ge\sqrt{1+l}$, yielding $Y\lesssim R_j(v)^2(1+Y)$. Absorb, then sum with $\|c\|_2$. For $l>\sigma_2j$ the last weight gives a total at most $CR_j(v)^2(1+j)2^{-(\sigma_2-1)j/16}$. Thus $E$ and $X$ improve strictly at a uniform small trace radius. Continuity follows on existing smooth intervals by fixed high norm bounds. Proposition 33 and Lemma 35 extend the solution through both faces, adding the two masses.

Convexity of $R_j$ permits the finite increments above with pair-dependent $H^5$ bounds from orders zero and five. Lemma 38 included $r=5/3$. This proves $L^2$ comparison at a radius $c_2$ independent of $j$. Shrink for terminal restart to $R_j(q(s))\le c_2/2$. The tests are compact smooth with finite $R_j$ for each fixed $j$. The limit at fixed tests removes dependence on the perturbation size as before. Thus both comparisons are uniform even though preliminary constants may depend on $j$. The chart and bounded window ratios preserve $R_j$ up to uniform constants, including the ball. In physical coordinates $n_p\le1$ allows durations $h_j$ in either direction.

**Lemmas 45 and 46.** On compatible rows the local norm is the sum of the centered primitive's $L^2$ norm and the velocity's dual norm against compact tests with unit gradient. Both decrease under restriction, both scale by $\rho^{5/2}$ from the unit ball on composing the row with $y\mapsto\rho y$, and both are bounded by the global compatible $\dot H^{-1}$ norm up to a constant. Dilation and $L^2$ control give continuity in radius.

The reflection coefficients $(-10,40,-45,16)$ satisfy $\sum_i c_i/i=-1$, $\sum_i c_i=1$, $\sum_i i c_i=-1$, $\sum_i i^2c_i=1$. The last three match derivatives through order two so the centered scalar extension belongs to $H^3$, yielding a compatible $H^2$ row. The adjoint test from each reflected velocity has multiplier $(c_i/i)\zeta(s/i)(\rho+s/i)^2/(\rho-s)^2$ at distance $s$ inside. Including the original test the trace vanishes by the first sum. Derivatives are bounded using $L^6$ control of the test, and the boundary cutoff costs $O_\psi(\delta^{1/2})$ in $H^1$ by linear vanishing. This proves the negative bound. Matching through two derivatives also allows smooth correction on an outer collar of width $\delta$, with $k$th derivatives $O_F(\delta^{3-k})$ through three, hence convergence in $H^3$. Compact support gives velocity convergence in $\dot H^{-1}$ via $L^{6/5}$.

Applying the extension at orders two and zero to each compatible input block gives the kernel $2^{-(l-k)_+/3-5(k-l)_+/3}$ at output $l$ after weighting. It tolerates the window ratio and the additional $1/32$ derivative. Also $R_j\lesssim\|\cdot\|_{H^2}$ uniformly. For $c_L=c_{\rm ph}/(2+4C_E)$ the modified trace has limiting cost at most $(1+2C_E)c_L=c_{\rm ph}/2$. Smooth approximations therefore fit. They agree on the cone with the original solution, so applying global negative comparison to their differences from the other solution and restricting proves Lemma 46. A global negative norm of the unmodified difference is unnecessary.

**Proposition 44.** In the rescaled physical coordinates $\tau=\tau_c+Rs$, $z=z_c+Ry$, divide the height by $R$. The local trace cutoff bound follows by centering the slope. On frequencies at most one, Cauchy–Schwarz uses $\int_0^1 u^{4-2b}du<\infty$ for $b<5/2$ to control the centered value and first two derivatives on a fixed ball. On higher frequencies $b>3/2$ controls the point value. Integration of the centered height from zero and its gradient's $H^1$ bound control the extra cutoff term in $H^2$. Thus each cost is at most
$$
 C R^{b-3/2}\|G\|_{\dot H^b}+C|P(\tau,z_c)-p|,\qquad b=r,\ 5/3
$$
respectively. With $p$ the common initial center slope, uniform continuity and a finite cylinder cover give arbitrary smallness $\delta_0$ at uniformly small $R$. Only the uniqueness radius may depend on the competitor.

For $\eta=2^{-j}$, $\rho(a)=1-\eta-a\ge1/2$, agreement on the initial unit ball gives $D(0)=0$ by compact support. With $s=\epsilon a$ the velocity is still the $s$ derivative. Thus $\partial_a A^i-\epsilon\mathcal F(A^i)=\epsilon f_j^i$ on $B_{3/2}$ for both time directions. The reference window costs $C_r\delta_0$ since $\sup_l\sqrt{1+l}2^{-\Delta l}<\infty$. The extended difference has $H^{5/3}$ and $2^{-j/32}H^{5/3+1/32}$ costs $O(\delta_0)$ by smoothing and reflection. Up to first contact $D(a)\le2^{-\theta j}$, the remaining weight for $l\le\sigma_1j$ costs at most $C\sqrt{1+j}2^{(8\sigma_1/3-\theta)j}=o(1)$ by the global negative bound. Beyond $\sigma_1j$ that weight is bounded. The strict gaps are consistent, for example $\theta=9/5$, $\sigma_0=67/100$, $\sigma_1=673/1000$, $\sigma_2=1003/1000$. First choose $\delta_0$, then $R$, then $j$ sufficiently large. Smoothing the reflection leaves launches within $c_L/(2C_{\rm ph})$ and a collar of agreement. One restart therefore fits Lemma 46.

For a step of length at most $h_j$ compare launches at $a$ and $a+h$ at the single target $a_+$. Restart the first at $\epsilon(a+h)$. Its remaining duration equals $\rho(a+h)-\rho(a_+)$. Smooth coincidence makes the target independent of choices. For each fixed launch at $a$, on a slightly larger ball inside its collar,
$$
 A(a+h)-U^a(\epsilon(a+h))=h\epsilon f_j(a)+o_{a,j}(|h|)
 \quad\text{in }L^2 .
$$
This ball contains the required base also for small negative $h$. The first term uses global $\dot H^{-1}$ restriction, the second local $L^2$. Both are compatible. Lemma 46 gives the increment in the fixed target norm at most $C|h|2^{-11j/6}+o_{a,j}(|h|)$. Two-sided continuity with inward limits suffices. Subtracting $(C2^{-11j/6}+\delta)(a-a_-)$ from the distance to the initial target value gives strictly negative upper right derivative before the terminal face. A positive terminal value would force an earlier minimum. Let $\delta\downarrow0$. This avoids any uniform remainder requirement over choices of collar.

Each interval pays the comparison constant on the initial distance only once. Up to first contact,
$$
 D(a)\le a_* C_4^{1+(1+j)a_*}2^{-11j/6}=o(2^{-\theta j})
$$
by choosing $a_*\log_2 C_4<11/6-\theta$. The factor counts at most $1+(1+j)a_*$ intervals. Contact is excluded. Restrict to fixed smaller balls and take $j\to\infty$ by local $L^2$ convergence, then exhaust and use continuity to include the side. Uniform $R<R_0-d$ works at every center by compactness. Balls of radius $R-h$ with centers within $R_0-t-R$ cover the next slice of radius $R_0-t-h$, for $h\le a_*R$. Finitely many such steps cover either time direction, with inward differentiation at included faces. The common slope fixes the difference of the $C^1$ heights up to one constant.

## §§18–19. The physical solution and the assertions of Theorem 1

**Lemma 48.** For $V(y)=G(Ry)$, $p_i=V(i)$, the first lattice bound uses exact centering in the preceding cutoff inequality. For the second, the sequence of products of a fixed translated cutoff with $P_lV$ costs $C\|P_lV\|_2$ in $\ell_i^2L^2$ by bounded overlap. After $d$ derivatives it costs $C_d\mu_l^d\|P_lV\|_2$. Taking $d>b$ even and inverting on the output annulus $j>l$ gives after weighting
$$
 \omega_{b,d}(j-l)=2^{-(d-b)(j-l)_+-b(l-j)_+}.
$$
This sums in $\ell^1$ for every $b>0$, including at the ball. Apply the estimate with a larger cutoff and $b>3/2$ for the square sum of the local spatial suprema $B_i$ and of $|p_i|$. The gradient of the localized height contains $H_i\partial_y\chi_*$. Integration from the center gives $|H_i|\le6B_i$. Every positive derivative through $\lceil b\rceil$ uses at most $\lceil b\rceil-1\le b$ derivatives of the slope and the center value. Thus the estimate holds for arbitrarily large finite $b$ and on differences. In particular
$$
 A_b(\mathbb Z^3)\lesssim_b \|V\|_{H^b}
 \lesssim_b R^{b-3/2}\big(\|G\|_{\dot H^b}+R^{-b}\|G\|_2\big)
 =R^{b-3/2}D_b
$$
where the final equality names the expression following the implicit constant.

**Lemma 49.** For $R=2^{-k}$ take a single input block $l$ and first sum the products with partition cutoffs in physical space. For $L^\infty L^2$ use bounded overlap at fixed time followed by $\sup_t\sum_i a_i(t)^2\le\sum_i\sup_t a_i(t)^2$. For $L^2 L^\infty$ dominate the supremum at each time by the $\ell^2$ norm of the separate spatial suprema and integrate. This also bounds the square sum of individual product norms. Dilation costs $R^{1/p_t+3/p_x}$ and $d$ derivatives add $(\mu_l/R)^d$. After output projection the weighted bound at $j$ is thus
$$
 C R^{1/p_t+3/p_x-b}\mu_l^b B_l\,
 \omega_{b,d}(j-k-l).
$$
Indeed the factor from projection is $\min(1,(\mu_l/(R\mu_j))^d)$, with one used at $j=0$. Constants use the ball contribution $(|K|/R)^{1/p_t}\|(p_i)\|_{\ell^2}$ before cutoff. Sum first by the $\ell^1$ kernel in the shifted indices, then take the square norm in $j$. Truncated omission bounds give convergence by the assumed finite weighted square sum. A test with disjoint maximizing times for distinct blocks would invalidate the reverse interchange of supremum and sum. The actual estimate keeps the separate suprema and uses overlap before projection.

**Proposition 47.** Choose $A_1=C(M+1)$ and $q_1=q_0$. With the shift in the normalized velocity, $\|v_i\|_{H^b}\lesssim_b\|E_i\|_{H^b}$. The compact initial perturbation height belongs to $H^{a+1}$ by the gradient estimate. Choose a positive dyadic $R_*\le1/2$ so
$$
 C_0(M+1) R_*^{r-3/2}\le c\Delta^{3/4}.
$$
The exponent $r-3/2>1/6$ is positive and $c$ can allow a factor two for continuity. This choice uses only $M,q_0,r$ and fixed profiles. It gives the trace threshold of Proposition 41 and the uniform bound $\Delta^{-3}e_i^4\le c^4$. At the larger radius $c\sqrt\Delta$ alone the latter quantity could cost $c^4/\Delta$.

The physical slope in a cell is $p_i+C_{p_i}^T q^{(i)}\circ C_{p_i}$ in the rescaled variables. The scalar weak flux paired against a test gradient uses $R^3/\det C_{p_i}$ and the matrix $C_{p_i}$. Graph volume is $R^4\sqrt{Q/Q_{p_i}}\,dt\,dx$. These give the correct weak equation and $Q\ge3Q_{p_i}/4\ge3q_0/4$. The initial data agree on $B(z_i,2R)$. On overlaps at elapsed time $|\tau|$ there is a base ball centered at the observation point with radius strictly above $|\tau|$ inside both initial balls. Proposition 44 identifies slopes and then heights there. The centers cover with nearest distance at most $\sqrt3R/2$. The support radius $5R/4$ stays below $2R-|\tau|$ even on the faces. This defines the global distributional solution locally and compares against any competitor in Theorem 1 on each compact cone. The initial height fixes the constant.

The time derivative in the pullback is $C_p^T(n_p\partial_t+(D_p\beta_p)\cdot\partial_x)q^{(i)}$ composed with $C_p$. For the full sum the differentiated partition cancels since it multiplies one common slope. Treat the two partial sums separately. Lemma 49 gives factors $R^{3/2-b}$ and $R^{-1}R^{3/2-(b-1)}=R^{3/2-b}$ at orders $b,b-1$ with $b=r,a$. Thus the combined norm is $O_b(D_b)$. At observation order $1/2$, $1/p_t+3/p_x-b=0$. With $H_*=|K|/R\le1$ the individual squares sum at cost
$$
 C\sum_i\big(H_* |p_i|^2+n_{p_i}^{-1}
 [(n_{p_i}H_*)^\rho e_i^2+\Delta^{-3}(n_{p_i}H_*)^{3\rho}e_i^6]\big)
 \lesssim H_*^\rho A_r^2
 \lesssim |K|^\rho D_r^2 .
$$
This uses $n_p$ bounded above and below, $3\rho-\rho=2/3+4\Delta$ and $\rho=2r-3$. The omitted cells tend to zero in the two energy path norms, so the solution has $P\in C H^a\cap C^1 H^{a-1}$ up to the faces. Integrate $P_{\rm t}$ from $\phi_0$ and use the spatial gradient for $\phi\in C H^{a+1}\cap C^1 H^a$. On the ball the extra height cost is at most $(R/2)\sup\|P_0P_{\rm t}\|_2$, and each annular bound gains one derivative. At $T_*=R_*/2$, $D_b\lesssim_{R_*,b}\|G\|_{H^b}$. This gives precisely both slope bounds, the height estimate and the margin in Theorem 1.

**Continuous dependence.** Use the planes of the limiting datum. Adding $\chi_*\delta p_{i,0}$ and $\partial_y(\chi_*\delta p_i'\cdot y)$ to the new perturbation restores the full data on the inner ball with the same plane. By Lemma 48 the new normalized traces converge in $\ell_i^2 H^a$ at fixed $R$, hence uniformly in $i$ in $H^r$. They fit $2c\Delta^{3/4}$ eventually. Proposition 44 identifies these representations on every support, since $15R/8-R/2=11R/8>5R/4$. Proposition 41 then gives convergence in each cell. Its observation bound uses $\Delta^{-3}(2c\Delta^{3/4})^4=(2c)^4$, so the square tails in the cell index are uniformly small by convergence of the traces. Summation by Lemma 49 gives convergence in $X_a$, full derivative $X_{a-1}$ and $\mathcal I^{1/2}$. Integrating on the ball and inverting the spatial gradient elsewhere gives $X_s$ convergence of the heights. Lower weights and time continuity give all remaining stated norms.

**Lemma 50, flow law and continuation.** Keep the original $r$ even for data in $H^{b+1}\times H^b$, $b>a$. The contractive smooth approximations preserve the lower threshold. Proposition 39 with $k=\lfloor b\rfloor+1$ gives uniform high tails for each fixed cell and the derivative convolution above has positive exponents $k+1-b,b-1$. Lower-order convergence on each finite set of outputs and these tails imply convergence at the higher order. The uniform estimate depends on $b$, the threshold does not. Lemmas 48–49 sum the higher estimates at the original radius. Applying the higher-order construction with a new smallness order when $a<7/4$ would not justify this common time.

The timelike state space is open by $H^r\subset C_0$, with continuous infimum margin along each path. By cone uniqueness at every restart the velocities retain the same sign convention on both sides. Gluing on an open overlap and taking the union of intervals gives a maximal open interval. Translation first includes $I_s(A)-\tau$ in $I_s(\Phi_\tau A)$, so the latter contains $-\tau$ with state $A$. Translating back gives equality and the composition law. On a slightly enlarged compact interval containing zero take strict bounds for the lower slope norm and margin. A finite mesh of steps shorter than the resulting common time gives convergence of nearby states and solutions by iteration, including the far face of each step. Squared $X$ norms on the union are bounded by the sum over steps, and observations add. This gives an open domain and joint continuity. The same mesh propagates every finite higher order by Lemma 50. The opposite inclusion of maximal intervals follows by inclusion of the solution classes and uniqueness.

Finally, failure of the stated limit at either finite end gives a sequence there with bounded $H^r$ slope and a common positive margin. Each state has the required higher regularity, with no uniform higher norm needed. The same positive time from Proposition 47 at these states extends past that end, contradicting the flow law. This proves divergence as a limit, even when only a subsequence of regular states is hypothesized.

**Remaining boundary of the audit.** No repair in §§13–19 appears necessary conditional on the listed grants. I have checked their application and the argument from them, including both faces and low outputs. The validity of the earlier full-frame, propagation, optical and transfer estimates themselves is left to the corresponding independent audits. The numerical stress tests above identify losses in alternate estimates only. They imply no failure of well-posedness at equality.
