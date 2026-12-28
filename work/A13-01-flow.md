# A13-01 · Restart, maximal intervals and continuation

21 December 2026 · [Charts](A13-01-charts.md) · [Comparison](A13-01-stability.md) · [Regularity](A13-01-energy.md) · [Result](A13-01.md)

These consequences use just (C1)–(C8), (S4) and (E1)–(E6).
Take $\mathcal H^l=H^{l+1}\times H^l$, $l\ge s=7/4$, and
$$
 \mathcal O^l=\{D\in\mathcal H^l:\inf_x Q(q[D])>0\}.
$$
This set is open by uniform convergence of slopes. Pointwise
positivity suffices since the slope is continuous and vanishes
at infinity. Use endpoint solutions with continuous state in
$\mathcal O^s$ of the divergence equation, with original
increasing-time velocity at every restart.

## Local evolution and the maximal domain

For every $D\in\mathcal O^s$ take the union of all open time
intervals containing zero carrying such a solution with data
$D$. The union is a nonempty open interval $I_D=(T_-(D),T_+(D))$.
On common intervals any two solutions agree. Indeed at each time
of agreement construct the local reference of (C8) for that
state. Time translation preserves the equation. Both solutions
agree with the reference by (S4) and exhaustion, so the agreement
set is relatively open. It is relatively closed by state continuity.
Consequently the union defines one solution, denoted by its state
$\mathcal S_t D$. Closed local intervals from (C2) lie inside
$I_D$ since their endpoints admit restarts. Pasting at an endpoint
is legitimate by (S4) on the one-sided intersection with the
restarted graph. The same comparison works on any finite common
cone against the second class of (S4), by covering the time
segment with finitely many reference intervals and passing the
exact shrunken balls from one step to the next. The canonical
competitor traces agree on internal faces by their local continuity.

For $h\in I_D$, the shifted graph is a solution with data
$\mathcal S_hD$. Shifting back any extension would extend the
original maximal graph. Hence
$$
 I_{\mathcal S_hD}=I_D-h,\qquad
 \mathcal S_t(\mathcal S_hD)=\mathcal S_{h+t}D
       \quad(h+t\in I_D). \tag{F1}
$$
At fixed $t$ this has inverse $\mathcal S_{-t}$ on the corresponding
domain. There is no assertion that a bounded set of data is
invariant.

On each compact subinterval $K\subset I_D$ containing zero
one has finite common bounds of (C1) with strictly positive
margin. In fact the state path is compact in $\mathcal O^s$ and
the infimum of $Q$ is continuous there. Take a common radius from
(C2) including room for convergent data, and a finite partition
of $K$ about zero with lengths less than that radius. Restart on
each piece from the end nearer zero. At the next partition point
the state is the one already known by (S4). Thus for $D\in
\mathcal O^l$, $l\ge s$, persistence on each piece proves
$$
 \mathcal S_\cdot D\in C(K,\mathcal O^l),\qquad
 I_D^{(l)}=I_D, \tag{F2}
$$
where the left interval in the equality is maximal in the
order-$l$ continuous class. This also rules out a gain of order
at a single time, by applying the same result backwards.

For $D_j\to D$ in $\mathcal H^l$ use (E1)–(E6) first on the
pieces adjacent to zero. The evolved states converge in
$\mathcal H^l$ at their other ends. Thus they lie in the enlarged
class of (C1) there for all sufficiently large $j$. Induction
over the finite partition proves $K\subset I_{D_j}$ eventually,
with convergence in all the indicated norms on $K$. For $X$
the squared supremum in each block is bounded by the sum of
the corresponding squared suprema over pieces. For each
spacetime sum use the triangle inequality over pieces.
Enlarging $K$ slightly within $I_D$ and using continuity in time
now gives an open domain and joint continuity,
$$
 \{(t,D):D\in\mathcal O^l,\ t\in I_D\}
    \longrightarrow \mathcal O^l,\qquad
 (t,D)\longmapsto\mathcal S_tD . \tag{F3}
$$
Indeed a failure of openness would give a sequence outside
the domain approaching one of its points, contradicting the
compact interval conclusion. Both positive lifetimes $T_+$ and
$-T_-$ are lower semicontinuous.

## A necessary condition for finite endpoints

Let $T$ be either finite endpoint of $I_D$. Then along $I_D$
$$
 \|q(t)\|_{H^s}+\frac1{\inf_x Q(q(t,x))}\ \longrightarrow\ \infty
            \quad(t\to T). \tag{F4}
$$
Otherwise a sequence tending to $T$ with both terms bounded
has uniform restart radius by embedding and (C2). The norm
of the undifferentiated height does not enter that choice.
For a late term, (F1) would extend the graph across $T$.
More quantitatively, at every $t\in I_D$ with
$\|q(t)\|_\infty\le P$ and $\inf_xQ(q(t,x))\ge q_0>0$,
$$
 |T-t|\ \ge\ c(P,q_0)(1+\|q(t)\|_{\dot H^{7/4}})^{-4}. \tag{F5}
$$
Apply (C2) with $M=\|q(t)\|_{\dot H^s}$ to that single state.
In particular a bounded pointwise slope and a uniform timelike
margin force $1+\|q(t)\|_{\dot H^s}\gtrsim_{P,q_0}|T-t|^{-1/4}$
if $T$ is finite. These are implications within the graph
solution class. They do not establish a finite lifespan or the
optimal dependence of the radius on the data.
