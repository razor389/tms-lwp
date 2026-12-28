# D10e · Disconnected sets of times

22 December 2026 · [Question](D10.md) · [Sharp time weight](D10-sharpness.md)

## 1. Two different time sets

D01b §1 takes $K$ to be a **closed subinterval** of $I$
and $D\subset K$ measurable. D10a proves that statement.
The question in D10 used the shorter phrase “closed $K$.”
If $K$ is an arbitrary closed set and the source norm counts
only time in $K$, the claimed uniform estimate fails.
We give a smooth counterexample and the sharp replacement.

For this discussion take a finite positive Borel measure
$\mu$ supported on a nonempty compact set $K\subset I$. Allow forms
defined on all of $I$, locally $C^1$ up to the faces. Use
$$
 \mathcal E_K(G)=\sup_{t\in K}\|G(t)\|_2+
                         \int_K\|\mathcal LG(t)\|_2\,dt .
$$
Thus the integral excludes open gaps. Restricting smooth
forms to $K$ avoids any issue of defining derivatives only
on a closed set. All suprema of quotients below use finite
positive denominator. The zero measure is trivial.

## 2. A flat counterexample

Fix $Q_{\rm out}\ne0$. Take $q=0$ and put $N$ closed intervals $K_i$ of length $r$
separated by gaps of length $r$ inside $I$.
Let $K=D=\bigcup_i K_i$. On each $K_i$ use a flat gradient
packet of D10d §3 with $d=r$ and center at the midpoint.
Multiply each form by a smooth time cutoff equal to one on
a neighborhood of $K_i$, using disjoint supports with the
derivatives in the gaps or outside $K$. Add the resulting
forms. The energy is one on $K$ and the source vanishes
there. The output satisfies
$$
 \|Q_\lambda G\|_{L^4_D L^\infty_x}
            \gtrsim_Q N^{1/4}\lambda^{3/4},
 \qquad W_\lambda(|D|)=\lambda^{3/4}.
$$
One may take $N$ comparable to $\delta\lambda^{2/3}$ for
arbitrarily large $\lambda$ on a slab of length
$\delta\lambda^{-1/3}$. This contradicts a uniform constant
for the literal extension. The gaps allow independent
restarts at no cost to $\mathcal E_K$. For an energy interval
containing those gaps the same source is charged there.
In particular any disconnected **observation** set remains
allowed in D10a.

## 3. The weight when gaps are free

Assume D10a (1) with its smallness thresholds and $Q_{\rm out}\ne0$. Denote by
$\mathcal J$ the connected components of $K$ of length
strictly greater than $r$. They are disjoint closed
intervals and there are finitely many. Put
$$
 K_{\rm rem}=K\setminus\bigcup_{J\in\mathcal J}J,\qquad
 M_r(K,\mu)=\mu(K_{\rm rem})
          +\sum_{J\in\mathcal J}m_r(\mu|_J).
$$
The remainder may contain short intervals, points or a
closed set with no intervals. Then
$$
 \sup_G\frac{\|Q_\lambda G\|_{L^4(d\mu)L^\infty_x}}{\mathcal E_K(G)}
           \simeq_Q\lambda M_r(K,\mu)^{1/4}. \tag{1}
$$
For a finite union of disjoint closed intervals this is the
fourth root of the sum of the fourth powers of the individual
optimal bounds. For a single interval (1) agrees with D10d.
If $K$ has no nondegenerate intervals the weight is its full
measure.

For the upper bound apply D10a (4) on each $J\in\mathcal J$,
using $\mathcal E_J\le\mathcal E_K$. On $K_{\rm rem}$ use
$\|Q_\lambda G(t)\|_\infty\le C_Q\lambda\mathcal E_K$.
Add fourth powers. For measurability, local continuity and
the uniform $L^2$ bound give weak continuity in $L^2$ along
$K$ by compactly supported tests. Each evaluation of
$Q_\lambda G(t)$ is a continuous functional on $L^2$.
The spatial output is continuous and its supremum is the
countable supremum over rational points. Equivalently, the
weakly continuous map into separable $L^2$ is measurable
in norm by finite orthogonal projections, and convolution
maps it continuously in norm into $C_0$.

## 4. Finitely many restarts suffice

Choose a countable dense subset of the open gaps in the
convex hull of $K$. Cut $K$ at its first $n$ points and keep
the resulting nonempty compact pieces. For a finite list
of cuts these pieces have positive separation. If there are
no gaps use the single interval. The nested pieces containing
a particular component $J\in\mathcal J$ decrease to $J$,
since any point in a different component is separated from
it by an open gap. For large enough $n$ those pieces are
distinct and their total extra mass outside the corresponding
$J$ is at most $M_r(K,\mu)/2$ by continuity from above.

All other pieces eventually have diameter at most $2r$.
Otherwise choose a sequence of later partitions with pieces
of diameter greater than $2r$ containing no long component.
Pass to convergent subsequences of the two extreme points
with limits $a,b\in K$, $b-a\ge2r$. A gap between $a$ and
$b$ would eventually provide a permanent cut between the
two extreme points. Thus $[a,b]\subset K$. The pieces then
meet the interior of a component of length greater than $r$
and contain it, a contradiction.

Fix a finite partition with both properties and write the
pieces as $K_i$. On a piece containing a long component,
$m_r(\mu|_{K_i})$ is at least the contribution of that component.
On each remaining piece this quantity is at least half of
$\mu(K_i)$ by covering with two intervals. It follows that
$$
 \sum_i m_r(\mu|_{K_i})\ge M_r(K,\mu)/4 .
$$
Choose pairwise disjoint open neighborhoods of all the
pieces, including those of zero mass. For each piece of
positive mass use D10d §1 on its hull
with measure $\mu|_{K_i}$. The wave used there is smooth on
$I$, its gradient has energy bounded on $I$ by a universal
constant and its observation norm on $K_i$ is at least
$c_Q\lambda m_r(\mu|_{K_i})^{1/4}$. Multiply its gradient
by a smooth cutoff equal to one near $K_i$ and supported
in its own neighborhood. There are only
finitely many cutoffs, so the sum is smooth even when the
original set has infinitely many gaps. Its source vanishes
on $K$ and its energy there is bounded uniformly. Summing
the lower bounds in fourth powers proves (1).

This identifies the loss when source costs are deliberately
excluded on the gaps. It provides no lower bound for the
number of short slabs needed to follow a single nonlinear
solution.
