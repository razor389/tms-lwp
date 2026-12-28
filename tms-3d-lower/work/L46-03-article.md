# L46-03 · Independent article review of §7

26 December 2026

**Verdict.** The four items below are supported under the stated inputs. One justification at lines 274–276 omits a symmetry already supplied by (7.13). The correction is given below. I find no unresolved mathematical step inside §7. The first unproved operator estimate is identified at the end.

| Item in §7 | Verdict and extent |
| --- | --- |
| Lemma 18, lines 23–75, and the launch estimates through line 111 | Supported, including the ball, time rows and both directions of (7.3). |
| Proposition 19, lines 113–387 | Supported, including both ends of the slab, global inversion and the derivative thresholds. Minor correction to the explanation of (7.14). |
| §7.3, lines 389–438 | Supported for the coarse family, both signs and restrictions with the original constants. |
| Lemma 20, lines 440–554, and lines 556–570 | Supported through the differentiated pointwise bounds and action on a single exponential. |

I treated §§1–6 of the submitted article as available as stated, checked the claims before reading their proofs where separable and used only the paper, the shared notation package and elementary analysis as mathematical inputs. This review does not audit the proofs of §§1–6. All line numbers without a filename refer to `sections/rays.tex`.

## Assumptions and references

Use the original time slices in the chart (2.2), with $|p|\le A_1$, $Q_p\ge q_1>0$. The exact smooth graph has $q=dF\in C(J,H^\infty_x)$, $0<|J|\le1$, $5/3\le r=1+\gamma\le7/4$ and $E=\sup_J\|q\|_{H^r}$ small. Face derivatives are inward. All cutoffs are spatial in $x$. The interval $I\subseteq J$ is closed with $d=|I|>0$. Lemma 18 holds for every $M=2^k$, $k\ge0$. For the rays impose $D^2=d\int_I\Lambda^2\le\eta_0^2$ and choose any single interior $t_*$ satisfying (7.5) for all positions and labels. Constants are uniform in these parameters, the plane family, $r$ and higher graph norms, allowing dependence on $A_1,q_1$, fixed profiles, derivative order and a fixed nonzero compact momentum annulus as applicable. The smallness thresholds are independent of derivative order. No bootstrap bound on $\mathcal I$ or separate smallness of each cost in (1.9) enters.

All §7 cross-references resolve. In addition to (1.2)–(1.3) for the blocks and norms, the dependencies are as follows.

- (2.2)–(2.6) supply the chart, metric, volume, vertical projection and connection. The exact harmonic trace is in `geometry.tex` lines 103–107. The convention before (2.8) fixes curvature. The uncontracted Gauss identity transfers directly to $v=dA$. The reduced Ricci formula requires minimality.
- (2.10)–(2.11), Proposition 2 (2.13), Lemma 6 (4.2) and its estimate (4.3) supply the slope and cutoff bounds. The last two are in `sources.tex` lines 42–47 and 73–78. Section 7 has no need for the energy conclusion of §6.
- (1.8) is derived again by projection in §7.4. In (1.9) the product $(M^2d/\lambda)(\lambda\mathcal J/M)$ is $D^2$. Neither outline formula is a circular input. Section 7 invokes no external theorem from the bibliography.

## Lemma 18 and the common time

Write $\delta=r-3/2\in[1/6,1/4]$. With $f_l=\mu_l^r\|q_l(t)\|_2$, Bernstein gives $d_l\lesssim\mu_l^{-\delta}f_l$ and $\|f\|_{\ell^2}\lesssim E$. Splitting the sum for $\Lambda$ at $M$ gives $EM^{1-\delta}$ by two uniform geometric sums. Since $v=\mathsf S_k q$, (2.13) bounds every entry of $\partial^2 A$ by $C\Lambda$ and (4.2) bounds $\partial_t^3 A=\partial_t^2 v_0$ by $CM(\Lambda+E^6)$. This uses the exact evolution before cutoff, including arbitrary input scales. Spatial Bernstein then acts on the output.

The bounded gradient allows at most linear growth of $F$. The cutoff preserves constants and converges to the identity on such tempered data. On $l>k$, the symbol $-{\rm i}\xi/|\xi|^2$ with an enlarged annular cutoff recovers $P_lF$ by contraction against the spatial row of $q_l$, at kernel cost $C/\mu_l$ in $L^1$. Thus $M^2\|h\|_\infty+M\|dh\|_\infty\lesssim M\sum_{l>k}d_l\le\Lambda$. The annular tail converges uniformly and the differential commutes with the cutoff. No low height norm enters.

At each time $M^{-1/2}\Lambda_k$ is the convolution of $\sqrt{\mu_l}d_l$ with $2^{-|k-l|/2}$ on extending by zero. The diagonal reproduces the input termwise. Young's inequality and integration give (7.3). For a single block at index $l$, the square at $k$ costs exactly $2^{-|k-l|}\mu_l d_l^2$, including $k=0$. There is no frequency dependent time maximum.

Continuity and averaging give (7.5). If $\mathcal J=0$, positivity of every weight and the partition of unity imply $q=0$ on $I$. Otherwise $\int_I\Lambda\le D$, $\mathcal J\le D\sup_I\Lambda/M$, $dK\le\sqrt2 D+D^2$, and $dK^2\lesssim (1+D^2)M\mathcal J$. These give (7.6), in particular $\int_I R\lesssim D$ and $\mathcal P_M K/M=K/M+dK$. Disjoint bursts of heights $H_i$ and lengths $\tau_i$ have $(\sum_i \tau_i H_i)^2\le d\sum_i\tau_i H_i^2$. Arbitrary launch at a spike could spoil $dK\ll1$. For example, on a unit interval a model peak $M^{1/4}$ of width $M^{-1}$ gives $D\sim M^{-1/4}$. This tests the budget alone. The common time condition excludes such a launch.

## Proposition 19

### Hamilton flow and continuation

The small slope ball gives $Q(P(v))\ge3Q_p/4$. In (7.7), $n_v,\beta_v,g_v,\varrho_v$ equal $1,0,I_3,1$ at $v=0$, with $O(E)$ variation and $O(\Lambda)$ first coordinate derivatives, also after fixed scaled spatial differentiation. For $Y=(Y_0,\zeta)$,
$$
 H_v(Y,Y)=g_v^{-1}(\zeta,\zeta)-n_v^{-2}(Y_0-\beta_v\cdot\zeta)^2 .
$$
The future root gives (7.12), $V^0=|\zeta|_{g_v^{-1}}/n_v$ and $\mathsf w=n_vg_v^{-1}\zeta/|\zeta|_{g_v^{-1}}-\beta_v$. The shift sign matters. Bounded speed and $|\dot\zeta|\lesssim\Lambda|\zeta|$ keep both forward and backward flows complete on $I$, with $|\zeta-\eta|\lesssim D|\eta|$. The ODE variations on a slightly enlarged annulus have finite uniform bounds in $x_*$ at fixed $M$ by induction in the variational equations. In particular $\dot J_X$ is uniformly bounded there. Scaling $\eta$ by a positive constant leaves $\mathsf X$ unchanged and scales the momentum and the phase by that constant.

While $\sup\|J_X-I_3\|<1/2$, inversion by contraction works on all of $\mathbb R^3$. The homogeneous Hamiltonian obeys $\zeta^T\mathcal H_{\zeta x}=\mathcal H_x^T$ and $\zeta^T\mathcal H_{\zeta\zeta}=0$. Thus $\zeta\cdot\delta\mathsf X=\eta\cdot\delta x_*$, so the inverse definition $\mathcal U=x_*\cdot\eta$ has spatial derivative $\zeta$ and time derivative $-\mathcal H$. Conversely any smooth solution in the stated class has the same characteristic equations. Its spatial momentum cannot vanish since the full gradient is nonzero null. Backtracking from an arbitrary point reaches $t_*$ by bounded speed and the momentum bound. This proves uniqueness once the inverse continues, without a growth condition on the competing phase.

### Full Hessian and the curvature wording

With $A_{\alpha\beta}=\partial_{\alpha\beta}A$, the graph second fundamental form has entries $(\Theta_v)_{\alpha\beta}=a_v A_{\alpha\beta}$. Gauss gives
$$
 (\mathbf R_v)_{\alpha V\beta V}
  =a_v^2(A_{\alpha\beta}A_{VV}-A_{\alpha V}A_{\beta V}).
$$
Its $H_v$ trace contains $(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)$ and $-H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot))$, of indefinite sign. There is no minimality assumption on $A$. Component bounds give $[\mathbf R_v]_l\lesssim_l\Lambda^2$. No individual estimate on $\partial_t^3 A$ is needed here.

For $S=\mathbf D^vY$, nullity gives $S(V,\cdot)=0$ and $\mathbf D^v_V V=0$. Commuting on a covector yields
$$
 (\mathbf D^v_VS)_{\alpha\beta}
 =-(S H_v S)_{\alpha\beta}
   -V^\rho V^\sigma(\mathbf R_v)_{\sigma\beta\rho\alpha}.
$$
**Minor objection, lines 274–276.** The two antisymmetries alone yield $(\mathbf R_v)_{\beta V\alpha V}$. The further equality to $(\mathbf R_v)_{\alpha V\beta V}$ uses exchange of the two pairs, immediate from (7.13). For a discriminating test the tensor $(dt\wedge dx^1)\otimes(dt\wedge dx^2)$ is skew in each pair but has distinct $1V2V$ and $2V1V$ entries at $V=\partial_t+\partial_3$. This tests the stated reason only. Adding “and pair symmetry from (7.13)” suffices. Both the identity and the traced Ricci sign in (7.14) are correct. The two positive connection terms in (7.15) come from the two lower slots of $S$.

Initially $S_{ij}=-\mathcal C A_{ij}$ and $S_{0j}=-\mathsf w^iS_{ij}$, $S_{00}=\mathsf w^i\mathsf w^jS_{ij}$. The affine equation divided by $V^0\simeq1$ yields on every segment from launch
$$
 |S(t)|\le C_1 K+C_1\int_{[t_*,t]_*}(\Lambda |S|+|S|^2)\,ds .
$$
Here $\int_I\Lambda^2=M\mathcal J\le K$. Under $|S|\le2C_1 K$ the added term is bounded by $C_1 K(2C_1D+4C_1^2dK)$, less than $C_1K/2$ for small $D$ if $K>0$. The zero case is flat. This bounds every component before any possible failure of inversion. Then $\partial Y=S+\mathcal C\partial^2 A$ gives $|\partial Y|+|\partial V|+|\partial W|\lesssim R$. The equation $\dot J_X=(\partial_x\mathsf w)J_X$ improves the differential bound to $e^{C\int_I R}-1\le1/4$. The preliminary uniform time continuity rules out failure of the strict $1/2$ condition even along initial points escaping to infinity. This gives both faces, and smooth inversion gives joint smoothness for $\eta\ne0$.

### Differentiation independent of the threshold

Differentiating the Hamilton–Jacobi equation gives $\mathcal L\partial_{\eta_i}\mathcal U=0$. Thus $\partial_\eta\mathcal U=x_*$, and differentiation at fixed time gives $\mathcal Z=J_X^{-1}$ in the stated index order. In particular $[\mathcal Z-I_3]_0\lesssim D$.

Write $X_s=M^{-1}\partial_x$, $P_s=\mathcal P_M^{-1}\partial_\eta$. For a product of $1$ to $l$ such derivatives on $Y_{\rm sp}$, remove one $P_s$ if possible and use $[\mathcal Z]_{l-1}$, otherwise remove one $X_s$ and use $[\partial Y]_{l-1}$. Composition gives (7.18), including $1/V^0$. A commutator on a field $G$ consequently costs at most
$$
 C_l(R+M/\mathcal P_M)\sum_{1\le|\sigma|\le l}|(X_s,P_s)^\sigma G|.
$$
The derivative on $G$ is always positive order and $dM/\mathcal P_M\le1$. The launch formulas differentiate to $[S]_l(t_*)\lesssim_l\Lambda(t_*)$ by (7.18) and Lemma 18, while $[\mathcal Z-I_3]_l(t_*)=0$. Write $R_1=R+M/\mathcal P_M$. Successively integrating (7.15) and (7.17) in either time direction gives the following bounds, with $A_l=[S]_l$ and $B_l=[\mathcal Z-I_3]_l$ locally in this display.
$$
\begin{aligned}
 A_l(t)&\lesssim_l\Lambda(t_*)+
   \int_{[t_*,t]_*}(R_1 A_l+R_1 K+\Lambda^2)\,ds,\\
 B_l(t)&\lesssim_l\int_{[t_*,t]_*}(R_1 B_l+R+R_1D)\,ds .
\end{aligned}
$$
In between these inequalities, (7.14) gives $[\partial Y]_l+[\partial V]_l+[\partial W]_l\lesssim_l R$. This supplies the highest derivative of $\partial_x\mathsf w$ in the second inequality. The commutator on the constant identity vanishes. Hence Gronwall gives $A_l\lesssim_l K$, $B_l\lesssim_l D$ without absorbing any $l$ dependent coefficient. Finally $\partial_{\eta_i}Y_0=-\mathcal Z_{ij}\mathsf w^j$ gives the unscaled derivative in (7.11) by composition. This order of estimates avoids a circular loss at $Md\gg1$.

## Section 7.3

For $|\eta|=1$, $L'_v=V$ is affine, $L_v=b_v V=T_v+N_v$ and $W=n_vL_v$ has time component one. The momentum estimate gives $|\nabla u|_{g_v}=1+O(E+D)=b_v^{-1}$. Spatial coarea gives
$$
 dV_{\mathbf g_v}=\varrho_v\,dt\,dx
 =n_v\,dt\,d\mu_{g_v}
 =n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}} .
$$
Contraction of a current with $du$ pairs it against $b_v^{-1}L_v$, leaving $n_v\,dt\,d\mu_{\gamma_{AB}}$ up to orientation. The section measure is uniformly comparable to Euclidean area by (7.7). The lapse and unit fields have first derivatives $O(R)$ by their formulas. In section directions the derivative of $b_v$ multiplying $V$ drops out, so $\chi_{AB}=b_vS(e_A,e_B)$. With $k_{ij}=-\mathbf g_v(\mathbf D^v_i T_v,\partial_j)$, $k_{ij}=-n_v\mathbf\Gamma^0_{v,ij}=O(\Lambda)$.

The explicit velocity is $O(E)$ close to $\zeta/|\zeta|$ through one momentum derivative on the annulus. At fixed $x$, $Y_{\rm sp}-\eta$ and its first label derivative are $O(D)$. This proves (7.20). In $\Psi_\epsilon=\epsilon\mathcal U(\epsilon\xi)$ the signs cancel under one $\xi$ derivative. Degree zero of $\mathcal Z$ gives (7.21). Both data are $x\cdot\xi$ and $(H_vd\Psi_\epsilon)^0=\epsilon\rho V^0$ at $\omega=\epsilon\xi/\rho$. Reversing the orientation of the conormal changes the oriented flux sign. Formula (7.19) uses the future unit-frequency choice. Restricting the family keeps the original launch and constants even when the restricted interval excludes $t_*$. A fresh choice of launch defines another solution.

## Lemma 20 and the final paragraphs

Differentiating $V$ gives $\partial_\alpha V=H_v S_{\alpha\cdot}-U_v A_{\alpha V}$. Therefore (2.5) yields
$$
 \partial_\alpha\mathcal C=S_{\alpha U_v}+a_v^2 A_{\alpha V}.
$$
This costs $O_l(R)$ in (7.10). A further unscaled label derivative costs $O_l(\mathcal P_M K+\Lambda)$ by (7.11) at orders $l+1$ and $l$. Since $M^2|h|+M|dh|\lesssim\Lambda$ and $(\mathcal P_M K+\Lambda)/M\lesssim E+D$, $c\,dh+h\,dc$ has the required unscaled $C^1_\omega$ bound.

From (7.15), $[\partial_t S]_l\lesssim_l MK+R^2$ by restoring the advection derivative. Differentiating (7.26) again has this cost except for $a_v^2V^\rho\partial_{\alpha\beta\rho}A$. All terms with a spatial index cost $O_l(M\Lambda)$ there. Only $(\alpha,\beta,\rho)=(0,0,0)$ remains. This proves the subtraction in (7.23) since $R^2\lesssim MR$.

The ambient null vector $\mathcal E_v V=\mathcal E_q V-Z(Vh)$ has normal coefficient $-a_qVh$ and tangential coordinates $V-U_q(Vh)$. Its pairing with $\mathcal E_q$ gives $du+c\,dh$. Thus the squared length of this covector for $H_q$ is $-a_q^2(Vh)^2$. Adding $h\,dc$ gives the cross term
$$
 2h\big(dc(V)-(Vh)dc(U_q)\big)
 =2h\big(a_v^2 A_{VV}-(Vh)dc(U_q)\big).
$$
Here $A_{VV}$ means coordinate contraction as specified at lines 244–245. Using $S(V,\cdot)=0$ before estimating eliminates the potentially excessive $\Lambda K/M^2$. The four principal terms cost $\Lambda^2/M^2$ times $O(1),O(1),O(R/M),O((R/M)^2)$ respectively.

For the wave operator the sum of the two height Hessians with coefficient $c$ has trace $c H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$ by the exact equation. The surviving terms have costs $K$, $\Lambda R/M$ and $\Lambda R/M+\Lambda(\Lambda+E^6)/M$ by (7.23) and Lemma 18. Thus (7.24)–(7.25) hold, including any fixed number of scaled angular derivatives by restriction to the sphere and the product rule. The term $E^6\Lambda/M$ integrates to at most $E^6 D/M$. There is no corresponding spatial differentiation of the entire high frequency error.

For $q=0$ the two phases are $x\cdot\xi-\epsilon(t-t_*)|\xi|$, $b_v=n_v=1$ and both errors vanish at every admissible tilt since $v=h=0$ and $\mathbf g_0=m$ in the chart. For the local parallel example at $p=0$, $dA$ and $dh$ are multiples of the same flat null covector. Hence $V=(1,\omega)$, $c=S=Vh=0$, in agreement with the exact profile equation and $Q=1$. This is a local identity. A nonconstant global plane profile would fail the spatial Sobolev hypothesis, and local agreement of $F$ alone would not imply exact agreement of a nonlocal cutoff.

At launch $\Phi_\epsilon=x\cdot\xi+\epsilon\rho hc$ with all coefficients evaluated there. The $C^1_\omega$ bound on $d(hc)$ controls $\partial_\xi\partial_x(\Phi_\epsilon-\Psi_\epsilon)$ by $C\Lambda/M$ since $\rho\partial_\xi\omega$ is bounded. Also $(H_q d\Phi_\epsilon)^0=\epsilon\rho(V^0+O(\Lambda/M))$ since $q-v=dh$. For both signs the scalar chain rule gives, at $\omega=\epsilon\xi/\rho$,
$$
 e^{-{\rm i}\Phi_\epsilon}\square_{\mathbf g} e^{{\rm i}\Phi_\epsilon}
   =-\rho^2 H_q(d\widetilde u,d\widetilde u)
     +{\rm i}\epsilon\rho\,\square_{\mathbf g}\widetilde u .
$$
Thus lines 556–570 are justified. The estimates do not turn $\widetilde u$ into a null foliation for $\mathbf g_q$, nor require $\lambda\|h\|_\infty$ small.

## First outstanding implication beyond §7

From (7.25) the integrated scalar costs after division by $\lambda$ for $\rho\simeq\lambda$ are bounded by $C(D+\lambda\mathcal J/M)$, using $dK\lesssim D$ and $\int_I\Lambda R/M\lesssim\mathcal J$. For the actual superposition in `introduction.tex` lines 145–155, one still needs
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \lesssim (D+\lambda\mathcal J/M)
       \left(\sum_{\epsilon=\pm1}\|f_\epsilon\|_{L^2_\xi}^2\right)^{1/2}
$$
on the designated small pieces of (1.9), with the entire spatial output. The scalar bounds alone do not justify that passage. A test for the next argument is to prove the fixed-time $L^2_\xi\to L^2_x$ estimate for the two actual amplitudes with the respective costs of (7.25) and the corrected phase, uniformly also when $\lambda h$ is large. No operator, data inversion, dispersive or well-posedness conclusion is certified here.

## Frozen inputs

TeX paths are relative to `review/2026-12-26-publication-05-submitted/`. The style path is relative to `tms-3d-lower/`. Digests are SHA-256 of the file bytes.

| File | SHA-256 |
| --- | --- |
| `main.tex` | `BE83308FFF880116CE62BF560BE64195AA52DB7243E678AABCEDAC362AF19F61` |
| `references.tex` | `8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0` |
| `sections/energy.tex` | `64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A` |
| `sections/geometry.tex` | `13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596` |
| `sections/introduction.tex` | `69302F79E927AA696F760880B59F3939C16B79FFD1F29ADC6E01FDDA8FFE81C7` |
| `sections/propagation.tex` | `45392886B5482E7221304B1301B251859432B79A8C92C3499C1AA18DEADAC8F6` |
| `sections/rays.tex` | `B4B9A3F5E1E077AB276E9E0B71940D3D15EF6448485AEAC04AEB3DDF5205E10B` |
| `sections/reconstruction.tex` | `49DC7541BDA3ABCC341A08F514CEA27F4C600031BEBF4C3BF44216A98D775C29` |
| `sections/sources.tex` | `F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8` |
| `sections/theorem.tex` | `7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF` |
| `sections/traces.tex` | `651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6` |
| `../tex/krs.sty` | `96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0` |
