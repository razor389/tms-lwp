# D64 · The small flow in physical coordinates

25 December 2026 · [Question](D64.md) · [Manuscript](../review/D64.pdf#page=613) · [TeX](../tex/physicalflow.tex) · [Next](D65.md)

## Result and hypotheses

[Theorem 48.1](../review/D64.pdf#page=613) gives [(47.64)](../review/D64.pdf#page=612)
for every $0\le b\le1$ including the negative orders of the
ordinary velocity. Take a common plane slope $|p|\le A_1$,
$Q(p)\ge q_1>0$, $s\ge7/3$ real. Smallness is imposed on
$\|(X_1,\partial_x X_0)\|_{H^{4/3}}$ alone. The two classes used here are

- the constructed solutions from [Theorem 44.1](../review/D64.pdf#page=521)
  and their smooth approximations,
- the full-plane distributional competitors with continuously
  varying $\mathcal H^{7/3}$ perturbation pair for uniqueness
  in [Corollary 45.3](../review/D64.pdf#page=546).

The causal comparison below applies to constructed graphs. The
proposed uniqueness class in [Theorem 1.1](../review/D64.pdf#page=4)
is larger, even on a bounded cone.

## Transfer and restart

Use [(2.3)](../review/D64.pdf#page=6) on both solutions.
At corresponding points $P=p+C_p^T q$,
$H_q=C_pH(P)C_p^T$ and $H(P)P=Q(P)^{-1}m^{-1}P$.
The current density transforms by $C_p/\det C_p$.
Testing in the two charts cancels the determinant,
including $\mathsf J^0\,dz=\mathcal J^0\,dx$ on smooth
time faces. The change of variables preserves time slices.

With $R_tg(z)=g(D_p^{-1}z-\beta_pt)$ the ordinary velocity
becomes $n_p^{-1}R_t(v-\beta_p\cdot\partial_x g)$.
Keep the shift even at the initial face. At $b=0$ the cost
of the derivative in $H_\tau^{-1}$ is bounded by the
$L^2$ height norm. [The weight comparison](../review/D64.pdf#page=615)
is uniform for $0<|J|\le\tau\le1$ because the normalized
time interval and the scale are both multiplied by $n_p$.
Use [(41.39)](../review/D64.pdf#page=482) on smooth states and
the limit on [p. 536](../review/D64.pdf#page=536) for fixed
interval and scale first. For a disconnected time set the
estimate with $\tau$ equal to its measure is false. The
two-interval test on p. 615 already fails at $b=0$.

The [restart](../review/D64.pdf#page=617) uses normalized
translation covariance and [(44.33)](../review/D64.pdf#page=537).
Subtract the affine time increment and include the spatial
translation by $D_p\beta_p a$. The times $a,t,a+t$ must
belong to $[-1,1]$. Both input and restarted data have to be
admissible. For the smaller threshold take $3K_*c_0<c_*$
and impose the additional smallness for the source comparison.
No invariance of the open data ball is claimed.

The [spacetime factors](../review/D64.pdf#page=618) are
$n_p^{\alpha-1/m}(\det D_p)^{-1/r}$ in $L^mL^r$ for
a time gain $\alpha$. The three lapse powers are
$-1/10,-1/14,-1/6$. Use the normalized
[stability theorem](../review/D64.pdf#page=420). The
transformed physical output symbol is $p_i(D_p^T\xi)$.
Its kernel has bounded mass, with only a fixed number of
input blocks per output including the low ball. The
time suprema precede the square sum.

For [different planes](../review/D64.pdf#page=619) apply
[(45.14)](../review/D64.pdf#page=545) to one perturbation with
the other equation. The coefficient variation is bounded by
$|p\otimes p-p'\otimes p'|+E|p-p'|$, where $E$ is the smaller
initial slope norm. This uses the two strict endpoints.
The residual costs an additional $E|J|\tau^{1-b}$.
[Opposite time slopes](../review/D64.pdf#page=620) isolate the
second term even for equal plane metrics. Uniformity of the
top approximation on convergent data follows from
[(44.7)](../review/D64.pdf#page=523) and
[(43.25)](../review/D64.pdf#page=515). The resulting continuity
is joint in data and plane.

## Causal comparison and the frame

For $\iota=\pm1$, the base $K_P(l,x)$ on the initial face
is obtained by spatial paths ending at $(\iota l,x)$ whose
lifts by the first graph are $1$-Lipschitz in elapsed time.
[Theorem 48.2](../review/D64.pdf#page=622) requires equality
of ordinary data almost everywhere on this compact base,
$l>0$. The nominal plane and affine constant may differ
for the two graphs. For agreement on a neighborhood use
a common even compact mollifier on the full physical pairs.
This preserves affine parts. On the approximants propagate
a disagreement backwards in steps using
[(48.18)](../review/D64.pdf#page=623). The enlargements
tend to zero by equicontinuity of the first slopes.
Only equality from [Theorem 47.1](../review/D64.pdf#page=584)
is used. The smooth Gronwall exponents may diverge.
Pass to the limit in the lifted polygons.

The second step also gives the moving-side statement.
On the smooth first graphs pull back the entire frame.
[Proposition 11.1](../review/D64.pdf#page=34),
[(44.3)](../review/D64.pdf#page=521) and
[(44.30)](../review/D64.pdf#page=534) give
$\|H_j\|_{L^2_t}\le M$ for
$H_j=\|\mathbf D^{(j)}e^{(j)}\|_{L^\infty_x}$.
The time vector is close to $n_p^{-1}(1,-\beta_p)$.
Flow a tangent $W=e w$ along $Y=\sigma e_0$ in either
orientation $\sigma$ of physical time. Then
$$
 \partial_\lambda w=e^{-1}
   \big(\mathbf D_WY-(\mathbf D_Y e)w\big).
$$
A bound on the symmetric part of the deformation tensor
would not give this full identity as a norm estimate.
Over flow length $\lambda$ the change in the frame components
costs at most $C I_H$, where
$I_H(s,\lambda)=\int_s^{s+C_1\lambda} H_j(t_0+\sigma v)\,dv$.
Retain this function through the available physical time face.
The path may sample times beyond its original endpoint.

For an initial defect at most $\epsilon$, choose a smooth
metric within $\epsilon^2$ of the first and use
$\lambda'=A(\epsilon+I_H)$. In
[(48.21)–(48.23)](../review/D64.pdf#page=625) the initial
time component is bounded away from zero. The added tangent
$\lambda'Y$ therefore gains a strictly positive cone gap,
and the metric error is absorbed. The crude inequality
$\lambda'\lesssim\epsilon+\sqrt\lambda$ alone would lose
smallness. The [Fubini estimate](../review/D64.pdf#page=626)
at heights $H_j>R$ costs $C_1\lambda(s)M^2/R$ after
integration. Absorb this and apply Gronwall to the lower part.
Thus $\lambda(s)\lesssim\lambda(0)+\epsilon s$ uniformly.

- For the closed base, shorten the path at its terminal end
  and reserve the last straight timelike segment.
  Displace earlier paths forward with $\lambda(0)=0$.
  They still join the original tip. The strict margin puts
  their starting points in the [interior of the original base](../review/D64.pdf#page=627).
- For [moving sections](../review/D64.pdf#page=628), the inward
  distance has derivative $-c-\omega\cdot V<0$ in a collar
  along the displaced paths. They cannot enter from outside.
  Work first with interior tips before the terminal face.
- For [Hausdorff stability](../review/D64.pdf#page=629) run the
  deformation backwards in elapsed time. Start with a shift
  proportional to the tip separation. Use the common interior
  velocity ball for the connector and stop at the base. The
  discarded duration is bounded by the time displacement.
  This yields the linear dependence on the slope discrepancy
  times the common duration.

The [sharp uniform base](../review/D64.pdf#page=630) assumes
a pointwise Euclidean slope cap only for the first graph on
the round backward cone. Minimizing over the cap gives the
union of the admissible ellipses. Convexity permits averaging
along a path. To test minimality, choose a localized affine
tilt in the cap, then an exact velocity bump on an omitted
open subset using [Proposition 47.2](../review/D64.pdf#page=590)
and [(47.24)](../review/D64.pdf#page=593). This proves
uniform minimality over the cap. It does not assert minimality
for each individual rough graph. With only the Sobolev
budget the sharp enlargement is up to fixed constants.

## Local norms and a test at the inverse interval length

[Proposition 48.5](../review/D64.pdf#page=633) uses one
plane and the causal inclusion for the whole straight segment
of perturbation data. For each compact subset of the output
region the union of the corresponding bases is compact in
the input region. Given any extension of the input difference
at the comparison order, smooth its difference from the
true global input. This preserves agreement on the compact
union. Subdivide the data segment **after** fixing this
smooth correction. Its high norm can make the subdivision
large. Each substep is compared once to a new admissible
input by the global estimate and exact finite propagation.
Summation cancels the subdivision size. Weak exhaustion gives
arbitrary open output sets. This avoids a sharp cutoff on
$H^{-1}$ or $H^{-1/2}$.

For the [two-sided test](../review/D64.pdf#page=635), only
the initial difference $(g,v)$ has spectrum below $L/h$.
On squares of side $h=|J|$ use the local estimate at $b=1$,
$\tau=h$. The local energy sequence belongs to $\ell^r$
with norm at most $C_L h^{-2/r}(\|g\|_r+h\|v\|_r)$.
Integrate the derivative of the absolute $r$-th power
on the rescaled squares for the spatial norm of the
time supremum. The result is valid for $2\le r<\infty$.
For the reverse bound project the solved acceleration.
The differentiated kernel times the local $L^1$ slope
and the undifferentiated kernel times the product of
two local $L^2$ factors both cost $h^{-2}$ times the
local energy. Use the [two time moments](../review/D64.pdf#page=637)
with determinant $1/12$ on the longer side of the initial
time. The formula supports both mixed norm orders.

For [general differences](../review/D64.pdf#page=638)
split the data by inserting an intermediate graph.
Projecting the solution as if it solved the same nonlinear
equation would be invalid. The [annular examples](../review/D64.pdf#page=639)
attain the powers $1/20,3/56,1/12$ for the two mixed
norms and the projected fourth norm.

## Checks and remaining question

Independent derivations checked the transfer, restart, propagation
on the closed base and deformation by the frame. Referee passes
tested the causal quantifiers, the uniform cap, the time
displacement and the two-sided low frequency estimate. A final
independent review of the written section led to the explicit
interval qualification and retention of $H$ through the physical
time face. After derivation we compared with
[D21b](D21-chart.md) and [D21d](D21-restart.md). The open ball
and enlarged plane statements agree. The range $0\le b\le1$
and the arbitrary open set restriction argument use the later
manuscript estimates. No external paper estimate is added.

The arithmetic suite includes 144 scale and cone cases, with
checks of the affine and inverse matrices, densities, both time
orientations, cap minimizers, moment determinant and powers.
These and the agent passes leave independent human review pending.

[D65](D65.md) starts with [(48.46)](../review/D64.pdf#page=640).
A general competitor only known to solve the equation in a ball
requires an interior error estimate before applying local
stability. In particular one cannot assume that smoothing its
initial data produces solutions converging to that competitor.
The cutoff flux, small extensions, gluing and general data
stability remain separate steps.
