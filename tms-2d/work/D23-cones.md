# D23f · Restriction to a shrinking ball

23 December 2026 · [Physical stability](D23-stability.md) · [Chart comparison](D21-chart.md) · [Endpoints](D23-endpoints.md)

## 1. Statement and extensions of the data

Fix a center and any initial radius $r_0>0$. Put
$B_t=B(x_*,r_0-|t|)$ for $t\in I_R$, $|t|<r_0$.
In D23a (1) one may take the infimum norm of the input
over global extensions from $B_0$, the corresponding
restriction norm of each output trace on $B_t$, and
the spatial mixed norms on $B_t$ at each time. Use only
times $|t|<r_0$. There is **no radius factor** in the
constant. In particular the negative velocity norm is
an infimum over extensions of distributions.

More precisely, pass to the unit variables, translating
the center to zero. Let $\rho=r_0/R$, $B=B(0,\rho)$ and
$\mathcal C=\{(\tau,y):|\tau|\le1,\ |y|+|\tau|<\rho\}$.
For each case of D23b (1) or D23e (1), with its hypotheses,
$$
 \inf_{G=\Delta U\ {\rm on}\ \mathcal C}
       \|(V_{j,b}(G))_j\|_{\ell^p}
 \lesssim
 \inf_{E=\Delta(f,v)\ {\rm on}\ B}
       \|(A_{j,b}(E))_j\|_{\ell^p}. \tag{1}
$$
Use a single spacetime extension with its actual differential
on the left. It need not solve the equation outside the cone.
D23b and D23c then give the asserted physical results.

For the proof one can use data extensions
$E=D_*+F$ with $D_*=\Delta(f,v)$ and $F$ in every
$\mathcal H^m$. Indeed subtract $D_*$ from an arbitrary
extension, dilate the difference by $1+\nu$ about zero,
convolve with a smooth unit mass bump of radius below
$\nu\rho/2$ and add $D_*$ back. This preserves agreement.
For $0<\nu<1$ the combined dilation and convolution act
boundedly on the input norm by finite frequency overlap
and the kernel bound. Applied to $D_*$ they converge
strongly by its top regularity. Thus the new cost is at
most $C$ times the original cost plus $o(1)$, sufficient
even for $p=\infty$. No smooth density of all Besov data
has been used.

## 2. Close planes and changing affine constants

Use the cells of D23a meeting $B$, meaning
$B(i,2)\cap B\ne\varnothing$. In a close cell write
$Y_i,X_i$ as in D23a §3, in that order, over $p_i$.
For $0\le j\le m$ use perturbation data and constants
$$
 Z_j=Y_i+\tfrac jm(X_i-Y_i),\qquad
 H_j=\widetilde h_i+\tfrac jm\Delta h_i .
$$
Write $E_i(z)=\chi(z)E(i+z)$. Take $m$ large enough
that every $Z_j+E_i/m$ with $j<m$ remains admissible.
There are finitely many cells, and the unperturbed
segments lie strictly inside the threshold. Put
$$
 G_i[\tau]=\sum_{j<m}
     \big(\mathcal P_\tau^{p_i}(Z_j+E_i/m)
                      -\mathcal P_\tau^{p_i} Z_j\big) ,
 \tag{2}
$$
where the sum starts at zero. Each term is an ordinary
trace pair. Its two heights use the same constant $H_j$,
which cancels.

On $B(i,4)\cap B$ the **full** data at $Z_j+E_i/m$
with constant $H_j$ equal those at $Z_{j+1}$ with
constant $H_{j+1}$. The term $\Delta h_i/m$ is already
included in $E_i/m$ there. For $y\in B(i,2)$ on the
cone the entire closed initial disk of radius $|\tau|$
about $y$ is inside the intersection with positive
clearance. D21b §3 therefore gives agreement at
$(\tau,y)$ in both time directions. Telescoping the
full solutions proves $G_i(\tau,y-i)=\Delta U(\tau,y)$
on this portion of the cone.

D19d (5) and the chart bounds of D23b give (4) of
D23b with the input blocks now taken on $\eta E(i+\cdot)$.
The factor $1/m$ cancels on summing. This step handles
even a large difference of the constants on a very small
ball. Cutting off that difference before subdivision
could violate the perturbation threshold.

## 3. Common matrices and distant planes on large balls

For D23e the estimate of (2) needs the same matrix
for all subdivisions. The unperturbed $Z_j$ already
satisfy D23d (1). For the added $E_i$ in normalized
variables, the supremum of the $\mathcal H^{7/3}$
block sizes over the finitely many cells has finite
weighted $\ell^2$ norm for the weight in use. Indeed
$F$ is smooth Sobolev. The high blocks of $D_*$
have the required weight by annular inversion from
$W-\widetilde W$, using (2) of D23e only for the
logarithmic case. The ball costs a finite amount.
Multiplication and chart conversion preserve finiteness
by D23b §§2–3. Increase $m$ so the added sequence
divided by $m$ has arbitrarily small weighted norm.
Then D23d–e apply uniformly, also on the short segments
between $Z_j$ and $Z_j+E_i/m$. The bound is independent
of the cardinality of the finite set.

Suppose $\rho\ge1/4$ and the planes are distant.
In $B(i,3)\cap B$ choose a ball of radius $1/16$.
For example project $i$ onto the closed disk concentric
with $B$ of radius $\rho-1/8$. Use a fixed translated
even smooth unit mass test there. Denote the resulting
averages of $\Delta f$ and $\Delta W$ by $a_i$ and $b_i$.
We have
$$
 |\Delta p_i|+\epsilon\lesssim |b_i|,\qquad
 |\Delta h_i|\lesssim |a_i|+|b_i| .
$$
Indeed the slope error is at most $2\epsilon$.
On $B(i,3)$ the height difference after removing its
affine part is $O(\epsilon)$ by integrating the gradient
and using the original mean. The new test center is
at bounded distance from $i$. This proves the second
bound. These tests are on $E$ and have uniform smooth
norms after translation. Thus they satisfy D23b (3).
Use the original distant-plane extension of D23a §4
and D23b (5) with $|a_i|+|b_i|$. The same synthesis
proves (1) for these radii.

## 4. A small ball with distant planes

For $\rho<1/4$ use just the cell centered at zero.
Section 2 handles close planes. Otherwise let
$D=\|(A_{j,b}(E))_j\|_{\ell^p}$. A unit mass bump at
radius $\rho/2$ gives
$$
       \delta\lesssim|\Delta p_0|\lesssim \rho^{b-2}D,
       \qquad |\Delta f(0)|\lesssim \rho^{b-1}D . \tag{3}
$$
For the height average each dyadic cost is at most
$C_N\mu_j^{1-b}(1+\rho\mu_j)^{-N}D$, by the $L^2$
norm of the projected test. The slope average has one
extra $\mu_j$. Sum geometrically and use oscillation
as in §3. The height average differs from the center
by $O(\rho(|\Delta p_0|+\epsilon))$.

Multiply the actual $\Delta U$ by smooth space and time
cutoffs at scale $\rho$, one on the cone, supported where
$|y|,|\tau|<2\rho$. Call this extension $G$. Put
$L=\rho^{b-1}D$. On this support (3) and the uniform
slope bounds give $|\Delta U|\lesssim L$ and
$|d\Delta U|\lesssim L/\rho$ with constants allowing
$\delta^{-1}$. The local $L^2_y$ norms of the spatial
derivatives of the two slopes are bounded by $C\epsilon$
from D22b (1) and D21b (3). Thus for $G_0=G$, $G_1=dG$
and $a=0,1$,
$$
 \sup_\tau\|P_jG_a\|_2\lesssim
 \min\big(\mu_j\rho^{2-a}L,\ \mu_j^{a-2}L/\rho\big) .
$$
Use the $L^1$ input bound for the first term and
$2-a$ spatial derivatives for the second on annuli,
including the derivatives of both cutoffs. At the ball
only the first is needed.

## 5. The fourth norm on a small ball

Relative to the trace bound on the same block, Bernstein
and the time support cost at most
$$
 C\,\frac{\mu_j^{1/6}\min(h,\rho)^{1/4}}{M_j(h)}
          \lesssim \max(1,(\mu_j\rho)^{1/4}) .
$$
For $\mu_j h\le1$ use $M_j(h)=\mu_j^{1/6}h^{1/4}$.
Otherwise $M_j(h)\ge\mu_j^{-1/12}$. Together with §4
this gives, for both $a=0,1$,
$$
 Z_{j,b-a}(G_a)\lesssim D
 \begin{cases}
       (\mu_j\rho)^{1+b-a},&\mu_j\rho\le1,\\
       (\mu_j\rho)^{b-2+1/4},&\mu_j\rho>1 .
 \end{cases} \tag{4}
$$
Both tails sum even in $\ell^1$, since $0<b<1$.
In particular the lowest velocity exponent is $b$
and all constants are independent of $\rho$. This
proves (1) for the remaining case.

For $b=1/2$ even a constant height difference on
the initial ball tests the mixed powers. In the unit
variables its restriction norm for amplitude $a$ and
$\rho<1/4$ is comparable to $|a|\rho^{1/2}$.
The upper bound follows from a bump extension and
the lower from the height average test of §4.
The solutions agree with their respective constants
on the cone for constant initial heights and zero
velocities there. Use smooth cutoff data with amplitude
small enough for D23a. On a time interval of length
$\rho/2$ starting at zero the mixed norm is comparable
to $|a|\rho^{1/p+2/q}$ with the time and space exponents
of D23a. This gives exactly $\rho^\kappa$ in the ratio.

The subdivision used only segments in fixed admissible
charts. The distant comparison needed no such segment.
Both arguments allow completely unrelated data outside
the initial ball subject to the original global bounds.
