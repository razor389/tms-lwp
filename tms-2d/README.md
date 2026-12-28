# Timelike minimal graphs in two space dimensions

This is a separate investigation of local well-posedness at the limiting regularity
$H^{19/8}\times H^{11/8}$ of [Ai–Ifrim–Tataru v2, Theorem 1.3, (1.19)](https://arxiv.org/pdf/2110.15296v2#page=6).
The theorem in that paper assumes $s>19/8$. We are also testing how far the direct
graph-coordinate argument can go below $19/8$.

Begin with [STATE.md](STATE.md) for the current mathematical question.
The [proof guide](review/D24.pdf#page=1) and [audit with detailed page references](work/D24-audit.md)
trace the proposed result at all real $s\ge7/3$, including $19/8$.
Human verification of the full argument remains open.

## Two-dimensional manuscript

The [working draft](review/D70.pdf), [offline reader](review/D70.html)
and [expanded TeX](review/D70.tex) contain the first fifty-eight sections.
The [master file](tex/graphs.tex) uses the parent KRS style.
The [operator](work/D25-audit.md), [optical](work/D26-audit.md),
[dispersion](work/D27-audit.md), [frame and current](work/D28-audit.md),
[immersion chord](work/D29-audit.md), [one-form average](work/D30-audit.md),
[constant frame](work/D31-audit.md), [spatial recovery](work/D32-audit.md),
[projection](work/D33-audit.md), [trace](work/D34-audit.md),
[projected one-form](work/D35-audit.md), [exact wave](work/D36-audit.md),
[reconstruction](work/D37-audit.md), [source increment](work/D38-audit.md),
[translation](work/D39-audit.md), [short chord](work/D40-audit.md),
[mass derivative](work/D41-audit.md), [thin commutator](work/D42-audit.md),
[averaged equations](work/D43-audit.md),
[time face comparison](work/D44-audit.md), [propagation](work/D45-audit.md)
and [Codazzi field](work/D46-audit.md) audits give the dependencies. The
[initial slope audit](work/D47-audit.md) covers the removal of the two
temporary bounds. [Theorem 31.1](review/D70.pdf#page=247) proves
the main a priori estimate from small initial slope data on a given
smooth graph. [Theorem 32.1](review/D70.pdf#page=261) constructs
smooth solutions on a common interval near a plane. The [D48 audit](work/D48-audit.md)
includes approximation and the failure of the instantaneous $B^2$
bound for the coordinate energy. [Theorem 33.1](review/D70.pdf#page=286)
propagates homogeneous and inhomogeneous integer energies with one
smallness threshold. See the [D49 audit](work/D49-audit.md) for
the homogeneous lower bound and the scope of the sharpness tests.
[Theorem 34.1](review/D70.pdf#page=308) estimates scalar waves at
order zero on a smooth exact graph, with density forcing and arbitrary
observation measures. The [D50 audit](work/D50-audit.md) covers the
projected normal, the two time averages and the canonical traces.
[Section 35](review/D70.pdf#page=329) gives sharp observation estimates
with separate bounds on the wave and source. The [D51 audit](work/D51-audit.md)
covers the time weights, the angular packets, and the scope of the
improvement for spatial source exponents below two.
[Section 36](review/D70.pdf#page=360) propagates the canonical state
at orders zero through one. [Theorem 36.2](review/D70.pdf#page=367)
recovers both traces of a free wave from its height on a subinterval.
[Theorem 36.3](review/D70.pdf#page=370) proves the free half-order
estimates with sharp time powers on each such graph.
See the [D52 audit](work/D52-audit.md) for the scope of the
interval count. [Theorem 37.1](review/D70.pdf#page=384) proves the
retarded scalar estimates with the [sharp powers](review/D70.pdf#page=390)
for a density source. [Proposition 37.2](review/D70.pdf#page=392)
identifies the sharp variation exponent of the state in source time.
See the [D53 audit](work/D53-audit.md) for the fourth norm, trace
class and tests on exact smooth graphs. [Theorem 38.1](review/D70.pdf#page=400)
propagates Jacobi fields at half a derivative on a fixed smooth
graph. The [D54 audit](work/D54-audit.md) distinguishes the
absolute product estimate from the sharp error power on examples
with either sign of the potential. [Theorem 39.1](review/D70.pdf#page=420)
proves uniform half-order stability for two smooth graphs near a plane.
[Proposition 39.3](review/D70.pdf#page=427) uses a single square-summable
sequence for all observation intervals. See the [D55 audit](work/D55-audit.md)
for the derivative along the data segment, the projection of the
vertical field and sharp examples near a prescribed smooth graph.
[Theorem 40.1](review/D70.pdf#page=436) gives a single summable
sequence for the projected potential on every observation interval.
[Theorem 40.3](review/D70.pdf#page=449) and
[Proposition 40.4](review/D70.pdf#page=458) distinguish the sharp
errors of the full normal state and the height at orders zero
and one. See the [D56 audit](work/D56-audit.md) for the triangular
sum and the two lower bounds on smooth graphs.
[Theorem 41.1](review/D70.pdf#page=463) compares two smooth graphs
at ordinary trace orders zero through one with only a small $H^{4/3}$
slope. [Proposition 41.2](review/D70.pdf#page=464) pairs the graph
normal with the normal at the truncated slope. This cancels the
product that gave the triangular sum. [Corollary 41.3](review/D70.pdf#page=486)
recovers the projected velocity using the conserved momentum.
See the [D57 audit](work/D57-audit.md) for the sharp height estimates
and the distinction between full traces and sequence norms.
[Theorem 42.1](review/D70.pdf#page=490) shows that uniform
Lipschitz comparison at a prescribed nonzero time requires
$2-s\le b\le s-1$ on smooth data in an open $\mathcal H^s$ ball.
At $s=7/3$ this leaves $[-1/3,0)$ and $(1,4/3]$ undecided.
The [D58 audit](work/D58-audit.md) checks the characteristic
errors, the mean velocity and the [top order
obstructions](review/D70.pdf#page=500).
[Theorem 43.1](review/D70.pdf#page=503) gives the higher spacetime
bounds for smooth graphs. [Theorem 43.2](review/D70.pdf#page=512)
controls the tails of all smooth truncations at once for real
$s\ge7/3$. [Proposition 43.3](review/D70.pdf#page=516) improves
the interval weight for fixed data. See the [D59 audit](work/D59-audit.md)
for the product estimate, time measures and sharpness tests.
[Theorem 44.1](review/D70.pdf#page=521) constructs the continuous
extension in one normalized harmonic chart. The [common weight](review/D70.pdf#page=525)
applies to compact families, including convergent sequences.
[Proposition 44.3](review/D70.pdf#page=534) gives strong convergence
of the full frame derivative. The [D60 audit](work/D60-audit.md)
covers the ordinary traces, acceleration, current and restart.
[Theorem 45.1](review/D70.pdf#page=538) estimates distributional
graphs with a divergence residual. [Corollary 45.3](review/D70.pdf#page=546)
gives local well-posedness in one chart with only initially small
slope in the continuous top trace class. [Proposition 45.4](review/D70.pdf#page=547)
gives the simultaneous observations. The [horizontal](review/D70.pdf#page=551)
and [tilted](review/D70.pdf#page=556) calculations determine
the cost of a local order zero estimate at lower slope orders.
See the [D61 audit](work/D61-audit.md) for scope and dependencies.
[Theorem 46.1](review/D70.pdf#page=562) recovers physical
traces and the acceleration through contact, with a
[spatial estimate](review/D70.pdf#page=565) independent of the
slope size. [Proposition 46.3](review/D70.pdf#page=570)
distinguishes the current on a slice from its weak measure
trace. The [two examples](review/D70.pdf#page=574) test
concentration at a time face and loss of strong continuity at
an interior contact. See the [D62 audit](work/D62-audit.md).
[Theorem 47.1](review/D70.pdf#page=584) gives the sharp speed
on a physical side. [Proposition 47.2](review/D70.pdf#page=590)
realizes the full propagation ellipse on a plane and
[Proposition 47.3](review/D70.pdf#page=595) gives a sharp lower
bound for the lapse. [Proposition 47.4](review/D70.pdf#page=599)
and [Theorem 47.5](review/D70.pdf#page=605) compare two physical
graphs under a derivative bound on the first. See the
[D63 audit](work/D63-audit.md) for that hypothesis and the
obstruction at the proposed order.
[Theorem 48.1](review/D70.pdf#page=613) gives the physical small
flow, including scale-dependent comparison from any time.
[Theorem 48.2](review/D70.pdf#page=622) and
[Corollary 48.3](review/D70.pdf#page=628) prove finite propagation
on closed causal bases and moving domains for constructed pairs.
The frame controls a [timelike deformation](review/D70.pdf#page=624)
of causal paths. [Proposition 48.4](review/D70.pdf#page=630) gives the
optimal uniform domain under a pointwise slope bound.
[Proposition 48.5](review/D70.pdf#page=633) treats local restriction
norms and [Proposition 48.6](review/D70.pdf#page=635) gives a two-sided
estimate at low frequencies. See the [D64 audit](work/D64-audit.md).

[Theorem 49.1](review/D70.pdf#page=641) compares a competitor
with small global slope to the physical flow using its divergence
only on shrinking balls. The [sum of the local errors](review/D70.pdf#page=649)
recovers the norm of the weighted divergence, including singular
time measures. [Theorem 49.2](review/D70.pdf#page=654) gives
comparison on general observation regions using the causal bases
of restarts. [Corollary 49.3](review/D70.pdf#page=660) gives exact
agreement from the closed base of one prescribed graph.
See the [D65 audit](work/D65-audit.md).

[Theorem 50.1](review/D70.pdf#page=664) constructs small
extensions at strict centers and recovers local strong traces.
[Theorem 50.2](review/D70.pdf#page=673) proves speed one
comparison. [Theorem 50.3](review/D70.pdf#page=675) compares on
one closed causal base and [Corollary 50.4](review/D70.pdf#page=679)
covers moving boundaries. [Theorem 50.5](review/D70.pdf#page=680)
tracks failure of higher regularity along causal curves.
[Corollary 50.6](review/D70.pdf#page=683) gives a criterion
excluding contact from one initial slice. See the
[D66 audit](work/D66-audit.md).
[Theorem 51.1](review/D70.pdf#page=686) sums the localized data.
[Theorem 52.1](review/D70.pdf#page=700) constructs the solution for
general data and [concludes the argument](review/D70.pdf#page=708)
for proposed Theorem 1.1 under the preceding estimates.
[Proposition 52.2](review/D70.pdf#page=709) compares the local
norms on any two time slices. See the [D67 audit](work/D67-audit.md).
[Theorem 53.1](review/D70.pdf#page=712) proves the scaled
comparison of [Proposition 1.2](review/D70.pdf#page=5).
[Theorem 54.1](review/D70.pdf#page=722) gives ordinary stability
at half a derivative, including the velocity at low frequencies.
[Proposition 54.2](review/D70.pdf#page=730) tests the stronger
increment bound. [Proposition 54.3](review/D70.pdf#page=734)
gives failure at ordinary order zero. See the
[D68 audit](work/D68-audit.md).

[Theorem 55.1](review/D70.pdf#page=736) propagates the
homogeneous derivative bound, including the acceleration.
[Theorem 56.1](review/D70.pdf#page=741) completes the ordinary
comparison for all positive trace orders through one and gives
the sharp loss at zero. [Proposition 56.2](review/D70.pdf#page=743)
gives uniform comparison at zero for height and momentum.
[Proposition 56.3](review/D70.pdf#page=757) determines the cost
of conversion on a single slice. See the [D69 audit](work/D69-audit.md).

[Theorem 57.1](review/D70.pdf#page=760) classifies the smooth
second data giving uniform comparison at order zero near the
zero slope. [Theorem 58.1](review/D70.pdf#page=769) compares
from arbitrary times without a global bound on the slope in
$L^2$. [Corollary 58.2](review/D70.pdf#page=777) gives the
classification over the full timelike range, and
[Proposition 58.3](review/D70.pdf#page=781) improves the
loss on short intervals. See the [D70 audit](work/D70-audit.md)
and the [next question on the time power](work/D71.md).

| D70 manuscript | Pages |
|---|---|
| Linked contents | [1–3](review/D70.pdf#page=1) |
| Proposed theorem, scaled and ordinary stability, outline | [4–5](review/D70.pdf#page=4) |
| Graph geometry, affine chart and tail | [6–7](review/D70.pdf#page=6) |
| Fixed-time lemma, chord map and local weight estimate | [8–10](review/D70.pdf#page=8) |
| Cube summation, flat comparison and column estimate | [11–13](review/D70.pdf#page=11) |
| Signed traces, band inversion and phase hypotheses | [13–15](review/D70.pdf#page=13) |
| Graph derivatives and common initial slice | [16–18](review/D70.pdf#page=16) |
| Optical function, full Hessian, continuation and commutation | [18–21](review/D70.pdf#page=18) |
| Derivatives of the correction and the two defects | [22–23](review/D70.pdf#page=22) |
| Wave estimate and refinement using the integral of $B^2$ | [23–24](review/D70.pdf#page=23) |
| Subdivision and the displacement at the earlier time | [25–26](review/D70.pdf#page=25) |
| Longitudinal elimination and the angular bound | [26–27](review/D70.pdf#page=26) |
| Corrected labels and the expansion at a double zero | [27–29](review/D70.pdf#page=27) |
| Spacetime estimate, signed kernel and time convolution | [29–30](review/D70.pdf#page=29) |
| Spatial supremum and sampling on a grid | [31](review/D70.pdf#page=31) |
| Packet lower bounds and optimal Lorentz index | [31–33](review/D70.pdf#page=31) |
| Fourth-power sum and the frame estimate to be proved | [33](review/D70.pdf#page=33) |
| Frame statement and fixed-time cutoff bounds | [34–35](review/D70.pdf#page=34) |
| Successive projections, Gram normalization and limit | [35–36](review/D70.pdf#page=35) |
| Partial frames, derivative estimates and time tilt | [37–38](review/D70.pdf#page=37) |
| One-form energy, orientation and tails at infinity | [39–40](review/D70.pdf#page=39) |
| Codazzi equations and the slope energy | [40–41](review/D70.pdf#page=40) |
| Chord estimate and comparison with a constant slope | [41–43](review/D70.pdf#page=41) |
| Time windows, full derivatives and moving projection | [43–45](review/D70.pdf#page=43) |
| Coverage, signed volume and inverse at fixed $\theta$ | [46–47](review/D70.pdf#page=46) |
| Mass of a fixed profile and its derivative | [47–48](review/D70.pdf#page=47) |
| One-form average and scalar commutator | [49–50](review/D70.pdf#page=49) |
| Separate divergence and curl identities | [50–51](review/D70.pdf#page=50) |
| Integration over time subsets and the next spatial test | [51–52](review/D70.pdf#page=51) |
| Constant frame, wave operator and disk formula | [53–54](review/D70.pdf#page=53) |
| Source jump and both wave signs | [54–55](review/D70.pdf#page=54) |
| Slice moments, tilt and the null cone obstruction | [56–57](review/D70.pdf#page=56) |
| Spatial recovery problem on the graph | [57](review/D70.pdf#page=57) |
| Recovery estimate and weighted boundary matrix | [58–59](review/D70.pdf#page=58) |
| Time row, tilt and subtraction in the frame | [59–61](review/D70.pdf#page=59) |
| Coordinate divergence and local square integrals | [61–63](review/D70.pdf#page=61) |
| Joint sum over time cells and dyadic scales | [63–64](review/D70.pdf#page=63) |
| Formulation of the projected estimate | [64](review/D70.pdf#page=64) |
| Projected principal estimate and variation of the partial frame | [65–66](review/D70.pdf#page=65) |
| Projection error and the joint square sum | [66–67](review/D70.pdf#page=66) |
| Evaluation in nine parameters and the fourth power bound | [68](review/D70.pdf#page=68) |
| Reduction to a fixed profile and the next trace estimate | [68–69](review/D70.pdf#page=68) |
| Trace bound, geometry of the input window and frozen frame | [70–71](review/D70.pdf#page=70) |
| Spatial moments, adjoint estimates and transverse part | [72–73](review/D70.pdf#page=72) |
| Exact band matching, wave error and residual to propagate | [73–74](review/D70.pdf#page=73) |
| Projected one-forms and the energy of the residual | [75](review/D70.pdf#page=75) |
| The Lorentz norm, closed cells and observation measures | [76](review/D70.pdf#page=76) |
| Parameter evaluation and the fourth mean counterexample | [77](review/D70.pdf#page=77) |
| Source subdivision, strict absorption and the proposed lower bound | [78](review/D70.pdf#page=78) |
| Exact waves, window mass and the optimal Lorentz index | [79](review/D70.pdf#page=79) |
| Smooth scalar evolution on the given graph | [80](review/D70.pdf#page=80) |
| The lower bound along a moving observer | [81](review/D70.pdf#page=81) |
| Projection on a narrow sector and the flat test | [82](review/D70.pdf#page=82) |
| Choice of signs and matching the exact Cauchy data | [83](review/D70.pdf#page=83) |
| The error in the distribution norm, real waves and grids | [84](review/D70.pdf#page=84) |
| The time face and the three reconstruction maps | [85](review/D70.pdf#page=85) |
| Increments of the coefficients and the commutator gain | [86–87](review/D70.pdf#page=86) |
| Unprojected energy and the order of time suprema | [88](review/D70.pdf#page=88) |
| Smooth realization at a prescribed frequency | [89](review/D70.pdf#page=89) |
| A temporal tilt and the test with a free field | [90](review/D70.pdf#page=90) |
| Sharpness on the actual Codazzi columns for every plane | [91–92](review/D70.pdf#page=91) |
| The two inverse maps and the next source estimate | [93](review/D70.pdf#page=93) |
| Codazzi source increments and the two frame slots | [94–95](review/D70.pdf#page=94) |
| The time row and the differentiated recurrence | [96–97](review/D70.pdf#page=96) |
| The retained tail and the alternative single-block estimate | [98–99](review/D70.pdf#page=98) |
| Sharp costs and compatible data on each plane | [100–101](review/D70.pdf#page=100) |
| Both cutoff levels, the Lorentzian skew part and the divergence | [102–103](review/D70.pdf#page=102) |
| Necessary frequency range and the next translation estimate | [104](review/D70.pdf#page=104) |
| Translations of the field and source, sum of the retained tail | [105–106](review/D70.pdf#page=105) |
| Changing the time rows and estimating each modified increment | [107–109](review/D70.pdf#page=107) |
| Slice regularity and control by the two endpoint times | [110–111](review/D70.pdf#page=110) |
| Moving displacements and the two sharpness statements | [112–113](review/D70.pdf#page=112) |
| Exact graphs, cubic divergence on the face and lower bounds | [114–116](review/D70.pdf#page=114) |
| Thin averages and the next chord estimate | [117](review/D70.pdf#page=117) |
| The chord on short windows and both endpoint derivatives | [118–120](review/D70.pdf#page=118) |
| Time means, temporal tilt and coverage | [121–122](review/D70.pdf#page=121) |
| Signed volume, mass quotient and sum over scales | [123–124](review/D70.pdf#page=123) |
| A necessary thickness for coverage in this frame | [125–126](review/D70.pdf#page=125) |
| Exact graphs attaining the chord and mass bounds | [127–129](review/D70.pdf#page=127) |
| Failure of the square mean with either endpoint retained | [130–131](review/D70.pdf#page=130) |
| Normalized averages and the next mass derivative | [132](review/D70.pdf#page=132) |
| Derivatives of the two masses, moving projection and volume | [133–135](review/D70.pdf#page=133) |
| Spatial cutoffs, successive differences and the high tail | [136–139](review/D70.pdf#page=136) |
| Sum over radii, local comparison and Sobolev weights | [140–142](review/D70.pdf#page=140) |
| Leading term on exact graphs and sharpness at one radius | [143–145](review/D70.pdf#page=143) |
| Logarithmic lower bound at one point on every plane | [146–147](review/D70.pdf#page=146) |
| Normalization and the next commutator estimate | [148](review/D70.pdf#page=148) |
| Commutator on a thin time interval and kernel in graph volume | [149–150](review/D70.pdf#page=149) |
| Spatial test of a time derivative | [151](review/D70.pdf#page=151) |
| Projected increments and the two endpoint values | [152–153](review/D70.pdf#page=152) |
| Time integration by parts and the sum over both frequencies | [154–155](review/D70.pdf#page=154) |
| Ordered frame, compatible data and sharpness of the absolute kernel | [156–158](review/D70.pdf#page=156) |
| Signed commutators on the graph, two scales and opposite signs | [159–162](review/D70.pdf#page=159) |
| Sharp powers and the next one-form estimate | [163](review/D70.pdf#page=163) |
| Full source, coframe correction and signed trace | [164–166](review/D70.pdf#page=164) |
| Variation of the mass and the mixed norm estimate | [167–170](review/D70.pdf#page=167) |
| Spatial curl, spatial columns of the divergence and their consequences | [171–174](review/D70.pdf#page=171) |
| Tests on exact graphs and the signed stress contraction | [175–179](review/D70.pdf#page=175) |
| Sharp powers and the next comparison at a time face | [180–181](review/D70.pdf#page=180) |
| Comparison at a face and the two midpoint norms | [182–183](review/D70.pdf#page=182) |
| Spatial tests of the flat system and the two rows of the chord | [184–186](review/D70.pdf#page=184) |
| Time Jacobian, quotient and the common correction | [187–191](review/D70.pdf#page=187) |
| Equality for the flat evolution and the stress norm | [192–193](review/D70.pdf#page=192) |
| Pure shift, individual entries and sharpness on tilted planes | [194–200](review/D70.pdf#page=194) |
| Horizontal plane, cubic residual and the fourth order stress test | [201–204](review/D70.pdf#page=201) |
| The next estimate from either face | [205](review/D70.pdf#page=205) |
| Propagation theorem, midpoint and choice of thickness | [206–208](review/D70.pdf#page=206) |
| Frequency weights, reconstruction, absorption and subdivision | [209–211](review/D70.pdf#page=209) |
| Norm of the same projection and the three flat modes | [212–213](review/D70.pdf#page=212) |
| Fixed profile, equations, spatial tail and stress of the sum | [214–218](review/D70.pdf#page=214) |
| Growth of the ordinary slope norm | [219–221](review/D70.pdf#page=219) |
| Sharpness tests on exact graphs | [222–223](review/D70.pdf#page=222) |
| Next estimate on the time grid | [224](review/D70.pdf#page=224) |
| Theorem 30.1, observation times and the cost of the errors | [225–226](review/D70.pdf#page=225) |
| Spatial tests, frame variation and the fixed profile estimate | [227–229](review/D70.pdf#page=227) |
| Conservative system and evolution with a frozen frame | [230–231](review/D70.pdf#page=230) |
| Comparison of the chords and matrix inversion on the output | [232–234](review/D70.pdf#page=232) |
| Return to coordinates and improved coefficient bounds | [235–236](review/D70.pdf#page=235) |
| Independent proof by the spatial test and parameter evaluation | [237–238](review/D70.pdf#page=237) |
| Proposition 30.2, sectors on a common ray and simultaneous lower bounds | [239–241](review/D70.pdf#page=239) |
| Exact evolution, graph norms, Lorentz levels and measures | [242–245](review/D70.pdf#page=242) |
| The next estimate from the initial slope | [246](review/D70.pdf#page=246) |
| Theorem 31.1 and the sequence on the interval of propagation | [247–248](review/D70.pdf#page=247) |
| Counting intervals, absorption of the time integral and the moving face | [249–251](review/D70.pdf#page=249) |
| Observation measures, power bounds and Lorentz indices | [252–254](review/D70.pdf#page=252) |
| Corollary 31.2, absolute sums and continuation estimate | [255](review/D70.pdf#page=255) |
| Sharp time powers and the lower endpoint logarithm on exact graphs | [256–257](review/D70.pdf#page=256) |
| Repeated concentrations and the limits of the interval count | [258–259](review/D70.pdf#page=258) |
| Smooth existence and the next energy estimate | [260](review/D70.pdf#page=260) |
| Theorem 32.1, symmetric system and energy with two cutoffs | [261–263](review/D70.pdf#page=261) |
| Outer commutator, products, local construction and residual | [264–267](review/D70.pdf#page=264) |
| Comparison below both cutoffs, limit and smooth uniqueness | [268–270](review/D70.pdf#page=268) |
| Restart at both faces and the height estimate | [271–272](review/D70.pdf#page=271) |
| Common interval for large cutoffs and Proposition 32.2 at positive orders | [273–275](review/D70.pdf#page=273) |
| The order zero commutator and the approximation in $X_0$ | [276–278](review/D70.pdf#page=276) |
| Sharp transition and tail tests, generation of a third harmonic | [279–280](review/D70.pdf#page=279) |
| Coordinate energy on tilted and horizontal planes | [281–284](review/D70.pdf#page=281) |
| Instantaneous growth and the covariant energy question | [285](review/D70.pdf#page=285) |
| Theorem 33.1, Codazzi commutation, signs and initial jets | [286–289](review/D70.pdf#page=286) |
| Frame contraction, spatial derivatives and product estimates | [290–293](review/D70.pdf#page=290) |
| Inhomogeneous recovery and normalization of the top derivative | [294–295](review/D70.pdf#page=294) |
| Spatial rays, translated balls and the homogeneous lower bound | [296–298](review/D70.pdf#page=296) |
| Positive energies, both time faces and the improved restart | [299–301](review/D70.pdf#page=299) |
| Exact tests of the cubic source and derivative slots | [302–304](review/D70.pdf#page=302) |
| Sharpness of the spatial recovery error | [305–306](review/D70.pdf#page=305) |
| Scalar waves and the differentiated chord | [307](review/D70.pdf#page=307) |
| Projected scalar waves and canonical traces | [308–309](review/D70.pdf#page=308) |
| The differentiated chord, projected normal and local source bounds | [310–314](review/D70.pdf#page=310) |
| Observations, commutators and choice of a single profile | [315–317](review/D70.pdf#page=315) |
| Spatial comparison and the two time averages | [318–319](review/D70.pdf#page=318) |
| The projected equation, compact time test and recovery identity | [320–322](review/D70.pdf#page=320) |
| Summing errors and observing the scalar | [323–324](review/D70.pdf#page=323) |
| Flat waves, pulses and coefficient tests | [325–327](review/D70.pdf#page=325) |
| Separate bounds on the wave and source | [328](review/D70.pdf#page=328) |
| Ordinary and Lorentz observations with separate bounds | [329–331](review/D70.pdf#page=329) |
| Bilinear current, homogeneous window and selected pulses | [332–334](review/D70.pdf#page=332) |
| Prescribed measures and the weighted comparison wave | [335–337](review/D70.pdf#page=335) |
| Weighted one-forms, scalar recovery and time ordering | [338–340](review/D70.pdf#page=338) |
| Positive ray kernel, Gaussian calculation and block tests | [341–343](review/D70.pdf#page=341) |
| Time cutoffs and transfer of flat tests to a given graph | [344–346](review/D70.pdf#page=344) |
| Lorentz grid bounds, amplitude truncation and annular traces | [347–349](review/D70.pdf#page=347) |
| Source slices, spatial splitting and amplitude summation | [350–352](review/D70.pdf#page=350) |
| Packing intervals, real packets and spatial costs | [353–355](review/D70.pdf#page=353) |
| Sharp Lorentz factor, sparse times and source exponents | [356–358](review/D70.pdf#page=356) |
| Propagation at intermediate orders | [359](review/D70.pdf#page=359) |
| Canonical propagation, shifted equations and energy | [360–362](review/D70.pdf#page=360) |
| Terminal tests, interpolation, velocity and completion | [363–366](review/D70.pdf#page=363) |
| Distributional traces from the height and separation by tests | [367–369](review/D70.pdf#page=367) |
| Half-order bounds, one frequency and the interval count | [370–373](review/D70.pdf#page=370) |
| Input sum, mixed norms and transition at one wavelength | [374–376](review/D70.pdf#page=374) |
| Spatial square sum and its dual | [377–378](review/D70.pdf#page=377) |
| Sharp time powers, frequency bounds and flat dilation | [379–381](review/D70.pdf#page=379) |
| Duality on a fixed set and the moving source interval | [382–383](review/D70.pdf#page=382) |
| Retarded estimates, fixed source intervals and variation | [384–386](review/D70.pdf#page=384) |
| Source subdivision, moving limit and both frequency sums | [387–389](review/D70.pdf#page=387) |
| Mixed powers, completion and uniqueness from one trace | [390–391](review/D70.pdf#page=390) |
| Sharp state variation and the endpoint inside the fourth norm | [392–394](review/D70.pdf#page=392) |
| Traces at interval scale and the adjusted momentum | [395–396](review/D70.pdf#page=395) |
| Sharp compact sources and coincident frequency tests | [397–398](review/D70.pdf#page=397) |
| Formulation of the Jacobi problem | [399](review/D70.pdf#page=399) |
| Half-order Jacobi theorem and the two linearizations | [400–402](review/D70.pdf#page=400) |
| Tilted null wave, momenta and scaled trace maps | [403–405](review/D70.pdf#page=403) |
| The second form, source exponents and absolute product test | [406–409](review/D70.pdf#page=406) |
| Smooth construction, uniform estimates and completion | [410–412](review/D70.pdf#page=410) |
| Uniqueness on the whole interval and recovery at scale h | [413–414](review/D70.pdf#page=413) |
| Crossing null profiles, signed jets and sharp time powers | [415–418](review/D70.pdf#page=415) |
| Varying the background along a segment of data | [419](review/D70.pdf#page=419) |
| Smooth stability and ordinary variation | [420–421](review/D70.pdf#page=420) |
| Averaged derivative, quotient energy and quadratic remainder | [422–424](review/D70.pdf#page=422) |
| Integration of the variations and scaled estimates | [425–426](review/D70.pdf#page=425) |
| One sequence for all intervals and the projected source | [427–428](review/D70.pdf#page=427) |
| Trace maps, fourth norm and parameter integration | [429–431](review/D70.pdf#page=429) |
| Exact pairs at a prescribed time and sharp lower bounds | [432–433](review/D70.pdf#page=432) |
| Time sets and the question of other trace orders | [434–435](review/D70.pdf#page=434) |
| Theorem 40.1, one projected source, time ordering and pulse test | [436–439](review/D70.pdf#page=436) |
| Raising the form indices and choosing two fourth norms | [440–443](review/D70.pdf#page=440) |
| One summable sequence, weighted estimates and the triangular sum | [444–446](review/D70.pdf#page=444) |
| Absolute product test and propagation on every subinterval | [447–448](review/D70.pdf#page=447) |
| Error at orders zero and one, free height and symplectic duality | [449–451](review/D70.pdf#page=449) |
| Low and high sources in the endpoint fourth norms | [452–453](review/D70.pdf#page=452) |
| Nonzero mean of the momentum and the sharp logarithm | [454–455](review/D70.pdf#page=454) |
| Exact crossing test for one projected source at the transition | [456–457](review/D70.pdf#page=456) |
| The height alone, the low momentum and the nested cutoff test | [458–461](review/D70.pdf#page=458) |
| Return to the ordinary trace orders | [462](review/D70.pdf#page=462) |
| Ordinary traces and a forced estimate for the normal equation | [463–464](review/D70.pdf#page=463) |
| The free gradient and projected density, both orientations | [465–466](review/D70.pdf#page=465) |
| Signed normal cancellation and a mixed derivative test | [467–468](review/D70.pdf#page=467) |
| Graph sequence and the time derivatives of the truncated normal | [469–470](review/D70.pdf#page=469) |
| The inverse on ordinary traces and the four limiting products | [471–472](review/D70.pdf#page=471) |
| Normalized commutator, absorption and observation of the correction | [473–475](review/D70.pdf#page=473) |
| Duality at scale $\tau$, forced test and change of state | [476–478](review/D70.pdf#page=476) |
| The data segment, orthogonal input split and sequence norms | [479–481](review/D70.pdf#page=479) |
| Comparison from any time and the sharp single-band power | [482–483](review/D70.pdf#page=482) |
| The unprojected height and the sharp logarithm | [484–485](review/D70.pdf#page=484) |
| Ordinary velocity, conserved momentum and signed time average | [486–487](review/D70.pdf#page=486) |
| Current product, absorption and the range of trace orders | [488–489](review/D70.pdf#page=488) |
| Necessary trace orders and the reduction on a tilted plane | [490–491](review/D70.pdf#page=490) |
| Shrinking disks and ordinary Sobolev tests | [492–493](review/D70.pdf#page=492) |
| Both characteristic families and the error over a fixed time | [494–495](review/D70.pdf#page=494) |
| A smooth velocity difference and the high output | [496–497](review/D70.pdf#page=496) |
| Mean velocity from oscillatory data at a prescribed time | [498–499](review/D70.pdf#page=498) |
| Uniform continuity, Hölder bounds and the four-data test | [500–501](review/D70.pdf#page=500) |
| Higher order estimate for smooth truncations | [502](review/D70.pdf#page=502) |
| Higher spacetime bounds and the commuted one-forms | [503–504](review/D70.pdf#page=503) |
| Interval count and graph coefficients | [505–506](review/D70.pdf#page=505) |
| Homogeneous product and output commutator | [507–508](review/D70.pdf#page=507) |
| Observation measures and saturation on short intervals | [509–510](review/D70.pdf#page=509) |
| Common norms and truncation tails | [511–512](review/D70.pdf#page=511) |
| Low and high outputs of a smooth difference | [513–514](review/D70.pdf#page=513) |
| Summation at each output and the fixed-data weight | [515–516](review/D70.pdf#page=515) |
| Uniform family and comparison of velocities | [517–518](review/D70.pdf#page=517) |
| Mass estimate, absorption and the limit problem | [519–520](review/D70.pdf#page=519) |
| Continuous extension and ordinary comparison at low outputs | [521–522](review/D70.pdf#page=521) |
| Modulus at a datum and independence of approximation | [523–524](review/D70.pdf#page=523) |
| A common interval weight and comparison along a segment | [525–526](review/D70.pdf#page=525) |
| Compact families, slope orders and the spatial frame | [527–528](review/D70.pdf#page=527) |
| Spatial derivatives of coefficients and composition | [529–530](review/D70.pdf#page=529) |
| Product estimates and the acceleration | [531–532](review/D70.pdf#page=531) |
| Conserved current, geometry and the full frame derivative | [533–534](review/D70.pdf#page=533) |
| Connection matrices and comparison at the limit | [535–536](review/D70.pdf#page=535) |
| Restart from any admissible slice and the uniqueness problem | [537](review/D70.pdf#page=537) |
| Distributional comparison and the inverse momentum | [538–539](review/D70.pdf#page=538) |
| Spatial composition and scaled multipliers | [540–541](review/D70.pdf#page=540) |
| Canonical traces and the local step | [542–543](review/D70.pdf#page=542) |
| Splitting the momentum and transport to a common time | [544–545](review/D70.pdf#page=544) |
| Uniqueness and simultaneous observations with a source | [546–547](review/D70.pdf#page=546) |
| Piecewise ordinary pairs and the limit over partitions | [548–549](review/D70.pdf#page=548) |
| Necessary source order and the cost on a horizontal plane | [550–551](review/D70.pdf#page=550) |
| Momentum interpolation and two velocity multiplier bounds | [552–553](review/D70.pdf#page=552) |
| A pulse with mean zero leading term and its velocity | [554–555](review/D70.pdf#page=554) |
| Dependence on the plane and expansion of inverse velocity | [556–557](review/D70.pdf#page=556) |
| Spatial tilt and a smooth exact graph for the same data | [558–559](review/D70.pdf#page=558) |
| Uniform lower bound and the physical trace question | [560–561](review/D70.pdf#page=560) |
| Physical traces, monotonicity and the solved equation | [562–564](review/D70.pdf#page=562) |
| Uniform spatial products and the Hardy estimate | [565–567](review/D70.pdf#page=565) |
| Time faces, common modulus and the upper endpoint test | [568–569](review/D70.pdf#page=568) |
| Absolute momentum, propagation and measure traces | [570–572](review/D70.pdf#page=570) |
| Size of the contact set on each slice | [573](review/D70.pdf#page=573) |
| Two trace examples and the change of variables | [574–576](review/D70.pdf#page=574) |
| Singular momentum at a face with strong ordinary convergence | [577–579](review/D70.pdf#page=577) |
| Interior contact and loss of strong top continuity | [580–582](review/D70.pdf#page=580) |
| The question of flux on a moving boundary | [583](review/D70.pdf#page=583) |
| Smooth comparison, signed balance and null frame | [584–587](review/D70.pdf#page=584) |
| Velocity ellipse, optimal speeds and exact fronts | [588–589](review/D70.pdf#page=588) |
| Exact support on a plane, disk formula and localized remainder | [590–593](review/D70.pdf#page=590) |
| Conservation laws, contact criterion and exact degeneration | [594–597](review/D70.pdf#page=594) |
| Relative current, lower bound and velocity of its flux | [598–600](review/D70.pdf#page=598) |
| Evolution of both rows and the quadratic error | [601–602](review/D70.pdf#page=601) |
| Fourth order side error and sharpness on two planes | [603–604](review/D70.pdf#page=603) |
| Comparison with a regular reference and the spatial modulus | [605–607](review/D70.pdf#page=605) |
| Inward displacement and first exit | [608–609](review/D70.pdf#page=608) |
| Obstructions for smooth and rough exact waves | [610–611](review/D70.pdf#page=610) |
| The next comparison for small physical data | [612](review/D70.pdf#page=612) |
| The physical flow, current, ordinary traces and scale | [613–616](review/D70.pdf#page=613) |
| Restart and mixed norms with a nonzero shift | [617–618](review/D70.pdf#page=617) |
| Varying the plane, acceleration test and joint top continuity | [619–621](review/D70.pdf#page=619) |
| Closed causal base and propagation of a discrepancy | [622–623](review/D70.pdf#page=622) |
| Timelike displacement by the frame and the time integral | [624–626](review/D70.pdf#page=624) |
| Closed base, characteristic sides and Hausdorff stability | [627–629](review/D70.pdf#page=627) |
| Smallest uniform determining set and sharp directional excess | [630–632](review/D70.pdf#page=630) |
| Local stability and restriction at negative orders | [633–634](review/D70.pdf#page=633) |
| Two-sided low frequency comparison and the moment test | [635–637](review/D70.pdf#page=635) |
| Separate input norms, transition and sharp time powers | [638–639](review/D70.pdf#page=638) |
| The question of comparison with an interior equation | [640](review/D70.pdf#page=640) |
| Interior comparison and the source on moving sets | [641–642](review/D70.pdf#page=641) |
| Momentum, spatial multipliers and the two cutoff calculation | [643–646](review/D70.pdf#page=643) |
| Short step expansion and the variation formula | [647–649](review/D70.pdf#page=647) |
| Converse and a singular time derivative | [650–652](review/D70.pdf#page=650) |
| Transport to a common time on shrinking balls | [653](review/D70.pdf#page=653) |
| Causal bases, openness and compact families | [654–656](review/D70.pdf#page=654) |
| Mixed estimates, summation and change of initial data | [657–659](review/D70.pdf#page=657) |
| Exact comparison on one causal past | [660](review/D70.pdf#page=660) |
| Sharp powers and source support | [661–662](review/D70.pdf#page=661) |
| The question of small extensions of a local graph | [663](review/D70.pdf#page=663) |
| Local representation, the slice estimate and the height cutoff | [664–666](review/D70.pdf#page=664) |
| Homogeneous scaling, time variation and spatial averages | [667–669](review/D70.pdf#page=667) |
| The scaled equation, strong traces and optimal radius power | [670–672](review/D70.pdf#page=670) |
| Comparison on shrinking balls, sharp speed and missing domains | [673–674](review/D70.pdf#page=673) |
| One local causal past, the earlier center and closed base | [675–677](review/D70.pdf#page=675) |
| Paths of disagreement and characteristic moving boundaries | [678–679](review/D70.pdf#page=678) |
| Higher regularity and a causal path of singular points | [680–682](review/D70.pdf#page=680) |
| Exclusion of contact and a necessary size on an earlier slice | [683–684](review/D70.pdf#page=683) |
| The next estimate on the full initial slice | [685](review/D70.pdf#page=685) |
| Square sum and the choice of an affine plane | [686–687](review/D70.pdf#page=686) |
| Localization, synthesis and the two input frequency ranges | [688–690](review/D70.pdf#page=688) |
| Recovery on interior balls and a local estimate | [691–692](review/D70.pdf#page=691) |
| Point sampling, the endpoint logarithm and tests of the powers | [693–695](review/D70.pdf#page=693) |
| Affine samples, reconstruction, time suprema and physical units | [696–699](review/D70.pdf#page=696) |
| Lifespan from local data and a common timelike margin | [700–702](review/D70.pdf#page=700) |
| Agreement on overlaps, synthesis and estimates for derivatives | [703–705](review/D70.pdf#page=703) |
| Uniqueness, continuity for general data and Theorem 1.1 | [706–708](review/D70.pdf#page=706) |
| Propagation of the local norms from any time slice | [709–710](review/D70.pdf#page=709) |
| The next comparison for distinct data | [711](review/D70.pdf#page=711) |
| Comparison for general data and the two averaging tests | [712–713](review/D70.pdf#page=712) |
| A common plane, both time halves and separated planes | [714–716](review/D70.pdf#page=714) |
| Summation, physical powers and the ordinary mixed norms | [717–719](review/D70.pdf#page=717) |
| Concentration, inadmissible midpoints and sharp time powers | [720–721](review/D70.pdf#page=720) |
| Ordinary stability and the single graph derivative bound | [722–724](review/D70.pdf#page=722) |
| Low frequency tests, momentum and the two time faces | [725–727](review/D70.pdf#page=725) |
| Projection after multiplication and the original Cauchy norms | [728–729](review/D70.pdf#page=728) |
| Sharpness of the increment bound on oscillating disks | [730–733](review/D70.pdf#page=730) |
| A change of mean, the logarithmic loss and remaining orders | [734–735](review/D70.pdf#page=734) |
| Varying radii, dyadic packing and the homogeneous derivative | [736–740](review/D70.pdf#page=736) |
| Sharp ordinary comparison, uniform unit estimates and momentum | [741–743](review/D70.pdf#page=741) |
| The increment, translated coefficients and weighted tests | [744–747](review/D70.pdf#page=744) |
| Subtraction, the conservation law and physical scaling | [748–750](review/D70.pdf#page=748) |
| Matching lower bound, homogeneous limit and velocity decomposition | [751–753](review/D70.pdf#page=751) |
| The full oscillating disk and the three frequency ranges | [754–756](review/D70.pdf#page=754) |
| Sharp conversion on one time slice in both directions | [757–758](review/D70.pdf#page=757) |
| Which second data propagate at order zero? | [759](review/D70.pdf#page=759) |
| Local classification, the coordinate currents and compact support | [760–762](review/D70.pdf#page=760) |
| Correcting the integral and varying the momentum | [763–764](review/D70.pdf#page=763) |
| Solving the equations for the density and the radial obstruction | [765–766](review/D70.pdf#page=765) |
| Sufficiency and the logarithmic loss for other second data | [767–768](review/D70.pdf#page=767) |
| Comparison between two times, range and unit estimates | [769–772](review/D70.pdf#page=769) |
| The weighted products, subtraction and the physical norms | [773–776](review/D70.pdf#page=773) |
| Classification for all timelike slopes and a degenerate state | [777–778](review/D70.pdf#page=777) |
| Testing all amplitudes and sharpness in physical variables | [779–780](review/D70.pdf#page=779) |
| Short time bound and the remaining power of the length | [781–783](review/D70.pdf#page=781) |

The [D69 snapshot](review/D69.pdf), [reader](review/D69.html)
and [TeX](review/D69.tex) preserve the first fifty-six sections.
Their starting pages in D70 agree with D69.

The [D68 snapshot](review/D68.pdf), [reader](review/D68.html)
and [TeX](review/D68.tex) preserve the first fifty-four sections.
Their starting pages in D69 agree with D68.

The [D67 snapshot](review/D67.pdf), [reader](review/D67.html)
and [TeX](review/D67.tex) preserve the first fifty-two sections.
Their starting pages in D68 agree with D67.

The [D66 snapshot](review/D66.pdf), [reader](review/D66.html)
and [TeX](review/D66.tex) preserve the first fifty sections.
Their starting pages in D67 agree with D66.

The [D65 snapshot](review/D65.pdf), [reader](review/D65.html)
and [TeX](review/D65.tex) preserve the first forty-nine sections.
Their starting pages in D66 agree with D65.

The [D64 snapshot](review/D64.pdf), [reader](review/D64.html)
and [TeX](review/D64.tex) preserve the first forty-eight sections.
Their starting pages in D65 agree with D64.

The [D63 snapshot](review/D63.pdf), [reader](review/D63.html)
and [TeX](review/D63.tex) preserve the first forty-seven sections.
Their starting pages in D64 agree with D63.

The [D62 snapshot](review/D62.pdf), [reader](review/D62.html)
and [TeX](review/D62.tex) preserve the first forty-six sections.
Their starting pages in D63 agree with D62.

The [D61 snapshot](review/D61.pdf), [reader](review/D61.html)
and [TeX](review/D61.tex) preserve the first forty-five sections.
Their starting pages in D62 agree with D61.

The [D60 snapshot](review/D60.pdf), [reader](review/D60.html)
and [TeX](review/D60.tex) preserve the first forty-four sections.
Their starting pages in D61 agree with D60.

The [D59 snapshot](review/D59.pdf), [reader](review/D59.html)
and [TeX](review/D59.tex) preserve the first forty-three sections.
Their starting pages in D60 agree with D59.

The [D58 snapshot](review/D58.pdf), [reader](review/D58.html)
and [TeX](review/D58.tex) preserve the first forty-two sections.
Their starting pages in D59 agree with D58.

The [D57 snapshot](review/D57.pdf), [reader](review/D57.html)
and [TeX](review/D57.tex) preserve the first forty-one sections.
Their starting pages in D58 agree with D57.

The [D56 snapshot](review/D56.pdf), [reader](review/D56.html)
and [TeX](review/D56.tex) preserve the first forty sections.
Their starting pages in D57 agree with D56.

The [D55 snapshot](review/D55.pdf), [reader](review/D55.html)
and [TeX](review/D55.tex) preserve the first thirty-nine sections.
Their starting pages in D56 agree with D55.

The [D54 snapshot](review/D54.pdf), [reader](review/D54.html)
and [TeX](review/D54.tex) preserve the first thirty-eight sections.
Their starting pages in D55 agree with D54.

The [D53 snapshot](review/D53.pdf), [reader](review/D53.html)
and [TeX](review/D53.tex) preserve the first thirty-seven sections.
Their starting pages in D54 agree with D53.

The [D52 snapshot](review/D52.pdf), [reader](review/D52.html)
and [TeX](review/D52.tex) preserve the first thirty-six sections.
Their starting pages in D53 agree with D52.

The [D51 snapshot](review/D51.pdf), [reader](review/D51.html)
and [TeX](review/D51.tex) preserve the first thirty-five sections.
Their starting pages in D52 agree with D51.

The [D50 snapshot](review/D50.pdf), [reader](review/D50.html)
and [TeX](review/D50.tex) preserve the first thirty-four sections.
Their starting pages in D51 agree with D50.

The [D49 snapshot](review/D49.pdf), [reader](review/D49.html)
and [TeX](review/D49.tex) preserve the first thirty-three sections.
Their starting pages in D50 agree with D49.

The [D48 snapshot](review/D48.pdf), [reader](review/D48.html)
and [TeX](review/D48.tex) preserve the first thirty-two sections.
Their starting pages in D49 agree with D48.

The [D47 snapshot](review/D47.pdf), [reader](review/D47.html)
and [TeX](review/D47.tex) preserve the first thirty-one sections.
Their starting pages in D48 agree with D47.

The [D46 snapshot](review/D46.pdf), [reader](review/D46.html)
and [TeX](review/D46.tex) preserve the first thirty sections.
Their starting pages in D47 agree with D46.

The [D45 snapshot](review/D45.pdf), [reader](review/D45.html)
and [TeX](review/D45.tex) preserve the first twenty-nine sections.
The contents in D46 occupy three pages. All earlier sections and
subsections start one page later than in D45.

The [D44 snapshot](review/D44.pdf), [reader](review/D44.html)
and [TeX](review/D44.tex) preserve the first twenty-eight sections.
Their starting pages in D45 agree with D44.

The [D43 snapshot](review/D43.pdf), [reader](review/D43.html)
and [TeX](review/D43.tex) preserve the first twenty-seven sections.
Their starting pages in D44 agree with D43.

The [D42 snapshot](review/D42.pdf), [reader](review/D42.html)
and [TeX](review/D42.tex) preserve the first twenty-six sections.
Their starting pages in D43 agree with D42.

The [D41 snapshot](review/D41.pdf), [reader](review/D41.html)
and [TeX](review/D41.tex) preserve the first twenty-five sections.
Their starting pages in D42 agree with D41.

The [D40 snapshot](review/D40.pdf), [reader](review/D40.html)
and [TeX](review/D40.tex) preserve the first twenty-four sections.
Their starting pages in D41 agree with D40.

The [D39 snapshot](review/D39.pdf), [reader](review/D39.html)
and [TeX](review/D39.tex) preserve the first twenty-three sections.
Their starting pages in D40 agree with D39.

The [D38 snapshot](review/D38.pdf), [reader](review/D38.html)
and [TeX](review/D38.tex) preserve the first twenty-two sections.
In D39 the linked contents occupy two pages. The starts of §§1–22
are one page later than in D38. Earlier audits use their original copies.

The [D37 snapshot](review/D37.pdf), [reader](review/D37.html)
and [TeX](review/D37.tex) preserve the first twenty-one sections.

The [D36 snapshot](review/D36.pdf), [reader](review/D36.html)
and [TeX](review/D36.tex) preserve the first twenty sections.

The [D35 snapshot](review/D35.pdf), [reader](review/D35.html)
and [TeX](review/D35.tex) preserve the first nineteen sections.

The [D34 snapshot](review/D34.pdf), [reader](review/D34.html)
and [TeX](review/D34.tex) preserve the first eighteen sections.

The [band supplement](review/D34-tests.pdf) tests the quadratic
time tilt and both inverse powers in the trace bound. It computes
the [cost of simultaneous matching](review/D34-tests.pdf#page=5)
on a smooth family of tilted graphs. See the [reader](review/D34-tests.html),
[TeX](review/D34-tests.tex) and [calculation](work/D34-tests.md).

The [D33 snapshot](review/D33.pdf), [reader](review/D33.html)
and [TeX](review/D33.tex) preserve the first seventeen sections.

The [density supplement](review/D33-tests.pdf) tests the choice
of the outside density on smooth exact tilted graphs. Its
[last page](review/D33-tests.pdf#page=4) isolates the two bounds
which survive the change. See the [reader](review/D33-tests.html),
[TeX](review/D33-tests.tex) and [calculation](work/D33-tests.md).

The [D32 snapshot](review/D32.pdf), [reader](review/D32.html)
and [TeX](review/D32.tex) preserve the first sixteen sections.

The [D31 snapshot](review/D31.pdf), [reader](review/D31.html)
and [TeX](review/D31.tex) preserve the first fifteen sections.

The [D30 snapshot](review/D30.pdf), [reader](review/D30.html)
and [TeX](review/D30.tex) preserve the first fourteen sections.

The [concentration supplement](review/D30-tests.pdf) tests the two
endpoint coefficients of the commutator on smooth exact solutions.
See its [reader](review/D30-tests.html), [TeX](review/D30-tests.tex)
and [calculation](work/D30-tests.md).

The [D29 snapshot](review/D29.pdf), [reader](review/D29.html)
and [TeX](review/D29.tex) preserve the first thirteen sections.

The [D28 snapshot](review/D28.pdf), [reader](review/D28.html)
and [TeX](review/D28.tex) preserve the first twelve sections.

The [D27 snapshot](review/D27.pdf), [reader](review/D27.html)
and [TeX](review/D27.tex) preserve the first ten sections.

The [D26 snapshot](review/D26.pdf), [reader](review/D26.html)
and [TeX](review/D26.tex) preserve the first seven sections.

The [D25 snapshot](review/D25.pdf), [reader](review/D25.html)
and [TeX](review/D25.tex) preserve the first four sections as
originally reviewed.

The [derivative supplement](review/D25-orders.pdf) gives the
sharp integer order for general paired amplitudes. See its
[offline reader](review/D25-orders.html), [source](review/D25-orders.tex)
and [calculation](work/D25-orders.md).

## Earlier review guides

The [original notes](review/D01-D04.pdf), their
[offline reader](review/D01-D04.html) and
[LaTeX source](review/D01-D04.tex) remain available.

| Complete review guide | Pages |
|---|---|
| General data, assembly and continuity | [1–4](review/D01-D04.pdf#page=1) |
| Graph coordinates and norms | [5–6](review/D01-D04.pdf#page=5) |
| Scalar comparison and the fixed-time estimate | [7–14](review/D01-D04.pdf#page=7) |
| One-form estimate and reconstruction | [15–25](review/D01-D04.pdf#page=15) |
| Propagation from the data and smooth construction | [26–34](review/D01-D04.pdf#page=26) |
| Scalar estimate, Jacobi equation and small flow | [35–47](review/D01-D04.pdf#page=35) |
| Physical speed and comparison for rough solutions | [48–55](review/D01-D04.pdf#page=48) |
| Half-order stability between arbitrary data | [56–57](review/D01-D04.pdf#page=56) |

## Individual notes

The [D24 guide](review/D24.pdf) connects the estimates on smooth
graphs to the physical Cauchy problem. See the [offline reader](review/D24.html),
[LaTeX source](review/D24.tex) and [audit](work/D24-audit.md).

| D24 review guide | Pages |
|---|---|
| Theorem, comparison class and stability | [1–2](review/D24.pdf#page=1) |
| Corrected phase, operator bound and one-forms | [3–7](review/D24.pdf#page=3) |
| Propagation, strict improvement and smooth existence | [8–11](review/D24.pdf#page=8) |
| Scalar waves, forcing and vertical variation | [12–15](review/D24.pdf#page=12) |
| Top convergence and physical comparison | [16–20](review/D24.pdf#page=16) |
| General data, continuity and scaled stability | [21–23](review/D24.pdf#page=21) |
| Separate unscaled estimate | [24–25](review/D24.pdf#page=24) |
| Graph conventions | [26–27](review/D24.pdf#page=26) |

The [D23 review copy](review/D23.pdf) treats stability of two general
solutions. [Page 33](review/D23.pdf#page=33) collects the uniform
estimate in ordinary norms. See the [offline reader](review/D23.html),
[LaTeX source](review/D23.tex) and [audit](work/D23-audit.md).

| D23 review guide | Pages |
|---|---|
| Physical estimate and the two kinds of cells | [1–4](review/D23.pdf#page=1) |
| Frequency estimates and summation | [5–8](review/D23.pdf#page=5) |
| Mixed norms, sharp powers and the point sample | [9–12](review/D23.pdf#page=9) |
| A common bound for the second forms | [13–16](review/D23.pdf#page=13) |
| Besov endpoints and logarithmic bounds | [17–21](review/D23.pdf#page=17) |
| Restriction to shrinking balls | [22–26](review/D23.pdf#page=22) |
| Ordinary norms, momentum and the two time faces | [27–34](review/D23.pdf#page=27) |
| Graph conventions | [35–36](review/D23.pdf#page=35) |

The [D22 review copy](review/D22.pdf) assembles the general-data
Cauchy problem for every real $s\ge7/3$ under the preceding
estimates. The first eight pages give the theorem and construction.
The rest addresses continuation, sharpness of the lifespan power,
bounds for the slope and dependence on one smoother datum.
See the [offline reader](review/D22.html),
[LaTeX source](review/D22.tex) and [audit](work/D22-audit.md).

| D22 review guide | Pages |
|---|---|
| The conditional theorem and data estimates | [1–4](review/D22.pdf#page=1) |
| Assembly and top-order continuity | [5–8](review/D22.pdf#page=5) |
| Continuation, concentration and lifespan power | [9–13](review/D22.pdf#page=9) |
| Selecting and counting the scales | [14–17](review/D22.pdf#page=14) |
| Physical geometric bounds and relative energy | [18–21](review/D22.pdf#page=18) |
| Time increments and optimal frequency powers | [22–27](review/D22.pdf#page=22) |
| Comparison with one smoother datum and sharpness | [28–34](review/D22.pdf#page=28) |
| Graph conventions | [35–36](review/D22.pdf#page=35) |

The [D21 review copy](review/D21.pdf) derives physical speed
one and the causal domain of the first graph for bounded
ordinary traces. The reference graph must remain strictly
timelike. The last part gives explicit solutions reaching
$Q=0$ and determines their Sobolev regularity. See the
[offline reader](review/D21.html), [LaTeX source](review/D21.tex)
and [audit](work/D21-audit.md).

| D21 review guide | Pages |
|---|---|
| Statement, smooth side flux and sharp speed | [1–4](review/D21.pdf#page=1) |
| Physical charts and stability on balls | [5–8](review/D21.pdf#page=5) |
| Weak traces, acceleration and momentum | [9–12](review/D21.pdf#page=9) |
| Direct comparison and local residual estimate | [13–17](review/D21.pdf#page=13) |
| Uniform localization and exact radius | [18–20](review/D21.pdf#page=18) |
| Causal paths on the first graph | [21–22](review/D21.pdf#page=21) |
| Explicit contact from smooth data | [23–26](review/D21.pdf#page=23) |
| Sharp trace threshold for the examples | [27–28](review/D21.pdf#page=27) |
| Graph conventions | [29–30](review/D21.pdf#page=29) |

The [D20 review copy](review/D20.pdf) proves uniqueness among
distributional timelike graphs with continuous ordinary
$H^{7/3}\times H^{4/3}$ traces near one fixed plane, conditional
on the earlier estimates. It includes stability with a source
and sharp bounds for the acceleration error on a single slice.
The quickest route through uniqueness is [pages 1–4](review/D20.pdf#page=1)
followed by [page 26](review/D20.pdf#page=26).
See the [offline reader](review/D20.html), [LaTeX source](review/D20.tex)
and [audit](work/D20-audit.md).

| D20 review guide | Pages |
|---|---|
| Ordinary traces and inversion of the momentum | [1–4](review/D20.pdf#page=1) |
| Spatial truncation and low outputs | [5–8](review/D20.pdf#page=5) |
| Comparison at a terminal time and uniqueness | [9–12](review/D20.pdf#page=9) |
| Bounded traces and a divergence source | [13–17](review/D20.pdf#page=13) |
| Tilt and the order-zero estimate | [18–20](review/D20.pdf#page=18) |
| Sharp tests and the propagated error | [21–25](review/D20.pdf#page=21) |
| Direct restart proof | [26](review/D20.pdf#page=26) |
| Graph conventions | [27–28](review/D20.pdf#page=27) |

The [D19 review copy](review/D19.pdf) constructs the flow near
one fixed plane for every real $s\ge7/3$, subject to the preceding
smooth estimates. It proves strong convergence of the second form
and describes pointwise continuity in the top norm. See the
[offline reader](review/D19.html), [LaTeX source](review/D19.tex)
and [audit](work/D19-audit.md).

| D19 review guide | Pages |
|---|---|
| Statement and direct check of the velocity | [1–3](review/D19.pdf#page=1) |
| Conserved momentum and endpoint estimates | [4–7](review/D19.pdf#page=4) |
| Dispersion of the commuted one-forms | [8–11](review/D19.pdf#page=8) |
| Summation, construction and continuity | [12–15](review/D19.pdf#page=12) |
| Frame, second form and acceleration | [16–19](review/D19.pdf#page=16) |
| Stability and moduli of continuity | [20–22](review/D19.pdf#page=20) |
| Exact examples and generic rough data | [23–25](review/D19.pdf#page=23) |
| Graph conventions | [26–27](review/D19.pdf#page=26) |

The [D18 review copy](review/D18.pdf) proves smooth stability
on a segment of data in a fixed chart, with sharp interval
powers. The final two sections give obstructions to uniform
continuity and Fréchet differentiability at top order.
See the [offline reader](review/D18.html), [LaTeX source](review/D18.tex)
and [audit](work/D18-audit.md).

| D18 review guide | Pages |
|---|---|
| Statement, quotient and signed residual | [1–3](review/D18.pdf#page=1) |
| Differentiation, integration and stability | [4–6](review/D18.pdf#page=4) |
| Vertical trace and fourth norm | [7–9](review/D18.pdf#page=7) |
| Exact graphs and sharp interval powers | [10–12](review/D18.pdf#page=10) |
| The two frequencies in the potential | [13–16](review/D18.pdf#page=13) |
| Endpoint summation and energy orders | [17–20](review/D18.pdf#page=17) |
| Product tests and necessary trace range | [21–25](review/D18.pdf#page=21) |
| Uniform continuity and Fréchet differentiability | [26–27](review/D18.pdf#page=26) |
| Graph conventions | [28–29](review/D18.pdf#page=28) |

The [D17 review copy](review/D17.pdf) compares a normal Jacobi
field with the free scalar wave with matching data on a given
smooth graph. The time powers are sharp for the signed equation.
See the [offline reader](review/D17.html), [LaTeX source](review/D17.tex)
and [audit](work/D17-audit.md).

| D17 review guide | Pages |
|---|---|
| Vertical linearization, normal field and sign | [1–4](review/D17.pdf#page=1) |
| Cauchy data and symplectic pairing | [5–7](review/D17.pdf#page=5) |
| Potential estimates and the two spacetime pairs | [8–10](review/D17.pdf#page=8) |
| Absorption, completion and uniqueness | [11–13](review/D17.pdf#page=11) |
| Sharp errors on exact graphs | [14–18](review/D17.pdf#page=14) |
| Limits of the absolute product estimate | [19–20](review/D17.pdf#page=19) |
| Nearby trace orders and frequency summation | [21–25](review/D17.pdf#page=21) |
| Graph conventions | [26–27](review/D17.pdf#page=26) |

The [D16 review copy](review/D16.pdf) gives the scalar
estimate at half a derivative, with sharp time powers
for free and forced waves. The last part recovers the
canonical trace of a distributional scalar solution from
its height. See the [offline reader](review/D16.html),
[LaTeX source](review/D16.tex) and [audit](work/D16-audit.md).

| D16 review guide | Pages |
|---|---|
| Canonical equations, shift and two energy orders | [1–4](review/D16.pdf#page=1) |
| Spatial square sums, free propagation and time gains | [5–7](review/D16.pdf#page=5) |
| Dual forcing and the retarded integral | [8–10](review/D16.pdf#page=8) |
| Completion and weak uniqueness | [11–12](review/D16.pdf#page=11) |
| Sharp powers on the plane | [13–14](review/D16.pdf#page=13) |
| Trace recovery and divergence sources | [15–18](review/D16.pdf#page=15) |
| Graph conventions | [19–20](review/D16.pdf#page=19) |

The [D15 review copy](review/D15.pdf) derives the order zero
scalar estimate from D10. Two proofs give bounds through
both time faces. The last part determines the optimal
dependence on forcing and the observation measure.
See the [offline reader](review/D15.html), [LaTeX source](review/D15.tex)
and [audit](work/D15-audit.md).

| D15 review guide | Pages |
|---|---|
| Scalar estimate, chord derivatives and one-form source | [1–4](review/D15.pdf#page=1) |
| Disk recovery, signed jump and profile expansion | [5–7](review/D15.pdf#page=5) |
| One fixed profile and the signed time average | [8–10](review/D15.pdf#page=8) |
| Optimal window count, pulse tests and limits of the pairing | [11–14](review/D15.pdf#page=11) |
| Graph conventions | [15–16](review/D15.pdf#page=15) |

The [D14 review copy](review/D14.pdf) gives a common smooth
lifespan under the estimates of D13. The second proof uses
covariant derivatives of the second fundamental form and
gives linear bounds for all higher integer slope norms.
See the [offline reader](review/D14.html), [LaTeX source](review/D14.tex)
and [audit](work/D14-audit.md).

| D14 review guide | Pages |
|---|---|
| Statement, solved system and coordinate energy | [1–3](review/D14.pdf#page=1) |
| Smooth local limit, comparison and restart | [4–6](review/D14.pdf#page=4) |
| Covariant commutation, cubic products and current | [7–9](review/D14.pdf#page=7) |
| Cutoff rates, tilted energy and curvature sign | [10–11](review/D14.pdf#page=10) |
| Graph conventions | [12–13](review/D14.pdf#page=12) |

The [D13 review copy](review/D13.pdf) removes the temporary
assumptions on the slope and the integral of $B^2$ on a given
smooth graph. Pages 1–8 contain the main proof. Pages 9–14
give a second proof with one averaging profile per direction.
See the [offline reader](review/D13.html), [LaTeX source](review/D13.tex)
and [audit](work/D13-audit.md).

| D13 review guide | Pages |
|---|---|
| Estimate from initial data and the coordinate commutator | [1–3](review/D13.pdf#page=1) |
| Fixed profiles, source cancellation and spatial recovery | [4–6](review/D13.pdf#page=4) |
| Counting, strict improvement and absolute sums | [7–8](review/D13.pdf#page=7) |
| One fixed profile and variation of the projected output | [9–11](review/D13.pdf#page=9) |
| Direct comparison with scalar waves | [12–14](review/D13.pdf#page=12) |
| Smooth solutions attaining the local powers | [15–17](review/D13.pdf#page=15) |
| Observation measures and the limits of the counting argument | [18–20](review/D13.pdf#page=18) |
| Graph conventions | [21–22](review/D13.pdf#page=21) |

The [D12 review copy](review/D12.pdf) propagates the square sum
of the frequency energies from either time face under temporary
bounds on the slope and the integral of $B^2$. Pages 1–9 contain
the proof. The subsequent parts improve the dependence on the
thickness of the averaging region and test the estimates on
smooth graphs. See the [offline reader](review/D12.html),
[LaTeX source](review/D12.tex) and [audit](work/D12-audit.md).

| D12 review guide | Pages |
|---|---|
| Conditional estimate and chord at both endpoints | [1–4](review/D12.pdf#page=1) |
| Time marginal, mass corrections, divergence and curl | [5–7](review/D12.pdf#page=5) |
| Current on both halves, strict absorption and partition | [8–9](review/D12.pdf#page=8) |
| Spatial test and flat evolution at the midpoint | [10–13](review/D12.pdf#page=10) |
| Cancellation in the source and dependence on thickness | [14–16](review/D12.pdf#page=14) |
| Short windows and midpoint errors on smooth solutions | [17–19](review/D12.pdf#page=17) |
| Graph conventions | [20–21](review/D12.pdf#page=20) |

The [D11 review copy](review/D11.pdf) checks the face energy
and square-summed reconstruction estimates. It gives two proofs
of the spacetime translation estimate for the Codazzi source and
tests the individual derivative bounds on tilted graphs. See the
[offline reader](review/D11.html), [LaTeX source](review/D11.tex)
and [audit](work/D11-audit.md).

| D11 review guide | Pages |
|---|---|
| Temporary assumptions, frame and commutator gain | [1–3](review/D11.pdf#page=1) |
| Current for the slope and the true columns | [4](review/D11.pdf#page=4) |
| Differentiating the connection and separating the upper frequencies | [5–8](review/D11.pdf#page=5) |
| Translation bound and summation of the original increments | [9–10](review/D11.pdf#page=9) |
| Second proof by changing the time rows | [10–12](review/D11.pdf#page=10) |
| Smooth tilted examples and the commutator test | [13–14](review/D11.pdf#page=13) |
| Unit-ball obstruction for an individual cutoff | [14–16](review/D11.pdf#page=14) |
| Graph conventions | [17–18](review/D11.pdf#page=17) |

The [D10 review copy](review/D10.pdf) completes the one-form
estimate on a given smooth graph. It gives the sharp time weight
for arbitrary observation measures and checks what fails if the
source is charged only on disconnected sets. See the
[offline reader](review/D10.html), [LaTeX source](review/D10.tex)
and [audit](work/D10-audit.md).

| D10 review guide | Pages |
|---|---|
| Interval estimate, finite suprema and scalar sampling | [1–3](review/D10.pdf#page=1) |
| Source partition, fixed profiles and output commutator | [4–6](review/D10.pdf#page=4) |
| Spatial curl at every trace and signed comparison | [7–8](review/D10.pdf#page=7) |
| Residual current and strict absorption | [9–10](review/D10.pdf#page=9) |
| Sharp weight on each graph and the flat packet | [11–13](review/D10.pdf#page=11) |
| Disconnected energy domains and the sharp replacement | [14–15](review/D10.pdf#page=14) |
| Sampling from the projected time equation | [16–17](review/D10.pdf#page=16) |
| Graph conventions | [18–19](review/D10.pdf#page=18) |

The [D09 review copy](review/D09.pdf) recovers a spatial convolution
from the spacetime average, including the source jump at a time face.
It tests the dependence on the tilt for homogeneous waves and for
projected columns of the second fundamental form. See the
[offline reader](review/D09.html), [LaTeX source](review/D09.tex)
and [audit](work/D09-audit.md).

| D09 review guide | Pages |
|---|---|
| Disk kernel, jump, orientation and tilted Fourier test | [1–4](review/D09.pdf#page=1) |
| Exact trace matrix, density and coordinate recovery | [5–8](review/D09.pdf#page=5) |
| Dependence on the tilt and time integration | [9–10](review/D09.pdf#page=9) |
| Subtracted column and spatial source increments in D02 | [11–13](review/D09.pdf#page=11) |
| Sharpness for exact homogeneous waves and a flat source | [14–17](review/D09.pdf#page=14) |
| Test on the second fundamental form | [18–19](review/D09.pdf#page=18) |
| Two frequencies returning to the output annulus | [20–21](review/D09.pdf#page=20) |
| Graph conventions | [22–23](review/D09.pdf#page=22) |

The [D08 review copy](review/D08.pdf) derives the full frame bound,
the differentiated chord estimate and the current and commutator
inequalities of D01b §§1–3. The last part tests their scale powers
on localized smooth graphs, including a lower bound for every
uniformly bounded orthonormal frame. See the
[offline reader](review/D08.html), [LaTeX source](review/D08.tex)
and [audit](work/D08-audit.md).

| D08 review guide | Pages |
|---|---|
| Successive tangent projections, Gram normalization and derivatives | [1–4](review/D08.pdf#page=1) |
| Time window, upper tail and endpoint derivatives | [5–7](review/D08.pdf#page=5) |
| Support, density, simultaneous derivative and exact sign check | [7–8](review/D08.pdf#page=7) |
| Current and energy from any slice | [9–10](review/D08.pdf#page=9) |
| Mass derivative, commutation and mixed norms | [10–11](review/D08.pdf#page=10) |
| Localized solutions and sharp powers | [12–14](review/D08.pdf#page=12) |
| Lower bound for the full connection by a spatial loop | [14](review/D08.pdf#page=14) |
| Graph conventions | [15–16](review/D08.pdf#page=15) |

The [D07 review copy](review/D07.pdf) completes the independent reproduction
of the scalar estimates for a given smooth graph at height order $7/3$.
Read D07a and D07c for the original question. D07b and D07d give two
proofs of the angular estimate at all positive widths. See the
[offline reader](review/D07.html), [LaTeX source](review/D07.tex)
and [audit](work/D07-audit.md).

| D07 review guide | Pages |
|---|---|
| Angular estimate at the widths needed for dispersion | [1–3](review/D07.pdf#page=1) |
| Transport of corrected labels and the shifted double zero | [4–6](review/D07.pdf#page=4) |
| Paired kernel, time convolution and spatial supremum | [7–8](review/D07.pdf#page=7) |
| Flat packet and interval count | [9](review/D07.pdf#page=9) |
| Independent determinant proof for small widths | [10–12](review/D07.pdf#page=10) |
| Graph conventions | [13–14](review/D07.pdf#page=13) |

The [D06 review copy](review/D06.pdf) derives the graph and optical
estimates used in D05 on one short interval. It includes a sharp bound
for the third time derivative of the smoothed height on tilted graphs.
See the [offline reader](review/D06.html), [LaTeX source](review/D06.tex)
and [audit](work/D06-audit.md).

| D06 review guide | Pages |
|---|---|
| Coarse derivatives, high frequency products and common anchor | [1–3](review/D06.pdf#page=1) |
| Rays, full Riccati equation and global inverse | [4–6](review/D06.pdf#page=4) |
| Mixed spatial and label derivatives | [6–7](review/D06.pdf#page=6) |
| Correction, two time derivatives and application of D05 | [8–10](review/D06.pdf#page=8) |
| Plane waves and the sharp additive term on tilted data | [11–13](review/D06.pdf#page=11) |
| Graph conventions | [14–15](review/D06.pdf#page=14) |

The [D05 review copy](review/D05.pdf) checks the fixed-time estimate of D01a
independently of the original proof. It includes a weighted operator argument,
the flat trace comparison, signed initialization and two calculations with
separated frequencies. See the [D05 reader](review/D05.html),
[LaTeX source](review/D05.tex) and [audit](work/D05-audit.md).

| D05 review guide | Pages |
|---|---|
| Inputs, change of variables and positive weight | [1–4](review/D05.pdf#page=1) |
| Two spatial cubes and all outputs | [5](review/D05.pdf#page=5) |
| Trace comparison, signed columns and wave error | [6–9](review/D05.pdf#page=6) |
| Frequency pairs and direct Schur bound | [10–13](review/D05.pdf#page=10) |
| Graph conventions | [14–15](review/D05.pdf#page=14) |

The [D04 review copy](review/D04.pdf) gives local comparison, general-data
construction and half-order stability for arbitrary pairs. See the
[D04 reader](review/D04.html), [LaTeX source](review/D04.tex) and
[audit](work/D04-audit.md).

The [D03 review copy](review/D03.pdf) derives stability at half a derivative and
a conditional flow near one affine graph for $7/3\le s\le19/8$. The statement
and uniqueness class are in [D03c](work/D03-flow.md). See the
[offline reader](review/D03.html), [LaTeX source](review/D03.tex) and
[audit](work/D03-audit.md).

| D03 review guide | Pages |
|---|---|
| Conditional statement and smooth data path | [10–11](review/D03.pdf#page=10) |
| Strong convergence and uniqueness by comparison at one terminal time | [11–13](review/D03.pdf#page=11) |
| Scalar estimate and cancellation in the chord kernel | [1–4](review/D03.pdf#page=1) |
| Energy, mixed norms and the forced equation | [5–8](review/D03.pdf#page=5) |
| Jacobi potential, limit of the interpolation argument and conversion of traces | [8–9](review/D03.pdf#page=8) |
| Conventions | [14–15](review/D03.pdf#page=14) |

The [D02 review copy](review/D02.pdf) gives the propagation argument and a common
lifespan for smooth small perturbations under the D01 short-interval estimates.
The argument includes a square sum at height order $7/3$. See the [D02 reader](review/D02.html),
[LaTeX source](review/D02.tex) and [audit](work/D02-audit.md).

The [D01 review copy](review/D01.pdf) contains the first calculation on a smooth solution.
The main slope estimate is on [page 18](review/D01.pdf#page=18). There is also a
[searchable offline reader](review/D01.html) and [LaTeX source](review/D01.tex).
See [the audit](work/D01-audit.md) for dependencies and limitations.

## Continuing the investigation

From the parent workspace, a suitable prompt is

> Use $tms-session to continue tms-2d/STATE.md with an independent derivation and referee. Work only in tms-2d/.

Use [the local instructions](AGENTS.md) and [notation](notes/notation.md).
The parent skills, sources, style file and math rendering helpers are shared read-only.
The research notes in work/ are the editable record. The files in review/ are generated
from the conventions and the corresponding working notes. D01-D04 is
the record under review. D05 through D24 have separate review files.

## Local checks and reproduction

From the parent directory on Windows with Python 3.11 or newer, run

~~~powershell
$env:PYTHONUTF8 = "1"
python -B tms-2d/tools/check.py
python -B tools/check.py
~~~

The first script checks the two-dimensional powers, disk kernel moments,
chord projections, affine charts, side fluxes, fixed-time identities, optical jets,
corrected transport, angular powers, frame derivatives, signed densities,
stress currents, one-sided jumps, tilted Fourier tests, projected interactions,
signed traces, observation grids, source translations, tilted frame jets,
thin time supports, marginal moments, midpoint multipliers, source sums,
short interval powers, packet phases, observation budgets, energy interpolation,
signed curvature, derivative distributions, scalar source powers, signed time
averages, atomic observation measures, half-order gains, oriented time integrals,
canonical signs, Jacobi trace maps, potential weights, vertical products,
traveling waves, low accelerations, signed momentum averages, coefficient
products, continuity exponents, momentum inversion, transported step errors,
acceleration coefficients, directional speeds, exact waves, contact jets,
trace thresholds, incoming pulses, relative energy, scale counts, frequency
sums, stability exponents, cone weights, momentum averages, the shared time
subdivision for forced estimates, ordinary trace tails, the weight
absorption, amplitude sums, the signed wave defects, burst profiles,
closed observation cells, Lorentz levels, sector powers, the tilt identity,
shifted currents, oriented boundary fluxes, projected chord derivatives,
the signed volume factor, differentiation of the mass, the graph-volume
adjoint, frame contractions, time pulses, the full Fourier source,
scaled jumps, shear moments, coordinate flux and trace matrices,
local square integrals, parameter evaluation, density concentration, frame tails,
tilted moments, band inversions, Lorentz square means, source partitions,
wave symmetrizers, packet levels, selection of real waves, reconstruction,
the degree convolution, both frame slots, the signed time row,
source increment powers, the ordered tail sum, changes of the earlier
time rows, the cubic divergence at the face, short windows,
the time row for null slopes, separated scales, frequency windows,
mass derivative powers, standing waves, ordered frame increments,
the two commutator weights, signed products, the divergence and
curl identities, stress contractions, energy powers, both midpoint
signs, the tilted and horizontal norm tests, weighted propagation,
the three flat modes, slope coefficients, the conservative flux,
grid counts, sector levels, scaled errors, the last interval, mass
absorption, observation powers, Lorentz levels, symmetrizer signs,
transition multipliers, Fourier tails, growth exponents, graph fourth
derivatives, ordered curvature slots, projected null normals, directed
time tests, scalar forcing powers, weighted observations, Gaussian ray
kernels, packet counts, shifted flux, trace duality, interpolation,
mixed norm powers, interval covers, local source weights, variation
exponents, shifted Jacobi data, potential powers, signed jets, current
secants, projection weights, pulse powers, projected products,
endpoint weights, logarithmic growth, signed normal jets, the split
at each output, oriented momentum averages, characteristic
speeds, the quadratic mean velocity, homogeneous spatial products,
atomic observations, truncation tails, interval weights, the extension
estimates, frame derivative tails, inverse momentum coefficients,
scaled observations, pulse errors, logarithmic losses, physical
slope jets at both contact signs, current measures, layer powers,
relative flux identities, affine traces, causal velocities,
low frequency time powers, interior momentum identities, cutoff
and source exponents, scaled traces, shifted causal paths,
affine subtraction, lattice sampling, dilation, mixed powers,
velocity weights, acceleration tests, variable radii, the radial loss,
conversion powers, conserved densities, the momentum variation,
short time powers and review files.
The second checks the parent conventions and all local Markdown links. Neither validates a proof.

Use existing local KaTeX, Node, Playwright and Chromium installations.
The paths below are placeholders for those installations. Run from
the parent directory. To regenerate D70 and the separate supplements use

~~~powershell
python -B tms-2d/tools/manuscript.py --katex PATH_TO_KATEX
node tms-2d/tools/print_manuscript.cjs PATH_TO_PLAYWRIGHT_CORE PATH_TO_CHROMIUM
python -B tms-2d/tools/review.py PATH_TO_KATEX --note D34-tests
node tms-2d/tools/print.cjs PATH_TO_PLAYWRIGHT_CORE PATH_TO_CHROMIUM --note D34-tests
python -B tms-2d/tools/review.py PATH_TO_KATEX --note D33-tests
node tms-2d/tools/print.cjs PATH_TO_PLAYWRIGHT_CORE PATH_TO_CHROMIUM --note D33-tests
python -B tms-2d/tools/review.py PATH_TO_KATEX --note D30-tests
node tms-2d/tools/print.cjs PATH_TO_PLAYWRIGHT_CORE PATH_TO_CHROMIUM --note D30-tests
python -B tms-2d/tools/review.py PATH_TO_KATEX --note D25-orders
node tms-2d/tools/print.cjs PATH_TO_PLAYWRIGHT_CORE PATH_TO_CHROMIUM --note D25-orders
~~~

To rebuild the earlier review notes use

~~~powershell
python -B tms-2d/tools/review.py PATH_TO_KATEX --note D01-D04
node tms-2d/tools/print.cjs PATH_TO_PLAYWRIGHT_CORE PATH_TO_CHROMIUM --note D01-D04
~~~

Use D01 through D24 for individual notes. The reader embeds its own fonts.
Printing blocks network requests. The PDFs were printed from the readers.
A native LaTeX build has not been tested.
The generated TeX source uses the parent [KRS style](../tex/krs.sty) relative to review/.
