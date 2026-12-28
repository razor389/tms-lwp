# D12 · Audit of propagation from either time face

22 December 2026 · [Question](D12.md) · [PDF](../review/D12.pdf) · [Reader](../review/D12.html) · [TeX](../review/D12.tex)

## Result and inputs

[D12a–c](../review/D12.pdf#page=1) reproduce [D02 (8)–(11)](D02-01.md)
and the first line of D02 (1) under temporary bounds. Work on
a given smooth timelike minimal graph in the [normalized harmonic
chart](../notes/notation.md), with $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C_J H^\infty$, $0<|J|\le1$. For either time face $t_0$
and $1/3\le\sigma\le7/8$, assume
$$
 E=\sup_J\|q\|_{H^{4/3}}\le e_*,\qquad
 \mathcal I(J)=\int_J\sum_{l\ge0}2^l\|P_lq(t)\|_\infty^2\,dt\le m_* .
$$
For sufficiently small thresholds depending only on the plane bounds
and fixed cutoffs,
$$
 \|q\|_{X_{1+\sigma}}+\|(\partial q,\Theta,w)\|_{X_\sigma}
       \lesssim\|q(t_0)\|_{H^{1+\sigma}}=E_{\sigma,0},\qquad
 \|V\|_{X_a}^2=\sum_{l\ge0}2^{2al}\sup_J\|P_lV(t)\|_2^2 .
$$
All components use positive norms with $dt,dx$ and spatial blocks.
The derivative includes time. Neither higher smooth norms nor the
number of scales enter the constants. For small $E$ and arbitrary
finite $\mathcal I(J)$, [D12c §4](D12-propagation.md) gives the
same estimate with an extra factor $C\exp(C\mathcal I(J))$.

The required inputs are the slice bounds and tangent projections
of [D08a](D08-frame.md), the [one-form current](D08-current.md),
[D11a (2)](D11-energy.md), the [increments](D11-increments.md) and
[D11c (1)](D11-translations.md). The true equation is used before
smoothing. No dispersive estimate or conclusion of D02 is an input.

## The short window

The first unjustified extension of [D08b §2](D08-chord.md) would
be to choose a time with $B\lesssim D$ for
$D=r^{-1}\int_{J\cap[t-C_0r,t+C_0r]}B$ when $|J|=8\eta r$
and $\eta\downarrow0$. The window may have length $8\eta r$.
In [D12f (2)](D12-tests.md) smooth finite-energy data with
$p=0$, $F(0)=0$, $\partial_t F(0)=a f$, $a=c_0\eta$, give at a
fixed $r$ and suitable endpoints
$$
 |\Xi_0^0|\gtrsim_{r,f}a^2,\qquad
 D(D+B_P+B_R)\lesssim_{r,f}\eta a^2 .
$$
Thus even the resulting stronger chord inequality fails in this
range. The earlier proof in its original range is unaffected.

[D12a (6)](D12-chord.md) joins $P=(t,x)$ to $(t,y)$ and then to
$R=(t',y)$. Project the partial frame derivative before integrating
along the path, and sum the two projected tails separately. This gives
$$
 |(e_c^P+e_c^R)\vartheta|
 \lesssim B(t)^2+B(t')^2+
             r^{-1}\int_{[t,t']_*} B^2,\qquad c=0,1,2.
$$
The bound holds for $|R-P|\le C_0 r$ without a lower bound on
$|J|/r$. For $d=\eta r$, $8d\le|J|$, $\delta_p=E(|p|+E)\le c\eta$,
both one-sided supports satisfy $d/2\le\iota(t'-t)\le3d$.
The density ratio differs from one by $O(E^2r^{2/3})$.
[D12b (5)](D12-averages.md) integrates in time at fixed spatial
displacement and costs only $O(\delta_p)$ relative to the spatial
kernel size.

## Propagation and refinements

[D12b (6)–(8)](../review/D12.pdf#page=6) include the positive
divergence in the raw commutator, both derivatives of the mass
quotient, both frame slots in the Codazzi source and the single
coframe correction. Fix each displacement before integrating in time.
With the sequences in D12b (1), this yields
$$
 R_j^\iota\lesssim\mathfrak d_j(\eta),\qquad
 Z_j^\iota\lesssim\eta^{-1}\mathcal I(J)\mathfrak d_j .
$$
[D12c §§1–3](../review/D12.pdf#page=8) use the current once per
half, paying both comparison errors at their common midpoint.
For $8\eta r_j>|J|$ the single sequence $\Omega(\eta)$ controls
all time differences. The ball uses D11a. Consequently
$$
 W_\sigma\le C E_{\sigma,0}
       +C\big(\eta^\sigma+\eta^{-1}\mathcal I(J)\big)H_\sigma .
$$
Choose $\eta$, then $e_*$, then $m_*$. Inserting D11a (2) gives a
coefficient below $1/2$ on $W_\sigma$. This finishes the proof
independently of the following refinements.

- [D12d (1), (7)–(8)](D12-transfer.md) give
  $R_j^\iota\lesssim\eta\mathfrak d_j$ and a separate comparison
  with the flat first order system. At each frequency the two
  averages of that evolution have conjugate diagonal entries in
  a common orthonormal basis. At the midpoint their norms agree.
  [D12f (3)](../review/D12.pdf#page=19) shows that the actual
  vectors can differ by order $\eta a$.
- [D12e (1)–(7)](D12-source.md) retain the cancellation of $k'$
  after both mass derivatives. The coefficient of each intermediate
  $\mathfrak d_l$ is $\eta^{-1}2^{-(l-j)/2}d\mu_l=2^{(l-j)/2}$.
  With D12d this gives
  $W_\sigma\lesssim E_{\sigma,0}+
  (\delta_p+\mathcal B_\sigma(\eta)\mathcal I(J))H_\sigma$,
  where $\mathcal B_\sigma(\eta)\lesssim\eta^{-1/6}$ uniformly.
  The extra $\eta^{-1}$ in the absolute pointwise kernel bound is
  necessary by [D12f §2](../review/D12.pdf#page=18). Optimality
  after integration remains open.

## Checks and limits

Three independent AI derivations addressed the chord, the
normalized commutator and the transfer through the midpoint.
Three fresh AI referee passes found no blocking inference under
the stated inputs.

- The first checked the endpoint costs, support down to $|J|=8d$,
  Jacobians, fixed-displacement integrals, strict absorption and
  the extension by partition of $\mathcal I(J)$.
- The second checked the weak spatial test, the $L^2_x$ variation
  of the projected increments and the independent normalized
  average. D12e §4 now displays the full kernel derivative with
  $|\partial_y\varrho|$ and cites the estimates for the isolated
  $k'$ term.
- The third checked the signed rows of the flat evolution, the
  product estimates down to the ball, the smooth series used for
  the examples and their leading coefficients.

The [consistency checks](../tools/check.py) include 600 support
tests, exact polynomial time moments, 36 pairs of flat multipliers
and 30 source sums. The 21-page PDF is printed from the offline
reader. Native LaTeX compilation remains untested. Neither the checks
nor the AI reviews establish the full well-posedness result.

The next question is [D13](D13.md). It asks for the same summable
bound on every short interval for a fixed spatial frequency, then
strict improvement of the temporary bounds. Construction, stability,
uniqueness and continuous dependence remain separate steps.
