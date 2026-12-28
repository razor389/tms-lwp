# L60-01 · Immersion and graph formulations

27 December 2026 · [L60](L60.md) · Initial source check for independent verification

I checked [Moschidis and Rodnianski, arXiv:2504.01244v1, 1 April 2025](https://arxiv.org/abs/2504.01244v1) against the contextual comparison in §1. The title, authors and year agree with the cited edition.

* In [§2.3, p. 13](https://arxiv.org/pdf/2504.01244v1#page=13) the initial pair specifies the spacelike immersion and a unit timelike vector orthogonal to that initial image. This vector lies in the development's tangent space at the initial slice. It plays a different role from the normal bundle frame of the spacetime immersion and from our null section normal $N$.
* [Theorem 3.2 and the following paragraph, p. 17](https://arxiv.org/pdf/2504.01244v1#page=17) give the small perturbation theorem on the three-torus at $s>5/2+1/6=8/3$, with normal frame and balanced gauge in the construction. The transverse dimension $n-3$ may be positive and arbitrary. The data norm in (3.1) measures the pair relative to the flat pair.
* [Theorem 3.3, (3.6)–(3.11), p. 18](https://arxiv.org/pdf/2504.01244v1#page=18) requires finite data norm, matching initial normal frames and smallness of (3.7)–(3.10) for **each** development in its gauge. The conclusion locally identifies the immersions by a $C^1$ change of parameters. Remark 1 there discusses finite-speed extensions, including asymptotically flat data and relaxation of smallness. Keep that qualification visible. Do not transfer (3.1) into Theorem 3.3.
* [§2.4, Remark 2, p. 14](https://arxiv.org/pdf/2504.01244v1#page=14) distinguishes component changes and changes of slices in mixed norms. On a fixed small box containing zero the example in the article has norm $O(\epsilon^{1/2})$ in the old coordinates. After the shear, every time in a fixed small interval has an interior point $x_1=-t/\delta$ where the value is one. Continuity gives the same lower bound for the essential supremum. This tests arbitrary functions only.

**Disposition for this check.** The wording in introduction lines 29–54 respects these distinctions. Our physical coordinates prescribe the time slices and the competitor class in Theorem 1 uses local slope control and the timelike margin. No transfer of a mixed estimate or of a uniqueness theorem through a new foliation is used. This comparison entails no claim that the numerical threshold is new, or that an alternative reduction is impossible. Independent review, other sources and the current literature search remain open.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Historical discussion](../review/2026-12-27-publication-17-final/sections/introduction.tex) | lines 29–54 | 702644CE278D |
| [Theorem 1](../review/2026-12-27-publication-17-final/sections/theorem.tex) | (1.4)–(1.6) | 7BA10FD03844 |
| [Bibliography](../review/2026-12-27-publication-17-final/references.tex) | entry mr | 8A60E3F5EC12 |
