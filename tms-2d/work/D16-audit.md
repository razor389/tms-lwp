# D16 · Audit of scalar propagation at half a derivative

22 December 2026 · [Question](D16.md) · [PDF](../review/D16.pdf) · [Reader](../review/D16.html) · [TeX](../review/D16.tex)

## Conclusion

[D16a (2)](D16-energy.md) recovers the scalar estimate
[D03b (1)](D03-stability.md) independently of D03 and
D04. Its inputs are the quantitative estimates of D08,
D10 and D15, and for the time gains D13. Take a smooth
exact minimal graph in the [normalized chart](../notes/notation.md)
with $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C_J H^\infty$,
$\sup_J\|q\|_{H^{4/3}}\le e_*$ small and $\mathcal I(J)\le1$,
$0<|J|\le1$. Use closed subintervals $K\subset J$ of
length $h>0$ and $s_0\in K$. Put
$$
\begin{aligned}
 S(K)&=L^{20/3}_K L^5_x,& S_0(K)&=L^8_K L^{14/3}_x,\\
 \alpha_S&=1/20,& \alpha_{S_0}&=3/56,\\
 \pi_z&=-\varrho H^{0\beta}\partial_\beta z,&
 \mathcal H^\theta&=H^\theta\times H^{\theta-1}.
\end{aligned}
$$
For $Z_z=(z,\pi_z)$, $\square_{\mathbf g}z=f$ and
$R=S$ or $S_0$ the estimate is
$$
\begin{aligned}
 &\sup_K\|Z_z\|_{\mathcal H^{1/2}}+
 h^{-1/20}\|z\|_{S(K)}+h^{-3/56}\|z\|_{S_0(K)}\\
 &\qquad\lesssim
 \|Z_z(s_0)\|_{\mathcal H^{1/2}}
      +h^{\alpha_R}\|\varrho f\|_{R'(K)}.
\end{aligned}
$$
The norms use $dt,dx$ in that order, with time outermost.
Constants are uniform in higher norms, subintervals, trace
times and both orientations for fixed plane bounds and
cutoffs. In the free case $s_0$ may be anywhere in $J$.

## Proof and dependencies

- [Pages 1–4](../review/D16.pdf#page=1) give the canonical equations
  with shift. The source in the momentum equation is $-\varrho f$.
  Solve first with smooth coefficients by the regularization of
  [D14a (4), (6)](D14-energy.md). Use [D08a (1)](D08-frame.md)
  and [D08c (1)–(3)](D08-current.md) on $dz$ at order one.
  Recover the height ball by time integration and use terminal
  tests in the conserved pairing for order zero.
- [Pages 5–7](../review/D16.pdf#page=5) prove the spatial
  square sum, its mixed-norm dual and the two free bounds.
  Use [D15a (2)](D15-chord.md) on $z$ and
  [D10a (2)](D10-oneforms.md) on $dz$. The pieces are cut
  by $(1+B^2)dt$ and the last remainder counts. At output
  $\lambda=2^j$ the fourth norm weighted by $\lambda^{-1/3}$
  gains
  $$
    M_j=\min(h\lambda^{2/3},\lambda^{-1/3}+h+\mathcal I(K))^{1/4}.
  $$
  This is uniformly bounded. [D13a (2)](D13-dispersion.md)
  at either face of $J$ gives $M_j\lesssim h^{1/12}$.
  The weight in $S_0$ retains the additional factor
  $\lambda^{-1/84}$ after interpolation.
- [Pages 8–10](../review/D16.pdf#page=8) project the density
  times the source at frequency $2^k$. The pairing tests
  the free height at order $1-d$, followed by free output
  at order $d$. Minimizing over $d=0,1$ retains exactly
  $2^{-|j-k|/2}$, including both balls. Splitting a second
  time at half order would cost $1+|j-k|$. For each $k$
  and each side of $s_0$, bisect the normalized source mass
  mixed with normalized length. Disjoint targets at level
  $l$ give the summable factors $2^{-3l/5}$ or $2^{-5l/8}$.
  The remaining integral tends to zero uniformly in trace
  time by [D16c (3)](D16-retarded.md). Equation (8) there
  sums after the time suprema.
- [Pages 11–12](../review/D16.pdf#page=11) give strong
  continuity, completion in the data and source norms, and
  uniqueness by testing the two weak equations against a free
  smooth state. This keeps the background fixed.

## Concentration and trace tests

[Pages 13–14](../review/D16.pdf#page=13) use $h=\lambda^{-1}$.
The two free powers, the fourth norm gain and all corresponding
forced powers are attained on the plane. The tests leave the
optimal decay between separated frequencies open. The numerical
choice $B^2=h^{-1}$ on $h=\lambda^{-2/3}$ defeats a gain
from the total mass bound alone, and is excluded by D13a (2).

[Pages 15–18](../review/D16.pdf#page=15) give a further trace
result from energy alone. Let
$\varrho\square_{\mathbf g} z=G+\partial_\alpha J^\alpha$
and use $H_h^{-1}$ with weight $(h^{-2}+|\xi|^2)^{-1/2}$.
For a distributional height with finite right side,
$$
 \sup_K\|(z,\pi_z+J^0)\|_{L^2\times H_h^{-1}}
 \lesssim h^{-1}\|z\|_{L^1_K L^2}
    +\|G\|_{L^1_K H_h^{-1}}+\sum_\alpha\|J^\alpha\|_{L^1_K L^2}.
$$
Average the distributional symplectic pairing in time.
Identify the resulting continuous pair by a forced smooth
test whose two cutoff transitions are free. This gives
uniqueness in $L^1_K L^2$ for the scalar problem with
prescribed recovered data. A temporal divergence may
produce a jump in $\pi_z$. The bound does not define a
pairing between two order-zero states, as the example
of [D15d §6](D15-sharpness.md) illustrates.

## Review and limits

Four independent AI derivations treated the energy,
free sums, forcing and the recovery of traces. Three
fresh AI referees checked the resulting arguments.

- The free review checked D08, D10, D13 and D15 against
  the stated hypotheses and tested the short powers.
- The forced review checked the complementary orders,
  endpoints, diagonal remainder and completion. Both
  reviews found the implications supported.
- The trace review confirmed the shift and adjusted momentum
  and identified a quantifier to correct. The interval
  condition is now explicit in D16b, D16c and D16f.
  On the disconnected set $[0,\epsilon]\cup[1/2,1]$
  take a flat unit $L^2$ displacement with zero velocity
  on the first component and the zero solution on the
  second. The trace supremum is at least one, whereas
  the height average is $O(\epsilon)$. The jump test
  in D16f also specifies compactly supported smooth data.

The [checks](../tools/check.py) include 2080 frequency and
length pairs, 2064 oriented prefixes and 40 finite tests
of the two signs in the pairing with variable shift.
The PDF was printed from the offline reader. Its 20 page
locations and outline and the TeX braces and environments
were checked. Native LaTeX compilation remains untested.
Neither these checks nor the AI reviews certify the proof.

[D17](D17.md) next tests the Jacobi potential and the
change from vertical to normal traces. The nonlinear
flow and uniqueness on changing rough backgrounds remain
separate steps.
