# L36-04b · Independent review of construction, comparison and physical restart

26 December 2026 · [Card](L36.md) · [Flow](L36-02-flow.md)
· [One scale](L36-03-restart.md)

**Assessment.** Under the fixed manuscript inputs, the passage in
L36-02 to L35 Lemma 1 is supported for finite $s>8/3$ and separately
for $s=8/3$ with $Z$ in the trace topology. I also find L36-02 (12)
and L36-03 (1)–(4) supported. I checked the manuscript interfaces,
the cone calculation and the two scale choices before reading those
drafts. I take the upstream estimates through L25 as inputs and
check which versions actually suffice. The upstream proof has a
separate review. No sharpness supplement is needed.

The first missing implication if one keeps **only** (L36.1) would be
the control of the full frame connection in L26. Further uses require
the envelopes and projected observations before positive summation.
Below I give the precise dependencies, a clarification about the two
possible orders of the restart radii, and tests of stronger claims.

## 1. Traces on the graph

Use $X=(\tau,z)$, $P=d_X\phi=(v,w)$,
$Q=1-v^2+|w|^2$, $\mathbf g=m+P\otimes P$ in physical coordinates.
Write $a=s-1$, $r=\min(a,7/4)$, $\rho=r-3/2$,
$\Delta=r-5/3$, $\vartheta=2\rho$. Take the real data of
L35 eq:fl-data and write $G=(\phi_1,\partial_z\phi_0)$.
For the spatial projections $P_l$ of L35 §1, including the ball, write $\mu_l=2^l$,
$w_l=\sqrt{1+l}$, $d_l^b(V)=\mu_l^b\|P_l V\|_2$ with the supremum
inside each block on a time interval. Use
$$
 Z(V)=\|(w_l d_l^{5/3}(V))_l\|_6,\qquad
 A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V).
$$
All sequence norms here use counting measure. Constants in the
lower trace thresholds allow only the fixed profiles and the bounded
plane family with its positive timelike margin. Algebraic changes
of chart use fixed enlargements of this family. Higher estimates
may use their orders. Norms use positive components and Lebesgue
measure unless a density is displayed.

For a plane $p$ write $Q_p=Q(p)$, and in unit physical coordinates
$(\sigma,y)$ take $(t,x)=(n_p\sigma,D_p(y+\beta_p\sigma))=C_p(\sigma,y)$
as in L34 eq:asm-chart. Then $P=p+C_p^Tq$, $q=dF$ and the
perturbation trace $E_*$ goes to $C_p^{-T}E_*\circ D_p^{-1}$.
In particular the velocity row before composition is
$n_p^{-1}(E_{*,\rm t}-\beta_p\cdot E_{*,\rm sp})$.
Here $0<c_1\le n_p\le1$, $dx=\det D_p\,dy$ on a slice and
$\xi_y=D_p^T\xi_x$. This gives finite block overlap even at zero,
and comparability of Fourier radii for the homogeneous dual norm.
The squared time integral in unit physical time costs $n_p^{-1}$.
For the chart metric, $H=\mathbf g^{-1}$, $T=-nHdt$ and
$dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho\,dt\,dx$ with
$\varrho=\sqrt{Q/Q_p}$. Neither the time normal nor the future
frame column $e_0$ is presumed to be the coordinate time vector.

On an exact smooth chart half $J$ of length at most one with
$\sup_J\|q\|_{H^r}$ sufficiently small and $\mathcal I(J)\le1$,
the following are available before imposing trace smallness.
Use either initial face $t_0$, $q_*=q(t_0)$, $e=\|q_*\|_{H^r}$,
$K\subseteq J$ closed, $h=|K|>0$ and $X_K=\mathcal I(K)$.

* L13 eq:frame-recurrence and eq:frame-normalization give
  $\|\mathbf D e_a\|_\infty\lesssim B^2$ on all slots. At input
  $l>j$ integration by parts on the projected solved time row
  costs $2^j(1+\|\partial_x q\|_3)\|q_l\|_\infty$, using the
  $L^{3/2}$ kernel on a differentiated coefficient. L16 gives
  the current and face comparison.
* L19 Lemma 3 and L25 eq:cnt-prop at optical weight $1/2$ give
  $H_\gamma(J)+W_\gamma(J)\lesssim e$, $\gamma=r-1$, and
  $c_j(K)^2\lesssim C_j^2=\sum_l2^{-|j-l|/4}d_l^r(q_*)^2$.
  Here $c_j(K)=2^{\gamma j}D_j(K)$ includes the time derivative.
  The weights $2^{-|j-l|/8}$ retain a margin $\ge1/8$.
* L24 eq:trf-goal, L25 eq:cnt-fields and eq:cnt-finite give L36-01
  (8) for entire graph entries projected **after** multiplication
  and for $G'=dZ'$ with arbitrary input support. The constants can
  be fixed at the six reciprocals $28/p_t=7,8,9,11,12,13$ and
  separately $p_t=2$. The ordinary time estimate uses $p_t$ powers
  over the pieces. The optimized count is at most
  $C(1+(2^j h)^{1/3})$. L36-01 (6)–(7) retain the excess in
  $\ell^{3/2}$ and the two-sign slope row. For the short launches
  below one needs **also** the fixed count at $k=\lfloor2j/3\rfloor$
  from L25 eq:cnt-fixed, retaining $\mathcal J_k$ before summation.

These agree with L36-02 (1)–(3). Each piece cuts the sum of full
mass, $M^2|I|/\lambda$ and $(\lambda/M)\mathcal J_k(I)$,
$M=2^k\le\lambda=2^j$. The last two costs have product
$M|I|\mathcal J_k(I)$ and $M(1+M|I|)\le2\lambda$.
This is the L24 regime, including the anchor on restrictions,
both stationary modes and the low returns. Only observations
of the original fields are summed. The mass bootstrap uses the
full series even when testing a truncated output.

## 2. Smooth lifetime and uniform comparisons

L27 Lemmas 1–3 apply before these graph bounds. In the normalized
coordinates the positive symmetrizer has blocks $-H^{00},(H^{ij})$.
For $p=(2,2,0,0)$ the physical $H^{11}$ equals $-3$, whereas the
chart inverse at zero perturbation is $m^{-1}$. The symmetric
cutoff equation at frequency $D$ has mixed curl defect
$(J_D^2-1)\partial_i v_{\rm t}$. Its energy commutator
$[J_D,\mathsf S]$ gains $D^{-1}$ against one derivative of $J_D$,
also at the outer edge. The full residual costs $C D^{-2}\|q_*\|_{H^3}$
in $L^\infty L^2$. Interpolation with the integer bounds on this
fixed data interval passes the solved system. Integration of the
time row now recovers the exact graph.

On that branch, L36-01 (1), (3), (6)–(9) give strict improvement
to half both bootstrap bounds for $e\le c\sqrt\Delta$ or, at
equality, $e+Z(q_*)\le c$. Indeed the strict excess on a half
is at most $C c^6$, and the slope bound is $Ce$. Both start at
$0,e$ respectively and vary continuously by smooth high tails.
Embedding gives $Q\ge3Q_p/4$. This works with either face.
L26 Lemmas 1–3 give the integer estimates on every existing
segment. With $V_i=\mathbf D^{i-1}\Theta$, $\Theta=Q^{-1/2}\partial q$
upward, the curl of the differentiated columns differentiates
every frame slot. The signed wave identity retains
$\mathbf{Ric}=-\Theta H\Theta$. Products of at least three
differentiated slopes of total order $m+1$ on ordered homogeneous
inputs $k\ge l\ge n\ge\cdots$ cost at most $2^{(m-1)k+l+n}$.
After the highest $L^2$ factor, the remaining sum is bounded by
$$
 C_m\sum_{k\in\mathbb Z}
 \left(\sum_{l\le k}2^{-(k-l)/2}2^{l/2}\|\dot P_l q\|_\infty\right)^2
 \lesssim_m B^2 .
$$
At $l\le0$ insert $P_0 q+P_1 q$ before $\dot P_l$.
The reverse comparison in L26 eq:hi-descent uses the invariant
ray integral of $|\partial_xq|$ and kernel reciprocal exponent
$1-1/(2m)>2/3$. Its positive powers of $\|V_m\|_2$ after normalizing
$\|\partial_x^m q\|_2=1$ avoid a smallness requirement on $C_m e$.
The face $\varrho\mathfrak j^0dx=S(T,e_0)d\mu_g$ gives
$C_m\exp(C_m\mathcal I)$ in both directions. The $H^3$ estimate
permits restart across a putative earlier end by L27 Lemma 3.
The common interval does not shrink with the smooth approximants.

For vertical $v'$ remove one fixed height constant, obtaining the
$L^6$ representative. With $a_q=Q^{-1/2}$, $A_q=a_qH$,
$Z'=a_q v'$ and $\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
signed, the vertical normal component and $\varrho a_q=Q_p^{-1/2}$
give
$$
 (\square_{\mathbf g}+\mathcal V)Z'
 =\partial_\alpha(A_q^{\alpha\beta}\partial_\beta v')=:L_qv'.
$$
The $L^3$ bounds for $d(a_q^{\pm1})$ include the solved time row.
For the two graph inputs and $Z'$ use the mixed estimates above
with base time reciprocals $(8,8,12)/28$. Add $1/28$ on the lowest
frequency and subtract it on the highest. The two graph minima
pay $(\mu h)^\Delta$ each. The powers left are $+1/12,0,-1/12$
in frequency order, with $h^\vartheta$ in time. On the scalar
ball use $L^6$ since $1/p_t\ge11/28>1/3$ there. Summing the scalar
index costs $C(1+|i-l|)2^{-|i-l|/12}$ for graph inputs $i,l$.
Thus L28 eq:jac-absorb closes with $h^\vartheta H_\gamma(K)^2$
small on the temporary regime alone. The preliminary chart
exhaustion uses speed two with positive density $2\varrho\mathfrak j^0$
augmented by $|Z'-Z'(t_0)|^2$. It places no physical cone condition.

For an increment of size $\delta'$ in a smooth convex data segment,
L29 eq:cmp-pre gives $O_{\rm pair}(\delta')$ in $H^2$ and for
the slope time derivative in $L^2$. Differentiating the entire
flux remainder, time included, costs $O_{\rm pair}((\delta')^2)$
in $L^1_t(L^2_x\cap L^{6/5}_x)$ by $L^\infty,L^3$ on the
undifferentiated factor. The vertical bound gives uniform slope
$L^2$ comparison upon summing steps and taking the mesh to zero.

For $\pi_q(v')=-A_q^{0\beta}\partial_\beta v'$ the current
$w'A_qdv'-v'A_qdw'$ has time component
$v'\pi_q(w')-w'\pi_q(v')$ and divergence $w'L_qv'-v'L_qw'$.
The integral from zero to $s_0$ is oriented, even for $s_0<0$.
The multiplier bound on $\dot H^1$ uses $L^\infty$ and spatial
gradient $L^3$ for $A_q,1/A_q^{00}$. If the initial slope
difference belongs to $\dot H^{-1}$, the chosen height increment
belongs to $L^2$ and remains there by integrating
the velocity. Hence
$\|dv'\|_{\dot H^{-1}}\simeq\|v'\|_2+\|\pi_q(v')\|_{\dot H^{-1}}$.
Launch a test increment at $s_0$ with height $f$ and velocity
$-(g_*+A_q^{0i}\partial_i f)/A_q^{00}$, prescribing momentum $g_*$.
There is room by the trace envelope, using Young on the squared
weighted blocks in $\ell^3$ at equality. Divide by the test size
and send it to zero for fixed tests before taking the two test
suprema and summing slope increments. The pair errors disappear.
No individual negative norm is required.

For output $j$ compare to the exact solution with trace
$\mathsf S_jq_*$. The input difference vanishes below $2^j$.
Negative comparison therefore saves $2^{j-l}$ from each high
input $l>j$, including on the output ball. Low inputs use order
$m>b$ on annuli and order zero on the ball. This is L36-02 (5).
For arbitrary finite $b\ge r$, telescoping the solved equation
gives the exponents $m+1-b,b-1$ in (6). The cutoff operator cost
$\max(1,\|\chi\|_\infty)$ is allowed in the smooth threshold.
At a closed threshold use a separate contractive even smooth
multiplier on every trace row as in L31 lines 294–307.
These kernels transfer uniform tails after the block suprema.
Finite blocks converge by $L^2$ comparison, then the time row
by $C H^1$ and uniform spatial convergence. The curl and subtracted
flux pass in distributions. This proves the regularity and
completion implications at the original lower order. For strong
passage of the negative comparison use the same multiplier on the
two input traces. The time derivative of the slope splits into a
spatial divergence of a continuous $L^2$ field and a continuous
$L^1\cap L^2$ term by L31 eq:lim-neg. The latter embeds into
$\dot H^{-1}$ by integrability of $|\xi|^{-2}$ on the unit ball.
Ordinary data convergence alone can miss a difference at frequency
$2^{-n}$ with $L^2$ size $2^{-n/2}$ and negative size $2^{n/2}$.

## 3. Physical cones and the competitor class

For smooth $W=\phi^1-\phi^0$ take $\mathbf g$ of the first graph
and $\mathfrak j=-S[d_XW]^\sharp T$. The harmonic coordinates give
$\square_{\mathbf g}W=(H_0-H_1)\partial^2\phi^1$, using the two
actual inverses. For $\tau=\tau_0+\epsilon t'$, $\epsilon=\pm1$,
$r'=|z-z_*|$ and $\mathfrak a=d\tau+\epsilon dr'$, the oriented
side of the shrinking ball subtracts
$\sqrt Q\,\mathfrak a(\mathfrak j)dS_z\,dt'$ in the energy balance.
The face is $\sqrt Q\,\mathfrak j^0 dz=S(T,T)d\mu_g$.
Writing $D=|\nabla r'|_g$, $A'=\mathfrak a(T)$ and
$N=-\epsilon\nabla r'/D$ gives
$$
 -H_0\mathfrak a=A'T+DN,\qquad
 (A')^2-D^2=Q^{-1}(v-\epsilon w\cdot\partial_zr')^2 .
$$
Here $A'>0$ since the physical shift has length less than one.
Thus both null squares in L30 eq:ball-side have nonnegative
coefficients. On an exact null wave with constant phase along
the side generator the transversal coefficient vanishes there.
The smooth Hessian bound suffices for agreement. For unequal
traces at plane distance below $\sqrt{2q_1}$ the segment retains
margin $q_1/2$. The centered reflection from L30 Lemma 2 costs
the initial gradient and velocity on the ball plus an arbitrarily
small error. Choose the subdivision after fixing the collar.
Comparison on a common plane costs the extension norm divided by
the number of steps, and cone agreement identifies the next
solution. Sum first, then shrink the collar. Larger plane distances
use pointwise comparison with the separation. Split durations
above one at their midpoint. The constants survive passage by L31
Lemma 2, since subtraction of each graph's own plane suffices for
convergence on every fixed ball.

For a distributional competitor only local essential $H^{5/3}$
bounds on the slope and a locally uniform positive margin on
compact subcylinders through the included faces are used. Indeed
$$
 \partial_\tau(-v/\sqrt Q,w)
   =(-\operatorname{div}_z(w/\sqrt Q),\partial_zv).
$$
The spatial chain rule gives local $L^\infty L^2$ on the right.
The inverse $v=-\pi\sqrt{1+|w|^2}/\sqrt{1+\pi^2}$ for $\pi=-v/\sqrt Q$
gives continuous $L^2$ traces, with the top bound by finite
truncations and continuity below the top by interpolation.
At any order strictly between $3/2$ and $5/3$ this gives uniform
local continuity. The averaged time differential has diagonal
entry the average of $-(1+|w|^2)Q^{-3/2}$, uniformly negative
between sufficiently close times. This gives $C^1$ into local
$L^2$, with one-sided time derivatives at faces, and the solved
row of L36-02 lines 517–521. Integration of the gradient gives
the $C^1$ height representative.

I checked the use of L32 Lemma 3 inside L33 Lemmas 6–7 separately.
For example choose $\theta=9/5$, $a_0=67/100$, $a_1=673/1000$,
$b_0=501/500$. Then $16/9<\theta<11/6$,
$2/3<a_0<a_1<3\theta/8$ and $1<b_0<3a_0/2$.
The fixed count at $k_l=\lfloor2l/3\rfloor$ gives on duration
$h\le(1+j)^{-1}$, with $X_l=\mu_l\|P_l q\|_{L^2 L^\infty}^2$,
$$
 X_l\lesssim c_l^2(1+l)(2^{-l/3}+h+\mathcal J_{k_l}),\qquad
 \mathcal J_{k_l}\lesssim\sum_n2^{-|n-k_l|/2}X_n .
$$
Below $b_0j$ the last term costs $CY/(1+l)$ plus
$C2^{-(a_0-2b_0/3)j/2}X_K$, with $Y=\max_{l\le a_0j}(1+l)X_l$.
Thus $Y\lesssim R_j(q_*)^2(1+Y)$ for L32 eq:path-window.
Above $b_0j$ the tail $(1+l)2^{-(l-j)/16}$ sums uniformly.
The resulting strict improvement controls $R_j$ and the mass.
The segment and test arguments of §2 apply to this convex ball,
using a fixed reduction to admit a test restart. No initial
$\ell^6$ weight of the competitor enters.

For a compact spatial smoothing kernel at $2^{-j}$ the velocity
defect costs $C2^{-11j/6}$ in $\dot H^{-1}$. On inputs $k\le l$,
put $m_k=\min(1,2^{k-j})$. Total derivatives of products use two
$L^4$ increments of cost $C2^{-11j/12}$ each, also sufficient for
the Taylor remainder with a gradient in $L^3$. Moving the other
derivative to the lower input leaves the $L^{6/5}$ sum
$$
 2^{11j/6}m_km_l 2^{-2k/3-7l/6}
 \le
 \begin{cases}
  2^{-(j-l)/6-(l-k)/3}& l\le j,\\
  2^{-|k-j|/3-7(l-j)/6}&l>j .
 \end{cases}
$$
Both double sums converge. The compact kernel has no low plateau.
The local distance $N_b$ of L33 eq:loc-distance measures centered
height and velocity dual to the zero boundary gradient norm.
The radial coefficients $(-10,40,-45,16)$ obey
$1+\sum_i c_i/i=0$ as well as $\sum_i c_i(-i)^k=1$ for $k=0,1,2$.
The first cancels the adjoint velocity test at the seam.
The other moments give the $H^2$ row bound through the height's
third derivatives. The $L^2,H^2$ bounds give output decay
$2^{-(l-k)_+/3-5(k-l)_+/3}$ at order $5/3$, summable with the
window ratio $\sqrt{1+|k-l|}\,2^{|k-l|/32}$.

On a small scaled cone of base radius one take $b(t')=1-2^{-j}-t'$.
The smoothed distance starts at zero by support. A common base
plane suffices since the mean varies by
$O(R^{-3/2}R R^{2/3})=O(R^{1/6})$, using L33 lines 712–734.
Only the reference needs the local weighted block supremum.
While the distance is at most $2^{-\theta j}$, the reflected
difference supplies the lower window at cost
$C\sqrt{1+j}\,2^{(8a_1/3-\theta)j}$, even on the ball.
Smoothing controls the upper window. The exact outer collar
allows negative increments of the launch time. At each fixed
target the one-sided upper derivative comparison pays the constant
once per step and gives L33 eq:loc-dualiter. Indeed the smoothed
path and that launch have identical initial values and their
derivatives differ by the restricted defect. For $b_*\le1/4$
with $b_*\log_2 C_4<11/6-\theta$ the bound
$C_4^{1+(1+j)b_*}b_*2^{-11j/6}=o(2^{-\theta j})$ excludes exit.
Pass to smaller interior balls and exhaust. All centers of small
balls inside the current base cover the next contracted base,
with one radius fixed on the compact cone. This proves agreement
through both included faces. Equal heights on the base remove
the residual constant. The quantitative bound for arbitrary
unequal data below is for two constructed solutions.

## 4. Physical assembly and the sharp modulus

Fix $R=2^{-k}\le1/2$, $x_i=Ri$, $p_i=G(x_i)$ and use the
compatible $E_i$ of L36-03 (1). Differentiating the cutoff of the
centered height is necessary for spatial curl. In L34 Lemma 2
the high input $n\ge1$ in unit variables has
$d_n^b(G(R\,\cdot))=R^{b-3/2}d_{k+n}^b(G)$. The $2^{3n/2}$
sampling cost leaves decay exponents $m_0-b,b-3/2$ for even
$m_0>b\ge r$. Below the lattice frequency, centering gains
$2^{j-k}$ at physical index $j\le k$. Interpolating the resulting
$\ell_i^\infty,\ell_i^2$ bounds with powers $2/3,1/3$ gives
$C R^\rho 2^{-(2-r)(k-j)}d_j^r(G)$ in $\ell_i^6 H_y^2$.
Thus with the lists of L36-02 lines 685–702,
$$
 \begin{aligned}
 \sup_i A_r(E_i)&\lesssim R^\rho A_r(G),\qquad
 \mathcal A_b(D)\lesssim_b R^{b-3/2}D_b(R),\\
 B_k(D)&\lesssim w_k R^{-3/2}\|G\|_2+R^{1/6} Z(G),\qquad
 T_6(D)\lesssim R Z(G)^6\quad(\Delta=0),
 \end{aligned}
$$
where $D_b(R)=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$.
These estimates on traces hold on differences at fixed radius.

When the local thresholds below hold, the weak flux changes by the
factor $R^3/\det C_p$ with $C_p$ on the flux. The slopes are
unchanged in size by scaling the height by $1/R$. The margin
on each patch is $\ge3Q_{p_i}/4$. Each patch has the local weighted
supremum by the strict gap or by propagated $Z$, also after compact
multiplication and fixed dilation. Cone agreement applies on the
overlaps $|z-x_i|<4R-|\tau|$ for $|\tau|\le R/2$ and against
the stated competitors. The bounded overlap for synthesis is used
before the spatial projection. L34 eq:asm-out has scaling
$R^{1/p_t+3/p_x-b'}$ at block order $b'>0$. This is $R^{3/2-b}$
for the slope energy and for its derivative with $b'=b-1$ and
one extra $R^{-1}$. The partition derivatives cancel in the full
sum. The time row includes $n_p\partial_t+D_p\beta_p\cdot\partial_x$.
For the weighted energy apply L36-02 (5) **as written**, already
squared, then sum over the cells inside $\ell^3_l$.
The height ball follows by velocity integration, the annuli by
$\mu_j\|P_j\phi\|_2\le2\|P_jP_{\rm sp}\|_2$.

For mass the scaling at $(p_t,p_x,b')=(2,\infty,1/2)$ is one.
Let $d=|K|$, $H_*=d/R$, $h_i=n_{p_i}H_*$. L34 eq:asm-interval
costs $C H_*\sum_{i\in D}|p_i|^2$ plus the cell masses with
$n_{p_i}^{-1}$ inside the sum. At equality keep L36-01 (9),
which is L36-02 (7) on a half. With $g_*(y)=y^{-1/3}\log(1+y)$,
$C_{il}$ the envelope of the incoming chart trace $v_i$ and
$X_i^*=h_i^{-1/3}\mathcal I(q^{(i)},n_{p_i}K/R)$, it gives
$
 X_i^*\le C\sum_l g_*(2^l h_i) C_{il}^2+
       C h_i^{2/9}(X_i^*)^{2/3} Z(v_i)^2 .
$
By Young the last term is at most
$X_i^*/2+C' h_i^{2/3}Z(v_i)^6$.
Sum first in $i$, since
$\sup_l w_{k+l}^2\sum_{i\in D} C_{il}^2\lesssim B_k(D)^2$.
With $L_*=\log_2(1/H_*)$,
$(1+k+L_*)g_*(2^l h_i)/(1+k+l)$ is at most
$C(1+|l-L_*|)^2 2^{-|l-L_*|/3}$. The plane term uses
$H_*^{2/3}(1+k+L_*)\lesssim1+k$. This gives precisely
$$
 \mathcal I(\mathcal T_R^D(p+U),K)\lesssim
 \frac{H_*^{1/3}}{1+k+L_*} B_k(D)^2+H_* T_6(D).
$$
Split a crossing interval at zero and add masses. The logarithm
uses $k+L_*=\log_2(1/d)$, including on short restrictions.
For frequency tails on one chart use the unabsorbed inequality
with a restricted output set, the full $X_i^*$ in the excess,
and the corresponding restricted $\ell^6$ norm of $(w_l C_{il})$.
The factor $(1+\log_2(1/h_i))h_i^{2/9}$ is bounded.
For $5/3<b<2$ L35 eq:fl-count uses the bounded multiplier
$y^{-(2b-3)}(1+y^{1/3})\log(1+y)$ at fixed $b$ and input kernel
exponents $2-b,b-1$. For $b\ge2$ Bernstein gives the order two
squared energy times length. Thus uniform tails survive division
by the respective $F_b(d)$ of L35 eq:fl-mass.

## 5. Changing planes, arbitrary balls and the two radii

Fix $\|G\|_\infty\le A$, $Q(G)\ge q_0>0$ and take the planes in
$|p|\le A+1$, $Q_p\ge q_0/2$, allowing L30's additional segment
margin. Put $\epsilon=\sqrt\Delta$ for $\Delta>0$, $\epsilon=1$
at equality. L31 eq:lim-small, eq:lim-comparison and eq:lim-balls
apply on this family with physical threshold $c_*\epsilon$.
At the lower order the physical perturbation norm propagates by a
constant $C_*\ge1$ independent of $r$. This follows by the chart
bounds and L31 eq:lim-regularity including $Z$. Choose
$\sup_i A_r(E_i)\le c\epsilon$ with $2C_*^2c\le c_*$ and the
additional comparison reserve below. No global smallness enters.

For two planes use the path $U(p,E)(s)$ as perturbation trace
at $p'$ and launch toward one fixed time $\sigma$ on that plane.
The solved matrices have denominator $1+|w|^2$, smooth across
any bounded segment between the two slopes. The defect has size
$\lesssim |p-p'|\|E\|_{H^1}$ in $L^2$ by (5) of L36-02 at order
one. L33 Lemma 7 identifies each genuine restart. Apply L31
comparison on the remaining interval and differentiate only the
path and the solution at their common starting value. The upper
right derivative argument gives
$$
 \|U(p',E')(\sigma)-U(p,E)(\sigma)\|_2
 \lesssim\|E'-E\|_2+|\sigma|\,|p'-p|\|E\|_{H^1}
$$
for either sign of $\sigma$. The two full slopes can have infinite
global difference. For continuity use this estimate on finite
cell lists, the uniform frequency tails above and Bernstein on
finitely many blocks with $d/F_b(d)$ bounded. For the omitted
cells the three lists of §4 tend to zero uniformly on convergent
sequences by the linear trace bounds. Fixed $R$ suffices on a
neighborhood by the reserve and Sobolev embedding. Translation in
time preserves the tail bounds since interval lengths are unchanged.

For an arbitrary physical observation ball rescale it to $B$ in
each cell. Its contracted ball $B^-$ loses $d'=|\tau-\sigma'|/R\le1$
for physical faces $\sigma',\tau$. If the planes differ by at
least $\delta=c_2\epsilon$, require
$2C_{\rm emb} C_* c\le c_2/4$ for pointwise comparison to the
separation. Otherwise subtract one common plane, center each
initial unit height over $\Omega=B\cap B_{13/4}$ and cut off
inside $B_{13/4}$ with plateau $B_3$. The cutoff derivative
times the centered height costs $H^2$ by the gradient supremum
and local $H^1$ gradient norm. Choose $c_2$ then $c$ so
$C_\eta(c_2+2C_*c)\le c_*$ with the fixed cutoff constant.
For the height difference the variance identity on $\Omega$
costs at most $(\operatorname{diam}\Omega)^2\int_0^{1/2}(1-t)^{-3}dt$
times its squared gradient norm. Convexity and exchanging the two
endpoints give this bound even as the intersection thins. Thus
the auxiliary slope difference on $B$ costs the original on
$\Omega$. L31 compares on $B^-$ and L33 identifies the targets
on $B_{3-d'}\supseteq B_2$. Restore $R^{3/2}$ on both sides and
sum squares by bounded overlap. Integrating the physical velocity
at the same points in the final ball gives the factor of elapsed
time in the second inequality. The constants use only the family
and profiles.

For a strict gap the enlarged radius has the exact cost in L36-03
(3). The ratio of the excess to the quadratic term for nonzero
$e_i=\|v_i\|_{H^r}$ is
$$
 \Delta^{-3}e_i^4 h_i^{1+6\Delta-\vartheta}
 \le C c^4 \Delta^{-1} H_*^{\,2/3+4\Delta}.
$$
Hence $H_*\le\Delta^{3/(2+12\Delta)}$ restores a uniform quadratic
constant, also available for all lengths at threshold
$c\Delta^{3/4}$. The gap-dependent cost suffices for L35
eq:fl-flow. L25 lines 623–698 defeat removal of this loss from
the scalar positive estimates alone.

For $M\ge A_r(G)$ the largest dyadic $R_M\le1/2$ satisfying
$R_M^\rho M\le c'\epsilon$ is comparable to
$\min(1,(\epsilon/M)^{1/\rho})$ for $M>0$, with constants
depending only on $A,q_0$ and profiles since $4\le1/\rho\le6$.
For $M=0$ use $1/2$. This proves L36-02 (12). In L36-03
lines 191–192 restriction from this slab applies when $R\le R_M$.
For a locally admissible $R>R_M$ apply §4 directly at $R$.
Indeed $D_b(R)\le D_b(R_M)$, $w_k R^{-5/3}\le w_{k_M}R_M^{-5/3}$
with $R_M=2^{-k_M}$, and for $0<d\le R$
$$
 F_b(d/R)/F_b(d)\le
 \begin{cases}
 R_M^{-1/3}(1+k_M)&b=5/3,\\
 R_M^{-\min(2b-3,1)}&b>5/3 .
 \end{cases}
$$
Thus the observation constants may use these global bounds even
in this order of radii. No monotonicity of the sampled $L_R(G)$
is assumed. For L35 take $A=C M$ by the uniform lower embedding.

On compact intervals the lower norm and inverse margin are bounded
by state continuity, including $Z$ by finite blocks and uniform
tails. Restart on a finite mesh in either direction. Equal slopes
and heights give matching flux traces and the flow law. Step masses
add and $F_b$ is increasing, so continuity passes to the compact
interval. The same mesh works at all higher finite orders by the
original lower threshold in §§2 and 4. A higher topology embeds
into any lower one used here, including weighted equality by the
strict gap. This gives identical maximal intervals. A bounded
subsequence of the lower norm plus inverse margin at a finite end
would give restarts crossing it.

At any time at distance $0<d<1/8$ from a finite end, with the
separate pointwise bounds $A,q_0$, take the unique dyadic
$2d<R\le4d$. If all the compatible cutoff perturbations obeyed
$A_r(E_i)\le c\epsilon$ at that time, the two-sided interval of
half length $R/2>d$ would extend the maximal graph. Thus some
cell supported within radius $8R\le32d$ fails the test. The first
trace bound of §4 gives $d^\rho A_r(P(\tau))\gtrsim_{A,q_0}\epsilon$.
This verifies L36-03 (4). L36-02 lines 939–952 give the global
bound also for $d<1/4$ by the dyadic cap. The centers can vary.

## 6. Concentration tests and limits

Take zero height and velocity
$\alpha 2^{-j/6}\psi(2^j(z-Ri))$ with $\psi$ real smooth nonzero,
supported in $1/4<|z|<1/2$, $j\ge2k+1$ and $\alpha$ small.
The data are compatible, $Q\ge1/2$, the sample vanishes and the
bump lies inside the plateau. Its global $H^{5/3}$ norm is
$O(\alpha)$ and $Z(G)\simeq\alpha w_j$. In the indicated cell
$d_{j-k}^{5/3}(E_i)=c_\psi\alpha R^{1/6}$ by scaling. Here
$c_\psi>0$ since the annular multiplier equals one at radius one
and the Fourier transform of the bump is analytic. The upper
weighted estimate follows by $L^2$ below the input scale and four
derivatives above. Thus arbitrarily high inputs prevent adding
a factor tending to zero with $k$ to the bound
$Z(E_i)\lesssim R^{1/6}Z(G)$, even with $\alpha$ divided by $w_j$.
With fixed small $\alpha$ they disprove bounding this cell weight
by the unweighted norm at fixed $R$.

For fixed $k$ add such bumps at $i_m=(20m,0,0)$,
$j_m=2k+m$, $\alpha_m=\delta m^{-1/3}/w_{j_m}$, $m\ge1$.
The weighted block sequence is bounded by a summable convolution
on $(\delta m^{-1/3})_m\in\ell^6$, hence $Z(G)<\infty$ and
$\|G\|_{H^{5/3}}\lesssim Z(G)$ by $\sum_lw_l^{-3}<\infty$.
The supports are disjoint and the common positive margin holds.
But $\sum_i Z(E_i)^2\gtrsim\delta^2 R^{1/3}\sum_m m^{-2/3}=\infty$.
This tests the precise summation order in §4. Finite truncations
already exclude a uniform exchanged sum on smooth traces.

The first unavailable mass bound for the unweighted endpoint
by this proof is $\mathcal I(K)\lesssim h^{1/3}\|q_*\|_{H^{5/3}}^2$
on general small exact smooth graphs under the temporary bounds.
These trace tests do not disprove that graph estimate. Even such
a bound by itself would leave the reference condition of L33
Lemma 7 to be justified or replaced.

## Inputs checked

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [L36](L36.md) | Second calculation and version table | C6002FF74329 |
| [Conventions](../notes/notation.md) | Graph, frames and blocks | F19C3033D2F3 |
| [L36-01](L36-01-mass.md) | (1), (3), (6)–(9), 642–660 | 9B240F6BB957 |
| [L36-02](L36-02-flow.md) | §§1–9, particularly (2)–(12) | DC1C12A0563F |
| [L36-03](L36-03-restart.md) | (1)–(4), 74–95, 135–227 | 0D0AB56EA4CB |
| [L13](../tex/frame.tex) | Lemma 1, 229–257, 277–352 | B24472725A08 |
| [L16](../tex/current.tex) | Lemmas 1–2, eq:cur-div, eq:cur-speed | 726E074326D3 |
| [L19](../tex/propagation.tex) | Lemma 3, eq:pr-after | 38C7D1A39BB5 |
| [L24](../tex/transfer.tex) | 76–125, 792–809 | CD946C94DD26 |
| [L25](../tex/counting.tex) | Lemmas 1–3, 124–188, 231–345, 405–477, §6 | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | Lemmas 1–3, eq:hi-slot, eq:hi-descent, §7 | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | Lemmas 1–4, 252–328, 418–464, 582–641 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | Lemmas 1–3, eq:jac-kernel, eq:jac-increment | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | Lemmas 1–3, 129–233, 259–373, 401–460 | 55FF8359763C |
| [L30](../tex/balls.tex) | Lemmas 1–3, eq:ball-side, eq:ball-collar, eq:ball-step | 349BA2C1F077 |
| [L31](../tex/completion.tex) | Lemmas 1–3, eq:lim-time, eq:lim-tail, 294–471 | 7E3A111AEA50 |
| [L32](../tex/uniqueness.tex) | Lemma 3, 455–666, §6 | 6963A4D21C4D |
| [L33](../tex/local.tex) | Lemmas 1–3, 5–7, 529–842 | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 1–4, 148–266, 312–342, 344–713 | A0A8C1491A0F |
| [L35](../tex/flow.tex) | Lemmas 1–3, §§4–5 and 7 | 7D2DE3FFE08C |
