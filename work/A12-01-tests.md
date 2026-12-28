# A12-01 · Static powers and the order of the norms

21 December 2026 · [Data](A12-01-data.md) · [Synthesis](A12-01-synthesis.md) · [Spacetime examples](A12-01-packets.md) · [Result](A12-01.md)

Use the data notation of (D1)–(D8), $s=7/4$. The first three
tests have $\phi_1=0$, so $Q(q[D])\ge1$. They test initial
localization alone.

## Concentration, smooth data and point samples

Take a fixed smooth nonzero $w$ supported in $1<|z|<2$ and
$\phi_0(x)=\delta^{l-1/2}w(x/\delta)$ for $0<\delta\le R$.
The gradient has amplitude $\delta^{l-3/2}$ on scale $\delta$,
so $\|q\|_{\dot H^l}\simeq1$ and $\|q\|_{H^l}\simeq1$.
At center zero the affine samples vanish, and the profile is
inside the region $\chi=1$. Thus
$$
 \begin{aligned}
 \|F_{0,0}\|_{\dot H^{l+1}}
 &=R^{l-3/2}\|w\|_{\dot H^{l+1}},\\
 R^{-1/2}\|\partial_xq_-\|_2
 &\lesssim R^{l-3/2}(\delta/R)^{l-1}.
 \end{aligned} \tag{E1}
$$
Taking $\delta/R\to0$ isolates the high term of (D6).
At $\delta=R,\ l=s$ this example gives
$F_{0,0}=R^{1/4}w$. It excludes a better uniform power or a
uniform little-oh at every $c\ge4$ in (D8).

Conversely choose fixed smooth compact $\phi_0$ equal to $(x^1)^2$
on a cube with $1<x^1<2$. At $\simeq R^{-3}$ centers of a
smaller cube, for small $R$,
$$
 F_{i,0}=R\chi(z)(z^1)^2,\qquad |p_i|,|h_i|\gtrsim1 .
$$
Thus the lower bounds are $c_0 R^{1-3/c}$ in
$\ell^c_i\mathcal H^l$ and $c_0R^{-3/2}$ in each sample square
sum. The high tails of these data decrease faster than any
power. This gives sharpness at $2\le c\le4$ in (D8), including
the failure of a fixed-data little-oh at $c=4$. With fixed $R=1$,
replacing the height by $Lw(x/L)$ for $L\to\infty$ gives the
same counting on a growing cube if $w$ is quadratic there in
its own variables. The ratio of the extension $\ell^c$ norm to
$\|q\|_{\dot H^s}$ grows like $L^{3/c-3/4}$ for $c<4$.
Hence (D7) cannot use a smaller lattice exponent with homogeneous
data on its right.

For the high powers in (D2) take a smooth bump $w$ supported
inside the unit ball, now with $w(0)\ne0$ and $\partial w(0)\ne0$,
and set $\phi_0=\delta^{5/4}w(x/\delta)$, $\delta=R^{1+\eta}$,
$\eta>0$. Only the sample at zero survives. We have
$$
 \|p\|_{\ell^2}\simeq\delta^{1/4},\qquad
 \|h\|_{\ell^2}\simeq\delta^{5/4},\qquad
 \|\partial_x\phi_0\|_{\dot H^s}\simeq1 .
$$
The respective $L^2$ terms on the right of (D2) are smaller
than the samples by a factor comparable to $(\delta/R)^{3/2}$.
Any proposed positive increase of either high power fails by
choosing $\eta$ small first, then sending $R\to0$.

## Why the two ends of the homogeneous estimate differ

At $R=1$ consider a proposed bound on $F_0$ using only
$\|q\|_{\dot H^a}$ and measuring the state in $\mathcal H^a$.
These tests explain the low-frequency cancellation and the
point evaluation in the proof. Take $\phi_0=0$ and use a real
Schwartz function $w$ supported in Fourier space in a thin
annulus near radius one, disjoint from its nontrivial dyadic
dilates. Use smooth data with $K$ finite.

* At $a=3/2$ take $w(0)=1$ and
  $\phi_1=\sum_{j=1}^K w(2^jx)$. The $H^{3/2}$ norm costs
  $O(\sqrt K)$ by disjoint support and scaling. The velocity
  has bounded $L^2$ norm but its sample is $K$, giving
  $\|\chi(\phi_1-\phi_1(0))\|_2\gtrsim K$ for large $K$.
  This would also defeat (D6) at $l=3/2$.
* At $a=5/2$ take $w(0)=0$, $\partial_xw(0)\ne0$ and
  $\phi_1=\sum_{j=1}^K 2^j w(2^{-j}x)$. Now the homogeneous
  $\dot H^{5/2}$ norm costs $O(\sqrt K)$ but on $B_1$ the
  velocity after subtraction is
  $K\partial_x w(0)\cdot x+O(1)$ by Taylor's formula with
  summable errors. The $L^2(B_1)$ norm grows like $K$.

Even and odd combinations of smooth Fourier bumps yield the two
profiles. Both tests can be multiplied by a positive scalar
depending on $K$ to ensure $\|\phi_1\|_\infty<1/2$ without
changing the ratios. The second example concerns a homogeneous
right side and leaves (D6) at $l=5/2$ intact.

## Restrictions on the synthesis norms

Fix nonzero $\kappa$. At $J=0$ choose $K$ distant cells with
disjoint cutoff supports and copies of a fixed $g\in C_c^\infty$ with
$\kappa g\ne0$. At any positive weight $a$, the output block
norm in (S5) controls the unprojected $L^p_t L^{b_1}_x$ norm
by Hölder over blocks. For time-independent copies the latter
norm grows as $K^{1/b_1}$ while the right side costs $O(K^{1/c})$.
If instead each cell is active on its own time interval of length
comparable to $1/K$ using rescaled smooth bumps, the output
function norm is comparable to one while the right side costs
$O(K^{1/c-1/p})$. These tests require $c\le\min(b_1,p)$.

At $d=\infty$, a finite right side of (S5) for $a>0$ need not
give convergence of the frequency truncations in the weighted
supremum. With $R=1$ take the single-cell profiles $w_j$ of
[P1](A12-01-packets.md), constant in time, and sum
$2^{-aj}w_j$ over $j=10n$, $n$ large, with $b_1=\infty$.
The series converges uniformly. Its input weighted block
supremum is finite by finite overlap. For a cutoff between the
annuli, the first omitted packet has weighted output bounded
below by (P1). The later terms give $o(1)$ at this output by
(S1). This tests norm convergence only. The bound obtained
by passing to each output separately remains valid.
