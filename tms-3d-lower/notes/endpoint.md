# Endpoint manuscript · scope, proofs and versions

28 December 2026 · [Master](../endpoint/main.tex) · [Current reader](../review/2026-12-28-endpoint-03.html) · [Verdict](../work/L62-12-result.md) · [Next card](../work/L63.md)

## Scope

Theorem 1 is direct local well-posedness for the scalar height in $H^{8/3}\times H^{5/3}$ on $\mathbb R^3$ with no additional weight, for arbitrary finite initial slope bound and positive timelike margin. The time and two-face comparison constants use only those bounds. Include the precise solution spaces, local distributional uniqueness class, full strong data topology and the physical block estimate. Keep the physical slices. Do not add sharpness, a critical scaling claim, continuation, higher stability, additional scalar operator theorems or a change of gauge.

The companion route avoids duplicating the common frame, energy, ray and comparison proofs of [I](../publication/main.tex), 27 December 2026, CBE73A55E8C0. It depends on that specific paper. The strict Cauchy theorem and its positive Sobolev gap are never used at equality. The article and I travel together. See [the companion locators](../work/L62-09-editorial.md), including the three contextual references, and the [strict register](publication.md). There is no dependence on the other research notes in the reader text.

## Section register

All ten sections have been drafted and integrated. Numbers in the audit column link to independent reports on the integrated text. The [amendment record](../work/L62-10-repairs.md) connects them to the current version. Editorial status concerns the source. All native page checks are pending. Hashes are raw SHA-256 prefixes of edition 03.

| Article and version | Reviewed source and provenance | Draft | Mathematical review | Editorial | Dependencies or objections | Integrated |
|---|---|---|---|---|---|---|
| [1 · Theorem 1](../endpoint/sections/introduction.tex) 5DAF4FAB1E7E | [Physical implication](../work/M0.G-13e-physical.md) and originals in [09](../work/L62-09-editorial.md) | Complete | [07](../work/L62-07-evolution-review.md), [08](../work/L62-08-reader.md) | Revised | Printed data topology, see §9 for harmonicity | Yes |
| [2 · Proposition 2](../endpoint/sections/inputs.tex) 30C246FC7B66 | I §§2, 4–6, [00](../work/L62-00-derivation.md) | Complete | [04](../work/L62-04-projection-review.md), [08](../work/L62-08-reader.md) | Revised | Closed intervals and both half kernels | Yes |
| [3 · Proposition 3](../endpoint/sections/grid.tex) C396C1FA378C | I §11, [G-05](../work/M0.G-05-optics.md), [00](../work/L62-00-derivation.md) | Complete | [06](../work/L62-06-current-review.md), [08](../work/L62-08-reader.md) | Revised | Proof deferred to §7, bounded and small regimes in §3 | Yes |
| [4 · Lemmas 4–5](../endpoint/sections/projections.tex) 3BA3D75C42D7 | I §§2–6, 11, [01](../work/L62-01-projections.md) | Complete | [04](../work/L62-04-projection-review.md), [08](../work/L62-08-reader.md), [11](../work/L62-11-amendment-review.md) | Revised | Exhaustion, cap seminorms, left quantization | Yes |
| [5 · Proposition 6](../endpoint/sections/currents.tex) 717619C4BC43 | [G-05 §§2–3](../work/M0.G-05-optics.md), [00](../work/L62-00-derivation.md) | Complete | [06](../work/L62-06-current-review.md), [08](../work/L62-08-reader.md) | Revised | Pointwise floor before product, paired face signs | Yes |
| [6 · Proposition 7](../endpoint/sections/optics.tex) 34679B5201A1 | I §§7–9, [02](../work/L62-02-optics.md) | Complete | [05](../work/L62-05-wave-review.md), [08](../work/L62-08-reader.md), [11](../work/L62-11-amendment-review.md) | Revised | Local cap norm in (6.11), global one in (6.14) | Yes |
| [7 · Propositions 3, 8](../endpoint/sections/observation.tex) 7CD10BD683FD | [G-05](../work/M0.G-05-optics.md), [00](../work/L62-00-derivation.md) | Complete | [05](../work/L62-05-wave-review.md), [06](../work/L62-06-current-review.md), [08](../work/L62-08-reader.md), [11](../work/L62-11-amendment-review.md) | Revised | No interval multiplier on common sources | Yes |
| [8 · Proposition 9](../endpoint/sections/evolution.tex) 3634DE7B6657 | I §§13–15, [03](../work/L62-03-evolution.md) | Complete | [07](../work/L62-07-evolution-review.md), [08](../work/L62-08-reader.md) | Reviewed | Smallness before smooth restart, two launch faces | Yes |
| [9 · Lemma 10](../endpoint/sections/uniqueness.tex) FA21E9741C0A | [G-09c](../work/M0.G-09c-rough.md), [00](../work/L62-00-derivation.md) | Complete | [07](../work/L62-07-evolution-review.md), [08](../work/L62-08-reader.md) | Reviewed | Local competitors need no spacetime hypothesis | Yes |
| [10 · Theorem 1 concluded](../endpoint/sections/assembly.tex) F497B2F21280 | [G-13b](../work/M0.G-13b-assembly.md), [G-13d](../work/M0.G-13d-continuity.md), [00](../work/L62-00-derivation.md) | Complete | [07](../work/L62-07-evolution-review.md), [08](../work/L62-08-reader.md) | Reviewed | Fixed family radius and top tails on converging lists | Yes |

## Chain of implications

- Fix the plane family, profiles and both temporal orientations. On a given smooth graph assume (2.4). Proposition 2 gives frequency propagation, the frame and the inward averaged column on each half. The adaptive estimate (3.2) uses I Proposition 26 on short pieces. This handles heavy, short and low regimes.
- At high frequency Lemma 4 gives global projected one-forms and the integrated return. Lemma 5 recovers the lower **actual** slope with its signs. Proposition 6 discards exceptional intervals and bounds separated observations via persistent energy and a product current. Proposition 7 treats the other directions with a common launch, keeping the displaced-pole sublevel proof separate from the fixed-time operator estimate. Allowing a principal budget as large as $(1+j)^{14}$ rules out a direct appeal to I §10.
- Proposition 3 follows in §7 by applying the short estimate to localized residuals. Lemma 5 on the upper column now gives [G-16 (1)](../work/M0.G-16-audit.md). The factor $\lambda\nu D_j^2=c_j^2$ permits absorption after summing, yielding Proposition 8. The endpoint proof uses only this sufficient route. A summed absorption bound would also need a separate tail argument.
- Proposition 9 uses both smooth estimates on moving prefixes before continuation. Integer restart, forced comparison, convergence of envelopes and a second comparison on balls precede any comparison to arbitrary rough solutions. Lemma 10 identifies the latter by differentiating the map to one target. Construction on a lattice, the three scaling checks in (10.3) and comparison in physical space yield Theorem 1.

## Version ledger

| Text | Expanded prefix | Review boundary |
|---|---|---|
| [Submitted](../review/2026-12-28-endpoint-01-submitted/main.tex) | 958F5E365E06 | Derivations 00–03, reports 04–09. In these reports initial direct endpoint links refer to this snapshot. |
| [Amended](../review/2026-12-28-endpoint-02-audit/main.tex) | C76A750B68A0 | [Amendments](../work/L62-10-repairs.md), [operator check](../work/L62-11-amendment-review.md), [joint audit](../work/L62-11b-joint.md). |
| [Reader version](../review/2026-12-28-endpoint-03-final/main.tex) | A36768CF0620 | [Specialist reading](../work/L62-11c-specialist.md) and [package review](../work/L62-11d-package.md). The [master](../endpoint/main.tex) is 41EF62AA0385 and [references](../endpoint/references.tex) are 27645618B067. |
| [I](../review/2026-12-27-publication-18-final/main.tex) | CBE73A55E8C0 | [Previous audits](publication-provenance.md). Frozen. |

The complete [reader guide](../review/2026-12-28-endpoint-specialist-guide.md) and [paired draft](../review/2026-12-28-endpoint-specialist.zip) omit all internal review records. The [build instructions](../endpoint/README.md) list the remaining native checks. All specialist readings in this ledger are internal.
