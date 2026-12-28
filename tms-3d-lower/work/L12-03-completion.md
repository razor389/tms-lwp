# L12-03 · A common smallness threshold through the physical limit

24 December 2026 · Independent calculation for [L12](L12.md)

## What is used

Take physical $X=(\tau,z)$ and $P=d_X\phi$, with normalized
$y=C_p X=(n_p\tau,D_p(z+\beta_p\tau))$ renamed $(t,x)$,
$q=dF$, $P=p+C_p^Tq$. Let $a=s-1>5/3$,
$r=1+\gamma=\min(a,7/4)$, $\rho=r-3/2$, $\vartheta=2\rho$,
$\Delta=\gamma-2/3>0$. Keep positive component norms in
$dt,dx$ or $d\tau,dz$. All constants allow the bounded plane
family with positive margin, profiles and $r$. Write
$k_c(n)=2^{-c|n|}$ on integer indices. Extend sequences
indexed from zero by zero on negative indices.

I check composition, using the local estimates at the versions
below. In particular I use the single-piece estimates, the
higher-order **slice** estimate and the smooth same-plane
comparison. I do not assume uniform continuity in high
norms, continuity as a plane varies, or any evolution for
a rough trace. I obtain a single block bound (9) for the
physical flow including the normalized mass on all short
intervals. This gives a separate proof of the continuity step
in L11 from the smooth estimates.

## How to choose thresholds

Fix the physical bounds in L11, allowing $M+1$ and $3q_0/4$
for neighbors. Here $M$ bounds the lower slope norm.
Use planes in a compact family containing these slope values
and all values within a fixed small distance, with
$|p|\le C_r(M+1)+1$ by embedding and $Q_p\ge q_0/2$.
Allow interpolation of very close planes in the larger
family $Q_p\ge q_0/4$ inside the same Euclidean ball.
The Lipschitz bound for $Q$ there gives such a fixed
closeness distance $\delta>0$. All preliminary small-data
estimates use this larger family. Its chart maps and inverses
have bounded norms, $0<c\le n_p\le1$ and bounded determinants.
The constants may diverge as the margin decreases.

1. In normalized variables first take the small coefficient
   ball of L9-01 (C1)–(C6), within which the full spatial
   block of $H_q$ is positive. The physical block may have
   a negative eigenvalue, e.g. at $p=(2,2,0,0)$. L9's
   regularized system on a spatial Fourier ball supplies
   a local solution with compatible traces **after** taking
   its smooth limit. Its mixed curl error
   $(J_N^2-I)\partial_i q_{\rm t}^{(N)}$ at regularization
   scale $N$ would not be the curl in L0. Use only the exact
   solution for all subsequent estimates.
2. Fix $\nu=1/8$ in L2-04 (9)–(10) with weights
   $2^{-\nu|j-l|}$ centered at each output $j$. Both gaps
   are at least $1/8$. Use $C_0=2$ in L3–L6. For each of
   the finitely many required observation pairs first fix
   the source count in L6-04 (15), next both band edges for
   the tails, then the smooth plateau. Only then take small
   bounds on the normalized slope and optical budgets.
   The initial data projection in L4 can be sharp. Only the
   incoming comparison at a curl-selected time is used in
   L6-04 (13). No assertion that its exit data remain in
   the band is required. For this derivation of persistence
   use L8-04 (6), (17)–(18) with the slice inequality.
   The finite time exponents needed in addition to $2$
   come from M0-09 (2)–(4), namely reciprocals
   $2/7,3/7$ shifted by $0,\pm1/28$ and the fixed auxiliary
   exponents in the transfer. None depends on $a$.
3. Fix a lower norm bootstrap $E\le E_0$ for
   $E=\sup\|q\|_{H^r}$ below all the preceding thresholds,
   ensuring $Q\ge3Q_p/4$, small enough for the L8
   slice estimates for all $m$ and the Jacobi absorption.
   Impose $\mathcal I\le1$ on the evolving half interval.
   Individual L6 pieces will be smaller by an additive cut.
   The constants used up to this point are uniform over
   $2/3<\gamma\le3/4$. We choose the trace threshold next.

## Strict mass and the same envelope for the limit

Work on any smooth closed half of existence $J$ from zero,
of length at most one, satisfying the two temporary bounds.
Set $d_l=2^{rl}\|P_l q(0)\|_2$, $e=\|q(0)\|_{H^r}$.
By L2-04 (10), retaining the centered term,
$$
 2^{\gamma j} b_j(J)+c_j(J)\lesssim(k_{1/16}*d)_j .              \tag{1}
$$
Indeed the square root of the weighted sum on the right
is bounded by the absolute convolution with $k_{1/8}$.
Here $b_j=2^j\sup\|P_jq\|_2+\sum_\alpha\sup\|P_j\partial_\alpha q\|_2$,
$c_j=2^{\gamma j}\sum_l\min(1,2^{l-j}) b_l$.
The second kernel has both decay rates at least $1/4$.
Use unweighted L2 also for $W_\gamma$.

Let $K\subseteq J$, $h=|K|>0$, $X=\mathcal I(K)$.
For $\lambda=2^j\ge2$, set $M_o=2^k$ for the optical
cutoff only. Since
$$
 M_o^{-1/2}\Lambda_k(t)=\sum_l
     2^{-|l-k|/2}2^{l/2}\|P_l q(t)\|_\infty,
$$
$\mathcal J_k(K)\le C X$ for **every** $k$. Use a dyadic
$M_o$ comparable to $(\lambda^2 X/h)^{1/3}$ clipped to
$[1,\lambda]$, including $1$ for zero mass. Cut by small
fixed increments of the additive measure of L7-04 (2)–(4),
with total
$M_o^2 h/\lambda+(\lambda/M_o)\mathcal J_k(K)+X$.
In the interior both displayed optical charges are bounded
by $C(\lambda h)^{1/3} X^{2/3}$. At the lower clip use
$\lambda X\le h/\lambda$, at the upper one $\lambda h\le X$.
Hence $N_j\lesssim 1+(\lambda h)^{1/3} X^{2/3}$, uniformly
under any temporal concentration.

Use L6-04 (2), (19) for the projected row $\lambda q$ on
each piece, with the input $D_j(I)\le2^{-\gamma j}c_j(J)$.
Divide by $\lambda$ and sum squares over pieces. With $u=\lambda h$
we obtain
$$
 \begin{aligned}
 X_j(K)&=2^j\|P_jq\|_{L^2_K L^\infty}^2\\
 &\lesssim \lambda^{-\vartheta}(1+u^{1/3}X^{2/3})
                \log(1+u)c_j(J)^2\\
 &\lesssim h^\vartheta
       (1+C\Delta^{-1}X^{2/3})c_j(J)^2 .                        \tag{2}
 \end{aligned}
$$
Indeed $u^{-\vartheta}\log(1+u)\lesssim1$ and
$u^{-2\Delta}\log(1+u)\lesssim1/\Delta$ using $0<2\Delta\le1/6$.
For the ball use Bernstein and $h\le h^\vartheta$.
Summation by (1) proves (L12.2) since $\vartheta=1/3+2\Delta$.
More precisely, Young gives
$$
 X\le C h^\vartheta e^2+
         C\Delta^{-3}h^{3\vartheta} e^6.                          \tag{3}
$$
There is no loss in the short-interval power of the second
term. For $e\le c\Delta^{3/4}$ it is bounded by a fixed
multiple of the first. Take $c$ small for strict improvement
$X(J)\le1/2$ and $\sup_J\|q\|_{H^r}\le E_0/2$ using (1).
From the compact slope range choose $E_0$ initially so
$|Q(p+C_p^Tq)-Q_p|\le Q_p/4$ by embedding. Smooth continuity
starts and propagates the improvement in both directions.
In particular with $e$ as above, (1)–(3) give
$$
 \sup_{K\subseteq J}|K|^{-\vartheta/2}
       2^{j/2}\|P_jq\|_{L^2_KL^\infty}
       \lesssim (k_{1/16}*d)_j.                                   \tag{4}
$$

For higher orders use L8-04 (17) inside (18).
The full divergence and curl and the multiplier term cost
$C_m B^2$ times the **squared** face norm in the differential
energy inequality. Both $e_0$ and $T$ are future timelike
with uniform bounds. The resulting $e^{C_m\mathcal I(J)}$
and the norm conversion L8-04 (6) cost constants depending
on order. Equation (9) there avoids requiring $C_m E_0<1$.
The $H^3$ bound and slope supremum restart L9-01 (C1)–(C11)
before any finite end within a unit interval. The restart
length can shrink as the smooth datum varies. The improved
bounds were from the original face, so no product of those
restart constants enters (1)–(4).

For the remaining $L^2$ comparison use L9-02 (4)–(6) and
M0-09 (4) on the exact interpolated graphs. Slopes in the
physical flux have derivative $a_q H_q$ after conjugation.
The identity $\varrho_q a_q=Q_p^{-1/2}$ makes the scalar
equation for $Z=a_q V$ have source
$-\partial_\alpha(\mathcal P(q+dV)-\mathcal P(q)-a_qH_qdV)^\alpha$
in coordinate measure, with signed potential $\Theta:\Theta$.
The $L^6$ representative of $V$ uses one constant fixed
at zero time. The current uses $\varrho_q\,dt\,dx$.
Take the interpolation mesh to zero for a fixed smooth
pair *before* asking for a rough limit. Then
$\sup\|q^1-q^0\|_2\le C\|q^1(0)-q^0(0)\|_2$ at a common
plane. In particular we do not need a uniform bound for
the Taylor source divided by the squared $L^2$ distance.
At each $b\ge r$ and integer $m>b$ this comparison with the
solution from $\mathsf S_j q(0)$ gives
$$
 2^{bj}\sup_J\|P_j q\|_2
 \lesssim_m\sum_l k_{c_b}(j-l) 2^{bl}\|P_lq(0)\|_2,
 \qquad c_b=\min(b,m-b)>0 .                                     \tag{5}
$$
This is L9-02 (7). The ball uses order zero only. Decrease
the original threshold once by $\max(1,\|\chi\|_\infty)$
for the extra smoothing. Smooth sequences approximating
rough data can also be taken strictly inside this smaller
threshold by starting with a fixed additional factor of room.

## Rough trace and physical comparison

Approximate compatible perturbation slopes by smooth spatial
cutoffs in Fourier space preserving curl. The estimate at a
common plane makes the smooth solutions Cauchy in $C_tL^2$
and (5) gives uniform high tails in $X_a$ along any sequence
converging in $H^a$. Indeed the right side converges as a
sequence in $\ell^2_j$. Thus the limit lies in $C_t H^a$,
with convergence in $X_a$. By the solved equation L10-01
(F5), the time derivatives converge in $C_t L^2$ because
the coefficients converge uniformly and the spatial
derivatives converge there. For tails of the derivatives
use (1), and for tails of the mass use (4), with the original
weight $1/2$. On a finite set of blocks the normalized mass
of a difference is controlled after taking the square root
by $C_{\rm finite}|K|^{(1-\vartheta)/2}$ times its $C_t L^2$
norm before dividing by any data distance. Together these
give convergence also in $X_\gamma$ for the derivatives
and in the interval mass norm of L11. Split intervals
through zero into halves. Convergence in the mass norm
is stronger than passing an upper bound by Fatou.

The margin and divergence pass by uniform slope convergence.
Integrate the time component from the given height. Mixed curl
identifies the spatial derivatives. For physical initial data
$(f_1,\partial_z f_0)$ the normalized rows are
$$
 (n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0),
        D_p^{-T}\partial_z f_0)\circ D_p^{-1}.
$$
Return slopes by $C_p^T$, derivatives by the full chain rule,
and use $dt=n_p\,d\tau$, $dx=\det D_p\,dz$ on slices.
A spatial translation by the shift preserves every block norm.
The bounded singular values broaden the frequency kernels
by at most a fixed number of indices including the true ball.
Thus (1), (4) and (5) transfer to physical **perturbations**
on $|\tau|\le1$, with a common smaller trace threshold and
a common $H^r$ bound on all their traces. In particular
every such physical trace has size at most $C$ times the
initial physical size for a constant independent of $a$.

Here are explicit rules for the remaining choices. Let $\epsilon$
be the common physical trace size just obtained for construction
and same-plane comparison. Use it with the larger plane family.
Decrease the working size for $Q_p\ge q_0/2$ so that every
trace of a constructed flow has perturbation $H^r$ size
at most $\epsilon/4$ and supremum at most $\delta/4$.
For two smooth such flows at any base time and duration
$d\le1$, the ball estimate is
$$
 \|\Delta P(\tau)\|_{L^2(B_{L-d})}
       \lesssim\|\Delta P(\tau_0)\|_{L^2(B_L)},\qquad d<L.        \tag{6}
$$
Here $\Delta P$ denotes the full difference of two physical
slopes. For plane separation $\ge\delta$ compare pointwise to
the separation. For closer planes their segment stays in the
larger family. Interpolate the actual physical velocity and
height at the base, leaving all perturbations of size
$\le\epsilon/4$. Compare consecutive points on the mesh by
using a compact extension of the difference divided by the
mesh count on the **first** plane of each pair. On the base
ball the resulting data match the second up to a constant.
Smooth local agreement follows by the causal scalar current
in L9-02, using the outward boundary contribution
$-\sqrt{Q}(\mathfrak j^0\pm\omega\cdot\mathfrak j^{\rm sp})\le0$.
The sign permits both orientations, independently of the shift.
Thus same-plane comparison suffices with the $L^2$ price
of the compact extension.

For L9-02 (8) the height is centered by its initial ball
mean, reflected from the annulus $L/2<|x|<L$ about the
boundary after translation, then cut off by $3L/2$. The
derivative on the cutoff costs $O(1/L)$ canceled by the
convex Poincaré bound. Blending with the true extension
over width $\eta$ costs $O_{L,\rm pair}(\sqrt\eta)$ in
gradient norm since the traces match. Cutting the true
velocity over that width costs the same in undifferentiated
norm. Fix the width first. Choose the number of mesh intervals
large enough that each scaled extension has $H^r$ norm
$\le\epsilon/4$. Summing cancels the mesh denominator
and only then can $\eta$ tend to zero. Uniformity of the
mesh in the width would fail already for a velocity jump:
on each radial segment a cutoff from value $v$ to zero
has derivative squared integral at least $v^2/\eta$.
For the two smooth flows at different planes there was no
global difference norm required. Pass (6) on any fixed ball
by separate smooth limits on their own planes, and use
two steps if $1<d\le2$.

## An arbitrary competitor

Here and for any larger compact plane family choose the
corresponding thresholds afresh for **local uniqueness**.
This will not shrink the interval already constructed.
Let a distributional graph have locally uniform positive
margin and essentially uniformly bounded $H^r$ slope after
each interior cutoff on compact subcylinders, up to included
faces. Write $P=(v,w)$, $Q=1+|w|^2-v^2$. In the physical
chart the variables $(\pi,w)=(v/\sqrt Q,w)$ satisfy
$$
 \partial_\tau(\pi,w)=(\partial_i(w_i/\sqrt Q),\partial_z v),
 \qquad v=\frac{\pi\sqrt{1+|w|^2}}{\sqrt{1+\pi^2}} .
$$
The right side lies locally in $L^\infty_\tau L^2$ by the
spatial chain rule. Hence the slope has a Lipschitz local
$L^2$ trace by inversion. Truncated norms pass to all
times. Interpolation gives $C_\tau H^{r'}_{\rm loc}$ for
$3/2<r'<r$, so the same right side is continuous in local
$L^2$. The inverse difference quotient now gives
$C^1_\tau L^2_{\rm loc}$.
The solved equation
$\partial_\tau P=\mathsf B^i(P)\partial_iP$ has the first
row $(2v w_i,Q\delta_{ij}-w_i w_j)/(1+|w|^2)$ as in L10-02
(3), with lower rows from mixed curl.

Use time, space and height rescaled by the same small length
$R$, on a base ball of unit rescaled radius. At every time
take the tangent slope at the center. The compatible unit
extension with the affine height subtracted has $H^r$
size at most $C R^\rho$ times the fixed local bound by
L10-02 (4)–(5). The centered low blocks gain
$R 2^l$ by the mean value formula, and for $2^l\ge R^{-1}$
the rescaled $L^2$ factor is $R^{-3/2}2^{-rl}$ per unit
weighted input. These bounds hold with a cutoff one on
$B_2$. Choose $R$ uniformly so the size permits (6) at
any launch. Mollify spatially at radius $\eta<1/2$ with a
nonnegative smooth probability kernel supported there.
On $B_1$ the mollified slope $Z_\eta$ is exactly the
convolution of the true slope. Its solved defect in
$C_tL^2(B_1)$ is at most
$$
 C\eta^\rho [P]_{L^\infty_t C^\rho(B_2)}
                       \|\partial_xP\|_{L^\infty_tL^2(B_2)}
$$
in the unit variables, by moving the smooth coefficient
difference inside the convolution. The centered dyadic
estimate gives the stated Hölder control.

For rescaled elapsed time $u\in[0,d]$, $d<1$, evaluate
the smooth flow from $Z_\eta(u)$ at the **fixed** target
time $d$ on $B_{1-d}$. Denote that restriction by $Y(u)$.
Use either orientation, with the velocity always the positive
time derivative. Compare the launches at $u$ and $u+h$
from the latter face by (6), base radius $1-u-h$. The
first graph exists there even for negative small $h$.
Taking difference quotients of that one smooth solution
gives continuity of $Y$ and
$\limsup_{h\to0}\|Y(u+h)-Y(u)\|_2/|h|\le C_R\eta^\rho$
as in L10-02 (7)–(8). Only the base-ball trace was
differentiated. Subtract a linear function of slope
$C_R\eta^\rho+\varepsilon'$ from $\|Y(u)-Y(0)\|_2$.
A positive final value forces an earlier minimum, impossible
by the right derivative bound. Send $\varepsilon'$ to zero,
compare the two initial launches by (6), then send $\eta$
to zero with $R$ fixed. This yields (6) locally for any two
competitors. No comparison constant has been iterated through
infinitely many steps. For agreement on a larger cone cover
each successive base by all contained balls of the same
small radius and shrink each by the elapsed step. Their union
is the desired smaller ball. Use interior compact subcones
and pass by exhaustion as in L10-02. Equality of heights
uses the initial constant and integration. This proves local
uniqueness without a mass bound on the competitor.

## A physical estimate before summing in frequency

Use the means in L11-02 (1) on the unit balls $B_6(i)$
in $z/R$, $i\in\mathbb Z^3$, $R=2^{-k}$. Let
$G=(\phi_1,\partial_z\phi_0)$, $W_R=G(R\,\cdot)$, $p_i$
the mean slope, $E_i$ the perturbation obtained by cutting
off the centered height minus its spatial affine term and
the centered velocity, one on $B_4(i)$.
The mean differs from the center value by
$O(R^\rho(M+1))$. Require this error small enough that
$Q(p_i)\ge 2q_0/3$. The unit extensions satisfy
$\sup_i\|E_i\|_{H^r}\lesssim R^\rho(M+1)$ by the centered
estimate, unchanged for larger fixed cutoffs. The derivative
on the height cutoff only needs a local $H^2$ bound for
the residual height. Choose $R$ so the extensions allow
the small physical flow, (6), and a further small restart
as below. Thus $Q\ge3Q(p_i)/4\ge q_0/2$.

Here are the three frequency estimates used in sequence.
Use $b=a,r$, and $\mu_j=2^j$.
First put $D_l^R=2^{bl}\|P_lW_R\|_2$. By the linear
construction on each input frequency and then the cell sum,
$$
 2^{bj}\left(\sum_i\|P_j E_i\|_2^2\right)^{1/2}
   +\mathbf1_{\{j=0\}}\|(p_i)\|_{\ell^2_i}
       \lesssim_b (k_c*D^R)_j .                                  \tag{7}
$$
At input $l$ the undifferentiated cost in $\ell^2_i L^2$
is $C\|P_l W_R\|_2$ by bounded overlap, Jensen, and
Poincaré on the height with the linear part removed.
An even order $m>b$ of spatial differentiation costs
$C_m 2^{ml}$ by Bernstein since each positive height
derivative is paid by a slope. At output $j$ use
$\min(1,2^{m(l-j)})$ by annular inversion with no inverse
on the ball. Multiply by $2^{b(j-l)}$ to obtain (7).

Second, write $V_i$ for the perturbation slopes on
$|\tau/R|\le1/2$ in the unit physical cell, before
multiplication by a partition. Equations (1), (4), (5)
and both chart maps give each of
$$
 \begin{aligned}
 2^{bj}\sup\|P_jV_i\|_2,\qquad
 2^{\gamma j}\sup\|P_j\partial V_i\|_2,\qquad
 2^{j/2}\sup_{U}|U|^{-\vartheta/2}
                       \|P_jV_i\|_{L^2_U L^\infty}
 \end{aligned}                                                     \tag{8}
$$
bounded by $C_b\sum_l k_c(j-l)2^{bl}\|P_l E_i\|_2$,
using $b=r$ for the last two quantities. The derivative
and time intervals $U$ here use the unit variables.
Take $\ell^2_i$ by Minkowski, then apply (7).

Third, form $P$ on $J_R=[-R/2,R/2]$ by summing the full
slopes against the unit partition on $B_2(i)$. Agreement of
heights and velocities on overlaps of $B_4$ at zero gives
agreement on the contracted balls by the local comparison.
The partition thus reproduces the gradient of one height,
and in differentiating $P$ the partition derivatives cancel.
The divergence identity holds locally with common scaling
factor $R^3$ on tests. Let $O_{b,j}$ denote any of (8) with
$P$ on $J_R$ in place of $V_i$ on the unit interval and
physical derivatives and subintervals. Then for some $c'>0$
$$
 O_{b,j}\lesssim_b
   2^{-c'|j-k|} R^{-b}\|G\|_2+
        \sum_{l>k}2^{-c'|j-l|}2^{bl}\|P_lG\|_2 .                 \tag{9}
$$
Indeed from unit block $n$ to physical $j$ the raw
$L^u_\tau L^v_z$ cost on the cell square sum is
$C_mR^{1/u+3/v}\min(1,2^{m(n+k-j)})$ for
$(u,v)=(\infty,2),(2,\infty)$ by the product rule,
finite overlap **before** projection, and the scaled
inverse annular kernel. Include the affine slopes at
$n=0$ for the undifferentiated estimates, with time cost
$|U|^{1/2}\le |U|^{\vartheta/2}$ for the last.
Use $m$ even above the weighted order $b,\gamma,1/2$
respectively. After taking the ratio of the corresponding
block weights, the three scale factors are
$$
 R^{3/2-b},\qquad R^{3/2-\gamma-1},\qquad
 R^{1/2-1/2-\vartheta/2},
$$
all $R^{3/2-b}$ in the respective cases. This gives
an exponentially decaying kernel in $j-k-n$.
Convolving the kernels in (7)–(8) decreases the exponent
only by a fixed factor. For $n\ge1$,
$R^{3/2-b}D_n^R=2^{b(n+k)}\|P_{n+k}G\|_2$ exactly,
and $R^{3/2-b}D_0^R\lesssim R^{-b}\|G\|_2$.
One can first use finite cell sums and then pass by
$\ell^2_i$ tails in (7)–(8) and dominated convergence in
frequency. In the derivative row one sums the cut
derivatives themselves and identifies the result locally.
The $X_a$ bound gives $C_\tau H^a$ by the same finite
approximation. Time integration controls the height ball,
and positive annuli use the spatial gradient. This proves
(1)–(2) of L11-04 with the stronger placement of the
interval supremum in (9).

## Comparing the outputs and proving continuity

For two such constructed graphs use the unit-cell argument
at any starting time of $J_R$. The slope representations
are valid on $B_3$ throughout. In unit variables let $B$
denote an arbitrary observation ball, $B^-$ its contraction
by time $d\le1$ smaller than its radius. On a relevant cell
use $\Omega=B\cap B_3$, and estimate on $B^-\cap B_1$.
For near planes subtract the first plane from both graphs,
center each residual height on $\Omega$ and multiply both
height and velocity by the same cutoff one on $B_{5/2}$
supported in $B_3$. With plane distance at most $\delta_1$,
the two extended perturbation sizes are bounded by
$$
 C_1(\delta_1+\sup_i\|V_i\|_{L^\infty_t H^r})
$$
using the larger of the two suprema. The mean-subtracted
height is bounded by six times its gradient supremum
there. Its positive derivatives through order two cost
the local $H^1$ gradient. Choose $\delta_1$ for the
threshold of (6) first, then $R$ small for the two
remaining terms and $\|V_i\|_\infty\le\delta_1/4$.
For farther planes this last condition suffices by direct
pointwise comparison. There is no dependence of $\delta_1$
on $R$.

The convex Poincaré constant of $\Omega$ is bounded by
$\sqrt8\operatorname{diam}\Omega$. Split the segment
integral at its midpoint, use Jensen and integrate first
in the endpoint with coefficient at least $1/2$. Thus the
added gradient price inside $B$ uses only the actual
difference on $\Omega$, with no inverse volume. Apply (6)
to the new launches and cone agreement on $B_{5/2-d}$
to identify the outputs. The shrinking intersection is
covered at output by the unit $B_1$ cells. The input
$B_3$ cells have bounded overlap even if the original
observation ball is large. Restore the $R^{3/2}$ factor
on both sides and square-sum. This is L11-04 (3) after
integrating the velocity for the height increments.
Exhaustion gives global $C_\tau L^2$ slope comparison.

For converging data at fixed $R$ the right sides of (9)
have uniformly small $\ell^2_j$ tails. For finitely many
blocks the just-proved global comparison gives convergence
of the slope, also in the normalized interval norms by
Bernstein. Strong $C_\tau H^a$ convergence follows and hence
convergence of the time derivative in $C_\tau L^2$ by
the physical solved equation, which suffices for its finite
blocks. Thus we also have $X_a$, derivative $X_\gamma$
and mass continuity. The height follows by the ball and
gradient argument. This proof covers varying planes
without estimating a global norm of a nonzero affine
difference. The constants and tails have different roles:
a family of bounded inputs on annuli escaping to infinity
need have no uniform high tail, yet allows the same lifetime.
Only convergent families require uniform tails.

At each restart the lower norm bound and positive margin
give exactly the same choices, regardless of higher
regularity or the height ball. The power in the radius
test is strictly positive, so all the finitely many
decreases can be met by one dyadic $R$. This proves the
persistence and continuation implications conditional on
the cited estimates. At equality the uniform bound for
$u^{-2\Delta}\log(1+u)$ fails. No endpoint estimate follows.

## Versions used

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L12.md) | (L12.1)–(L12.2) | 2B72244F02A4 |
| [Conventions](../notes/notation.md) | Chart, blocks | F19C3033D2F3 |
| [Envelopes](L2-04-result.md) | (1), (9)–(10) | D13B131FD99B |
| [Launch](L4-04-result.md) | (8)–(10) | 490EEDC2A1A4 |
| [Transfer](L6-04-result.md) | (2), (13)–(19) | 314073B00788 |
| [Summation](L7-04-result.md) | (2)–(6) | 8BC8E2A85622 |
| [Jacobi](M0-09-result.md) | (2)–(4) | 7400816B4E6F |
| [Higher energies](L8-04-result.md) | (6), (9), (17)–(18) | 0100205AC34C |
| [Local construction](L9-01-construction.md) | (C1)–(C11) | 97745D9A1C3D |
| [Smooth comparison](L9-02-comparison.md) | (4)–(8), cones | 1EE5B2996E5D |
| [Tangent](L10-01-flow.md) | (F5)–(F10), (F14) | 03AA9362976A |
| [Moving launch](L10-02-local.md) | (2)–(8), coverage | A57325F849BB |
| [Averages](L11-02-comparison.md) | (1)–(7), (10) | 8E6D82704A7C |
| [Review](L11-03-audit.md) | (R1)–(R4), (R9) | 0703A29D550A |
| [Target](L11-04-result.md) | (1)–(3) | 320CD7CBBEC9 |
