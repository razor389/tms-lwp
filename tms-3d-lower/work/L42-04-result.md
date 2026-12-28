# L42 · Scope and first integrated sections

26 December 2026 · [Card](L42.md) · [Master](../publication/main.tex) · [Read the partial article](../review/2026-12-26-publication-01.html) · [Register](../notes/publication.md) · [Provenance](../notes/publication-provenance.md)

## Decision

Freeze the scope at the strict physical Cauchy theorem in §1, including the local competitor class, continuity, persistence and restart. The data are general uniformly timelike real $H^s\times H^{s-1}$ traces, $8/3<s<\infty$. The time uses only the lower slope bound at $r=\min(s-1,7/4)$, timelike margin, $r$ and fixed profiles. Fixing the common radius turns the physical estimate with $R^{-b}$ into the claimed inhomogeneous bound. The full-slab mass norm is weaker than the standalone subinterval modulus. No higher norm is used to choose the time.

[The composition audit](L36-05-result.md) and [overview](L37-04-result.md) support the target with the quantifiers of [L35](L35-04-result.md). The register records why the extra claims of L36–40 and the weighted theorem are omitted. Retain the closed lower exponent in the a priori tools for rough competitors. No endpoint research is a prerequisite. L41 stays deferred.

Only §§2–3 currently supply integrated proofs. The statement is a target for the whole article. The integrated manuscript does not yet establish the Cauchy theorem. The cited literature in §1 supplies context, with no geometric estimate assumed from a different foliation.

## Review record and resolutions

The initial input to each report is identified there. For the versions before corrections see [the submitted article](../review/2026-12-26-publication-01-submitted/main.tex). The final labels and digests are in the provenance table.

1. [Frame derivation](L42-01-frame.md) and [geometry and trace review](L42-03-geometry.md). The latter used the article as its mathematical source. Orthogonal projection makes the change in the column normal to the new tangent plane. Its tangential derivative therefore pays the size of the increment times the derivative of the plane. Normalization sees the full covariant derivative through the Gram differential. In the true time row the needed bound is for $\mathsf S_j\partial_t q$, using spatial multiplier control and all higher returns. With $d_j=\|P_jq\|_\infty$ and the article's $\Lambda_j$, Cauchy–Schwarz gives
$$
 \sum_{j>l}d_j\Lambda_j
 \le B_{>l}\big\|(2^{-j/2}\Lambda_j)_j\big\|_2
 \lesssim B_{>l}B.
$$
   The convolution is with $2^{-|j-k|/2}$. This retains the mixed tail and all columns. The rough trace proof uses the signed time flux before invoking time differentiability. Accepted the proposed clarifications. State harmonicity on a smooth solution, define the scalar wave operator, restrict the constant convention to smooth estimates, name the normalized frames and specify interior testing and included faces. Local trace constants may also depend on the cutoff and local bounds.
2. [Energy review](L42-03b-energy.md) using the integrated statements and proofs only. The speed-two exhaustion and both senses of time give finite energy from one trace, including the estimate with coefficient one. The mixed curl in the test with a final time layer of width $\lambda^{-2}$ cannot be discarded. Both frame slots and the density from the subtracted action are retained. Replaced the undefined script font command by the fraktur operator, distinct from the vertical linearization, and renamed elapsed time to $\sigma$ to reserve $u$.
3. [Scope and outline review](L42-03c-scope.md). Retained the theorem. The first paragraph of the strategy now imposes the full smooth class on the whole closed slab. The averaged difference uses a projected immersion chord and translates scalar entries in spacetime. Projection of one translated form to the other tangent space did not describe the actual comparison. The graph-volume mean and the two half intervals matter.
4. The outline assigned too much to $\mathcal V=(\lambda/M_k)\mathcal J_k$ alone. With $U=M_k^2|D|/\lambda$, the mixed size is $\sqrt{U\mathcal V}=\sqrt{M_k|D|\mathcal J_k}$. The corrected $L^1_D L^2_x$ cost is $O(\sqrt{U\mathcal V}+\mathcal V)$ for the scalar wave with prefactor $\lambda^{-1}$, summing the two input signs. At the tilted anchor of L42-03c the Hessian kills $V=(1,\omega)$, hence its trace is the spatial trace minus its $\omega\omega$ entry. The nonzero linear coefficient for transverse Hessian and $\ell\cdot V\ne0$ excludes a bound by $\mathcal V$ alone. This tests a discarded description of the error. The operator lemma already has the mixed term.
5. [Fresh review of corrections](L42-03e-corrections.md), including an independent check of the tilted example. The [intermediate outline](../review/2026-12-26-publication-01-outline.tex) was reviewed with the revised proofs of §§2–3. To exclude both stronger readings identified there, the final outline states the normalized length $0<|I|\le1$, chooses the interior launch by the integrand average, prescribes the spatially affine phase at launch and displays the annular operator with both signs and full output. Arbitrary optical functions on a plane need not have zero wave error. A plane on an arbitrarily long interval would also violate the stated constant count.
6. [Original sources](L42-02-literature.md) and [independent attribution review](L42-03d-references.md). Switched the Szeftel citation to the [published version](https://www.numdam.org/item/10.24033/asens.2309.pdf#page=10). Theorem 2.8 assumes (2.19) and Proposition 3.1 assumes (3.3). Proposition 3.5 provides the dispersive input, used together with the slice estimate. The report's bounded-amplitude test is a warning against importing the more general preprint statement. The paper requires its own fixed-time estimate. Retain “states” for Ettinger and use no uniqueness inference from that source. The report tests a difference identity separately. The historical paragraph now repeats the competitor margin. The search establishes neither exhaustiveness nor priority. All seven references are contextual. Recheck new versions at final freeze.

## Remaining proof and checks

The first missing assertion in the strategy is $\mu_j^r\sup_I\|P_jq\|_2\lesssim C_j$ under the temporary hypotheses. The first intermediate step for [L43](L43.md) is
$$
 \left\|\mathsf S_j\left(
 dA^i[\partial_t q]\partial_i q-dA^i[\partial_i q]\partial_t q
 \right)\right\|_\infty
 \stackrel{?}{\lesssim}\mu_j^{3/2-(r-3/2)}\|q(t)\|_{H^r}B(t).
$$
This follows a divergence decomposition of $\partial_t^2 q$. Do not use a truncated minimal equation. Propagation, the optical family, operator estimates, observation, bootstrap, construction, comparison, localization and the flow proof remain to be integrated and independently checked. No global or external audit has taken place.

The [offline edition](../review/2026-12-26-publication-01.html) uses the local MathML renderer. The [build record](../publication/README.md) lists native compilation, the log and layout checks still outstanding. There was no native engine and no external distribution. Structural and arithmetic tests do not certify the estimates.

Edition 01 has 453 formulas, 52 labels and seven references. The combined source prefix is 88C56ADD9EEF. See the [section register](../notes/publication.md) for later reviews. The [archived source](../review/2026-12-26-publication-01-final/main.tex) preserves the partial edition. The local project check, SHA and label checks, formula round trip, Markdown math checks and scale arithmetic at $11/4$ and $8/3$ passed. Native PDF, typography and external verification remain pending.

| Evidence | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L42.md) | Full frame | EA8E0CB41BBF |
| [Frame](L42-01-frame.md) | Derivation | 4C2C4CFAEFB2 |
| [Literature](L42-02-literature.md) | Primary editions with the Szeftel change above | 46D78E4CA699 |
| [Geometry](L42-03-geometry.md) | Geometry and rough traces | FC582045193B |
| [Energy](L42-03b-energy.md) | Slice estimates | A9D30016C843 |
| [Scope](L42-03c-scope.md) | Theorem and strategy | D40AF5B7F62C |
| [Attribution](L42-03d-references.md) | Published Szeftel edition and other references | 0B9DA715F103 |
| [Corrections](L42-03e-corrections.md) | Wave error and scope | 7430B323FF68 |
| [Intermediate outline](../review/2026-12-26-publication-01-outline.tex) | Before specifying the initial phase | CA4B4BE2E385 |
