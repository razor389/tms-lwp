# L10-02 · Comparison of rough graphs on physical cones

24 December 2026 · [Card](L10.md) · [Conventions](../notes/notation.md)
· [Smooth comparison](L9-04-result.md)

## Claim

This independent approach to (L10.2)–(L10.3) works directly
with smooth comparison on physical balls. It gives a local
uniqueness class for patching. No existence theorem for rough
solutions enters the comparison.

Use $X=(\tau,z)$, $P=d_X\phi$ and $m=\operatorname{diag}(-1,1,1,1)$.
All balls, time differences and norms below are physical with
positive Lebesgue measure. For a spatial field $V$ set
$$
 \begin{aligned}
 Z(V)&=\|(\sqrt{1+l}\,2^{5l/3}\|P_l V\|_2)_{l\ge0}\|_{\ell^6},\\
 A_r(V)&=\|V\|_{H^r}+\mathbf1_{\{r=5/3\}}Z(V),\qquad
 5/3\le r\le7/4,\qquad \rho=r-3/2 .
 \end{aligned}
$$
Consider distributional solutions of
$$
 \partial_\alpha(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0,\qquad
 Q(P)=1+m^{-1}(P,P).
$$
On compact subcylinders up to any included faces assume
$Q\ge q_*>0$ a.e. and an essentially uniform bound on $A_r(\zeta P)$
for smooth compact spatial cutoffs supported in the open spatial
domain. Constants can depend on the fixed larger cylinder,
cutoffs and margins. Use the continuous representative and
traces constructed below.

For **two** such solutions with common bounds, on sufficiently
small concentric balls and $d=|\tau_1-\tau_0|<R$, write
$W=\phi^1-\phi^0$. Then
$$
 \begin{aligned}
 \|d_X W(\tau_1)\|_{L^2(B_{R-d})}
       &\le C\|d_X W(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau_1)-W(\tau_0)\|_{L^2(B_{R-d})}
       &\le C d\,\|d_X W(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                     \tag{1}
$$
It suffices that the intervening cylinder on $B_{4R}$ be in
the fixed region of control with a cutoff equal to one there.
The radius threshold is uniform on compact sets with these
bounds. The constant is independent of radii, centers, time
direction, higher norms and smoothing. The plane bounds and
the strict L7 gap are allowed. By subdivision, agreement on
any base ball propagates through the physical unit speed cone
inside the common domain. The comparison constant in (1) is
only asserted on the small balls.

For $s>8/3$ take $r=\min(s-1,7/4)$. Continuous local $H^{s-1}$
slopes and pointwise timelikeness suffice. At equality the
local essential bound on $Z$ is additional. We assume neither
smallness of the competitor nor a spacetime estimate for it.

## Time tangent on physical slices

Write $v=P_{\rm t}$, $w=P_{\rm sp}$, $D=1+|w|^2$,
$\pi=v/\sqrt Q$, $F_i=w_i/\sqrt Q$. Divergence and curl give
$$
 \partial_\tau\pi=\partial_i F_i,\qquad
 \partial_\tau w_i=\partial_i v,\qquad
 v=\frac{\pi\sqrt D}{\sqrt{1+\pi^2}} .                            \tag{2}
$$
The first sign uses the time component $-\pi$ of the divergence
flux. Spatial chain rules hold first on almost every slice by
smoothing on an interior ball. The $H^1$ convergence of the
slopes and uniform convergence from $H^r$ justify the rule
in $L^2$. The right sides in (2) are locally bounded in
$L^\infty_\tau L^2_z$. Integrating against spatial tests gives
a locally Lipschitz $L^2$ representative of $(\pi,w)$, including
one-sided limits. Indeed subtract the time primitive of each
right side and test to identify a constant in $L^2$. The
inverse in (2) is Lipschitz on the bounded range, giving the
same property of $P$.

Each cutoff bound passes to every time by taking good slices,
using $L^2$ continuity, finite partial sums and then monotone
convergence. For the $H^r$ norm use the Fourier weight truncated
at a finite radius. Interpolation gives $C_\tau H^{r'}_{\rm loc}$
for $3/2<r'<r$, hence a continuous representative retaining
the same timelike margin. The right sides in (2) are now
continuous in local $L^2$. In the inverse difference quotient
the remainder costs
$C\|\Delta(\pi,w)\|_\infty\|\Delta(\pi,w)/h\|_2=o(1)$ for a
time step $h$. This gives $P\in C_\tau^1 L^2_{\rm loc}$,
including the faces. In particular the original height has
a $C^1$ representative locally, up to constants, by integrating
its continuous gradient. Differentiating (2), using
$\partial_\tau w_i=\partial_i v$ and
$Q^{3/2}\partial_i F_i=Q\partial_i w_i+v w_i\partial_i v
-w_i w_j\partial_i w_j$, yields
$$
 \partial_\tau P=\mathsf B^i(P)\partial_i P,\qquad
 \mathsf B^i(P)=
 \begin{pmatrix}
  2v w_i/D & (Q\delta_{ij}-w_iw_j)/D\\
  \delta^i_l & 0
 \end{pmatrix}.                                                    \tag{3}
$$
This is the physical solved equation. No positivity of the
spatial block of the spacetime inverse in this chart is used.
Both mixed contributions are retained. Positivity almost
everywhere without a local uniform margin is outside the weak
time class used here.

## Normalizing one slice

Fix a center $x_*$ and a scale $R\le1/2$. Use
$z=x_*+Ry$, $\tau=\tau_0+Ru$ and height $R^{-1}\phi$ up
to constants. Slopes and the solved equation are unchanged
in form. For each time slice write $p=P(\tau,x_*)$. Then
$|p|\le A_1$, $Q_p\ge q_*$ for a fixed family. With
$V=\zeta P(\tau)$, $\zeta=1$ on $B_{4R}(x_*)$, we claim
for each fixed smooth cutoff $\chi$ supported in $B_4(0)$
$$
 A_r\big(\chi(y)(V(x_*+Ry)-V(x_*))\big)
                \le C_\chi R^\rho A_r(V).                        \tag{4}
$$

Here is a direct check including the low ball. Write
$2^{-k-1}<R\le2^{-k}$, $d_l=2^{rl}\|P_l V\|_2$.
Bernstein and the mean value formula bound the centered
terms $l<k$ in $H^2$ after cutoff by
$$
 C\sum_{l<k}R\,2^l 2^{-\rho l}d_l
 \le C R^\rho\sum_{l<k}2^{-(1-\rho)(k-l)}d_l.
$$
The first two derivatives have this bound since $R2^l\le1$.
The subtracted constants for $l\ge k$ cost at most
$C R^\rho\sum_{l\ge k}2^{-\rho(l-k)}d_l$.
The $H^2$ norm controls $A_r$, also at equality by exponential
decay of $\sqrt{1+l}\,2^{-l/3}$. These estimates also show
$|V(z+h)-V(z)|\lesssim |h|^\rho A_r(V)$ at $|h|\le1$.

For the remaining terms $l\ge k$, put $n=l-k$. Their
rescaled $L^2$ norm before multiplication is
$R^{-3/2}2^{-rl}d_l\lesssim R^\rho 2^{-rn}d_l$.
Two derivatives on the product with $\chi$ cost $C2^{2n}$.
After $P_i$ and weight $2^{ri}$ the output is bounded by
$$
 C R^\rho d_l\,
 2^{-(2-r)(i-n)_+-r(n-i)_+}.
$$
For $i=0$ use the undifferentiated estimate. At equality
the ratio $\sqrt{(1+i)/(1+l)}\le\sqrt{1+|i-n|}$ keeps the
kernel summable. Young for $\ell^2$ and $\ell^6$ proves (4).
The same two derivative calculation without scaling proves
boundedness of multiplication by a fixed smooth cutoff on
$A_r$. The localization powers use $0<\rho<1$, $r<2$.

Choose $\chi=1$ on $B_2$, supported in $B_3$. Use the
compatible perturbation data
$$
 \begin{aligned}
 H(y)&=R^{-1}(\phi(\tau,x_*+Ry)-\phi(\tau,x_*))-p_{\rm sp}\cdot y,\\
 E_u&=\left(\chi(y)(v(\tau,x_*+Ry)-p_{\rm t}),\
                          \partial_y(\chi H)\right).
 \end{aligned}
$$
The gradient of $H$ on $B_3$ has $H^1$ and uniform norm
at most $C R^\rho A_r(V)$ by (4) with a larger cutoff.
Radial integration from zero controls $H$ itself there.
Consequently $H\,\partial_y\chi$ costs $C R^\rho A_r(V)$
in $H^2$. In total,
$$
 A_r(E_u)\lesssim R^\rho A_r(V),\qquad
 p+E_u=P(\tau,x_*+R\,\cdot)\quad\text{on }B_2.                    \tag{5}
$$
Choose $R$ small for the physical thresholds of L9-04 (4),
with room for one smooth restart. For the restart, L7-04 (8)
controls the weighted norm on *every* slice at equality by
$a_j(t)=2^{5j/3}\|P_j q(t)\|_2\le c_j(J)$ on each half.
The normalized chart transfers these bounds by finite overlap,
including the ball, with the time shear and $1/n_p\ge1$
as in L9-01. Smallness is uniform even though $p=p(u)$.

## Comparing at a fixed target

Suppress the physical rescaling in the notation. Let the target
be $u=\epsilon b$, where $\epsilon=\pm1$ and $0<b<1$.
Take a nonnegative $C^\infty$ mollifier $\kappa$ supported in
the unit ball with integral one, $\kappa_\eta(y)=\eta^{-3}
\kappa(y/\eta)$, $0<\eta<1/2$. At elapsed time $a\in[0,b]$
form the smooth full initial slope
$$
 Z_\eta(a)=p(\epsilon a)+\kappa_\eta*E_{\epsilon a}.
$$
It is compatible, with perturbation in every $H^m$ and
$A_r$ norm no larger than in (5) by convolution on each block.
On $B_1$ it is exactly $\kappa_\eta*P(\epsilon a)$, independent
of the exterior construction. The component denoting time
velocity always uses increasing physical time. Compact support
of the mollifier matters for this local argument.

Let $V^a$ be the full slope of the L9 smooth graph launched
at $u=\epsilon a$ with these data. Put
$$
 Y_\eta(a)=V^a(\epsilon b)|_{B_{1-b}},\qquad
 f_\eta(a)=\partial_a Z_\eta(a)
         -\epsilon\mathsf B^i(Z_\eta(a))\partial_i Z_\eta(a)
                       \quad\text{on }B_1 .
$$
On $B_1$, (3) gives $Z_\eta\in C^1_a L^2$, with
$f_\eta\in C_a L^2$. For fixed normalization, uniformly in $a$,
$$
 \|f_\eta(a)\|_{L^2(B_1)}
 \lesssim \eta^\rho
     [P(\epsilon a)]_{C^\rho(B_2)}\|\partial_y P(\epsilon a)\|_{L^2(B_2)}
 \longrightarrow0 .                                              \tag{6}
$$
Indeed place
$\mathsf B^i(P(\epsilon a,y-z))-\mathsf B^i(Z_\eta(a,y))$
inside the convolution with the gradient. The differences
of slopes have the displayed Hölder bound and (3) has smooth
coefficients on bounded sets. The scaled gradient norm is
finite and uniform by (4). All derivatives here are with
respect to the rescaled coordinates.

For a signed step $h$ with $a+h\in[0,b]$, compare $V^a$
and $V^{a+h}$ from time $\epsilon(a+h)$ to $\epsilon b$.
The first graph can be restarted with its actual data there
by smooth uniqueness and the spare threshold in (5). Apply
[L9-04 (4)](L9-04-result.md) with base radius $1-a-h$
and duration $b-a-h$. The planes may differ. Thus
$$
 \begin{aligned}
 \|Y_\eta(a+h)-Y_\eta(a)\|_2
 &\le C\|Z_\eta(a+h)-V^a(\epsilon(a+h))\|_{L^2(B_1)},\\
 \limsup_{h\to0}\frac{\|Y_\eta(a+h)-Y_\eta(a)\|_2}{|h|}
 &\le C\|f_\eta(a)\|_{L^2(B_1)} .                                 \tag{7}
 \end{aligned}
$$
The derivative of the second trace on the first line follows
from (3) for this one smooth graph, with a remainder allowed
to depend on $a,\eta$. We never differentiate the exterior
extensions or the solution map. The estimate includes one-sided
endpoints and implies continuity of the restricted $Y_\eta$.

Subtract $C\int_0^a\|f_\eta(v)\|_{L^2(B_1)}\,dv+\delta a$
from $\|Y_\eta(a)-Y_\eta(0)\|_2$, with $\delta>0$.
A positive value at $b$ would force a minimum at some
$a<b$, contradicting the strictly negative upper right
derivative there by (7). Hence, letting $\delta\downarrow0$,
$$
 \|Z_\eta(b)-V^0(\epsilon b)\|_{L^2(B_{1-b})}
         \le C\int_0^b\|f_\eta(a)\|_{L^2(B_1)}\,da .               \tag{8}
$$
Apply (8) to both rough graphs and L9-04 (4) to their two
smooth launches at zero. The middle cost is at most
$C\|Z_\eta^1(0)-Z_\eta^0(0)\|_{L^2(B_1)}$. Pass to the limit
by (6) and strong convolution at both faces. The identical
$R^{3/2}$ factors cancel on restoring the original variables.
Integration on the fixed final ball gives the height estimate
in (1). In particular there was just one comparison constant
in the integrated estimate, independent of any subdivision.

## Consequences and limitations

Suppose the initial slopes agree on $B_L$ and both solutions
are defined on the intervening open balls $B_{L-a}$ through
elapsed time $b<L$. Work with $b<L'<L$. The cone with radii
$L'-a$ is compact in that domain, relative to included time
faces. A finite cover by slightly larger cylinders gives
uniform local bounds, clearances and thresholds for (1).
Choose one radius $R$ smaller than $L'-b$ and these thresholds,
also small enough to fit the required enlarged cylinders for
steps of length at most $R/2$ about the cone. At each step
of length $e$ launch (1) on **all** balls of radius $R$
inside the current comparison ball. Their concentric balls of
radius $R-e$ fill the next ball, since the available centers
have radius $L'-a-R$. Thus equality extends at each step.
Let $L'\uparrow L$. Matching heights follow by time integration.
This uses equality on the union, with no summation of local
estimates up to a tangent boundary.

In particular a distributional slope as in L10 in the strict
range coincides with any completed solution in that class
having the same trace. The normalized full space slab returns
to a physical slab by the affine map $C_p^{-1}$. Any fixed
point is covered by taking a sufficiently large base ball.
At equality local uniform boundedness of $Z$ suffices, without
time continuity in that norm. On a global slice a constant
plane localizes smoothly and the perturbation transforms by
uniform finite frequency overlap with translation. This
verifies the hypotheses for the completed flow once its
weighted estimates have been passed to the limit.

For clarity, the global version also follows directly in
the normalized chart without (4)–(5). On any small slice
range subtract the constant time flux and use
$$
 \partial_t\big(\mathcal P^0(q)-\mathcal P^0(0),q_{\rm sp}\big)
             =(-\partial_i\mathcal P^i(q),\partial_x q_{\rm t})
             \in C_t L^2 .
$$
For $q\in C_t H^r$ the inverse difference quotient follows
by averaging the derivative matrix along two nearby states.
Its first diagonal entry averages $a_q H_q^{00}$, uniformly
negative in the coefficient ball. All entries converge in
$L^\infty$ and the lower diagonal block is the identity.
This proves $q\in C_t^1 L^2$ and gives the normalized solved
system by $d\mathcal P_q=a_q H_q$ and curl. Now take
$z_j=\mathsf S_j q$. On a compact interval of small traces
with restart margin, the uncut analogue of (7)–(8), using
L9-04 (3) with one common plane, proves (L10.3) since
$$
 \|\mathsf S_j(\mathsf A^i(q)\partial_i q)
     -\mathsf A^i(z_j)\partial_i z_j\|_{C_t L^2}\to0 .
$$
The first term converges by the approximate identity uniformly
on the compact image in $L^2$. The second uses $C_t L^\infty$
and $C_t H^1$ convergence. Cutoff compatibility follows by
commuting spatial derivatives. For small global data the limit
on the right of (L10.2) exists already by the L9 comparison.
The full local argument avoids any need to keep a general
competitor in a global small ball.

## What remains

At $r=5/3$ a bound on unweighted $H^{5/3}$ alone cannot
supply small $Z$ by uniform localization at a fixed radius.
For example take velocity blocks $2^{(3/2-r)j}g(2^j z)$,
zero height, with $g$ a nonzero real annular Schwartz
profile seen by $P_j$ after scaling. Multiply also by
$(1+j)^{-1/4}$. Then their $H^{5/3}$ norm tends to zero
and $Z$ grows at least like $(1+j)^{1/4}$. At any fixed
dyadic $R$, in (5) the scaled block has the same divergent
weight up to the fixed factor $R^{1/6}$. Indeed the spatial
cutoff discards a rapidly decreasing tail in $L^2$ and the
subtracted constant times the cutoff has rapidly decreasing
projections there. These are compatible smooth traces. They
test the norm implication alone.

The first remaining large-data construction issue is the
summation of high regularity over patches. A test in physical
coordinates, with fixed smooth partition translates $\chi_i$
and perturbations $f^{(i)}$ about distinct planes, is to bound
$$
 \sum_i\sup_{|\tau|\le T}
     \|\chi_i d_X\phi^{(i)}(\tau)\|_{H^{s-1}}^2
      \stackrel{?}{\lesssim}
           C(\text{lower norms, margin},s)
            \|(\partial_\tau\phi,\partial_z\phi)(0)\|_{H^{s-1}}^2
$$
with all scale and low frequency costs included. Uniform
control of each summand alone is insufficient.

## Local versions

Derived with physical slopes. The parent argument uses the
full height state and restarts a completed flow. The calculation
here compares mollified traces of two local solutions before
completion, with different admissible planes allowed at each
step. No parent theorem enters.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L10.md) | (L10.1)–(L10.3) | 626F9E01A53E |
| [Conventions](../notes/notation.md) | Plane chart and blocks | F19C3033D2F3 |
| [Mass](L7-04-result.md) | (1), (8) and weighted envelope | 8BC8E2A85622 |
| [Smooth bounds](L9-04-result.md) | (1)–(5) | D3BEFDE71535 |
| [Chart transfer](L9-01-construction.md) | (C1), (C11), physical traces | 97745D9A1C3D |
| [Smooth comparison](L9-02-comparison.md) | (1)–(3), (8), shrinking balls | 1EE5B2996E5D |
| [Parent comparison](../../tex/limit.tex) | eq:stateball, eq:restart, eq:tangent | C022C89E6455 |
