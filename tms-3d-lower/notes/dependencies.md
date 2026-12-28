# Comparison and proof dependencies

## What changes

The [parent review guide](../../tex/REVIEW.md), [audit](../../work/M1-01.md)
and [regularity note](../../work/M1-02.md) identify two distinct
costs in the [original argument](../../tex/endpoint.tex). The proof
controls a connection on each graph slice and also pays for the
number of short propagation intervals. Changing one estimate may
leave the other restriction in force.

The [two-dimensional draft](../../tms-2d/tex/graphs.tex) uses the full
covariant frame derivative in $L^\infty_x$, estimates increments
of the contracted Codazzi source and propagates one sequence of
frequency bounds over the entire interval. The central question
here is whether those steps suffice in three space dimensions.
The [two-dimensional audit](../../tms-2d/work/D24-audit.md) also
identifies separate inputs to stability and rough comparison.

## Order of investigation

[L0](../work/L0.md), [L1](../work/L1.md), [L2](../work/L2.md),
[L3](../work/L3.md), [L4](../work/L4.md), [L5](../work/L5.md),
[L6](../work/L6.md), [L7](../work/L7.md), [L8](../work/L8.md),
[L9](../work/L9.md), [L10](../work/L10.md) and [L11](../work/L11.md)
are individually audited. [L12](../work/L12-05-result.md)
checks the full strict composition. The
[L13](../tex/frame.tex), [L14](../tex/source.tex),
[L15](../tex/translations.tex), [L16](../tex/current.tex),
[L17](../tex/reconstruction.tex), [L18](../tex/chords.tex),
[L19](../tex/propagation.tex), [L20](../tex/rays.tex),
[L21](../tex/fixedtime.tex), [L22](../tex/error.tex),
[L23](../tex/dispersion.tex), [L24](../tex/transfer.tex),
[L25](../tex/counting.tex), [L26](../tex/higher.tex),
[L27](../tex/construction.tex), [L28](../tex/jacobi.tex),
[L29](../tex/comparison.tex), [L30](../tex/balls.tex),
[L31](../tex/completion.tex), [L32](../tex/uniqueness.tex)
[L33](../tex/local.tex), [L34](../tex/assembly.tex)
and [L35](../tex/flow.tex)
manuscript modules have passed
internal review. [L36](../work/L36-05-result.md) checked
their composition. The [L37 overview](../tex/overview.tex)
and [local result](../work/L37-04-result.md) have passed review.
[L38](../work/L38-04-result.md) and [L39](../work/L39-04-result.md)
give a separate [stability supplement](../tex/stability.tex)
on one plane and on physical slices. The
[higher comparison](../work/L40-04-result.md) has passed
separate review. [L42](../work/L42-04-result.md) freezes the
[publication scope](publication.md) and leaves L41 deferred. The
[M0.B revisit](../work/L23-02-observation.md) covers the
single-interval logarithm and exact annular slope tests.

| Step | Required input and output | Read-only starting points |
|---|---|---|
| L0. Frame and source | Given smooth exact graph → [full derivative, spatial and time increments, translations](../work/L0-04-result.md) with [independent audit](../work/L0-03-audit.md) | Two-dimensional [§11](../../tms-2d/tex/frame.tex) and [§§21](../../tms-2d/tex/reconstruction.tex), [22](../../tms-2d/tex/source.tex), [23](../../tms-2d/tex/translations.tex) |
| [L1. Current and reconstruction](../work/L1.md) | [Energy and reconstruction](../work/L1-04-result.md) from L0, the ball trace and $W_\gamma$, with [independent audit](../work/L1-03-audit.md) | [§12](../../tms-2d/tex/current.tex), [§21](../../tms-2d/tex/reconstruction.tex) |
| [L2. Propagation](../work/L2.md) | L0 and L1 plus projected chord averages and face comparison → [all block suprema from one trace and $\mathcal I$](../work/L2-04-result.md), with [independent audit](../work/L2-03-audit.md) | [Chords](../../tms-2d/tex/chords.tex), [averages](../../tms-2d/tex/average.tex), [§§24–29](../../tms-2d/tex/thin.tex) through [propagation](../../tms-2d/tex/propagation.tex) |
| [L3. Coarse graph and rays](../work/L3.md) | Exact graph and bounds on one interval → [coarse derivatives, optical function and corrected phase defects](../work/L3-04-result.md) with [independent audit](../work/L3-03-audit.md) | [Parent optics](../../tex/optics.tex), [coarse graph](../../tms-2d/tex/coarse.tex), [eikonal](../../tms-2d/tex/eikonal.tex) |
| [L4. Scalar comparison](../work/L4.md) | L3 and the tail → [fixed-time bounds, projected initialization and forcing](../work/L4-04-result.md) with [independent audit](../work/L4-03-audit.md) | [Parent optics](../../tex/optics.tex), [fixed time](../../tms-2d/tex/fixedtime.tex), [wave error](../../tms-2d/tex/error.tex) |
| [L5. Scalar dispersion](../work/L5.md) | Comparison waves → [spacetime bounds on one interval](../work/L5-04-result.md) with [fresh audit](../work/L5-03-audit.md) | [Parent optics](../../tex/optics.tex), [two-dimensional dispersion](../../tms-2d/tex/dispersion.tex) |
| [L6. One-forms](../work/L6.md) | L0–L2, L4–L5 and small full mass on one interval → [projected observation for unrestricted one-forms](../work/L6-04-result.md) with [fresh audit](../work/L6-03-audit.md) | [Chord](../../tms-2d/tex/chords.tex), [recovery](../../tms-2d/tex/recovery.tex), [one-forms](../../tms-2d/tex/oneforms.tex) and [exact-wave tests](../../tms-2d/tex/exactwaves.tex) |
| L6. Codazzi localization | Observation plus L0–L2 → [annular estimates on the actual fields](../work/L6-04-result.md) with input size $D_j(K)$, [audited](../work/L6-03-audit.md) | [Codazzi grid](../../tms-2d/tex/codazzigrid.tex) |
| [L7. Interval count](../work/L7.md) | Propagation and localized estimates → [strict improvement for $8/3<s\le11/4$ and weighted substitute at equality](../work/L7-04-result.md) with [fresh audit](../work/L7-03-audit.md) | [Grid](../../tms-2d/tex/codazzigrid.tex), [initial bounds](../../tms-2d/tex/initialbounds.tex), [parent evolution](../../tex/evolution.tex) |
| [M0. Jacobi forcing](../work/M0.md) | L6–L7 and the one-form current → [forced energy and pairing (M0.3)](../work/M0-09-result.md) for given smooth solutions, [audited](../work/M0-08-audit.md) | [Independent proof](../work/M0-07-forcing.md) |
| [L8. Higher covariant energy](../work/L8.md) | L0, L1 and spatial products → [every higher energy](../work/L8-04-result.md). L2, L6–L7 and the three-input estimate give the mixed time power. [Fresh audit and exact order-four test](../work/L8-03-audit.md) | [Higher energies](../../tms-2d/tex/higher.tex), [smooth evolution](../../tex/evolution.tex) |
| [L9. Smooth construction and comparison](../work/L9.md) | Symmetric cutoff system and L7–L8 → common smooth interval. M0-09 (4) and finite increments → [uniform comparison and all positive real orders](../work/L9-04-result.md), [audited](../work/L9-03-audit.md) | [Smooth graphs](../../tms-2d/tex/smoothgraphs.tex), [local construction](../../tex/evolution.tex) |
| [L10. Rough flow near a plane](../work/L10.md) | L9-04 (3)–(5), flux, curl and physical localization → [strong completion, continuity and comparison](../work/L10-04-result.md) with [fresh audit](../work/L10-03-audit.md) | [Path test](../work/L9-03-audit.md), [limit](../../tex/limit.tex) |
| [L11. Physical patching](../work/L11.md) | L10-02 (4)–(8), L10-01 (F2), (F13)–(F14) and patch summation → [general Cauchy theorem](../work/L11-04-result.md) with [fresh audit](../work/L11-03-audit.md) | [Patching](../../tex/patching.tex), [two-dimensional guide](../../tms-2d/work/D24-audit.md) |
| [L12. Composition](../work/L12-05-result.md) · [Fresh review](../work/L12-04-audit.md) | (L12.1)–(L12.2), physical limit and continuation at $s>8/3$ | [Observation](../work/L12-01-observation.md), [energy](../work/L12-02-energy.md), [completion](../work/L12-03-completion.md) from L0–L11 and [Jacobi](../work/M0-09-result.md) |
| [L13. Frame manuscript](../work/L13-04-result.md) | Graph equation → [Lemma 1](../tex/frame.tex), including the mixed tail in (L13.4) and two exact tests | [Projection](../work/L13-01-projection.md), [time row](../work/L13-02-time.md), [independent review](../work/L13-03-audit.md) |
| [L14. Differentiated sources](../work/L14-04-result.md) | L13 → [two cutoff derivatives and both source increments](../tex/source.tex). The time input is necessary by the [additional test](../work/L14-03b-source.md) and [second check](../work/L14-03c-check.md). | [Geometry](../work/L14-01-geometry.md), [energy](../work/L14-02-time.md), [independent audit](../work/L14-03-audit.md) |
| [L15. Translations](../work/L15-04-result.md) | L13–L14 → [translated fields, integrated differences and weights](../tex/translations.tex) with [fresh review](../work/L15-03-audit.md) | [Field increments](../work/L15-01-energy.md), [summation](../work/L15-02-weights.md), [sharp gap constants](../work/L15-02b-square.md), [supplement review](../work/L15-03b-audit.md), [fixed-weight check](../work/L15-03c-column.md) |
| [L16. One-form current](../work/L16-04-result.md) | L13–L14 → [strong traces from one finite slice, Codazzi energy and slope conservation](../tex/current.tex) with [fresh review](../work/L16-03-audit.md) | [Energy](../work/L16-01-energy.md), [geometry](../work/L16-02-geometry.md), [sharp slope growth](../work/L16-02b-slope.md) and [supplement review](../work/L16-03b-slope.md) |
| [L17. Reconstruction](../work/L17-04-result.md) | L13 → [weighted maps, sharp gain and a necessary ball](../tex/reconstruction.tex). L14–L16 also enter the short interval bound. The absolute differentiated estimate fails even on a horizontal plane. | [Energy](../work/L17-01-energy.md), [weights](../work/L17-02-weights.md), [fresh audit](../work/L17-03-audit.md) |
| [L18. Projected chords](../work/L18-04-result.md) | L13–L17 → [simultaneous derivatives, sharp mean correction and localized averaged energy](../tex/chords.tex) on each closed half, without small mass | [Geometry](../work/L18-01-geometry.md), [energy](../work/L18-02-energy.md), [fresh audit](../work/L18-03-audit.md) |
| [L19. Flat comparison and propagation](../work/L19-04-result.md) | L13–L18 → [midpoint norm identity and propagation](../tex/propagation.tex) from a single trace on a common partition, with strict weight margins | [Energy](../work/L19-01-energy.md), [weights](../work/L19-02-weights.md), [fresh review](../work/L19-03-audit.md) |
| [L20. Coarse graph and rays](../work/L20-04-result.md) | L13–L14 → [cutoff and ray lemmas](../tex/rays.tex), sharp time tilt and global inverse for small $E,D$ | [Linear variations](../work/L20-01-rays.md), [cutoff](../work/L20-02-cutoff.md), [fresh audit](../work/L20-03-audit.md) |
| [L21. Corrected phase and fixed-time operators](../work/L21-04-result.md) | L13, L20 → [fixed-time lemma](../tex/fixedtime.tex) with nine amplitude derivatives and ten profile derivatives for unbounded $\lambda/M$ | [Frequency divergence](../work/L21-01-fixed.md), [kernel multiplier](../work/L21-02-sharp.md), [fresh audit](../work/L21-03-audit.md) |
| [L22. Wave error and Cauchy rows](../work/L22-04-result.md) | L13, L16, L20–L21 → [full lift and forcing](../tex/error.tex) for small $E,D$ with the original anchor, including both edges and low returns | [Traces](../work/L22-01-traces.md), [separate wave estimate](../work/L22-02-wave.md), [fresh audit](../work/L22-03-audit.md) |
| [L23. Sublevels and observation](../work/L23-04-result.md) | L13, L20–L22 → [dispersion](../tex/dispersion.tex) at bounded $G^2\mathcal V$, sharp single-interval observation. All three unrestricted-forcing extensions can fail. | [Geometry](../work/L23-01-cone.md), [sampling](../work/L23-02-observation.md), [full row](../work/L23-02b-degenerate.md), [audit](../work/L23-03-audit.md), [second audit](../work/L23-03b-check.md) |
| [L24. Projected one-forms](../work/L24-04-result.md) | L13–L23 → [recovery, transfer and actual fields](../tex/transfer.tex) including both stationary modes, arbitrary observation measures and $p_t>3$ | [Recovery](../work/L24-01-recovery.md), [transfer](../work/L24-02-transfer.md), [audit](../work/L24-03-audit.md) |
| [L25. Interval counts and mass](../work/L25-04-result.md) | L19–L24 → [optimized count, positive sum and bootstrap](../tex/counting.tex) with both gap thresholds and a significant chain test | [Count](../work/L25-01-count.md), [trace](../work/L25-02-trace.md), [audit](../work/L25-03-audit.md) |
| [L26. Higher covariant energy](../work/L26-04-result.md) | L13–L25 → [all integer orders with one threshold and sharp time gain for mixed products](../tex/higher.tex) | [Current](../work/L26-01-current.md), [products](../work/L26-02-products.md), [audit](../work/L26-03-audit.md) |
| [L27. Smooth construction](../work/L27-04-result.md) | Symmetric slope system and L25–L26 → [cutoff rates, smooth limit, restart and common time](../tex/construction.tex) | [Flow](../work/L27-01-flow.md), [limit](../work/L27-02-limit.md), [audit](../work/L27-03-audit.md) |
| [L28. Jacobi forcing](../work/L28-04-result.md) | L13, L16, L19, L24–L27 → [input sum, vertical conversion and forced energy](../tex/jacobi.tex). Rechecks M0.A and C. | [Products](../work/L28-01-products.md), [vertical equation](../work/L28-02-vertical.md), [audit](../work/L28-03-audit.md) |
| [L29. Smooth comparison](../work/L29-04-result.md) | L25, L27 and L28 → [finite increments, dual comparison and block tails](../tex/comparison.tex) at every $a>-1$. | [Increments](../work/L29-01-increments.md), [orders](../work/L29-02-orders.md), [audit](../work/L29-03-audit.md) |
| [L30. Physical balls](../work/L30-04-result.md) | L16, L25, L27 and L29 → [comparison at speed one](../tex/balls.tex) across physical planes. | [Cones](../work/L30-01-cones.md), [paths](../work/L30-02-paths.md), [audit](../work/L30-03-audit.md) |
| [L31. Strong completion](../work/L31-04-result.md) | L13, L25, L27 and L29–30 → [strong fixed-plane flow](../tex/completion.tex), uniform normalized mass tails, comparison and sharp rates. | [Mass](../work/L31-01-mass.md), [flow](../work/L31-02-flow.md), [audit](../work/L31-03-audit.md) |
| [L32. Rough paths](../work/L32-04-result.md) | L19, L25–29, L31 → [uniqueness on one plane](../tex/uniqueness.tex) against continuous unweighted $H^{5/3}$ slopes. | [Residual](../work/L32-01-commutator.md), [short comparison](../work/L32-02-comparison.md), [review](../work/L32-03-audit.md), [dual check](../work/L32-03b-dual.md) |
| [L33. Local comparison](../work/L33-04-result.md) | L27, L30–32 → [physical cones](../tex/local.tex), comparison with changing planes, equality with one weighted reference. | [Extension](../work/L33-01-extension.md), [target](../work/L33-02-target.md), [distance](../work/L33-02b-localdual.md), [review](../work/L33-03-audit.md), [dual audit](../work/L33-03b-dual.md) |
| [L34. Physical construction](../work/L34-04-result.md) | L31, L33 → [construction from local solutions](../tex/assembly.tex), sharp interval rates and physical uniqueness. | [Cells](../work/L34-01-cells.md), [synthesis](../work/L34-02-patching.md), [cell review](../work/L34-03-audit.md), [physical review](../work/L34-03b-patch.md) |
| [L35. Physical flow](../work/L35-04-result.md) | L25, L29, L31–34 → [physical flow](../tex/flow.tex), changing planes, strong continuity, comparison and continuation. | [Planes](../work/L35-01-planes.md), [balls](../work/L35-02-balls.md), [physical review](../work/L35-03-audit.md), [plane review](../work/L35-03b-planes.md), [observation supplement](../work/L35-03c-focus.md), [review](../work/L35-03d-audit.md) |
| [L36. Composition](../work/L36-05-result.md) · [Guide](../review/2026-12-26-composition.html) | [L13–35 versions](../work/L36.md), [mass](../work/L36-01-mass.md), [flow](../work/L36-02-flow.md), [restart](../work/L36-03-restart.md) | [Mass audit](../work/L36-04-audit.md) · [Physical audit](../work/L36-04b-flow.md). The strict and weighted implications close. Keep temporary envelopes, two counts and output subsets. One-scale restart (4) gives moving concentration (5). |
| [L37. Physical theorem and local concentration](../work/L37-04-result.md) · [Overview](../tex/overview.tex) | L31, L33–36, [trace calculation](../work/L37-01-trace.md), [centers](../work/L37-02-center.md) | [Math audit](../work/L37-03-audit.md) · [Source audit](../work/L37-03b-overview.md). At a fixed singular point (1) reaches the exact radius $d$, with growth on containing balls. The equality norm is weighted. |
| [L38. Stability on one plane](../work/L38-04-result.md) | L13–19, L24–31, L35, L37 → [auxiliary column](../work/L38-01-energy.md), [normal](../work/L38-02b-normal.md), [exact tests](../work/L38-02-sharp.md) | [Normal review](../work/L38-03-audit.md) · [Column review](../work/L38-03b-energy.md) · [Sharpness review](../work/L38-03a-sharp.md). Sharp forced and finite comparison with separate block suprema. At equality retain the weight on variations or the indicated restrictions. |
| [L39. Physical stability](../work/L39-04-result.md) | L29–35, L37–38 → [physical localization](../work/L39-01-physical.md), [sharpness](../work/L39-02-sharp.md), [supplement](../tex/stability.tex) | [Physical review](../work/L39-03-audit.md) · [Exact tests](../work/L39-03a-sharp.md) · [Source review](../work/L39-03b-source.md). (L39.1), grouped inputs and sharp moduli. At equality retain the weighted data. |
| [L41. Higher supplement](../work/L41.md) | L25–35, L38–40 | Deferred. Outside the publication scope. |
| [L42. Scope and first sections](../work/L42-04-result.md) | L13–40 and original editions → theorem, overview, graph geometry, trace and basic energy | [Unified paper](../publication/main.tex) through §3, [section register](publication.md), [provenance](publication-provenance.md). Full proof pending. |
| [L43. Two time derivatives and translations](../work/L43-04-result.md) | Article §§2–3 and L14–15 → full differentiated source and displacement bounds | [§4](../publication/sections/sources.tex), both time rows, source supremum after integration, positive weight gaps. Exact graph hypothesis restored and reviewed. |
| [L44. Weighted reconstruction](../work/L44-03-result.md) | §§2–4 and L17 → closed weight range, ball and recovery of all slope rows | [§5](../publication/sections/reconstruction.tex), positive spatial statements only. Retain two scaled spatial derivatives for §11. |
| [L45. Propagation from a single trace](../work/L45-04-result.md) | §§2–5 and L18–19 → projected chord, averaged energy and envelope | [§6](../publication/sections/propagation.tex), either face, positive weight gaps, actual mass. Retain the local kernel estimates for §11. |
| [L46. Null rays](../work/L46-04-result.md) | §§2,4, L20 and scalar identities of L21 → smoothed immersion, common anchor, full Hessian and signed correction | [§7](../publication/sections/rays.tex), both signs, both faces and scaled angular derivatives. Mean curvature and the pure time derivative retained. |
| [L47. Fixed-time operators](../work/L47-04-result.md) | §7 and L21 → superposition, paired kernels and smooth multiplier comparison | [§8](../publication/sections/operators.tex), common sign, independent height variables, nine amplitude and ten profile derivatives, all spatial outputs. |
| [L48. Cauchy rows and wave error](../work/L48-04-result.md) | §§3,7–8 and L22 → matching at an arbitrary time and full forcing | [§9](../publication/sections/waves.tex), both signs, smooth plateau, sharp data band, full complementary energy and integrated wave error for §11. |
| [L49. Dispersion](../work/L49-04-result.md) | §§7–9 and L23 → angular measure and both time estimates | [§10](../publication/sections/dispersion.tex), original ray chord and bounded forcing budget, all output frequencies, equal-sign kernel, ordinary observation on measurable sets with the logarithm at two. |
| [L50. Transfer](../work/L50-04-result.md) | §§2–6,9–10 and L24 → projected arbitrary one-forms and slope | [§11](../publication/sections/transfer.tex), conservative recovery on both halves, data of the flat average, unrestricted returns, source subdivision before the band, low column subtraction. |
| [L51. Interval count and improvement](../work/L51-04-result.md) | §§6–11 and L25, L36 → [§12](../publication/sections/counting.tex) | Local pass. Both counts, ordinary observations, subset sums and strict improvement on a smooth exact graph from either face. [Paper review](../work/L51-03-article.md). |
| [L52. Integer energies and smooth construction](../work/L52-04-result.md) | §§2–3,12 and L26–27 → [§13](../publication/sections/smooth.tex) | Local pass. All integer orders at one threshold. Use §12 on the exact branch and restart from the actual traces. [Paper review](../work/L52-03-article.md). |
| [L53. Jacobi fields and comparison](../work/L53-04-result.md) | §§2–3,11–13 and L28–29 → [§14](../publication/sections/comparison.tex) | Local pass. Three-factor forcing, both comparisons on a plane and uniform tails. [Review](../work/L53-03-article.md) includes the introduction correction. |
| [L54. Physical cones and completion](../work/L54-04-result.md) | §§2–3,12–14 and L30–31 → [§15](../publication/sections/completion.tex) | [Local pass](../work/L54-03-article.md). Uniform physical comparisons on balls and strong completion at a fixed plane, including normalized observations at fixed gap. |
| [L55. Short comparison](../work/L55-04-result.md) | §§2,12–15 and L32–33 → [§16](../publication/sections/short.tex) | [Local pass](../work/L55-03-article.md). Interior error at order $11/6$ in the negative norm. Smooth comparison and restart on $(1+j)^{-1}$ with the recovered trace bound. |
| [L56. Uniqueness on physical cones](../work/L56-04-result.md) | §§2,15–16 and L33 → [§17](../publication/sections/cones.tex) | [Local pass](../work/L56-03-article.md). Compatible reflection and local comparison in a negative norm. Propagation of equal traces in both directions with a strict reference. |
| [L57. Construction from physical data](../work/L57-04-result.md) | §§2,15,17 and L34 → [§18](../publication/sections/assembly.tex) | [Local pass](../work/L57-03-article.md). Compatible extensions, physical patching, spatial tails and (1.5) on the common slab. |
| [L58. Physical flow](../work/L58-04-result.md) | §§13–18, L35 and L36 → §19, [article review](../work/L58-03-article.md), [orders review](../work/L58-03b-orders.md) | Local pass. (19.1) via the planes of the limit, Lemma 50 at the original threshold, maximal flow and (1.6). The amended abstract specifies fixed $s$. |
| [L59. Independent audit](../work/L59-06-result.md) | [Frozen edition 17](../review/2026-12-27-publication-17-final/main.tex), §§1–19 | Internal pass. One-trace improvement and all grants reconciled through (1.5), uniqueness, persistence and (1.6). |
| [L60. Skeptical and editorial disposition](../work/L60-10-result.md) | Edition 17, original editions, [integrated revision](../work/L60-08-integration.md) | Independent readings and six amended passages checked through final edition 18. No outstanding mathematical objection. |
| [L61. Specialist package](../work/L61-03-result.md) | [Frozen edition 18](../review/2026-12-27-publication-18-final/main.tex), guide and reader | [Final ZIP](../review/2026-12-27-specialist-final.zip) rechecked. Native PDF and visual layout outstanding. No distribution. |

## Persistent secondary track · M0.A, M0.B, M0.D and M0.G at the unweighted endpoint

The primary L-series aims at direct well-posedness for every
$s>8/3$. The unweighted $s=8/3$ investigation is nonblocking.
Follow the [standing workflow](../AGENTS.md) and keep the
[active card](../STATE.md) on the L-series. On continuations
give the primary cycle priority, using the first available
specialist capacity for one bounded endpoint experiment in
parallel. Coordinate D1 with B2 on the next applicable mixed
graph and use B1 thresholds for cascade tests.
No open secondary implication is an input to the strict proof.

| Card and status · 27 December 2026 | Reviewed inputs | First unresolved test and next experiment |
|---|---|---|
| [M0.A · Aggregate bootstrap](../work/M0.A.md) | [Derivation](../work/M0.A-01-hierarchy.md), [independent reconstruction](../work/M0.A-02-audit.md), [cross-check](../work/M0.A-02b-cross.md), [single evolution](../work/M0.A-02c-spans.md), [optimization tests](../work/M0.A-02d-tests.md) | [A-03 (4)](../work/M0.A-03-result.md) is sufficient. [A-07](../work/M0.A-07-result.md) verifies [A-04 (1)–(2)](../work/M0.A-04-covariance.md) and the ordered test after [covariance](../work/M0.A-06-audit.md) and [path](../work/M0.A-06b-path.md) reviews. Weighted excess (4) open. Necessity unknown. See [A-11](../work/M0.A-11-result.md) for the reviewed common-launch test. |
| [M0.D2 · Curvature](../work/M0.D2.md) | [D-120](../work/M0.D-120-result.md), [connection](../work/M0.D-121-connection.md), [one-sided trace](../work/M0.D-121b-transport.md), [flat tests](../work/M0.D-121c-resonance.md), [frequency restriction](../work/M0.D-121d-flux.md) | [D-123 (2)–(4)](../work/M0.D-123-result.md) after [connection](../work/M0.D-122-audit.md), [current](../work/M0.D-122b-current.md), [flat](../work/M0.D-122c-resonance.md), [flux](../work/M0.D-122d-flux.md) and [composition](../work/M0.D-122e-composition.md) reviews. Signed work remains open on the restricted pairs. [D-124](../work/M0.D-124-overlap.md) led to the reductions below. |
| [M0.G · Actual graph](../work/M0.G.md) | [Graph excess](../work/M0.A-02d-tests.md) and [averaged columns](../work/M0.A-02-audit.md) | [G-03](../work/M0.G-03-result.md) after [columns](../work/M0.G-02-columns.md), [examples](../work/M0.G-02b-tests.md), [time component](../work/M0.G-02c-time.md), [separation](../work/M0.G-02d-separated.md) and [reverse](../work/M0.G-02e-reverse.md) reviews. [A-04 (3)](../work/M0.A-04-covariance.md) and the separated actual translation rate are equivalent up to paid costs to the quadratic smooth rate. All remain open on general graphs. |
| [M0.D2 · Relative motion](../work/M0.D-124-overlap.md) | [Positions](../work/M0.D-125-relative.md), [longitudinal localization](../work/M0.D-125b-longitudinal.md), [frequency reduction](../work/M0.D-125c-transfer.md), [squared cutoff](../work/M0.D-125e-strip.md) | [D-127 (1)–(2)](../work/M0.D-127-result.md) after [positions](../work/M0.D-126-relative.md), [tails](../work/M0.D-126b-longitudinal.md), [transfer](../work/M0.D-126c-transfer.md) and [strip](../work/M0.D-126e-strip.md) reviews. Signed work (1) open. |
| [M0.A, B1, G · Repeated observations](../work/M0.A-08-returns.md) | [Greedy count and quantiles](../work/M0.D-125d-count.md), [audit](../work/M0.D-126d-count.md) | [D-127 (3)–(5)](../work/M0.D-127-result.md) allow deleting low-count pairs and give a necessary pattern for large actual output. Both long range estimates (3) open. |
| [M0.A · Separated children](../work/M0.A-08-returns.md) | [Gram arrays](../work/M0.A-09-gram.md), [review](../work/M0.A-10-gram.md), [flat flow](../work/M0.A-09b-flat.md), [review](../work/M0.A-10b-flat.md), [exceptions](../work/M0.A-10e-exceptions.md), [refinements](../work/M0.A-10f-refinements.md) | [A-11 §§2–4](../work/M0.A-11-result.md) give a signed criterion, ordered causal restriction and additive deletion cost. Flat propagation uses the kernel estimate. The variable bound (2) is sufficient and open. |
| [M0.A, G, B1 · Tubes](../work/M0.A-11-result.md) | [Local optics](../work/M0.A-09c-quantiles.md), [review](../work/M0.A-10c-quantiles.md), [causal curve](../work/M0.A-09d-curve.md), [review](../work/M0.A-10d-curve.md), [additional review](../work/M0.A-10f-refinements.md) | [A-11 (3)–(7)](../work/M0.A-11-result.md) give local one-form observation, a necessary pattern on a common curve at fixed depth and the sufficient tube reduction. The tube excess (6a) and actual work (7) are open. |
| [M0.D2 · Concentration](../work/M0.D-128-concentration.md) | [Directional transfer](../work/M0.D-129-concentration.md), [audit](../work/M0.D-130-concentration.md), [longitudinal profile](../work/M0.D-129b-strip.md), [review](../work/M0.D-130b-strip.md), [localization review](../work/M0.D-130f-local.md) | [D-131 (1)–(3), (8)–(9)](../work/M0.D-131-result.md) give the improved strip price, distinct signed and positive cutoffs and an admissible observation weight. The remaining signed work (15) is open. |
| [M0.D2 · Directional current](../work/M0.D-131-result.md) | [Two currents](../work/M0.D-129d-currents.md), [review](../work/M0.D-130d-currents.md), [independent wave](../work/M0.D-129e-evolution.md), [review of transfer and averaging](../work/M0.D-130e-evolution.md) | (4)–(7) use the generator contraction in the L18 columns. One compatible curve suffices for the power estimate. The number of curves and the angular deficit for general data are open. |
| [M0.A, G, B1 · Marked intervals](../work/M0.D-131-result.md) | [Aggregate and gaps](../work/M0.D-129c-aggregate.md), [review](../work/M0.D-130c-aggregate.md) | (10)–(14) charge observations on a union for one evolution or the actual translation. The surviving propagation and weighted excess in (13) remain open. |
| [M0.A · Ordered tails](../work/M0.A-12-propagation.md) | [Full evolution](../work/M0.A-13-tails.md), [audit](../work/M0.A-14-tails.md), [single cut](../work/M0.A-13d-cut.md), [audit](../work/M0.A-14d-cut.md) | [A-15 (1)–(3)](../work/M0.A-15-result.md) charge one common weight with a squared logarithm. Actual angular deficits and signed sources are retained. A single separated cut suffices with the loss in (2). |
| [M0.D2 · Mixed terms](../work/M0.A-13e-directions.md) | [Review](../work/M0.A-14e-directions.md), [translated pulse review](../work/M0.A-14f-far.md) | [A-15 §3](../work/M0.A-15-result.md) gives a conditional power for separated directions. For large selected indices with a mark and a positive gap a translated pulse violates the uniform full-side deficit test. The configuration at arbitrarily large indices and the weighted test remain open. |
| [M0.A · Intervening maps](../work/M0.A-13c-maps.md) | [Audit](../work/M0.A-14c-maps.md), [ordered work](../work/M0.A-11-result.md), [current and gap costs](../work/M0.D-131-result.md) | [A-15 (5)–(6)](../work/M0.A-15-result.md) are conditional on the defect bounds. The zero-order construction gives face isometries. Work for the replacement remains open. |
| [M0.B1, G · Visits](../work/M0.A-13b-prices.md) | [Repairs (R1)–(R2)](../work/M0.A-14b-prices.md) | [A-15 (7)–(10)](../work/M0.A-15-result.md) include the incomplete piece and quantify the repeated lower observations. The signed restricted translation criterion is equivalent up to strict absorption to the smooth rate. It remains open. |
| [M0.D2 · Localized momentum](../work/M0.D-132-local.md) | [Polarized identity](../work/M0.D-133-current.md), [review and repair](../work/M0.D-134-current.md), [D-130b](../work/M0.D-130b-strip.md), [local weight](../work/M0.D-130f-local.md) | [D-135 §2](../work/M0.D-135-result.md) gives (2) for controlled screen derivatives or the longitudinal enlargement. Use the second transverse launch moment at the initial face. Signed work (3) on the actual weight remains open. |
| [M0.D2 · Conformal moment](../work/M0.D-133b-positive.md) | [Audit](../work/M0.D-134b-positive.md), [earlier strips](../work/M0.D-129b-strip.md) | [D-135 (4)–(7)](../work/M0.D-135-result.md) improve direct and nested observations and the sufficient mass threshold. Positive tests require half levels after removal of high inputs. Only the signed sum permits the high screen removal. |
| [M0.D2 · Localized charge](../work/M0.D-133c-path.md) | [Review](../work/M0.D-134c-path.md), [A-15 §3](../work/M0.A-15-result.md) | [D-135 (9)](../work/M0.D-135-result.md) localizes the angle to the two background densities between observations. The charge vanishes on distant translates at fixed configuration. (10) remains open. |
| [M0.D2 · Tube visits](../work/M0.D-133d-visits.md) | [Review](../work/M0.D-134d-visits.md), [prior currents](../work/M0.D-131-result.md) | [D-135 (11)](../work/M0.D-135-result.md) improves the generator exponent from $4/5$ to $(11-\sqrt{13})/9$ by charging exits at an intermediate radius. The coefficient estimate uses frequency-dependent radii. The separated angular gain is conditional. |
| M0.D2 · Independent tests | [Transverse weight](../work/M0.D-133e-transverse.md), [audit](../work/M0.D-134e-transverse.md), [angular diagnostic](../work/M0.D-134d-visits.md), [audit](../work/M0.D-134f-angular.md), [exact launch review](../work/M0.D-134g-launch.md) | [D-135 §§2, 5](../work/M0.D-135-result.md) delimit extensions to general transported masks and full-side decompositions. The first fails on [exact events](../work/M0.D-100-result.md) in families admitting $p=0$. The actual force-weighted cut stays open. |
| [M0.A, G · Gaps and retained visits](../work/M0.A-16-visits.md) | [A-15 (7)–(10)](../work/M0.A-15-result.md), [D-135 (6)–(7)](../work/M0.D-135-result.md) | [A-19](../work/M0.A-19-result.md) gives a two-test criterion for the quadratic smooth rate and identifies the first unpaid sums. |
| [Packing of completed pieces](../work/M0.A-17-prices.md) | [Fresh review](../work/M0.A-18-prices.md), [incomplete piece](../work/M0.A-14b-prices.md) | A-19 (3)–(4) permit one summation over all levels. One maximizing cube per visited parent and one curve per frequency. |
| [Signed force and frequency range](../work/M0.A-17b-band.md) | [Review](../work/M0.A-18b-band.md), [D-131 (8)](../work/M0.D-131-result.md) | A-19 (5)–(7) require the whole signed comparison, common threshold in the sum and fixed families for differentiation. The narrower upper edge uses terminal variance. |
| [Paired trajectories](../work/M0.A-17c-path.md) | [Review and window correction](../work/M0.A-18c-path.md), [full commutator](../tex/chords.tex) | A-19 (8) retains reciprocal incidence, both actual observations and the current between them. The numerical placement is not an exact graph. |
| [Signs and spatial packing](../work/M0.A-17d-split.md) | [Fresh review](../work/M0.A-18d-split.md), [spatial sum](../work/M0.A-09d-curve.md) | A-19 (2), (9) separate the tests and give an alternative with ordinary weights and an explicit packing cost. |
| [M0.D2 · Two background slots](../work/M0.D-136-angle.md) | [D-135 (9)–(10)](../work/M0.D-135-result.md), [A-19](../work/M0.A-19-result.md) | [D-139 (1), (5a)](../work/M0.D-139-result.md) give a power saving for both actual ordered rows on a separated cut at fixed angle and over all angles for a new weight. |
| [Relative stresses](../work/M0.D-137-relative.md) | [Review](../work/M0.D-138-relative.md) | Flat integral bound. The unprojected graph trace and its weaker sum remain open. |
| [Signed average](../work/M0.D-137b-signed.md) | [Review](../work/M0.D-138b-signed.md), [A-17b](../work/M0.A-17b-band.md) | One-sided average handles the moving face in the signed comparison. Exact frozen time resonance survives. |
| [Projected currents](../work/M0.D-137c-patches.md) and [adjoint tail](../work/M0.D-137d-derivative.md) | [Patch review](../work/M0.D-138c-patches.md), [tail review](../work/M0.D-138d-derivative.md) | Use integer screen levels across windows. The full propagating rows supply the required tail. |
| [Angular summation](../work/M0.D-137e-sum.md) and [independent profile](../work/M0.D-137f-alternate.md) | [Review](../work/M0.D-138e-sum.md), [second review](../work/M0.D-138f-alternate.md), [convolution review](../work/M0.D-138i-gain.md) | D-139 (3)–(5a) use the screen before convolution, the moving frame and the minimum of two spatial kernel bounds. No absolute deletion in the original unrestricted positive square. |
| [Auxiliary maps](../work/M0.D-138g-ordered.md) | [Review](../work/M0.D-138h-ordered.md), [A-13c (10)–(12)](../work/M0.A-13c-maps.md) | D-139 (6)–(7) give the factorization and comparison both ways up to baseline. The work (8) and local signed estimate (9) are open. |
| [M0.A, G · Lower frequency at both visits](../work/M0.A-20-lower.md) | [Incidence](../work/M0.A-21-lower.md), [review](../work/M0.A-22-lower.md), [pairs](../work/M0.A-21b-pairs.md), [strip](../work/M0.A-21c-strip.md), [joint audit](../work/M0.A-22bc-audit.md) | [A-21j §2](../work/M0.A-21j-synthesis.md). The original mask can lose the full numerical observation on a common pair. Separated actual columns admit a power saving. |
| [Grid](../work/M0.A-21d-grid.md) | [D-139](../work/M0.D-139-result.md), [A-11](../work/M0.A-11-result.md), [A-10d](../work/M0.A-10d-curve.md), [grid audit](../work/M0.A-22d-grid.md), [geometric check](../work/M0.A-22i-geometry.md) | Heavy, exceptional and separated observations paid over both halves. The remaining bounded family meets the optical hypothesis. |
| [Signed launch](../work/M0.A-21e-lift.md) and [directional optics](../work/M0.A-21f-optics.md) | [Trace review](../work/M0.A-22e-lift.md), [operator review](../work/M0.A-22f-optics.md), [end-to-end review](../work/M0.A-22g-composition.md) | One common time, bounded multiplicity per cube, $m^{-5/2}$ local wave error per input. [A-21j (9)](../work/M0.A-21j-synthesis.md) pays the parallel observations. |
| [Unweighted smooth mass](../work/M0.A-23-result.md) | [Second derivation](../work/M0.A-21h-independent.md), [review](../work/M0.A-22h-independent.md) and [integrated audit](../work/M0.A-22j-synthesis.md) | Smooth bootstrap (1) for arbitrary frequency support. |
| [Unweighted observation](../work/M0.G-05-optics.md) | [Optical and geometric review](../work/M0.G-06-optics.md), [ordered test](../work/M0.G-06f-ordered.md), [grid review](../work/M0.G-06g-grid.md) | Reconstruction of A-23 using the actual low columns. See [G-07](../work/M0.G-07-result.md) for the separate D2 disposition. |
| [Smooth interval and comparison](../work/M0.G-05b-comparison.md) | [Restart and duality audit](../work/M0.G-06b-comparison.md), [tails](../work/M0.G-05c-tails.md), [tail audit](../work/M0.G-06c-tails.md) | L19, L26, the unweighted starts of L27 and the forced Jacobi estimate. Common time, finite differences, weight-free strong completion. |
| [Fixed target](../work/M0.G-05d-target.md) and [flow](../work/M0.G-05e-flow.md) | [Direct and cutoff review](../work/M0.G-06d-target.md), [composition audit](../work/M0.G-06e-flow.md), [dispositions](../work/M0.G-07-result.md) | Small compatible data on one fixed plane. |
| [Two physical planes](../work/M0.G-09-planes.md) and [local target](../work/M0.G-09b-local.md) | [Two-plane audit](../work/M0.G-10-planes.md), [extension and path audit](../work/M0.G-10b-local.md) | Independent launches, time faces, unweighted extension, direct and smoothed paths. |
| [Unweighted cone comparison](../work/M0.G-09e-cones.md) | [Joined review](../work/M0.G-10e-cones.md), [verdict](../work/M0.G-11-result.md) | Comparison on small balls and propagation of equality on common cones. [G-12](../work/M0.G-12-assembly.md) tests physical assembly and continuity. |
| [Rough one-forms](../work/M0.G-09c-rough.md), [Hessian method](../work/M0.G-09d-forms.md), [exact test](../work/M0.G-09f-operators.md) | [Density review](../work/M0.G-10c-rough.md), [Hessian and operator audit](../work/M0.G-10df-forms.md) | D2 on the constructed rough graph. All curls required. Strong convergence per scalar input and failure in full energy operator norm. |
| [Physical traces](../work/M0.G-13-cells.md), [assembly](../work/M0.G-13b-assembly.md), [continuity](../work/M0.G-13d-continuity.md) | [Lattice review](../work/M0.G-14-cells.md), [assembly review](../work/M0.G-14b-assembly.md), [tails and faces](../work/M0.G-14d-continuity.md) | Separate smallness and square sum. All cells, both time orders, unweighted tails for convergent data. |
| [Physical endpoint implication](../work/M0.G-13e-physical.md) | [Composition audit](../work/M0.G-14e-physical.md), [chain](../work/M0.G-14f-chain.md), [lower waves](../work/M0.G-14g-lower.md), [retained waves](../work/M0.G-14h-high.md) | [G-15](../work/M0.G-15-result.md) records the physical flow under the reviewed local estimates. [G-16](../work/M0.G-16-audit.md) tests the remaining dependence on earlier results. |
| [L62 · Endpoint article](../work/L62.md) | [Technical audit](../work/M0.G-16-audit.md), [integrated proof](../work/M0.G-13e-physical.md), [fixed companion](../publication/main.tex) | Separate [endpoint manuscript](../endpoint/main.tex) and [register](endpoint.md). [Reviews and dispositions](../work/L62-12-result.md) on the actual integrated text. |
| [L63 · Review and layout](../work/L63.md) | [Edited manuscript](../review/2026-12-28-endpoint-03.html), [paired draft](../review/2026-12-28-endpoint-specialist.zip) | Follow up substantive objections and native page checks. Preserve L61 unchanged. |
| [D2 on physical graphs](../work/M0.G-13c-forms.md) | [One-form review](../work/M0.G-14c-forms.md) | Both sources, fixed graph, radius-independent projected observation, separate from nonlinear closure. |
| [M0.B1 · Frequency cascade and restricted endpoint estimates](../work/M0.B1.md) · Restricted bound [reviewed](../work/M0.B1-03-audit.md) | [L7 count (2)–(6)](../work/L7-04-result.md), [L2 envelopes (9)–(10)](../work/L2-04-result.md), [shifted](../work/M0.B1-01-cascade.md) and [optimized](../work/M0.B1-02-descent.md) estimates | [Verdict (1)–(4)](../work/M0.B1-04-result.md) gives (B1.1), (B1.2) and the necessary chains. [A-23](../work/M0.A-23-result.md) covers the smooth sum for unrestricted chains. Use B2-04 (5) to test concentration on individual groups. |
| [M0.B2 · Cross-interval coherence and joint $TT^*$ estimates](../work/M0.B2.md) · [First review](../work/M0.B2-03-audit.md) | [Flat comparison](../work/M0.B2-01-flat.md), [spatially constant model](../work/M0.B2-02-model.md), [L4 initialization](../work/L4-04-result.md), [one-form transfer](../work/L6-04-result.md), [L7 grids](../work/L7-04-result.md) | [B2-04 (3)–(5)](../work/M0.B2-04-result.md) isolates the joint operator, error and product bounds. |
| [M0.B2 spatial transition](../work/M0.B2-08-result.md) · [Fresh audit](../work/M0.B2-07-audit.md) and [refinement check](../work/M0.B2-07b-check.md) | [Common-face Grams and packets](../work/M0.B2-05-transition.md), [polynomial phase and smooth comparison](../work/M0.B2-06-edge.md) | (3) defeats sharp restarts up to the data edge on exact graphs. With a fixed gap (4)–(6) pay for products and jumps using the accumulated errors. The uniform product (7) is tested below. |
| [M0.B2 alternating cutoffs](../work/M0.B2-12-result.md) · [Fresh review](../work/M0.B2-11-audit.md), [pulse](../work/M0.B2-11b-review.md) and [periodic checks](../work/M0.B2-11c-resonance.md) | [Tilted train](../work/M0.B2-09-products.md), [horizontal beam](../work/M0.B2-10-beam.md), B2-04 (3), B1-04 (1) | (5) defeats uniformity over good anchors by accumulated forcing. (6)–(7) give small errors and a separate joint comparison on a horizontal family. The infimum (8) is tested below. |
| [M0.B2 adaptive anchors](../work/M0.B2-16-result.md) · [Fresh audit](../work/M0.B2-15-audit.md) and [full-product review](../work/M0.B2-15b-check.md) | [Simultaneous choices](../work/M0.B2-13-adaptive.md), [consecutive pieces](../work/M0.B2-14-offsets.md), B2-08 (1), (4) and L6 (10) | Even the infimum over good anchors is at least $ce^{c\sqrt j}$ on a spatial tilt at $j=3r^2$ with the fixed grid. The graph bound (4) remains open. The single comparison in (5) is tested below. |
| [M0.B2 single shear](../work/M0.B2-20-result.md) · [Fresh audit](../work/M0.B2-19-audit.md) and [additional tests](../work/M0.B2-19b-test.md) | [Launch](../work/M0.B2-17-shear.md), [flux and cutoff lift](../work/M0.B2-18-flux.md), B2-09 (8)–(10), B2-04 (3), L6, L9 | (1)–(5) give the sharp integrated forcing norm and group slope estimate on the train without inserted blocks. (6) rules out this shear on other exact graphs. (7) remains open. The spatially frozen test follows below. |
| [M0.B2 spatial freezing](../work/M0.B2-24-result.md) · [Fresh review](../work/M0.B2-23-audit.md), [edges](../work/M0.B2-23b-edges.md), [width](../work/M0.B2-23c-width.md) | [Patches](../work/M0.B2-21-patches.md), [compact traces](../work/M0.B2-22-traces.md), B2-19b, B2-04 (3), L6 and L9 | (4)–(6) give small forcing and graph transfer on the decreasing Gaussian of width one. Fixed amplitude and concentration (7) defeat these launches. The graph question (8) is open. The phase test follows below. |
| [M0.B2 transported phase](../work/M0.B2-28-result.md) · [Main review](../work/M0.B2-27-audit.md), [width test](../work/M0.B2-27b-width.md), [range audit](../work/M0.B2-27c-range.md) | [Phase](../work/M0.B2-25-phase.md), [velocity](../work/M0.B2-26-launch.md), B2-24, B2-04 (3), L6, L9 | (1)–(10) give the sharp forcing threshold, joint observation, edge obstruction and graph scope on the Gaussian family. B2-32 resolves the mixed test (12)–(13). The full $R^2$ correction at the third width is separate. |
| [M0.B2 mixed group](../work/M0.B2-32-result.md) · [Graph review](../work/M0.B2-31-audit.md), [operator review](../work/M0.B2-31b-trace.md), [sharp test](../work/M0.B2-31c-sharp.md), [supplement audit](../work/M0.B2-31d-supplements.md) | [Graph](../work/M0.B2-29-mixed.md), [energy](../work/M0.B2-30-energy.md), [trace](../work/M0.B2-30b-trace.md), [observation](../work/M0.B2-30c-observation.md), B2-09, B2-28, B2-04 (3), L6 and L9 | (1)–(7) give the persistent block, sharp count, isolated costs, joint observation and transfer. General (8) is open. B2-36 answers (9) for the specified widths. |
| [M0.B2 chains](../work/M0.B2-36-result.md) · [Review](../work/M0.B2-35-audit.md) | [Graph](../work/M0.B2-33-chain.md), [operators](../work/M0.B2-34-operator.md), [signed forcing](../work/M0.B2-34b-forcing.md), B1, B2-32, L6, L9 | (1)–(7) give the actual thresholds, uniform perturbation, sharp matched forcing, observation and transfer. B2-40 tests (9) with a significant block at the output. |
| [M0.B2 populated output](../work/M0.B2-40-result.md) · [Fresh audit](../work/M0.B2-39-audit.md) | [Graph](../work/M0.B2-37-output.md), [operator](../work/M0.B2-38-operator.md), B1, B2-36, D-04, L6, L9 | (2) holds at $\nu^{-40}$. (3)–(7) include the order-67 obstruction, matched forcing and transfer. B2-42 and D-12 treat larger widths with D1. General B2-36 (8) is open. |
| [M0.D](../work/M0.D.md) · Persistent, nonblocking · [Verdict](../work/M0.D-04-result.md) · [Review](../work/M0.D-03-audit.md) | [Current](../work/M0.D-01-flux.md), [Fourier](../work/M0.D-02-fourier.md), [one-forms](../work/M0.D-02b-sheets.md), [grid](../work/M0.D-02c-grid.md), B1, B2-28, B2-32, B2-36, L3–L7. Separate [source reading](../work/M0.D-00-sources.md). | (3) gives D1 on the mixed families. D-08 treats the output insertion. D-27 resolves (6) and tests the joint stress. D3 gives (5) and a small squared correction on each piece. D-23 resolves angular separation on the original annulus. Forcing through arbitrary cascades remains open. |
| [M0.D1 with output](../work/M0.D-08-result.md) · [Audit](../work/M0.D-07-audit.md), [supplement review](../work/M0.D-07c-check.md) | [Local balls](../work/M0.D-05-balls.md), [energy and lift](../work/M0.D-06-local.md), [width test](../work/M0.D-07b-width.md), D-04, B1, B2-36, B2-40, L6, L9 | (2)–(5) hold for $d_0\lesssim\nu^{-1/2}$ including radius $\nu^{-1/3}$. (6) defeats uniform ordinary $H^{32}_z$ accuracy on this class. B2-42 answers both fixed-radius tests. |
| [M0.B2 at fixed radius](../work/M0.B2-42-result.md) · [Fresh review](../work/M0.D-11-audit.md) | [Global shears](../work/M0.B2-41-shear.md), [local shear](../work/M0.D-09-fixed.md) with corrected split $\nu(\nu/P)^{1/20}$ after (7), B1, B2-36, B2-40, D-08, L6, L9 | (2)–(3) give the local slope, relative phase, output, joint observation and transfer. The ordinary derivative bound fails on exact graphs. D-12 passes the numerical conflict in (2). |
| [M0.D1 variation](../work/M0.D-12-result.md) · [Fresh review](../work/M0.D-11b-extension.md) | [Commuted variation](../work/M0.D-10-variation.md) using the relative exponential in (14), B2-36, B2-42, D-01, D-08, L6, L9 | (1)–(6) extend the group estimate and sharp forcing beyond the exact failure of flat subtraction at $d_0\asymp\nu^{3/4}$. D-15 and B2-44 test $d_0\asymp\nu$. |
| [M0.B2 grouped output](../work/M0.B2-44-result.md) · [Review](../work/M0.D-14-audit.md) | [Moving derivatives](../work/M0.B2-43-energy.md) with corrected $m^5$ after (10), [products](../work/M0.D-13-product.md), B1, B2-36, D-12, L6, L9 | (1)–(3) include every fixed power radius $\Delta\lesssim\nu^\theta$, $\theta<1$, for the stated mixed family. B2-46 and D-18 treat larger inputs. |
| [M0.D1 forced products](../work/M0.D-15-result.md) · [Review](../work/M0.D-14-audit.md) | [Two shifts](../work/M0.D-13-product.md), [lower bootstrap](../work/M0.B2-43-energy.md), D-01, D-05, D-10, D-12, B2-36, B2-40, L6, L9 | (1)–(2) give slope and height, sharp mixed and matched forcing for $d_0\le C_*\nu^{1+\alpha}$, $\alpha+3\eta<1/2$. D-18 treats the next radius. |
| [M0.B2 transverse localization](../work/M0.B2-46-result.md) · [Review](../work/M0.D-17-audit.md) | [Initial cap energy](../work/M0.B2-45-tube.md), [moving balls](../work/M0.D-16-moving.md), B1, B2-34, B2-36, D-12, L6, L9 | (1)–(5) give actual output and joint observation on the specified mixed graphs. For two balls every fixed radius power below $2$ fits. B2-48 resolves the full-width tests (6). |
| [M0.D1 transverse flux](../work/M0.D-18-result.md) · [Second review](../work/M0.D-17b-cap.md) | D-13, B2-43, D-14, D-16, B2-45 and [the combined proof](../work/M0.D-17-audit.md) (R12)–(R14) | Gain $\sqrt{m/\nu}$ at $d_0\asymp\nu^{3/2}$. The weighted cap condition $D_\Sigma\lesssim\nu^{-3\eta-\epsilon}$ also suffices. Keep the sharp mixed and matched orders. D-21 tests both homogeneous branches and (R15). |
| [M0.B2 full width](../work/M0.B2-48-result.md) · [Audit](../work/M0.D-20-audit.md) | [Two balls](../work/M0.D-19-width.md), [packet spreading](../work/M0.B2-47-packets.md), B2-34, B2-36, L6, L9 | (1)–(4) give joint observation and actual output. The cosine has sharp integrated size $\log(1+\kappa m)/m$ after multiplication by $\nu$. The second test B2-46 (6) fails for every fixed positive loss. |
| [M0.D1 full width](../work/M0.D-21-result.md) · [Further review](../work/M0.D-20b-extension.md) | D-17, D-19, D-20 (R1)–(R10), B2-47, L6, L9 | The Jacobian cancels the bare shift derivative. Sharp signed comparison and transfer hold at $S_*\le C_*\nu^\beta$, $\beta+5\iota<1/2$. B2-50 resolves (5) with the additional forced iterate. |
| [M0.D3 original frequency](../work/M0.D-23-result.md) · [Review](../work/L23-03b-check.md) | [Grid](../work/M0.D-22-grid.md), D-04, L20–L23, L6 and L7 | Angular bounds, observation, full leakage and (4) pass. Uniform matched forcing (5) would suffice for transfer and the mass sum. D-27 refutes (5) and leaves the aggregate tests open. |
| [M0.D2 joint stress and work](../work/M0.D-27-result.md) · [Fresh graph audit](../work/M0.D-26-audit.md) · [Work review](../work/M0.D-26b-check.md) · [Gap audit](../work/M0.D-26c-gap.md) | [General current and exact graph](../work/M0.D-24-current.md), [work on the high wave](../work/M0.D-25-pairing.md), D-04, D-22, D-23, L13, L16, L20–L24 | Real work on the same comparison wave is small for every two-sign label input. The ordered bound costs $C\epsilon_j/\theta_0$ on separated same-sign sets. The positive-part flux and uniform matched forcing can cost $\asymp (1+j)^3$ on one full piece. D-31 resolves the mixed work question. |
| [M0.B1 earlier index and time](../work/M0.B1-06-result.md) · [Audit](../work/M0.B1-05-audit.md) | [Trace](../work/L25-02-trace.md), [count review](../work/L25-03-audit.md), L19, L24 | A large ratio forces (2) on the initial trace and time length. The scalar array tests the powers. Try (3) over adaptive groups with B2 at the selected crossings only. |
| [M0.D2 mixed work](../work/M0.D-31-result.md) · [Audit](../work/M0.D-30-audit.md) | [Mixed stress and packet test](../work/M0.D-28-mixed.md), D-22, D-26b, D-27, L13–L24 | D-27 (4) fails with sharp limiting constant $2\max(1,b_1^2)$. Physical gaps of order $M/\lambda$ can contribute order one. The slope obstruction remains open. |
| [M0.D2 and D3 scalar reduction](../work/M0.D-31-result.md) · [Second proof and review](../work/M0.D-30b-check.md) | [One launch](../work/M0.D-29-launch.md), L13, L16, L18, L19, L24 and D-22 grid | (2) at one common launch per piece implies (3) and the local mass bound (4). D-34 tests (5). |
| [M0.D2 joint energy pairing](../work/M0.D-34-result.md) · [Review](../work/M0.D-33b-check.md) | [Two-time kernel](../work/M0.D-32-joint.md), D-22, D-28–31, L13, L16, L24–L25 | D-31 (5) fails for unbounded scaled launch distance from the faces on planes. The compressed energy gives (2) with negligible deformation. After a short-piece cutoff, (3) at each split suffices. |
| [M0.B2 paired inputs](../work/M0.B2-50-result.md) · [Review](../work/M0.D-33-audit.md) | [Cubic iterate](../work/M0.B2-49-pairs.md), B2-34, B2-36, B2-48, D-21, L6, L9 | At $S_*\asymp\sqrt\nu$ the two tests in D-21 (5) pass. The shell observation improves the actual ratio in (2). The general group estimate (3) remains open. |
| [M0.D1 time estimate](../work/M0.D-35-result.md) · [Fresh review](../work/M0.D-33c-extension.md) | [Extension](../work/M0.B2-49b-extension.md), B2-49, D-33, B2-36 | Through $S_*\le C_*\nu^{7/12}$ the time bound precedes sharp comparison and preserves B2-50 (1)–(2). Aligned bumps defeat pointwise polarization. |
| [M0.D2 direction and cut](../work/M0.D-39-result.md) · [Review](../work/M0.D-38-audit.md) · [Addendum](../work/M0.D-38c-addendum.md) | [Stress calculation](../work/M0.D-36-cut.md), L13, L16, L18, L24, D-22, D-28, D-32–34 | The combined signed work gains $X$. The observation directions and spatial Fourier rows at the cut give distinct estimates (2) and (3). The repeated flat group violates the mixed rows. |
| [M0.D2 oriented moment](../work/M0.D-39-result.md) · [Review](../work/M0.D-38b-check.md) | [Spatial moment](../work/M0.D-37-oriented.md), D-36 (1)–(8), L13, L16, L24 | For common-ball tests (4) saves a power on the joint mask away from the oriented directions. The matching part (5) is open. |
| [M0.D2 matching sectors](../work/M0.D-43-result.md) · [Review](../work/M0.D-42-audit.md) | [Direction and covariance](../work/M0.D-40-match.md), D-34–39, L13, L16, L18, L20–24 | A single narrow direction suffices in (5a) for a summed bound. The common-anchor Gram comparison (10) retains the two signed terms. The long work inequality (13) is open. |
| [M0.D2 distance and time](../work/M0.D-43-result.md) · [Review](../work/M0.D-42b-check.md) | [Spatial reduction](../work/M0.D-41-distance.md), [central time window](../work/M0.D-41b-core.md), D-40 (7)–(12) checked in D-42 | Distant cubes and the central window fit the split cost. The remaining scales satisfy the nested mass thresholds (4). |
| [M0.D2 angular widths](../work/M0.D-43-result.md) · [Review](../work/M0.D-42c-widths.md) | [Two distances](../work/M0.D-41c-widths.md), D-40 (5a), D-41 (5) and D-41b (2) | Aggregate exclusions leave the sufficient estimate (5) on near pairs. No unweighted endpoint bound follows yet. |
| [M0.D2 polarized work](../work/M0.D-48-result.md) · [Review](../work/M0.D-47-audit.md) | [Stress](../work/M0.D-44-deficit.md), D-36–43, L13, L16, L18, L20–24 | On the selected first width the covariance and two face errors are controlled. The exact jet rules out two good factors in the instantaneous deformation. |
| [M0.D2 parallel component](../work/M0.D-48-result.md) · [Review](../work/M0.D-47f-scalar.md) | [Scalar calculation](../work/M0.D-47e-scalar.md), D-44, D-47 §5, L13, L16, L24, L28, momentum duality as in L29 | Smoothing through $\nu^{5/2}/p_m^2$ in space and time gives the bound for this component. The transverse and high remainder in (6) is open. |
| [M0.D2 moving output cap](../work/M0.D-48-result.md) · [Review](../work/M0.D-47b-caps.md) | [Cap estimate](../work/M0.D-45-caps.md), L16, L18, L20–24, D-32, D-40 | (4) permits arbitrary observation subsets. Charge the full closed interval for energy and forcing. |
| [M0.D2 chord sum](../work/M0.D-48-result.md) · [Review](../work/M0.D-47c-check.md) · [Incidence](../work/M0.D-47d-incidence.md) | [Chord calculation](../work/M0.D-46-chords.md), D-36, D-40–43, D-45 for exact waves | (5) suffices at $\mathfrak N\lesssim\sqrt m/p_m^{5/2}$. Null incidence and the mass condition alone allow much larger cost. |
| [M0.B2 joint time estimate](../work/M0.B2-53-result.md) · [D1 transfer](../work/M0.D-53-time.md) · [Review](../work/M0.B2-52-audit.md) | [Prefixes and projected error](../work/M0.B2-51-time.md), B2-36, B2-49–50, D-35, L6, L24–25 | The two time bounds extend the mixed family to $S_*\le C_*\nu^{3/5}$. Aligned exact data still defeat pointwise polarization. |
| [M0.D2 input tails](../work/M0.D-52-result.md) · [Review](../work/M0.D-51-audit.md) | [Connection](../work/M0.D-49-tail.md), D-44–48, L13–14, B1-06 | Both time jumps fit through input frequency $\nu^{49/20}$. The remaining absolute tail condition fails on the numerical chain. |
| [M0.D2 high terms](../work/M0.D-52-result.md) · [Review](../work/M0.D-51d-chord.md) | [Two currents](../work/M0.D-49b-chord.md), D-49, D-36–48, L13–14, L16, L18–19, L24, L28–29 | The two terms beyond smoothing in (2) are $o(\lambda^2)$ on this mask. The low screen term (6) remains. |
| [M0.D2 outer gaps](../work/M0.D-52-result.md) · [Review](../work/M0.D-51b-screen.md) · [Combined review](../work/M0.D-51g-outer.md) | [Exchange](../work/M0.D-50-screen.md), [combined estimate](../work/M0.D-51f-outer.md), D-44, D-47e, D-49b (12) | The smooth complement at $\nu^{-11/20}\sqrt m\,p_m^2$ meets the target. At $m^{3/2}p_m^2/\nu$ a weighted tail suffices. |
| [M0.D2 exact beam](../work/M0.D-52-result.md) · [Review](../work/M0.D-51c-pulse.md) · [Frame check](../work/M0.D-51e-frame.md) | [Horizontal beam](../work/M0.D-51b-screen.md), D-44 (8), L13 | The absolute mass conditions fail while the signed mixed integral is small on this beam. |
| [M0.B1 refined groups](../work/M0.B1-09-result.md) · [Review](../work/M0.B1-08-audit.md) | [Count](../work/M0.B1-07-fragments.md), B1-06, L19, L24–25, D-31, D-34 | The extra total mass charge absorbs conditionally on (3) for selected fragments. Individual groups may have many fragments in numerical tests. |
| [M0.B2 separate residuals](../work/M0.B2-56-result.md) · [D1](../work/M0.D-58-transfer.md) · [Review](../work/M0.B2-55-audit.md) | [Projection](../work/M0.B2-54-projection.md), B2-01, B2-51, D-24, D-31, D-34, D-40–43, L16, L20, L22–25 | Each side can cost $\lambda\sqrt m$ on one graph. Use B2-56 (3) in the proof of (6). B2-59 treats the joint pairing on these examples. |
| [M0.D2 transport](../work/M0.D-57-result.md) · [Review](../work/M0.D-56-direction.md) | [Moving direction](../work/M0.D-54-direction.md), D-44–52, L13–14, L16 | The first-wave product (3) would suffice on the specified mask but fails by D-61. The exact jet prevents a relative estimate of the inverse change. |
| [M0.D2 input split](../work/M0.D-57-result.md) · [Review](../work/M0.D-56b-cutoff.md) | [Logarithmic cutoff](../work/M0.D-55-cutoff.md), D-49b, D-51d, D-54 definitions | At $L\simeq\nu^{9/4}m^{20}$ the high and outer terms fit. The two averages differ by $O(1/(\nu m^2))$. |
| [M0.B2 joint observation](../work/M0.B2-59-result.md) · [D1](../work/M0.D-62-transfer.md) · [Review](../work/M0.B2-58-audit.md) | [True phase](../work/M0.B2-57-joint.md), B2-54–56, D-31, D-34, D-40–43, L13, L16, L23–24 | Across any cut the full cost is $O(\lambda^2)$ under B2-59 (1), including the graphs with two large separate errors. |
| [M0.D2 signed work](../work/M0.D-61-result.md) · [Review](../work/M0.D-60-audit.md) | [First wave](../work/M0.D-59-good.md), D-44, D-47e, D-49b, D-50, D-55, D-57, L13–16 | Exact graphs refute D-57 (3). For real modes away from zero along $Y$ the signed work is small under the variation assumption. |
| [M0.D2 stationary work](../work/M0.D-65-result.md) · [Review](../work/M0.D-64-audit.md) | [Spatial output](../work/M0.D-63-stationary.md), D-44, D-50, D-55, D-57, D-60–61, L13–16 | The mixed work fits for D-60 (R6). Output at $8M$ refutes D-63 (14) on exact graphs while the signed estimate survives. General (2) is open. |
| [M0.B2 change of trace](../work/M0.B2-62-result.md) · [D1](../work/M0.D-66-transfer.md) · [Review](../work/M0.B2-61-audit.md) | [Two observations](../work/M0.B2-60-tail.md), B2-57–59, D-34, D-40–43, B1-09, L13, L16, L19, L23–25, L27 | (2) holds for local trace size (1) with a smooth reference. Global smallness excludes B1 selection. |
| [D2 average and moment](../work/M0.D-69-result.md) · [First audit](../work/M0.D-68-audit.md) · [Moment audit](../work/M0.D-68c-audit.md) | [Averaging](../work/M0.D-67-diagonal.md), [moving direction](../work/M0.D-68b-moment.md), D-44, D-50, D-55–56, D-63–65, L13–16 | (1) moves the inner cutoff with cost $\exp(C\Gamma_i)$. Exact graphs refute D-67 (15) and still satisfy (2) on the tested events. |
| [B2 signed observations](../work/M0.B2-65-result.md) · [D1](../work/M0.D-70-transfer.md) · [Graph audit](../work/M0.B2-64-audit.md) · [Phase audit](../work/M0.B2-64c-audit.md) · [Localization audit](../work/M0.B2-64d-audit.md) | [Hessian](../work/M0.B2-63-hessian.md), [common phase](../work/M0.B2-64b-phase.md), B2-57–62, D-41–43, D-66, L13, L16, L24, L27 | Exact graphs refute D-66 (2) at $D_*\le\nu^{-10/3}$. B2-65 (1) gives $O(\lambda^2)$ on rows one and two. Row three fits by D-42. Row four costs $O(\lambda^2\sqrt{m p_m})$ by (3). These tests miss B1 selection. |
| [D2 transverse component](../work/M0.D-73-result.md) · [Review](../work/M0.D-72-audit.md) | [Current and tests](../work/M0.D-71-variation.md), D-44, D-55–56, D-59–60, D-63–69, L13, L16 | At the first width (1) replaces the derivative cost by one component on the first wave and face moduli. Three carriers refute the sufficient positive condition. Signed work (2) is open. |
| [B2 simultaneous balls](../work/M0.B2-68-result.md) · [D1](../work/M0.D-74-transfer.md) | [Derivation](../work/M0.B2-66-balls.md), [audit](../work/M0.B2-67-audit.md), [check](../work/M0.B2-67b-check.md), B2-65, D-41–42, D-70, L24, L27 | Sharp worst flat norm (1). Signed bound (2) uses extra coefficients and one central L24 interval per injection. Two focal times defeat automatic smallness of the exterior charge. These graphs miss B1. |
| [D2 screen primitive](../work/M0.D-77-result.md) · [Current audit](../work/M0.D-76-audit.md) · [Angular audit](../work/M0.D-76b-angular.md) | [Calculation](../work/M0.D-75-primitive.md), [shifted pair](../work/M0.D-76c-shift.md), [check](../work/M0.D-76d-check.md), [signed test audit](../work/M0.D-76e-signed.md), D-67–73, B1-06 | General (2) at the first width on comparable shells. Stationary D-71 examples satisfy (1). One exact graph violates both absolute tests. D-80 resolves the status of (3). |
| [B1 stability](../work/M0.B1-12-result.md) · [Review](../work/M0.B1-11-audit.md) · [Further review](../work/M0.B1-11b-check.md) | [Count](../work/M0.B1-10-stability.md), [decay test](../work/L38-03b-energy.md), B1-04, L25, L26–27, L38-04 | Unweighted (1) on one plane for individually admissible traces. The count works on empty output bands too. (3) for all weighted backgrounds remains open. |
| [D2 signed work](../work/M0.D-80-result.md) · [Current and outer calculation](../work/M0.D-79-audit.md) · [Graph review](../work/M0.D-79b-graph.md) · [Outer review](../work/M0.D-79c-outer.md) | [Transport](../work/M0.D-78-transport.md), D-36–37, D-44, D-67–69, D-75–77, B1-06 | On the first width and comparable shells (6) suffices for the outer part. The diagonal criterion for the inner part fails on an exact graph. The mixed work fits on those events. |
| [B2 variable observation](../work/M0.B2-71-result.md) · [D1](../work/M0.D-81-transfer.md) | [Operator](../work/M0.B2-69-exterior.md), [observation audit](../work/M0.B2-70-audit.md), [joint audit](../work/M0.B2-70b-joint.md), [circle audit](../work/M0.B2-70c-check.md), [two masks](../work/M0.B2-70d-front.md), [graph review](../work/M0.B2-70e-graph.md), [latitude bound](../work/M0.B2-70f-latitude.md), [angular audit](../work/M0.B2-70g-check.md), B2-67–68, D-34, D-74 | Bounded charge at $p=0$. (1)–(5) cover two focal times and the circular examples. The older positive integral costs the full logarithm there. (6) fails for the exact gradient kernel. (7) remains open. |
| [D2 centered first wave](../work/M0.D-84-result.md) · [Review](../work/M0.D-83-audit.md) · [Face audit](../work/M0.D-83c-face.md) | [Vector impulse and stationarity](../work/M0.D-82-impulse.md), [first cutoff and logarithmic range](../work/M0.D-83b-check.md), D-44, D-55, D-63–80 | General reduction (2) for one near pair on comparable shells at the first width. The centered criterion passes on the specified D-80 pair. General (3) is open. The mixed identity (4) retains the direction and spatial errors. |
| [B2 arbitrary opposite tests](../work/M0.B2-74-result.md) · [D1](../work/M0.D-85-transfer.md) | [Two rows](../work/M0.B2-72-joint.md), [opposite samples](../work/M0.B2-73-audit.md), [review and free Gram split](../work/M0.B2-73b-check.md), [split audit](../work/M0.B2-73c-gram.md) | Scalar gradient, single cut, $p=0$ and fixed charge with B2-72 (1). Bound $C_K\lambda^2p_m$ without support restrictions. See B2-77 for polynomial charge. Tilt and general one-forms remain open. |
| [D2 band in the current](../work/M0.D-88-result.md) · [Audit](../work/M0.D-87-audit.md) · [Trace review](../work/M0.D-87b-trace.md) | [Signed momentum](../work/M0.D-86-momentum.md), D-82–84, first width on opposite comparable shells | Signed trace on both waves, $1<R_0\le m^{3/2}$, and centered bound (2). The oscillation gain and sufficient average (3) are open. |
| [B2 displaced cones](../work/M0.B2-77-result.md) · [D1](../work/M0.D-89-transfer.md) | [Phase and packet calculation](../work/M0.B2-75-phase.md), [full audit](../work/M0.B2-76-audit.md), [packet review](../work/M0.B2-76b-packets.md), B2-69–74 and D-81,85 | B2-75 §1. One cut, scalar gradients, $p=0$, polynomial $K_q$, bound $C\lambda^2p_m(1+\mathcal O_d)$. The moving target and both losses at residual charge $m$ remain open. |
| [D2 adjacent cutoffs](../work/M0.D-92-result.md) · [Full audit](../work/M0.D-91-audit.md) · [Frequency audit](../work/M0.D-91b-band.md) | [Band calculation](../work/M0.D-90-adjacent.md), D-82–88, $k=i+1\le o$, $1<R_0\le m^{3/2}/2$, first width | Leakage $O(X/R_0^2)$ on the weight, signed increments (2) for both pairs. Conditional transfers. The reduced model leaves the graph average (3) unresolved. |
| [B2 opposite intervals](../work/M0.B2-80-result.md) · [D1](../work/M0.D-93-transfer.md) | [Exterior](../work/M0.B2-78-exterior.md), [central](../work/M0.B2-78b-central.md), [exterior review](../work/M0.B2-79-exterior.md), [central review](../work/M0.B2-79b-central.md), [pulses](../work/M0.B2-79c-pulses.md). B2-75–77, L27 (1). | Central scalar pairing $O(\lambda^2)$ on B2-77 graphs. Exact obstruction to small central charge. Refocusing defeats the exterior target for arbitrary diagonal model residuals. Graph estimate (4) open. |
| [D2 force on an exact graph](../work/M0.D-96-result.md) · [Graph review](../work/M0.D-95-audit.md) · [Current review](../work/M0.D-95b-moments.md) | [D-94](../work/M0.D-94-force.md), D-90 §1 and D-92. Horizontal plane, each prescribed $R_0\asymp c(\log m)^2$ and small fixed strength chosen afterwards. | Uniform projected primitive threshold fails. The weighted force and mixed work are small on the same tests. See D-100 for the opposite order of choices. |
| [B2 exact pulses](../work/M0.B2-83-result.md) · [D1](../work/M0.D-97-transfer.md) | [Graph](../work/M0.B2-81-variation.md), [first path](../work/M0.B2-81b-tube.md), [second path](../work/M0.B2-81c-path.md), [construction audit](../work/M0.B2-82-audit.md), [path review](../work/M0.B2-82b-tube.md), [independent review](../work/M0.B2-82c-path.md), [split review](../work/M0.B2-82d-split.md) | The signed profile on the exact graph yields $\gtrsim\lambda^2(m/p_m)\log p_m$ on unmasked scalar observations. The localized masked model defeats B2-80 (4). The first split defeats D-34 (3) without selection. The B1 trace and grouping tests fail here. |
| [D2 transverse growth](../work/M0.D-100-result.md) · [Model](../work/M0.D-99-model.md) · [Graph](../work/M0.D-99b-graph.md) · [Sign](../work/M0.D-99c-signs.md) · [Increment](../work/M0.D-99d-increment.md) | [D-98](../work/M0.D-98-adjacent.md), D-90 §1, D-94 profiles, fix strength before the large logarithmic coefficient. | Exact graph obstruction to D-96 (4) at the prescribed adjacent band and to (3) for the D-88 exponents. On each partial segment of the prefix the diagonal work increment is minus the change in the squared deficit up to smaller errors. The mixed work does not follow. |
| [B1/B2 selected splits](../work/M0.B2-86-result.md) · [D1](../work/M0.D-101-transfer.md) | [Insertion](../work/M0.B2-84-selection.md), [full review](../work/M0.B2-85-audit.md), [dilation review](../work/M0.B2-85b-dilation.md). Horizontal exact graph, B1-09 selection and either fixed rule of D-97. | Uniform selected D-34 (3) implies the logarithmic decay B2-86 (2). B2-65 (1) fails on the conditional insertion. Exact witnesses of decay failure remain open. |
| [D2 longitudinal separation](../work/M0.D-104-result.md) · [Derivation](../work/M0.D-102-inner.md) | D-100 (3), D-80 (8) and D-90 (7) on D-102 §1 events. [Review and refinement](../work/M0.D-103-audit.md), [partial faces](../work/M0.D-103b-faces.md), [narrower strip](../work/M0.D-103c-strip.md). | Original work off the $\nu^{-1/3}$ strip including opposite roots. Auxiliary primitive and increment at $\nu^{-1/16}$. Same-sign strip open. |
| [B1/B2 radial evolution](../work/M0.B2-89-result.md) · [D1](../work/M0.D-105-transfer.md) | [Derivation](../work/M0.B2-87-decay.md) using L25–27 and B1. [Radial review](../work/M0.B2-88-audit.md), [centered review](../work/M0.B2-88b-cutoff.md), [translated tests](../work/M0.B2-88c-centers.md). | B2-86 (2) holds for small smooth radial horizontal graphs even with deep chains. Conditional centered bound on nonradial graphs. Exact obstruction to deriving its hypotheses by inversion symmetry. General decay open. |
| [D2 matched intervals](../work/M0.D-108-result.md) · [Derivation](../work/M0.D-106-matched.md) | D-102 §1, D-104 (4), [general audit](../work/M0.D-107-audit.md), [stress review](../work/M0.D-107b-stress.md), [application audit](../work/M0.D-107c-graphs.md). | Equivalence to a terminal observation and conditional estimate with two transverse widths. The target holds on D-98 graphs throughout each retained segment. Separate terminal rows pay a logarithm. General signed estimate (5) open. |
| [B1/B2 quadrupole example](../work/M0.B2-92-result.md) · [D1](../work/M0.D-109-transfer.md) | [Exact construction](../work/M0.B2-90-angular.md) with L25, L27, L29–30, B1 and B2-89. [Full audit](../work/M0.B2-91-audit.md) and [optical audit](../work/M0.B2-91b-optics.md). | B2-89 (3) fails for general even initial height and velocity of angular degrees zero and two. Coarse mass decays on this family with deep exterior chains. Fixed dilations and the general estimate remain open. |
| [B1/B2 overlapping shells](../work/M0.B2-95-result.md) · [D1](../work/M0.D-113-transfer.md) | [Calculation](../work/M0.B2-93-overlap.md), B2-90, L19, L24–25, L27 and L29. [Mass review](../work/M0.B2-94-audit.md) and [peak review](../work/M0.B2-94b-peak.md). | Unweighted interval mass on a restricted class. The derivative peak survives and high D1 crossings are excluded on the same graph. The displaced-chain contraction fails numerically. |
| [D2 signed terminal annuli](../work/M0.D-112-result.md) · [Derivation](../work/M0.D-110-annuli.md) | D-102 §1, D-106 (7), D-108 (1),(5), [full review](../work/M0.D-111-audit.md), [moment review](../work/M0.D-111b-moments.md). | The signed sum costs $O(\beta_0(\kappa+X))$ on retained general graphs. The target follows for $X\lesssim\beta_0$. The general case at $\delta\asymp X\asymp d$ is open. |
| [D2 terminal cube sums](../work/M0.D-116-result.md) · [Calculation](../work/M0.D-114-cubes.md) | D-112 (3), D-113, [full audit](../work/M0.D-115-audit.md), [moment audit](../work/M0.D-115b-moments.md) | D-116 (1) covers short times and small intervening mass. The joint signed estimate (2) remains open. |
| [B1/B2 displaced dilates](../work/M0.B2-98-result.md) · [D1](../work/M0.D-117-transfer.md) | [Transport and cone iteration](../work/M0.B2-96-dilates.md), [moment](../work/M0.B2-96c-flux.md), [early times](../work/M0.B2-96b-launch.md). [Main](../work/M0.B2-97-audit.md), [local](../work/M0.B2-97d-local.md), [flux](../work/M0.B2-97c-flux.md), [launch](../work/M0.B2-97b-launch.md) and [cap](../work/M0.B2-97e-caps.md) reviews. | B2-95 (5) and interval mass for the fixed nonradial profile. Restrict shifts to nonnegative integers. High D1 selection excluded. Opposite caps defeat uniform spreading, leaving (4) open. |

**D2 · Terminal mass and cube sums, 27 December 2026.**
[Derivation](../work/M0.D-114-cubes.md) · [Audit](../work/M0.D-115-audit.md) · [Tilt and moments](../work/M0.D-115b-moments.md) · [Verdict](../work/M0.D-116-result.md).
For the retained general graphs and first matched scalar pair in
[D-112](../work/M0.D-112-result.md), the short time work costs
$o(\beta_0^2)$. On $h>H_\delta=\sqrt m/(\lambda\delta^2)$,
$X_h\le\sigma\delta$ and $0<\sigma\le\sigma_1=m^{-1/4}$, the
positive cube sum costs at most
$$
 C\beta_0\left(\sqrt{\sigma X(X+\kappa)}
       +X(\alpha/\beta_0)^{3/4}\right).
$$
This covers $\sigma_0=(\beta_0/d)^2$ at the target and
$\sigma_1$ for $\delta\le\beta_0/\sigma_1$. At $X\asymp d$
the wider bound still permits a factor $m^{3/8}p_m^2$.
Two bursts saturate a scalar majorant only. The first unresolved
signed work is D-116 (2). The unweighted endpoint remains open.

**B1/B2 and D1 · Displaced dilates, 27 December 2026.**
[Main calculation](../work/M0.B2-96-dilates.md) · [Launch](../work/M0.B2-96b-launch.md) · [Moment](../work/M0.B2-96c-flux.md) · [Verdict and five reviews](../work/M0.B2-98-result.md) · [D1](../work/M0.D-117-transfer.md)

B2-95 (5) holds for the fixed degree-zero and degree-two
nonradial profile with zero velocity. Uniformly in the length,
$\sup_l (1+l)^m\mathcal J_l([0,1])\le C_m$ for every fixed
$m>0$, and $\mathcal I(K)\lesssim |K|^{1/3}e^2$ on closed
intervals. These long significant chains exclude high D1 selection.
On fixed prefixes the polarized currents give a local gain.
Iteration on small cones pays for the initial loss in the
full chain. Use $d\in\mathbb Z_{\ge0}$ in B2-96 (5)–(6).
Arbitrary negative shifts fail numerically. Shrinking opposite
caps defeat uniform spreading on exact graphs, while (3) of
the verdict retains a directional derivative gain. This does
not settle their projected observation or the general endpoint.

**Standing endpoint priorities · 27 December 2026.** After each active
review, give regular alternating or parallel specialist capacity to
[aggregate bootstrap and exceptional fragments](../work/M0.A.md) with B1,
B2 and D3, and the [connection and curvature calculation](../work/M0.D2.md)
with D2. Revisit [actual graph evolution](../work/M0.G.md) periodically and
whenever a scalar obstruction suggests a graph-specific route. Preserve
the strict publication priority. At each handoff state the precise goal,
whether it is necessary or only sufficient, and what weaker bound would
suffice. Connect narrower tests to this hierarchy before pursuing them.

**D2 result.** The [two momenta](../work/M0.D-120-result.md)
and [connection reduction](../work/M0.D-123-result.md) leave three
signed integrals on the $X\asymp d\asymp m/\nu$ window. Keep
$\sigma=m^{-1/4}$, $h\asymp\sigma d$, $\delta\asymp X/\sigma$,
$D=\lambda X$, $\beta_0=\sqrt m/(\nu p_m^2)$ and $p_m=\log(2+m)$.
[Relative motion and transfer](../work/M0.D-127-result.md) reduce the
work to opposite frozen background time signs with
$cM^2\le 2^{k+b}<m M^2$ at screen scale $M$. Both independent
gradients, both nested terms and all frequency returns are retained.
Only the direct clock is enlarged for the finer modulation restriction.
A common center cannot remove the drift difference.

The [strip calculation](../work/M0.D-125e-strip.md) improves the bound
on the signed work after the primitive replacement to
$C m^{-3/16}p_m^{1/8}\mathcal Y_j(I;D)+o(\beta_0)$.
Use the [individual cap tail repair](../work/M0.D-126b-longitudinal.md)
and [strip audit](../work/M0.D-126e-strip.md). At full mass the direct
and nested allowances divided by $\beta_0$ still grow as
$m^{5/16}p_m^{17/8}$ and $m^{1/16}p_m^{17/8}$.
[D-127 (1)](../work/M0.D-127-result.md) is open. It suffices for this
local contribution. Necessity is unknown. Marking disjoint whole
fragments leaves the weighted sum in D-127 §4 unpaid.

**Aggregate handoff.** [A-03](../work/M0.A-03-result.md) verifies the
single-launch transfer with the sharp band at launch, both curls and
all frequency returns. One full loss in $m$ on one fragment in $m$
is affordable at bounded remaining cost. [A-07](../work/M0.A-07-result.md)
gives the covariance and signed ordered path comparisons. Its weighted
excess (4) remains open. Arbitrary masks can lose the square root of the
block count in the abstract model.

On $K$ with $h=|K|$, $X=\mathcal I(K)$ the [variable cutoff count](../work/M0.D-125d-count.md)
and [audit](../work/M0.D-126d-count.md) give another sufficient route,
[D-127 (3)](../work/M0.D-127-result.md). Write $N_j$ for the minimum
L24 child count and $n_j=N_*+\lfloor\nu(h^{1/3}+X)/m\rfloor$.
One can pay for deleting pairs with $N_j([r,t])\le n_j$ after
integration on all of $K$. Use a fixed boundary parameter for the
sharp mask. Keep whole rectangles for the version minimizing over spans.
Every remaining pair has $\mathcal I([r,t])\gtrsim m^{-3/2}$ and
$t-r\gtrsim m^{-9/2}$. Short observations can be omitted in this test.
The propagation between observations remains unchanged.

**Common-launch test.** [A-11 (1)–(2)](../work/M0.A-11-result.md)
reduces this last scalar cost to a signed sum on separated children
of one evolution. The ordered kernel may use frozen compressed inverse
energy at the earlier event with causal reach between small open balls.
An exceptional set of $O(n_j)$ whole children fits even the square
test. Keep the same rows in every entry and the positive part outside
the signed sum. The [flat estimate](../work/M0.A-10b-flat.md) needs a
kernel bound in addition to the area calculation. The variable graph
estimate is open. A large scalar observation forces many successive
links with small jumps, without producing a continuous maximizing path.

**Actual graph.** Use the prescribed translation of
[G-03](../work/M0.G-03-result.md), $\Psi=\sqrt{Q_p/Q}\,\partial_t F$.
The actual version of D-127 (3) with the same count threshold on all
$j\ge1$ is equivalent up to absorption to the quadratic smooth rate.
[A-11 (3)–(5)](../work/M0.A-11-result.md) uses a localized one-form
estimate and the stress of the same averaged columns. At large
near-maximal ratio $F^*$ the high slope and the actual translation
share signed observations. At every fixed depth repeated lower blocks
near $j_{i+1}=2j_i/3+O_i(\log(2+m))$ must occur within moving balls
about one graph causal curve. The first successor has a nearby initial
amplitude $\gtrsim(F^*)^{1/4}h^{-1/6}m^{-3/4}$. Later bounds
deteriorate. A quantitative high mass at the first step uses a wider
tube. No trace on the center, simultaneous peaks or nested quantiles
follow. The [one-annulus tests](../work/M0.G-01b-tests.md) miss selection.

**D2 · 28 December.** [D-131 (1)–(9)](../work/M0.D-131-result.md)
improves the overlap cost to $\sigma p_m$ and the signed primitive
allowance to $m^{-1/4}p_m\mathcal Y_j+o(\beta_0)$ on the original cut.
A smooth observation weight is admissible. The momentum error still
charges the full propagated norms. The signed estimate removes the
screens $M\ge\lambda\delta m^{3/8}p_m^4$. The positive comparison
has a separate upper cutoff and needs half thresholds on the remainder.
The local signed bound (15) remains open.

Two currents give $R^{4/5}$ for the squared generator contraction.
At $R=m^{12}\nu^{-2}$ the projection step gives $m^C\nu^{-1/10}$
for encounters with one compatible curve. The cover of independently
chosen witnesses remains unproved. The independent evolution estimate
(7) has an angular deficit cost. General inputs need a summation
including mixed terms or another way to charge the deficit.

**Aggregate and actual graph.** [D-131 (10)–(14)](../work/M0.D-131-result.md)
allows deleting observations on a fixed union at the price of one
evolution there plus baseline. Keep the intervening maps. The optimized
subdivision (11) uses one causal curve at a larger radius. A-11 (6a)
also suffices for the common scalar comparison. The marked excess
and retained signed work in (13) are open. The alternative A-11 (7)
uses all positive indices on the prescribed translation. It is equivalent
up to absorption to the smooth rate. Neither the scalar criterion nor
the uniform local signed estimate has established necessity.

**Aggregate and actual graph · 28 December.** [A-15 (1)–(3)](../work/M0.A-15-result.md)
control the two ordered observations on the exact flow by a squared
logarithm and one common weight. One separated time cut suffices with
the stated loss. The adjoint has a signed source. For other maps (5)–(6)
require the factorization and quantitative conditions of §4. The polar
comparison controls the energy change and leaves the rotation.
[A-14b](../work/M0.A-14b-prices.md) corrects the incomplete stopping piece
in (7) at baseline cost. A price of order $m$ needs order $m$ disjoint
windows carrying mass near $\nu^2$. The higher population can be
separate. [A-15 (9)–(10)](../work/M0.A-15-result.md) restrict the actual
signed test to gaps and quantified visits. The test is equivalent up
to absorption to the quadratic smooth rate and remains open.

**D2 · 28 December.** [D-135 (4), (6)–(7)](../work/M0.D-135-result.md)
improve the direct and nested observations by a null conformal moment
and tilted terminal strips. The whole-product signed estimate saves
$p_m=\log(2+m)$ in its leading cost. A sufficient mass threshold is now
$X_I m^{-1/4}p_m^{-2}$. The signed local test (1) and the weaker
positive requirements (5) remain open. The signed comparison of
transported weights needs the [initial face repair](../work/M0.D-134-current.md)
and still lacks (3) for the actual force cutoff.

**Two currents.** [D-135 (9)](../work/M0.D-135-result.md) restricts the
angular charge to the background columns and the causal segments
between observations. It tends to zero on the distant translated
pulses at fixed graph and frequency. The alternative generator estimate
(11) improves the tube exponent to $(11-\sqrt{13})/9$ with a full
velocity cost. The projected force then has a radius contribution
$m^C\nu^{-g}$, $g=2(11-\sqrt{13})/9-4/3$, on a single path. The actual
angular charge (10) and direct weighted observation remain open.

**A and G · 28 December.** [A-19 (1)–(4)](../work/M0.A-19-result.md)
separates the optimized gap and visit observations. They suffice
together and are equivalent up to absorption to the smooth rate.
A mixed estimate is unnecessary for this reduction. Completed
windows with disjoint interiors per index obey
$\sum_{j,S}M(S)/2^j\lesssim X$, removing the level factor in the
small-weight discard. Keep the last incomplete piece. The new
ordinary mass threshold gives the crossover $\sqrt m\,p_m^4$.

**D2 and visits.** [A-19 (5)–(9)](../work/M0.A-19-result.md) gives
a narrower necessary mass band for large signed work and a
separate price for one evolution. Neither result locates actual
high observations. On the prescribed translation the reciprocal
incidence comparison uses one portion of the column current
through both visited parents. Keep the correction to the
commutator window in §4. At full observed count the same
lower label can occur at both ends. The numerical loss for an
ordinary single tube is separate from graph examples.

**D2 · 28 December.** [D-139 (1)–(5a)](../work/M0.D-139-result.md)
gives $m^C(\nu^{-2/3}+\nu^{-1/3}\sqrt{x_O})$ in units of
$T_*\|a\|_{L^2(P)}^2$ for the two exact ordered rows across a cut.
Use the original force at fixed relative angle, or the new weight
$W^\circ$ over all angles. The change to $R^\circ$ is small **only
in the signed event integral**. The screen identity forces a gap
$\gtrsim m^{-1/2}$ for the resulting multiplier. Keep the moving
frame, the full intervening times and integer screen levels across
windows. The close part of the unrestricted original positive
weight is still open.

**D2 and propagation.** [D-139 (6)–(9)](../work/M0.D-139-result.md)
pays for the auxiliary skew and half-deformation changes in
[A-13c (10)](../work/M0.A-13c-maps.md) at fixed polynomial cost in
$m$. Ordered work is comparable in both directions up to baseline.
The summed observation (8) is open. The separate signed target
(9) has different launches and a smaller price. Neither test is
known necessary.

**Aggregate, D2 and actual evolution · 28 December.**
[A-23 (1)](../work/M0.A-23-result.md) gives $x_K\lesssim
e_{\rm in}^2 |K|^{1/3}$ for smooth small exact graphs under the
mass bootstrap, with no data weight. It covers both the visits
and the gaps in [A-19 (1)](../work/M0.A-19-result.md) directly.
The [composition audit](../work/M0.A-22g-composition.md) checks the
grid, projected currents and one common angular launch on the
remaining directions. The exact test in [A-22f §4](../work/M0.A-22f-optics.md)
shows why the directional assumption cannot be used indiscriminately.

**D2.** [G-05 (1)](../work/M0.G-05-optics.md) and the
[optical review](../work/M0.G-06-optics.md) extend the smooth
calculation to arbitrary high one-forms with both sources on
the same smooth graph. [G-06f](../work/M0.G-06f-ordered.md) checks
the ordered observation. [G-06g](../work/M0.G-06g-grid.md) checks
the additional grid $m^3/\nu$ for the curve price on all of a
selected $K$. Together they pay both sums in [D-139 (8)](../work/M0.D-139-result.md)
with zero skew and half-deformation. The distinct signed (9)
on one window remains open.

**Actual graph · 28 December.** [G-07](../work/M0.G-07-result.md)
gives the unweighted small-data flow on a fixed plane. The
[comparison audit](../work/M0.G-06b-comparison.md) checks both
difference estimates. [G-06d](../work/M0.G-06d-target.md) checks
the direct and smoothed fixed target. Use the smaller radius
of [the integrated proof](../work/M0.G-05e-flow.md) for uniqueness
against arbitrary continuous competitors.

**Physical comparison · 28 December.** [G-11 (1)](../work/M0.G-11-result.md)
and [the joined review](../work/M0.G-10e-cones.md) give unweighted
comparison on small physical cones for local essentially bounded
$H^{5/3}$ slopes with positive margins. No trace weight or
smallness of the competitor on a global plane is assumed.

**D2.** [G-09c](../work/M0.G-09c-rough.md) and
[G-09d](../work/M0.G-09d-forms.md) extend the projected estimate
to rough constructed backgrounds with both sources. The
[exact graph test](../work/M0.G-09f-operators.md) excludes full
energy operator norm convergence for varying scalar inputs.

**Physical endpoint · 28 December.** [G-15](../work/M0.G-15-result.md)
records the [integrated calculation](../work/M0.G-13e-physical.md)
and [composition audit](../work/M0.G-14e-physical.md). The common
interval, strong solution, local uniqueness, $L^2$ comparison and
continuity follow for general unweighted data from G-07 and G-11.
The [physical D2 estimate](../work/M0.G-13c-forms.md) and
[review](../work/M0.G-14c-forms.md) include all returns at fixed
output, both sources and arbitrary common faces. This is a
separate consequence.

**Secondary experiments after integration.** [G-16](../work/M0.G-16-audit.md)
is addressed by [L62](../work/L62-12-result.md), including the geometric
projection and angular error estimates. Its (1) is sufficient. Even a
summed absorption bound could suffice for smooth mass, with a
separate tail check for continuity. For D2 the next test is the
signed individual window in [D-139 (9)](../work/M0.D-139-result.md),
with both time faces at a common real weight. Its resolution
is independent of the endpoint paper. Keep the strict scope frozen.

The next **B1/B2 and D1** test is [B2-98 (4)](../work/M0.B2-98-result.md)
with opposite caps of aperture $2^{-L/2}$ about one axis.
Derive or disprove the projected bound at fixed depth using the
surviving signed derivatives, with the opposite sign, all returns
and the cutoff height included. Full localized slope smallness
is unavailable. D1 selection on the full varying family and
the joint comparison on selected groups remain open.

Keep the B2-65 metric test on other moving fragments, D-34 (2)
allowing dependence on the number of children per parent and
D3's D-24 (26) or D-27 (5) with L24-02 (17). Other widths,
time ratios, chord sums, tilt and one-forms with curl remain
separate. All are nonblocking.

The cards can advance independently. B1 gives a necessary
chain of initial indices near $j\mapsto2j/3$ with individual
thresholds and logarithmic windows. Sparse and dense numerical
arrays realize long chains. Whether an exact evolution can
accumulate the corresponding observations is open. B2 must
account for both signs, angular localization, changing cutoffs,
trace errors, leakage and forcing without extending an optical
interval by assumption. Keep the verified single-interval logarithm
and the numerical obstructions below as separate tests.

Record dated derivations, fresh audits, verdicts, failed steps,
first unresolved formulas and the next experiment separately for
each card. Accept results only after independent derivation and
fresh review. Update this table and the secondary entry in STATE.md
at handoffs. Include both tracks separately in session summaries.

## Pending, nonblocking investigation

[M0 · Multilinear estimates at $8/3$](../work/M0.md) remains separate.
At the transition to scalar dispersion, the [M0.B derivation](../work/M0-01-slope.md),
[observation estimates](../work/M0-03-result.md) and [fresh audit](../work/M0-02-audit.md)
test the loss on one interval. The logarithm is necessary even for
exact slopes. A causal observation and the positive spatial supremum
have different costs in the tested families. Repeating independent
inputs does not test a single evolution across time cuts.

At angular summation the [flat product](../work/M0-04-flat.md),
[graph transfer](../work/M0-06-result.md) and [fresh review](../work/M0-05-audit.md)
rule out (M0.2). The fourth-order angular gain survives summation
and has size one on the offending pairs. The separated-frequency
tests also cover distinct independent grids. The graph conclusions
concern the size on one interval relative to the global norm.

At interval counting [L7.C](../work/L7.md) led to an
[adaptive partition](../work/L7-02-endpoint.md), a
[second calculation](../work/L7-04-result.md) and
[fresh audit](../work/L7-03-audit.md). The extra weighted
sixth-power sum suffices at equality. The dense and sparse
numerical examples rule out an implication from the local
scalar bounds alone.

For the Jacobi source the [three-input calculation](../work/M0-07-forcing.md),
[second proof](../work/M0-09-result.md) and [review](../work/M0-08-audit.md)
give (M0.3) under the mass bound. L7 requires no M0 conjecture.
The unweighted positive sum on a general graph at $8/3$, the
potential alone (M0.1) and angular flux remain pending.
Return to the relevant M0 tests for localized variations and
rough comparison with independent derivation and fresh review.

## Boundary of the L0 result

The [geometry proof](../work/L0-01-geometry.md) controls all four
columns. The [energy proof](../work/L0-02-energy.md) keeps the actual
time derivative in the truncated connection. The full source estimate
uses (E6). Replacing its right side by $\mu_k\Lambda_k$ fails for a
time tilt by (E15)–(E17). No later row should assume that strengthening
uniformly in the plane.

In [L0-04](../work/L0-04-result.md), (9) square-sums **integrated**
source differences with a fixed shift at each scale. The shift supremum
is outside the time integral. It does not propagate the separate time
suprema of the field or the slopes.

## Boundary of the L1 result

The [current](../work/L1-01-current.md) gives a conserved positive
slope integral and a one-exponential estimate for the four columns.
The [block calculation](../work/L1-02-reconstruction.md) recovers
$H_\gamma\simeq\|P_0q(t_0)\|_2+W_\gamma$ on $|J|\le1$. The latter
equivalence uses only the time integral of the inverse map for the
ball. It is independent of $\mathcal I(J)$.

Direct spatial tests give the desired propagation estimate on
$|J|\mu_j^{3/2-\gamma}\le1$ by [L1-04, (11)](../work/L1-04-result.md).
For the remaining indices a bound by absolute values of the scalar
divergence commutator fails on every fixed nonzero tilt, by (5)–(9).

## Boundary of the L2 result

The [simultaneous derivative](../work/L2-01-chord.md), (A9),
and the [corrected averages](../work/L2-02-mass.md), (M4)–(M11),
give the missing propagation for the complementary indices.
The [weighted argument](../work/L2-04-result.md), (8)–(10), also
works for $j\ge1$ with $\mu_j^{-1}\le |J|$ using the same kernels.
For the ball retain the L1 spatial estimate. The mass partition in
L2 is independent of frequency and costs $C e^{C\mathcal I(J)}$.
An upper bound on $\mathcal I(J)$ in terms of the trace still
requires spacetime control. In particular, the dispersive time
partition and the three M0 questions are separate from L2.

## Boundary of the L3 result

The [cutoff estimate](../work/L3-01-jets.md) controls the three time
derivatives of the height, including high inputs returning to the
ball. The [optical calculation](../work/L3-02-rays.md) uses the full
curvature of the coarse metric, which can have nonzero mean curvature.
The [synthesis](../work/L3-04-result.md), (4)–(10), allows the
smaller coefficient $\Lambda_k/\sqrt M$ for the rays and integrated
defects. The pointwise counterexample (11)–(12) requires keeping
$h$ with $\partial_t^2 c$ in this version. In the operator estimate,
place the rough factors outside and use scaled derivatives of the
coarse factors. These bounds enter L4 before any adjoint is taken.

## Boundary of the L4 result

The [operator proof](../work/L4-01-fixed.md), (F8)–(F13), uses a
positive weight on one cube and the scale $\lambda/P_M$ in the
smooth comparison remainder. Retaining radial oscillation gives
Schur cost $C_G\tau^r P_M^2$. The [referee test](../work/L4-03-audit.md),
(R5)–(R8), disproves the proposed scalar bound
$\tau^{18}P_M^3\lesssim\Delta+\tau$ at $\gamma=2/3$ on exact graphs.
The [result](../work/L4-04-result.md), (10)–(11), keeps the sharp
projection on data and uses a smooth extension on the input.
Sharp incoming columns admit no uniformly bounded right inverse.

The [energy proof](../work/L4-02-error.md), (B7)–(B9), controls all
outputs on one interval. Comparison with an existing scalar wave in
(B10) retains $e^{C\mathcal I(I)}$ from the L1 current. The L4 budgets
do not provide that factor. The different-time angular estimate is
supplied by L5. Transfer and accumulation are separate.

## Boundary of the L5 result

The [angular proof](../work/L5-01-angular.md), (A3)–(A7), controls
the first angular derivative of the phase correction along a segment.
In [L5-04, (5)](../work/L5-04-result.md) the excluded cap at
$|x-y|\simeq |t-s|$ costs $O(\mathcal J([s,t])/(M|t-s|))$.
The L5 budgets absorb this cost for widths $\nu\ge1/\lambda$.
The optional refinement (A11) is separate. The [audit](../work/L5-03-audit.md),
(R4)–(R5), rules out one scalar majorant for all smaller widths.

The [operator calculation](../work/L5-02-observation.md) and L5-04
(6)–(9) bound every scalar row for both signs, with decay only in
the same-sign composition. Observation can use arbitrary positive
finite time measures. The phase, budgets and source integrals use
one graph and ordinary graph time throughout.

## Boundary of the L6 result

The [local comparison](../work/L6-01-recovery.md) uses the relative
slope energy and all partial projection products. The
[synthesis](../work/L6-04-result.md), (3)–(6), lets the freezing
time minimize $\Lambda_j$ and sums the squared coefficients over
both cells and scales on a fixed interval. The conservative
divergence row absorbs the time derivative of the density.
The inverse on the output annulus retains two stationary modes.
The ball uses a separate direct estimate.

The [transfer](../work/L6-02-transfer.md) requires additionally
$\mathcal I(I)\le\eta_0$ for the one-form current. It matches
gradient data on a band at a time chosen using the spatial curls.
The observation bound on the difference uses all frequencies.
Absorption fixes a finite number of source cuts, then a band
and then the smallness thresholds. This argument uses a common
pair of phases across those cuts.

For actual columns, (16) uses L2 on the average. The unaveraged
error uses (17) or the low subtraction of L6-01 (C2)–(C7).
The [review](../work/L6-03-audit.md), (R7)–(R9), gives a second
subtraction argument. The localized estimates with $D_j(K)$
include all projected graph derivatives in (2). The simultaneous
error bound (5) alone does not sum the main terms of (19).

## Boundary of the L7 result

The [additive count](../work/L7-01-count.md) pays for changes of
phase by elapsed time and integrated mass at each frequency.
Only the observed **output** on the exact graph is added.
[Balancing the two costs](../work/L7-04-result.md), (4)–(7),
bounds the excess counts jointly. [Bisection](../work/L7-02-endpoint.md),
(3)–(4), also keeps the local input on each piece. Propagation
from either face by L2 and strict improvement of the mass and
slope norms require no additional trace weight for $\gamma>2/3$
at $\sigma=1/2$. The endpoint substitute requires smallness in
the additional weighted sequence norm of L7-04 (1).

The [Jacobi estimate](../work/M0-09-result.md) uses (6) of L7-04
on $dZ$ as well as on the two projected graph fields. The
gradient inverse gains one derivative on the output annulus.
For the ball use the $L^6_x$ representative. The energy absorbs
the potential source, and the signed pairing follows on the same
graph. This argument needs no $L^1_tL^3_x$ estimate of the
potential. It does require a solution for the third input or
a bound on its wave operator.

The [higher current](../work/L8-04-result.md) uses the
outer derivative as the free slot. Equations (3)–(5) keep
curvature on the derivative and differentiate the Gauss
products. The first mixed term at $m=4$ is genuine. Two
independent spatial estimates, [L8-02 (E5)](../work/L8-02-energy.md)
and L8-04 (16), give $\|\mathcal LG\|_2\lesssim_m B^2\|G\|_2$.
The slice energy argument needs L0 and L1 plus the small
slope ball. It has exponential dependence on the full mass
and works independently of the Jacobi estimate. For the
$h^{2\gamma-1}$ refinement use L2, L6–L7 and the three
input exponents in M0-09. Projection of the connection and
the lower slope products is checked in L8-04 (10)–(15).
The order-three estimate suffices for an $H^3$ restart
criterion. All higher orders together also give a smooth
limiting trace at an open end.

[L9-01](../work/L9-01-construction.md) obtains a local interval
from the cutoff energy, removes the cutoff, then restarts the
exact solution by L7–L8. [L9-02](../work/L9-02-comparison.md)
uses this interval on the segment of smooth data and the
audited Jacobi forcing estimate on each exact solution.
A pair-dependent quadratic error vanishes after summation
as the mesh tends to zero. The resulting $L^2$ comparison
and L8 applied to smoother data give the explicit $X_a$
tails at all $a>0$. Cone agreement and smooth extension
localize the comparison to shrinking physical balls.

[L10-01](../work/L10-01-flow.md) obtains the strong flow by
the explicit L9 tails and the mass tails before Young in L7.
The time flux and curl give a strong time derivative. The
cutoff defect is summable even at $\gamma=3/4$. Comparing to
a fixed terminal time gives uniqueness on a small global
perturbation ball. [L10-02](../work/L10-02-local.md) uses
rescaled compatible extensions and the L9 physical comparison
on the remaining interval. This proves local comparison and
cone agreement directly for distributional competitors,
independently of rough construction.

[L11-01](../work/L11-01-patching.md) and
[L11-02](../work/L11-02-comparison.md) independently sum the
physical patches. The derivative of the height cutoff uses
only the slope. The uniform local theorem supplies overlap
agreement. Frequency convolution before summing the cells
propagates the block suprema. The input tails and L10-01
(F14) give continuity. Convex intersection means allow an
auxiliary common-plane restart at an arbitrary observation
boundary. The [review](../work/L11-03-audit.md) supplies the
sharper shifted weight at equality and a compatible trace
counterexample to $\sum_i Z(E_i)^2$ control. Equation (R8)
needs only sixth powers.

[L12 (4)–(6)](../work/L12-05-result.md) gives a sufficient
normalized threshold $c(\gamma-2/3)^{3/4}$. L6 needs the
five-row launch at a curl-selected time on one piece.
L8 uses the slice inequality with uniform smallness.
M0-09 enters on smooth increments, with mesh refinement
before the rough limit. L12-03 (9) passes a separate
interval supremum in each block to the physical flow.
The strict composition has no B1 or B2 premise.

[L13](../work/L13-04-result.md) gives the frame module with absolute
variation $\sum_{j>l}\|K_j-K_{j-1}\|_\infty\lesssim B B_{>l}$.
The mixed term is necessary. [L14](../work/L14-04-result.md)
gives the differentiated Codazzi sources. Its sharper mixed
estimate (2) is separate from the proof of (3).
[L15](../work/L15.md) tests the translations for the later chord
calculation. The strict result requires neither of the additional
tail refinements nor any B2 product bound.

## What to check in each transfer

- Recompute the trace and curl contractions, projection identity and
  Gram normalization with four frame columns. Keep the plane tilt.
- Recalculate Bernstein and Sobolev exponents in $\mathbb R^3$,
  including high inputs with output in the ball. Check logarithms
  before deciding whether the norm uses an absolute or a square sum.
- For $\omega\in\mathbb S^2$, redo the angular measure, phase
  derivatives and radial integral. Check the fixed-time trace and
  integrated error separately from the pointwise phase identity.
- For each interval argument record what is fixed across the partition,
  the permitted time and integrated mass, and how the estimates combine.
  Separate the regularity costs of stability and smooth propagation.
