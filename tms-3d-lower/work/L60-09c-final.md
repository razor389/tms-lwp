# L60-09c · Independent review of the final amendments

27 December 2026

**Finding.** All six changes in the five files below are supported within the scope of the article. I found no unsupported inference introduced by the amendments and no conflict with the unchanged arguments they use. This review covers the differences and their dependencies. It does not certify the full strict theorem or establish existence at equality.

I compared all 23 files in the two snapshots. For each `main.tex` I replaced each `\input{path}` with the full UTF-8 text of `path.tex`, preserving the included final newline and using LF throughout. The resulting SHA-256 values are

- Final · `CBE73A55E8C070E8A7184730099CFBBB3BADDBB88FFEE30912CF27BC7DD00D51`
- Submitted · `62012DD23672170E5532058FFF752CA7A541CEC7F3BB3951C220B0DE99D17539`

The mathematical inputs were the article, the shared notation package and ordinary analysis. Line numbers below refer to the named files. The table gives raw file hashes.

## Abstract and §1 · Uniqueness

**Both changes supported.** “Additional” retains the local $L^\infty_\tau H^{5/3}_z$ hypothesis on $P^1=d_X\phi^1$ and the locally uniform positive timelike margin through included faces. One solution must still have order $r>5/3$. The comparison does not assert uniqueness between arbitrary pairs at equality.

I checked for an implicit use of $\mathcal I(P^1,J)$ or of a weighted trace of $P^1$. In §2, writing $P^1=(v,w')$, the distributional equation and mixed derivatives give
$$
 \partial_\tau(-v/\sqrt Q,w')=
 (-\operatorname{div}_z(w'/\sqrt Q),\partial_zv)
 \in L^\infty_{\tau,\mathrm{loc}}L^2_{z,\mathrm{loc}}.
$$
On the bounded timelike range inversion recovers continuous $L^2$ traces. Interpolation at any $3/2<\sigma<5/3$ gives joint continuity. The right side is then continuous in local $L^2$, so differentiating the inverse supplies the time derivative needed for spatial smoothing, also one-sidedly.

In §§16–17 plane subtraction gains $R^{1/6}$ at the lower order, plus the center oscillation tending to zero. The comparison radius may depend on both solutions. For the smoothing error the two $L^4$ differences gain $2^{-2(11/12)j}$ together. For the lower differentiated input $k\le l$, the $L^2,L^3$ product costs
$m_km_l2^{-2k/3-7l/6}$ up to the slope factors, where $m_k=\min(1,2^{k-j})$. Summing $k\le l\le j$ gives $O(2^{-2j}\sum_{l\le j}2^{l/6})$. For $l>j$, summing first in $k$ gives $O(2^{-2j/3}\sum_{l>j}2^{-7l/6})$. Both are $O(2^{-11j/6})$, including returns to the ball. The error has zero spatial rows, so the local negative norm admits the global error bound.

On $D(a)\le2^{-\theta j}$ the reflected difference has weighted blocks through $\sigma_1j$ bounded by
$\lesssim\sqrt{1+j}\,2^{(8\sigma_1/3-\theta)j}=o(1)$.
Above that range the middle weight is bounded, and spatial smoothing controls the last weight. The reference trace uses $r>5/3$. Thus the weighted short evolutions and their spacetime bounds apply to smooth launches. The smooth cone argument uses $T$, $L=T+N$ and a nonnegative side flux for both time directions. Its Hessian bound is used for smooth agreement only. Starting from $D(0)=0$, the short comparison gives
$$
 D(a)\le a_* C_4^{1+(1+j)a_*}2^{-11j/6}=o(2^{-\theta j})
 \quad\text{if}\quad a_*\log_2 C_4<11/6-\theta .
$$
The strict inequality precludes first contact. Restriction to interior balls and $L^2$ convergence of convolution give equality, then continuity gives the faces. §§18–19 apply this on compact cones, with initial heights fixing the additive constant. No global competitor norm enters.

## §1 · Cutoff and prescription of data

**Both changes supported.** In the slice-preserving chart $t=n_p\tau$, use the normalized spatial Fourier variables, Lebesgue $dx,d\xi$ and the real smooth radial profile fixed in §9. For an optical piece of length $d$ the ray parameter is $D=\sqrt{U\mathcal V}$ and $M(1+Md)/\lambda=M/\lambda+U\le2$ for $U\le1$. The full source bound in §9 is $(D+\mathcal V)\|f\|_2$ up to a profile-dependent constant. The prescription uses smallness **after fixing the band and profile**, specifically $\eta_*=C_\vartheta(E+D)\le\min(1,b_0)^2$.

Let $\Pi_2$ be the sharp spatial projection of the two rows to $b_0\le|\xi|/\lambda\le b_1$. The two sign columns of the leading amplitudes are $\vartheta(1,\epsilon|\xi|/\lambda)^T$. In the product with the adjoint each sign pairs with itself. The off-diagonal entries cancel after the smooth multiplier comparison of §8. Since $\vartheta=1$ on the band, on $\operatorname{ran}\Pi_2$ one obtains
$$
 \mathcal G_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2
 =2\operatorname{diag}(1,|D_x|^2/\lambda^2)+R_s,\qquad
 \|R_s\|\le\eta_* .
$$
Hence $\mathcal G_s\ge\min(1,b_0)^2 I$. For every $s$ in the closed piece and every band pair $d_s=(\lambda w_0,\mathrm i w_1)$ in $L^2$, choose $f_s=\mathcal A_s^*\Pi_2\mathcal G_s^{-1}d_s$. This gives $\Pi_2\mathcal A_s f_s=d_s$. The phases stay fixed while $f_s$ may depend on the time and target. The antipodal sign exchange with conjugation gives reality for real data. The complementary spatial output can persist and is charged in §11.

As a test take any allowed plane with $q=0$. The phases reduce to $x\cdot\xi-\epsilon(t-t_*)|\xi|$. If the profile vanished on a subband, data there would be unreachable. Even with the plateau, bounded input norm cannot reach arbitrarily large data. The amendments address both tests. There is no uniform inversion asserted as $b_0\downarrow0$.

## §7 · Launch and energy times

**Supported.** The face in §6 and the envelope in §12 may be fixed at $t_0$ throughout. The optical $t_*$ is the $t_D$ of §1, chosen separately on each piece $I$ by $d\Lambda(t_*)^2\le2\int_I\Lambda^2$. It is common to all rays and both signs. The zero integral case allows every interior time. With $K=\Lambda(t_*)+M\mathcal J$ in §7 one gets $dK\le\sqrt2D+D^2$, as needed in both directions of the Hessian estimate. A peak of $\Lambda$ at a face need not satisfy the averaging bound. §§8–11 retain the original launch and parameters on restrictions, even when the later prescription time $s$ is a face. The energy estimate for the remainder can start at $s$.

## §12 · Fixed list of exponents and profiles

**Supported.** The finite list is chosen before taking common thresholds for §11. It includes the smooth annular profile $\chi(\eta)-\chi(2\eta)$ of $P_j$ for $j\ge1$. Only the output carries $\Pi$, with unrestricted frequencies for the locally $C^1$ one-form $G$ of finite $\mathcal E_K(G)$. Both choices of $L_I$ decrease on restriction by their definitions.

For $d_I'=|S'\cap I|$, $\sum_I d_I'=d'$ even for disconnected observations. Sum squares at $p_t=2$ and $p_t$-th powers at $p_t>2$. The two numerical bounds are
$$
 \sum_I\log(1+\lambda d_I')\le N\log(1+\lambda d'/N),\qquad
 \sum_I\min(1,\lambda d_I')\le\min(N,\lambda d').
$$
They include $d'=0$. Equal observed lengths saturate the first bound. For $a=1/p_t<1/2$ on the list, optimizing the partition gives $\lambda^{7a/3}d^{a/3}$ for $\lambda d\ge1$ and $\lambda^{3a}d^a$ below it. The ball costs $d^a$ by Bernstein. §12 obtains the continuous range $a\le3\gamma/7$ by interpolation from $9/28$ and the energy bound. The six shifted reciprocals in §14 are exactly $7,8,9,11,12,13$ divided by $28$. The short comparison in §16 also uses the listed exponent two. No passage to a family of thresholds uniform as $p_t\downarrow2$ is needed.

## Inputs

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Submitted main](../review/2026-12-27-publication-18-submitted/main.tex) | Abstract 21–38, input order 41–63 | 2C017AF26A8E |
| [Final main](../review/2026-12-27-publication-18-final/main.tex) | Abstract 21–38, input order 41–63 | 49AAF1492E3A |
| [Submitted theorem](../review/2026-12-27-publication-18-submitted/sections/theorem.tex) | §1 lines 80–85 | 865276B71319 |
| [Final theorem](../review/2026-12-27-publication-18-final/sections/theorem.tex) | §1 lines 29–101 | A8DBA564D826 |
| [Submitted outline](../review/2026-12-27-publication-18-submitted/sections/introduction.tex) | §1 lines 161–178 | 056AA8816982 |
| [Final outline](../review/2026-12-27-publication-18-final/sections/introduction.tex) | §1 lines 91–123, 146–229, 246–261 | 881A23000B04 |
| [Submitted rays](../review/2026-12-27-publication-18-submitted/sections/rays.tex) | §7 lines 77–96 | BCADC91BEE7B |
| [Final rays](../review/2026-12-27-publication-18-final/sections/rays.tex) | §7 lines 23–113, 134–180, 269–321, 444–574 | 36363F623BD7 |
| [Submitted counting](../review/2026-12-27-publication-18-submitted/sections/counting.tex) | §12 lines 170–195 | 0EC746C5CD44 |
| [Final counting](../review/2026-12-27-publication-18-final/sections/counting.tex) | §12 lines 51–106, 165–253, 285–304 | E258BF827390 |
| [Geometry](../review/2026-12-27-publication-18-final/sections/geometry.tex) | §2 lines 21–78, 103–115, 156–162 | 13622645D624 |
| [Traces](../review/2026-12-27-publication-18-final/sections/traces.tex) | §2 lines 7–57 | 651A0D6CA847 |
| [Energy](../review/2026-12-27-publication-18-final/sections/energy.tex) | §3 lines 12–45 | 64824FCC7B06 |
| [Sources](../review/2026-12-27-publication-18-final/sections/sources.tex) | §4 lines 294–302 | F56409F9D2C0 |
| [Propagation](../review/2026-12-27-publication-18-final/sections/propagation.tex) | §6 lines 12–45, 590–630 | 45392886B548 |
| [Operators](../review/2026-12-27-publication-18-final/sections/operators.tex) | §8 lines 12–96, 402–427 | DFD0B9C1B80E |
| [Waves](../review/2026-12-27-publication-18-final/sections/waves.tex) | §9 lines 3–79, 152–178, 180–281 | 5A7BA2934920 |
| [Dispersion](../review/2026-12-27-publication-18-final/sections/dispersion.tex) | §10 lines 3–13, 141–230, 275–280 | 6EC186B24448 |
| [Transfer](../review/2026-12-27-publication-18-final/sections/transfer.tex) | §11 lines 12–61, 385–489, 537–550, 643–658 | 81FD964BEF0F |
| [Comparison](../review/2026-12-27-publication-18-final/sections/comparison.tex) | §14 lines 40–136, 216–233 | 19407752ACB0 |
| [Completion](../review/2026-12-27-publication-18-final/sections/completion.tex) | §15 lines 42–93 | 61C5D5860187 |
| [Short evolution](../review/2026-12-27-publication-18-final/sections/short.tex) | §16 lines 15–189, 218–271, 298–350 | B8DE50AA7F2C |
| [Cones](../review/2026-12-27-publication-18-final/sections/cones.tex) | §17 lines 11–63, 65–187, 189–416 | 853F372CE3E7 |
| [Assembly](../review/2026-12-27-publication-18-final/sections/assembly.tex) | §18 lines 138–176 | 93D1647589AA |
| [Flow](../review/2026-12-27-publication-18-final/sections/flow.tex) | §19 lines 59–68, 185–219 | A80940747C9A |
| [Shared KRS style](../../tex/krs.sty) | Graph and frame macros, theorem counters | 96D39B73944D |
