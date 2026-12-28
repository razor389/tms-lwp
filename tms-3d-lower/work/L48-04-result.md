# L48-04 · Matching the Cauchy data and estimating the wave error

26 December 2026 · [Card](L48.md) · [Final §9](../review/2026-12-26-publication-07-final/sections/waves.tex) · [Edition 07](../review/2026-12-26-publication-07.html) · [Provenance](../notes/publication-provenance.md)

**Disposition.** Accept Proposition 22, Lemma 23 and (9.10) on the stated graph. The [trace calculation](L48-01-traces.md), [forcing calculation](L48-02-forcing.md) and [independent article reading](L48-03-article.md) agree. Two editorial clarifications were checked against the submission. No local mathematical objection remains. This is the first comparison estimate used in the later transfer. The observation estimate is still needed.

## Quantifiers and normalization

Use the smooth exact graph of (2.10) in $y=C_pX$, $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$, $0<|J|\le1$, $5/3\le 1+\gamma\le7/4$, $E=\sup_J\|q\|_{H^{1+\gamma}}$. Keep the physical foliation. Let $I\subseteq J$ be closed of length $d>0$, $M=2^k\ge1$, $\lambda=2^j\ge\max(2,M)$ with $M(1+Md)\le C_0\lambda$. Use $D^2=Md\mathcal J$, the original $K,R$ of (7.5), and one common $t_*\in I^\circ$ with $d\Lambda(t_*)^2\le 2M\mathcal J$. Assume $E,D$ sufficiently small. All constants allow the plane family, $C_0$, the fixed profiles and the band, uniformly through both faces, all scales, signs, admissible anchors and higher graph norms. The smallness of $\mathcal V=(\lambda/M)\mathcal J$ and of $\mathcal I(q,I)$ is reserved for subsequent steps.

For the direct sum of two complex $L^2(d\xi)$ spaces use (9.1), with physical rows in $L^2(dx)$ and a real smooth radial profile $\vartheta$ of compact annular support, equal to one on $0<b_0\le|\xi|/\lambda\le b_1$, $b_0<b_1$. The two conclusions for general inputs are
$$
 \begin{aligned}
 \sup_{t\in I}\|\mathcal B_t f\|_2&\lesssim_\vartheta\|f\|_2,\qquad
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \lesssim_\vartheta(D+\mathcal V)\|f\|_2,\\
 \sup_{t\in I}\|\mathcal B_t\mathcal A_t^*
               -\mathcal M(D_x/\lambda)\|_{2\to2}
 &\le\eta_*=C_\vartheta(E+D).
 \end{aligned}
$$
They include the ball and all spatial returns. For prescribed sharp band data at any $s\in I$, set $\beta_0=\min(1,b_0)$, $D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on the band. Under $\eta_*\le\beta_0^2$, (9.9) matches both projected traces and all three spatial derivatives with input norm at most $\beta_0^{-1}\|d_s\|_2$ and off-band norm at most $\eta_*\|D_0^{-2}d_s\|_2$. This uses a single lift at $s$. The profile is smooth at both edges. Restrictions keep the same family.

## Calculations and decisions

1. Section 9 differentiates the exact exponential before estimating it. The replacement (9.4) changes the amplitude only. The fixed-time column bound applies to the smooth factors, with $h,dh$ acting on the left. Pair equal signs by the direct sum and use the third bound of (8.6) on each smooth profile. Odd entries cancel in the sum of the two resulting multipliers. Opposite signs in a single paired kernel have no role.
2. With $\eta=\epsilon\xi/\lambda$ the phase is $\epsilon\lambda\widetilde{\mathcal U}$. The two homogeneous errors already carry the radial powers. The eight smooth factors in L48-02 cost $1,\Lambda,R,R^2,K,R,MR,1$ before the exterior coefficients. Contract $d\mathcal C(V)$ first and extract $H_q,U_q,a_q,h,dh$ and $\partial_t^3 A$ as needed. The latter costs $O(M(\Lambda+E^6))$ and the term involving $E^6$ costs $O(E^6D/M)$ after integration. Estimating $\lambda\Lambda K/M^2$ pointwise by the target in (9.7) would fail on the scalar budgets of L48-02. Likewise no uniform ninth derivative of the height tail is assumed. These are tests of two possible proof steps. The stronger time refinements of [L22](L22-04-result.md) are unnecessary for (9.10).
3. After the source bound use Lemma 4 on $d\psi_f$ to obtain continuity, with the full source and zero curl. This avoids any need for a quantitative modulus of the rows. For the projected inverse, $2D_0^2+R_s\ge\beta_0^2 I$ and $\|D_0^{-2}R_s\|\le1$. The weighted inequality follows by left multiplication, without moving the error across the weight. Minimum norm and the sign-frequency involution preserve real data. The affine test in L48-03 requires both signs and inner-band dependence. Concentrating the time budget distinguishes the admissible launch from the arbitrary trace time.
4. For [the transfer](../tex/transfer.tex) at eq:trf-curl through eq:trf-absorb take $b_0=a<1/4$, $b_1=b'>4$. The bound on $\|d_s\|_2$ costs $Ca^{-1}E_G(P)$, so the label and complementary costs are at most $Ca^{-2}E_G(P)$ and $C\eta_*a^{-3}E_G(P)$. The transverse curl error is paid before lifting, with $4/(a\lambda|P|)\le4$ on the long pieces. This keeps the source coefficient independent of the band. The source subdivision count is chosen before the band and the small thresholds. The original wave error on $I$ suffices. The later absorption must still be proved in §11.
5. The paper-only reader verified (9.1)–(9.10) and requested the Fourier convention at the first multiplier in §8 and the mass in the continuity argument of §9. Both changes are in the final source and the reader checked them separately. There is no other change from the submission.

## Versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L48.md) | Both traces and forcing | 786F65362912 |
| [Trace](L48-01-traces.md) | Exact rows, inverse, downstream use | 49D71DD9F318 |
| [Forcing](L48-02-forcing.md) | Smooth factors, sum, comparison | A6919971781C |
| [Article audit](L48-03-article.md) | 14 sources and two final edits | 0B3A2486F25C |
| [Submission](../review/2026-12-26-publication-07-submitted/sections/waves.tex) | Proposition 22 and Lemma 23 | C76C1BF497D3 |
| [Final §8](../review/2026-12-26-publication-07-final/sections/operators.tex) | Fourier sign | 399F9EAFDD49 |
| [Final §9](../review/2026-12-26-publication-07-final/sections/waves.tex) | Finite mass | 0C67AF3D07AC |
| [Master](../review/2026-12-26-publication-07-final/main.tex) | Nine sections | FF0961225333 |
| [Introduction](../review/2026-12-26-publication-07-final/sections/introduction.tex) | Draft status | 5F2C8B601103 |
| [Offline text](../review/2026-12-26-publication-07.html) | MathML | 4B7A3DBC623D |
| [Next card](L49.md) | Angular sublevels and observation | 7426042EF03F |

Assembled TeX 4BFBB110B019, 1741 formulas, 212 labels and seven bibliography entries. Native compilation and layout, §§10–19 and global proof review are outstanding. No new external result has been imported.

## First missing implication

For $S_0=|t-s|+|x-y|>0$ and $\nu\ge1/\lambda$, impose the additional fixed bound $\mathcal V\le C_1$. The first distinct-time target is
$$
 |\{\omega\in\mathbb S^2:
 |\widetilde u(t,x,\omega)-\widetilde u(s,y,\omega)|\le\nu\}|
 \stackrel{?}{\lesssim}_{C_1}\min(1,\nu/S_0).
$$
Test the transported coarse chord with the correction in angular $C^1$ before using the additional displacement of L23. The logarithm in the following $TT^*$ estimate must be retained.
