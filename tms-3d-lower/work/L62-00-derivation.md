# L62-00 · From the smooth cost to the physical flow

28 December 2026 · Derivation for the [first reading](../review/2026-12-28-endpoint-01.html), expanded version 958F5E365E06. See also the independent calculations for [§4](L62-01-projections.md), [§6](L62-02-optics.md) and [§8](L62-03-evolution.md). I denotes the 27 December companion, version CBE73A55E8C0.

## The sufficient estimate

Fix a compact family of planes, a smooth exact perturbation, the original slices in the constant chart and the temporary hypotheses (2.4). For a closed interval $K$ of length $h>0$ choose either inward half $S$. The only new bound needed at the top is G-16 (1). It follows from the squared output estimate (3.1) by taking $W=G_j$ with all columns on each half separately. Keeping the high input independent makes the local comparison possible after subtracting a scalar gradient. Independence on the low side would require a different proof.

In I Proposition 13 take $\gamma=2/3$ and allow $1/4$ growth on either side of a center. Even the smaller geometric gap is $1-2/3-1/4=1/12$. Both coefficients and frame have two moduli. The instantaneous spatial one uses the half derivative with constant $B(t)$. Uniformly in spacetime split at inverse distance $a$ using $\|\partial s_l\|_\infty\lesssim E a^{5/6}$ and a tail $O(E a^{-1/6})$. The coordinate derivative of the truncated frame adds one factor of the slope derivative to the full connection estimate. The summand $d_i\Lambda_i$ summed up to $l$ costs at most $CE\Lambda_l$. These bounds use the solved time equation even for the low slope and never the minimal equation for a smoothed graph.

For the adaptive estimate use a fixed dyadic $L$ on $D$ with separate charges $L^2|D|/a$, $a\int_D\Lambda_k^2/L^2$ and $x_D$. Their first product with the second gives the squared deformation. Both are small on each piece obtained by stopping the sum, so I Proposition 26 applies with all source returns. Balance length against $(a/L)x_D$ and clip to $[1,a]$. The endpoints cost $O(1)$ including the last piece. Set $m=1+j$ and $\lambda=\nu^3$. The excess divided by $\nu$ is bounded by $Cm h^{1/3}x_K^{2/3}$, at most $Cm h^{2/9}(h^{1/3}+x_K)$ by weighted arithmetic and geometric means. Hence it suffices to treat $h\ge m^{-9/2}$ at large $j$.

On the grid with $R=m/\nu$ the mass threshold is $m^4/\nu$. Heavy intervals have combined length at most $x_K/m^3$. The adaptive cost on those intervals is $O(\nu x_K)$ in squared units after dividing by $\lambda^2\mathcal E_S(W)^2$. On the others the full high cost per interval is $O(m^4)$ while a wave begun once costs $O(m)$. The lower bands have bounded subdivision count. These are estimates on this smooth graph before any bootstrap improvement.

## Product of currents

The graph stress against $e_0$ has nonnegative density comparable to the square and flux bounded by twice the density, with graph density in the divergence. Its $L^1$ defect includes all curls and the full deformation. On each cube the expanding ball gives a lower bound at every time by initial mass minus the integrated absolute defect. Only the lost mass and the local squared source norms sum directly over all intervals. Shrinking balls and one spatial cutoff yield (5.4). For the nonlocal output integrate the squared input against the absolute kernel after Cauchy–Schwarz. The lattice sum of exterior kernel suprema costs $C_Na^3(aR)^{-N}$, so this procedure is legal even for an infinite lattice.

At $a\in\{2^l:l\in\mathcal B\}$ the error from freezing on one cube costs $m^C R^{1/3}m^4/\nu=o(m^{-1000}/\nu)$. The other squared errors sum over intervals after taking the supremum in the cube, to at most $m^C\sum_l a^{-1/3}c_l(K)^2\lesssim m^C\nu^{-2/3}$ in this band. Losing $m^C\nu^{1/3}$ intervals is affordable. On the rest a witness forces persistent mass $\gtrsim m^{-C}/(a\nu)$.

Orient the relative velocity from the lower to the higher label and differentiate the two densities against a bounded increasing primitive on the product slice. The two divergence terms have opposite spatial signs. On the taper, coefficient variation costs $O(E m^{-250/6})=o(m^{-40})$. First choose the aperture fraction to absorb the two signed velocity errors. Cauchy and Young on their remaining $L^2$ errors cost $m^C(\lambda^{-1}+a^{-1})$, smaller than $R$ up to a polynomial. Faces, time-integrated defects and the taper gradient all cost $m^C R$ times both squared energy bounds. Divide by $R/2$ using persistence at every time, then use the lower floor. Per label pair the high squared mass cost is at most $m^C(1+\nu a^{-1/3}c_l^2)\mathcal E_S(W)^2$. This costs only $m^C\nu^{1/3}$ after summation and short observation. Signs are defined by the future velocity, so antipodes of opposite signs can survive.

## Recombination and identification

The common launch in §6 gives bounded multiplicity of principal waves per cube. Their total normalized cost is $O(mh/R)$. In short units $m^4$, only comparison error and forcing require the count $h/R$. The squared error rate $m^{-5}+m^C\nu^{-1/3}$ suffices. Localize the integrated sources of common fields and sum first by Minkowski and bounded overlap. This leaves $O(\nu h+m^C\nu^{1/3})$, which fits $O(\nu h^{1/3})$. Adding the heavy cost gives (3.1), and (4.11) transfers it to the graph. At $\lambda h\le1$ use $\lambda^2 hD_j^2=(\lambda h)^{2/3}h^{1/3}c_j^2$, including the ball. Thus
$$
 x_K\le C e_{\rm in}^2(h^{1/3}+x_K).
$$
Choose smallness after fixing the constants. This works on either moving prefix and gives the short-interval tail of each block as well as the sum.

Section 8 compares constructed solutions. For a local competitor, differentiating $\pi=-v/\sqrt Q$ by the divergence equation recovers Lipschitz time control in local $L^2$. Interpolation gives continuity up to included faces. The momentum inverse then gives an $L^2$ derivative by Taylor expansion. On a ball with scaled extension $O(R^{1/6})$ compare neighboring launches at the second parameter and observe at a fixed target. The output radius shrinks by exactly the remaining elapsed time. The derivative of the resulting target map vanishes since the time rows agree at the original launch. No uniform tangent remainder as the launch varies is needed. Linear functionals identify the map up to both ends, and iteration within a spatial buffer identifies the cone.

For global synthesis the map from rescaled slope to the lattice list is linear, including the centered primitives by line integration. Bounded overlap at orders zero and two and interpolation give (10.1). The kernel at $b=5/3,2/3,1/2$ has summable tails in both directions since $0<b<2$. At the derivative order the additional $R^{-1}$ and at observation the factor $|K|^{-1/6}$ give the same $R^{-1/6}$ as at the energy order. The plane maps shift indices a bounded distance. Tails follow from convergence of the data list at fixed $R$, and finite blocks converge by physical comparison. This avoids comparing at different normalized times of different planes.

## Bibliographic boundary

The [Ai–Ifrim–Tataru original](https://arxiv.org/pdf/2110.15296v2), Theorem 1.3 and (1.20), gives the graph threshold $s_c+1/4$ in dimension three. [Moschidis–Rodnianski](https://arxiv.org/pdf/2504.01244v1), Theorems 3.2 and 3.3 and §4, state small torus existence with a strict inequality and separate uniqueness hypotheses. The [KRS paper](https://arxiv.org/pdf/1204.1767v3), §11, Remark 11.1, motivates testing waves together. Neither vacuum identities nor a gauge transfer are used. I is the sole technical manuscript dependency besides standard analysis. No priority or sharpness claim is needed.

## Raw input and target versions

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [work/M0.G-05-optics.md](M0.G-05-optics.md) | §§1–5, directional decomposition and counting | 2BF796B1A8E4 |
| [work/M0.G-05e-flow.md](M0.G-05e-flow.md) | uniform time and same-plane comparison | 6709BC595371 |
| [work/M0.G-09-planes.md](M0.G-09-planes.md) | two affine backgrounds | 74EAC976CDEC |
| [work/M0.G-09b-local.md](M0.G-09b-local.md) | localized comparison | 4B2495166EE8 |
| [work/M0.G-09c-rough.md](M0.G-09c-rough.md) | identification on compact cones | D1068204601F |
| [work/M0.G-13b-assembly.md](M0.G-13b-assembly.md) | lattice estimates and overlaps | C540E90A9328 |
| [work/M0.G-13d-continuity.md](M0.G-13d-continuity.md) | changing data | C5A81BD70DEB |
| [work/M0.G-13e-physical.md](M0.G-13e-physical.md) | §1 and implication chain | BB3690BC4552 |
| [work/M0.G-15-result.md](M0.G-15-result.md) | (1)–(4), distinguish the model observation | 3571784925F4 |
| [work/M0.G-16-audit.md](M0.G-16-audit.md) | (1), technical questions | 66B4CD70D3DC |
| [I, geometry](../publication/sections/geometry.tex) | §2, (2.7), (2.12)–(2.13) | 13622645D624 |
| [I, propagation](../publication/sections/propagation.tex) | §6, Proposition 13 and Lemmas 14–16 | 45392886B548 |
| [I, transfer](../publication/sections/transfer.tex) | §11, Proposition 26 | 81FD964BEF0F |
| [I, smooth](../publication/sections/smooth.tex) | §13, Proposition 33 and Lemma 35 | 98B7E6FD008C |
| [I, comparison](../publication/sections/comparison.tex) | §14, Jacobi and comparison | 19407752ACB0 |
| [I, completion](../publication/sections/completion.tex) | §15.1, two local facts | 61C5D5860187 |
| [I, cones](../publication/sections/cones.tex) | local extensions, competitor comparison | 853F372CE3E7 |
| [I, assembly](../publication/sections/assembly.tex) | patches, synthesis bounds | 93D1647589AA |
| [I, flow](../publication/sections/flow.tex) | time topology, chart changes | A80940747C9A |
| [introduction](../review/2026-12-28-endpoint-01-submitted/sections/introduction.tex) | first reading, §1 | 59F618C7924E |
| [inputs](../review/2026-12-28-endpoint-01-submitted/sections/inputs.tex) | first reading, §2 | 0CCCDFEEE2F2 |
| [grid](../review/2026-12-28-endpoint-01-submitted/sections/grid.tex) | first reading, §3 | 0B536DF14BE8 |
| [currents](../review/2026-12-28-endpoint-01-submitted/sections/currents.tex) | first reading, §5 | AF6957AACB21 |
| [observation](../review/2026-12-28-endpoint-01-submitted/sections/observation.tex) | first reading, §7 | 1032D1E4A57D |
| [uniqueness](../review/2026-12-28-endpoint-01-submitted/sections/uniqueness.tex) | first reading, §9 | FA21E9741C0A |
| [assembly](../review/2026-12-28-endpoint-01-submitted/sections/assembly.tex) | first reading, §10 | F497B2F21280 |
