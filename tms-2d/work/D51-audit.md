# D51 · Audit of observation with separate bounds

24 December 2026 · [Question](D51.md) · [PDF §35](../review/D51.pdf#page=329) · [TeX](../tex/separate.tex) · [Reader](../review/D51.html#sec:separate) · [Next calculation](D52.md)

## Statements and assumptions

Assume [(2.6)](../review/D51.pdf#page=7) on a given smooth exact graph
in normalized harmonic coordinates with $|p|\le A_1$, $Q_p\ge q_1>0$.
Take a nonzero smooth compactly supported spatial annular symbol,
$\lambda=2^j\ge2$, $r=\lambda^{-1}$. For smooth $z$ and sources in
[(34.1)](../review/D51.pdf#page=308), let $Z_I\le A$ and
$\mathcal F_r(I)\le D$ with $A>0$, $D\ge0$, $1\le\kappa\le2$.
All statements about suprema allow real inputs, complex output
symbols and either pure source class. Norms use $dt\,dx$ except
for observations with the specified finite positive measure $\mu$.
Smallness thresholds are uniform in scale, interval, bounds on
the wave and source, grid, measure and higher graph norms.

* [Theorem 35.1](../review/D51.pdf#page=329) proves
  [(34.36)](../review/D51.pdf#page=328). With $m_*=1+\lfloor D/A\rfloor$
  the exact order in $L^4(\mu)L^\infty_x$ is
  $\lambda A S_{m_*}^{1/4}$ where $S_m$ sums the $m$ heaviest
  half-open cell masses. The normalized ordinary grid norm has
  sharp size $A M^{1/4}$, $M=\min(m_*,N_0)$,
  $N_0=\max(1,\lfloor |I|/r\rfloor)$.
* [Theorem 35.2](../review/D51.pdf#page=330) gives sharp
  $\mathcal N_{I,2}$ size $A(MR_\kappa)^{1/4}$ on the plane for
  $R_\kappa=\min(M,1+\log(N_0/M),(2/\kappa-1)^{-1})$.
  On every graph the same lower bound holds and the upper bound
  uses $R_2$ with reciprocal infinity. Thus at $\kappa=2$ these
  agree. One unit atom anywhere in each nonempty half-open
  cell gives the same results after multiplying by $\lambda$.
* [Theorem 35.3](../review/D51.pdf#page=335) gives the sharp
  $L^{4,2}(\mu)L^\infty_x$ size $\lambda A\sqrt{\mathfrak C_{m_*}(\mu)}$
  at $\kappa=2$ on every graph. The upper bound holds for all
  $\kappa$. The finite maximization in [(35.13)](../review/D51.pdf#page=335)
  retains distances between occupied cells. For fixed $\kappa<2$
  the plane has the ordinary rate up to constants depending
  on $\kappa$ by [(35.47)](../review/D51.pdf#page=358).

## Ordinary observation

Separate the $dt$ source costs on at most $m_*$ consecutive pieces.
[Theorem 34.1](../review/D51.pdf#page=308) on each with the same grid
gives [(35.5)](../review/D51.pdf#page=331). Charge the heaviest cells
pointwise and use $p_i\le S_{m_*}/m_*$ on the rest. A closed
length $r$ window intersects at most two half-open cells.
The origin therefore changes $S_m$ by a factor at most two.

For $D<A$ prescribe a real displacement $V_\lambda$ of unit
$L^2$ size at $s_0$, with zero momentum. By [(35.6)](../review/D51.pdf#page=332)
its ordinary velocity is $\beta^i\partial_i V_\lambda$.
The [smooth construction](../review/D51.pdf#page=80) accepts these
data and the terminal test data $(y,\pi_y)(t)=(0,h)$.
The commutator with the symmetrizer costs the inverse smoothing
frequency by the first moment. Those bounds can use higher graph
norms. For the uniform estimate pair by [(35.7)](../review/D51.pdf#page=332)
and use [Proposition 12.1](../review/D51.pdf#page=39) in either
time direction. This gives $Z_I\lesssim1$, avoiding the
$\lambda|I|$ cost of integrating the gradient. The pairing is
only used for the two smooth Sobolev waves. Taking a derivative
of a free wave as the scalar would generally give a source
$-\varrho(\partial_l H_q^{\alpha\beta})\partial_{\alpha\beta}y$.

For $D\ge A$ use the [disjoint pulses](../review/D51.pdf#page=334)
in a largest residue class modulo three. Each selected cell
retains its full center even outside $I$. The two source
representations follow from harmonic coordinates. Each weighted
cost is at most $C_Q a A$ per pulse with $m_* A\le2D$.
The calculation agrees with [D15d](D15-sharpness.md).

## Arbitrary measures and the Lorentz bound

For nonnegative finite weights $w$ the norm of the matrix with
entries $\sqrt{w_iw_j}(1+|i-j|)^{-1/2}$ is $\Lambda(w)$.
Taking the supremum of weighted square norms at $\Lambda(w)\le1$
gives the [sequence norm](../review/D51.pdf#page=336).
For a run of length $N$, testing on its restricted vector of
square roots gives $\sum w_i\le\sqrt N$. Applying that count
to $N$ arbitrarily separated sites would fail.

The [comparison kernel](../review/D51.pdf#page=29) controls the Gram
matrix with one event per closed cell. Weighting yields
[(35.18)](../review/D51.pdf#page=337). In [§19](../review/D51.pdf#page=76)
use the square mean on the parameter cube and the actual square
sum of the projection error. The norm is dominated by $\ell^2$.
Its square cover retains the coefficient $C\sqrt{2\eta}$ for
source pieces of relative cost $\eta$. Choose $\eta$, the band,
then the smallness thresholds as in [(35.19)](../review/D51.pdf#page=338).
For scalar recovery only a fixed number of integer translations,
the full consecutive run bound and the $\ell^1$ source sum are
needed in addition. This gives [(35.20)](../review/D51.pdf#page=339).

Order positive cells by decreasing observed supremum. Give
each mass $p_i$ the increment $d_i$ of the square root of the
cumulative mass. The resulting density $d_i/p_i$ gives
$\nu(E)\le\sqrt{\mu(E)}$ even with atoms, by linear interpolation
under the square root. Equality holds for unions of initial
segments of the ordering. Assign each cell to the earliest
piece containing its first maximizing time. Consecutive order
is preserved even at shared edges. This proves the upper bound
by summing the matrix norms of the resulting blocks.

For the converse, use the [positive real part](../review/D51.pdf#page=341)
of a Gaussian angular integral on the ray. The change
$v=\sqrt2\sin(\theta/2)$ makes the phase quadratic.
The cutoff error is exponentially small in the inverse
squared width with one power of time decay. Use a nonnegative
principal vector on each block in [(35.25)](../review/D51.pdf#page=343).
In [(35.26)](../review/D51.pdf#page=343) divide by $\sqrt{d_i}$
before integrating squares against $\nu$, so the cell mass
enters only once. Select one parity of blocks, leave $r/4$
for transitions and take a single real or imaginary part after
the weighted square estimate. The spatial inverse divergence
acts only on an annulus.

For $D\ge A$ [translate](../review/D51.pdf#page=345) the finite
family out to spatial infinity where $\mathsf a\to m^{-1}$.
The two corrections are $(\mathsf a-m^{-1})\partial^2z$
or $(\mathsf a-m^{-1})dz$ on translated waves. Their norms
tend to zero for fixed parameters. For $D<A$ solve the
homogeneous equation with the translated ordinary Cauchy
data and apply [(35.29)](../review/D51.pdf#page=346) to the
difference. No uniform spatial decay rate enters.

## The grid and the source exponent

The square cover and Cauchy on sorted ranks give the two
caps in [(35.30)](../review/D51.pdf#page=347) and
[(35.31)](../review/D51.pdf#page=347). The direct fourth-power
addition for $\ell^{4,2}$ would require a uniform constant
in place of $R_2$. The [packet construction](../review/D51.pdf#page=353)
uses disjoint intervals of lengths $4r\,16^j$ and angular widths
$c\,4^{-j}$. Each pulse costs $O_Q(2^{j\gamma_\kappa})$
in units of the height. Require $j\gamma_\kappa\le1$.
There are order $M/H$ pulses per range with $H\simeq R_\kappa$.
Each of the $H$ disjoint amplitude bands contributes at least
$c_Q A^2\sqrt{M/H}$ to the Lorentz square. The resulting
loss is real when $\kappa=2$. [Sparse atoms](../review/D51.pdf#page=357)
can have the ordinary rate even when the dense rate is larger.

On the plane, rescale to unit frequency and unit $L^2$ bound.
On an interval with cost $B\ge1$, a unit subinterval of cost
at most one supplies the displacement and adjusted momentum
$\partial_t w+PJ^0$ or else the count suffices.
Both oriented source terms in [(35.35)](../review/D51.pdf#page=349)
have minus signs. The large part after [(35.37)](../review/D51.pdf#page=351)
costs $O_Q(B^{1/\gamma_\kappa})$ in weak $\ell^2$ by the
plane kernel. The small part costs $O_Q(1)$ in $\ell^{4,2}$.
Truncating at $B^{-1/\gamma_\kappa}$ bounds the Lorentz
square by a constant. Apply this at dyadic $B$ and sum
[(35.40)](../review/D51.pdf#page=352). On a nonflat graph
the improvement depending on $\gamma_\kappa$ would require
a substitute for this response to a single source time.
It is left open and is independent of the next stability estimate.

## Review and dependencies

Independent derivations covered the current, ordinary sums,
packet packing, matrix formula and spatial splitting. Separate
fresh referees examined the grid and arbitrary-measure arguments.
A further referee read the assembled TeX. The explicit division
in the block integral and the distinction between the sequence
and the optical function are included. No external estimate
is imported. The [checks](../tools/check.py) test momentum signs,
partial masses, angular integrals, block weights, separated cells,
source powers and packet counts. These are finite diagnostics.
The mathematical argument and earlier inputs await human review.

[Next](D52.md) is [(35.48)](../review/D51.pdf#page=359)
and its half-order spacetime application. The rough Cauchy
problem, stability, uniqueness and localization still require
their manuscript proofs.
