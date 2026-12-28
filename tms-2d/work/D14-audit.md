# D14 · Audit of the common smooth lifespan

22 December 2026 · [Question](D14.md) · [PDF](../review/D14.pdf) · [Reader](../review/D14.html) · [TeX](../review/D14.tex)

## Conclusion under the previous smooth estimates

[D14a (1)–(3)](D14-energy.md) recovers the construction
in [D02 §9](D02-01.md). In the [normalized harmonic chart](../notes/notation.md)
the compatible data $q^{\rm in}=(F_1,\partial_xF_0)\in H^\infty$
need only be small in $H^{4/3}$. Fix $F_0$ itself.
For $|p|\le A_1$, $Q_p\ge q_1>0$ the smooth solution
exists on $[-1,1]$, with $Q(p+C^Tq)\ge Q_p/2$. The
uniqueness assertion compares smooth Sobolev solutions in
the coefficient ball. Both closed halves have the full
[D13a (1)](D13-dispersion.md) bounds for $1/3\le\sigma\le7/8$
with the time norms inside the frequency square sums.
The inhomogeneous height bound requires $F_0\in L^2$.

There are two continuations from the same local construction.

- [D14b §4](D14-limit.md) uses [D13c (4)](D13-count.md) to
  pay the Lipschitz coefficient in [D14a (5)](D14-energy.md).
  Its $H^3$ bound depends exponentially on the initial
  $H^{15/8}$ slope norm. This is finite for each smooth datum.
- [D14c (1)–(10)](D14-covariant.md) needs only [D13a (1)–(2)](D13-dispersion.md)
  at $\sigma=1/3$ to continue. With [D08a (1)](D08-frame.md)
  and [D08c (2)–(3)](D08-current.md) it gives for all integers
  $m\ge1$ and the same smallness threshold
  $$
   \sup_{[-1,1]}\|q(t)\|_{H^m}\lesssim_m\|q^{\rm in}\|_{H^m}.
  $$
  This supremum is taken after the spatial Sobolev sum.

The higher norms enter the individual restart radius.
The common existence interval is independent of them.
Both arguments cross the two outer faces as well.

## Construction and its failure lines

On pages 2–3, after moving the outer smoothing operator
the principal energy term contains $[J_R,\mathsf S]$.
The factor $R^{-1}$ from its first kernel moment cancels
the derivative of $J_R$. The slope factor
$|p|+\|v\|_\infty$ in D14a (5) uses the first coefficient
derivative in the single-factor terms and interpolation
in all multiple-factor terms.

On pages 4–6, the order three energy supplies a local
time $c_*/(1+\|q^{\rm in}\|_{H^3})$. At finite $R$,
$\partial_t(v_R)_i=\partial_i(v_R)_{\rm t}$ is generally
false. The correct row contains $J_R^2$. Spatial curl is
preserved. The exact-system residual costs $O_M(R^{-2})$
in $C_tL^2$, and comparison below both cutoffs improves
the convergence bound to
$$
 \|v_R-v_{R'}\|_{C_t H^a}\lesssim_m
 \min(R,R')^{a-m}\|q^{\rm in}\|_{H^m},\qquad 0\le a\le m.
$$
[D14d §1](D14-tests.md) tests both powers at time zero.
Only the limit has the exact mixed rows needed to
reconstruct $F$. Neither continuation uses D13 on a
regularized evolution.

## Why the higher estimate uses a different energy

[Pages 7–9](../review/D14.pdf#page=7) commute the full
covariant derivatives through the tensor Codazzi equations,
then contract with the frame in every slot except the free
one-form index. This uses the full first derivative of the
frame, including the skew part, only once. Each commutator
produces curvature acting on all remaining slots. Gauss
leaves three factors with a total of $m+1$ derivatives of
the slope after solving the time rows. With the largest
input in $L^2$, two other inputs supply the square sum
$B^2$ and leave positive relative frequency powers.
All returns to low output are included. The spatial
reconstruction has one third of a derivative to spare
in its summand. Using half of it to sum gives D14c (6)
and absorption by interpolation with the energy of $q$.

[Pages 10–11](../review/D14.pdf#page=10) show that even
on exact graphs a bound $|\mathcal H_m'|\lesssim_m
B^2\mathcal H_m$ fails for the coordinate energy at a
fixed nonzero temporal tilt. The cubic source of the
covariant system attains the stated order at $m=2$
before taking the energy pairing. Neither calculation
tests necessity of the height order $7/3$ for the flow.

## Independent checks and remaining questions

Four independent AI derivations covered the coordinate
energy, comparison of cutoffs, concentration tests and
higher energies. The proof retained here commutes before
frame contraction. A separate derivation commuting the
frame components would also require bounds for high
derivatives of the connection. The proof on pages 7–9
does not use that argument.

Three fresh AI referees checked the written calculations.

- The first checked the system, top products, comparison,
  reconstruction and restarts. In [D14b (4)](D14-limit.md)
  the square root can have a corner at zero. The derivative
  statement now says almost everywhere, which suffices
  for integration.
- The second recomputed the commutator and the signed
  trace by contracting the first curl identity, checked
  both dyadic sums and the recovery of all spatial slots.
  D14c §4 now explains continuity of the current derivative
  up to either face.
- The third checked the two frequency translates, the
  transport cancellation against $\partial_t\mathsf S$
  and the two connection terms in the direct sign test.

The [checks](../tools/check.py) include 135 interpolation
pairs, 243 trace-free symmetric tensors with all three
signs of the Lorentzian square and 12,183 derivative
distributions. The 13-page PDF was printed from the
offline reader. Native LaTeX compilation remains untested.
These checks and AI reviews do not certify the proof.

The [next question](D15.md) is the order zero scalar
estimate in [D03a](D03-scalar.md). Stability of the
linearization, construction and uniqueness in the rough
class, continuous dependence and localization remain
separate from this smooth result.
