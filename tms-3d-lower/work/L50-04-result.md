# L50-04 · From the scalar comparison to the projected slope

27 December 2026 · [Card](L50.md) · [Article](../publication/sections/transfer.tex) · [Offline edition](../review/2026-12-27-publication-09.html) · [Recovery](L50-01-recovery.md) · [Comparison](L50-02-comparison.md) · [Fresh report](L50-03-article.md)

**Verdict.** Accept Proposition 26 and Lemmas 27–28, (11.1)–(11.23), on a single optical interval. The referee used just the submitted article, notation and elementary analysis, taking earlier statements as inputs. The one clarification to the introduction passed a separate check. No remaining objection to the transfer was found. The integrated proof of Theorem 1 is incomplete.

## Domain and result

Use the slice-preserving graph chart of §2 with $|p|\le A_1$, $Q_p\ge q_1>0$, the smooth exact solution of (2.10), $5/3\le r\le7/4$, $|J|\le1$. Time and space norms use $dt,dx$. Divergence uses $H=\mathbf g^{-1}$ and the average uses $\varrho\,dt\,dx=n\,dt\,d\mu_g$. Take closed $I\subseteq J$, $d=|I|>0$, $1\le M=2^k\le\lambda=2^j$, $j\ge1$, $M(1+Md)\le C_0\lambda$. For fixed profiles and $2\le p_t<\infty$, $1/p_t+1/p_x=1/2$, take
$$
 E,\quad D=(Md\mathcal J_k(I))^{1/2},\quad
 \mathcal V=(\lambda/M)\mathcal J_k(I),\quad\mathcal I(q,I)
$$
sufficiently small depending only on these parameters and the plane bounds. Use one common anchor on $I$.

On every closed $K\subseteq I$ of positive length and measurable $S'\subseteq K$, $d'=|S'|$, with the smooth projection $\Pi$ on the output annulus, one has
$$
 \|\Pi G\|_{L^{p_t}_{S'}L^{p_x}_x}\lesssim
 W_{p_t}(d')\mathcal E_K(G),\qquad
 \|\Pi V_j\|_{L^{p_t}_{S'}L^{p_x}_x}\lesssim
 W_{p_t}(d')\mathfrak D_j(K).
$$
Here $\mathcal E_K$ is the energy supremum plus the $L^1_KL^2_x$ norm of divergence and all curls, for locally $C^1$ complex one-forms through the faces, with no input projection. The second bound uses the actual frame columns, $w,\Theta,\partial_{t,x}q,\lambda q$ and the separate suprema of (6.1). The cost is (10.6). For $P_j$ at two it gives
$$
 \lambda\|P_jq\|_{L^2_KL^\infty_x}^2
 \lesssim\lambda\log(1+\lambda |K|)\mathfrak D_j(K)^2.
$$
At the ball use direct Bernstein. One threshold suffices for two and the reciprocals $1/3$ and $i/28$, $i=7,8,9,11,12,13$. No Lorentz refinement is invoked.

## Resolution of the independent calculations

1. On a cell of length $a=\lambda^{-1}$ the relative area current has density $(2Q_p)^{-1}|q-v|^2+O(E|q-v|^2)$ with constant $v=s_j(s_C,x)$. The weight derivative costs $12/a$ for at most $9a$ in both time directions. The variation of the partial frame products is summable. Summing by parts in the differentiated increment gives (11.6) without a factor of $j$. This gives a common local kernel comparison for the two conservative systems.

2. Write $U'=U+B_0$, $B_0=(M^0)^{-1}R^0$. The frozen Duhamel formula for $U$ contains $\mathcal U(s-t)B_0(t)-B_0(s)$ as well as the projected source and the spatial divergence. A bare time derivative of $R^0$ is unnecessary. The inverse in (11.11) controls both propagation signs and the two stationary modes by perturbation of (6.26) on a compact enlargement. Time-independent solenoidal inputs in L50-01 show why dropping the spatial curl from the later comparison would fail.
3. At either half use the sharp data of the **flat spacetime average** at any time there. At every shift its spatial profile satisfies $|p_*(\eta)|\lesssim\min(|\eta|^2,|\eta|^{-2})$. Thus $|p_*(a\xi)|/|\xi|\lesssim a$ cancels the temporal averaging cost in the transverse error and $\lambda |p_*(a\xi)|/|\xi|\lesssim1$ controls the scalar data uniformly. This replaces the earlier choice of a time by the mean curl. It gives no estimate for the instantaneous curl of the input at a prescribed face. Section 9 now introduces the choice of time accordingly.
4. The genuinely band-dependent inverse cost is kept with the homogeneous energy. Sum over both halves of $N$ pieces of equal source integral, using the original observation cost. For the finite supremum over restrictions with all input frequencies the coefficient to absorb is
$$
 C(\sqrt{2/N}+\sqrt{2N}\,\beta_*),\qquad
 \beta_*=C(b_0^2+b_1^{-2}+\delta_p+\mathcal I(q,I))
       +C_{\rm band}(E+D+\mathcal V).
$$
Choose $N$, then the band, then the smallness thresholds. This retains the full spectral complement and uses ordinary mixed norm subadditivity in squares, including pieces shorter than $a$.

5. For the slope the article uses $w^0=\mathsf S_{j-4}w(t)$ held fixed in time, or zero for $j<4$. Subtracting before divergence leaves $(\partial_\alpha C^\alpha)(w-w^0)$ with the full connection cost $O(B^2)$, plus a low derivative whose frozen projection vanishes. The two kernels on $w^0$ both have mean zero. Their difference gains a spatial increment of $w^0$. Integration by parts on $w=\mathsf F(q,e)\partial_x(q-v)$ against the low kernel gives $\|w^0\|_\infty\lesssim a^{-1}\omega_C$ using the weighted $L^2$ and $L^6$ kernel bounds and $\|\partial_x\mathsf F\|_3$. Together with the coefficient tail $O(L_p a D_j)$ this pays for the projection of each product, including high frequencies returning to the annulus. L50-01 also gives a frozen-value subtraction. L50-02 (10) obtains the time norm with $a\Lambda_j(t)$ in place of the minimum. Neither variant is needed in addition to the article proof.
6. On a normalized plane take $M=\lambda$, $|I|=1$. All four small quantities vanish but $M(1+Md)/\lambda=1+\lambda$. The referee correctly required that the status paragraph avoid implying (8.1) from (11.1). It now cites both. The amended introduction is the sole difference from the submitted version.

## Boundary and versions

The next missing step is [L51](L51.md) for $d=|K|$,
$$
 N_j\lesssim 1+\lambda^{1/3}R_j,\qquad
 \|R\|_{\ell^{3/2}}\lesssim d^{1/3}\mathcal I(q,K)^{2/3}.
$$
The single interval result neither supplies this count nor improves the temporary bounds on its own. The unrestricted endpoint is separate. The reading copy has source prefix 6876C0E36300, fifteen TeX inputs, 2297 formulas, 258 labels and seven bibliography entries. No native engine was found. Page layout, global audit and external review remain pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Previous review](L49-04-result.md) | (10.1)–(10.10) | 04EE8EE33F76 |
| [Transfer review](L24-04-result.md) | (1)–(2) | 6702CFAA3A60 |
| [Incoming count](L25-04-result.md) | The count and observations | E2A2B4F038B6 |
| [Recovery](L50-01-recovery.md) | (1)–(19) and checks | F2CD256479D6 |
| [Comparison](L50-02-comparison.md) | (1)–(11) | 7F24D9A223FF |
| [Article-only referee](L50-03-article.md) | §11 and amendment | 70D817380FBE |
| [Submitted section](../review/2026-12-27-publication-09-submitted/sections/transfer.tex) | (11.1)–(11.23) | 5B2DAD19D718 |
| [Final opening of §9](../review/2026-12-27-publication-09-final/sections/waves.tex) | First paragraph | 5A7BA2934920 |
| [Final introduction](../review/2026-12-27-publication-09-final/sections/introduction.tex) | Closing paragraph | CCF3BD39DB26 |
| [Reading copy](../review/2026-12-27-publication-09.html) | Offline MathML | 291723FDDF94 |
