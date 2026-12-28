# Publication scope and progress

27 December 2026 · [State](../STATE.md) · [Article](../publication/main.tex) · [Read offline](../review/2026-12-27-publication-18.html) · [Specialist guide](../review/2026-12-27-specialist-guide.md) · [Sources and provenance](publication-provenance.md) · [First review](../work/L42-04-result.md) · [§4](../work/L43-04-result.md) · [§5](../work/L44-03-result.md) · [§6](../work/L45-04-result.md) · [§7](../work/L46-04-result.md) · [§8](../work/L47-04-result.md) · [§9](../work/L48-04-result.md) · [§10](../work/L49-04-result.md) · [§11](../work/L50-04-result.md) · [§12](../work/L51-04-result.md) · [§13](../work/L52-04-result.md) · [§14](../work/L53-04-result.md) · [§15](../work/L54-04-result.md) · [§16](../work/L55-04-result.md) · [§17](../work/L56-04-result.md) · [§18](../work/L57-04-result.md) · [§19](../work/L58-04-result.md) · [Global disposition](../work/L59-06-result.md) · [Skeptical and editorial disposition](../work/L60-10-result.md)

## Frozen theorem

One article, scalar height in harmonic graph coordinates on $\mathbb R^{1+3}$ with its physical foliation. The target is [Theorem 1](../publication/sections/theorem.tex). For every finite $s>8/3$ put $a=s-1$, $r=\min(a,7/4)$. Prescribe real inhomogeneous $H^s\times H^a$ data. The slope trace $G=(\phi_1,\partial_z\phi_0)$ has $\|G\|_{H^r}\le M$ and $1+m^{-1}(G,G)\ge q_0>0$ everywhere. Choose the time **before** the data within these bounds. It may depend on $M,q_0,r$ and the fixed profiles. It has no dependence on the low height or the higher data size.

Retain the two-sided solution with $Q\ge3q_0/4$, the physical path estimates and continuity of the height, slope, full differential of the slope and integrated observation in the displayed norms. Each dyadic block has its own time supremum in $X$. Keep the initial ball of the height. Competitors solve the same equation in distributions, have the same traces and have locally essentially bounded $H^{5/3}$ slopes and locally uniform timelike margin through the included faces. No comparison mass, high regularity or trace weight is assumed. Establish continuous local flow, persistence on the same maximal interval and divergence of $\|P\|_{H^r}+(\inf Q)^{-1}$ at each finite end. The dyadic radius in [the physical flow](../tex/flow.tex) can be fixed from the common bounds, so the factor $R^{-b}$ there is allowed in the constants here. The sharper short interval modulus implies the requested observation norm on the common slab of length at most one.

## Decisions on the reviewed results

- **Include** the uniform restart criterion. It is a direct consequence of the same local construction, identification on overlaps and uniqueness. Include finite propagation, compatible paths and local stability as far as needed to prove the theorem.
- **Explain the weight, defer the equality theorem.** [Composition](../work/L36-05-result.md) gives the extra $\ell^6$ norm of $\sqrt{1+j}\,2^{5j/3}\|P_jG\|_2$ in addition to the Sobolev norm at equality. The count makes this weight transparent. The full result also requires restricted tails, a logarithmic interval modulus, weighted approximation, the correct order of summation of cells and a weighted flow topology. Do not add those claims. Retain estimates at $r=5/3$ needed in the competitor argument. For the reference alone strict regularity supplies the weight by $\sup_j\sqrt{1+j}\,2^{-\Delta j}\lesssim\Delta^{-1/2}$, $\Delta=r-5/3$. The unrestricted endpoint is open.
- **Defer** [the one-scale test](../work/L36-05-result.md) and [fixed-center concentration](../work/L37-04-result.md). The compact set of possible centers and open ball with radius equal to the remaining time require a separate continuation and local trace analysis. The restart conclusion above has no such dependence.
- **Defer** [comparison on a plane](../work/L38-04-result.md) and [physical sharp stability](../work/L39-04-result.md). The latter compares constructed solutions at slope order $r-1$ on a common interval, with the specified weight at equality. Its limiting and sharpness statements carry their own hypotheses. The paper needs qualitative continuity and the lower comparison for construction.
- **Defer** [higher comparison](../work/L40-04-result.md) and leave [L41](../work/L41.md) inactive. The audited estimate is at $s-2$ for $s>11/4$, on the $r=7/4$ interval, with a higher size times a $B^{1/2}_{2,1}$ difference as well as the same-order difference. The clock, focusing shell and high forcing corrections in that verdict govern any later use. No extrapolation to rougher backgrounds.
- The 23 underlying modules total 15,171 source lines and 72,560 whitespace-separated tokens including TeX. They include repeated introductions, endpoint branches and sharpness tests. Through §19 the unified source has 7,858 lines and 38,543 whitespace-separated tokens including TeX. The smooth construction uses the higher slice estimate, a direct cutoff residual and restart. The separate mixed spacetime estimate for higher tensors and sharp cutoff rates are omitted. Section 14 uses two finite increments for comparison and derives the negative estimate before summing frequency tails. Section 15 uses extension of a single increment and proves strong completion only at positive gap. Section 16 obtains a short smooth evolution at slope order $5/3$ using a weight on a restricted range of frequencies and a tail beyond smoothing. Section 17 uses the strict reference for one trace weight and a boundary-compatible extension to propagate equality on cones. Section 18 obtains square summability over physical balls at every required real order and recovers the low height from the velocity. Section 19 uses the limit planes to vary the physical data, keeping the original lower threshold for all higher orders. Retain one proof since the frequency estimates feed both construction and uniqueness. An eventual separate treatment of stability has a distinct conclusion, higher tensor estimates and independent sharpness examples. There is no present reason to split the strict theorem.

## Hierarchy and order of proof

The result at the top of this file is the only main theorem. Its proof needs four groups of intermediate results. The numbers indicate article sections. These are dependencies for this route, without a claim that each old lemma is indispensable.

1. **A priori propagation on a given graph, §§2–6.** Normalize about a bounded family of planes. Use all entries of the connection, the two time differentiations, both column equations and the undifferentiated conserved current. Obtain weighted reconstruction and propagation using projected spacetime chords, the mean correction and time displacements inside the original interval. Keep ball and derivative rows. Under the temporary bounds the centered weights give a square envelope with kernel $2^{-|j-l|/4}$. This argument uses no dispersive conclusion.
2. **Observation and improvement, §§7–12.** On that graph control both propagation signs, all scalar and one-form operators and the angular kernel. Obtain estimates on arbitrary subsets of outputs and on subintervals, with both fixed and optimized counts, before closing. Retain general one-form time reciprocals $1/3$ and $i/28$ for $i=7,8,9,11,12,13$. The optimized bound improves the bootstrap. $e\le c\Delta^{3/4}$ suffices for uniform quadratic control, while $c\sqrt\Delta$ permits a sixth-power remainder. The choice of the smaller local size costs no new data assumption.
3. **Construction and comparison on a plane, §§13–15.** Use an independent regularized existence step. Only exact solutions can use the preceding geometry. Higher energies and frequency tails give persistence on the common interval. The signed Jacobi estimate, oriented comparison with forcing, compatible paths and physical speed one give comparison through the completion. Retain the negative norm argument before summing smooth path errors. Constants depending on the smooth pair must disappear.
4. **Identification and return to physical data, §§16–19.** Recover the competing time flux first (§2). Construct short comparisons from smoothed traces without imposing a weight on competitors. Use the local dual distance with boundary-compatible extension, a strict first-exit argument and two directions of time. Patch compatible cutoff heights, sum partition derivatives only after assembly, and control high and spatial tails and fixed-plane extensions for data differences. Conclude the local flow, then iterate with the same lower threshold. There is no use of the target theorem to construct a smooth solution or justify rough comparison.

The main mechanisms to exhibit are projection of the whole orthonormal frame, geometric differences of the second form, cancellation of the first optical defect by the height remainder, the one-form recovery with unrestricted returns, the count matched to the mass, and the separate rough comparison. Distinguish these specific arguments from the established balanced energy principle, affine localization, parametric immersion theory and angular dispersion methods. The [original source review](../work/L42-02-literature.md) gives the respective precedents. No priority or optimality assertion is authorized.

### Theorem and dependency inventory for edition 18

The first two columns follow the article numbering. The third lists explicit cross-references to earlier **technical** sections, excluding §1. They locate dependencies to examine. Proofs also use definitions and calculations in prose, including within the same section. The last column identifies a mathematical step to audit directly, even if the text reaches it through several intermediate results.

| Section | Statements | Earlier sections cited | Passage to check |
|---|---|---|---|
| 1 | 1 | – | Data, state space, permitted constant dependence, two-sided interval and competitor class. The theorem is the target. |
| 2 | 2–3 | – | Plane normalization, second form, normal Jacobi equation, projected frame, local representatives of rough slopes. |
| 3 | 4–5 | 2 | Stress divergence for an arbitrary one-form with curl, moving domains, full frame and conserved slope current. |
| 4 | 6–9 | 2, 3 | Two time differentiations and the translation estimates used by reconstruction and coarse geometry. |
| 5 | 10–12 | 2, 4 | Invert the frame entries with the weighted low returns and projected commutators. |
| 6 | 13–17 | 2, 3, 4, 5 | Projected chords, corrected mean and coupled partition. Recover the envelope from a single initial face. |
| 7 | 18–20 | 2, 4 | Coarse Hamiltonian, common anchor, uniform angular derivatives and the signed correction. |
| 8 | 21 | 7 | Slice operators and separation estimates, including the error in the symbol composition. |
| 9 | 22–23 | 2, 3, 7, 8 | Both Cauchy signs, projected lifting, complementary output and full integrated forcing. |
| 10 | 24–25 | 7, 9 | Angular measure near and away from a stationary direction, kernel norm and the time logarithm. |
| 11 | 26–28 | 2, 3, 4, 5, 6, 8, 9, 10 | Scalar to one-form comparison, stationary columns, retarded forcing and unrestricted returns. |
| 12 | 29–31 | 2, 4, 6, 7, 8, 10, 11 | Budget on each piece, multiplicity in optimizing, subset summation, strict bootstrap at a moving face. |
| 13 | 32–35 | 2, 3, 4, 6, 12 | Local construction independently of exact-graph bounds, exact integer energies and restart with one lower threshold. |
| 14 | 36–39 | 2, 3, 11, 12, 13 | Oriented comparison, signed potential with three factors, path errors and high inputs returning to the ball. |
| 15 | 40–41 | 2, 3, 12, 13, 14 | Comparison on physical cones, fixed-plane completion, time derivative and observation tails. |
| 16 | 42–43 | 2, 12, 13, 14 | Interior smoothing error and temporary bounds for smooth launches at slope order $5/3$. |
| 17 | 44–46 | 2, 15, 16 | Boundary-compatible extension, negative comparison at a fixed target and strict first exit for arbitrary competitors. |
| 18 | 47–49 | 2, 15, 17 | Uniform smallness versus summability over cells, cone identification, mixed norm synthesis and the height ball. |
| 19 | 50 | 14, 15, 17, 18 | Continuity with common extensions, persistence at the original threshold, maximal flow and continuation. |

The only explicit reference from §§2–19 to a later section is the announcement in §2 that the hypothesis (2.10) will also govern §3. The technical text uses §1 for notation, the target, and four overview formulas. The envelope is recovered in §6, the signed defect in §7, the optical budget is defined in §1 and implemented in §§7–12, and the count is deduced in §12. This reference inventory cannot detect an implicit assumption, a circular bootstrap or a missing bound. The [first global audit](../work/L59-06-result.md) tested those implications independently.

## Section register and work cards

The [27 December global review](../work/L59-06-result.md) applies to edition 17 as a whole. Each local disposition below remains attached to its own source version.

| Range | Independent check | Join tested in the final article |
|---|---|---|
| §§2–6 | [Energy](../work/L59-01-energy.md) | Full frame, time rows and one-trace propagation |
| §§7–12 | [Optical estimates](../work/L59-02-optics.md) | Common cell, operator estimates, transfer and improvement |
| §§13–19 | [Construction](../work/L59-03-construction.md) | Smooth and rough evolution, local uniqueness and restart |
| §§11–19 | [Coordinator](../work/L59-04-joins.md) | Counts, both thresholds, closed-index applications |
| §§1–19 | [Global reader](../work/L59-05-global.md) | Entire theorem including the competitor class |
| §§1–19 | [Skeptical reader](../work/L60-06-skeptical.md) | Edition 17, all conclusions and sharp local test |
| §§1–19 | [Independent reading](../work/L60-09-article.md) | Submitted edition 18 with the interpolation proof |
| §§1, 7, 12 and abstract | [Profile](../work/L60-09b-amendment.md) and [final amendments](../work/L60-09c-final.md) | All changes since submission, including hypotheses for prescribing traces |

“Local pass” refers to the dated source version linked in the row. The [final disposition](../work/L60-10-result.md) reconciles these and the integrated reviews. Editorial entries describe the principal changes within the completed cross-section pass. Native typesetting remains unverified for every section. Internal review supplies no external certification.

| Section and card | Reviewed basis | Draft | Mathematics | Editorial | Required input or unresolved issue | Integration |
|---|---|---|---|---|---|---|
| 1. Theorem, context and strategy · [L42](../work/L42.md) | L35–37, primary editions | Written | Theorem and overview reviewed | Abstract, context, profile and order of choices clarified | Strict scope, all citations and amended overview checked | Integrated, reviewed in edition 18 |
| 2. Geometry, frame and time traces · L42 | L13, L26, L28, L33 | Written | Local pass | Clarifications applied | Used at both ends of the proof | Integrated, reviewed in edition 18 |
| 3. Basic energies · L42 | L14, L16 | Written | Local pass | Symbols corrected | Growth involves the mass | Integrated, reviewed in edition 18 |
| 4. Differentiated sources and translations · [L43](../work/L43.md) | L14–15 | Written | Local pass | Exact graph stated explicitly | Both brackets, positive gaps, used in §6 | Integrated, reviewed in edition 18 |
| 5. Reconstruction · [L44](../work/L44.md) | L17 | Written | Local pass | Completion map renamed | Both weight equalities and one ball trace, used in §6 | Integrated, reviewed in edition 18 |
| 6. Chords, averages and propagation · [L45](../work/L45-04-result.md) | L18–19 | Written | Local pass | Repeated scale range and separated constants | Positive gaps, actual integrated mass, local kernels needed again in §11 | Integrated, reviewed in edition 18 |
| 7. Null rays of the smoothed graph · [L46](../work/L46-04-result.md) | L20, pointwise part of L21 | Written | Local pass | Curvature pair exchange and launch time explicit | Common launch, original interval parameters, signed errors for a single phase | Integrated, reviewed in edition 18 |
| 8. Fixed-time operators for the corrected phase · [L47](../work/L47-04-result.md) | L21 | Written | Local pass | Both square roots of the same weighted norm explicit | Full output, smooth profile, paired estimates for the same time and sign only | Integrated, reviewed in edition 18 |
| 9. Data map and wave error · [L48](../work/L48-04-result.md) | L22 | Written | Local pass | Fourier convention and finite mass explicit | Arbitrary trace, full complement, integrated forcing. Observation supplied by §10 on the same family | Integrated, reviewed in edition 18 |
| 10. Angular measure and dispersion · [L49](../work/L49-04-result.md) | L23 | Written | Local pass | Interval budget explicit in §1 | One sign per kernel, every spatial output, ordinary time norms on measurable sets with the logarithm at two | Integrated, reviewed in edition 18 |
| 11. Projected one-forms and the slope · [L50](../work/L50-04-result.md) | L24 | Written | Local pass | Source division before the band explicit | Both halves, flat curl trace, all input frequencies and returns, source subdivision before the band | Integrated, reviewed in edition 18 |
| 12. Counting and improvement · [L51](../work/L51-04-result.md) | L25, L36 | Written | Local pass | Thresholds, finite list and interpolation explicit | Given smooth exact graph, both counts, full mass on the right for output subsets. Existence in §13 | Integrated, reviewed in edition 18 |
| 13. Higher energies and smooth solutions · [L52](../work/L52-04-result.md) | L26–27 | Written | Local pass | Common threshold, separate cutoff construction and exact restart | One plane. Local difference estimate depends on smooth norms | Integrated, reviewed in edition 18 |
| 14. Normal variations and paths · [L53](../work/L53-04-result.md) | L28–29 | Written | Local pass | Introduction clarified and rechecked | One graph under the temporary bounds, two smooth traces at positive gap. Physical comparison supplied in §15 | Integrated, reviewed in edition 18 |
| 15. Physical cones and strong limits · [L54](../work/L54-04-result.md) | L30–31 | Written | Local pass | Consolidated | Full slopes on physical cones, fixed-plane continuity at strict gap. Equal traces treated in §17 | Integrated, reviewed in edition 18 |
| 16. Smoothing errors and short smooth evolutions · [L55](../work/L55-04-result.md) | L32 and L33 | Written | Local pass | Admissible exponents printed | Physical interior error, smooth launches under the trace bound. Localized in §17 | Integrated, reviewed in edition 18 |
| 17. Uniqueness on physical cones · [L56](../work/L56-04-result.md) | L33 | Written | Local pass and [focused check](../work/L60-03-cones.md) | Trace norm distinguished | Equal initial slopes, strict reference, competitor at order $5/3$. Both increments reviewed | Integrated, reviewed in edition 18 |
| 18. Construction from physical data · [L57](../work/L57-04-result.md) | L34 | Written | Local pass | Consolidated | General data, fixed physical time, uniqueness and (1.5). Data continuity in §19 | Integrated, reviewed in edition 18 |
| 19. Continuity, persistence and restart · [L58](../work/L58-04-result.md) | L35, L36 | Written | Local pass | Consolidated | Fixed limit planes, higher orders at the original threshold, maximal interval and (1.6) | Integrated, reviewed in edition 18 |
| Bibliography · L42, L60 | Seven original editions | Written | [Immersion](../work/L60-05-interim.md) and [six other editions](../work/L60-07-references.md) | Context checked | Statement-level attributions only. Source caveats logged | Integrated, seven entries verified |

### Handoff and final audits

- Phase I fixes this scope. Phases II and III run together through L58. Work from the article, carrying over the mathematical content of the specified source passages. Maintain [provenance](publication-provenance.md), incoming and outgoing dependencies, the register above and a dated audit of the actual integrated version. Open a dedicated active card at each transition.
- Phase IV, [L59](../work/L59-06-result.md) closed the internal mathematical review of edition 17. No unresolved grant was found.
- Phase IV, [L60](../work/L60-10-result.md) closed after the skeptical review, checks of seven original editions, integration and review of the amendments in edition 18.
- Phase V, [L61](../work/L61-03-result.md) verified the final bytes, [specialist guide](../review/2026-12-27-specialist-guide.md) and [local review archive](../review/2026-12-27-specialist-final.zip). The [archive recheck](../work/L61-02b-recheck.md) closes the sole navigation objection. Native layout and external verification remain outstanding. No submission or distribution.

Extend the scope only for correctness, substantive objections or essential exposition. No endpoint calculation is on this dependency path.
