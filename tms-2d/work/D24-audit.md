# D24 · Audit of the implication from smooth graphs to the Cauchy problem

23 December 2026 · [Question](D24.md) · [Proof guide](../review/D24.pdf) · [Offline reader](../review/D24.html) · [TeX](../review/D24.tex)

## Verdict and scope

The calculation supports [D24a (1)–(2)](D24-theorem.md) under
the detailed local estimates indexed below. In particular the
two temporary hypotheses of the smooth argument improve on the
whole interval before any interior start. I found no additional
analytical hypothesis between these estimates and the physical
conclusion. This is an internal dependency review of a proposed
proof. Human verification of the estimates and of the complete
argument is open.

The height orders are $7/3$ and $19/8$, with slope orders
$4/3$ and $11/8$. The same proof treats every real $s\ge7/3$.
The top map is continuous at each datum. The uniform Lipschitz
estimate measures the difference at order $1/2$. The ordinary
unscaled estimate [D24f (4)](../review/D24.pdf#page=24)
uses a further single-graph bound and is independent of the
proof of (1)–(2). No sharpness assertion for the Cauchy
threshold is implied.

## Where to check each calculation

The first column links to the proof guide. The remaining links
open the detailed calculations at the first page of the relevant
part. Equation numbers in the guide refer to their own parts.

| Guide | Required calculation | Detailed proof |
|---|---|---|
| [3](../review/D24.pdf#page=3) | Budget, common anchor, curvature and both signs | [D06a](../review/D06.pdf#page=1), [D06b](../review/D06.pdf#page=4), [D06c](../review/D06.pdf#page=8) |
| [4](../review/D24.pdf#page=4) | Positive weight, trace matrix and integrated wave error | [D05a](../review/D05.pdf#page=1), [D05b](../review/D05.pdf#page=6) |
| [5](../review/D24.pdf#page=5) | Angular length down to $\lambda^{-1}$, radial integral and grid | [D07a](../review/D07.pdf#page=1), [D07c §§1–3](../review/D07.pdf#page=7), [D10a §3](../review/D10.pdf#page=1) |
| [5–7](../review/D24.pdf#page=5) | Frame, chord, current and one-form comparison | [D08a](../review/D08.pdf#page=1), [D08b](../review/D08.pdf#page=5), [D08c](../review/D08.pdf#page=9), [D13d](../review/D13.pdf#page=9), [D13e §§1–3](../review/D13.pdf#page=12) |
| [8](../review/D24.pdf#page=8) | Codazzi propagation inputs and upper frequency tail | [D11a](../review/D11.pdf#page=1), [D11b](../review/D11.pdf#page=5), [D11c §§1–2](../review/D11.pdf#page=9) |
| [9](../review/D24.pdf#page=9) | Thin time support, two midpoint comparisons, shortest intervals | [D12a](../review/D12.pdf#page=1), [D12b](../review/D12.pdf#page=5), [D12c §§1–3](../review/D12.pdf#page=8) |
| [9–10](../review/D24.pdf#page=9) | Columns, partition and first strict improvement | [D13a](../review/D13.pdf#page=1), [D13b §1](../review/D13.pdf#page=4), [D13e §4](../review/D13.pdf#page=12), [D13c §§1–3](../review/D13.pdf#page=7) |
| [11](../review/D24.pdf#page=11) | Local smoothing, exact limit and all integer energies | [D14a §§2–4](../review/D14.pdf#page=1), [D14b §§1–2,4](../review/D14.pdf#page=4), [D14c](../review/D14.pdf#page=7) |
| [12–13](../review/D24.pdf#page=12) | Scalar recovery and free propagation | [D15a §§2–4](../review/D15.pdf#page=1), [D15c](../review/D15.pdf#page=8), [D16a](../review/D16.pdf#page=1), [D16b](../review/D16.pdf#page=5) |
| [14](../review/D24.pdf#page=14) | Duality on the full source, oriented sum on either side | [D16c (2)–(3), §2](../review/D16.pdf#page=8), [D16d](../review/D16.pdf#page=11) |
| [15](../review/D24.pdf#page=15) | Variation, ordinary and canonical data, absorption and smooth paths | [D17a](../review/D17.pdf#page=1), [D17b](../review/D17.pdf#page=5), [D17c](../review/D17.pdf#page=8), [D17d §2](../review/D17.pdf#page=11), [D18a–b](../review/D18.pdf#page=1) |
| [16–17](../review/D24.pdf#page=16) | Ordinary trace tails, acceleration and continuity | [D19a §3](../review/D19.pdf#page=1), [D19d §§1–4](../review/D19.pdf#page=12), [D19e](../review/D19.pdf#page=16) |
| [18–20](../review/D24.pdf#page=18) | Chart, speed, canonical traces and comparison | [D20a §3](../review/D20.pdf#page=1), [D21a](../review/D21.pdf#page=1), [D21b §§1–3](../review/D21.pdf#page=5), [D21c §§1–3](../review/D21.pdf#page=9), [D21d §§1–3](../review/D21.pdf#page=13), [D21e §§1–3](../review/D21.pdf#page=18) |
| [21–23](../review/D24.pdf#page=21) | Physical assembly and scaled comparison | [D22a](../review/D22.pdf#page=1), [D22b](../review/D22.pdf#page=5), [D23a](../review/D23.pdf#page=1) |
| [24–25](../review/D24.pdf#page=24) | Separate uniform unscaled estimate | [D22d](../review/D22.pdf#page=14), [D22e §§1–2](../review/D22.pdf#page=18), [D23g §§1–7](../review/D23.pdf#page=27) |

## Hypotheses and order of choices

1. Use the exact scalar equation, the slice-preserving affine charts
   of [the conventions](../notes/notation.md), spatial inhomogeneous
   blocks and positive component norms. The smooth estimates assume
   $q=dF\in C_J H^\infty$, $0<|J|\le1$. Uniformity is over the compact
   family $|p|\le A+1$, $Q_p\ge3q_*/4$. The graph need not be
   close to the horizontal plane in physical coordinates.
2. Fix the spatial symbols and one smooth annular plateau. In
   [D24b §§4–5](D24-waves.md) fix the spatial bump accordingly, fix
   the thickness for absorption on each piece, then the relative
   source mass, the comparison band and the input cutoff. Finally
   choose $\varepsilon,\delta$ for both slab budgets. The $K$ in
   the one-form comparison may be much shorter than a grid cell.
   All inputs are unrestricted spatially until the indicated output
   projection, apart from the explicitly band-limited scalar comparison.
3. [D24c §2](D24-bootstrap.md) has a separate thickness in the energy
   comparison. Take it small first, then the slope bound for the
   support, then the integrated bound. Use the minimum with the
   short-interval slope threshold. Choose $c_0$ by both strict
   inequalities of §3. The quantitative conclusion is
   $E\le C_1E_0$ and $m_K\le C_2 |K|^{2/3}E_0^2$. A larger smooth
   norm ensures continuity of the moving face. It does not enter
   $C_1,C_2$ or $c_0$.
4. For [D24d](D24-variation.md) the scalar time profile is signed
   and has moments $1,0$. Choose its thickness before reducing the
   slope bound. Reduce $c_0$ by fixed factors for $C_1$, the metric
   ball and Jacobi absorption. This covers every subinterval,
   including those crossing zero by splitting the graph bounds
   at zero. Each smooth data segment may use its own $H^6$ slope
   bound to justify the derivative. The difference estimate (5)
   has no such dependence.
5. [D24e](D24-limit.md) accommodates the common cutoff norm once.
   The smooth energies for $m=\lfloor s\rfloor$ have constants
   depending on $m$ with the same smallness threshold. The perturbation
   ball is open. For comparison the initial and intermediate restarts
   and the patched datum must lie inside it. The extension radius
   of a competitor may depend on the compact cone and both local
   bounds. It does not shorten the constructed interval. Competitors
   have locally bounded top pairs up to the faces at order $7/3$,
   almost everywhere positive $Q$ and a locally integrable current
   in the interior. Strictness on the cone is required for the first
   graph. The data and the competitor traces are ordinary pairs.
6. [D24f](D24-physical.md) fixes the two-perturbation allowance before
   the separation between close and distant slopes, then the cutoff
   data size and finally $c(A,q_*)$. The smallness of $R^{1/3}M$
   follows from the chosen radius. For (4) also meet the single-graph
   test on balls of radius $12R$. No smallness of the physical
   $L^2$ height or the extra derivatives at $s>7/3$ is required.

## Proof reductions

- The coordinate case of D13d and D13e §§1–3 proves D10a (3)
  from the scalar grid estimate and D08 alone. The frame case
  then uses D13b §1. D15c uses an affine-exact average for the
  free scalar. The disk recovery of D09, D10b–c and D15b is
  optional. No estimate of angular widths below $\lambda^{-1}$
  enters.
- For $S'$ forcing use the full free estimate and duality
  on one source tree. At each depth restrict both entries
  of the state, without differentiating time indicators.
  The worst power is $2^{-7l/10}$. There is no need to
  commute a projection through the evolution. This gives the
  two mixed norms but skips the stronger frequency conclusion
  in D16c (1).
- In D24e (1) the summation uses only
  $2^{-(s-1/2)(l-k)}$ below the input and
  $2^{-(m+1-s)(k-l)}$ above it. A single smooth output
  suffices in the latter estimate. D19b–c, the fourth norm
  of the difference of velocities, D17g, D18c–g, the finer
  estimates of D19f, the endpoint sequence spaces, contact
  examples and regularity of the data map beyond continuity
  are independent of this implication. D21d applied locally
  suffices for comparison with a rough solution. The stronger
  conclusions of D20 and D21b §4 can be left aside.
- No specialized paper estimate was imported. D07c §3 proves
  the time convolution estimate, D14a §4 the differentiated
  product bound, D16b §1 the spatial square sum and embedding,
  and D16c the time restriction argument used here in a simpler
  form. The proof uses elementary Fourier analysis, integration
  and inequalities, Sobolev compactness on bounded sets,
  approximation, ODE existence and elementary functional analysis.
  D01–D04 identify the original questions only. No result of
  the parent project is used.

## Independent checks and failed shortcuts

Three independent derivations examined the phase and one-form
comparison, the moving face and smooth energy, and the normalized
flow. Three fresh referee passes examined D24b–c, D24d–e §2,
and the physical argument from D24e §3 onward. The following
points were checked or corrected in the guide.

- For $G=i f\,dx^1$ on the plane the bilinear expression
  $S[G] (T,e_0)$ equals $-f^2/2$ for real $f$. For complex
  residuals add the real and imaginary currents, as in D08c.
  A spatial annular cutoff would also kill fixed low initial
  data in the D14 limit. The regularizer $\chi_0$ is one
  on the unit ball.
- **A false weakening of the source hypothesis.** On the flat
  graph take $g_\lambda$ of $L^2$ norm one supported in frequency
  on $\lambda\le|\xi|\le2\lambda$ and set
  $G(t)=\lambda^{3/5}\cos(t|D_x|)g_\lambda$ on $[0,1]$.
  The $L^{20/17}_t H^{-3/5}_x$ norm stays bounded. The momentum
  of the pulled-back source state at zero in D24d §3 is
  $$
   -\lambda^{3/5}\int_0^1\cos^2(t|D_x|)g_\lambda\,dt
   =-\lambda^{3/5}\left(\tfrac12+
             \frac{\sin(2|D_x|)}{4|D_x|}\right)g_\lambda .
  $$
  Its $H^{-1/2}$ norm has order $\lambda^{1/10}$. Keep
  $G\in L^{20/17}_tL^{5/4}_x$, with the density included.
  The counterexample concerns the weaker assumption alone.
- A cutoff velocity bump $\rho^{1/3}\eta(x/\rho)$ has bounded
  homogeneous slope norm at $4/3$ and $H^{-1/2}$ cost
  $O(\rho^{11/6})$. For $\eta(0)\ne0$ the sample has size
  comparable to $\rho^{1/3}$. Use nonnegative averages and
  the $2\epsilon$ term in D24f (3). The two timelike slopes
  $(2,\pm2,0)$ have a nontimelike midpoint. Smooth speed and
  the far-plane comparison require no timelike interpolation.
- The separate unscaled trace estimate subtracts the two
  time faces before applying a low spatial cutoff. The
  [single-time conversion test](../review/D23.pdf#page=34)
  remains relevant. Controlling the velocity only by the
  rescaled norm or converting momentum at one face misses
  this cancellation.

The local scripts check identities, powers and files. The guide
has a 27-page offline print with an outline and a matching TeX
source. There is no native TeX engine in this environment.
Neither script checks nor the independent AI passes certify the proof.

## What remains

I found no specific unclosed estimate in the stated implication.
The detailed arguments still need review as one proof. The
[next task](D25.md) begins a self-contained two-dimensional
manuscript with the fixed-time operator estimate. This is an
exposition and verification step. Sharpness of $7/3$ in the
graph gauge and comparison across simultaneous loss of strict
timelikeness remain open, outside this implication.
