# L43-04 · Differentiated sources and spacetime translations

26 December 2026 · [Card](L43.md) · [Article §4](../review/2026-12-26-publication-02-final/sections/sources.tex) · [Offline paper](../review/2026-12-26-publication-02.html) · [Register](../notes/publication.md) · [Provenance](../notes/publication-provenance.md)

**Verdict.** Accept the four results of §4 with the opening hypothesis corrected. This is an a priori argument on a smooth exact graph. It gives no bound on the integrated observation, no existence claim and no propagation from a single trace.

## Inputs and independent calculations

Work on the physical foliation in the normalized coordinates of §2. Take $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF$ on a smooth exact graph, $q\in C(J,H^\infty)$ with $0<|J|\le1$ closed. Use $\sup_J E_t\le\varepsilon$ small, $E_t=\|q(t)\|_{H^{1+\gamma}}$, $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$. All norms use $dt,dx$ and positive component norms. Use the full frame connection of §2 and both frame slots of the scalar calculation in §3. The slope ball keeps the timelike margin uniformly. Constants depend on the fixed chart bounds and cutoff, and on the displacement radius and weight gaps where indicated.

1. [First derivation](L43-01-time.md) (2)–(5) and [second derivation](L43-02-translations.md) (9) agree on a shorter optical estimate. For $M=2^j$, put one derivative on the spatial output in the principal part of $\partial_t^2q$. Order the two differentiated frequencies in the remaining quadratic term. The $L^2$ kernel estimate above $M$ leaves the summable factor $2^{-(k-n)/2}$ for $k\ge n$. Thus $\|\mathsf S_j\mathcal R\|_\infty\lesssim M^{3/2-\delta}E_tB$. Separately, if $E_t>0$, splitting the lower input at $M^{3/2}E_t^{-3}$ gives
$$
 \|\partial_t^2s_j\|_\infty\lesssim M(\Lambda_j+E_t^6).
$$
The two-high return uses the kernel supremum. This suffices for the later truncated height estimates, subject to the separate optical and operator proofs. The tilt-specific alternative in L14 and the optional sharpness tests are omitted.
2. At a spatial cutoff use the algebraic solved row in $\Theta^{[j]}$ and the actual time derivative in $K_j$. The last difference of the connection has an undifferentiated $q_j$ in every term. Even after differentiation, the second time derivative can be estimated in supremum on the truncated slope. Thus the scaled increment of the source costs $B^2\alpha_j$ with spatial derivatives and $B^2\beta_j$ with all four, with either density. The example in L43-01 §3 has vanishing $q_1$ on a slice and nonzero time derivatives of the two source differences. It tests the distinction between the two brackets. There is no assertion of frequency support for an increment.
3. For $h=(\tau,z)$, $I_\tau=I\cap(I-\tau)$, first integrate over $I_\tau$ at fixed $h$. Convexity allows both orientations and included faces. Then take the displacement supremum for the source. In the field estimate maintain separate block suprema. The weighting argument in L43-02 (4)–(8) gives rates $1-\gamma-\nu_+$ and $\gamma-\nu_-$, at least $1/8$ and $13/24$ for the centered weights. Separate annular projection costs $\min(1,\mu_l/\mu_j)$ on every input increment and includes the ball.

## Referee dispositions

- [Fresh article-only review](L43-03-article.md). The previous reference to eq:smooth-class did not impose the equation on §4. The literal inequality fails already at zero on $p=0$, $F(t,x)=\epsilon t^3\psi(x)/6$ with $\psi$ supported in the Fourier ball. The new first sentence explicitly assumes a smooth exact graph. This restores precisely the equation used to identify $\partial_tq$, $\mathcal R$, the signed scalar system and the limits. It is part of the intended smooth argument. The nonsolution is preserved as a test of the statement.
- In the same revision, name $\partial_xq_k$ and $\partial_xq_n$ directly and remove an ambiguous use of “exterior” in the bracket description. [Correction review](L43-03b-scope.md) confirms the scope, both acceleration bounds and all limiting identifications.
- The two-frequency test in L43-03 shows why high returns cannot be cut off. Its weight tests rule out closing either summability gap for this positive displacement matrix. The disjoint time peaks disprove a numerical exchange of a supremum and a sum. These tests have no implication of endpoint failure. The smallness threshold, higher-norm independence of the estimates and dependence of smooth convergence on the fixed graph are unchanged.

## Review versions

SHA-256 prefixes below identify the reports and the article. L43-03 lists all inputs at full length. Its unchanged inputs and the final corrected text are preserved in the two dated snapshots. The shared style is 96D39B73944D.

| File | Locator | Prefix |
|---|---|---|
| [Card](L43.md) | First calculation | E8B45FAB0579 |
| [Time calculation](L43-01-time.md) | §§1–4 | 6B6DF3CE4574 |
| [Translation calculation](L43-02-translations.md) | (1)–(10) | 9BE7368440BD |
| [Article-only referee](L43-03-article.md) | All verdicts | 1F6AA8DF8F3B |
| [Scope review](L43-03b-scope.md) | Correction | 29382C2AD60C |
| [Submitted section](../review/2026-12-26-publication-02-submitted/sections/sources.tex) | §4 | 9E98DD24708F |
| [Final section](../review/2026-12-26-publication-02-final/sections/sources.tex) | §4 | F56409F9D2C0 |
| [Master](../review/2026-12-26-publication-02-final/main.tex) | Assembly | EDC3F148B91E |
| [Introduction](../review/2026-12-26-publication-02-final/sections/introduction.tex) | Extent of draft | 34558A85E1F4 |
| [Offline](../review/2026-12-26-publication-02.html) | Article §4 | 2F5674B95200 |

The preview of C5BF1CE420E5 has 671 formulas, 78 labels and seven bibliography entries. Native TeX and PDF layout inspection remain unavailable. Checks concern bytes, formulas, references and selected arithmetic. The global audit remains pending.

## Next implication

[Reconstruction](L44.md) must recover the separate field and slope norms with the initial ball. In particular, for $A$ the inverse map, test
$$
 \|(\omega_j\mu_j^{\gamma+\delta}\sup_I\|[P_j,A]v\|_2)_j\|_{\ell^2}
 \stackrel{?}{\lesssim}\delta_p\|v\|_{X_{\gamma,\omega}(I)}
$$
even when one or both weight gaps are zero. The later propagation proof still needs a comparison from one trace.
