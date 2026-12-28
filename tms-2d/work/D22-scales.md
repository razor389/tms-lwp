# D22d · Selecting the spatial scales

23 December 2026 · [Fixed cells](D22-data.md) · [Physical estimates](D22-bounds.md)

## 1. Why vary the radius

A single lattice pays for the full $L^2$ gradient in
D22a (4). When that cost is converted to a high physical
norm at small $R$, formula D22b (5) can be very large.
The aim here is to localize the **same** solution on
larger balls wherever the data allow it.

Write $a=s-1\ge4/3$, $\gamma=a-1$ and $F=\partial_xP$.
For $\gamma=k+\theta>0$ with $k$ integral and
$0\le\theta<1$ use the local seminorm
$$
 J_\gamma(F;B)=
 \begin{cases}
 \|\partial_x^k F\|_{L^2(B)},&\theta=0,\\
 [\partial_x^k F]_{\theta,B},&0<\theta<1 .
 \end{cases}
$$
The brackets are D22a §2. Derivatives of a given order
are arrays, measured with positive norms. Define
$$
 K(y,l)^2=\|F\|_{L^2(B(y,12l))}^2+
               l^{2/3}J_{1/3}(F;B(y,12l))^2 .
$$
For small $\delta>0$ fixed by $A,q_*$, assume that
$K(y,R)\le\delta$ for every $y$. This follows from (3)
of D22a with a smaller $c$, also for D22c (1).
It also follows from the local criterion with a smaller
$\epsilon_0$. Cover $B(y,12R)$ by finitely many radius
$R$ balls. Pairs at distance below $R$ with first point
in one such ball are in the concentric radius $6R$ ball.
For larger distances integration of the kernel gives
$C R^{-2/3}$ times the local squared $L^2$ norm of $F$.

We will use dyadic cubes $C_i$ of sides $l_i\ge R$
with centers $x_i$. Let $D^{[i]}$ be the perturbation
data of D22a (2) at center $x_i$ and scale $l_i$,
using $f_i(z)=\phi_0(x_i+l_i z)/l_i$ and $v_i(z)=\phi_1(x_i+l_i z)$
in the subtraction. The key bound will be
$$
       \sum_i l_i^{-2\gamma}\|D^{[i]}\|_{\mathcal H^s}^2
                       \lesssim_{s,A,q_*}\|P\|_{\dot H^a}^2 . \tag{1}
$$

## 2. Higher orders on one ball

For a fixed ball $B$ use the sum of derivative $L^2$
norms through order $k$ and, when $\theta>0$, the last
fractional seminorm for its $H^\gamma$ norm. Then
$$
       \|F\|_{H^\gamma(B)}
                \lesssim_{\gamma,B}\|F\|_{L^2(B)}+J_\gamma(F;B). \tag{2}
$$
For $\theta>0$ subtract a polynomial of degree at most $k$
so that all mean derivatives of the remainder through
order $k$ vanish. This triangular system is solved from
highest order down. At the top the squared $L^2$ norm of
a mean-zero function is bounded by its squared fractional
seminorm times a fixed constant, by averaging differences.
Descend by ordinary Poincaré. For $\theta=0$ use degree
$k-1$ and start with the top derivative itself. The
polynomial is controlled in every required norm by its
$L^2$ norm by finite dimensionality. This proves (2).

In particular the $1/3$ seminorm is bounded by the
right side for all $\gamma\ge1/3$. For $\gamma<1$
compare the kernels. For $\gamma\ge1$ bound the difference
by integrating the gradient along segments. At displacement
$h$ the squared $L^2$ cost on $B\cap(B-h)$ is at most
$|h|^2\|\partial_x F\|_{L^2(B)}^2$ by convexity.

For a ball $B=B(y,6l)$ write $D^{[y,l]}$ for the
corresponding data at scale $l$. We claim
$$
 \|D^{[y,l]}\|_{\mathcal H^s}
    \lesssim_s\|F\|_{L^2(B)}+l^\gamma J_\gamma(F;B). \tag{3}
$$
Rescale to radius six. Apply (2) to the rescaled slope
gradient. After subtracting the mean slope, Poincaré
bounds the remaining slope $L^2$ norm. This controls its
full local $H^a$ norm. Interior cutoff and embedding give
the central sample. The height remainder has mean zero
against $\psi$ and its gradient is the centered spatial
slope. Weighted Poincaré and the same derivative bounds
control its local $H^{a+1}$ norm. Multiplication by the
interior cutoff and zero extension are bounded here.
Apply the product rule at integer orders and the cutoff
difference estimate of D21e §1 at the last fraction,
using the gradient bound above for lower derivatives.
For $0<\theta<1$ the cutoff increment costs at most
$C\int_0^\infty\min(1,r^2)r^{-1-2\theta}\,dr
=C((2-2\theta)^{-1}+(2\theta)^{-1})$ and the exterior
pairs use the support gap. This proves (3) with the
stated scaling.

## 3. The cover and its enlarged balls

Use a nested grid of half-open cubes of sides $2^jR$,
$j\ge0$. A cube of center $y$ and side $l$ is admissible
if $K(y,l)\le\delta$. All base cubes are admissible.
The radius $12l$ balls are nested along each ancestor
chain, and the weight increases. For $P\ne0$ the
$1/3$ seminorm of $F$ is positive on some fixed ball.
Otherwise $F$ would be constant, hence zero by square
integrability, and so would $P$. Each chain eventually
contains this ball in its enlarged balls and fails the
test. The zero solution needs no cover.

Select the maximal admissible cubes. They tile the plane
with disjoint interiors. Put $B_i=B(x_i,6l_i)$.
If $B_i$ meets $B_j$ with $l_i\le l_j/8$, then the
radius $24l_i$ ball of the parent of $C_i$ lies inside
$B(x_j,12l_j)$. Indeed
$$
 6l_j+(6+1/\sqrt2+24)l_i<12l_j .
$$
The parent would be admissible, a contradiction. Thus
meeting enlarged balls have comparable sizes. Disjointness
of the cubes implies bounded overlap of the $B_i$ by
packing. These balls are locally finite as well. Near a
fixed point, balls of unbounded radii meeting a bounded
set would have their radius $12l_i$ enlargements eventually
containing the fixed ball of positive seminorm. Bounded
radii are handled by $l_i\ge R$ and packing.

Choose a nonnegative bump supported in the unit ball and
one on the unit cube centered at zero. Normalize the sum
of its translates and dilates to obtain a partition
$\lambda_i$ supported in $B(x_i,l_i)$ with
$|\partial_x^k\lambda_i|\le C_k l_i^{-k}$. The denominator
is at least one and active radii are comparable.

On each $B_i$ the small-data test of D21e (1) costs
at most $C\delta$. On the other hand the ball
$B_i^+=B(x_i,25l_i)$ includes the parent's test ball.
By its failure and (2) on the rescaled radius $25$ ball,
$$
 \delta\lesssim_s
 \|F\|_{L^2(B_i^+)}+l_i^\gamma J_\gamma(F;B_i^+). \tag{4}
$$
There is no bounded overlap assertion for $B_i^+$.

## 4. Paying for the number of cells

Select disjoint balls from $B_i^+$ in order of increasing
dyadic radius, using a maximal disjoint subfamily among
those still available at each size. Assign each discarded
ball to one selected ball it meets of no larger radius.
For a fixed selected ball and one larger or equal scale
the assigned centers lie within $50$ times that larger
side. The original disjoint cubes give a uniform count.
Since $\gamma>0$, geometric summation gives
$$
       \sum_i l_i^{-2\gamma}
         \lesssim_\gamma\sum_{i\ {\rm selected}}l_i^{-2\gamma}.
$$
For each selected ball (4) gives
$$
 l_i^{-2\gamma}\lesssim_{s,\delta}
        \int_{B_i^+}|F|^{2a}\,dx+J_\gamma(F;B_i^+)^2 . \tag{5}
$$
Indeed either the second term in (4) is large enough,
or $\|F\|_{L^2(B_i^+)}\gtrsim_s\delta$. In the latter
case Hölder gives the power $l_i^{2-2a}$ in (5).

Here is the global interpolation bound used to sum (5),
$$
           \int |F|^{2a}\,dx\lesssim_a
                    \|P\|_\infty^{2a-2}\|P\|_{\dot H^a}^2 . \tag{6}
$$
For $\lambda>0$ cut off $P$ at frequency
$L=c\lambda/\|P\|_\infty$ with a sufficiently small
fixed $c$. The low gradient is at most $\lambda/2$
by convolution. Chebyshev and Plancherel bound the area
where $|F|>\lambda$ by
$C\lambda^{-2}\int_{|\xi|\ge L}|\xi|^2|\widehat P|^2\,d\xi$.
Multiply by $2a\lambda^{2a-1}$ and integrate. The inner
integral is over $0<\lambda\le C\|P\|_\infty|\xi|$ with
power $2a-3>-1$. This gives (6).

Disjointness now bounds the selected sum by
$C_{s,A,\delta}\|P\|_{\dot H^a}^2$. Apply (3) on each
$B_i$, using $\|F\|_{L^2(B_i)}\le\delta$ and bounded
overlap for the seminorms. This proves (1). The constants
in counting may depend on $s$, but $\delta$ only has
to meet the lowest smallness threshold.
