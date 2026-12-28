# L60-07 · Six primary references in edition 17

27 December 2026 · Independent source and mathematical review

**Verdict.** All six bibliography entries and the cited locators match the editions below. The comparisons are supported at the level claimed. These are contextual citations in §1.2. The proof does not invoke their estimates as hypotheses. Keep the word “states” for Ettinger. A finite-difference identity in the thesis fails even for smooth solutions. Two optional wording changes would distinguish dependence on the slope from a nonzero first variation, and integrated curvature flux from a bound on each ray.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Introduction](../review/2026-12-27-publication-17-final/sections/introduction.tex) | Lines 3–27 and 56–70 | 702644CE278D |
| [Bibliography](../review/2026-12-27-publication-17-final/references.tex) | ait, ett, kr, krs, st, sz | 8A60E3F5EC12 |
| [Theorem](../review/2026-12-27-publication-17-final/sections/theorem.tex) | (1.1)–(1.4) and Theorem 1 | 7BA10FD03844 |

The hashes use the raw local bytes. I read the primary texts online, including the proof passages below. This review excludes the immersion citation and makes no priority claim.

## The general threshold

**Hart F. Smith and Daniel Tataru.** The [journal record](https://annals.math.princeton.edu/2005/162-1/p05) and [Annals paper](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p05.pdf#page=1) agree on the title, DOI 10.4007/annals.2005.162.291 and volume 162 (2005), 291–366. Equations (1.1)–(1.2), Definition 1.1 and Theorem 1.2, pp. 291–293, concern coefficients depending on the unknown, with smooth bounded coefficients, inverse and derivatives, Lorentzian signature and normalized $g^{00}=-1$. In three dimensions their order $\sigma$ satisfies $\sigma>2$. On each data ball the common interval is symmetric. Uniqueness in $C_tH^\sigma\cap C_t^1H^{\sigma-1}$ includes $dw\in L^2_tL^\infty_x$. The linear estimates in (WP4) concern the principal wave operator. See the reduction on p. 299, Lemma 2.4 and the use of (WP4) following (2.13), then the rough-limit argument on pp. 302–303.

**Independent check.** With $P=d_X\phi$ and $H(P)=(m+P\otimes P)^{-1}$, differentiation on a smooth graph gives
$$
 H^{\alpha\beta}\partial_{\alpha\beta}P_\gamma
 =-D_PH^{\alpha\beta}[\partial_\gamma P]\,\partial_\alpha P_\beta .
$$
Thus the principal coefficients depend on the new unknown and the right side is quadratic in its derivatives. On a compact uniformly timelike range $-H^{00}=(1+|P_{\rm sp}|^2)/Q>0$ allows normalization. The index comparison is $s-1=\sigma>2$. It requires no assertion that arbitrary solutions of this differentiated system are gradients. Since $D_PH(0)=0$, “the principal symbol depends on the slope” is more precise at the zero plane.

## Ai, Ifrim and Tataru

**Albert Ai, Mihaela Ifrim and Daniel Tataru.** The [Springer record](https://link.springer.com/article/10.1007/s00222-023-01231-3) assigns Invent. Math. 235, 745–891 to 2024. The [journal PDF](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=1) gives 7 December 2023 for online publication. The title and DOI agree. All page numbers here are journal pages.

- [Pp. 747–752](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=3), (1.4)–(1.13), Theorem 1.1, footnote 1 and (1.17) support the one-derivative comparison. See also the application to the gradient before Theorem 10.1 on p. 874. Theorem 1.3, (1.20) and the paragraph following Remark 1.4 give $s>5/2+1/4$ for general $H^s\times H^{s-1}$ graph data with $Q>0$. Uniqueness is formulated through smooth limits. In §11.9, pp. 888–889, (11.37)–(11.43) concern convergence of the regularized solutions in the continuous Sobolev topology.
- [P. 758](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=14) and §5.1, pp. 780–782, use inhomogeneous spatial blocks. [Theorem 8.1](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=109), p. 853, (8.1)–(8.2) assumes small $\mathcal A^\sharp=\sup_t\sum_j2^{j/2}\|P_jd\phi(t)\|_6$ in dimension three and $\mathcal B\in L^2_t$ for $dE/dt\lesssim\mathcal B^2 E$. The application on p. 885 follows (11.26). For the blocks of (5.3), Tonelli gives exactly
  $$
  \int_J\mathcal B(t)^2\,dt
   =\sum_{j\ge0}2^j\|P_jd\phi\|_{L^2_JL^\infty_x}^2 .
  $$
  Changing smooth partitions gives equivalence by finite overlap and uniformly integrable convolution kernels, including the ball. This is the second quantity of (1.3). It does not imply the separate time suprema of the first.
- [§7.2](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=65), especially Lemma 7.4, (7.28)–(7.31), (7.36)–(7.37) and part III on pp. 813–817, constructs one forward timelike multiplier. Its flux estimate enters immediately after (7.47) on p. 822. [§11.1](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=136), p. 880, (11.1)–(11.2) uses affine backgrounds and a slice-preserving ambient linear change with a changed flat metric. The citation claims a precedent only.

**What the symbol detects.** Their height is $\phi$, $|\det\mathbf g|=Q$ by (1.5), and indices are raised with $\mathbf g$ by (3.1)–(3.3), p. 764. Write $Y$ for their multiplier $X$ to avoid the physical coordinate label. The unsymmetrized expression suggested before (7.29) has inner bracket
$$
 \partial_\beta Y^\alpha+
 (\mathbf g^{-1}P)^\alpha Y^\delta\partial_\beta P_\delta+
 Y^\alpha(\mathbf g^{-1}P)^\delta\partial_\beta P_\delta
 = Q^{-1/2}\mathbf D_\beta(\sqrt Q\,Y)^\alpha .
$$
Indeed the middle term is the graph connection and the last uses $\partial_\beta\log\sqrt Q$. In the quadratic symbol this bracket is contracted with $2\xi_\alpha\xi_\gamma\mathbf g^{\gamma\beta}$. Any skew addition after raising $\beta$ disappears. Part III works with a representative before symmetrization, which helps motivate stronger component estimates. The symbol alone cannot bound all derivatives of an orthonormal frame.

## Ettinger

**Boris Ettinger.** The [Berkeley dissertation](https://escholarship.org/content/qt8ft305r7/qt8ft305r7.pdf#page=1) confirms the title, [permanent record](https://escholarship.org/uc/item/8ft305r7), Ph.D. and spring 2013 date. [Theorem 3.1.1](https://escholarship.org/content/qt8ft305r7/qt8ft305r7.pdf#page=45), p. 38, states a local result in dimensions two and three. In three dimensions the data belong to $H^3\times H^2$, with bounded homogeneous norms, bounded spatial slope and $\sup(\phi_1^2-|\nabla\phi_0|^2)\le\theta<1$. The conclusion names a unique $C([0,T),H^3)$ solution. Definition 3.2.1 on p. 42 separately puts an absolute norm on the data constraint and imposes a spacetime slope bound. The reduction from Proposition 3.2.4, pp. 43–45, uses a Lorentz boost and a rotation, so it supplies no automatic comparison on fixed graph slices.

**Objection to the source proof.** In [Lemma 3.2.3](https://escholarship.org/content/qt8ft305r7/qt8ft305r7.pdf#page=50), p. 43, the passage from the coefficient difference to a null form with $\partial_\alpha\phi$ is false. Formula (3.2.2) is an infinitesimal identity. The exact finite difference for two smooth solutions is
$$
 \square_{\mathbf g(d\phi)}(v-\phi)
 =\big(H(d\phi)-H(dv)\big)^{\alpha\beta}\partial_{\alpha\beta}v.
$$
Set $\phi=0$ and take smooth compact data for $v$ with $v_1=0$ and $v_0=ax_1+cx_1^2/2$ near the origin, $ac\ne0$. The parameters can be arbitrarily small. At that point the smooth graph equation forces $v_{tt}=c/(1+a^2)$, giving $\square_m v=a^2 c/(1+a^2)$. Every claimed null form with second argument $\partial_\alpha\phi$ vanishes. Thus the line cannot justify uniqueness. This test leaves the truth of the theorem undecided and does not affect the literal attribution.

## Null geometry and dispersion

**Sergiu Klainerman and Igor Rodnianski.** The [v2 record](https://arxiv.org/abs/math/0308123v2) and [PDF marked v2, 29 September 2003](https://arxiv.org/pdf/math/0308123#page=1) agree. In vacuum, [Theorem 3.6](https://arxiv.org/pdf/math/0308123#page=28) treats an outgoing sheet of affine length one from a compact spherical section, $r(0)\ge1$, with small initial quantity (117) and small total curvature flux. See Definition 3.5 on p. 27 and Definition 2.33, (90)–(91), p. 19. The flux integrates $\alpha,\beta,\rho,\sigma,\underline\beta$ in $L^2(ds\,d\mu_{\gamma_s})$. Bounds on the ray integrals of shear and torsion are conclusions. Compare (128)–(131), pp. 31–32, and the use of the flux in Proposition 4.10, (145), p. 35. “Curvature flux through a null hypersurface” would remove any per-ray ambiguity.

On p. 3 their generator is $-\mathbf g^{-1}du_{\rm KR}$, hence $L'$ for $u=-u_{\rm KR}$. Equation (60), p. 15, is affine and vacuum. On a minimal graph the extra term on its right is $-\mathbf{Ric}_{L'L'}$. With $L=bL'=T+N$ the right side also acquires $L(\log b)\operatorname{tr}\chi$ in the normalized equation. Indeed $\mathbf{Ric}_{LL}=\Theta_{LL}\operatorname{tr}_\gamma\Theta-\sum_A\Theta_{LA}^2$ by Gauss and minimality. The contraction has no fixed sign.

**Sergiu Klainerman, Igor Rodnianski and Jérémie Szeftel.** The [cited v3](https://arxiv.org/pdf/1204.1767v3#page=1) gives 10 October 2014. In the maximal vacuum setting of Theorem 2.2, p. 8, Definition 5.3 and (5.1)–(5.4), pp. 36–37, concern weakly regular sheets. The bootstrap flux includes every component with an $L$ slot. [§10](https://arxiv.org/pdf/1204.1767v3#page=67) uses exact optical families with $L_\pm=\pm T+N^\pm$. Theorem 10.3 supplies the data map and wave error. Corollary 10.6, footnote 36, Remark 10.7 and Theorem 10.8, pp. 69–70, handle restarts and the forced representation, including the $-nF$ datum. [§11](https://arxiv.org/pdf/1204.1767v3#page=73), (11.1)–(11.4) and Remark 11.1, pp. 73–74, use radial Plancherel and $\sup_\omega\|\mathcal C(U,N^\omega)\|_{L^\infty_u L^2(\mathcal H_u)}$. The first example on p. 75 eliminates a normal derivative by antisymmetry in (11.7). On p. 76 the curvature example uses (5.4). In physical graph coordinates coarea gives $dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$ on exact sheets. This comparison imports no vacuum flux estimate.

**Jérémie Szeftel.** The [NUMDAM record](https://www.numdam.org/articles/10.24033/asens.2309/) gives series 4, volume 49 (2016), no. 6, 1279–1309, DOI 10.24033/asens.2309. The [published text](https://www.numdam.org/item/10.24033/asens.2309.pdf#page=5), pp. 1281–1287, localizes the radial **input** in (1.8), $j\ge0$. In §§2.1–2.4 the exact optical phase has $L^0=L'$, $T(u)<0$, $L=bL'=T+N$. Assumptions include lapse bounds, (2.15)–(2.17) for $b,N$ and global $(u,\partial_\omega u)$ coordinates with (2.18). Theorem 2.8, (2.19)–(2.20), and Proposition 3.1, (3.1)–(3.4), require a separate $L^\infty_tL^2(\Sigma_t)$ estimate, also for the bounded amplitude version. For $p,q\ge2$, $q<\infty$, $1/p+1/q\le1/2$, the $L^p_tL^q(\Sigma_t)$ factor is $2^{j(3/2-1/p-3/q)}$. The proof sets the amplitude to one on p. 1287. [Pp. 1290–1291](https://www.numdam.org/item/10.24033/asens.2309.pdf#page=14), Remark 3.3 and Proposition 3.5 combine (3.13) with the rescaled kernel bound (3.15). There is no assertion here for an approximate phase, a graph output projection, a retarded solution or $q=\infty$.

**Access and interpretation.** The web reader returned PDF text but no usable page images. Springer’s indexed mathematics also resolved the raised indices in the multiplier calculation. In the Szeftel extraction the auxiliary mixed-norm displays on pp. 1286 and 1290 disagree on the exponents. The norm order above follows (1.7), (2.19)–(2.20), (3.11)–(3.13) and homogeneity. Inspect those two rendered pages before attributing a literal typesetting error. No such attribution is required by the article.
