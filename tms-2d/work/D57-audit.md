# D57 · Ordinary traces and the normal correction

24 December 2026 · [Question](D57.md) · [Theorem](../review/D57.pdf#page=463) · [Reader](../review/D57.html#sec:ordinaryorders) · [TeX](../tex/ordinaryorders.tex)

## What closes

[Theorem 41.1](../review/D57.pdf#page=463) proves both
[(40.43) and (40.44)](../review/D57.pdf#page=462) with only the
small initial $H^{4/3}$ slope hypothesis, also at orders zero and
one. Use the fixed chart [(2.3)](../review/D57.pdf#page=6) with
$|p|\le A_1$, $Q_p\ge q_1>0$ and the smooth Sobolev pairs
[(39.1)](../review/D57.pdf#page=420) on $I=[-1,1]$. For $D_*=D-\widetilde D$,
$\Delta F=F-\widetilde F$, $\mu_i=2^i$ and
$a_k=\|P_k D_*\|_{\mathcal H^{1/2}}$, put
$$
 H_i^2=\sum_{k\ge0}2^{-|i-k|}a_k^2 .
$$
The bound for each $i$ is
$$
 \sup_I\|P_i\Delta F[t]\|_{\mathcal H^{1/2}}
 +\sup_K\frac{\mu_i^{-1/3}}{M_i(|K|)}
   \left(\|P_i\Delta F\|_{L^4_K L^\infty_x}
           +\mu_i^{-1}\|P_i d\Delta F\|_{L^4_K L^\infty_x}\right)
 \lesssim H_i .
$$
Here the derivatives include the ordinary velocity by
[Corollary 41.3](../review/D57.pdf#page=486). Use $dt\,dx$,
closed subintervals $K\subset I$ of length $0<|K|\le1$,
and the common weight [(39.18)](../review/D57.pdf#page=427).

The full state estimate at every $0\le b\le1$ uses $\sup_t$
outside the Hilbert norm. For independent output times and
intervals the weighted $\ell^\rho$ estimates hold at every
$0<b<1$, $1\le\rho\le\infty$. This includes $b=1/6,5/6$ at
$\rho=2$. At either energy order the majorant gives
$\ell^\infty$ over outputs from Hilbert data. The constant
tails on [page 481](../review/D57.pdf#page=481) prevent using
that majorant for an endpoint square sum of suprema.

## The cancellation

The failed absolute step in [§40.10](../review/D57.pdf#page=446)
at the upper edge was bounding $x\mapsto(e_j\sum_{k\le j}x_k)_j$
on $\ell^2$ from just $\|e\|_1$. This obstruction persists for
arbitrary products. The improvement uses the equation for the wave
and the signed graph normal.

1. For one smooth graph on $J$, $0<h=|J|\le1$, let
   $P=\varrho\square_{\mathbf g}$, $B=\varrho\Theta_{\alpha\beta}
   \Theta^{\alpha\beta}$. For $(P+B)w=G_j$ with one smooth Sobolev
   density band the aim is [(41.6)](../review/D57.pdf#page=464)
   with force cost $\mu_j^{5/6}M_j(J)\|G_j\|_{L^{4/3}L^1}$.
   The [free estimate](../review/D57.pdf#page=465) for $dy$
   uses the one-form estimate before recovering the height,
   with the interval count on [page 372](../review/D57.pdf#page=372).
   Pull back the projected source at order one by
   [(40.6)](../review/D57.pdf#page=437). Fixed source sets
   give the same free estimate on the output. The moving sets
   cost $2^{-n/2}$ in generation $n$ by [page 466](../review/D57.pdf#page=466).
   The time derivative of the height is evaluated from the
   restricted state. The inserted height is zero.
2. Pair the exact upward normal $\nu$ with $\nu^k=\nu(\mathsf S_k q)$
   in the ambient metric. With $W_k=\nu-\nu^k$,
   $h_k=\bar m(\nu,\nu^k)=1-\bar m(W_k,W_k)/2$.
   Contracted Codazzi gives $(P+B)\nu=0$ componentwise.
   By [(41.12)](../review/D57.pdf#page=467) the expression
   $(P+B)h_k$ has no term quadratic in $dW_k$. The
   [mixed derivative test](../review/D57.pdf#page=468) checks
   the sign when $\mathcal V=-2(A+D)^2$. The identity uses no
   minimality of the truncated slope.
3. The [two-dimensional input](../review/D57.pdf#page=247) gives
   the sequence in [(41.14)](../review/D57.pdf#page=469), including
   time entries. For $\partial_t^2\mathsf S_k q$ differentiate the
   original solved equation first as in [(41.17)](../review/D57.pdf#page=470).
   The two differentiated coefficient terms cost $\mu_k^{1/3}E^2$
   by $L^{3/2}\to L^2$. This yields the second derivative bound
   $\mu_k^{2/3}c_k$ with $\sum c_k^2\lesssim E^2$.
4. Solve $w=\sum_k h_k P_k y$ exactly for $y$.
   The correction on ordinary order-one pairs costs $O(E^2)$
   by [(41.19)](../review/D57.pdf#page=471). This order of the
   factors lets the potential act on $h_k$ in the full equation.
   Subtracting a correction on $P_k w$ instead could leave
   $B(h_k-1)P_k w$ with no available $L^1L^2$ estimate.
   The four powers in [(41.22)](../review/D57.pdf#page=472)
   vanish and each retains $c_k^2$. Dividing the wave operator
   by $H^{00}$ before commuting removes the double time
   derivative. The [commutator](../review/D57.pdf#page=473)
   costs $E\mu_k^{2/3}$ times the energy, canceled by the decay
   $\mu_k^{-2/3}$ of $h_k-1$.
5. In the force term use the input or output Bernstein bound
   in [(41.24)](../review/D57.pdf#page=474). This includes the
   ball and all high returns. Absorb with coefficient at most
   $1/2$ on $\|P y-G_j\|_{L^1L^2}$. No high smooth norm enters
   this coefficient. The [height transfer](../review/D57.pdf#page=475)
   keeps decay at least $1/12$ at both energy orders.

The normal pairing adapts the idea recorded in the parent
[energy notes](../../notes/energy.md) under sharp slope stability.
All estimates above were derived on the two-dimensional graph.
No three-dimensional estimate or external theorem is imported.

## From one graph to two

The alternating current gives the [dual energy](../review/D57.pdf#page=476)
and the [terminal zero test](../review/D57.pdf#page=477) gives order
zero observation. The sign at the left face is positive. Smooth
tests norm each continuous projected height by spatial mollification.
Both [ordinary trace maps](../review/D57.pdf#page=478) retain the
shift and the derivative of the angle. The comparison crosses zero
by splitting the observation interval and adding fourth powers.
Split the ordinary input at $i$ on a single linearized graph
before applying the two energy bounds. Plancherel at input gives
[(41.37)](../review/D57.pdf#page=480) uniformly in the segment
parameter. Pass to the Riemann integral [(39.14)](../review/D57.pdf#page=425)
at fixed output, then take independent suprema.

Compared with [D18c](D18-vertical.md) and [D18f](D18-endpoints.md)
the new estimate uses exponent $1/2$ and a square sum already at
the lowest slope order. The [scaled comparison](../review/D57.pdf#page=482)
also holds from any time in the observation interval. The
[single-frequency test](../review/D57.pdf#page=483) gives the sharp
$h^{1/12}$ power in the weighted fourth norm. At order one the
unprojected height costs $h^{1/4}\sqrt{\log(2\tau/h)}$ at scale
$\tau$ by [(41.42)](../review/D57.pdf#page=484). The disjoint annuli
in [(41.43)](../review/D57.pdf#page=485) attain it on smooth pairs.

The [momentum argument](../review/D57.pdf#page=487) retains the
original length under translations by up to half a wavelength.
As in [D19b](D19-momentum.md), estimate separated products by the
two $L^2$ factors and the output $L^1\to L^\infty$ kernel. The
rates $2/3,5/6$ in [(41.48)](../review/D57.pdf#page=488) still
leave $1/6,1/3$ after comparing $H_k$ with $H_i$. Smoothness
justifies finiteness before absorption.

## Review and limits

Independent calculations addressed the ordinary transfer,
the normal correction, projected forcing and sharpness.
Four fresh AI reviews covered the forced estimate, the graph
identities, the ordinary comparison and examples, and the
velocity corollary. They prompted explicit Sobolev regularity
of the test density, the subinterval qualification and the
mixed derivative example. The [checks](../tools/check.py)
test finite identities, weights and files. Expert verification
remains pending.

The [next calculation](D58.md) addresses necessary conditions
for [(41.49)](../review/D57.pdf#page=489) outside the proved
range. No conclusion about sharpness of the nonlinear
well-posedness threshold follows from the height tests.
