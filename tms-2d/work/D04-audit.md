# D04 · Derivation and independent review

22 December 2026 · [Original question](D04.md) · [D04 review copy](../review/D04.pdf) · [Complete working notes](../review/D01-D04.pdf)

## Scope

[D04c §1](D04-data.md) is the conditional general-data statement for the
two-dimensional scalar timelike minimal graph equation. Given the short
interval estimates D01a–b, the propagation and smooth construction in D02
and the small flow in D03, the argument gives the following conclusions.

- Data in $H^s\times H^{s-1}$ for $7/3\le s\le19/8$ with positive timelike
margin admit a solution with continuous ordinary traces in the same spaces.
- For physical slope $P=(\phi_1,\partial_x\phi_0)$ with
$\|P\|_\infty\le A$, $\|P\|_{\dot H^{4/3}}\le M$ and $Q(P)\ge q_*>0$,
the interval is $[-R,R]$, $R=c(A,q_*)(1+M)^{-3}$. The propagated margin
is at least $q_*/2$. A higher norm and the $L^2$ norm of the initial height
are unnecessary in this choice of time.
- The flow is continuous in the top topology and satisfies D04c (3)
for arbitrary pairs with these bounds. At fixed $R$ this implies
Lipschitz dependence at half a derivative.
- The uniqueness class consists of timelike distributional solutions with
continuous local $H^{7/3}\times H^{4/3}$ traces. Speed one holds in
physical coordinates in this class, for either direction of time.

The proof remains subject to human verification. The three-dimensional
manuscript is outside this implication. There is no claim of sharpness of
the Sobolev threshold or of the lower bound for the lifespan.

## Checks of the logical order

| Step | Inputs | Decisive point |
|---|---|---|
| [D04a (3)–(4)](D04-chart.md) | Smooth graph equation | The current is future causal in both metrics. The moving side has density $\sqrt Q(J^0+\iota\omega_iJ^i)$ in Euclidean coordinates. Only exact equality from this smooth argument is reused. |
| D04a (5)–(7) | D02 (1), D03c §§1–3 | Transform the flux density by $C/\det C$. The shifted ordinary velocity maps continuously at negative half order. Only one plane enters a given stability estimate. |
| [D04b (1)–(5)](D04-cone.md) | D04a, coefficient multipliers of D03b §7, local chain rule in D04b §4 | A compactly supported convolution avoids the exterior defect. Keep the difference unchanged on the cone and cut it off inside the plateau. Compare all restarts on the same terminal slice. |
| D04b (6)–(9) and D04a (2) | Local flux equation, earlier comparison | Use the inverse time flux, fractional differences and the common modulus of both slopes. The radius of the comparison cone may depend on the target inside the open ball. |
| [D04c (4)–(8)](D04-data.md) | Physical comparison and small flow, D04b (7)–(8) | Sum local fractional integrals before majorizing by the global homogeneous norm. Reconstruct slope increments, freeze the planes at the limit data and use uniform tails. |
| [D04d (1)–(4)](D04-pairs.md) | D04a (2), (7) and mixed norms, D04c §§2–4 | Compare nearby planes in a single chart. On separated cells the data norm controls the separation through a tested slope average. Negative order localization uses duality. |

There is no need to know a rough domain of dependence to construct the
modified smooth inputs in D04b §3. At that stage the comparison is between
two exact smooth solutions. Only after passing to the limit is the full
rough comparison used to glue the physical charts.

## Failure tests retained

- The slopes $(2,2,0)$ and $(2,-2,0)$ both have $Q=1$, with $Q=-3$ at
their midpoint. D04a subtracts the rational inverse metrics directly.
The distant-plane argument in D04d also avoids this interpolation.
- A cutoff of an exact local solution creates a defect $U$ outside the
plateau. Generally $M_\epsilon U\to U$ there. The exact cancellation
$\eta M_\epsilon U=0$ in D04b (3) is local.
- Spatial agreement after smoothing loses a radius $\epsilon$. Taking
limits inside every strictly smaller ball restores the full speed in
D04b §5. A null plane wave defeats every smaller speed in this local class.
- The slow velocity in D04c §2 tests the scale-zero derivative in the
square sum. The concentrating velocity in D04d §1 precludes replacing
the averaged slope comparison by a bounded point evaluation at weak order.

## Review record

Independent AI derivations addressed the physical side flux, localization
by terminal comparisons and summation across planes. Three fresh AI
referees then reviewed the written implications separately.

- The comparison referee checked D04a–b, both orientations, the inverse
time flux, cutoff placement, smallness of modified states and compact
cone induction. We specified the global $H^{1+\gamma}$ representative
in D04b (8) to exclude the polynomial ambiguity of a homogeneous seminorm.
- The data referee checked D04b (7)–(8) and D04c apart from the estimate
for differences. We clarified the separate formula references in D04c
§§4–5 and included the slow velocity test.
- The pairs referee checked D04c (3), the mixed norms in D04a and the
entire argument in D04d. We added the concentration test and made
explicit that the comparison uses the lowest slope order alone.

No referee reported a blocking gap in the assigned implications under the
specified inputs. The [next review](D05.md) starts at the earlier fixed-time
operator estimate in D01a (9). Reproducing that estimate is a higher
priority than extending the range of the proposed theorem.

The [local tests](../tools/check.py) check finite identities and powers.
The bookmarked PDFs were printed from local readers with the network
blocked. Native compilation of the generated LaTeX sources is untested.
