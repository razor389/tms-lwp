# D48 · Audit of the common interval for smooth graphs

24 December 2026 · [Question](D48.md) · [PDF §32](../review/D48.pdf#page=261) · [TeX](../tex/smoothgraphs.tex) · [Reader](../review/D48.html#sec:smoothgraphs) · [Next calculation](D49.md)

## Result and inputs

[Theorem 32.1](../review/D48.pdf#page=261) supplies
[(31.21)](../review/D48.pdf#page=260) for smooth compatible
data near a plane. In the [chart](../review/D48.pdf#page=6)
$|p|\le A_1$, $Q_p\ge q_1>0$, use $q^{\rm in}=(F_1,\partial_x F_0)
\in H^\infty$, $E_{\sigma,0}=\|q^{\rm in}\|_{H^{1+\sigma}}$.
For $E_{1/3,0}\le c$ this gives
$$
 q=dF\in C([-1,1],H^\infty),\qquad Q(p+C_p^Tq)\ge Q_p/2 .
$$
Uniqueness holds among smooth Sobolev graphs in the
coefficient ball with $F_0$ fixed. The threshold and the
unit length on each side depend only on the plane bounds and
the fixed choices of cutoffs and profiles. The estimates of
[Theorem 31.1](../review/D48.pdf#page=247) apply separately on
each half. With $F_0\in L^2$ add [(32.19)](../review/D48.pdf#page=272)
for the height. At $\sigma=1/3$ this gives the smooth estimate
in $H^{7/3}\times H^{4/3}$.

The proof uses the [solved equation](../review/D48.pdf#page=16)
and [Corollary 31.2](../review/D48.pdf#page=255) in addition
to Theorem 31.1. The latter two are inputs from the preceding
manuscript calculation, subject to its [audit](D47-audit.md).
There is no new external estimate. The local construction and
smooth uniqueness are independent of §31. The higher covariant
energy of [D14c](D14-covariant.md) is a separate question.

## Energy and local limit

* The [symmetrizer](../review/D48.pdf#page=262) uses the spatial
  block of the **spacetime** inverse. The mixed terms have sign
  $+2H_v^{0i}$ in the symmetric flux. The time orientation follows
  from $n_p>0$, $T(t)=1/n$. The energy pairing uses $dx$.
* With $\Delta=|p|+\|v\|_\infty$, $U(v)=\|\partial_x v\|_\infty$,
  the first differential of the coefficient costs $C\Delta$.
  In [(32.6)](../review/D48.pdf#page=263) the outer smoothing
  leaves $2\langle[J_R,\mathsf S]f,\mathsf A^i\partial_iJ_R f\rangle$.
  The first moment pays $R^{-1}$ against $R$ on the derivative.
  The [product estimate](../review/D48.pdf#page=265) keeps $\Delta$
  at every positive order. This gives
  $|\mathcal H_m'|\lesssim_m\Delta U(v)\mathcal H_m$ also at
  $J_\infty=1$, which proves [(31.22)](../review/D48.pdf#page=260).
* Under the initial margin $d_*/2$, the [local argument](../review/D48.pdf#page=266)
  improves the two assumptions $C_0 M,7d_*/8$ to $C_0 M/2,3d_*/4$
  on $|t|\le c_*/M$, $M=1+\|q^{\rm in}\|_{H^3}$. This is uniform
  in sufficiently large cutoffs for fixed data. At a fixed cutoff
  one can restart by contraction on a bounded set with an interior
  margin. No compact embedding on the whole plane is used.
* The first failure of an exact-graph argument at finite $R$ is
  [(32.11)](../review/D48.pdf#page=267). Spatial curl vanishes but
  $\partial_t(v_R)_i=\partial_iJ_R^2(v_R)_0$. Even the reconstructed
  $F_R$ can have a nonzero graph defect linear in the amplitude.
  The [transition test](../review/D48.pdf#page=279) exhibits both
  failures. The direct residual has optimal $L^2$ size $R^{-2}$
  on bounded $H^3$ families.
* For $r=\min(R,R')$ the multiplier $P=\chi(2D_x/r)$ satisfies
  $PJ_R=PJ_{R'}=P$. In [(32.13)](../review/D48.pdf#page=268)
  integration by parts in the kernel transfers the derivative
  from the difference. The root of the energy is regularized
  before differentiation. The high remainder uses $r^{-m}$
  times the separate $H^m$ bounds. This gives the rate $r^{a-m}$
  in $C_t H^a$ for $0\le a\le m$, with $r^{-3}$ in $L^2$ at
  $m=3$. The data killed by $J_R$ and retained by $J_{4R}$
  test this power already at zero.

## Exact restart and approximation

[Passage to the limit](../review/D48.pdf#page=270) first uses
the time integral in $L^2$, then spatial convergence in every
order and the solved system. The lower rows restore the mixed
derivatives and $F_0$ fixes the height constant. For two exact
graphs the difference energy gives [(32.17)](../review/D48.pdf#page=270)
on every common compact interval in the ball.

Only now does §31 give $\sup\|q\|_\infty\le d_*/2$ and
$\int_J U(q)\,dt\lesssim |J|^{7/8}E_{7/8,0}$ on each existing
closed half from zero of length at most one. Thus the bound
$M_*=C\exp(C E_{7/8,0})\|q^{\rm in}\|_{H^3}$ in
[(32.18)](../review/D48.pdf#page=271) is finite for fixed data.
Restart at an interior time within $c_*/(2(1+M_*))$ of a proposed
endpoint. This crosses it, including at $t=\pm1$. The height ball
uses $P_0 F_0$ and the time integral of $P_0 q_0$. A nonzero
constant height shows why its initial value needs separate control.

[Proposition 32.2](../review/D48.pdf#page=274) strengthens the
local convergence in [D14b](D14-limit.md) after the exact graph
has been constructed. For $R\ge R_0$ of [(32.20)](../review/D48.pdf#page=273)
the $R^{-3}$ comparison and Fourier splitting improve the assumed
$W^{1,\infty}$ distance by a factor of two. This yields existence
of $v_R$ on the full interval. The threshold $R_0$ and the error
constant can grow along smooth approximation to rough data.

* At $\rho>0$ the [summation](../review/D48.pdf#page=275) uses
  the Fourier support of each $v_{2R_k}-v_{R_k}$ with $R_k=2^kR$.
  The geometric rows and columns allow the supremum inside each
  output block. The input square sum gives the weight
  $\min(1,\langle\xi\rangle/R)^{n-\rho}$ on the $H^\rho$ data.
* At $\rho=0$ those rows and columns lose summability. Instead,
  [commute with the exact coefficients](../review/D48.pdf#page=276).
  The $Y_{25/24}$ bound has $1/24$ spare for summing one derivative
  absolutely. In [(32.25)](../review/D48.pdf#page=277) Plancherel
  covers all lower and comparable inputs, including returns to the
  ball. The high inputs have bounded overlap. Use a second exact
  graph from sharply truncated data to [control the high output](../review/D48.pdf#page=278).
* In [(32.27)](../review/D48.pdf#page=280) the third harmonic
  above $2R$ has a nonzero second time derivative even when the
  data lie entirely below $R$. A tail supported only above $R$
  would give zero error. The optimal decay of the weight far
  below $R$ is a separate question.

## Instantaneous growth

The [tilted profile](D14-tests.md) extends to the horizontal
plane by placing $\sqrt\lambda$ disjoint copies of size
$A=\epsilon\lambda^{-7/12}$ over a constant time slope
$b_0=\epsilon\lambda^{-1/3}$ in a fixed ball. Their total
$H^{4/3}$ cost is $O(\epsilon)$. The spatial supremum bounds
before projection are independent of the number of copies.
For the unweighted sum of multi-indices in $\mathcal H_m$,
the transport integral in [(32.31)](../review/D48.pdf#page=283)
cancels the term from $\partial_t\mathsf S_{00}$. One product
profile makes the positive terms cost at most $1/9$ of the
absolute negative term for each $m\ge1$.

At $p=0$ this yields [(32.33)](../review/D48.pdf#page=285),
$$
 \frac{|\mathcal H_m'(0)|}{\mathcal H_m(0)}
   \simeq_m\epsilon^2\lambda^{1/12},\qquad
 B(0)^2\lesssim\epsilon^2\lambda^{-1/6}.
$$
The replacement of $\Delta U$ by $B^2$ fails for this
instantaneous derivative. No conclusion follows about
integrated growth, a covariant energy, or sharpness of the
well-posedness threshold.

## Review status

Independent derivations covered the symmetric system, the
limit and restart, and the height and constraint. Three fresh
AI referee passes checked the construction and transition
tests, the comparison and summation, and the two plane tests.
The summation review proposed the order zero argument and
the third harmonic test. The plane review supplied the common
profile and the $1/9$ sign bound. The coordinator checked these
additions by derivation and wrote the section. The referees
took §31 as input. Human verification remains open.

The [local checks](../tools/check.py) include exact rational
inverse and flux identities, the transition multipliers, tail
weights and growth exponents. The 285-page linked PDF was printed
from the offline reader. Native LaTeX compilation remains untested.
The [next question](D49.md) is [(32.34)](../review/D48.pdf#page=285)
for the covariant energy. Rough construction, stability,
uniqueness and localization remain separate.
