# D54 · The normal Jacobi equation

24 December 2026 · [Question](D54.md) · [Theorem](../review/D54.pdf#page=400) · [Reader](../review/D54.html#sec:jacobi) · [TeX](../tex/jacobi.tex)

## Scope of the estimate

On a given smooth exact graph in [(2.3)](../review/D54.pdf#page=6)
fix $|p|\le A_1$, $Q_p\ge q_1>0$ and $0<|J|\le1$. Write $q=dF$
in $C(J,H^\infty)$ and $E_\sigma=\|q(t_*)\|_{H^{1+\sigma}}$
at either face $t_*$. Small $E=E_{1/3}$ suffices. In fact
[(31.1)](../review/D54.pdf#page=247) supplies the timelike margin,
[(11.1)](../review/D54.pdf#page=34), the interval budget and the
bounds for all time and spatial entries of $\Theta$.

For a closed subinterval $K$ of length $h>0$, $s\in K$, let
$P_Vv=0$, $v[s]=D$ in $\mathcal H^{1/2}=H^{1/2}\times H^{-1/2}$
with ordinary time derivative. Write $w=a_qv$ and take $y$ free
on this same graph with $Z_y(s)=Z_w(s)$. In the notation of
[page 400](../review/D54.pdf#page=400), Theorem 38.1 gives
$$
\begin{aligned}
 \sup_K\|v[t]\|_{\mathcal H^{1/2}}+\mathcal A_K(w)
     &\lesssim\|D\|_{\mathcal H^{1/2}},\\
 \mathcal A_K(w-y)&\lesssim h^{2\sigma}E_\sigma^2\|D\|_{\mathcal H^{1/2}},
                      \quad 1/3\le\sigma\le1/2 .
\end{aligned}
$$
Here $\mathcal A_K$ contains the state supremum, both mixed
norms in [(36.18)](../review/D54.pdf#page=370) with their time
weights and $h^{-1/12}\mathcal W_K$ of [(37.1)](../review/D54.pdf#page=384).
The normal estimates also hold in the stronger square sum
[(38.25)](../review/D54.pdf#page=411). Constants are uniform in
higher norms, scale, direction, location of $s$ and $\sigma$.

## Density, sign and traces

- The derivative of the current is $\varrho a^2 H$ by
  [(38.4)](../review/D54.pdf#page=401). Differentiating the upward
  vertical decomposition and using contracted Codazzi gives
  $\square_{\mathbf g}a=-a\mathcal V$. By [(38.7)](../review/D54.pdf#page=402)
  the scalar density source for $w$ is $-\varrho\mathcal Vw$.
  In the momentum row it is $+\varrho\mathcal Vw$.
- The [tilted null wave](../review/D54.pdf#page=403) has zero
  potential and nonconstant $a$. The term $v\pi_a$ in
  [(38.10)](../review/D54.pdf#page=404) survives. The alternating
  pairing cancels it exactly. These calculations agree with
  [D17a](D17-geometry.md) and [D17b](D17-traces.md).
- The [multiplier estimate](../review/D54.pdf#page=405)
  retains the gain $\tau^{1/3}$ from $H_\tau^1$ to $L^6$
  when multiplying by a differentiated coefficient.
  This gives all four trace conversions through orders
  $0\le\theta\le1$ uniformly in $0<\tau\le1$.

## Power counting and the failed substitution

For $S=L^{20/3}_K L^5_x$ use [(38.16)](../review/D54.pdf#page=406)
twice. At the boundary $\sigma=1/3$ the upper annuli have zero
power. The spatial square sum before the time norm keeps them
summable. The powers in [(37.36)](../review/D54.pdf#page=399)
add to $1/20+1/2+2/30+1/20=2/3$. Absorb at this order only.

For the error, [the table](../review/D54.pdf#page=408) gives
a shorter alternative to the split source in [D17c](D17-potential.md).
Let $R_4=L^8_K L^4_x$. Use $(S,S)$, $(S,R_4)$ and $(R_4,R_4)$
on the overlapping ranges $[1/3,2/5]$, $[3/8,9/20]$ and
$[5/12,1/2]$. With $\eta=1/b_R+1/b_O$, the full gain requires
$5\eta/6\le\sigma\le\eta$. [Theorem 37.1](../review/D54.pdf#page=384)
then recovers both outputs regardless of the source choice.

Replacing $S'$ with $S_0'$ at $\sigma=1/3$ fails as a deduction
from the independent norms. In [(38.21)](../review/D54.pdf#page=409)
the source grows as $\lambda^{1/42}$ even with both wave norms
bounded. This is the obstruction of [D17f](D17-products.md).
These stationary profiles do not model solutions of the equations.

## Completion and sharpness

The [smooth construction](../review/D54.pdf#page=410) uses a
symmetrizer with a height row and retains the residual in every
row. Its higher norm cost disappears in the [uniform argument](../review/D54.pdf#page=411).
Completion uses differences. The [recovery proof](../review/D54.pdf#page=412)
extends [D17d](D17-solution.md) to an $L^1_t L^2_x$ observation on
one interior strip. The integral equation gives order zero there,
and [compact forced tests](../review/D54.pdf#page=413) identify its
extension as a distribution throughout. The global recovered data
at $s$ determine the solution. The scaled bound [(38.28)](../review/D54.pdf#page=414)
also recovers the half-order state quantitatively.

The [signed jets](../review/D54.pdf#page=415) use two crossing null
profiles with compactly cut data on exact graphs as in
[D17e](D17-sharpness.md). Taylor expansion of the wave difference
gives both leading coefficients in [(38.31)](../review/D54.pdf#page=416).
With $\delta=e h^\sigma$, separate dual trace tests survive dilation.
The two normalized mixed norms and an annular fourth norm also
[attain the power](../review/D54.pdf#page=418) on the longer side
of any $s$. This establishes sharpness uniformly over the family.
It leaves open the minimum regularity of the nonlinear problem.

Independent derivations covered geometry, products and concentration.
Two fresh AI referee readings checked the assembled proof and signed
examples against §§1–37. The construction now specifies the vector
residual estimate requested in review. No new external estimate was
imported. The [checks](../tools/check.py) test rational identities,
exponents and files. Human verification of the proof is pending.

[D55](D55.md) starts at [(38.34)](../review/D54.pdf#page=419) with
the smooth segment. The further trace orders of [D17g](D17-orders.md)
and the rough flow are separate manuscript questions.
