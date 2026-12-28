# D56 · The projected Jacobi potential

24 December 2026 · [Question](D56.md) · [Theorem](../review/D56.pdf#page=436) · [Reader](../review/D56.html#sec:potential) · [TeX](../tex/potential.tex)

## Result on a given graph

[Theorem 40.1](../review/D56.pdf#page=436) implies
[(39.31)–(39.32)](../review/D56.pdf#page=435). Work in the fixed
normalized chart on a smooth exact minimal graph with
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$. Put $E_\sigma=\|q(t_*)\|_{H^{1+\sigma}}$ at either
face, $1/3\le\sigma\le5/12$, $\alpha=\sigma-1/3$.
Only $E_{1/3}$ is assumed small. For $s\in K\subset J$,
$h=|K|>0$, use the individual weight and canonical block norm
[(36.22)–(36.23)](../review/D56.pdf#page=371) and the oriented
integral [(37.13)](../review/D56.pdf#page=388), with $dt\,dx$.
For smooth Sobolev $z$, $B=\varrho\Theta_{\gamma\beta}\Theta^{\gamma\beta}$,
$r=\max(j,k)$ and $l=\min(j,k)$,
$$
 \mathcal B_i(\mathcal T_s P_j(BP_k z);K)
 \lesssim 2^{-|i-j|/2} h^{1/2} M_r M_l\,
    2^{-(r-l)/3-2\alpha r} e_r\mathcal B_k(Z_z;K).
$$
The same nonnegative sequence with $\sum_r e_r\lesssim E_\sigma^2$
works for all three indices, even $j=k$, and every $K,s,z$.
The interval weights are essential for the higher time powers.

## Dependencies and summation

1. [One density band](../review/D56.pdf#page=437) uses the free
   block at orders $1-d,d$ for $d=0,1$. The test observes the
   height on the reflected support of the density. The two
   factors give $(\mu_i/\mu_j)^{1/2-d}$ before minimization.
   The endpoint pairings use ordinary integration. The only
   dual norm identification is the canonical one on
   [page 363](../review/D56.pdf#page=363). The moving source
   costs the summable factor $2^{-n(3-\theta)/4}$ in generation
   $n$ by [(40.7)](../review/D56.pdf#page=438), including either
   orientation. For each band $\mu_j\le h^{-2}$ there exists a
   [pulse](../review/D56.pdf#page=439) attaining the bound.
2. Retain the common sequence on [page 248](../review/D56.pdf#page=248)
   and the minimum on [page 249](../review/D56.pdf#page=249)
   before simplifying the weights. Raising indices in
   [(40.9)](../review/D56.pdf#page=440) uses the multiplier
   estimates on [page 405](../review/D56.pdf#page=405) and the
   coefficient tail and frequency subtraction on
   [pages 86–87](../review/D56.pdf#page=86).
   The two separated rates in [(40.11)](../review/D56.pdf#page=441)
   are at least $2/3$, also when the output is the ball.
3. After projection of both forms the two largest of the
   **four** indices differ by at most three. Choose the two
   $L^4_t L^\infty_x$ factors as on [page 443](../review/D56.pdf#page=443).
   The test has this norm exactly when the source is estimated
   in $L^{4/3}_t L^1_x$. Otherwise use $L^1_t L^2_x$.
   Both cost $h^{1/2}$. The remaining factor for either form
   index $a$ is at most $2^{-|r-a|/3}$. Squaring the convolution
   in [(40.15)](../review/D56.pdf#page=444) gives the claimed
   sum. This includes arbitrarily high pairs returning to low outputs.
4. [Proposition 40.2](../review/D56.pdf#page=445) gives
   $h^{2\sigma}E_\sigma^2$ after weighting by $\mu_i^{b-1/2}$.
   The kernel in $i-j$ requires $|b-1/2|<1/2$. At the inner edge
   $|b-1/2|=2\sigma-1/3$, summing
   $x^{-2\alpha}\min(1,x^{1/6})$ for $x=h2^l$ costs a constant
   depending on $\sigma$ when $0<\alpha<1/12$. At $\alpha=0$,
   the upper edge gives $\ell^1$ and the lower edge gives
   $\ell^\infty$. The failed Hilbert step is boundedness of
   $x\mapsto(e_j\sum_{k\le j}x_k)_j$ from just $\|e\|_1$.
   A single mass at $N$ against the normalized constant sequence
   of length $N$ costs $\sqrt N$. The [absolute product test](../review/D56.pdf#page=447)
   exhibits the same growth for functions obeying the individual
   bounds. It gives no counterexample on solutions.
5. In [(40.22)](../review/D56.pdf#page=448) the source bound on
   each short propagation interval controls every smaller output
   interval. This permits the independent supremum before the
   sequence norm. Absorb on intervals with
   $C_{\sigma,b}h_0^{2\sigma}E_\sigma^2\le1/2$ and restart in
   either direction on at most $2+2/h_0$ intervals.

## Energy orders and sharpness

For $E_{5/12}\le M$, let $R_B=U_B-U$ be the difference of
the normal Jacobi and free propagators for the same canonical
data $D$. Put $z=\mathcal P R_B(\cdot,s)D$,
$h\le\tau\le1$, $L=\sqrt{\log(2\tau/h)}$. The errors below
are measured per unit $\mathcal H_\tau^b$ of data. Each entry
gives the sharp order, uniformly over smooth graphs, after
removing $E_{5/12}^2h^{5/6}$.

| Error | $b=0$ | $b=1$ |
|---|---|---|
| Full state in $\mathcal H_\tau^b$, [(40.24)](../review/D56.pdf#page=449) | $L$ | $L$ |
| Height in $H^b$, [(40.38)](../review/D56.pdf#page=458) | $1$ | $L$ |
| $\sup_i \mu_i^{b-5/6}M_i^{-1}\|P_i z\|_{L^4_K L^\infty_x}$ | $1$ | $L$ |

At order one, the disk integral below $h^{-1}$ gives $L$.
The second form in $L^8_K L^4_x$ costs $h^{1/24}E_{5/12}$
by [page 406](../review/D56.pdf#page=406).
Thus $1/2+2/24+1/4=5/6$ in [(40.27)](../review/D56.pdf#page=450) and
[(40.28)](../review/D56.pdf#page=451).
Reverse the times in the alternating pairing for order zero.
In the fourth norm keep the low sources together before
summing [(40.32)](../review/D56.pdf#page=453). For the order-zero
height the scale-$h$ energy estimate supplies $h$ to cancel the
low output Bernstein cost $h^{-1}$ on [page 459](../review/D56.pdf#page=459).

The signed [crossing graphs](../review/D56.pdf#page=415) have
amplitude $\epsilon=e h^\sigma$ in unit variables with $E_\sigma\simeq e$.
There are three distinct tests.

- The [mean of the momentum](../review/D56.pdf#page=454) in unit
  variables is of size $\epsilon^2$ at a fixed small signed time.
  Finite propagation makes the Taylor remainder uniformly integrable.
  The physical factor $h^{-2}$ leaves $(h/\tau)^2+|\xi|^2$
  in the denominator of [(40.34)](../review/D56.pdf#page=455).
  At $\tau=h$ the logarithm stays bounded.
- At $i=j=k$ and $1\le h\mu_j\le2$ the signed quadratic coefficient
  of $B(0)$ has one sign throughout the support for each crossing.
  The two projected tests in [(40.36)](../review/D56.pdf#page=457)
  match exactly. This gives the lower bound $e^2h^{2\sigma}$ on
  that diagonal for the projected density with a prescribed input.
- The [height tests](../review/D56.pdf#page=460) use data constant
  on the support in unit variables. At order one use a normalized
  sum of $m+1$ nested cutoffs with $m=\lfloor\log_2(\tau/h)\rfloor$.
  The gradients have disjoint supports, while the heights add.
  Uniform estimates on the free gradient suffice even though
  the unit height need not have bounded $L^2$ norm. A compactly
  supported nonzero leading coefficient is detected on a whole
  compact range of dilations by [(40.42)](../review/D56.pdf#page=461).

## Review and next step

Independent calculations addressed the one-band test, summation,
energy orders and lower bounds. Three fresh AI referee passes
checked the assembled matrix and summation, endpoint errors
and signed examples, and the separate height estimates.
The first prompted the existence quantifier on the pulse.
The second identified the better order-zero height estimate.
The third checked its proof and the matching height tests.
No new external estimate was imported.

Compared with [D17g](D17-orders.md), [D18e](D18-frequency.md)
and [D18f](D18-endpoints.md), the proof retains $M_rM_l$,
uses one summable sequence even on the diagonal and obtains
$h^{2\sigma}$ in the weighted source estimate. The canonical
error calculation distinguishes the two height orders.
The [tests](../tools/check.py) check arithmetic and file
consistency. Human verification remains pending.

[D57](D57.md) starts at [(40.43)–(40.44)](../review/D56.pdf#page=462).
Transfer to ordinary differences on a segment, passage to rough
data and the nonlinear uniqueness class remain separate steps.
The examples here do not determine the sharp regularity of the
nonlinear Cauchy problem.
