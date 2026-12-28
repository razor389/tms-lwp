# A15-01 · Arbitrary pairs and any starting slice

21 December 2026 · [Negative energy](A15-01-dual.md) · [Frequency estimate](A15-01-tail.md) · [Result](A15-01.md)

For the two solutions of [A13](A13-01.md) with real data
$D^0,D^1$ in its original bounded family
$\|D^b\|_{\mathcal H^s}\le A$, $Q(q[D^b])\ge q_*$, $s=7/4$,
put $U=q^1-q^0$ on $I=[-R,R]$. We show for **every** $t_0\in I$
$$
 \begin{aligned}
 \|U\|_{X_a(I)}&\simeq_{a,A,q_*}\|U(t_0)\|_{H^a},
           && -1-1/44<a<1/44,\\
 \|U\|_{C_I\dot H^{-1}}&\simeq_{A,q_*}\|U(t_0)\|_{\dot H^{-1}}
           &&\text{if the right side is finite}.
 \end{aligned} \tag{P1}
$$
Here $X_a$ has the time supremum inside the block sum as in
[T1](A15-01-tail.md). For the first line the constants can be
taken uniform on any compact subinterval of the order range.
Indeed one $e$ in (T5) suffices there. No assumption on the
separate homogeneous negative norms is used.

## Starting at zero

Write $G=U(0)$, and let the input distance $d_0$ be either
of the two norms on the right of (P1). Fix the order for the
inhomogeneous comparison. If $d_0$ is small depending on
$A,q_*$ then $\|G\|_\infty$ is uniformly small. In fact the
inhomogeneous norm $H^{-2}$ is bounded by $C d_0$ in both
cases. For $M\ge1$ Fourier splitting gives
$$
 \|G\|_\infty\lesssim M^{7/2}d_0+2A M^{-1/4}. \tag{P2}
$$
Choose $M$ once, then the distance threshold. Take the
smallness so the slope segment stays close enough to its
first endpoint to lose at most $q_*/8$ in $Q$. This follows
from $|Q(p+u)-Q(p)|\le(2|p|+|u|)|u|$ and the endpoint
pointwise bound of A13 (C1).

Apply the same smooth cutoff $S_j$ to both data sets.
Uniform convergence of their slopes by [A14 (D1)](A14-01-data.md)
holds also for their convex combinations. For all sufficiently
large $j$ the entire smoothed data segment therefore has
$Q\ge3q_*/4$. Its inhomogeneous data norm is at most $A$.
The segment thus meets (L1) on the original $I$ and A13 (3)
holds for each pair of its members. Apply [T7](A15-01-tail.md)
or [N8](A15-01-dual.md) with $S_j G$ as the slope difference.
The cutoff is contractive in the input norm. By A13 the solutions
at both endpoints converge in $X_s$, hence in $X_a$ in the
stated range. For the homogeneous conclusion use strong
$C_I L^2$ convergence on every fixed annulus with multiplier
$|\xi|^{-1}$, then exhaust the punctured frequency space.
The supremum bound passes at every time, including the faces.

To check homogeneous continuity directly, use the solved
graph equation [A13 (C7)](A13-01-charts.md). Each slope obeys
$\partial_t q=H^i(q)\partial_i q$ with smoothly extendible
coefficients on the compact range. Time derivatives here
are in $C_I\dot H^{-1}$ with
$$
 \|\partial_t q\|_{C_I\dot H^{-1}}\lesssim_{A,q_*}
       \|q\|_{C_I L^2} \tag{P3}
$$
by (N1), the identity for the spatial derivative, and continuity
of the coefficients in $L^\infty$ and of their first spatial
derivatives in $L^3$. Integrate in time and identify the resulting
difference with $q(t)-q(0)$ in distributions. This does not
put an individual $q(0)$ in $\dot H^{-1}$. It proves continuity
of $U$ there when $G$ has finite negative norm.

For $d_0$ above the fixed threshold, separate A13 (2) bounds
in $X_s$ prove the first line since the absolute bound costs
at most a constant times $d_0$. For the second line (P3)
bounds the change from $G$ by an absolute constant, again
absorbed by $d_0$. Neither step joins distant slopes by a line.

## Restart

By A13 (1)–(2) the state norms in $\mathcal H^s$ along the
two paths are bounded by some $A'$ depending only on $A,q_*$.
The timelike margins are at least $q_*/2$. At every common
time apply the preceding result with these bounds and restart
radius $R'=R(A',q_*/2)>0$. The restarted graphs coincide with
the originals on the overlap by [A13 (S4)](A13-01-stability.md).
Cover from $t_0$ towards both ends by consecutive intervals
of length at most $R'$, at most $2+\lceil2R/R'\rceil$ pieces
in total. Preserve the increasing-time velocity also when
proceeding backwards. The bound on one piece controls the
next initial distance by evaluation at the adjoining face.
In the inhomogeneous case the squared supremum at each block
is bounded by the sum of the squared suprema on the pieces.
All constants therefore depend only on the displayed parameters.
The reverse estimates follow by evaluating at $t_0$, using
finite overlap and Plancherel for $X_a$. This proves (P1)
without assuming the entire solution remains in the original
bounded set of data.
