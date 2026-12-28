# D15 · Audit of scalar recovery at order zero

22 December 2026 · [Question](D15.md) · [PDF](../review/D15.pdf) · [Reader](../review/D15.html) · [TeX](../review/D15.tex)

## Conclusion on a given smooth graph

[D15a (1)–(4)](D15-chord.md) recovers [D03a (1)](D03-scalar.md)
using the one-form estimate [D10a (3)](D10-oneforms.md).
Use the [normalized harmonic chart](../notes/notation.md)
and an exact smooth graph with small $H^{4/3}$ perturbation
slope throughout a closed interval $I$. The length of $I$
and the integral of $B^2$ are each at most $\delta\lambda^{-1/3}$.
For $r=\lambda^{-1}$, $\lambda=2^j\ge2$, take a fixed smooth
spatial annular output $Q_\lambda$. With
$Z_I=\sup_I\|z(t)\|_2<\infty$ and $f=\square_{\mathbf g}z$
we obtain for every smooth $z$ and every grid origin $s$
$$
 \left(\sum_{k\in\mathbb Z}\sup_{t\in I\cap[s+kr,s+(k+1)r]}
          \|Q_\lambda z(t)\|_\infty^4\right)^{1/4}
 \lesssim_Q\lambda\big(Z_I+r\|f\|_{L^1_I L^2_x}\big).
$$
Empty cells cost zero. Both faces are included. Only the
output is projected. For $f=0$ integrate over any measurable
$D\subset I$ to get
$$
 \|Q_\lambda z\|_{L^4_D L^\infty_x}\lesssim_Q
        \lambda^{3/4}\min(1,(\lambda |D|)^{1/4}) Z_I .
$$
The argument allows smooth
$\varrho f=f_\circ+\partial_\alpha J^\alpha$ with
$1\le\kappa\le2$ at cost
$$
 \mathcal F_r(I)=r^{2-2/\kappa}\|f_\circ\|_{L^1_I L^\kappa_x}
            +r^{1-2/\kappa}\sum_\alpha\|J^\alpha\|_{L^1_I L^\kappa_x}
$$
in place of $r\|f\|_{L^1_I L^2_x}$. Counting uses $dt$
for the sources even if the observation measure has atoms.
The constants are uniform in higher graph norms, the
wave, time direction, subsets, intervals and dyadic
scale for fixed plane bounds, cutoffs and output symbol.

## Where the derivative is saved

[Pages 1–4](../review/D15.pdf#page=1) differentiate a
fixed chord profile. At fixed integration point $R$ the
leading curl vanishes by symmetry. For the trace we fix
the center $P$ and use harmonicity of the immersion at $R$.
The tangent projection subtracts the spacelike normal
dyad. Both the source term and the normal term have a
minus sign in [D15a (10)](D15-chord.md).
[D08a (1)](D08-frame.md) controls the full coframe
derivative, [D08b (1), (4)–(5), (9)](D08-chord.md) the
center and normal errors. No integral norm of $dz$ occurs.

- [The disk proof](../review/D15.pdf#page=5) uses
  [D09a (2)–(4)](D09-disk.md). At the testing slice the
  jump retains $\varrho H^{00}/H_v^{00}$. The outward
  conormal and active time derivative change sign together.
  In [D15b (4)](D15-disk.md) the source term has positive
  sign and the regular Hessian error negative sign.
  Expand in the nine frame entries before using the
  one-form estimate. Twelve parameter derivatives suffice
  for the extra commutator weight. Keep the source in
  a time window until the cell sum in D15a (14).
- [The second proof](../review/D15.pdf#page=8) uses only
  one fixed profile per side and the harmonic coordinate
  identity $\partial_\alpha(\varrho H^{\alpha\beta})=0$.
  A signed time profile of unit integral and zero first
  moment removes the unknown velocity. A direct estimate
  of the difference of the two averages in [D15c §2](D15-average.md)
  would leave $C_\eta E(2+|I|/r)^{1/4}Z_I$.
  Commuting the output at fixed displacements replaces
  this by $C_\eta E(\mathcal N_I(Q_\lambda z)+r^{1/6} Z_I)$.
  Choose the relative width $\eta$ before the slope threshold.
  The projected supremum is finite before absorption.

## Sharpness and limits

[Pages 11–14](../review/D15.pdf#page=11) give two-sided
bounds on each admissible graph with $Q_{\rm out}\ne0$.
For a finite positive Borel measure $\mu$ on $I$, $A>0$
and $D\ge0$, let $S$ be the largest mass covered by
$1+\lfloor D/A\rfloor$ intervals of length $r$, using a
supremum. Then [D15d (1)](D15-sharpness.md) gives
$$
 \sup_{Z_I\le A,\ \mathcal F_r(I)\le D}
     \|Q_\lambda z\|_{L^4(d\mu)L^\infty_x}
       \simeq_Q \lambda A S^{1/4}.
$$
This includes each pure source class. For zero source,
prescribe displacement and zero canonical momentum on
a chosen slice. The conserved pairing against solutions
with zero displacement at the testing time controls
$Z_I$ without the loss $\lambda|I|$. Separated pulses
attain the general bound. These tests do not address
necessity of the regularity $7/3$ for the graph equation
or the loss from combining many short intervals.

## Checks and remaining input

Three independent AI derivations treated the two chord
derivatives, spatial recovery and concentration tests.
Three fresh AI referees checked the resulting arguments.

- The first recomputed the signed terms, two jumps, source
  weights, output commutator and parameter summation.
- The second checked the alternative time average, including
  the mixed and temporal source terms, compact spatial
  testing, displacements and order of absorption.
- The third checked the matching lower bounds and identified
  a domain restriction in the conserved pairing. D15d (4)
  now specifies the smooth Sobolev test class with finite
  gradient energy. D15d §6 retains the counterexample for
  general smooth waves with only $Z_I$ finite.

The [checks](../tools/check.py) include 12 source powers,
78 one-sided polynomial tests of the signed average and
96 covers of atomic measures. The 16-page PDF was printed
from the offline reader. Native LaTeX compilation remains
untested. Neither the tests nor the AI reviews certify
the proof. [D16](D16.md) next tests the full half-order
canonical energy and spacetime estimates, including
retarded forcing. The Jacobi potential and the rough
flow remain separate.
