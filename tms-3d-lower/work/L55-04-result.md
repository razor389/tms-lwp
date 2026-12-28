# L55-04 · Smoothing errors and short smooth evolutions

27 December 2026 · [Card](L55.md) · [Integrated §16](../publication/sections/short.tex) · [Offline edition](../review/2026-12-27-publication-14.html) · [Residual](L55-01-residual.md) · [Short flow](L55-02-window.md) · [Paper-only review](L55-03-article.md) · [Next](L56.md)

**Verdict.** Accept Lemma 42, (16.1)–(16.9), Proposition 43, (16.10)–(16.13), the physical restart and the closing description of scope in §1 on the stated paper inputs. The fresh referee found no substantive objection. All 20 submitted TeX files are unchanged. The review covers the use of earlier estimates here. Their global composition still needs independent review.

## Precise conclusions

Use $|p|\le A_1$, $Q_p\ge q_1>0$, $j\ge2$, $\eta=2^{-j}$ and $dz$ on physical slices. For a fixed nonnegative smooth kernel supported in the unit ball, of integral one, let $S$ denote its spatial smoothing at scale $\eta$. On one slice take $e=\|V\|_{H^{5/3}}$ sufficiently small. The solved system $\partial_\tau P=\mathcal F(P)$ has
$$
 f_j=S\mathcal F(p+V)-\mathcal F(p+SV),\qquad
 (f_j)'=0,\qquad
 \|f_j\|_2+\eta^{-1}\|f_j\|_{\dot H^{-1}}
 \lesssim (|p|+e)e^2\eta^{5/6}.
$$
Here the prime denotes the spatial rows. If $p+V$ extends a local trace, the identity for the smoothed path holds on the ball reduced by $\eta$ at this time, including one-sided faces. No spacetime extension is assumed.

Choose $16/9<\theta<11/6$, $2/3<\sigma_0<\sigma_1<3\theta/8$ and $1<\sigma_2<3\sigma_0/2$. At one plane in the normalized chart, assume $v$ smooth compatible and small in
$$
 R_j(v)=\|v\|_{H^{5/3}}+
 \sup_{l\ge0}\max\big(1,\sqrt{1+l}\,2^{-(l-\sigma_0 j)_+/32},2^{(l-j)_+/32}\big)
                 \mu_l^{5/3}\|P_l v\|_2 .
$$
On $I_j=[-h_j,h_j]$, $h_j=(1+j)^{-1}$, the unique smooth evolution has $Q\ge3Q_p/4$ and
$$
 \sup_{I_j} R_j(q(t))+\mathcal I(q,I_j)^{1/2}\lesssim R_j(v),\qquad
 \sup_{I_j}\|q^1-q^0\|_{\mathcal H}\lesssim\|v^1-v^0\|_{\mathcal H},
 \quad \mathcal H=L^2,\dot H^{-1}.
$$
For the comparison both traces must be admissible at the same plane. Finiteness of the negative norm is required only of the difference. Constants are uniform in $j$ and higher norms. Finite overlap under $D_p$, translation by the shear and $0<n_p\le1$ allow both directions up to the same physical duration. At any intermediate face an initial size $c_{\rm ph}/(2C_{\rm ph})$ leaves half the physical radius free.

## Review and dispositions

1. Centering the Taylor expansion at $p+SV$ kills the term linear in the centered difference multiplying $\partial SV$. For the quadratic covariance put the derivative either outside the product or on its lower input. In the latter case $k\le l$ costs $m_km_l\mu_k^{-2/3}\mu_l^{-7/6}$ with $m_k=\min(1,\eta\mu_k)$. The two geometric sums in (16.5) include the ball. The coefficient multiplies $\dot H^{-1}$ by duality using its spatial gradient in $L^3$. The remainder uses $4,4,3$ in $L^{6/5}$. The alternative shell proof in L55-01 gains the square root of the output radius at zero. Neither argument needs a flat Fourier cutoff.
2. A spatially tilted plane and a concentrated compatible velocity attain both exponents in L55-01. The referee used a timelike constant slope $(a,0)$, $0<a<1$, with a concentrated height and velocity. The profile of the leading defect has integral proportional to $\|\nabla\psi\|_2^2-\|\nabla(\kappa*\psi)\|_2^2>0$. This tests a genuine low return. These examples address sharpness of the slice estimates only.
3. Apply §12 under its temporary hypotheses before inserting the trace weight. Squaring the weight ratio leaves exponent $3/16$ in the centered convolution. For $l\le\sigma_2 j$, $k_l=\lfloor2l/3\rfloor$, $Y=\max_{n\le\sigma_0j}(1+n)X_n$, one has
$$
 \mathcal J_{k_l}\lesssim Y/(1+l)+2^{-(\sigma_0-2\sigma_2/3)j/2}X,\qquad
 Y\lesssim R_j(v)^2(1+Y).
$$
Absorb, sum by the squared envelope, and retain the upper tail bounded by $C R_j(v)^2(1+j)2^{-(\sigma_2-1)j/16}$. Both temporary bounds improve strictly. Continuity, the integer bound at three and the smooth restart give existence. A block near $\sigma_0j$ tests why mere small $H^{5/3}$ cannot supply this trace hypothesis uniformly.
4. The proof uses §14's variation lemma at equality. The strict existence input is replaced by the preceding launch argument. The pair-dependent $H^5$ estimate controls the two Taylor errors including time derivatives. Sum the first increments and take the mesh to zero at fixed pair and $j$. Shrink the radius, restart at an arbitrary terminal face and fix the tests. Send the terminal perturbation to zero before taking the two dual suprema. Convert each increment back to slopes before adding. The proof works for either time direction. It gives no unrestricted endpoint construction.

## First missing formula

For $1/2\le b\le1$ and compatible $V=(f,\partial_y h)$, [L56](L56.md) first needs an extension controlling both positive norms and
$$
 \|\mathsf E_b V\|_{\dot H^{-1}}\stackrel{?}{\lesssim}
 N_b(V)=\|h-h_{B_b}\|_{L^2(B_b)}
 +\sup_{\psi\in C_c^\infty(B_b),\ \|\partial_y\psi\|_2\le1}
             \left|\int_{B_b} f\psi\,dy\right|.
$$
Then transfer the recovered window from the strict reference, compare to a fixed target on the shrinking balls and close the first exit. General distributional uniqueness and physical assembly are still outstanding in the integrated article.

## Versions

Edition 14 has assembled prefix 45B8B181D806, 43 numbered statements, 3510 formulas, 377 labels and seven references. No new external theorem is used. Native TeX and page layout remain unchecked.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Previous section](L54-04-result.md) | §15, boundary of the result | 9D58FC83B4DF |
| [One plane](L32-04-result.md) | short comparison only | 396368B885EF |
| [Physical localization](L33-04-result.md) | interior consistency | D526DEDD9C3F |
| [Independent error](L55-01-residual.md) | (1)–(5), spatial tilt | 1C9757F1D66A |
| [Independent launch](L55-02-window.md) | (1)–(9), reserve and failure test | 312645621C6F |
| [Article review](L55-03-article.md) | §16 and close of §1 | 723E8843C144 |
| [Submitted text](../review/2026-12-27-publication-14-submitted/sections/short.tex) | §16 | E49073CD95F2 |
| [Final text](../review/2026-12-27-publication-14-final/sections/short.tex) | unchanged | E49073CD95F2 |
| [Introduction](../review/2026-12-27-publication-14-final/sections/introduction.tex) | scope | E2DD8F948DA1 |
| [Reading copy](../review/2026-12-27-publication-14.html) | offline MathML | 37171935D5CB |
