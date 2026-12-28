# L49-04 · Dispersion on an optical interval

26 December 2026 · [Card](L49.md) · [Final §10](../review/2026-12-26-publication-08-final/sections/dispersion.tex) · [Offline edition](../review/2026-12-26-publication-08.html) · [Provenance](../notes/publication-provenance.md)

**Verdict.** Accept Lemma 24 and Proposition 25 from the earlier statements of the unified paper. The [angular derivation](L49-01-angular.md), [operator derivation](L49-02-observation.md) and [article-only review](L49-03-article.md) agree. The reader's one scope objection was resolved in the introduction. There is no local proof objection left in §10. The article remains partial.

## Statement and reconciliation

Retain the smooth exact graph (2.10) with $q=dF\in C(J,H^\infty)$, $|p|\le A_1$, $Q_p\ge q_1>0$, $5/3\le r=1+\gamma\le7/4$, $0<|J|\le1$. Use the plane chart preserving the time slices, positive component norms, $dx,dt$ and $d\xi$. Take closed $I\subseteq J$ of length $d>0$, $M=2^k\ge1$, $\lambda=2^j\ge\max(2,M)$, $M(1+Md)\le C_0\lambda$. Require $E,D$ sufficiently small, $D^2=Md\mathcal J_k(I)$, and also $\mathcal V=(\lambda/M)\mathcal J_k(I)\le C_1$ for fixed $C_1$. Keep the same admissible interior $t_*$ through restrictions, both signs and both time orders. Take the real smooth radial annular profile of §9. Constants allow the plane family, profiles, $C_0,C_1$ and the exponent. They are uniform in higher graph norms, scale, anchor and time set.

For $S_0=|t-s|+|x-y|>0$ and $\nu\ge\lambda^{-1}$ the surface area in (10.2) is $O(\min(1,\nu/S_0))$. For all measurable $S'\subseteq I$ of length $d'$ the five rows of (9.1) together have
$$
 \|\mathcal B_t f\|_{L^{p_t}_{S'}L^{p_x}_x}\lesssim W_{p_t}(d')\|f\|_2,
 \qquad 2\le p_t<\infty,\quad 1/p_t+1/p_x=1/2 ,
$$
where $W_2=\lambda\sqrt{\log(1+\lambda d')}$ and $W_{p_t}=\lambda^{2/p_t}\min(1,(\lambda d')^{1/p_t})$ for $p_t>2$. This is a homogeneous estimate with every spatial output.

1. From the ray proposition and (7.20) the terminal flow in a unit direction has $X_s=x-\tau\omega+O_{C^1}((E+D)\tau)$. The label is transported on this ray. The correction to its event difference is $O(S_0 e_{st})$ from one angular derivative of $d(hc)$. For $|x-y|\ge\tau/2$ the normalization of $x-y+r_1(\omega)$ is contractive. The resulting meridians give (10.5) on the strip. For $\tau/2\le |x-y|<2\tau$ the discarded area costs $O((\nu/S_0)^2+e_{st}^2)$ with $\lambda S_0 e_{st}^2\le3\mathcal V$. Clipping the phase difference uses its sign of derivative only on the retained strip. Far from the cone both poles are excluded there. Equal times and coincidence are handled separately. No second displacement is needed at this budget.
2. Radial integration uses the actual column of amplitudes, conjugating the second event and preserving surface area for the antipodal label. The angular sum gives (10.8). Opposite signs can have identical scalar phases at $x=y$, $t+s=2t_*$ on the plane. Sum the observations after the separate equal-sign estimates. There is no assertion about a comparison after changing the optical family.
3. For $p_t=2$ the path selection precedes the finite maximum limit. The flat lower checks in L49-02 and L49-03 recover the logarithm for a full radial scalar row on arbitrarily long intervals in wavelength units. In the latter test the limit of the expected radial integrand from the forward pole has real factor $1/(1+z^2)$, and the backward term oscillates away. L49-01 retains the [tilted failure](L23-01-cone.md) without the forcing restriction and the [corrected parallel calculation](L23-04-result.md), where the correction coefficient on a tilt need not vanish. These tests concern specific estimates. They leave the unweighted well-posedness question open.
4. For $p_t>2$ the two spatial bounds on the product with its adjoint yield $\lambda^{4/p_t}|t-s|^{-2/p_t}$ by grouping the two spatial levels by their sum. For the time levels use $p_t'(2-2/p_t)=2$ and the geometric factor in (10.10). The short set bound follows from the frequency volume and (9.2). The input to these sums for each sign is the full $L^2(d\xi)$ launch.
5. In [L24](../tex/transfer.tex) the cost per cell $\lambda^{3/p_t}\min(d',\lambda^{-1})^{1/p_t}$ is at most $C W_{p_t}(d')$, using $\log(1+x)\gtrsim\min(x,1)$ at two. The square of the mixed norm on a cover is bounded by the sum of squares by $p_t\ge2$. The cost is monotone under restrictions. These are the required interfaces for eq:trf-onepiece, eq:trf-comparison and eq:trf-absorb. L49-02 checks the first two rows of L25 eq:cnt-times, the $1/3$ choice and the ordinary $i/28$ choices with $i=7,8,9,11,12,13$ for L26 and L28. No Lorentz refinement, arbitrary measures or masks are needed for these applications. This checks the choice of norms only.
6. The referee flagged “each optical interval” in the submitted introductory status paragraph. The separate (10.1) need not follow from the scale condition as $\lambda$ increases. The [amendment](../review/2026-12-26-publication-08-final/sections/introduction.tex) specifies the extra condition explicitly. The referee confirmed that change against the live source. All other inputs match the submission byte for byte.

## Boundary and versions

The slope estimate in the proof outline still needs [L50](L50.md), beginning with L24 eq:trf-recovery for $\Pi G$ on each half, then the comparison for $V_j$ with $W_{p_t}(d')D_j(K)$. Neither this transfer nor the L51 count follows from (10.7) alone. The review takes earlier statements as inputs. Full integration, global audit and native layout are pending. No native TeX engine was found. The assembled source prefix is 398B01E1908F. Edition 08 has fourteen TeX inputs, 1902 formula annotations, 227 labels and seven bibliography entries.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Previous review](L48-04-result.md) | (9.1)–(9.10) | 159D9CA6233F |
| [Earlier result](L23-04-result.md) | Angular and operator estimates | 91E7844DABE3 |
| [Transfer](L24-04-result.md) | (1)–(2) | 6702CFAA3A60 |
| [Angular derivation](L49-01-angular.md) | (1)–(7) and tests | 88DBC11793AC |
| [Operator derivation](L49-02-observation.md) | (1)–(7) and time norms | 735C6D346F84 |
| [Article-only review](L49-03-article.md) | §10 and separate introduction check | 41186D46B457 |
| [Submitted section](../review/2026-12-26-publication-08-submitted/sections/dispersion.tex) | (10.1)–(10.10) | 6EC186B24448 |
| [Final introduction](../review/2026-12-26-publication-08-final/sections/introduction.tex) | Closing paragraph | 7C048040C8E2 |
| [Reading copy](../review/2026-12-26-publication-08.html) | MathML reading copy | AE37162C160C |
