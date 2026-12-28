# Research state · 22 December 2026

**Current focus is review of the endpoint proof.** Read [the review guide](tex/REVIEW.md), [the 58-page draft](tex/endpoint-review.pdf) and [M1-01, the dependency audit](work/M1-01.md). The [review package](endpoint-review.zip) includes the editable sources. Theorem 1.1 on pages 2–3 is the proposed $H^{11/4}\times H^{7/4}$ result. Three fresh AI referee passes found no blocking gap in the assembled argument. Expert verification by the user and colleagues is pending. The PDF comes from the offline HTML rendering. Native TeX compilation remains unchecked.

[M1-02, strategy and regularity](work/M1-02.md) records the KRS scalar comparison, the precise AIT vector field identity and the fixed-slice obstruction to an $H^1_x$ connection below height order $11/4$. The manuscript now uses $e_a$ for the orthonormal frame, $(A_\mu)_{ab}$ for its connection, $\varepsilon$ for the small slope norm, $\mathcal I_\sigma(I)$ for the integrated squared control norm, and $\widetilde u$ for the corrected phase. Section 5.3 and the lower-order diagnostics have a self-check only. The latter do not enter the proof.

The first formula selected for independent reproduction is [§3, (3.21)](tex/endpoint.html#opt:flatkernel), $\|\mathcal K[G(\cdot/\lambda)]-G(D_x/\lambda)\|_{2\to2}\lesssim_G\varepsilon+\delta$ at an arbitrary trace time. Check the separated pair estimate (3.23) and the independent chord parameter in (3.25)–(3.26) without assuming $\lambda\|h\|_\infty\ll1$. Next review (6.4), (7.1) and (8.5), or the earliest specific objection from the human readers. The manuscript is the object being tested, not an additional theorem available to prove itself.

**[A19 · third variation of the physical slope](work/A19.md) is paused.** [A18 (1)–(2)](work/A18-01.md) gives $\Phi(D)=d\phi[D]$ in $C^1(\mathcal U,X_{3/4})\cap C^2(\mathcal U,X_{-1/4})$ under A13–A17. The first deferred test is $\|dW\|_{X_{-5/4}}\lesssim_{A,q_*}\prod_{i=1}^3\|H_i\|_{\mathcal H^{7/4}}$ for the zero-data third variation on smooth graphs. Keep all three permutations of the mixed flux. A14–A19 are outside the endpoint manuscript.

## Bounded-data conclusion from the audited estimates

Let $s=7/4$, $\mathcal H^l=H^{l+1}\times H^l$ on $\mathbb R^3$, $D=(\phi_0,\phi_1)$, $q[D]=(\phi_1,\partial_x\phi_0)$ and $Q(q)=1+m^{-1}(q,q)$. For $\|D\|_{\mathcal H^s}\le A$, $Q(q[D])\ge q_*>0$, the [bounded-data calculation](work/A13-01.md) gives a common $I=[-R,R]$, $R=R(A,q_*)>0$, and $Q(d\phi)\ge q_*/2$. Its inputs are [A10 (1)–(4)](work/A10-01.md), including the [individual block bounds](work/A10-01-background.md), [A11 (1)–(4)](work/A11-01.md) and [A12 (1)–(3)](work/A12-01.md), with their earlier dependencies. [The radius](work/A13-01-charts.md) can use just $P\ge\|q[D]\|_\infty$, $M\ge\|q[D]\|_{\dot H^s}$ and $q_*$, with $R\ge c(P,q_*)(1+M)^{-4}$.

The result includes uniqueness among pointwise timelike distributional solutions in $C_I H^{11/4}\cap C_I^1 H^{7/4}$, continuous dependence, strong convergence of arbitrary smooth Sobolev approximations and persistence at every real $l\ge s$. For $q=d\phi$, $\|U\|_{X_a}^2=\sum_{k\ge0}2^{2ak}\sup_{t\in I}\|P_k U(t)\|_2^2$ and finite right sides,
$$
 \begin{aligned}
 \|q\|_{X_l}+\|(\partial q,\Theta,\mathbf\Gamma,k)\|_{X_{l-1}}
     &\lesssim_{l,A,q_*}\|q[D]\|_{H^l},\\
 \sum_{j\ge0}2^{11j/18}\|P_j q\|_{L^2_I L^\infty_x}
 +\sum_{j\ge0}\|P_j\Theta\|_{L^3_I L^6_x}
     &\lesssim_{A,q_*}\|q[D]\|_{H^s}.
 \end{aligned}
$$
For $t_0,t\in I$, $H=|t-t_0|<\rho$, the [physical comparison](work/A13-01-stability.md) gives
$\|\Delta q(t)\|_{L^2(B_{\rho-H})}\lesssim_{P,q_*}\|\Delta q(t_0)\|_{L^2(B_\rho)}$
on every Euclidean ball. Local uniqueness holds on shrinking cones also against the trace class of A11 (2). [Weaker norms admit uniform moduli](work/A13-01-moduli.md). [Tilted waves](work/A13-01-tests.md) exclude uniform continuity at the top orders. [Restart](work/A13-01-flow.md) gives a continuous maximal flow and a continuation criterion.

**Physical data cutoffs.** For $q^{(j)}$ the slope of the exact solution with initial data $S_jD$, [A14 (1)–(3)](work/A14-01.md), [A15 (1), (5)](work/A15-01.md) and [A16 (4)](work/A16-01.md) give, for $J_0(A,q_*)\le J<n\le\infty$ and $D\in\mathcal H^{\max(a,s)}$,
$$
 \begin{aligned}
 \|q^{(i)}-q^{(i-1)}\|_{C_I\dot H^{-1}}&\simeq_{A,q_*}2^{-i}\|P_iq[D]\|_2,
   && i>J_0 \text{ finite},\\
 \|q^{(n)}-q^{(J)}\|_{X_a}&\simeq_{a,A,q_*}\|(S_n-S_J)q[D]\|_{H^a},
   && a\ge-7/4,\quad S_\infty=1 .
 \end{aligned}
$$
For $a\ge-3/4$ and $J\ge J_1(A,q_*)\ge J_0$ the latter norm is also comparable to $\|\Theta_{\rm sp}^{(n)}-\Theta_{\rm sp}^{(J)}\|_{X_{a-1}}$. [The observation estimate](work/A15-01-fields.md) uses spatial entries of the graph second form over time. Either one-sided interval of length $2^{-J}$ from zero suffices. [Shorter windows of length $o(2^{-J})$ containing zero](work/A14-01-tests.md) fail uniformly at the A14 orders on nontrivial families.

**Arbitrary pairs.** For any two data in the original family and $t_0\in I$, [A16 (2)–(3)](work/A16-01.md) gives
$$
 \begin{aligned}
 \|\Delta q\|_{X_a}&\simeq_{a,A,q_*}\|\Delta q(t_0)\|_{H^a},
       && -7/4\le a\le3/4,\\
 \|\Delta(\partial q,\Theta,\mathbf\Gamma,k)\|_{X_{a-1}}
    &\lesssim_{a,A,q_*}\|\Delta q(t_0)\|_{H^a},
       && -3/4\le a\le3/4 .
 \end{aligned}
$$
[Exact smooth examples](work/A16-01-tests.md) force both ends of these ranges on nontrivial families. The [homogeneous comparison](work/A15-01-pairs.md) in $C_I\dot H^{-1}$ holds whenever the slope difference at $t_0$ has finite homogeneous negative norm.

**Linear estimates.** On the smooth physical graphs of [A15 (L1)](work/A15-01-linear.md), [A16 (1)](work/A16-01.md) controls $dz$ in $X_a$ from $H^a$ at any slice for $-7/4\le a\le3/4$, where $\mathcal L^\phi z=0$. The normal variation $w=Q^{-1/2}z$ satisfies $\sum_k\|P_k w\|_{L^3_I L^{10}_x}\lesssim_{A,q_*}\|dw(t_0)\|_2$. [The correction using the unit normal](work/A16-01-normal.md) and [the estimate of its error](work/A16-01-energy.md) give the endpoint for arbitrary pairs by subdividing smooth data segments. [A17 (R1)–(R4)](work/A17-01-rough.md) extends vertical gradient propagation to the rough graphs by approximation. Distributional uniqueness holds with $dz\in L^1_I H^{-1}$ and given height and momentum traces.

**Differentiability.** On the open $\mathcal H^s$ neighborhood $\mathcal U$ in [A17 (1)](work/A17-01.md) with the original $I$, let $\mathcal T_D E=dZ_D[E]$ be the homogeneous vertical wave gradient from data $E$ at zero. Put $r=3/4$, $A^{ab}=Q^{-1/2}\mathbf g^{ab}$. Then for $H,E\in\mathcal H^s$
$$
 \begin{aligned}
 D\Phi(D)E&=\mathcal T_D E,\qquad
 \|\mathcal T_D E\|_{X_r}\lesssim \|q[E]\|_{H^r},\\
 D^2\Phi(D)[H,E]&=dY,\qquad
 \|dY\|_{X_{-1/4}}\lesssim\|q[H]\|_{H^r}\|q[E]\|_{H^r},\\
 \partial_a(A^{ab}\partial_bY)&=-\partial_a\big(D_q A^{ab}(q)[\mathcal T_D H]\,(\mathcal T_D E)_b\big),\qquad (Y,\partial_tY)(0)=(0,0).
 \end{aligned}
$$
[The first output tail](work/A17-01-tail.md) and [momentum comparison](work/A17-01-comparison.md) give [the first differential and the weaker second estimate](work/A17-01-flow.md). [A18 (1)–(2)](work/A18-01.md) gives the displayed sharp second order and continuity on the two $\mathcal H^s$ direction balls. For $-1/4\le a<3/4$ the first differential in $X_a$ is Hölder with exponent $3/4-a$ in the $H^{3/4}$ initial slope distance. [Tilt tests](work/A18-01-tests.md) force these powers and rule out uniform continuity at the sharp orders over full nontrivial data balls. [A17 tests](work/A17-01-tests.md) exclude Fréchet differentiability of the slope into $X_s$ at any point of $\mathcal U$.

**Audit path.** [A0-01](work/A0-01.md) and [A1-01](work/A1-01.md) verify the scalar comparison [L1-01 (6)](work/L1-01.md) with a smooth annular input cutoff. [A2-01](work/A2-01.md) and [A3-01](work/A3-01.md) cover [the frame, source and transfer (F1)–(F12)](work/L1-01-frame.md). [A4-01](work/A4-01.md) gives (7)–(10) with energy on closed subintervals. [A5-01](work/A5-01.md) verifies (11)–(14) and (1) on smooth Sobolev graphs. [A6-01](work/A6-01.md) verifies [L2-01 (3)–(6)](work/L2-01.md) and recovery of the exact solution. [A7-01](work/A7-01.md) verifies (8)–(12) and the smooth Sobolev interval and bounds in (1). [A8-01](work/A8-01.md) verifies [L2-01-stability (V1)–(V6)](work/L2-01-stability.md). [A9-01](work/A9-01.md) verifies smooth uniqueness, (2) of L2-01 and (V7). [A10-01](work/A10-01.md) verifies [the limit and continuity estimates (R1)–(R5)](work/L2-01-endpoint.md) on the constructed branch. [A11-01](work/A11-01.md) verifies (R7)–(R8) and local uniqueness. [A12-01](work/A12-01.md) verifies [L3-01-extensions (E1)–(E7)](work/L3-01-extensions.md). [A13-01](work/A13-01.md) verifies [L3-01 (1)–(12)](work/L3-01.md) including comparison on arbitrary balls and recovery of the global norms. This completes the component audits through L3. [A14-01](work/A14-01.md) adds truncation estimates for the original data. [A15-01](work/A15-01.md) adds negative energy and comparison of arbitrary pairs. [A16-01](work/A16-01.md) gives the sharp interval of orders including its two endpoints. [A17-01](work/A17-01.md) adds operator continuity and two differentiations of the slope map. [A18-01](work/A18-01.md) reaches the sharp order of the second differential. The focusing proposal and the separate cap estimate are outside this path.

**Baseline.** AIT Thms 1.3–1.5 give the direct graph result for $s>11/4$. Their conditional energy mechanism and the local Strichartz argument have different hypotheses. MR works at $s>8/3$ in another foliation. Do not cite it as a direct endpoint estimate. No later direct graph proof was identified in the initial survey. Recheck before any priority claim. See the [source map](sources/reading.md).

## Dependencies and decisions

Each row is a proposed route. Replace an input only with an explicit alternative argument. A reference is a source result within its stated hypotheses. A calculation is a local derivation still needing review. A target is open here. A conditional step only has the force of its named hypotheses.

| ID | Status | Concrete output and inputs |
|---|---|---|
| G0 | Calculation | [Conventions](notes/notation.md), Gauss, Codazzi, Jacobi sign. Reproduce pointwise checks with tools/algebra.py. |
| F0 | Proved and reviewed on the smooth branch | [F0-01](work/F0-01.md) answers the [frame question](work/F0.md). Four seeds give a bounded frame and dual with $\sum_a\lVert\mathbf D Y_a(t)\rVert_\infty\lesssim_E B(t)^2$, including the time and skew components. The unweighted Codazzi current follows. |
| F1 | Proved and reviewed on the smooth branch | [F1-01](work/F1-01.md) controls the proxy, section directions and the raised conormal $K$ with cost $1+X_I+\lambda\lVert np_+\rVert_{L^1_I L^\infty_x}$, $X_I=\int_I B^2dt$. Exact optical flux holds at each regular level with measure $n\,dt\,d\mu_\gamma$. |
| F2 | Proved and reviewed on the smooth branch | [F2-01 (1), (2), (7)](work/F2-01.md) removes the cutoff cost of [(B2)](work/F1-01-blocks.md) for both spatial decompositions. Separate time and label suprema hold inside the sum. The signed error (B8) has $\eta=0$. Gauss gives weighted $L^2$ for two tangential slots, including $\mathbf R_{ALBL}$. |
| O0 | Parallel audit | [Focusing sketch](notes/optics.md). Check the signed integral, affine limit, translated uniform energy and flux. A geometric obstruction alone does not decide LWP. |
| O1 | Bounds proved and reviewed, regularity qualified | [O1-01 (1)–(9)](work/O1-01.md) and [derivatives](work/O1-01-derivatives.md) give the normalized phase and transport bounds. With only local smoothness the Fourier cutoff gives $u\in C_t^3$, $v\in C_t^2$ with smooth spatial and angular dependence. [Unlimited time smoothness can fail](work/O1-01-regularity.md). Compact spatial smoothing gives smooth phases. |
| M1 | Bypassed for (E1) | The [separate cap product](notes/energy.md) is open. The direct operator proof uses frequency pairs and angular sublevels. |
| P1 | Proved and reviewed for projected a priori estimates | [Operator error](work/O1-01-operator.md), [projected inversion](work/O1-01-initialization.md) and [dispersion](work/O1-01-dispersion.md) give [one-form bounds (W1), (W13)](work/O1-01-oneform.md), including scalar solutions with integrable retarded forcing. Existence of the full evolution is a separate issue. |
| S1 | Proved and reviewed on the small smooth branch | [Graph estimate (E1)](work/O1-01-energy.md) starts the [scale iteration (A1)–(A12)](work/S1-01-scales.md). [S1-01](work/S1-01.md) gives the common smooth lifespan, integer persistence, forced Jacobi energy on closed intervals and smooth $H^1\times L^2$ stability. |
| H1 | Proved and reviewed for small data using S1 | [H1-01 (4)](work/H1-01.md) closes [(H)](work/H1.md) and gives convergence for arbitrary strong smooth approximations. Restart proves uniqueness in the time-continuous endpoint class, also [on shrinking cones](work/H1-01-cones.md) relative to the small solution. |
| L1 | Proved and reviewed on the smooth branch | [Affine estimate (1)](work/L1-01.md) follows from [projection and density transfer (F12)](work/L1-01-frame.md) and [corrected waves (O8)–(O11)](work/L1-01-optics.md). The normalized vertical equation carries the factor $\gamma_p=Q_p^{-1/2}$ in (5). |
| L2 | Proved and reviewed for small perturbations of a plane | [L2-01 (1), (2)](work/L2-01.md) gives a common smooth interval and tame integer estimates using L1. [Forced variations and ball comparison](work/L2-01-stability.md) yield [endpoint convergence and restart](work/L2-01-endpoint.md), including dependence on the plane. |
| L3 | Estimates proved and reduction reviewed | [Taylor extensions (E1)–(E7)](work/L3-01-extensions.md) and [patching (1)–(12)](work/L3-01.md) imply the bounded-data conclusion from L2, including arbitrary-radius stability and uniqueness in the continuous endpoint class. |
| A0 | Audited for smooth input cutoff | [A0-01 (1)–(2)](work/A0-01.md) gives $C_\chi(e+\delta)$ for the full trace matrix, the projected inverse with full gradient control and the wave residual. A sharp data projection is allowed. A [sharp input cutoff fails](work/A0-01-tests.md) on exact smooth graphs. |
| A1 | Audited for smooth input cutoff | [A1-01 (1)–(2)](work/A1-01.md) gives every same-sign row pair with decay in time and space and both spacetime bounds on any subinterval. The [plane lower bounds](work/A1-01-tests.md) include the endpoint logarithm. |
| A2 | Audited on smooth Sobolev graphs | [Frame (R6)–(R10)](work/A2-01-frame.md) and [source (1)–(9)](work/A2-01.md) include all time and skew slots. [Exact examples](work/A2-01-tests.md) force the translation exponent $3/4$ and rule out $\ell^r$ for $1\le r<2$. |
| A3 | Audited on smooth Sobolev graphs | [Chord and commutation (C1)–(C9)](work/A3-01-chord.md) and [spatial transfer (T8)](work/A3-01-transfer.md) include both time directions and the diagonal jump. [Weighted square sums (3)](work/A3-01.md) hold before propagation from the initial slice. |
| A4 | Audited with interval energy | [Absorption (W16)–(W17)](work/A4-01-oneform.md) gives (W2) on measurable observation sets. The [graph orders (G1)](work/A4-01-graph.md) are [sharp on exact graphs](work/A4-01-tests.md). Charging forcing only on disconnected sets fails. |
| A5 | Audited on smooth Sobolev graphs | [Summation (S4)–(S6)](work/A5-01-slabs.md) and [return (R7)–(R9)](work/A5-01-return.md) yield [the original graph bounds (1)–(2)](work/A5-01.md), with time suprema inside the energy sums. The [limiting weights](work/A5-01-weights.md) are sharp in their leading coefficient for the scalar inequalities alone. |
| A6 | Audited in the small coefficient ball | [Energy (E9)](work/A6-01-energy.md) and [limit (L1)–(L10)](work/A6-01-limit.md) give local construction and restart. [The top-order tail](work/A6-01-tail.md) gives fixed-plane continuity at $H^3$ slope regularity. [The tests](work/A6-01-tests.md) include the signed obstruction and sharp cutoff rates. |
| A7 | Audited on smooth Sobolev graphs | [The current (C8)](work/A7-01-current.md) and [homogeneous comparison (J1)–(J9)](work/A7-01-jets.md) give [the common smooth interval (1)](work/A7-01.md) with one threshold for every integer order. [The variation (V1)](work/A7-01-variation.md) uses the normalized chart. |
| A8 | Audited on each fixed smooth Sobolev graph | [Jacobi conjugation (G4)](work/A8-01-geometry.md), [strong traces (W1)–(W7)](work/A8-01-current.md) and [construction (E1)–(E6)](work/A8-01-energy.md) give [forced vertical energy (1)](work/A8-01.md). The [interval power (P1)](work/A8-01-intervals.md) is [sharp](work/A8-01-sharpness.md). |
| A9 | Audited on smooth Sobolev graphs | [Data differentiation (D4)–(D7)](work/A9-01-path.md), [cone agreement (C5)](work/A9-01-cones.md) and [subdivision (B5)](work/A9-01-balls.md) give (V7). [Local variation (L1)](work/A9-01-local.md) and [comparison of planes (P1)–(P7)](work/A9-01-planes.md) give [the sharper bound (1)](work/A9-01.md). |
| A10 | Audited for the constructed endpoint solutions | [Exact input-scale differences (D1)](work/A10-01-path.md) give [the sharp tail (T1)](work/A10-01-tail.md). [The graph passage (G5)–(G7)](work/A10-01-graph.md) and [spacetime convergence (S1)–(S2)](work/A10-01-spacetime.md) yield [the limit estimates (1)–(4)](work/A10-01.md). |
| A11 | Audited for restart and local uniqueness | [Restart (R1)](work/A11-01-restart.md), [the momentum tangent (M4)–(M5)](work/A11-01-momentum.md) and [the path estimate (L2)](work/A11-01-local.md) give [local agreement (3)](work/A11-01.md). [Traces (T8)](work/A11-01-traces.md) and [rescaling (S5)](work/A11-01-rescale.md) permit locally bounded endpoint competitors under (2). |
| A12 | Audited for Taylor data and synthesis | [Lattice bounds (D6)–(D8)](work/A12-01-data.md), [synthesis (S1)–(S6)](work/A12-01-synthesis.md) and [zero weight (Z2)](work/A12-01-zero.md) give [A12-01 (1)–(2)](work/A12-01.md). [The spacetime sums (B4)–(B7)](work/A12-01-sums.md) use the A10 block sizes as hypotheses. |
| A13 | Audited as a deduction from A10–A12 | [Chart comparison (B3)](work/A13-01-balls.md), [overlaps (C8)](work/A13-01-charts.md), [stability (S1)–(S4)](work/A13-01-stability.md) and [global bounds (E3)–(E6)](work/A13-01-energy.md) yield [bounded-data evolution (1)–(3)](work/A13-01.md). [The moduli (M2)](work/A13-01-moduli.md) use the individual output decay. |
| A14 | Proved and reviewed under A13 | [Frame (B5)](work/A14-01-background.md), [variation (V5)](work/A14-01-variation.md) and the [physical](work/A14-01-data.md) and [unit chart](work/A14-01-cells.md) calculations give [the sharp tail (2)](work/A14-01.md). [Spatial recovery (R1)](work/A14-01-recovery.md) uses one cutoff threshold for all orders. |
| A15 | Proved and reviewed under A13–A14 | [Terminal waves (L5)](work/A15-01-linear.md), [momentum (N4)–(N8)](work/A15-01-dual.md), [fractional energy (F1)](work/A15-01-fractional.md) and [block estimates (T1)–(T7)](work/A15-01-tail.md) give [two-sided comparisons (1)–(3)](work/A15-01.md). [The low-output example (E4)](work/A15-01-tests.md) is sharp for the lower end of (4). |
| A16 | Proved and reviewed under A4–A5, A10 and A12–A15 with their dependencies | [Physical one-forms (S1)](work/A16-01-slabs.md), [free scalar estimate (F2)](work/A16-01-free.md), [normal identity (N3)](work/A16-01-normal.md), [energy (E5)](work/A16-01-energy.md) and [terminal sum (T5)](work/A16-01-pairs.md) give [sharp slope stability (1)–(4)](work/A16-01.md). |
| A17 | Proved and reviewed under A13–A16 with their dependencies | [Uniform tails (H1)](work/A17-01-tail.md), [two-graph comparison (C4)–(C7)](work/A17-01-comparison.md) and [rough waves (R1)–(R4)](work/A17-01-rough.md) give [the differentials (1)](work/A17-01.md) and [limits on their orders](work/A17-01-tests.md). |
| A18 | Proved and reviewed under A13–A17 with their dependencies | [Translation identities (I4)–(I7)](work/A18-01-identity.md) and [full derivative errors (V1)](work/A18-01-fields.md) give [the smooth bound (E8)](work/A18-01-estimate.md), [continuity (L1)–(L6)](work/A18-01-limit.md) and [the sharp second differential (1)](work/A18-01.md). |
| A19 | Paused during review | [Third variation at order $-5/4$](work/A19.md). Test the translated mixed equation and the cyclic sum before estimating the products with one negative-order input. |
| M1 | Draft for expert review | [Theorem 1.1](tex/endpoint.html#thm:main) assembles the endpoint implication through A13. [M1-01](work/M1-01.md) records the exact dependencies, proof changes, referee coverage and next checks. |

The optical and flux branches can be pursued independently. If direct operator bounds bypass M1, document which estimates replace it. Do not assume the desired Strichartz gain in the wave estimates used to construct it.

## Handoff record

- 22 December 2026 · [M1-01](work/M1-01.md) assembles the endpoint proof in [LaTeX](tex/endpoint.tex) with [offline HTML](tex/endpoint.html) and [review PDF](tex/endpoint-review.pdf). The draft uses direct mass absorption at $11/18$, only the two basic smooth bounds for strong approximation, and positive weight $1/696$ for the global second-form sum. The [guide](tex/REVIEW.md) records precise pages for review. The earlier A19 handoff is superseded while the endpoint is under review.

- Initial state. [Reading map](sources/reading.md), [energy and flux](notes/energy.md), [optics](notes/optics.md) and a conditional TeX calculation are available. No previous discussion is needed.
- 21 December 2026 · [F0-01](work/F0-01.md) closed F0 by successive ambient projections. A separate calculation verifies the componentwise remainder for the Weyl recursion. The quadratic symbol alone loses the skew derivative, as the logarithmic test shows. The next audit was [F1](work/F1.md) for a tilted multiplier and both defect signs.
- 21 December 2026 · [F1-01](work/F1-01.md) closed F1, retaining the favorable $p_-$ term and checking the first variation and both boundaries. The [finite dyadic calculation](work/F1-01-blocks.md) first covered $\Lambda\lesssim\lambda^{2/3}$ when $|I|,X_I\lesssim\lambda^{-1/3}$ and the defect cost is bounded. Its concentrated slice (B9) defeats the stronger absolute source estimate while its signed pairing vanishes.
- 21 December 2026 · [F2-01](work/F2-01.md) closed [F2](work/F2.md) by [frame averages](work/F2-01-frame.md), [frozen scalar transfer](work/F2-01-transfer.md) and small-mass absorption. The [symbol test](work/F2-01-symbol.md) explains why correcting just the time density fails. The result presupposes $B\in L^2(I)$ and a normalized phase.
- 21 December 2026 · [O1-01](work/O1-01.md) constructed the phase at $M\simeq\lambda^{2/3}$ from a common good slice and proved the defect and transport estimates. The [one-form argument](work/O1-01-oneform.md) absorbs the comparison error at a fixed spatial output. [Equation (E4)](work/O1-01-energy.md) gains $\lambda^{-1/12}\sqrt{\log(2+\lambda)}$ after slab summation. A second choice of time support propagates the endpoint energy from the data. Finiteness of $X_J$ is automatic on compact intervals of existence of the usual high-regularity approximants.
- 21 December 2026 · [S1-01](work/S1-01.md) closed [S1](work/S1.md). With $B_\sigma$ already controlled for $\sigma=1/2,4/7,11/18$ in succession, [the new scales](work/S1-01-scales.md) give $\alpha=7/29$ at the last step and a summable $\lambda^{-1/348}$ for $\Theta$ in $L^3_t L^6_x$. This pays for the commuted Codazzi and forced Jacobi currents. Independent reviews checked the scale changes, jets, continuation and path estimates. For [H1](work/H1.md) the first open line is the tail of the exact graphs with data truncated by $S_j$. Set $s=7/4$, $c_l=2^{sl}\|P_lq[0]\|_2$ and $\widetilde c_j=\sum_{l=0}^{j+1}2^{-(3-s)(j+1-l)}c_l$. Test
  $$
  \sup_{n>J}\left(\sum_{k\ge0}2^{2sk}\sup_{t\in[0,1]}
  \|P_k(q^{(n)}-q^{(J)})(t)\|_2^2\right)^{1/2}
  \ \stackrel{?}{\lesssim}\ \|(\widetilde c_j)_{j\ge J}\|_{\ell^2}.
  $$
  Use (2) at low output and (1) with $m=3$ at high output for each consecutive increment. Keep the time supremum inside the square sum.
- 21 December 2026 · [H1-01](work/H1-01.md) closed that tail estimate by convolution at the output and obtained strong endpoint convergence. The divergence equation gives the nonlinear momentum derivative and thus the tangent in $H^1\times L^2$. Evaluating the exact flow at intermediate data proves uniqueness by (10). The [cone proof](work/H1-01-cones.md) subtracts a mean height and subdivides the smooth data segment to make the local slope bound independent of radius. The [next test](work/L1.md) takes $\phi=p_\alpha x^\alpha+f$ on a smooth interval $|J|\le1$, $|p|\le A$, $1+m^{-1}(p,p)\ge q_*$, with small $\sup_J\|df\|_{H^{7/4}}$ and finite $L^2_J B^{1/2}_{\infty,2}$ slope variation. Its first open line is
  $$
   \sup_J\|df(t)\|_{H^{7/4}}+\|df\|_{L^2_J B^{1/2}_{\infty,2}}
   \ \stackrel{?}{\lesssim}_{A,q_*}\ \|df(\min J)\|_{H^{7/4}} .
  $$
  Normalize the affine metric by a constant linear change preserving the time slices. Test the full connection bound and chord calculation before using the corrected phase.
- 21 December 2026 · [L1-01](work/L1-01.md) closed (L) and the scale improvement with a constant change preserving the slices, including the shift. The frame and density deviations can be linear, while the projected derivative still costs $B^2$. In the normalized variables the correction uses $c=(\ell+da)(\mathbf g_a^{-1}du)$. The one-form comparison absorbs $O(e)$ at a fixed output. The time averages in (13)–(14) recover the initial energy, including under local smoothness with finite $X_J$. The [next test](work/L2.md) starts with smooth Sobolev perturbation data $r[0]=(f_1,\partial_x f_0)$ small in $H^{7/4}$ about a fixed admissible $p$. For $r=df$ test a common original-time interval $[0,1]$ and
  $$
   \sup_{[0,1]}\|r(t)\|_{H^m}
      \ \stackrel{?}{\lesssim}_{m,A,q_*}\ \|r[0]\|_{H^m},\qquad
   \sup_{[0,1]}\|r(t)-\widetilde r(t)\|_2
      \ \stackrel{?}{\lesssim}_{A,q_*}\ \|r[0]-\widetilde r[0]\|_2 .
  $$
  Take every integer $m\ge2$ at one threshold, with the same plane for both solutions. Check the symmetrizer in normalized coordinates, the full jet errors without an extra small slope factor and the forced Jacobi conversion before differentiating the flow.

- 21 December 2026 · [L2-01](work/L2-01.md) closed [(L2)](work/L2.md) using the shifted symmetrizer and interpolation at each higher order with a single threshold. The exact null wave rules out the extra small factor in the jet error. [The forced comparison](work/L2-01-stability.md) converts both momenta, integrates the data variation and treats different planes on balls. [The endpoint argument](work/L2-01-endpoint.md) proves (R1)–(R8), including the global comparison of perturbations with error $Ct|p-\widetilde p|\min(e_0,\widetilde e_0)$. Independent reviews checked the construction, variations and endpoint passage using the earlier estimates as stated. For [L3](work/L3.md), let $s=7/4$, $\mathcal H^l=H^{l+1}\times H^l$, $p_i=q[D]\big(Ri\big)$ and $h_i=\phi_0(Ri)$. For the Taylor extensions $F_i$ defined there the first open estimates are
  $$
  \sup_i\|F_i\|_{\mathcal H^s_z}\stackrel{?}{\lesssim}
       R^{1/4}\|q[D]\|_{H^s_x},\qquad
  \left(\sum_i(\|F_i\|_{\mathcal H^l_z}^2+|p_i|^2+|h_i|^2)\right)^{1/2}
     \stackrel{?}{\lesssim}_{l,R}\|D\|_{\mathcal H^l_x},\quad l\ge s .
  $$
  Split the rescaled slope at unit frequency before multiplying by the cutoff. Test the differentiated height cutoff and the nonlocal fractional norm in the sum. If these hold, patch by backward balls and verify the bounded-data conclusions separately.

- 21 December 2026 · [L3-01](work/L3-01.md) closed [(L3)](work/L3.md). Subtracting before estimating low frequencies gives the sharp $R^{1/4}$ factor. The lattice square sum costs $R^{-1/2}$ on one derivative of the low input slope and $R^{l-3/2}$ on the high $\dot H^l$ slope. Two comparisons in (7)–(8) localize the increment on arbitrary balls. The global spacetime sums in (12) use the strict input powers, including $2^{-j/348}$. Independent referees checked the cutoff bounds and the deduction from L2. For [A0](work/A0.md) let $\psi_f$ be the affine comparison wave, $\mathcal A_t f=(\lambda\psi_f,i\partial_t\psi_f)$, $\mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f)$. The first independent audit test, with $\zeta=\xi/\lambda$, is
  $$
    \sup_{t\in I}\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
       \stackrel{?}{\lesssim}(e+\delta)^{1/2},\qquad
    \mathcal M(\zeta)=2\chi(\zeta)^2
       \begin{pmatrix}1&0\\0&|\zeta|^2\\i\zeta&0\end{pmatrix}.
  $$
  Uniform $o(1)$ suffices for the projected inverse in L1. Keep both signs and the full output, including frequencies near zero. Audit the local operator supremum and the two-point chord estimate before applying the inverse.

- 21 December 2026 · [A0-01](work/A0-01.md) verifies [(A0)](work/A0.md) with rate $C_\chi(e+\delta)$ for the smooth annular profile in the scalar construction. [Joint transport (D6)](work/A0-01-phase.md) keeps smallness of the differentiated inverse ray Jacobian. In [the operator proof (P5)–(P10)](work/A0-01-operator.md) the last frequency pair costs $O(e M^{-1/15})$ at $\sigma=11/18$. The uniform result extends through $\sigma=2/3$. Three independent reviews covered the phase, operators, full gradient, residual and [exact cutoff tests](work/A0-01-tests.md). Sharp input can produce an order-one error, and a continuous input profile can lose the square-root rate. For [A1](work/A1.md) define $R_\epsilon=(T_\epsilon,\lambda^{-1}\partial_{t,x}T_\epsilon)$ with the same smooth input cutoff. The first unaudited bound is
  $$
   \|R_{\epsilon,j}(t)R_{\epsilon,k}(s)^*\|_{L^1_x\to L^\infty_x}
     \stackrel{?}{\lesssim}_\chi \frac{\lambda^3}{1+\lambda|t-s|}.
  $$
  Test $|\{\omega:|\Delta v|\le\nu\}|\lesssim\nu/|t-s|$ for $\lambda^{-1}\le\nu\le |t-s|$ along meridians about a closest ray foot. Check the correction in $C^1_\omega$ and multiplicity of crossings before using radial integration.

- 21 December 2026 · [A1-01](work/A1-01.md) verifies [(A1)](work/A1.md) for $1/2\le\sigma\le2/3$. The [contraction pole and chord estimate](work/A1-01-geometry.md) give the stronger denominator $1+\lambda(|t-s|+|x-y|)$. On a time set of measure $d$ the costs are $\lambda\sqrt{\log(1+\lambda d)}$ and $\lambda^{2/3}\min(1,(\lambda d)^{1/3})$. Three independent referees checked geometry, spacetime estimates and [tests](work/A1-01-tests.md), including the finite sign average forcing the logarithm on a plane. This completes the audit of the scalar comparison. For [A2](work/A2.md) use $\mathsf f_{ab}=\Theta(\mathcal Z_a,\mathcal Z_b)$ and $\mathcal S=\mathcal P_{\mathcal Z}\mathsf f$ in [L1-01-frame (F4)](work/L1-01-frame.md). The next test is
  $$
   \left\|\left(2^{3j/4}\sup_{|\tau|+|z|\le C_0 2^{-j}}
     \int_{I\cap(I-\tau)}\|\mathcal S(t+\tau,\cdot+z)-\mathcal S(t)\|_2\,dt
   \right)_{j\ge0}\right\|_{\ell^2}
       \stackrel{?}{\lesssim} e X_{1/2,I}.
  $$
  Derive the partial-frame increments first, including time derivatives at nonzero affine slope. Test the translation sum on separated bursts and include low output before using graph averages or any bound by the initial energy.

- 21 December 2026 · [A2-01](work/A2-01.md) proves [(A2)](work/A2.md). Every term in [the connection increment (R6)](work/A2-01-frame.md) contains an undifferentiated input block. The estimate at each partial cutoff in (8) gives the time-integrated square sum in (9) without using a square sum of input time suprema. Four fresh reviews covered the frame, source and [sharpness examples](work/A2-01-tests.md). Three waves at $120^\circ$ force the $3/4$ exponent even at unit spatial output. Separated bands force the square exponent. The estimate $\|\partial_t\mathcal S\|_{H^{-1/4}}\lesssim eB^2$ fails. For [A3](work/A3.md) take $P=(t,x)$, $R=(t',y)$, $r=2^{-j}$ and the chord kernel of [L1-01-frame (F7)–(F8)](work/L1-01-frame.md). First test
  $$
    |(\mathcal Z_b^P+\mathcal Z_b^R) k_K(P,R)|
    \stackrel{?}{\lesssim}r^{-4}\mathbf1_{\{|P-R|\le C_0 r\}}
    (B(t)^2+B(t')^2+\mathfrak b_j(t)).
  $$
  Check the tangent and normal chord errors, both endpoint tails and time support before transferring to a fixed spatial average with the density in (F11).

- 21 December 2026 · [A3-01](work/A3-01.md) verifies [(A3)](work/A3.md) and both density transfers. Four fresh reviews checked the chord and commutator, frozen wave identity, [square sums (S1)](work/A3-01-sums.md) and [sharpness tests](work/A3-01-tests.md). The mass error is quadratic in the slope difference. The profile on density-weighted inputs takes no determinant and the jump contributes a full spatial kernel. The thin comparison (C9) keeps $D_f$ on the right. For [A4](work/A4.md), on a slab of [A1-01](work/A1-01.md), first test for every closed $K\subset I$ and fixed smooth annular output
  $$
   \|Q_\lambda G\|_{L^2_K L^\infty_x}
   \stackrel{?}{\lesssim}\lambda\sqrt{\log(2+\lambda|K|)}
   \left(\sup_K\|G\|_2+\|\mathcal L G\|_{L^1_K L^2_x}\right).
  $$
  Check the same projection on the full comparison remainder and the coefficient after summing over at most $2(1+\kappa_0^{-1})$ halves. Test the $(3,6)$ pair without a logarithm and the application to $\Theta$ and $\partial_iq$ in [L1-01 (10)](work/L1-01.md).

- 21 December 2026 · [A4-01 (1)–(3)](work/A4-01.md) verifies [L1-01 (7)–(10)](work/L1-01.md) on the smooth Sobolev branch. Four fresh reviews checked the current and fixed-profile reduction, weighted comparison and absorption, graph reconstruction and [sharpness](work/A4-01-tests.md). The spatial output stays fixed. The even profile controls both inverse weights in (W14). Observation times can be measurable with energy on the containing interval. On a union of $m_1$ intervals of total length $d$ with forcing counted only there the sharp cost is $m_1^{1/p_1}W_{p_1}(d/m_1)$. For [A5](work/A5.md), given only small $e=\sup_J\|q\|_{H^{7/4}}$ and smooth Sobolev regularity on $|J|\le1$, first test
  $$
    \|P_j q\|_{L^2_J L^\infty_x}\stackrel{?}{\lesssim}
    e(1+X_{\sigma,J})^{1/2}\lambda^{-3/4+\alpha/2}
    \sqrt{\log(2+\lambda)},\qquad \alpha=(1-\sigma)/(1+\sigma).
  $$
  Partition separately for each frequency using $(1+B_\sigma^2)dt$. Test whether the [thin comparison (C9)](work/A3-01-chord.md) and [square sums (S1)](work/A3-01-sums.md) give the initial-energy bound after absorption.
- 21 December 2026 · [A5-01](work/A5-01.md) closes the smooth Sobolev part of [L1-01 (1)](work/L1-01.md). Four fresh reviews checked the slab count, the initial-energy argument, the affine return and the weighted refinement. First $X_J\le C e^2(1+X_J)$ absorbs at $1/2$. The two midpoint errors give (R7) with coefficient $C(\eta^{3/4}+e/\eta)$ and source $C e X_J/\eta$. Choose $\eta$ before $e$. The iteration through $4/7$ and $11/18$ gives $2^{-j/348}$ for the second form. [The coordinate calculation (C5)](work/A5-01-coordinates.md) supplies the integral in L2 on every existing exact interval. The stronger [weighted result (E2)](work/A5-01-weights.md) is optional. For [A6](work/A6.md) first test
  $$
    |E_{m,R}'|\stackrel{?}{\le} C_m\|\partial_z q_R\|_\infty E_{m,R},
    \qquad m\ge3,\quad R\ge1 .
  $$
  Use the normalized spatial regularization of [L2-01 (4)–(6)](work/L2-01.md). Pair the full commutator with $H^i(q_R)\partial_i J_R w$ before taking the limit. The exact graph estimates require recovery of $q=d_y F$ first.
- 21 December 2026 · [A6-01 (1)–(4)](work/A6-01.md) verifies [L2-01 (3)–(6)](work/L2-01.md) and the local limit. Five independent reviews checked the energy, limit, signed example, height defects and top-order convergence. The $H^3$ slope size $M_0$ gives a residual of size $CM_0 R^{-2}$, while comparison on common frequencies costs $CM_0\min(R,R')^{-3}$ in $C L^2$. On a fixed slope margin the normalized restart length is $c_\delta/(1+M_0)$. It can shrink with bounded $H^{7/4}$ slope data. [The tilted signed test (T4)](work/A6-01-tests.md) fails for the ordinary energy even on exact graphs. For [A7](work/A7.md) test the covariant energy of $\mathbf D^k\Theta$ first,
  $$
    |\mathcal E_k'|\stackrel{?}{\lesssim_k}
       B^2\mathcal E_k+\|P^k\|_2+\|C^k\|_2 .
  $$
  Check the signed Ricci contraction in $P^1$ and the curvature action on every derivative slot before estimating the cubic terms. Use [A5-01 (C5)](work/A5-01-coordinates.md) only on exact smooth Sobolev graphs.
- 21 December 2026 · [A7-01 (1)–(5)](work/A7-01.md) verifies the common smooth Sobolev interval. Five independent reviews covered the current, graph derivatives, [signed tests](work/A7-01-tests.md), norm variation and continuation. Averaging on spatial segments in [J5–J7](work/A7-01-jets.md) gives $\mathcal E_{m-1}\simeq_m\|q\|_{\dot H^m_z}$ with no additive low norm. [V4–V5](work/A7-01-variation.md) distinguish the sharp normalized variation from the original component norm. For [A8](work/A8.md) set $a=(Q^{-1/2})\circ C^{-1}$, $v^c=v\circ C^{-1}$ and first test
  $$
   \partial_\mu(\varrho a^2\mathbf g_y^{\mu\nu}\partial_\nu v^c)
    \stackrel{?}{=}\gamma_p(\mathcal L_xv)\circ C^{-1}
    \stackrel{?}{=}\gamma_p(\square_{\mathbf g_y}
                          +\Theta_y:\Theta_y)(a v^c).
  $$
  Check both source and momentum measures on a plane with nonzero shift, then derive the uniform $L^1_tL^2_x$ forced estimate for energy solutions on closed intervals.
- 21 December 2026 · [A8-01 (1)–(6)](work/A8-01.md) verifies the forced estimate from arbitrary data time. The scalar normal source is $h^c$ and the normalized vertical density source is $\gamma_p h^c$. Spatial smoothing gives strong time traces from integrable energy on each fixed smooth background. [The short-interval count](work/A8-01-intervals.md) bounds the potential by $C E_0^2 |I|^{1/2}$ times the gradient norm. [Two homogeneous waves](work/A8-01-sharpness.md) attain this time power even in the signed flux calculation. For [A9](work/A9.md) join smooth perturbation data at a common plane by a segment, set $Z_h=(q^{\theta+h}-q^\theta)/h$ in the fixed normalized chart and first test
  $$
    \|Z_{h_1}-Z_{h_2}\|_{C_{[0,n_p]}H^m_z}
       \stackrel{?}{\le} C_{m,\mathrm{pair}}(|h_1|+|h_2|).
  $$
  Check the derivative at the ends of the segment and the exact vertical equation before applying (1) uniformly. For different planes use the full slope difference in original coordinates, checking the timelike margin and every side flux in the comparison on shrinking balls.

- 21 December 2026 · [A9-01 (1)–(3)](work/A9-01.md) verifies smooth comparison, including both time directions and distinct planes. The factor in either fixed positive plane norm is $1+C(P+e)e$, for maximum plane slope $P$ and maximum perturbation slope size $e$ in initial $H^{7/4}$. [Localized plane changes](work/A9-01-sharpness.md) attain the correction at arbitrarily short times. [Exact waves](work/A9-01-tests.md) require contraction speed one uniformly and exclude uniform quotient powers above $3/4$ in slope $L^2$. For [A10](work/A10.md) let $r^{(i)}$ be the exact perturbation slope from $S_iD$, $r^{(-1)}=0$. With $M>l\ge7/4$, $M$ integral, first test
  $$
    \sup_{n>J}\|r^{(n)}-r^{(J)}\|_{X_l}
    \stackrel{?}{\lesssim}_{l,M}\|\mathbf1_{i>J}a_i\|_{\ell^2_i},
    \qquad a_i=\sum_{j=0}^i 2^{-(M-l)(i-j)}2^{lj}\|P_j r[D]\|_2 .
  $$
  Place the spatial output square sum in $X_l$ outside the time supremum. Test separately the low outputs, strong spacetime tails and continuous dependence on the plane.

- 21 December 2026 · [A10-01 (1)–(4)](work/A10-01.md) verifies strong convergence, persistence at every real $l\ge7/4$, joint continuity with the plane and comparison on balls for constructed solutions. [The commuted Jacobi estimate (V1)](work/A10-01-variation.md) gives the [difference estimate (D1)](work/A10-01-path.md) for inputs in a common frequency ball. Hence $\|r-r^{(J)}\|_{X_l}\simeq_l\|(1-S_J)r[D]\|_{H^l}$. [Exact examples (E2)–(E3)](work/A10-01-tests.md) distinguish pointwise continuity in $X_l$ from the uniform spacetime moduli. For [A11](work/A11.md) put $\mathcal S_t^pD=(f(t),\partial_t f(t))$ and first test
  $$
   \mathcal S_t^p(\mathcal S_h^pD)\stackrel{?}{=}\mathcal S_{t+h}^pD
   \qquad(h,t,h+t\in[-1,1],\quad D,\mathcal S_h^pD\in\mathcal B_\delta).
  $$
  Then derive the competitor tangent locally from $\pi=\partial_t\psi/\sqrt Q$ and test the right derivative of the restarted path on the final ball. No endpoint competitor uniqueness or rough restart has been used in A10.

- 21 December 2026 · [A11-01 (1)–(4)](work/A11-01.md) verifies the restart identity when both data states are admissible. [Smooth data can exit the open ball](work/A11-01-tests.md). [Local rescaling (S1)–(S6)](work/A11-01-rescale.md) gives uniqueness throughout the A10 domain against locally bounded endpoint competitors with $Q>0$ a.e. and locally integrable interior graph current. Agreement uses the [canonical state traces (T8)](work/A11-01-traces.md). For [A12](work/A12.md) take $G(y)=q[D]\big(Ry\big)$ and the cutoff Taylor data $F_i$ of [E1](work/L3-01-extensions.md). First test for $0<R\le1$, real $l\ge7/4$,
  $$
   \|F\|_{\ell^2_i\mathcal H^l_z}
       \stackrel{?}{\simeq_l}\|\partial_yG\|_{H^{l-1}_y}.
  $$
  Split at $|\xi_y|=1$ for the upper bound. For the reverse direction reconstruct $\partial_yG$ on unit cells. Then audit (E5)–(E7) with the time supremum inside the frequency sum.

- 21 December 2026 · [A12-01 (1)](work/A12-01.md) gives $\|F\|_{\ell^2_i\mathcal H^l}\simeq_l\|\partial_y G\|_{H^{l-1}}$ and $\|F\|_{\ell^4_i\mathcal H^s}\lesssim R^{1/4}\|q[D]\|_{\dot H^s}$. [The zero-weight estimate (Z2)](work/A12-01-zero.md) permits unweighted second-form synthesis. It costs $\sqrt{1+J}$ in $X_0$ at $R=2^{-J}$. [The sharpness examples](work/A12-01-packets.md) test array estimates alone. For [A13](work/A13.md) compare the two full chart heights of [L3 (6)](work/L3-01.md) on any ball $B$ of radius greater than $|\tau|$, with $B'$ its concentric shrinkage by $|\tau|$. For $|\tau|\le1$ first test
  $$
   \|d_{\tau,z}\Delta\Phi(\tau)\|_{L^2(B'\cap B_1)}
      \stackrel{?}{\lesssim}_{A,q_*}
   \|d_{\tau,z}\Delta\Phi(0)\|_{L^2(B\cap B_3)} .
  $$
  Check the auxiliary data margin and the mean subtraction on thin intersections before recovering stability on arbitrary physical balls.

- 21 December 2026 · [A13-01 (1)–(3)](work/A13-01.md) verifies bounded-data patching using A10–A12. The squared Poincaré constant in [B5](work/A13-01-balls.md) is at most 54, independent of the ball intersection. Restart and two physical comparisons give (3) throughout $[-R,R]$. The differentiated fields lie in $X_{l-1}$. Independent reviews included [maximal intervals (F1)–(F5)](work/A13-01-flow.md) and [small smooth tests (T1)–(T3)](work/A13-01-tests.md). For [A14](work/A14.md) let $q^{(i)}$ be the full slope of the exact solution with data $S_iD$. First test for integer $m>l\ge7/4$ and $i>J_0(A,q_*)$
  $$
   \|q^{(i)}-q^{(i-1)}\|_{C_I H^m_x}
    \stackrel{?}{\lesssim}_{m,A,q_*} 2^{mi}\|P_iq[D]\|_2 .
  $$
  Compare on a common plane per cell with a mean-subtracted increment. Check which differentiated input bounds replace the exact support in [A10 (B2)–(B7)](work/A10-01-background.md), then sum the increments with the time supremum inside the frequency norm.

- 21 December 2026 · [A14-01 (1)–(3)](work/A14-01.md) gives the exact error of truncating the physical slope data using A13. Starting a frame at a fixed low cutoff leaves [summable connection errors](work/A14-01-background.md) with power $-1/9$. [Scaled variations (V5)](work/A14-01-variation.md) allow localized data with no exact frequency support. [Cell jets (C4)](work/A14-01-cells.md) use a mean height subtraction. [The examples](work/A14-01-tests.md) test point sampling, the derivative order and the failed reverse for the connection and slice curvature. For [A15](work/A15.md) first test
  $$
   \|q^{(i)}-q^{(i-1)}\|_{C_I\dot H^{-1}_x}
         \stackrel{?}{\lesssim}_{A,q_*} 2^{-i}\|P_iq[D]\|_2,
          \qquad i>J_0(A,q_*).
  $$
  Use the canonical momentum $\pi_z=-Q^{-1/2}\mathbf g^{0\beta}\partial_\beta z$ for the vertical variation. Verify terminal wave construction on the large graph and the homogeneous multiplier bounds. The desired low-output factor $2^{k-i}$ would give the missing summability in $X_0$.

- 21 December 2026 · [A15-01 (1)–(5)](work/A15-01.md) proves (A15) and both $X_0$ and $X_{-1}$ comparisons under A13–A14. [The time face](work/A15-01-dual.md) uses the exact nonlinear momentum difference. [The positive-order estimate](work/A15-01-fractional.md) yields $0<e<1/44$ for the vertical gradient. [The restart argument](work/A15-01-pairs.md) gives arbitrary pairs from any slice. Independent reviews checked the inhomogeneous slope bound on the smooth segments and [sharpness at $a=-3/4$](work/A15-01-tests.md) for differentiated fields. For [A16](work/A16.md) let $\mathcal L^\phi z=0$, $w=Q^{-1/2}z$ on the smooth physical graphs of [L1](work/A15-01-linear.md). First test from any $t_0\in I$
  $$
   \|w\|_{L^3_I L^{10}_x}\stackrel{?}{\lesssim}_{A,q_*}\|dw(t_0)\|_2 .
  $$
  Localize $dw$, retaining divergence and curl. Test the $65/87$ block power of A4–A5 before spatial derivative inversion and Bernstein. The proposed power on the height is $-23/435$. If the estimate holds, check $b=1/5$ in (F4)–(F6) for $e<9/58$.

- 22 December 2026 · [A16-01 (1)–(4)](work/A16-01.md) gives (A16), including summation with power $-23/435$, and sharp slope estimates on $[-7/4,3/4]$. [Cell localization (C6)](work/A16-01-charts.md) uses a common energy slice. [The multiplier](work/A16-01-normal.md) pairs the exact unit normal with the unit normal of the smoothed slope at each input. The error in order $3/4$ costs only order $3/4-1/128$ on the data. [Terminal testing (T4)–(T5)](work/A16-01-pairs.md) sums the high inputs against one test before taking each time supremum. Independent checks included the signed identity, shifted time slots, inversion, both endpoints and [outside orders](work/A16-01-tests.md). For [A17](work/A17.md) let $Z_n[E]$ be the homogeneous vertical wave with data $E$ at zero on the exact smooth graph of $D_n\to D$ in $\mathcal H^s$. For smooth $E$ first test
  $$
   \lim_{L\to\infty}\sup_n\sup_{\|E\|_{\mathcal H^s}\le1}
     \left(\sum_{k>L}2^{3k/2}\|P_k dZ_n[E]\|_{C_I L^2}^2\right)^{1/2}
     \stackrel{?}=0 .
  $$
  Discard initial indices outside the enlarged bounds. Split the multiplier inputs in (E3) before taking output tails. Compare low outputs on two backgrounds using the corrected time momentum in A15 (N5).

- 22 December 2026 · [A17-01 (1)–(3)](work/A17-01.md) proves (A17) using [the weighted background tails (H1)](work/A17-01-tail.md) and [the momentum difference (C2)](work/A17-01-comparison.md). Independent reviews checked the two conversions, the two time faces, [distributional uniqueness (R4)](work/A17-01-rough.md), [operator differentiability (D1)–(D5)](work/A17-01-flow.md) and [tilt tests (Q1)–(Q3)](work/A17-01-tests.md). For [A18](work/A18.md) take the mixed second variation $Y$ above on smooth graphs with smooth directions. First test
  $$
   \|dY\|_{X_{-1/4}(I)}
      \stackrel{?}{\lesssim}_{A,q_*}
          \|H\|_{\mathcal H^{7/4}}\|E\|_{\mathcal H^{7/4}} .
  $$
  Write $U^a=\mathbf g^{ab}q_b$. Compare the source with $\mathcal L^\phi(U^a\partial_a(Z_D[H]Z_D[E]))$ on a plane and then on the graph. If the variable terms lose derivatives, test the direct flux estimate with the projected supremum of the two vertical gradients.

- 22 December 2026 · [A18-01 (1)–(2)](work/A18-01.md) proves (A18). The [plane correction (I2)](work/A18-01-identity.md) leaves a Hessian term on a variable graph. [Two vector fields (V2)](work/A18-01-fields.md) and the subtraction of their mixed contraction with $\partial^2\phi$ give (I5). Independent reviews checked the full derivative error, [the two conversions (W1)](work/A18-01-waves.md), the $1/84$ margin in [the source tails](work/A18-01-limit.md), [sharpness](work/A18-01-tests.md) and [the failed direct flux bound](work/A18-01-packet.md). For [A19](work/A19.md) set $z_i=Z_D[H_i]$ and let $Y_{ij}$ be the mixed second variation. With zero ordinary data take
  $$
   \mathcal L^\phi W=-\partial_a\Big(D_q^2 A^{ab}[dz_1,dz_2]\,\partial_b z_3
             +\sum_{\rm cyc}D_q A^{ab}[dY_{ij}]\,\partial_b z_k\Big).
  $$
  First test on smooth graphs with smooth directions
  $$
   \|dW\|_{X_{-5/4}(I)}
      \stackrel{?}{\lesssim}_{A,q_*}
                 \prod_{i=1}^3\|H_i\|_{\mathcal H^{7/4}} .
  $$
  Freeze three first variation fields in the translated equation. Check high-high returns to the ball and the two time faces before passing to rough data.
