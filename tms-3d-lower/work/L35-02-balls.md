# L35-02 · Comparison on cut balls and continuation of the physical flow

26 December 2026 · [Card](L35.md) · [Conventions](../notes/notation.md)

**Conclusion.** (L35.3) and (L35.4) hold under the L34 hypotheses
with fixed room at the lower threshold. The proof below interpolates
the velocity divided by $\sqrt{1+|P_{\rm sp}|^2}$ to handle arbitrary
tilts. A second argument separates close and distant planes. The ball
estimate also gives a route to the physical continuity in (L35.2)
independent of the global perturbation estimate (L35.1). This is a
derivation for review.

## 1. Quantifiers and the direct energy test

Take $X=(\tau,z)$, $P=d_X\phi=(v,w)$, $\mathbf g=m+P\otimes P$,
$m=\operatorname{diag}(-1,1,1,1)$ and $Q=1+|w|^2-v^2$.
We solve $\partial_\alpha(Q^{-1/2}m^{\alpha\beta}P_\beta)=0$
distributionally using positive component norms in $d\tau,dz$.
For real data $(\phi_0,\phi_1)\in H^{a+1}\times H^a(\mathbb R^3)$ put
$$
\begin{gathered}
 G=(\phi_1,\partial_z\phi_0),\qquad a=s-1\ge5/3,\qquad
 r=\min(a,7/4),\quad \rho=r-3/2,\quad\Delta=r-5/3,\\
 Z(V)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jV\|_2)_{j\ge0}\|_{\ell^6},
 \qquad A_r(V)=\|V\|_{H^r}+1_{\{\Delta=0\}}Z(V),\\
 A_r(G)\le M,\qquad Q(G)\ge q_0>0 .
\end{gathered}
$$
The data topology is $H^{a+1}\times H^a$ with slope $Z$ added
only at equality. Use L34 eq:asm-norms for $X_b,Z_J$
and $\mathcal I$, including the ball and taking time suprema inside
the sequence norms. Let $(\varepsilon_r,\eta_r)=(\sqrt\Delta,\Delta^{3/4})$
at positive gap and $(1,1)$ at equality. Use every dyadic $R$ with
$$
 0<R=2^{-k}\le1/2,\qquad C_0 R^\rho(M+1)\le c_0\eta_r,\qquad
 J=[-R/2,R/2].                                                   \tag{1}
$$
Below, fixed factors in $C_0,c_0$ allow the plane bounds determined
by $M,q_0$ and fixed profiles, uniformly in $r$. We can first
enlarge to $M+1,q_0/2$ for neighborhoods. The actual margin on
the original data is $Q(P)\ge3q_0/4$ by L34. No higher norms
or height ball enter (1).

For two such graphs let $W=\phi^1-\phi^0$. On smooth graphs
the difference current in L30 eq:ball-difference through
eq:ball-moving uses $H=\mathbf g_0^{-1}$, $T=-nH\,d\tau$,
$n^2=Q(P^0)/(1+|w^0|^2)$,
$S=d_XW\otimes d_XW-\mathbf g_0 H(d_XW,d_XW)/2$ and
$\mathfrak j^\alpha=-S^\alpha{}_\beta T^\beta$.
The face measure is $S(T,T)d\mu_g\simeq |d_XW|^2dz$.
For time direction $\epsilon=\pm1$ the outgoing boundary cost
at radius $L-h$ uses
$\sqrt{Q(P^0)}(d\tau+\epsilon\,d|z-z_*|)(\mathfrak j)\,dS_z\,dh\ge0$.
On the characteristic part L30 eq:ball-side keeps $LW$ and
the section derivatives, with zero transverse weight. Here
$L=T-\epsilon\nabla r_*/|\nabla r_*|_g$ with $r_*=|z-z_*|$
in the flux formula only. Below $L$ denotes a radius. The
mixed Hölder bound on the absolute bulk term over the cone costs
$$
 C\sum_{\nu=0,1}\|\partial_X P^\nu\|_{L^1_\tau L^\infty_z}
                \|d_XW\|_{L^\infty_\tau L^2_z}^2 .
$$
Using $X_r$ on a spatial derivative at $\lambda=2^j$ costs
$|J|\lambda^{5/2-r}d_j^r(P;J)$.
Indeed for a cap of aperture $\theta$ the unitary Fourier inverse
with $(2\pi)^{-3/2}\varrho^2 d\varrho\,d\omega$ gives
$C\lambda^{5/2}\theta\|\widehat{P_j P}\|_{L^2(\mathrm{cap})}$
by Cauchy–Schwarz. Summing $O(\theta^{-2})$ bounded overlap
caps costs $\theta^{-1}$ against the square sum, including
opposite directions. From $\mathcal I$ the cost is instead
$C |J|^{1/2}\lambda^{1/2}(\lambda\|P_jP\|_{L^2_JL^\infty_z}^2)^{1/2}$.
Neither gives the uniform Hessian estimate this proof would use.
No wave representation or additional characteristic flux is
required below. We use L31 Lemma 2 for quantitative comparison
and L33 Lemma 7 for agreement.

## 2. A cell meeting the final ball

Take any $\sigma,\tau\in J$ with $d=|\tau-\sigma|<L$ and
arbitrary $B_L=B(z_*,L)$. For $d=0$ the claims are immediate.
Write $s_0=\sigma/R$, $s_1=\tau/R$, $e=d/R\le1$ and
$y=z/R-i$ at the lattice center $Ri$. Denote the images of
$B_L,B_{L-d}$ by $B,B^-$ and unit cell balls about zero by $B_j$.
For the complete patch heights of L34 eq:asm-pull set
$\Phi^\nu(s',y)=R^{-1}\phi^{\nu,(i)}(Rs',Ri+Ry)$.
Their full slopes satisfy
$$
 P^\nu_i=d_{s',y}\Phi^\nu=p^\nu+U^\nu,\qquad
 \sup_{|s'|\le1/2}\big(A_r(U^\nu(s'))+\|U^\nu(s')\|_\infty\big)
 \le \delta_1\varepsilon_r.                                     \tag{2}
$$
Here $p^\nu=G^\nu(Ri)$, $|p^\nu|\le A_1$, $Q_{p^\nu}\ge q_0$.
We may prescribe $\delta_1>0$ small by (1) since
$\eta_r\le\varepsilon_r$. This follows from L34 eq:asm-square,
L31 eq:lim-regularity and both directions of L34 eq:asm-chart.
With elapsed time $s'-s_0$ the chart is
$(n_p(s'-s_0),D_p(y+\beta_p(s'-s_0)))$.
The perturbation velocity becomes
$n_p^{-1}(E_{\rm t}-\beta_p\cdot E_{\rm sp})\circ D_p^{-1}$.
Here $0<c\le n_p\le1$, $dx=\det D_p\,dy$ and
$\xi_y=D_p^T\xi_x$ gives bounded index overlap both ways,
including zero. Thus physical launches with perturbation
$A_r\le c_*\varepsilon_r$ at any plane of a fixed enlarged family
have the L31 Lemmas 1 and 2 bounds through elapsed time $\pm1$.
Use those lemmas at $a=r$ for launches. The original and
restarted graphs agree on common times by L33 Lemma 7, applied on
arbitrary balls. Time translation preserves the increasing-time
velocity and adds the appropriate constant to the affine height.

By L34 Lemma 3 the patches give the actual graphs on $B_3$
throughout the slab, since $4-|s'|\ge7/2$. Only cells with
$B^-\cap B_1\ne\varnothing$ enter. Write
$$
 \Omega=B\cap B_3,\qquad H_*=(\Phi^1-\Phi^0)(s_0),\quad
 \bar H_*=|\Omega|^{-1}\int_\Omega H_*,\quad
 D=(P_i^1-P_i^0)(s_0).
$$
Then $\partial_y H_*=D_{\rm sp}$. With no lower bound for
$|\Omega|>0$, the variance identity gives
$$
\begin{aligned}
 \int_\Omega |H_*-\bar H_*|^2
 &=\frac{1}{2|\Omega|}\iint_{\Omega^2}|H_*(y)-H_*(x)|^2\,dx\,dy\\
 &\le 36\int_0^{1/2}(1-t)^{-3}\,dt\int_\Omega |D_{\rm sp}|^2 .
\end{aligned}                                                     \tag{3}
$$
Use Cauchy–Schwarz on each chord, exchange endpoints on its
second half and change $y$ to $(1-t)y+tx$ on the first.
Convexity keeps that point in $\Omega$ and integrating $x$
cancels the denominator. Also
$\sup_{B_3}|H_*-\bar H_*|\le6\sup_{B_3}|D_{\rm sp}|$.
These are separate estimates for the energy cost on $B$ and
the launch cost on the whole space.

Fix smooth $\zeta$ supported in $B_3$, equal to one on $B_{5/2}$.
The product $(H_*-\bar H_*)\partial_y\zeta$ costs
$C(|p^1-p^0|+2\delta_1\varepsilon_r)$ in $H^2$
by the supremum bound and the local $H^1$ norm of $D_{\rm sp}$.
This controls $A_r$, including $Z$ at equality. Multiplication
by $\zeta$ is bounded on $A_r$. In fact from input $l$ use
$L^2$ for output $j\le l$ and two derivatives followed by
annular inversion for $j>l$. After weighting the kernel is
$$
 2^{-(2-r)(j-l)_+-r(l-j)_+},                                    \tag{4}
$$
summable also with the extra $\sqrt{1+|j-l|}$ in the weighted
case. This includes all high returns to the ball.

## 3. Interpolating arbitrary tilts

For any two values $P^b=(v_b,w_b)$ write
$\alpha_b=v_b/\sqrt{1+|w_b|^2}$, so $1-\alpha_b^2=n_b^2$.
Interpolate $\alpha_b,w_b$ linearly for $0\le t\le1$ and set
$$
 \mathcal B_t(P^0,P^1)
   =(\alpha_t\sqrt{1+|w_t|^2},w_t),\qquad
 p_t=\mathcal B_t(p^0,p^1),\quad
 V_t=\mathcal B_t(P_i^0(s_0),P_i^1(s_0))-p_t .
$$
Here $t$ parametrizes data only. For the planes,
$|\alpha_t|\le(1-q_0/(1+A_1^2))^{1/2}$, hence
$Q_{p_t}\ge q_0/(1+A_1^2)$ and $|p_t|\le\sqrt{1+2A_1^2}$.
Use this enlarged family for $c_*$. The same computation gives
a positive margin for the full interpolated values using their
own bounds. Spatial compatibility holds with height
$(1-t)\Phi^0(s_0)+t\Phi^1(s_0)$. On the bounded value range
$$
 |\partial_t\mathcal B_t(P_i^0(s_0),P_i^1(s_0))|\le C |D|,\qquad
 A_r(V_t)+A_r(\partial_t V_t)\le C\delta_1\varepsilon_r.          \tag{5}
$$
For the first bound use $|\alpha_1-\alpha_0|\le C |D|$.
For the second telescope either smooth map $\mathcal B_t$
or $\partial_t\mathcal B_t$ at the pair of planes plus
$\mathsf S_l(U^0,U^1)(s_0)$ from $\mathsf S_{-1}=0$.
Each difference has one $P_l U^\nu$ in $L^2$ times an
averaged differential. Through two spatial derivatives
the cost at order $u$ is $C2^{ul}\sum_\nu\|P_lU^\nu\|_2$,
using the $L^\infty$ kernel bounds on the other factors.
The maps are smooth on the entire bounded range of truncations.
Use (4) and Young in $\ell^2$ or weighted $\ell^6$.
The truncations converge uniformly and in $L^2$ after
subtraction of the constants. This proves (5).

Choose $\delta_1$ so the last bound is at most
$c_*\varepsilon_r/2$. Launch the interpolated data from the
common physical face. For $h=1/m$, $t=0,h,\ldots,1-h$ write
$v_t$ for the interpolated full velocity. Add to the launch at
$t$ the compatible increment with slope
$$
 E_t=\big(\zeta(v_{t+h}-v_t),
              h\partial_y[\zeta(H_*-\bar H_*)]\big).
$$
By (2)–(5), separating constant velocities before cutoff,
$$
 A_r(E_t)\le C h,\qquad
 \|E_t\|_{L^2(B)}\le C h\|D\|_{L^2(\Omega)} .                    \tag{6}
$$
The first is global. The second uses only the actual difference
on $\Omega$. Choose a finite integer $m$ with $C/m\le
c_*\varepsilon_r/2$. This modified launch still uses $p_t$.
By L31 eq:lim-balls on **all of $B$** its slope differs from
the launch at $t$ on $B^-$ by at most the second bound in
(6) times a uniform constant. Its initial slope agrees with
the next launch on $B_{5/2}$, and the initial heights there
differ by $-h\bar H_*$. Thus their slopes agree on
$B_{5/2-e}\supset B_1$ at the target by the same lemma.
Adding the $m$ bounds, with $mh=1$, proves
$$
 \|(P_i^1-P_i^0)(s_1)\|_{L^2(B^-\cap B_1)}
      \lesssim \|D\|_{L^2(\Omega)} .                             \tag{7}
$$
The number of subdivisions does not multiply a propagated
error. Each comparison starts at $s_0$.

**Second derivation.** One may omit interpolation. With a
fixed $C_2\ge1$ from the cutoff estimates take
$\delta=c_*\varepsilon_r/(8C_2)$, then decrease $\delta_1$
so $\delta_1\varepsilon_r\le\delta/4$. If
$|p^1-p^0|\ge\delta$, the full difference lies between half
and three halves of this separation at both times, so inclusion
gives (7). Otherwise restart graph zero and add the increment
$(\zeta D_{\rm t},\partial_y[\zeta(H_*-\bar H_*)])$.
Its $A_r$ is at most $C_2(\delta+2\delta_1\varepsilon_r)$.
Both launches fit $c_*\varepsilon_r$. Its $L^2(B)$ cost
is bounded by (3), and agreement with graph one on
$B_{5/2-e}$ gives (7) as before. The stricter choice of
$\delta_1$ is a fixed factor, since $\eta_r\le\varepsilon_r$.

Restore $R^{3/2}$ on both sides of (7), square and sum.
The $B_R(Ri)$ cover, and the $B_{3R}(Ri)$ have bounded
overlap. The input sets all lie in $B_L$. This proves
$$
\begin{aligned}
 \|d_XW(\tau)\|_{L^2(B_{L-d})}
      &\le C\|d_XW(\sigma)\|_{L^2(B_L)},\\
 \|W(\tau)-W(\sigma)\|_{L^2(B_{L-d})}
      &\le Cd\|d_XW(\sigma)\|_{L^2(B_L)} .
\end{aligned}                                                     \tag{8}
$$
For the second line integrate the velocity on the fixed final
ball using the first line at every intermediate time. Both
directions are covered, even $e=1$. Constants are independent
of $R,L$, the center, the cut, higher orders and norms.
Exhaustion gives the two global estimates.

## 4. Tests

* Concentric contraction of a bounded overlap cover by smaller
  interior balls fails to cover the final ball. For $0<d<L$
  only finitely many base balls of radius $>d$ can fit with
  bounded overlap, by volume. Each proper ball after contraction
  touches the final boundary in at most one point. There is an
  open gap near another boundary point. Formula (3) instead
  allows arbitrarily small volume. For a target meeting $B_1$
  and base radius at most one the entire rescaled base already
  lies in $B_3$. For larger radii the target cut itself can
  approach tangency. No division by its volume occurs.
* For $p=(c,c,0,0)$, $Q_p=1$, $n_p=(1+c^2)^{-1/2}$ and
  $\beta_p=c^2(1+c^2)^{-1}(1,0,0)$. For any affine pair the
  slope ratio in (8) is $((L-d)/L)^{3/2}$ when the difference
  is nonzero. The increment has pointwise size $d|\Delta v|$.
  These tests are realized on interior cones by cutting off
  both initial traces with a compact bump between zero and one
  equal to one on a larger ball, for $|v|<1/2$ on each plane.
  The initial margin is then at least $3/4$ and L33 identifies
  the exact affine graphs there. For a far pair even the
  straight plane segment can fail. The slopes $(2,\pm2,0,0)$
  have $Q=1$ and midpoint $Q=-3$. To realize the pair locally
  first cut the heights outside $B_3$, then cut the velocities
  between $B_1$ and $B_2$ while the spatial slopes still have
  length two. This gives compact smooth data with $Q\ge1$.
* Speed one is sharp for either direction $\epsilon$. Fix
  $0\le v_*<1$, small $c\ne0$ and $0<d<\min(1,R/2)$ after
  choosing a common data bound, margin $1/2$ and scale.
  Use $c(\epsilon\tau+z_1)+\delta f(\epsilon\tau+z_1)$
  versus the same graph with $\delta=0$, where $f$ is nonzero
  smooth compactly supported in $(1,1+(1-v_*)d)$.
  Both have $Q=1$ and zero divergence by nullity. Cut the two
  traces off by a bump equal to one on $B_3$ and choose
  $\delta\ne0$ sufficiently small for the bounds including
  $Z$ when required. L33 gives agreement with these formulas
  on $B_{3-d}$ at $\epsilon d$. The base difference is zero
  on $B_1$, but the final slope and height differences are
  nonzero on positive measure subsets of $B_{1-v_*d}$.

## 5. Persistence and physical continuity on one slab

Keep $r$ fixed even for a trace at any finite order $b\ge a$.
Increasing the order in the hypotheses of L31 could change
the lower threshold. Instead take its contractively smoothed
chart traces at the original threshold. With $m>b$ integral,
L29 eq:cmp-tail gives
$$
 d_j^b(q;[-1,1])^2\lesssim_m
 \sum_{l\ge0}2^{-2(m-b)(j-l)_+-2(1+b)(l-j)_+}d_l^b(q(0))^2 .     \tag{9}
$$
This passes blockwise by L31, and gives uniform tails on
families with uniformly vanishing input tails. L31 eq:lim-time
at $b$ uses the summable kernel with exponents $m+1-b,b-1$,
also uniform on such tails. For the spatial rows use Bernstein.
The cell inputs of L34 eq:asm-square at $b$ follow from its
proof using an even integer $m_0>b$. Apply eq:asm-tail with
this order, including $R^{-1}$ on the derivatives, and
eq:asm-primitive for the height. This gives
$$
 \|P\|_{X_b(J)}+\|\partial_XP\|_{X_{b-1}(J)}
   \lesssim_b D_b,\qquad
 \|\phi\|_{X_{b+1}(J)}\lesssim_b D_b+\|P_0\phi_0\|_2,\qquad
 D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2 .                            \tag{10}
$$
Time continuity at these orders follows by low block continuity
and summable tails, with $\partial_\tau\phi=P_{\rm t}$.
The argument applies also at $b=r$.

For convergent data in the stated topology use a common (1).
At each of $b=r,a$ the omitted spatial cells in L34 eq:asm-tail
are uniformly small, by eq:asm-square on differences. On a
finite list, varying $p_i$ gives uniform chart input tails
from finite index overlap on both sides of the chart and
convergence of the physical $E_i$. Translations by $D_p\beta_p s'$
preserve the norms on every slice. Thus (9), the derivative
kernel and L34 eq:asm-out give uniform physical high tails.
At equality use also eq:asm-envelope and eq:asm-z with the
shifted weight and the cell square sum inside $\ell^6$.
All these tails follow by splitting a summable kernel at
half the tail index, with the dilation shift $k$ fixed.

For low blocks (8) gives convergence globally in $C_J L^2$
of the slopes. Together with the tails this gives $X_b$
convergence, hence uniform convergence in $H^b$ and $L^\infty$.
For the time row L33 eq:loc-solved yields
$$
 \|\partial_\tau(P'-P)\|_2\le C\big(
 \|\partial_z(P'-P)\|_2+\|P'-P\|_\infty\|\partial_z P\|_2\big)
$$
on each slice, since the solved coefficients have denominator
$1+|w|^2$. This settles the low derivative blocks. For height
apply L34 eq:asm-primitive to differences, using the convergent
initial height ball and the slope convergence just proved.
Thus all L34 eq:asm-solution norms are continuous, also $Z_J$
at equality. For a single path, finite blocks and the $Z_J$
tail give continuity in the trace $Z$.

**Observation.** Use $F_b$ of (L35.2) for $0<d\le1$.
On omitted cells the mass divided by $F_b$ tends uniformly
to zero. For $b=r>5/3$ use L34 eq:asm-subset. At equality
use eq:asm-logcell, including the sixth powers and
$\sup_{0<d\le1}d/F_b(d)<\infty$. At larger $b$ use
eq:asm-interval with the following chart estimate on each
half of length at most one. It gives a bound
$C_b\|q(0)\|_{H^b}^2$ after division by $F_b(h)$ at
$b>5/3$, and normalized high frequency tails tending to
zero uniformly on the finite cell lists.

For $5/3<b<2$ put
$$
 C'_j=2^{(b-1)j}\sum_l\min(1,2^{l-j})
     \left(2^l\sup\|P_lq\|_2+
             \sum_{\alpha=0}^3\sup\|P_l\partial_\alpha q\|_2\right)
$$
with suprema on the chart slab. Its $\ell^2$ bound and tails
follow from (9) and the derivative estimate with exponents
$2-b,b-1$ in the two directions of convolution. For smooth
approximants L31 eq:lim-block and L25 Lemma 1 give, with
$y_*=2^jh$ and $j\ge1$,
$$
 \frac{2^j\|P_jq\|_{L^2_KL^\infty}^2}{F_b(h)}
 \lesssim (C'_j)^2 y_*^{-(2b-3)}
         (1+y_*^{1/3})\log(1+y_*)\lesssim_b (C'_j)^2 .
$$
Here $h=|K|$, the count includes both signs and uses the
original lower mass bound $\mathcal I\le1$. The ball costs
$O(h)$ times its squared supremum. At $b\ge2$ use
$\mathcal I(q,K)\lesssim h\|q\|_{X_2}^2$, also on every tail.
For $b=5/3$ use L31 eq:lim-tail multiplied by
$1+\log_2(1/h)$. For outputs $j\ge m'$ its first sum is
bounded by $C\sup_{j\ge m'} z_j^2$ by the geometric kernel
in L31 §5, and its second by $C\|(z_j)_{j\ge m'}\|_6^2$
since $h^{2/9}(1+\log_2(1/h))$ is bounded. Here $z_j$ is
L31 eq:lim-count, with uniform tails by eq:lim-weight.
Pass on each fixed $K$ by finite block convergence and then
monotone sums. Crossing zero costs at most two half bounds.

For a finite list apply L34 eq:asm-out with exponent $1/2$
and mixed order $L^2_KL^\infty_z$ to the normalized block
tails. The shift $k$ is fixed and the time Jacobian is
$n_{p_i}^{-1}$ in the squared norms. The ratios
$F_b(n_{p_i}d/R)/F_b(d)$ are bounded at fixed $R$, at
equality by $R^{-1/3}(1+k)$. The constant slopes enter at
input zero. Hence the normalized high output tails vanish
uniformly. For finitely many physical outputs use (8) and
Bernstein at cost $C_{m'}d/F_b(d)$ times the squared slope
distance at zero. This proves (L35.2) including arbitrarily
short intervals. It uses no uniform choice of optical partitions.

At equality, ordinary Sobolev convergence under a uniform $Z$
bound still gives the unweighted conclusions in (10) on the
common slab, since those tails only use Sobolev convergence.
The limit has finite $Z$ by finite sums. Neither convergence in
$Z_J$ nor (L35.2) follows in this topology. The exact pulse of L34 §7.2
with $b=5/3$ and $\delta_j=\delta/\sqrt{1+j}$ tends to zero
in ordinary data norms, has $Z\simeq\delta$ and gives
$\mathcal I(P,[0,c2^{-j}])/F_b(c2^{-j})\gtrsim\delta^2$.

## 6. Maximal flow

Use the open set of data in the stated normed space with
$\inf_z Q(G)>0$, open by $H^r\hookrightarrow C_0$.
Write $\mathcal S_\tau D=(\phi(\tau),\partial_\tau\phi(\tau))$
for data $D$. By L33 Lemma 1 the traces of a distributional
competitor are those of its continuous local representative.
Require a positive margin and an essential bound on the
$H^{5/3}$ norm of its slope after every interior spatial
cutoff, locally on compact subcylinders up to included faces.
Constants may vary by cylinder. L33 Lemma 7 applies because
the construction supplies the local weighted block supremum,
by $Z_J$ or the strict Sobolev gap and compact multiplication.
Thus equal slopes propagate in every common cone with a
single height constant, fixed by the height trace. No weight
or mass bound is imposed on that competitor. Estimate (8)
for unequal data uses two constructed graphs.

Every constructed state can restart. Translated solutions
agree on overlaps containing their common trace by the cone
argument. Taking the union gives a unique maximal open
interval $I_D$ through zero in the stated global data class.
For $\sigma\in I_D$, uniqueness in both directions and
maximality give
$$
 I_{\mathcal S_\sigma D}=I_D-\sigma,\qquad
 \mathcal S_h(\mathcal S_\sigma D)=\mathcal S_{h+\sigma}D
                       \quad(h+\sigma\in I_D).                  \tag{11}
$$
The criterion below concerns this interval. Local uniqueness
alone does not assert global norm bounds on a continuation
in a larger competitor class.

For a compact interval inside $I_D$, include its hull with
zero. The reference path has bounded $A_r$ and a common
positive margin there by continuity. Use (1) with strict
room for these bounds and a finite partition from zero in
both directions with steps $<R/2$. Continuity at each face
keeps nearby data within the enlarged bounds for all the
finitely many steps. This gives existence there and joint
time and data continuity of the state. In particular the
flow domain is open. The block suprema on the union are
bounded in each sequence norm by the sum of the piece norms.
For observations on long intervals use
$1+\max(0,\log_2(1/d))$ in the denominator of $F_{5/3}$
or restrict to lengths at most one. The resulting $F_b$ is
increasing. Split any test interval at the faces and use
additivity of mass, bounding each normalized contribution
by its piece supremum. Thus all the strong output topologies
above persist on compact intervals, with weighted data
convergence required at equality.

For data of higher order $b+1,b$, iterate (10) along the
same finite partition. The lower interval is contained
in the higher one by uniqueness and persistence on every
compact subinterval. Conversely $H^b$ controls the lower
trace, including $Z$ if $b>5/3$ by the exponential gap.
Hence the maximal intervals agree. Data in all these
Sobolev orders yield a smooth spacetime graph by spatial
embedding and repeated differentiation of L33 eq:loc-solved.
Even for globally smooth data with only the stated finite
norms, every compactly cut cell trace is smooth and L27
Lemma 4 gives smoothness in that patch with the same lower
threshold. Finite restarts give local spacetime smoothness
on $I_D$. These assertions concern regularity of the graph.
They give no differentiability assertion about the data map.

If an endpoint $\tau_*$ of $I_D$ is finite and
$$
 A_r(P(\tau))+\left(\inf_z Q(P(\tau,z))\right)^{-1}
       \ \longrightarrow\ \infty                                \tag{12}
$$
fails from within, there is a sequence tending to $\tau_*$
with both a common lower norm bound and a positive common
margin. Choose one $R$ by (1). At a sequence point within
$R/2$ of the endpoint the actual state has finite height
ball and higher norm. Their sizes play no role in (1).
That single restart crosses the endpoint and agrees on
the overlap, a contradiction in either time direction.

The unrestricted $s=8/3$ construction remains open. In
particular the small graph estimate
$$
 \sum_{j\ge0}2^j\|P_jq\|_{L^2_JL^\infty_x}^2
       \stackrel{?}{\lesssim} H_{2/3}(J)^2
$$
in L25's final question under its temporary bounds has no
unweighted proof here. Neither (8) nor uniqueness with one
weighted reference supplies that input.

## Versions

Only the reviewed local modules and elementary calculations
enter the proof. L10–12 were checked as earlier leads.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L35.md) | (L35.1)–(L35.4) | F004FA6B44B4 |
| [Conventions](../notes/notation.md) | Physical slopes and spatial blocks | F19C3033D2F3 |
| [L25](../tex/counting.tex) | Lemma 1, eq:cnt-block, final question | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | Lemmas 3–4, eq:sm-small | CF0679C22C1B |
| [L29](../tex/comparison.tex) | Lemma 3, eq:cmp-tail, eq:cmp-uniform | 55FF8359763C |
| [L30](../tex/balls.tex) | Lemmas 1 and 3, eq:ball-side, eq:ball-step | 349BA2C1F077 |
| [L31](../tex/completion.tex) | Lemmas 1–3, eq:lim-time, eq:lim-tail, eq:lim-balls, §5 | 7E3A111AEA50 |
| [L33](../tex/local.tex) | Lemmas 1, 4 and 7, eq:loc-solved | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 1–4, eq:asm-small, eq:asm-tail, eq:asm-interval, eq:asm-logcell, §7.2 | A0A8C1491A0F |
| [Plane lead](L10-01-flow.md) | (F13)–(F14) | 03AA9362976A |
| [Patch lead](L11-01-patching.md) | (11)–(13), restart | D675474C02A5 |
| [Alternative lead](L11-02-comparison.md) | (4), (6)–(10) | 8E6D82704A7C |
| [Audit lead](L11-03-audit.md) | (R5)–(R9), compact intervals | 0703A29D550A |
| [Earlier theorem](L11-04-result.md) | (1)–(4), uniqueness class | 320CD7CBBEC9 |
| [Composition](L12-05-result.md) | Statement and physical reconstruction | 4FC0B284A006 |
