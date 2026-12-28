# L56-04 · Propagation of equality on physical cones

27 December 2026 · [Card](L56.md) · [Article §17](../publication/sections/cones.tex) · [Offline edition](../review/2026-12-27-publication-15.html) · [Extension](L56-01-extension.md) · [Iteration](L56-02-cones.md) · [Fresh referee](L56-03-article.md) · [Next](L57.md)

**Verdict.** Accept Proposition 44 and Lemmas 45 and 46, (17.1)–(17.16) and the revised close of §1 under the precise preceding article statements. The independent paper-only referee found no substantive objection. All 21 submitted TeX files are unchanged. This is a local review of the deduction, with the separate global reviews still pending.

## Scope

Take the compact cone in physical coordinates
$$
 (\tau,z)=(\tau_0+\epsilon t,z),\qquad
 0\le t\le d<R_0,\qquad |z-z_*|\le R_0-t,\qquad \epsilon=\pm1.
$$
Require the distributional divergence equation on a neighborhood, allowing one-sided end faces. On compact subcylinders up to the faces require a uniform positive margin and essentially bounded local Sobolev norms of the full slope. The reference has order $5/3<r\le7/4$, the competitor order $5/3$. Use Lemma 3 for both representatives. Agreement of the slopes on the base gives agreement throughout, with height difference the initial constant. This proves the uniqueness implication used by Theorem 1 and the identification needed on overlaps. It gives neither quantitative stability for unequal rough traces nor a construction with two unweighted endpoint traces.

## Independent checks and dispositions

1. Write $\rho$ for the radius called $b$ in the card. On $1/2\le\rho\le1$, (17.2) measures the mean-free height and tests the velocity against interior functions with gradient norm at most one. For $V(\rho\,\cdot)$ use the primitive $h(\rho\,\cdot)/\rho$. The common dilation factor is $\rho^{5/2}$. Fourier inversion for the spatial row and zero extension for the tests give (17.3).
2. The coefficients $(-10,40,-45,16)$ match orders $0,1,2$. The adjoint velocity trace is multiplied by $1+\sum_i c_i/i=0$, with the absolute radial Jacobian. Keep the mean subtraction before extending the height. L56-01 uses a collar scaled by the ball radius and the article a fixed width $1/32$. The inner radial arguments in the article stay above $3/8$. The corrections to make both scalars smooth tend to zero through order three. As a test, the three copies $(6,-8,3)$ match two derivatives but give trace multiplier four. A unit-mass radial velocity concentrated in a boundary layer of thickness $\delta$ costs $O(\sqrt\delta)$ in the local norm while a fixed global test detects its nonzero limiting mass after such an extension.
3. Apply the bounds at zero and two derivatives to compatible inputs separately. For output $l$ and input $k$ the decay powers are $1/3$ above and $5/3$ below. After the weight quotient $29/96$ and $157/96$ remain apart from a polynomial. This proves (17.6), including the low output. With $c_L=c_{\rm ph}/(2+4C_E)$ the modified trace has room for smooth approximation. The smooth zero-difference argument of §15 identifies slopes. The Hessian cost would be unsafe for a direct absolute comparison on rough graphs, as tested in L56-02. Only §16 compares the unequal smooth traces quantitatively here.
4. In (17.9) the centered low integral uses $\int_0^1 t^{4-2b}dt<\infty$ and the high point evaluation uses $\int_1^\infty t^{2-2b}dt<\infty$. Both cover $5/3\le b\le7/4$. The Sobolev input to L56-01 is thus supplied by the rescaling step in L56-02. Uniform continuity suffices for the change from the central slope at the initial time. This radius can depend on both graphs. For the uniform lifespan the initial central slope difference vanishes.
5. Use $A^i=p+SV^i$, $\rho(a)=1-2^{-j}-a$, $D(a)=\mathcal N_{\rho(a)}(A^1-A^0)$. Only $\mathsf E_{\rho(a)}(A^1-A^0)$ has the inferred small global negative norm. Add it to the smoothed reference perturbation. Use the strict gap on the reference for the middle weight and convolution for the upper one, even if $r-5/3<1/32$. First make the prescribed slice size small, then choose the physical radius, then $j$, then the collar approximation at each face. The launch threshold $c_L/(2C_{\rm ph})$ permits every one-step restart.
6. At a fixed target $a_+$ the next base has radius $\rho(a+h)$, including when $h<0$. The article uses exact agreement through a positive collar at fixed $a,j$. L56-02 independently gets an $O_{a,j}(|h|^{3/2})$ error on the added shell using smooth agreement through the sphere alone. This checks that no derivative of an extension choice enters. The derivative on each interior ball is taken with the signed physical increment $\epsilon h$ and includes the full velocity. The Dini comparison gives
$$
 D(a_+)\le C_4D(a_-)+C_4(a_+-a_-)2^{-11j/6},
 \qquad 0\le a_+-a_-\le(1+j)^{-1}.
$$
A time $0<a_*\le1/4$ with $a_*\log_2 C_4<11/6-\theta$ gives strict improvement over $2^{-\theta j}$ after at most $1+(1+j)a_*$ steps. Exhausting interior balls and then covering by smaller cones needs no uniform bound for the extensions at a higher order.

7. The referee's inward shell also disproves the use of zero extension for the velocity. The separated velocity blocks at $l_m=m^4$ with amplitudes $d_{l_m}^*\asymp\delta/m$ have bounded unweighted norm but force a middle weight of order $\delta m$ after smoothing at $j=2l_m$. This locates the failure of the proposed unrestricted reference argument. The tilted null examples test speed one in both directions. No enlargement of the article claim is needed.

## First remaining assertion in the article

At $a=s-1$, $r=\min(a,7/4)$, dyadic $R=2^{-k}$ and sample planes $p_i=G(Ri)$, form the perturbations $E_i$ by (17.8). For [L57](L57.md) prove first
$$
 R^{3-2b}\sum_i (|p_i|^2+\|E_i\|_{H^b}^2)
 \stackrel{?}{\lesssim}_b \|G\|_{\dot H^b}^2+R^{-2b}\|G\|_2^2,
 \qquad b=r,a .
$$
Then patch the physical graph and justify the full spatial and frequency summation. Continuity, persistence, the maximal flow and continuation still require §19.

## Version record

Edition 15 has assembled prefix 3B1DE148A71F, 21 TeX files, 46 numbered statements, 3760 formulas, 401 labels and seven references. No new external result was imported. Native TeX compilation and page layout remain outstanding.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Previous article verdict](L55-04-result.md) | §16 | DB9347AD7654 |
| [Local comparison](L33-04-result.md) | equal traces with strict reference | D526DEDD9C3F |
| [Standalone argument](../tex/local.tex) | §§3,5–8 | 3336B178A42D |
| [Independent extension](L56-01-extension.md) | (E1)–(E9) and tests | E58DC59181FB |
| [Independent propagation](L56-02-cones.md) | (1)–(9) and exhaustion, with extension proved separately | 749C40348741 |
| [Fresh review](L56-03-article.md) | §§1–6 and full submission digests | 4C36E306869A |
| [Submitted section](../review/2026-12-27-publication-15-submitted/sections/cones.tex) | §17 | 000FA001E00B |
| [Final section](../review/2026-12-27-publication-15-final/sections/cones.tex) | unchanged | 000FA001E00B |
| [Introduction](../review/2026-12-27-publication-15-final/sections/introduction.tex) | closing scope | 2B72ED760A33 |
| [Reading copy](../review/2026-12-27-publication-15.html) | offline MathML | 45BEFB809B3E |
