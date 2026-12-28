# L62-12 · The unweighted paper, version 03

28 December 2026 · [Assignment](L62.md), [manuscript](../endpoint/main.tex), [offline reading copy](../review/2026-12-28-endpoint-03.html), [proof map](../notes/endpoint.md), [reader guide](../review/2026-12-28-endpoint-specialist-guide.md), [paired archive](../review/2026-12-28-endpoint-specialist.zip)

## Decision

The integrated proof supports Theorem 1 at the level of the completed internal mathematical reviews. No indispensable estimate in the indicated proof remains unresolved in those readings. This is a research draft for independent assessment. There is no external mathematical certification, native PDF, authorship assignment or distribution.

The article is a sequel to I. Use the exact 27 December 2026 edition 18 supplied alongside it. That edition, its earlier guide and its 27-member package have been preserved. The statement in I §1.3 about equality describes the earlier argument. The new paper gives a different summation after I (12.12), leaving that historical statement intact.

For $G=(\phi_1,\partial_z\phi_0)$ and $r=5/3$ take real data in $H^{r+1}\times H^r$ with $\|G\|_{H^r}\le M_0$, $Q(G)\ge q_0>0$. Theorem 1 gives a symmetric closed interval depending only on these two bounds, margin at least $3q_0/4$, strong height and slope topologies, continuity for converging data, and (1.2) between any two faces for constructed solutions. Uniqueness includes local distributional competitors with matching traces, local $L^\infty_\tau H^r_z$ slope up to the faces and positive essential margin on each compact subcylinder. There is no logarithmic weight, extra trace norm, varying time foliation or assertion of sharpness. Higher estimates, continuation and arbitrary scalar propagation on the physical slab are outside the theorem.

## Why the new sum works

The essential observation is (3.1) applied to geometric columns. The input $W$ in that proposition is arbitrary through the two faces with finite energy and both sources, and only its output is projected. The lower test (5.1) must see the slope of the same exact graph. On a closed time interval $K$ at $\lambda h\ge1$, Proposition 3 and the column bound in Proposition 2 give
$$
 \lambda^{-1}\sum_S\|P_jG_j\|_{L^2_SL^\infty_x}^2
   \lesssim \lambda\nu D_j(K)^2(h^{1/3}+x_K).
$$
The sum includes every column. This is [G-16 (1)](M0.G-16-audit.md). Lemma 5 recovers the slope. The power $\lambda\nu=\lambda^{4/3}$ matches the unit-weight energy in (2.6). The ball and short regime are included in Proposition 8. Absorption follows after fixing the constants on the smooth bootstrap. A summed inequality alone would require a separate proof of the block tails.

The delicate points are the signed recovery on the shrinking caps, the mass floor on an entire interval and the strip bound at growing optical budget. In (6.9) subtract the displacement before bounding the angular derivative error. The area removed then uses $G^2\mathcal V=o(1)$ while $\mathcal V$ itself can grow. At most boundedly many retained caps per cube, or two full signs combined before launch, pay the principal squared cost $O(m)$ per interval per unit normalized energy. An extra $m^\delta$, $\delta>0$, at this point would invalidate this summation. The larger polynomial costs are confined to power savings in frequency. The proof does not decrease the single-interval logarithmic upper bound.

## Dispositions

- [Integration](L62-00-derivation.md), [directional reconstruction](L62-01-projections.md), [comparison waves](L62-02-optics.md) and [evolution](L62-03-evolution.md) specify the derivations and versioned sources. Independent readers checked [inputs and projections](L62-04-projection-review.md), [optics](L62-05-wave-review.md), [grid, currents and assembly of the estimates](L62-06-current-review.md) and [the evolution through the physical theorem](L62-07-evolution-review.md). Each of these conditional reviews used the other printed statements within its stated remit.
- The [first full reading](L62-08-reader.md) and [source and editorial review](L62-09-editorial.md) reinforce the domain objections. Accept all material corrections in [the repairs](L62-10-repairs.md). A disconnected closed set can make the denominator vanish on the zero graph. A flat antipode disproves a global reading of (6.11). Specify closed subintervals, normalized rescaled bumps and the restricted cap before extending by cutoffs. The [amendment referee](L62-11-amendment-review.md) rechecked those changes through (7.1).
- The [joint proof audit](L62-11b-joint.md) read the amended proof C76A750B68A0. The [specialist simulation](L62-11c-specialist.md) read the final text A36768CF0620 without access to the private chain. Both found the implications supported on the given inputs. The use of (6.14) is global after cutoff extension as in the text before (6.12). This point and the meaning of a common launch time, with different inputs, are made explicit in the guide.
- The [package audit](L62-11d-package.md) and [guide recheck](L62-11e-recheck.md) verified the paired archive. The guide specifies output localization, applicability of I, the timing of the two manuscripts, extraction and compilation. Its I (14.2) link gives the Jacobi size and envelope bound. The product estimate is the next display, I (14.3).

## Checks and remaining work

The [private archive](../review/2026-12-28-endpoint-specialist.zip) contains 40 members with 39 manifest entries. Its SHA-256 is DB3337C9D5312000ADF57216A9031CB66749E2694E82F13E68B3F8EACB6733EC. The endpoint edition has 1,606 checked formula annotations, 73 numbered displays, 120 labels and 42 citations. Run the [local checks](../endpoint/README.md) including the paired verification. No native engine was available. The display inspection list is based on symbol counts only. Fonts, physical page layout, native warnings, visual browser rendering and external mathematical scrutiny remain unchecked.

[L63](L63.md) handles substantive feedback and native typesetting. The next supplementary D2 test concerns [D-139 (9)](M0.D-139-result.md) and the next B1/B2 and D1 test is [B2-98 (4)](M0.B2-98-result.md). Neither is needed for this proof. The single-interval logarithm, previous exact-graph failures of comparisons, and the D3 alternative count retain their original scope.

## Verified versions

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [main](../review/2026-12-28-endpoint-03-final/main.tex) | article order and edition | 41EF62AA0385 |
| [references](../review/2026-12-28-endpoint-03-final/references.tex) | article order and edition | 27645618B067 |
| [introduction](../review/2026-12-28-endpoint-03-final/sections/introduction.tex) | §1 | 5DAF4FAB1E7E |
| [inputs](../review/2026-12-28-endpoint-03-final/sections/inputs.tex) | §2 | 30C246FC7B66 |
| [grid](../review/2026-12-28-endpoint-03-final/sections/grid.tex) | §3 | C396C1FA378C |
| [projections](../review/2026-12-28-endpoint-03-final/sections/projections.tex) | §4 | 3BA3D75C42D7 |
| [currents](../review/2026-12-28-endpoint-03-final/sections/currents.tex) | §5 | 717619C4BC43 |
| [optics](../review/2026-12-28-endpoint-03-final/sections/optics.tex) | §6 | 34679B5201A1 |
| [observation](../review/2026-12-28-endpoint-03-final/sections/observation.tex) | §7 | 7CD10BD683FD |
| [evolution](../review/2026-12-28-endpoint-03-final/sections/evolution.tex) | §8 | 3634DE7B6657 |
| [uniqueness](../review/2026-12-28-endpoint-03-final/sections/uniqueness.tex) | §9 | FA21E9741C0A |
| [assembly](../review/2026-12-28-endpoint-03-final/sections/assembly.tex) | §10 | F497B2F21280 |
| [00-derivation](L62-00-derivation.md) | scope and disposition above | 788FE0EB5342 |
| [01-projections](L62-01-projections.md) | scope and disposition above | 87144B0EB8CE |
| [02-optics](L62-02-optics.md) | scope and disposition above | 84698F5A5559 |
| [03-evolution](L62-03-evolution.md) | scope and disposition above | AB96748CA332 |
| [04-projection-review](L62-04-projection-review.md) | scope and disposition above | AD97872E170B |
| [05-wave-review](L62-05-wave-review.md) | scope and disposition above | 32334AA4FD19 |
| [06-current-review](L62-06-current-review.md) | scope and disposition above | 1606507BCBF2 |
| [07-evolution-review](L62-07-evolution-review.md) | scope and disposition above | 335BBF5EDEAF |
| [08-reader](L62-08-reader.md) | scope and disposition above | A4F374966ECF |
| [09-editorial](L62-09-editorial.md) | scope and disposition above | AF8F615EA894 |
| [10-repairs](L62-10-repairs.md) | scope and disposition above | 8AF75517B238 |
| [11-amendment-review](L62-11-amendment-review.md) | scope and disposition above | BB99D4BF0816 |
| [11b-joint](L62-11b-joint.md) | scope and disposition above | BD5680612E9A |
| [11c-specialist](L62-11c-specialist.md) | scope and disposition above | A298926FEEEA |
| [11d-package](L62-11d-package.md) | scope and disposition above | 8A0A7CAFF8DB |
| [11e-recheck](L62-11e-recheck.md) | scope and disposition above | 55E0002ABC5B |
| [endpoint-03.html](../review/2026-12-28-endpoint-03.html) | reader file | 0F4A5B01CD82 |
| [endpoint-specialist-guide.md](../review/2026-12-28-endpoint-specialist-guide.md) | reader file | BC3E91155A88 |
| [endpoint-specialist.zip](../review/2026-12-28-endpoint-specialist.zip) | reader file | DB3337C9D531 |
| [L61 archive](../review/2026-12-27-specialist-final.zip) | frozen companion package | 9F0F30C027E5 |
