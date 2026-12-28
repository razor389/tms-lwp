# L58 · Physical continuity, persistence and maximal flow

27 December 2026 · [Assignment](L58.md) · [Section 19](../publication/sections/flow.tex) · [Edition 17](../review/2026-12-27-publication-17.html)

**Disposition.** Accept the integration of §19, the end of §1 and the amended abstract under the earlier article propositions. This completes the section drafts for Theorem 1. The proof as a whole remains subject to [independent review](L59.md). Neither the scope nor the competitor class has changed.

## 1. Passage between the physical and fixed-plane problems

Use the notation of (1.4). Fix finite $s>8/3$, $a=s-1$, $r=\min(a,7/4)$, $\Delta=r-5/3$. Fix the lower bounds on timelikeness and the upper bound on $\|G\|_{H^r}$, then take a common dyadic radius $R$ as in §18 with the slack below. The construction already gives (1.5), identification on overlaps and uniqueness by §17. On $J=[-R/2,R/2]$, strong convergence of the physical data in $H^s\times H^a$ gives
$$
 \|[P]\|_{X_a(J)}+\|\partial_X[P]\|_{X_{a-1}(J)}
     +\mathcal I([P],J)^{1/2}+\|[\phi]\|_{X_s(J)}\longrightarrow0 . \tag{1}
$$
Use the [independent data calculation](L58-01-limit.md) and (19.1)–(19.3). Three points are essential.

* Set $p_i=G(Ri)$ from the limit. For the approximants keep their own height constants and add $(\chi_*\delta p_{i,0},\partial_y(\chi_*\delta p_i'\cdot y))$ to the centered extensions, with $\delta p_i=G_n(Ri)-p_i$. This restores the velocity and the whole cutoff gradient about the fixed plane. The physical data agree on the initial ball of radius $2R$. The cones from $15R/8$ still have radius $11R/8>5R/4$ at both time faces. Proposition 44 identifies the solutions on the supports.
* Lemma 48 gives $\ell_i^2H^a$ convergence including the samples, hence eventual uniform $H^r$ smallness at $2c\Delta^{3/4}$. Proposition 41 applies separately at each fixed plane. The fixed changes of coordinates preserve the time derivative including the shift. For the observation use $\Delta^{-3}(2c\Delta^{3/4})^4=(2c)^4$. A convergent sequence of data has uniformly small square tails on omitted cells. This step is necessary since translating a bump defeats an argument based only on convergence on each finite set.
* Differentiate the full physical difference before applying Lemma 49. Partition derivatives cancel. The two energy factors are $R^{3/2-a}$ and $R^{-1}R^{3/2-(a-1)}$, and the observation factor is one. Keep the time supremum inside the block sum and pass the observation directly. Bernstein alone can cost $\mu_j^{2-a}$ at order $a<2$. On the annuli invert the gradient, and on the ball retain $P_0[\phi_0]$ and integrate the velocity. This gives (1), its lower orders and the asserted strong time convergence.

## 2. Original smallness and restart

The [second derivation](L58-02-restart.md) uses (1). For $b>a$ one cannot simply replace $a$ by $b$ in Proposition 41 when $r<7/4$. Lemma 50 keeps $r$ and uses the same contractive smooth approximants. Apply Proposition 39 with $k=\lfloor b\rfloor+1$ and (14.21) to propagate the bounded $H^b$ sequence with uniformly vanishing output tails in each cell. The time derivative in (15.7) has exponents $k+1-b,b-1>0$, including integer $b$. On $j\ge L$ the $l<L/2$ inputs gain $2^{-(k+1-b)L/2}$ and the rest use the input tail. The lower limit handles finite outputs. Synthesis at $b,b-1$ uses $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$. The high constants may depend on $b$.

The [independent order review](L58-03b-orders.md) checked §§13–15 through this use of (19.5) assuming §§2–12 and lower agreement. In the report's notation take $c_{39}\le c_{36}/\max(1,\|\chi\|_\infty)$, $c_{\rm time}=\eta_0/(2L_\chi C_S C_{32})$ with $L_\chi$ the maximum of one and the uniform low-pass operator norm on $L^\infty$, and
$$
 2c\Delta^{1/4}\le \min(c_{39},c_{\rm time},c_{41}).
$$
This accounts separately for smooth truncation of the data and truncation of evolved slopes in the coefficient ball. The high integer comparison uses integration along the rescaled evaluation path. Absorption of an order-dependent multiple of the low size would give the wrong quantifiers. No additional order-dependent threshold is needed at this join.

On the open set of timelike states, translate in time keeping the velocity sign. Open overlaps and uniqueness by cones give gluing, (19.6) and maximality. On a slightly larger compact subinterval choose strict slack for both bounds, then a finite mesh from zero in each direction with steps shorter than the common lifespan. At the new faces (1) preserves admissibility for all sufficiently late sequence members. The squared block norms are subadditive across steps and the observation adds. This proves compact-interval convergence, openness of the time-data domain and joint continuity. Iterate Lemma 50 along the lower mesh, then use inclusion and uniqueness for $I_{b+1}=I_s$. A sequence approaching a finite endpoint with bounded lower norm and reciprocal margin gives restarts across the endpoint by a uniform positive time. This proves the full limit (1.6) without a bound on the sequence of height balls.

## 3. Review and disposition

The [article-only referee](L58-03-article.md) checked the claims, including the overview, against the submitted sources under the earlier propositions. The tests included separated time bursts, concentration, a broad low height and the traces on tilted graphs. One ambiguity concerned uniformity of the common time as $s\downarrow8/3$. We added “For fixed $s$” to the abstract. The referee checked the amended master. All other files in the two source sets agree. The separate order review above addressed the uniformity question referred to it. No open objection to §19 remains under its stated inputs.

Edition 17 has 23 TeX files, 4066 formulas in the offline rendering, 434 labels and seven references. The assembled source prefix is 3C3A05C8C0E3. Native PDF layout and a final bibliography and editorial pass are pending. The first global audit question is (12.2) for a single face with $e\le c\sqrt\Delta$, on every $K$ of length $d$ in the slab, with the timelike improvement and
$$
 E+H_\gamma(J)+W_\gamma(J)\lesssim e,\qquad
 \mathcal I(q,K)\lesssim d^{2r-3}e^2+\Delta^{-3}d^{1+6\Delta}e^6 .
$$
Check strict improvement of (12.3), then verify the entire chain from the data to the maximal interval. This is a pending independent check.

| Source | Locator | SHA-256 prefix |
|---|---|---|
| [Physical construction](L57-04-result.md) | §18 | 41A18959236E |
| [Earlier flow](L35-04-result.md) | verdict | 90B650F3B6E7 |
| [Earlier composition](L36-05-result.md) | verdict | 896141FDB35D |
| [Earlier module](../tex/flow.tex) | physical flow | 7D2DE3FFE08C |
| [Data calculation](L58-01-limit.md) | (1)–(3) | C0849D322132 |
| [Persistence and flow](L58-02-restart.md) | (1)–(6) | 173E643446D8 |
| [Article referee](L58-03-article.md) | submitted set and amendment | 4B265DC4F243 |
| [Order referee](L58-03b-orders.md) | §§13–15 to §19 | 1E28984EB79F |
| [Submitted master](../review/2026-12-27-publication-17-submitted/main.tex) | abstract before clarification | C7DDD82CB0E2 |
| [Final master](../review/2026-12-27-publication-17-final/main.tex) | clarified abstract | 3E142EB18A4E |
| [Final overview](../review/2026-12-27-publication-17-final/sections/introduction.tex) | §1 | 702644CE278D |
| [Final section](../review/2026-12-27-publication-17-final/sections/flow.tex) | §19 | A80940747C9A |
| [Offline edition](../review/2026-12-27-publication-17.html) | full draft | 4F8641A8F99D |
