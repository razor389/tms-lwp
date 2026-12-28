# D18 · Audit of stability on a smooth data segment

23 December 2026 · [Question](D18.md) · [PDF](../review/D18.pdf) · [Reader](../review/D18.html) · [TeX](../review/D18.tex)

## Result

[D18a (1)–(2)](D18-segment.md) recovers [D03c §2](D03-flow.md)
and its short interval refinement under D13–D17. Use a fixed
[normalized harmonic chart](../notes/notation.md) with $|p|\le A_1$,
$Q_p\ge q_1>0$. Take $D,\widetilde D$ in every
$\mathcal H^m=H^m\times H^{m-1}$ for integer $m\ge1$. Put
$E_\sigma=\max_{D'\in\{D,\widetilde D\}}\|(D'_1,\partial_xD'_0)\|_{H^{1+\sigma}}$.
Only $E_{1/3}$ has to be small. The solutions on $I=[-1,1]$
are the ones constructed by [D14a (1)](D14-energy.md).

For $\Delta F=F-\widetilde F$, $D_*=D-\widetilde D$
and every closed interval $K\subset I$ with $0<h=|K|\le1$,
$$
\begin{aligned}
 \sup_I\|\Delta F[t]\|_{\mathcal H^{1/2}}
  &+h^{-1/20}\|\Delta F\|_{L^{20/3}_K L^5_x}
   +h^{-3/56}\|\Delta F\|_{L^8_K L^{14/3}_x}\\
  &\lesssim\|D_*\|_{\mathcal H^{1/2}} .
\end{aligned}
$$
For $1/6<b<5/6$ we also have
$$
 \left(\sum_j\sup_I\|P_j\Delta F[t]\|_{\mathcal H^b}^2\right)^{1/2}
   +h^{-1/12}\|\Delta F\|_{Y_{b-5/6}(K)}
      \lesssim_b \|D_*\|_{\mathcal H^b}.
$$
Here $Y$ takes $L^4_K L^\infty_x$ before the spatial block
square sum. All three powers are sharp. These are uniform
estimates for smooth solutions. The rough limit and its
uniqueness class require further steps.

## Proof checks

- [Pages 1–6](../review/D18.pdf#page=1) differentiate the
  solution obtained from the straight data segment.
  [D18a (7)](D18-segment.md) keeps the negative $H^{00}$
  in the signed residual. [D18b (1)](D18-derivative.md)
  gives the quadratic Taylor error on each fixed smooth
  path. Taking the same quotient backwards proves continuity
  of the derivative at both ends. After parameter integration
  the high norms are absent. [D17a (1)](D17-geometry.md)
  applies on any observation interval by the uniform
  D14a slope bound at either face.
- [Pages 7–9](../review/D18.pdf#page=7) pass from each
  normal state to its own ordinary trace. The $L^\infty$
  bound on $a_q^{-1}$ alone would miss the output projection.
  [D18c (5)](D18-vertical.md) uses a high coefficient tail
  and output Bernstein, with decay $7/12$ up and $5/6$
  down in the weighted fourth norms. Both include the ball.
- [Pages 10–12](../review/D18.pdf#page=10) use an exact
  small graph concentrated around any prescribed midpoint
  for either sign. [D18d §3](D18-sharpness.md) uses one
  sequence independent of the interval for countable
  covers. A numerical pulse example leaves open the
  corresponding statement for arbitrary closed sets
  measured by their Lebesgue measure alone.

## Which endpoints follow

[Pages 13–20](../review/D18.pdf#page=13) refine [D17g (7)](D17-orders.md).
Keep both frequencies of the second form, incorporating
the metric coefficients before projecting. When the
source frequency $j$ and wave frequency $k$ are separated,
a form must have index at least $\max(j,k)-4$.
With $\alpha=\sigma-1/3$ the [resulting matrix](D18-frequency.md)
before free propagation is bounded off the central band by
$$
      e_{\max(j,k)}\,2^{-2\alpha\max(j,k)}2^{-|j-k|/3},
              \qquad \sum_r e_r\lesssim E_\sigma^2.
$$
At $\alpha=0$ [D18f §2](D18-endpoints.md) gives the upper
endpoint $b=5/6$ with sequence exponent one and the
lower endpoint $b=1/6$ with exponent infinity. A single
spike in $e_r$ leaves a long row of ones at the upper
order, or a long column at the lower. This majorant
alone has no uniform square sum estimate there.

For $1/3<\sigma<5/12$ and bounded $E_\sigma$, the weighted
source matrix sums absolutely up to $|b-1/2|=2\sigma-1/3$.
In particular at $s=19/8$ the Sobolev range includes
$[1/12,11/12]$. At $\sigma=5/12$, [D18f (5)](D18-endpoints.md)
gives the ordinary energy at $b=0,1$ with time supremum
outside the Hilbert norm and a supremum over fourth norm
blocks. The free propagation kernel loses summability
at those orders.

## Limitations and exact examples

[Pages 21–25](../review/D18.pdf#page=21) separate the scalar
four-factor tests from the graph equation. At $s=7/3$
the former grow like the square root of the number of
low frequencies at the two Sobolev endpoints. Those
endpoints for the equation remain open. On actual graphs
over $p=0$, [D18g §§2–5](D18-limits.md) require
$-\sigma\le b\le1+\sigma$ for a uniform Lipschitz estimate
in $\mathcal H^b$ at bounded $E_\sigma$. The first obstruction
uses the phase shift of a traveling wave, the second a
nonoscillatory term in the velocity at time $\tau/\lambda$.

[Pages 26–27](../review/D18.pdf#page=26) concern the top
order $s=2+\sigma$, $1/3\le\sigma\le5/12$. In the open
small slope domain at $p=0$, the height map at $1/2$
on smooth data fails uniform continuity in every nonempty
open subset in $\mathcal H^s$. Any extension into $H^s$
is nowhere Fréchet differentiable. The four translated
data in [D18g §7](D18-limits.md) are within $O(\delta)$
of any given datum. Their alternating sum is $O(\delta^3)$
in the data norm while the observed heights have an
alternating sum of size at least $c\delta$ in $H^s$.
These statements allow continuity at every datum.

## Review record

Three independent AI derivations treated the segment,
products and sharpness. Four fresh AI reviews covered
the core estimates, the refined source matrix, the
exact and numerical tests, and the two top norm corollaries.
The written proof uses the direct two-order argument
for the common sequence in D18d and the quadratic error
at unit parameter step in D18g. The latter keeps all
unit scale bounds uniform in the phase. The card now
specifies intervals. No D03–D04 conclusions were assumed.

The [local checks](../tools/check.py) include 420 block
ratios, 11712 separated exponents and 119 signed jets.
All 29 page starts, PDF outline, TeX braces and environments
were checked. The PDF comes from the offline reader.
Native LaTeX compilation and human verification remain open.
Neither the referee passes nor the finite tests certify
the proof.

[D19](D19.md) next tests convergence of the truncated
flows in the top norms and continuous dependence in one
fixed chart. Uniqueness among distributional competitors
is a separate step.
