# D13g · What follows from counting short intervals

22 December 2026 · [Grid estimate](D13-dispersion.md) · [Count](D13-count.md) · [Smooth tests](D13-packets.md)

## 1. Observation on an arbitrary set of times

Assume D13a (1) with the small initial norm. We use
the short interval estimate (6) there, now available on
every admissible subinterval of $J$. Fix a closed interval $K\subset J$ of
length $h>0$ and any finite positive Borel measure $\mu$
on $K$. Continue to measure the equation and the energy
budgets using $dt$. For $\lambda=2^j\ge2$ write
$$
 r=\lambda^{-1},\qquad a_*=\delta\lambda^{-1/3},\qquad
 \nu=(1+B^2)dt,\qquad m_r(\mu)=\sup_s\mu([s,s+r]).
$$
Partition $K$ by $\nu$ as in D13c §1. Use closed pieces
$I_i$ for the equations and assign their common endpoints
once to obtain disjoint Borel pieces $I_i^*$ for observations.
With $U_j=(P_j V,\lambda q_j)$,
$$
\begin{aligned}
 \|U_j\|_{L^4(d\mu)L^\infty_x}
  &\lesssim\lambda^{1-\sigma}\Omega_j S^{1/4},\\
 S&=\sum_i m_r(\mu|_{I_i^*})
      \le\min\big(\mu(K),N_K m_r(\mu)\big).
\end{aligned} \tag{1}
$$
Indeed in each piece integrate over grid cells using its
largest window mass and D13a (6). The cells may be made
half open for integration. All suprema in (6) include
the faces. In particular a point mass causes no ambiguity.

On one admissible interval the factor $m_r(\mu)^{1/4}$
is sharp uniformly over smooth graphs. To see this take
$K=J=I$ and a window of length $r$ carrying at least
half the supremum, assuming $\mu\ne0$. Center the packet
of D13f at a time of this window in $I$ and use a fixed
small angular width, independent of $L=\lambda |I|$.
Only within the window is coherence needed, so the
phase bound there is $O(c_0^2)$. Translate the origin of
the construction to the chosen time, solving on both
sides. In D13f replace $\epsilon$ by
$\epsilon_\lambda=\epsilon\lambda^{-1/6}$. Then
$$
 L b_0^2\lesssim \delta\lambda^{2/3}
          \epsilon_\lambda^2\lambda^{-2\sigma}
       \lesssim\delta\epsilon^2\lambda^{-1/3}.
$$
The series, upper bounds and both budgets of D13f hold
on $I$. The retained block at the chosen time gives
$\Omega_j\gtrsim\epsilon_\lambda$. The uniform $H^{1+\sigma}$
bound on the slope from the series is $O(\epsilon_\lambda)$,
so D13a (5) also gives the reverse inequality. On the
chosen window in $I$ the output is bounded below by
$c\lambda^{1-\sigma}\epsilon_\lambda$. This tests the
ratio in (1), allowing the graph to depend on the measure
and frequency.

## 2. Optimality for the numerical inequalities

Let $S_*$ be the supremum of
$\mu(\bigcup_i[t_i-r,t_i+r])$ over finite sets of times
$t_i\in K$ such that the $\nu$ mass between any two
distinct times exceeds $a_*$. Then
$$
 S_*\lesssim S\lesssim S_* . \tag{2}
$$
In fact at most one center can lie in each $I_i$.
Its window costs at most two restricted window masses.
All centers outside that piece contribute only in two
edge strips of length $r$ there. This gives $S_*\le4S$.
Conversely choose in each piece of positive observation
mass a window of length $r$ carrying at least half its
restricted supremum. Recenter it at a point in the
intersection with the piece, increasing the radius to $r$.
Separate the indices into three residue classes modulo
three. In each class successive centers have at least
two full intervening pieces, since only the last piece
may have smaller mass. Each class qualifies for $S_*$.
As the original restricted pieces are disjoint, $S\le6S_*$.

To isolate the counting issue, consider scalar nonnegative
functions $g$ on $K$ with
$$
 \sum_k\sup_{D\cap C_k}g^4\le1
 \quad\text{for every grid origin and interval }D\subset K
                 \text{ with }\nu(D)\le a_* . \tag{3}
$$
These are the numerical constraints used in (1) after
division by a constant times $\lambda^{1-\sigma}\Omega_j$.
The supremum of $\int g^4\,d\mu$ for Borel $g$ satisfying
(3) is comparable to $S$. The upper bound is the same
partition argument. For the lower bound use a small
constant times the indicator of a union in (2).
Any such $D$ sees at most one center in $D$ and two
exterior edge strips. This portion of the union meets
at most ten closed cells of any one grid. The same
proof works for a larger fixed multiple of $a_*$ in
(3), with a changed constant, since the number of
centers then remains bounded. In particular the two
separate bounds on $|D|$ and $\mathcal I(D)$ in D13a
imply $\nu(D)\le2a_*$.

For $\mu=dt$ and $\nu=dt$ on $K=[0,1]$ we have
$S\simeq_\delta\lambda^{1/3}r$ for large $\lambda$.
This forces the cost $\lambda^{1/12}$ over the single
interval bound when using only (3).

## 3. Repeated concentrations

One can also make the example consistent with the scalar
budget computed from the size of the output. Use one
frequency, $\sigma=1/3$, and take $\simeq_\delta\lambda^{1/3}$
smooth bumps $g$ of height one, width $r$, separated by
$3a_*$ on $[0,1]$, with a fixed rescaled shape. Prescribe
only the numbers
$$
 \|q_j(t)\|_\infty=\epsilon\lambda^{-1/3}g(t),\qquad
 \|P_j V(t)\|_\infty=\lambda\|q_j(t)\|_\infty .
$$
Set the other output sizes to zero. Each allowed interval
meets at most one bump for large $\lambda$, so (6) of D13a
holds numerically with $\Omega_j=\epsilon$ up to constants
for that block. The resulting $B^2=\epsilon^2\lambda^{1/3}g^2$
has integral $O_\delta(\epsilon^2\lambda^{-1/3})$. Yet
$\|P_j V\|_{L^4_t L^\infty_x}\simeq_\delta
\epsilon\lambda^{5/6-1/3}$. These numbers test the budget
and summation alone. They do not provide a graph or solve
the equations. D13f leaves open whether the dynamics permit
this concentration on many successive intervals.

## 4. Measures with a growth bound

As a consequence of (1), assume $\mu([s,s+u])\le M u^\alpha$
for $0<u\le1$, $0\le\alpha\le1$. Write $Y_a(\mu)$ for the
square sum of D13a with time measure $d\mu$ on $K$ and put
$\theta=\max(0,\alpha-1/3)/4$. Then
$$
\begin{aligned}
 &\|q\|_{Y_{\sigma+\theta}(\mu)}
       +\|V\|_{Y_{\sigma-1+\theta}(\mu)}\\
 &\hspace{12mm}\lesssim
 M^{1/4} h^{\min(\alpha/4,1/12)} E_{\sigma,0}.
\end{aligned} \tag{4}
$$
For $\alpha\le1/3$ this is spatial Bernstein and the energy
estimate. Otherwise the coefficient in (1) after weighting,
apart from $C_\delta M^{1/4}\Omega_j$, is bounded by
$$
 \min\left(h^{\alpha/4}\lambda^\theta,
              (\lambda^{-1/3}+h+\mathcal I(K))^{1/4}\right).
$$
Indeed $4\theta-\alpha=-1/3$. Split at $\lambda=h^{-1}$
and apply D13a (2). Use $\mu(K)\le M h^\alpha$ for the ball.
The result follows from D13a (5). At $\alpha=1$ this
recovers the time factor in D13a (1). This statement uses
positive observations only, without changing the time
measure in the source norm.

The exponent of $h$ at these weights is sharp. Take
$h=\lambda^{-1}$ in D13f and
$d\mu=h^{\alpha-1}\mathbf1_{[0,h]}\,dt$. Every interval
of length $u$ has mass at most
$h^{\alpha-1}\min(u,h)\le u^\alpha$. The retained slope
block costs at least $c\epsilon h^{\alpha/4-\theta}$
in the weighted norm, giving exactly the exponent in (4).

Here $h$ measures the enclosing interval. Using the
Lebesgue measure of a possibly disconnected observation
set instead would fail. For $0<\alpha<1$, take $n$
equally spaced intervals of length $b=n^{-1/\alpha}$
in $[0,1]$, with mass $1/n$ uniformly on each.
The growth constants stay bounded. For $u\le b$ use
the density $1/(nb)$, for $b<u<1/n$ at most two intervals
are met, and for $u\ge1/n$ at most $nu+2$ are met.
The union has length $nb\to0$. A fixed D13f packet with
$\lambda=2$ on $[0,1]$ has a projected slope bounded below
in $L^\infty_x$ at every time. Hence the left hand side
stays bounded below while a positive power of $nb$ vanishes.
