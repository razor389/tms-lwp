# L60-05 · Focused comparison and immersion citation

27 December 2026 · [Assignment](L60.md) · [Edition 17](../review/2026-12-27-publication-17.html) · Interim disposition

**Scope.** These checks cover the end of §16, §17 and its use in §§18–19 under the inputs of the focused report, and one contextual citation in §1. L60 remains open. This report is separate from the coming skeptical reading of the entire paper.

## Local comparison

The [calculation](L60-02-increments.md) and [independent referee](L60-03-cones.md) agree on the signs, end faces, order of the thresholds and conclusion. Both grant Lemma 3, speed-one equality for smooth graphs in §15, and the interior smoothing and short smooth estimates in §16. Their place in the complete argument is checked in the [global disposition](L59-06-result.md). The conclusion identifies an arbitrary allowed competitor with the reference. It does not compare two solutions known only to have the lower local slope order without that reference.

* Zero extension of the restricted velocity loses control of the global negative norm, even on arbitrarily small rescalings of the collar example. Section 17 reflects with $\sum_i c_i/i=-1$, cancelling the trace of the dual test. The countertest concerns a discarded shortcut.
* A restart at $\epsilon(a+h)$ has $R_j\le c_L/2$ from the fixed launch, and the new launch has $R_j\le c_L/(2C_{\rm ph})$. For $h<0$ the fixed launch must still agree with the smoothed trace beyond the original radius. The correction at cones lines 123–130 and its use at lines 328–335 give this for a collar whose width may depend on $a,j$. No derivative of the chosen family of extensions is used.
* Write $C_f2^{-11j/6}$ for the uniform negative norm bound on the velocity defect. Its spatial row vanishes, so restriction costs at most one on this term. One may take $C=C_L C_f$ in (17.14) and $C_4=\max(2,C_L,2C_L C_f)$ in (17.15). Fix $a_*$ last with $a_*\log_2 C_4<11/6-\theta$. This gives (17.16) uniformly through first contact, including a contact at an end face.

**Editorial decision.** Preserve the current text at cones lines 347–351 and 382–385. The explicit constants suggested by the reviewer follow from the preceding propagation and triangle inequalities. Retain the above values and boundary test for the specialist guide. No repair of the proof is required here.

## Historical comparison

The [source check](L60-01-immersion.md) and [independent review](L60-04-literature.md) support the description of [Moschidis and Rodnianski v1](https://arxiv.org/abs/2504.01244v1) in introduction lines 29–54. Read the attribution to [Theorems 3.2–3.3](https://arxiv.org/pdf/2504.01244v1#page=17) as reporting the authors' statements. Preserve the existence and uniqueness hypotheses separately and the qualification from Remark 1. The paper makes no priority claim for the exponent.

An issue raised in source review concerns an inference about the **given** frame. At [§10, p. 88](https://arxiv.org/pdf/2504.01244v1#page=88) compare the use of (3.10) with [Lemma 8.1, (8.2), p. 78](https://arxiv.org/pdf/2504.01244v1#page=78). On two identical flat developments in codimension two rotate both constant normal frames by the same fixed nonidentity rotation. The matching condition is unchanged, the derivatives and normal connection in [the displayed estimates, p. 18](https://arxiv.org/pdf/2504.01244v1#page=18) vanish and the data distance is zero. The rotated frame need not agree with the coordinate frame required by (8.2) at zero distance. Thus the literal inference for the given frame requires attention to normalization. This example admits the standard frame and has identical developments. It raises no counterexample to the stated uniqueness conclusion.

There is also a quantifier to watch in [§5, Step 2, (5.4)–(5.5), p. 29](https://arxiv.org/pdf/2504.01244v1#page=29). For zero perturbation of the initial data the time-rescaled plane $Y(t,x)=(ct,x,0)$, $c>0$, is a development under [Definition 2.3, p. 13](https://arxiv.org/pdf/2504.01244v1#page=13). The estimate on the initial differential in (5.5) would require the identity there. This retains lapse $c$ on that slice, whereas [Definition 4.2, (4.7), p. 19](https://arxiv.org/pdf/2504.01244v1#page=19) imposes mean lapse one. At $c\ne1$ this tests the universal reading of Step 2. The flat data have a normalized development with $c=1$. No failure of the existence statement follows.

**Disposition.** These are limitations on literal auxiliary inferences for arbitrary representatives. The manuscript uses neither as an input. No adverse conclusion on the external theorems is drawn. During the consolidated editorial pass use explicit statement-level attribution for both theorems. Retain the distinction between existence in a balanced gauge, local geometric uniqueness under its own hypotheses and the physical graph formulation. Do not import a proposed normalization or add a priority assertion. The bounded search is evidence about the papers located only. The remaining six references, complete skeptical review and coordinated editorial review are pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Source check](L60-01-immersion.md) | §1 historical comparison | 0ACFCA44781D |
| [Signed increments](L60-02-increments.md) | §17 test and reconstruction | 8EBBCD12A2C1 |
| [Independent proof check](L60-03-cones.md) | §§16–19 uses | 8D63CEDAEAF8 |
| [Independent source check](L60-04-literature.md) | cited edition and bounded search | D8B1A635D435 |
| [Global disposition](L59-06-result.md) | whole proof review | 32AA8FF6694C |
| [Cone comparison](../review/2026-12-27-publication-17-final/sections/cones.tex) | (17.14)–(17.16) | 000FA001E00B |
| [Immersion reference](../review/2026-12-27-publication-17-final/sections/introduction.tex) | lines 29–54 | 702644CE278D |
