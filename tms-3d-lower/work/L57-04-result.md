# L57-04 · Construction and physical estimates

27 December 2026 · [Card](L57.md) · [Article §18](../publication/sections/assembly.tex) · [Offline edition](../review/2026-12-27-publication-16.html) · [Lattice](L57-01-lattice.md) · [Physical estimates](L57-02-physical.md) · [Article-only referee](L57-03-article.md) · [Next](L58.md)

**Verdict.** Accept Proposition 47, Lemmas 48–49, (18.1)–(18.14) and the closing scope of §1 under the integrated article inputs. The reviewer found no unsupported step there. The 22 submitted TeX files are unchanged. This section review assumes the earlier results at their stated hypotheses. Both end-to-end reviews are outstanding.

## Exact reach

For the real data of (1.4) let $a=s-1$, $r=\min(a,7/4)>5/3$, $\Delta=r-5/3$. Use the full physical slope $G=(\phi_1,\partial_z\phi_0)$ with $\|G\|_{H^r}\le M$ and $Q(G)\ge q_0>0$. For all dyadic $0<R\le R_*\le1/2$, $R_*$ depending only on $M,q_0,r$ and fixed profiles, put $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$. On $J=[-R/2,R/2]$ the constructed graph has the time regularity of Theorem 1 and $Q(P)\ge3q_0/4$. For $b=r,a$ and every nondegenerate closed subinterval $K$ of $J$,
$$
 \begin{aligned}
 \|P\|_{X_b(J)}+\|\partial_XP\|_{X_{b-1}(J)}&\lesssim_b D_b,\\
 \|\phi\|_{X_s(J)}&\lesssim_a\|P_0\phi_0\|_2+D_a,\\
 \mathcal I(P,K)&\lesssim |K|^{2r-3}D_r^2 .
 \end{aligned}
$$
Constants may use the parameters of $R_*$ and the indicated order. This proves (1.5) at $T_*=R_*/2$. Uniqueness includes distributional competitors with identical data, a locally uniform positive margin and locally $L^\infty_\tau H^{5/3}_z$ slopes up to included faces. No observation bound is required of them.

## Calculations and dispositions

1. L57-01 bounds the sampled terms at input block $l$ by paying $2^{3l/2}$ before the data weight. The article proves the same square sum by local Sobolev embedding after a separate cutoff estimate. Direct integration from the center controls the undifferentiated height. For the differentiated height multiplying $\partial_y\chi_*$ one needs at most $\lceil b\rceil-1$ derivatives of the slope. Thus the hypothesis (2) in L57-02 holds also at arbitrary high nonintegral order. The paper-only review checks the full range of the article proof. The low, broad velocity test forces the inhomogeneous term for the lattice, while a shrinking pulse attains the individual perturbation power $R^{r-3/2}$. The trace test at $b=3/2$ is outside the theorem.
2. Use $\sup_i e_i\le c\Delta^{3/4}$, compatible with the threshold of Proposition 41 and the sixth-power observation. The negative shift in the initial velocity and positive shift in the recovered derivative are inverse operations. The weak test contributes $R^3/\sqrt{Q_p}$ after taking the matrix into the flux. The tilted null wave in the review tests this sign. A fixed support of radius $5R/4$ leaves room for a cone with base radius $5R/8$ even at either end. Equality on arbitrary overlaps uses a strict radius at each point. Apply Proposition 44 locally to identify the heights including constants.
3. L57-02 uses bounded overlap before projecting and two different mixed norms. With $\alpha=1/p_t+3/p_x$ the weighted bound from one input has factor
$$
 2^{bj}R^\alpha\min(1,2^{d(k+l-j)})
 =R^{\alpha-b}2^{bl}\omega_{b,d}(j-k-l).
$$
This covers the ball, all returns, the combined sum and the separate product norms. The referee's disjoint time bursts preclude replacing the outer sum of suprema by the supremum of a sum. Only the full derivative identity cancels the derivatives of the partition. The sums over omitted indices in (18.13) estimate the two families separately.
4. The observation costs $R^0$ at order $1/2$. For $H=|K|/R$, $|K_i|=n_{p_i}H$, the plane costs $H|p_i|^2$. The positive gap $1+6\Delta-(2r-3)=2/3+4\Delta$ permits the same $H^{2r-3}$ for both chart terms. The power of $R$ cancels against (18.3). Interval estimates include both signs of time and intervals across zero. The physical height is recovered from the velocity on the ball, with annular inversion elsewhere. Separate global square sums of affine heights are unnecessary.

## First remaining assertion in the article

Theorem 1, lines 75–76 of theorem.tex, requires for physical data converging in $H^s\times H^a$
$$
 \|[P]\|_{X_a(J)}+\|\partial_X[P]\|_{X_{a-1}(J)}
 +\mathcal I([P],J)^{1/2}+\|[\phi]\|_{X_s(J)}\longrightarrow0 .
$$
The fixed-plane result in §15 alone gives no varying-plane conclusion. The referee isolated the finite cell problem. [L58](L58.md) tests a new compatible extension for the sequence using the limit planes, as suggested by L57-02. It must also prove persistence at the original lower threshold, the flow law, continuity and (1.6).

## Version record

Edition 16 has assembled prefix 62441CAEC8DB, 22 TeX files, 49 numbered statements, 3943 formulas, 423 labels and seven references. No new paper imports. Native compilation and page checks remain outstanding.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Previous article verdict](L56-04-result.md) | §17 | F3E1DC7BCA1B |
| [Physical construction](L34-04-result.md) | strict branch | 36FEE1B06EA5 |
| [Standalone argument](../tex/assembly.tex) | §§1–2,4–7 | A0A8C1491A0F |
| [Lattice calculation](L57-01-lattice.md) | (1)–(5) | 718E183F9DBD |
| [Physical estimates](L57-02-physical.md) | (1)–(12) with (2) supplied above | 97EE03E324C5 |
| [Fresh article review](L57-03-article.md) | §18 and scope of §1 | 2FB0C34AC804 |
| [Submitted section](../review/2026-12-27-publication-16-submitted/sections/assembly.tex) | §18 | 93D1647589AA |
| [Final introduction](../review/2026-12-27-publication-16-final/sections/introduction.tex) | closing status | 74CA6B80E26A |
| [Final section](../review/2026-12-27-publication-16-final/sections/assembly.tex) | §18 | 93D1647589AA |
| [Offline copy](../review/2026-12-27-publication-16.html) | complete edition 16 | DD115750F40D |
