# L62-10 · Disposition and derivation of the amendments

28 December 2026 · [First reading](../review/2026-12-28-endpoint-01.html), [amended proof](../review/2026-12-28-endpoint-02.html), [edited article](../review/2026-12-28-endpoint-03.html)

All first-round reports concern expanded version 958F5E365E06. Resolve their original endpoint links against the [submitted tree](../review/2026-12-28-endpoint-01-submitted/main.tex). I is the unchanged edition 18.

## Mathematical qualifications

**Domain of the observations.** Accept the literal objection of [04](L62-04-projection-review.md), [08](L62-08-reader.md) and [09](L62-09-editorial.md). For a flat graph, $a=4$ and $K=[0,1/8]\cup[1/2,5/8]$, the positive temporal kernel at $t=0.124$ stays inside the gap since $1/(32a)<t'-t<1/(16a)$. The denominator after (2.5) is zero and $a|K|=1$. This is a failure of that definition for disconnected sets. It does not challenge the Cauchy statement. Specify closed **subinterval** in §§2, 3 and Proposition 8. On each inward half there is at least $h/2\ge1/(2a)$ available and the whole projected kernel lies within $1/(8a)$ in the required direction. Its mass is bounded below by the change of variables in I §6. The supremum in §8 is over such intervals, taken separately for every block. Intervals crossing the launch face are split there. The two costs add with at most the concave-power factor $2^{2/3}$. This convention is also used in §10.

**Uniform angular seminorms.** Accept [04](L62-04-projection-review.md), [05](L62-05-wave-review.md) and [08](L62-08-reader.md). Overlap alone permits arbitrarily oscillatory partitions, even between two overlapping bumps. Set $\rho_c=\delta_{\rm cap}\alpha$ and take a maximal $\rho_c/3$-separated set on the frame sphere. A fixed smooth bump of squared chord distance divided by $\rho_c^2$, positive through radius $1/2$ and zero by one, gives a sum bounded below uniformly. Packing gives bounded multiplicity on every fixed enlargement and each derivative of order $k$ costs $O_k(\rho_c^{-k})$ even after normalizing. On angular boxes of width $\alpha$ a derivative in scaled transverse frequency has a factor $\alpha$ and a longitudinal derivative of the direction vanishes on the central ray. By homogeneity the direction divided by $\alpha$ after subtracting its center therefore has bounded derivatives on the rescaled box. The constants for the kernel bounds can depend on the fixed aperture fraction. The leading velocity error in (5.7) instead uses the unscaled pointwise bound and Plancherel before the errors are added.

**Domain of the generator approximation.** Accept [05](L62-05-wave-review.md). On a flat graph $V=(1,\epsilon\xi/|\xi|)$, so the antipode of a fixed cap has spatial discrepancy two. In (6.11) restrict to $B_{30}$, the supporting annulus and the enlarged frozen cap of radius $20\alpha$. On the launch support the radius is at most $10\alpha$. Localize after taking the wave derivatives. Each scaled spatial cutoff derivative costs a factor $(MR)^{-1}$, each scaled frequency cutoff derivative at worst $M/(\lambda\alpha)$. Both are small. The product rule preserves the $O(\alpha)$ bound through nine derivatives of the localized difference, as needed for (6.14). In the absence of witnesses the full signs use the separate componentwise bound (6.12) and no fixed direction. Cite I (2.7) where the solved matrix first enters.

**Exhaustion.** Use cutoff limits explicitly before differentiating the input in §4. A derivative of an exhausting cutoff contributes an inverse radius times a kernel of finite mass applied to an energy-bounded field. Take the limits in the divergence and antisymmetric combinations, so this argument does not require each coordinate derivative of $U$ globally in $L^2$.

**Comparison and construction.** [07](L62-07-evolution-review.md) requires no mathematical change. In particular keep both branches for plane separation, the strong convergence of data in the uniform-tail argument and the fixed radius for a converging family. The endpoint paper uses only estimates on the temporary smooth bootstrap or separate classical facts from I. The positive-gap existence theorem of I is never invoked at equality.

## Editorial dispositions

- [06](L62-06-current-review.md) and [09](L62-09-editorial.md) distinguish the full logarithmic price in the available upper bounds from an impossibility claim. The abstract and §1 now say that summing those bounds loses a logarithm. Separated directions are measured by a sum of squares. Section 1 specifies a threshold integrated over the interval and one launch on each surviving longer interval.
- As in [09](L62-09-editorial.md), give the exact data topology, explain compact spatial cutoffs and point to §§9 and 10 for harmonicity at low regularity and the stronger block estimate. The local $L^\infty$ bound on $P$ and $\partial P\in L^2_{\rm loc}$ in §9 justify the product and chain rules. Indicate the smooth-limit uniqueness convention and the small torus and geometric uniqueness hypotheses of the respective comparison papers. Identify edition 18 of I.
- Use $x_{\rm cut}$ for the grid threshold, $\vartheta_*$ for the direction in the product current, $\delta_{\rm cap}$ for the small aperture fraction and $\mathcal P_y$ for the chord projection. Define $D_x$ and the left quantization formula. Mark the lifted $M$ as local to the chord calculation and change the dummy variable in §5.4. Give all subsection headings explicit labels.
- During renaming, an intermediate expansion 3494AE55601F still had four old threshold symbols next to a factor of three or $M$ in §6. These were flagged independently and corrected before saving edition 02. Only the ball mass in §8 retains $X_0(q,K)$. The checker tests this distinction.

Edition 02, C76A750B68A0, includes the quantitative amendments above. Edition 03, A36768CF0620, adjusts the abstract, §1, the explicit quantization convention and lifted frame qualifier in §4, and the integration variable in §5. No numbered formula or subsequent proof changes between 02 and 03. Check against the following versions.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [02 main](../review/2026-12-28-endpoint-02-audit/main.tex) | amended mathematical text | 3013D3AFBDC8 |
| [02 references](../review/2026-12-28-endpoint-02-audit/references.tex) | amended mathematical text | 27645618B067 |
| [02 introduction](../review/2026-12-28-endpoint-02-audit/sections/introduction.tex) | amended mathematical text | 09046252667F |
| [02 inputs](../review/2026-12-28-endpoint-02-audit/sections/inputs.tex) | amended mathematical text | 30C246FC7B66 |
| [02 grid](../review/2026-12-28-endpoint-02-audit/sections/grid.tex) | amended mathematical text | C396C1FA378C |
| [02 projections](../review/2026-12-28-endpoint-02-audit/sections/projections.tex) | amended mathematical text | 0E067FB8DC91 |
| [02 currents](../review/2026-12-28-endpoint-02-audit/sections/currents.tex) | amended mathematical text | 5A66941E3FB8 |
| [02 optics](../review/2026-12-28-endpoint-02-audit/sections/optics.tex) | amended mathematical text | 34679B5201A1 |
| [02 observation](../review/2026-12-28-endpoint-02-audit/sections/observation.tex) | amended mathematical text | 7CD10BD683FD |
| [02 evolution](../review/2026-12-28-endpoint-02-audit/sections/evolution.tex) | amended mathematical text | 3634DE7B6657 |
| [02 uniqueness](../review/2026-12-28-endpoint-02-audit/sections/uniqueness.tex) | amended mathematical text | FA21E9741C0A |
| [02 assembly](../review/2026-12-28-endpoint-02-audit/sections/assembly.tex) | amended mathematical text | F497B2F21280 |
| [03 main](../review/2026-12-28-endpoint-03-final/main.tex) | edited reader text | 41EF62AA0385 |
| [03 introduction](../review/2026-12-28-endpoint-03-final/sections/introduction.tex) | edited reader text | 5DAF4FAB1E7E |
| [03 projections](../review/2026-12-28-endpoint-03-final/sections/projections.tex) | edited reader text | 3BA3D75C42D7 |
| [03 currents](../review/2026-12-28-endpoint-03-final/sections/currents.tex) | edited reader text | 717619C4BC43 |
| [projection-review](L62-04-projection-review.md) | reader objections | AD97872E170B |
| [wave-review](L62-05-wave-review.md) | reader objections | 32334AA4FD19 |
| [current-review](L62-06-current-review.md) | reader objections | 1606507BCBF2 |
| [evolution-review](L62-07-evolution-review.md) | reader objections | 335BBF5EDEAF |
| [reader](L62-08-reader.md) | reader objections | A4F374966ECF |
| [editorial](L62-09-editorial.md) | reader objections | AF8F615EA894 |
