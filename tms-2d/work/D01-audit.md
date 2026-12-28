# D01 · Derivation and review record

22 December 2026 · [Review copy](../review/D01.pdf) · [State](../STATE.md)

The problem is the two-dimensional scalar graph equation. [AIT v2, Theorem 1.3,
(1.19)](https://arxiv.org/pdf/2110.15296v2#page=6) gives the strict height condition
$s>19/8$. That result sets the question. No well-posedness or prior spacetime bound
from that theorem or the three-dimensional project enters D01.

## Dependencies and scope

| Argument | Input | Output |
|---|---|---|
| [D01a](D01-waves.md) | Smooth normalized graph, small $C_I H^{1+\gamma}$ slope, two short-interval conditions | Arbitrary-time trace approximation, error in $L^1 L^2$, scalar $L^4 L^\infty$ |
| [D01b](D01-forms.md) | Same graph and D01a | Spatial output on a general one-form, including curl forcing |
| [D01c](D01-graph.md) | D01a–b, exact minimality and Codazzi | Slope and second form estimates in terms of the whole-interval slope bound |
| [D02](D02.md) | Open | Replace the assumed bound by the initial norm |

Two independent specialist calculations preceded assembly. The optics calculation obtained
the circle sublevel estimate and checked the fixed-time frequency pairs. The analysis calculation
obtained the finite supremum argument, including a route by time interpolation of the errors
and the approximate trace. The written argument uses space and time Hölder continuity of
coefficients on the smooth graph for the reconstruction errors. This is available here since
$\gamma\ge1/3>1/4$.

Three fresh AI referees reviewed the assembled arguments separately.

- The scalar referee checked D01a (1) under the smooth graph assumptions. The separated-pair
sum has exponent $(1-7\gamma)/5$ in $M$ and the chord remainder $1-4\gamma$.
For the small mixed matrix in §5 we added the direct use of (5) and Euler's identity.
The order of fixing a smooth cutoff and then decreasing the graph and interval constants matters.
- The one-form referee checked D01b conditional on D01a (1) and §2. The referee requested a
regularity justification for the application of the current to $G_*-d\psi_f$. D01a §§1 and 6
now give the local $C^2$ assertion and its proof. D01b §6 invokes it explicitly.
The spatial sharp projection acts only on the chosen trace data, never on the wave input cutoff.
- The graph referee checked D01c (1)–(6) under D01a–b, in particular the derivative
of the connection increments, the order of the translation supremum and time integral,
cancellation in the frozen source and the disjoint-interval count. The conclusion remains
conditional on a uniform Sobolev bound on the given smooth solution.

The coordinator incorporated these clarifications. The reviewers found no remaining blocking
issue in their assigned implications. These passes are independent calculations by AI agents.
Expert verification is pending.

## Limits of the calculation

The direct high frequency product estimate for $q_{tt}$ leaves $\mu^{1/2-\gamma}$,
which grows. D01a (3) treats the whole product in $L^{1/(1-\gamma)}$ before the cutoff.
The annular rate for the slope is $2^{-j(1/6+\gamma)}$. At $\gamma=1/3$ the
majorant for the square sum of $B$ diverges. No conclusion about sharpness follows.

The three-dimensional stability estimate would also require a different argument.
A unit-time flat half-wave packet in two dimensions with radial width $c\lambda$ and
aperture $c\lambda^{-1/2}$ has Fourier area comparable to $\lambda^{3/2}$.
With normalized $L^2$ data of one sign, phase coherence on the moving box of lengths
$c'\lambda^{-1},c'\lambda^{-1/2}$ gives amplitude at least $c''\lambda^{3/4}$ throughout.
Its $L^3_tL^6_x$ norm is at least a constant times $\lambda^{1/2}$.
Thus a free-wave estimate for this norm with only $3/8$ derivatives fails.
This excludes a proposed linear estimate. It does not decide nonlinear stability.

The review PDF was printed from a local KaTeX rendering. A native TeX build was unavailable.
The checks in [README.md](../README.md) cover arithmetic and document consistency only.
