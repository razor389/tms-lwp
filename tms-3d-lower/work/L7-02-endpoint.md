# L7-02 · Adaptive intervals and the positive sum at $8/3$

24 December 2026 · [L7.C](L7.md) · [M0.B](M0.md) · [Conventions](../notes/notation.md)

On one smooth exact graph, a dyadic partition chosen from the
actual slope gives (4) below. In particular, write $d_J=|J|$,
$X=\mathcal I(J)\le1$, $H=H_{2/3}(J)$ and
$a_l^0=\mu_l^{5/3}\|P_lq(t_0)\|_2$. Then
$$
 X\lesssim H^2+d_J\sum_{j\ge1}(1+j)^3 c_j(J)^6
 \lesssim \|a^0\|_2^2+d_J\sum_{l\ge0}(1+l)^3(a_l^0)^6 .       \tag{1}
$$
Here $\|\cdot\|_2$ on a sequence denotes $\ell^2$. There is no
unweighted conclusion at $8/3$ from these numerical inequalities
alone. The sparse example (6) passes the local test on **every**
admissible interval at **every** scale. It has fixed small mass,
$H\to0$ and even $\|(\sqrt{1+l}\,\mu_l^{2/3}b_l)\|_{\ell^{6,r}}\to0$
for each $r>6$. It tests an implication between inequalities.
For general exact graphs (L7.4) and the unweighted (L7.3) remain open.

## Inputs and mixed Hölder

Use the original slices in the chart $y=C_pX_{\rm phys}$ renamed
$(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$.
Assume the smooth exact solution $q=dF\in C(J,H^\infty)$,
$0<d_J\le1$, $E=\sup_J\|q\|_{H^{5/3}}\le\varepsilon$ as in
[L6-04 (2)](L6-04-result.md). Use $dt,dx$ and positive component
norms, either time face $t_0$, and $\gamma=2/3$, $\sigma=1/2$.
Take $\lambda=\mu_j=2^j$, $M=2^k$ and
$$
 \begin{aligned}
 x_l(t)&=\sqrt{\mu_l}\|P_lq(t)\|_\infty,\quad
 X_l=\int_J x_l^2,\quad X=\sum_l X_l,\qquad
 A_k(t)=\Lambda_k^2/M,\quad \mathcal J_k(I)=\int_I A_k,\\
 b_l(I)&=\mu_l\sup_I\|P_lq\|_2+
             \sum_{\alpha=0}^3\sup_I\|\partial_\alpha P_lq\|_2,\quad
 a_l(I)=\mu_l^{2/3}b_l(I),\\
 c_j(I)&=\lambda^{2/3} D_j(I)
 =\sum_l 2^{-(j-l)_+/3-2(l-j)_+/3}a_l(I).
 \end{aligned}
$$
The kernel is obtained by multiplying $\min(1,\mu_l/\lambda)$
by $(\lambda/\mu_l)^{2/3}$. It is summable in each direction,
including $l=0$. Hence $\|c(J)\|_2\lesssim H=\|a(J)\|_2$.
For the ball $X_0\lesssim d_J b_0(J)^2$ directly by Bernstein.
Constants below are uniform in both directions of time, cutoffs
of the sequences, interval lengths, higher norms and admissible
planes. They may depend on the plane bounds, fixed profiles,
$C_0\ge2$, L6 thresholds and fixed norm exponents.

For $j\ge1$ take one closed interval $I\subseteq J$ of length
$d>0$, admissible at some $0\le k\le j$. This means
$M(1+Md)\le C_0\lambda$ and
$\max\{(Md\mathcal J_k(I))^{1/2},(\lambda/M)\mathcal J_k(I),
\mathcal I(I)\}\le\eta_0$ with the L6 threshold.
The mixed estimate of L6-04 (2) on $\lambda q_j$ with
$2<p_t<\infty$, $1/p_t+1/p_x=1/2$, gives by spatial Bernstein
and time Hölder
$$
 \int_I x_j^2\lesssim_{p_t}
 \lambda^{-1/3}(\lambda d)^{1-2/p_t}
       \min(1,(\lambda d)^{2/p_t})c_j(I)^2 .
$$
Indeed the unsquared cost is
$\lambda^{-1/2+3/p_x+2/p_t-2/3}d^{1/2-1/p_t}$
before the minimum. At $(3,6)$ and $d=\lambda^{-1/3}$ the
extra squared power is $\lambda^{2/9}$. Use L6-04 (19) instead,
$$
 \int_I x_j^2\lesssim
       \lambda^{-1/3}\log(1+\lambda d)c_j(I)^2 .               \tag{2}
$$
The right side is linear in $d$ up to constants when $\lambda d\le1$.
Both bounds use the spatial **output** $P_j$ and include both
comparison signs. For each new admissible interval choose the
common interior anchor satisfying
$d\Lambda_k(t_*)^2\le 2M\mathcal J_k(I)$ by continuity, including
the zero case. Keep the same phases on all restrictions within
that invocation of L6. Nothing here sums amplitudes across anchors.

## Fixed scale and adaptive count

Directly
$$
 \sqrt{A_k}=\sum_l2^{-|k-l|/2}x_l,\qquad
 \sum_{k\ge0}\mathcal J_k(I)\le C_A\mathcal I(I),\qquad
 D^2=M d\mathcal J_k(I)=
        \frac{M^2d}{\lambda}\frac{\lambda}{M}\mathcal J_k(I).
$$
Use discrete Young at each time and integrate. Here $D$ is
the optical cost, distinct from $D_j$. Fix
$0<\tau\le\min(1,\eta_0,\eta_0^2)$ below the L6 thresholds.
At any $0\le k\le j$, cut from either face in increments $\tau$
of $M^2\,dt/\lambda+(\lambda/M)A_k\,dt+B^2dt$, allowing a shorter
last interval. Every piece obeys all three smallness bounds,
$M(1+Md)\le2\lambda$, and
$$
 N_{j,k}\le 1+\tau^{-1}\big(
   M^2d_J/\lambda+(\lambda/M)\mathcal J_k(J)+X\big).
$$
Since (2) sums over disjoint interiors,
$X_j\lesssim\lambda^{-1/3}N_{j,k}
\log(1+\lambda d_J/N_{j,k})c_j(J)^2$ by concavity.
This also holds for any other admissible partition with its own count.

The following **adaptive** construction retains $D_j(I)$ and
permits a joint sum in time and frequency. First cut $J$ once for
all frequencies into $n_0\le 1+X/\tau'$ closed roots with disjoint
interiors, each of full mass $\le\tau'$, where
$0<\tau'\le\min(\eta_0,\tau/C_A)$. Bisect within these roots
separately at each $j\ge1$. At a candidate cell $I$ of length $d$
set
$$
 k=\min\!\left(j,\left\lfloor
       \frac{j+\log_2(1/d)}2\right\rfloor\right),\qquad
 \text{stop if }\quad (\lambda/M)\mathcal J_k(I)\le\tau .
$$
Here $k\ge0$, $M^2d/\lambda\le1$ and the product identity above
gives $D\le\sqrt\tau$ on stopping. For $d\le1/\lambda$ we have
$k=j$ and $\mathcal J_j(I)\le C_A\tau'$, so the process terminates.
In particular the upper clipping introduces no failed cells.
The final cells $\mathcal P_j$ all satisfy L6. Each split cell
has $k<j$, $M^2d\le\lambda<4M^2d$ and
$$
 w(j,I)=(\lambda d)^{-1/2}
    \simeq 2^{k-j}\simeq(2^k d)^{-1}
    \lesssim \tau^{-1}\mathcal J_k(I).
$$
Fix $k$. At a fixed cell there are at most two $j$ with this
unclipped $k$. In a root, the split cells using $k$ at any $j$
are a subfamily of one binary tree. Take its inclusion-minimal
cells. They have disjoint interiors. This family is finite since
$\lambda<4M^2d\le4M^2$ and split cells have $d>1/\lambda$.
Every split cell contains a minimal one. On ancestors of a given
minimal cell the length doubles at each generation, so summing
$(2^k d)^{-1}$ costs at most twice its value on that minimal cell.
Counting an ancestor several times only increases the bound.
The displayed charge on minimal cells now gives
$$
 \sum_{j\ge1}\ \sum_{I\ {\rm split\ at}\ j} w(j,I)
      \lesssim_\tau\sum_k\mathcal J_k(J)\lesssim_\tau X .       \tag{3}
$$
This is why the common roots and dyadic cells matter.

For almost every $t$, let $I_j(t)$ be its final cell and set
$R_j(t)=\lambda^{-1/3}/|I_j(t)|$ if this cell is a proper descendant
of a root, zero on an unsplit root. A proper leaf contributes
$(\lambda |I_j(t)|)^{-1/2}$ to $\int_J R_j^{3/2}$, bounded by
$\sqrt2$ times the weight of its parent. Each parent has at most
two such children. Thus, writing $N_j=\#\mathcal P_j$,
$$
 \int_J\sum_{j\ge1}R_j^{3/2}\lesssim X,\qquad
 \sum_{j\ge1}\big(\lambda^{-1/3}(N_j-n_0)\big)^{3/2}
          \lesssim \sqrt{d_J}\, X .
$$
Indeed $\lambda^{-1/3}(N_j-n_0)\le\int_J R_j$ and time Hölder
proves the second inequality. Also $N_j\lesssim1+\lambda^{1/3}$
under the bootstrap. The gain here is an absolute sum of the
$3/2$ powers across $j$. It need not give $N_j\lesssim
1+\lambda^{1/3}/(1+j)$ for each frequency by arithmetic alone.

## Applying the count on the same graph

The unsplit roots in (2) cost at most
$C n_0\sum_{j\ge1}\lambda^{-1/3}(1+j)c_j(J)^2\lesssim H^2$.
The other leaves contribute at most
$$
 C\int_J\sum_{j\ge1}R_j(t)
      \log(1+\lambda |I_j(t)|)c_j(I_j(t))^2\,dt .
$$
Apply Hölder on $dt$ times counting measure with exponents
$3/2,3$, then Young to absorb $X/2$. Including the ball gives
$$
 X\lesssim H^2+\int_J\sum_{j\ge1}
   \log^3(1+\lambda |I_j(t)|)c_j(I_j(t))^6\,dt .                \tag{4}
$$
This proves the first inequality of (1). The preceding count
also gives a useful individual test. Write
$r_j=\lambda^{-1/3}(N_j-n_0)$. Then
$$
 X_j\lesssim [1+(1+j)r_j]c_j(J)^2 .                           \tag{5}
$$
In particular a uniform bound on $(1+j)r_j$ suffices for
(L7.4). A direct sufficient condition with the fixed-scale cuts
is $\sup_{j\ge1}(1+j)2^{h_j}\mathcal J_{k_j}(J)<\infty$,
where $h_j=\tfrac12\log_2(1+j)$ and
$k_j=\max(0,\lfloor 2j/3-h_j\rfloor)$. Indeed after division
by $\lambda^{1/3}$ the length term is $O((1+j)^{-1})$,
and the mass term is $O(2^{h_j}\mathcal J_{k_j})$.

For the trace in (1) apply [L2-04 (10)](L2-04-result.md)
with $\omega_l=2^{-\nu|l-i|}$, $0<\nu<1/3$ fixed. Its gaps are
$1/3-\nu,2/3-\nu$, and $X\le1$ bounds the exponential. This yields
$a_i(J)\lesssim_\nu \sum_l2^{-\nu|l-i|}a_l^0$ from either face.
Both this kernel and the kernel for $c$ stay summable after
multiplication by $\sqrt{1+|i-l|}$, which bounds the ratio of
the square-root weights. Apply Young on $\ell^2$ and weighted
$\ell^6$. The smallness of $E$ is required at the original order.
In particular, given the bootstrap $X\le\eta\le1$ and
$E\le\varepsilon$, taking $\|a^0\|_2^2+d_J\sum_l(1+l)^3(a_l^0)^6$
sufficiently small gives $X\le\eta/2$ by (1) and $E\le\varepsilon/2$
by L2 and Littlewood–Paley equivalence. This is a stronger data
hypothesis than the unweighted one. It is only a smooth graph
estimate.

## A sparse test of all admissible intervals

Now take the numerical problem in [L7.C](L7.md) on $[0,1]$.
Use time-independent $x_l,b_l\ge0$ on all restrictions and the
same formulas for $a_l,c_j,A_k$. Fix
$0<\delta<\min(1,\eta_0,\eta)$, and let $n_*\to\infty$.
For $1\le i\le n_*$ put
$$
 \begin{aligned}
 h_*&=\sum_{i=1}^{n_*}1/i,\qquad Y_i=\delta/(i h_*),\qquad j_1=2,\\
 j_{i+1}&=\left\lceil 3j_i/2+\tfrac12\log_2(1/Y_i)\right\rceil
            \quad(i<n_*),\\
 x_{j_i}^2&=Y_i,\qquad a_{j_i}^2=Y_i^{1/3}/(1+j_i) .
 \end{aligned}                                                 \tag{6}
$$
Set all other entries to zero. Thus $x_0=b_0=0$, $\sum x_l^2=\delta$
and $H^2=\sum a_l^2\lesssim(\delta/h_*)^{1/3}\to0$ since
$j_{i+1}\ge3j_i/2$. The weights $\sqrt{1+j_i}\,a_{j_i}=Y_i^{1/6}$
are already decreasing, so the sixth-power sum is exactly $\delta$.
For $6<r<\infty$ the $\ell^{6,r}$ norm to power $r$, using the
decreasing rearrangement, is
$$
 \sum_{i=1}^{n_*}i^{r/6-1}Y_i^{r/6}
       =\delta^{r/6}h_*^{1-r/6}\longrightarrow0 .
$$
The weak norm is $(\delta/h_*)^{1/6}$. Also
$\|((1+l)^s a_l)\|_2\to0$ for every fixed $s<1/2$ by the
geometric lower bound on $j_i$.

Take the output $\lambda=\mu_{j_{i+1}}$, with previous input
$\mu=\mu_{j_i}$. Then $\lambda^{2/3}\simeq \mu Y_i^{-1/3}$.
On any admissible interval of length $d$, if $M\le\mu$ then
$A_k\ge(M/\mu)Y_i$ and hence
$(\lambda/M)\mathcal J_k(I)\ge d(\lambda/\mu)Y_i$.
If $M>\mu$, use $M^2d\le C_0\lambda$. Both give
$$
 d\le d_*:=C\lambda^{-1/3}Y_i^{-2/3}
$$
with $C\ge1$ fixed. The function $d/\log(1+\lambda d)$
is increasing, by $\log(1+z)>z/(1+z)$ for $z>0$.
Even if $d_*>1$, $\log(1+\lambda d_*)\gtrsim 1+j_{i+1}$,
so for $j=j_{i+1}$,
$$
 \frac{d x_j^2}{\log(1+\lambda d)}
 \lesssim\lambda^{-1/3}
    \frac{Y_{i+1}Y_i^{-2/3}}{1+j}
 \le\lambda^{-1/3}a_j^2\le\lambda^{-1/3} c_j^2 .                \tag{7}
$$
For the first index use $d\le1$, $\lambda=4$ and $Y_1\le Y_1^{1/3}$.
Every other output is zero. The implicit constant is independent
of the truncation and $\delta$. The same bound holds on smaller
measurable subsets by the same monotonicity. Thus changing the
cutoffs, time partition, or retaining the local input in (2)
cannot imply the unweighted estimate for these numbers.
The stronger per-index conclusion fails too, since it would sum
using $\|c\|_2\lesssim H$. No wave or graph is assigned to (6).

For a check of the count, at $M=\mu$ the kernel formula gives
$A_{j_i}\lesssim Y_i$. Indeed $Y_r/Y_i=i/r\le1+|r-i|$ for
$r\le i$ and is at most one for $r\ge i$, while
$|j_i-j_r|\ge|i-r|$. Thus the minimal number of admissible
intervals for this output is comparable to
$1+\lambda^{1/3}Y_i^{2/3}$, by the fixed-scale upper bound and
$d\le d_*$. In particular the $3/2$ exponent in the joint count
matches the mass on this family.

Even the scalar consequence of L6-04 (2) for finite observation
measures holds in this model. For a nonzero finite positive measure
on $I$ let $z$ be its total mass divided by the largest mass
(supremum) in a closed window of length $1/\lambda$.
Covering gives $1\le z\le1+\lambda d$. The required inequality
for the constant $x_j$ is
$x_j^2\lesssim\lambda^{2/3}z^{-1}\log(1+z)c_j^2$.
It follows from (7) since $\log(1+z)/z$ decreases and
$\log(2+y)/(1+y)\gtrsim\log(1+y)/y$ for $y>0$.
The ordinary mixed Hölder bound at the start is weaker for each
fixed $p_t>2$ since $\log(1+y)\lesssim_{p_t}y^{1-2/p_t}$ on
$y\ge1$. This checks scalar consequences only.

## Independent product grids

The following tests compare counts in [M0.A and C](M0.md).
For spatial **inputs** at $\lambda\ge\mu=2^l$ divide flat Hessian
energies by $\lambda^{2/3},\mu^{2/3}$ respectively, so both weighted
energies are at most one. A plane has $\mathbf g=m$, $n=b=1$ in
our chart. The product contracts both Hessian slots with $m^{-1}$,
with norm $L^1_JL^3_x$. First use mixed Hölder. On a common free
evolution, $(4,4)$ high and $(12/5,12)$ low in
[M0-04 (2)](M0-04-flat.md) give
$d_J^{1/3}(\mu/\lambda)^{1/6}$ after weighting, summable by
discrete Young in both inputs. On independent grids with counts
$N_\lambda,N_\mu$ the same test costs an additional
$N_\lambda^{1/4}N_\mu^{5/12}$ by adding fourth and $12/5$ powers
on disjoint interiors. On the diagonal $(3,6)$ twice costs
$d_J^{1/3}N_\lambda^{2/3}$, up to fixed constants. For $d_J=1$,
$N_\lambda\simeq\lambda^{1/3}$ this is $\lambda^{2/9}$.
For separated frequencies $(6,3)$ high and $(2,\infty)$ low give
$$
 C d_J^{1/3}(\mu/\lambda)^{1/3}N_\lambda^{1/6}
 \big[N_\mu\log(1+\mu d_J/N_\mu)\big]^{1/2} .                  \tag{8}
$$
Here the log follows from concavity as for (2). At the input ball
use fixed-scale Bernstein on the low field for all times, giving
$Cd_J^{5/6}\lambda^{-1/3}N_\lambda^{1/6}$, summable for the
counts above. With the interval counts retained, the elementary
mixed upper bounds apply to $P_j\Theta,P_l\Theta$ by L6 with
factors $c_j(J)c_l(J)$ under the indicated graph budgets.
A bounded metric contraction costs a uniform constant before any
output projection. The single free evolution estimate uses flat
propagation on all of $J$.

### Angular and flux calculation

With velocity $v\in\mathbb S^2$, sign $\epsilon=\pm1$ and
$\xi=\epsilon\rho v$, set $u_v=x\cdot v-t$,
$L_v=\partial_t+v\cdot\partial_x$. For the low flat Hessian use
$$
 -(2\pi)^{-3/2}\int
 e^{\mathrm i\epsilon\rho u_v}\,du_v\otimes du_v\,
 f(\xi)\rho^2\,d\rho\,dv,\qquad
 f(\xi)=\rho^2\widehat F_\epsilon(0,\xi).
$$
The positive energy norm is $2\|f\|_{L^2_\xi}$ by Plancherel.
The second sign gives the orthogonal tensor column at fixed
spatial frequency. For a scalar wave with amplitude $f$ in
this normalization, one cap of aperture $\alpha$ costs at most
$C\mu^{3/2}\alpha\sqrt d\|f\|_2$ in $L^2_I L^\infty_x$ by
frequency volume. Along $x=tv_0$ with time origin at the first
face, a normalized constant profile at center velocity $v_0$
attains this order for $\mu d\alpha^2$ small by phase coherence.
An absolute sum over $O(\alpha^{-2})$ caps loses $\alpha^{-1}$
relative to the square sum of the inputs. No characteristic
flux enters that scalar calculation.

For the signed Hessian product, the radial
profile has $L^2(du_v\,dv)$ norm at most
$C\mu\|f\|_2$ since its square integrates $2\pi\rho^4|f|^2$.
Cauchy–Schwarz in $v$ costs $\alpha$ from the area.
The flux needed for the partner high Hessian $B_*$ is
$B_*(L_v,L_v)$ in $L^2(dt\,d^2y)$ on $x=(t+r)v+y$, $y\perp v$,
uniformly in $r$. For the other sign $\epsilon'$ (arbitrary) and
$\eta=\epsilon'|\eta|w$, the sheet frequency map
$\eta\mapsto(\eta\cdot v-\epsilon'|\eta|,\eta_\perp)$ has
Jacobian $1-v\cdot w$ and is injective off $\eta_\perp=0$.
The squared contraction supplies $(1-v\cdot w)^4$ before
division by the Jacobian, hence a cube after division. This
gives a flux bound $C\theta^3\|f'\|_2$ at separation $O(\theta)$
for the high profile $f'$. Combining with the radial estimate
by coarea gives $C\mu\alpha\theta^3\|f\|_2\|f'\|_2$ in spacetime
$L^2$. Representing the high factor instead requires the low
Hessian on $(L_w,L_w)$ along $u_w=r$ and replaces $\mu$ by
$\lambda$ in that bound.

For the angular sum, bisect pairs of ambient cubes meeting the
sphere until the distance between cubes is at least four times
their side. Start with a common cube containing the sphere.
Off the diagonal, the first such side is comparable to the
velocity distance $\theta$ and each cube has boundedly many
partners at this side. Input disjointness and Cauchy–Schwarz
give $C\mu\theta^4\|f\|_2\|f'\|_2$ at that scale.
For the mixed bounds expand $|v-w|^4/4$ about a common center
on each pair. Dividing each displacement by $\theta$ leaves
bounded input multipliers times $\theta^4$. Thus the angular
sum converges without output orthogonality and has no gain
for fixed transverse caps. Parallel velocities give zero.
For **output** $P_k$ at $M\ll\lambda$ one needs comparable
inputs. Its $L^1_x\to L^3_x$ cost is $O(M^2)$ by scaling,
so the product costs at most $C d_J M^2\lambda^{-4/3}$ after
weighting, even through independent cuts. Opposite signs force
$|v-w|\lesssim M/\lambda$, giving the extra $(M/\lambda)^4$
by the same sum. This includes the unit output ball.

On a genuine optical sheet the corresponding principal tensor
$du\otimes du$ selects $b^{-2}\Theta(L,L)$ of the partner since
$L'=\mathbf g^{-1}du=b^{-1}L$, $L=T+N$. In
$dV_{\mathbf g}=n\,dt\,d\mu_g=nb\,dt\,d\mu_\gamma\,du$ its
squared slot uses $nb^{-3}\,dt\,d\mu_\gamma$. Reversal requires
the other field on the other phase's sheets. Neither such an
angular flux bound nor a replacement for $\widetilde u$ is
assumed here. The corrected gradient need not be tangent.

### Lower tests and the comparison of counts

Take $J=[0,1]$ and uniform grids of lengths $d_\lambda,d_\mu$
dividing one. First, on the diagonal the transverse example of
[M0-06 (1)–(2)](M0-06-result.md) at duration $R_*=\lambda d_\lambda$
in unit-frequency variables gives a lower bound
$c\lambda\sqrt{\log R_*}$ before weighting for $R_*\gg1$.
Indeed its two unit-frequency profiles give
$c\sqrt{\log R_*}$ on that duration and scaling each height
by $\lambda^{-1/2}F(\lambda t,\lambda x)$ preserves Hessian
energy and multiplies the norm by $\lambda$. Repeating the
pair independently costs at least
$c\lambda^{-1/3}d_\lambda^{-1}\sqrt{\log R_*}$ on weighted
inputs. At $d_\lambda=\lambda^{-1/3}$ this is $c\sqrt{\log\lambda}$.

For $1\le\mu d_\mu$, $\mu\ll\lambda$ and
$\mu\sqrt{d_\lambda/\lambda}\le1$, use the transverse test of
[M0-05 (R5)–(R7)](M0-05-audit.md). Here is the calculation
with both lengths. Center the high cap at $e$ with aperture
$c(\lambda d_\lambda)^{-1/2}$ for $\lambda d_\lambda\ge1$
and radial width $c\lambda$ near $\lambda$. The volume is
comparable to $\lambda^2/d_\lambda$. On each high interval
restart at the point on $x=te$. A normalized nonnegative profile
constant on this cap has integral comparable to
$\lambda/\sqrt{d_\lambda}$. Its phase stays small on a box
about that line of longitudinal radius $c/\lambda$ and transverse
radius $c\sqrt{d_\lambda/\lambda}$ by expansion about $e$.
In each low interval place $\simeq\mu d_\mu$ translates of one
normalized smooth nonnegative profile near a perpendicular
velocity, with fixed small relative radial and angular widths.
Center the pulses on that same line at spacing $h/\mu$ with
fixed large $h$, using one pulse for bounded $\mu d_\mu$.
Normalize their sum by the square root of the number of pulses.
For $|t-t_i|\le c/\mu$ around a center the $i$th pulse has
small phase on the box by the condition on $\mu$. Other pulses
cost a relative $O((h|i-i'|)^{-2})$ by two integrations in
the rescaled low radius, since the velocity is transverse.
The same estimate on Gram entries bounds the energy.
Thus the low amplitude there is comparable to
$\mu^{3/2}/\sqrt{\mu d_\mu}=\mu/\sqrt{d_\mu}$.
The signed tensor product retains this lower bound times the
high amplitude, since the symbol is positive and bounded below
on the caps and the real parts of the main oscillations stay
positive. This also works with $P_j$ on the product by narrowing
the fractional radial widths near the multiplier value one.
The rescaled low derivatives of that multiplier are bounded.

The windows occupy a fixed proportion of the unit interval.
They may cross high cuts since the box center is unchanged.
Taking the cube root of its volume and restoring the weights gives
$$
 (\lambda\mu)^{-2/3}
 \frac{\lambda}{\sqrt{d_\lambda}}\frac{\mu}{\sqrt{d_\mu}}
 \left(\frac{d_\lambda}{\lambda^2}\right)^{1/3}
 =(\mu/\lambda)^{1/3}d_\lambda^{-1/6}d_\mu^{-1/2}.              \tag{9}
$$
This lower order agrees with (8) up to the logarithm for these
grids. Both sign choices on either input work with the velocity
parametrization above. Expanding complex products into four real
products retains a lower bound up to a fixed factor. At
$\lambda=2^{9m}$, $\mu=2^{6m}$, $d_\lambda=\lambda^{-1/3}$
we obtain $\lambda^{1/9}$ with $d_\mu=d_\lambda$ or
$\lambda^{1/18}$ with $d_\mu=\mu^{-1/3}$. For a single high
interval with both profiles started there, multiplying the first
cost by $d_\lambda$ gives $\lambda^{-2/9}$. For shorter counts
the factors $d_\lambda^{-1/6},d_\mu^{-1/2}$ in (9) change,
and the coherence condition on $\mu$ must be checked again.

Even the two old orders of counts can occur together in the
**numerical** problem with small $H$. For a separate test in
(6) replace $Y_i$ by $\delta\,2^{i-n_*}$, take $j_1=n_*$ and
$j_{i+1}=\lceil3j_i/2\rceil$, rounding $j_{n_*-2}$ up further
to a multiple of four. Use $a_{j_i}^2=(1+j_i)^{-1}$.
Then $\sum x_l^2<2\delta$, $H^2\lesssim1/n_*$, and the last
three indices are $4m,6m,9m$. For consecutive indices,
$\lambda^{2/3}\simeq\mu$ and the two cases before (7) now give
$d\lesssim\lambda^{-1/3}/Y_i$. Since $Y_{i+1}=2Y_i$,
the monotonicity argument gives
$d x_j^2/\log(1+\lambda d)\lesssim\lambda^{-1/3}a_j^2$.
At $j_1$ use $Y_1\lesssim 2^{-j_1/3}$ and $d\le1$.
Fix $\delta>0$ sufficiently small. At the last two outputs the
preceding masses are $\delta/2,\delta/4$, hence the respective
counts are at least $c_\delta\lambda^{1/3},c_\delta\mu^{1/3}$.
The old equal lengths for each grid are admissible at their
corresponding preceding scales since $\sum_k A_k\le2 C_A\delta$.
This verifies compatibility of the **counts** with the arithmetic.
The free waves in (9) are separate test inputs. Neither their
traces across cuts nor their slope masses are prescribed by
this numerical example.

## Boundary and sources

On the exact examples of [M0-01 (B2)](M0-01-slope.md),
$X/H^2\simeq\lambda^{-1/3}(1+j)\to0$. In particular neither
that loss on one interval nor repeating independent profiles
disproves the same-evolution test [M0-02 (R10)](M0-02-audit.md).
For the adaptive partition the first unsupported step is
$$
 \sum_{I\in\mathcal P_j}\int_I x_j^2\,dt
       \stackrel{?}{\lesssim} c_j(J)^2
 \quad\text{uniformly for all }j\ge1
$$
without the extra factor in (5). Its left side is independent
of the partition. The weaker $X\lesssim H^2$ is also open for
general graphs. A proof using (2) alone, even with arbitrary
choices of $M$, fails at (7). No conclusion is drawn about the
general signed graph potential, Jacobi pairing, construction,
rough comparison, uniqueness or localization.

| Local file | Locator | SHA-256 prefix |
|---|---|---|
| [L7](L7.md) | Setting and C | B359D4E548DC |
| [M0](M0.md) | Conditional count, A–C | BABAB7C2EDEA |
| [Notation](../notes/notation.md) | Chart, frames, blocks | F19C3033D2F3 |
| [L0-04](L0-04-result.md) | (8) | D3AA92EC7352 |
| [L2-04](L2-04-result.md) | (9)–(10) | D13B131FD99B |
| [L6-04](L6-04-result.md) | Setting, (2), (19) | 314073B00788 |
| [M0-01](M0-01-slope.md) | (B2)–(B3), (B6)–(B8) | B243BBADBE83 |
| [M0-02](M0-02-audit.md) | Accumulation, (R10) | 3EA64DD3DFEB |
| [M0-04](M0-04-flat.md) | (1)–(6), conditional count | 63D619FC11F0 |
| [M0-05](M0-05-audit.md) | (R5)–(R7) | 3077C3DD93FF |
| [M0-06](M0-06-result.md) | (1)–(4), (7), principal slot | 5B80C7E86235 |

