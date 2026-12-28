# D21 · Audit of the physical domain of dependence

23 December 2026 · [Question](D21.md) · [PDF](../review/D21.pdf) · [Reader](../review/D21.html) · [TeX](../review/D21.tex)

## Result and inputs

[D21a (2)](D21-flux.md) recovers [D04a–b](D04-chart.md)
under D14 and D19 with their earlier dependencies, using
the spatial multiplier and time chain rules of D20a,d.
All calculations are in physical harmonic graph coordinates
except the fixed normalization used in D21b. No D04 conclusion,
three-dimensional theorem or external estimate is an input.

Let $P=d\phi=(v,z)$ and $Q=1+|z|^2-v^2$. On the relative
neighborhoods specified in D21a §1 take two distributional
solutions of $\partial_\alpha\mathcal J^\alpha=0$ with
$\mathcal J=Q^{-1/2}(-v,z)$ locally integrable in the
interior. Require $Q>0$ almost everywhere and the two
ordinary pairs locally bounded in $L^\infty_t\mathcal H^{7/3}_x$
up to the faces. There are canonical continuous slopes.
Assume the first graph remains strictly timelike on the
region under consideration, including its faces. For
$\iota=\pm1$, $0\le d<b_0$, one obtains
$$
 \phi[a]=\widetilde\phi[a]\ \text{on }B_{b_0}
 \quad\Longrightarrow\quad
 \phi[a+\iota d]=\widetilde\phi[a+\iota d]\ \text{on }B_{b_0-d}.
$$
The common speed one is sharp. The stronger
[causal comparison](../review/D21.pdf#page=21)
requires agreement on just an open neighborhood of the
initial feet of causal paths of the first graph, assuming
a common domain containing the closed backward Euclidean
cone with clearance. The path condition in elapsed time is
$$
            |\dot x|^2+(\iota v+z\cdot\dot x)^2\le1 .
$$
It is evaluated at $(a+\iota l,x(l))$ on the first graph.
No uniqueness of generators of the continuous metric enters.

## Where the proof uses regularity

1. [D21a §§2–4](D21-flux.md) uses the stress current on
the first smooth metric. The difference of inverse metrics
keeps the denominators separate. A timelike segment between
arbitrary slopes need not exist. At inward speed $c$ the
threshold is $\iota\beta\cdot\omega+n|\,\omega\,|_{g^{-1}}$.
At equality the transversal square vanishes. This is a
smooth equality argument. Its direct Gronwall bound uses
spatial suprema of the Hessians that the rough hypotheses
do not supply.
2. [D21b §§1–3](D21-chart.md) transfers the conclusion
to constructed solutions by common compact mollification
of the initial data. The threshold is for perturbation
slopes. The affine shear in the ordinary velocity, the
factor $n_p$ in time and the density change are retained.
For the [restriction norm estimate](../review/D21.pdf#page=8)
one may need an extension difference with arbitrarily
large top norm. Subdividing a segment of data pays for
that extension at the lower order only. The estimate
includes velocity of order $-1/2$ without a hard cutoff.
3. [D21c](D21-traces.md) uses monotonicity of the
momentum in $v/\sqrt{1+|z|^2}$ to identify locally uniform
limits of the slope. The acceleration formula divides by
$1+|z|^2$ and extends in distributions by absolute continuity
along almost every time line. The time faces follow by
primitives, even when current integrability was imposed
only in the interior. The additional integrability argument
controls the function $|v|/\sqrt Q$ on each spatial slice.
It does not identify singular parts of weak measure limits.
4. [D21d (3)](D21-restart.md) proves the requested local
step estimate in the stronger form
$$
 \|\eta(G[t+h]-\mathcal P_h^p(G[t]))\|_{\mathcal H^{1/2}}
       \lesssim |h|^{11/6}\sup_J\|dG\|_{H^{4/3}} .
$$
Only the equation on the larger ball enters. Integrating
the difference of velocities controls the cutoff derivative
on the height. Transport to one terminal time costs one
stability constant. [D21d (4)](../review/D21.pdf#page=16)
includes a divergence source in $L^1_t H^{b-1}$ on shrinking
balls, $1/6<b<5/6$, for small extensions. This gives comparison
against an unforced constructed solution.
5. [D21e §§1–3](D21-domain.md) uses the gain $R^{1/3}$
and time continuity to choose a common scale on compact
cones. The common affine slopes at points of agreement are
strict because the first graph is. Each strictly timelike
solution recovers strong continuity locally in the top norm.
For the causal curve use shrinking translated ellipsoids
enlarged by $\delta$, then let the mesh and $\delta$ tend
to zero. Starting just short of the endpoint keeps the
approximating nodes inside the original Euclidean cone.

## A separate breakdown example

[D21f §§1–4](D21-contact.md) constructs a local graph
smooth and strictly timelike away from $t=x^1=0$.
It satisfies the distributional current equation across
contact by a direct substitution, independently of the
conditional estimates. For any fixed $7/3\le s<5/2$ one
can arrange continuous local top pairs at order $s$.
For angle order $m_0$ even and sufficiently large,
$\min Q\simeq |t|^{2m_0}$ near zero. Smooth strict data
on an earlier slice can be extended with compact support.
No everywhere strict candidate on the full comparison
cone can pass that contact. This does not specify the
first breakdown of the compact extension elsewhere.

For the power profiles with $m_0\ge5$, [pages 27–28](../review/D21.pdf#page=27)
give the precise threshold $s_c=5/2-1/(m_0+1)$ within
$7/3\le s\le5/2$. At $s_c$ the local norms stay bounded
and strong continuity fails. The choices $m_0=5,7$ give
the two orders $7/3,19/8$ with finitely differentiable
angle profiles. Smooth-data examples use even orders.
This is a statement about contact in this family.
Uniqueness when both graphs lose strict timelikeness,
sharp regularity for local well-posedness and a global
continuation criterion remain open.

## Review record

Three independent AI calculations addressed the flux,
local estimates and regularity at contact. Three fresh
AI reviews examined the causal proof, the estimates and
the weak trace and contact arguments. A further pass
checked the borderline concentration estimate.

One reviewer found the original wording of D21d allowed
a disconnected closed time set. On
$[-1/4,1/4]\cup[1/2,3/4]$, take the zero plane and
$G=\epsilon a(t)\chi(x)$ where $\chi=1$ on $B_4$ and
$a$ is constant zero near the first component and one
near the second. Both components solve the local equation
and have small slope. No arbitrarily fine partition joins
them, and the zero-data comparison fails on the second.
D21d now requires a closed interval. Other revisions specify
the momentum Lebesgue time, the moving center of the
ellipsoid, relative closure and the weak limit at $m_0=5$.

The [checks](../tools/check.py) include 192 signed speeds,
576 exact plane perturbations, 60 contact jets and the
threshold arithmetic. The 30-page review was printed from
the offline reader. The formula widths, page starts, outline,
TeX braces and environments were checked. Native LaTeX
compilation remains untested. These tests and AI reviews
leave human mathematical verification open.

[D22](D22.md) next concerns general data, the common
physical lifespan, reconstruction and continuous dependence.
The uniform estimate for differences of arbitrary data
is a separate review.
