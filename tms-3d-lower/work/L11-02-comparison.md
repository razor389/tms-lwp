# L11-02 · Mean planes, mixed sums and comparison at the moving edge

24 December 2026 · Independent derivation for [L11](L11.md)

## Scope and scaling

Take the real data of L11 with $s>8/3$. I also test $s=8/3$
separately with the weighted hypothesis below. Write
$$
 a=s-1,\quad r=1+\gamma=\min(a,7/4),\quad
 \rho=r-3/2,\quad \vartheta=2\rho,\quad
 A_r(v)=\|v\|_{H^r}+\mathbf1_{\{r=5/3\}}Z(v),\qquad
 Z(v)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jv\|_2)_j\|_6 .
$$
Delete weighted terms throughout the strict proof.
Use $P^{\rm in}=(\phi_1,\partial_z\phi_0)$, $A_r(P^{\rm in})\le M$,
$Q(P^{\rm in})\ge q_0>0$. Allow neighbors with bounds $M+1$,
$3q_0/4$. Use the continuous slope representatives, fixed real
cutoffs and positive component norms. Constants allow these
bounds, profiles and $r$ (including its strict gap when positive).
Only higher order estimates will need $a$ beyond this.

For $R=2^{-k}\le 1/2$ set $X=(\tau,z)=(Rt,R(i+y))$ for
$i\in\mathbb Z^3$, $G=P^{\rm in}(R\,\cdot)$, $H=R^{-1}\phi_0(R\,\cdot)$,
$G_i=G(i+\cdot)$, $H_i=H(i+\cdot)$. On $B_6=B_6(0)$ choose
$$
 p_i=\fint_{B_6} G_i,\qquad h_i=\fint_{B_6} H_i,\qquad
 D_i=H_i-h_i-p_{i,\rm sp}\cdot y.
$$
For $\eta=1$ on $B_4$ smooth supported in $B_6$, extend the height
remainder by $\eta D_i$ and use compatible perturbation slopes
$$
 E_i=\eta(G_i-p_i)+(0,D_i\partial_y\eta).
 \tag{1}
$$
[L10-02 (4)–(5)](L10-02-local.md) give
$$
 |p_i-G(i)|+|h_i-H(i)|+\|D_i\|_{H^2(B_6)}
                +A_r(E_i)\lesssim R^\rho A_r(P^{\rm in}).        \tag{2}
$$
Indeed the centered bound works on any fixed larger ball by
changing the cutoff and the constant in the mean value bound.
It controls the mean slope error. Integrating the centered
gradient along radii controls the height modulo its tangent
plane, and the linear term averages to zero. One spatial
derivative of the localized slope is enough for the remaining
height term, since $H^2$ controls $A_r$ even with the weight.
No mean height is charged in (2).

Use the family $|p|\le C_r(M+1)$, $Q_p\ge q_0/2$ by embedding,
(2) and the Lipschitz bound for $Q$ on the bounded slope range.
Choose the largest such dyadic scale with
$C R^\rho(M+1)\le\epsilon$, taking $\epsilon$ small for the
margin, [L10-04](L10-04-result.md), chart transfer, restart and
(10) below. All smaller scales work too. These choices are
independent of the upper order and the frequency tails. The
common physical half length below is $T_*=R/2$.

## Sum before evolving

For a family $U_i$ in unit coordinates use
$$
 S_{b,p,w}(U)=
 \left\|\left(w_j 2^{bj}
       \left(\sum_i\|P_jU_i\|_2^2\right)^{1/2}\right)_j\right\|_p.
$$
In spacetime put the time supremum **inside** each cell norm,
denoting the result by $S^*_{b,p,w}$. Use $(b,p,w)=(a,2,1)$,
$(r,2,1)$, and at equality also $(5/3,6,\sqrt{1+j})$. For
one field omit the cell sum. Then
$$
 \|(p_i)_i\|_2\lesssim\|G\|_2,\qquad
 S_{b,p,w}(E)\lesssim_b S_{b,p,w}(G).                             \tag{3}
$$
For a bounded convex open set $\Omega$ and a scalar $f$,
$$
 \|f-\fint_\Omega f\|_{L^2(\Omega)}
 \le \sqrt{8}\operatorname{diam}(\Omega)\|\partial f\|_{L^2(\Omega)}.
 \tag{4}
$$
Indeed average over both endpoints, integrate the gradient
along the segment and use Jensen. At each parameter integrate
first in the endpoint with coefficient at least $1/2$, with
Jacobian at least $1/8$. The remaining volume cancels the
average. This works directly for our $C^1$ heights.

Apply (1) to $P_lG,P_lH$. The slopes still match. By (4),
averaging and bounded overlap of the translated $B_6$, the
$\ell^2_i L^2_y$ norm of this part of $E$ is bounded by
$C\|P_lG\|_2$. Derivatives of order $m$ cost at most
$C_m2^{ml}$ in addition, since any positive derivative on the
height uses the spatial slope. Take $m$ even and $m>b$.
Thus after $P_j$ the bound is
$C_m\min(1,2^{m(l-j)})\|P_lG\|_2$, using the first term for
$j=0$. Multiplying by $2^{bj}$ and dividing by $2^{bl}$
gives two summable geometric kernels, still summable after
the ratio $w_j/w_l\le\sqrt{1+|j-l|}$. Young proves (3),
first on finite sums and then by convergence. Averaging the
planes uses bounded overlap alone. The same linear bounds
apply to differences. In particular
$$
 \begin{aligned}
 S_{b,2,1}(G)&\lesssim_b
 B_b:=R^{-3/2}\|P^{\rm in}\|_2+
        R^{b-3/2}\|P^{\rm in}\|_{\dot H^b},\\
 Z(G)&\lesssim B_Z:=R^{-3/2}\|P^{\rm in}\|_2+
        R^{1/6}Z(P^{\rm in}) .                                    \tag{5}
 \end{aligned}
$$
The first follows by Plancherel. For the second, every $j\ge1$
is exactly the dilation of block $j+k$, while the true ball
costs $C\|G\|_2$. This proves (L11.2). Cell tails in (3)
vanish by dominated convergence in $j$, uniformly along a
converging sequence by the difference estimate.

## Physical flow and agreement

With additive constant restored, put
$$
 \phi^{(i)}(\tau,z)=R(h_i+p_i\cdot(t,y)+f_i(t,y)),\qquad
 P^{(i)}=d_X\phi^{(i)}=p_i+V_i(t,y),\quad V_i=d_{t,y}f_i .
$$
Use [L10-01 (F1)–(F4), (F13)–(F14)](L10-01-flow.md)
with $V_i(0)=E_i$, $f_i(0)=\eta D_i$. In the chart
$(t',y')=(n_p t,D_p(y+\beta_p t))$, $p=p_i$, the velocity
is $n_p^{-1}(E_{i,0}-\beta_p\cdot E_{i,\rm sp})\circ D_p^{-1}$
and $V_i=C_p^Tq\circ C_p$.
Here $0<c\le n_p\le1$, $dy'=(\det D_p)\,dy$ on slices and
$dt'=n_p\,dt$. Translation by the shift changes no block norm.
Conjugating the spatial multipliers gives uniformly finite
overlap in both directions, including the balls. Consequently
$$
 Q(P^{(i)})\ge3q_0/8,\qquad
 S^*_{b,p,w}(V)\lesssim_b S_{b,p,w}(E)
                   \quad (|t|\le 1/2).                             \tag{6}
$$
Here $p$ in the norm is the summation exponent. In fact (F2)
with the two finite chart overlaps gives the same positive
geometric convolution in each cell, with common constants.
Take $\ell^2_i$ **inside** that convolution by Minkowski,
then sum in frequency. This works on every subset of cells.

Use the open cover $|z-Ri|<2R$. At any common point the
initial ball centered at $z$ of radius $3R/2$ lies in both
trace regions of radius $4R$. By L10 physical cone comparison
the heights agree throughout its shrinking cone for either
sign of time, since both initial heights and velocities agree.
This gives a single $C^1$ graph with the actual traces and
slope, no cutoff derivative on the overlaps. Its physical flux
has vanishing distributional divergence locally, since scaling
a test integral gives the common factor $R^3$. A partition
of unity gives the global identity. Independence of extensions
and grids follows also from local uniqueness below.

## Physical synthesis and spacetime mass

Take a smooth partition $\kappa(z/R-i)$ subordinate to the
cover, for example normalize a bump positive on $B_1$ by the
sum of its translates. Sum its products with $p_i+V_i$ to
get $P=d_X\phi$. For $(u,v)=(\infty,2)$ or $(2,\infty)$ and
any physical subinterval $K$, let
$$
 N_l=\left(\sum_i\|P_l V_i\|_{L^u_{K/R} L^v_y}^2\right)^{1/2}
       +\mathbf1_{\{l=0\}}(|K|/R)^{1/u}\|(p_i)\|_2.
$$
At output $P_j$ the contribution of $l$ to $L^u_K L^v_z$
is at most
$$
 C_m R^{1/u+3/v}\min(1,2^{m(l+k-j)})N_l.                          \tag{7}
$$
Before projection, use finite overlap on each slice, then
the time supremum or integration of the sum of squares.
For $v=\infty$ bound the maximum over cells by their square
sum. Derivatives on the product cost $C_m(R^{-1}2^l)^m$
by Bernstein. Apply the uniform convolution bound of $P_j$,
or its version factoring $m$ derivatives for $j\ge1$.
Plane terms only use the compact bump. The same calculation
without summing the fields proves (7) with the $\ell^2_i$
norm of the individual projected products on the left.

After $w_j2^{bj}$ the two geometric kernels are centered
at $l+k$. Relative to $w_l2^{bl}N_l$, dilation costs
$R^{1/u+3/v-b}$, with an extra $\sqrt{1+k}$ for the weight
since $1+j\le (1+l)(1+k)(1+|j-l-k|)$. By Young, (3), (5)
and (6), for $(\infty,2)$ on the whole interval,
$$
 \begin{aligned}
 \|P\|_{X_a}
 +\left(\sum_i\|\kappa(z/R-i)P^{(i)}\|_{X_a}^2\right)^{1/2}
 &\lesssim_a R^{3/2-a} B_a,\\
 Z_{[-T_*,T_*]}(P)&\lesssim
      R^{-1/6}\sqrt{1+k}\,B_Z\quad (r=5/3).                       \tag{8}
 \end{aligned}
$$
Here $Z_J$ takes the supremum in each block as in (F4).
These imply (L11.1) and (L11.3), uniformly below the chosen
radius with the indicated low frequency price.

For $(2,\infty)$, $b=1/2$, $w=1$, the scale factor is one.
Set $h=|K|/R\le1$. By [L10-04 (1)](L10-04-result.md) on
each physical unit patch and (7),
$$
 \begin{aligned}
 \mathcal I(P,K)
 &\lesssim h\sum_i |p_i|^2+
      h^\vartheta\sum_i\|E_i\|_{H^r}^2+
      \mathbf1_{\{r=5/3\}}h\sum_i Z(E_i)^6\\
 &\lesssim h^\vartheta B_r^2+\mathbf1_{\{r=5/3\}}h B_Z^6.         \tag{9}
 \end{aligned}
$$
Indeed $\sum_i Z(E_i)^6\le S_{5/3,6,w}(E)^6$ by summing
sixth powers first and using $\ell^2_i\subset\ell^6_i$.
A proposed $\ell^2_i Z$ estimate from the mixed bound fails
numerically. Put weighted amplitude $i^{-1/2}$ at $j=2^i$
in cell $i\ge1$ and zero elsewhere. The mixed norm and the
unweighted square sum stay bounded under truncation, while
the swapped norm diverges. This test concerns norms alone.

For convergence use the bounds on omitted cells in (6)–(9)
with the corresponding tails in (3). At fixed $R$ they tend
to zero uniformly for converging inputs. On finitely many
cells use joint continuity in plane and physical perturbation
from (F14) and its tail argument. Thus (8) and
$\sup_K |K|^{-\vartheta/2}\mathcal I(P,K)^{1/2}$ are
continuous output norms for differences, requiring convergence
also in $Z$ at equality. On a bounded weighted family the
unweighted assertion in the first line of (8) needs only
ordinary Sobolev convergence by (F2)–(F3) and (F14).
Finite patch solutions are continuous in $H^a$ after spatial
cutoff, so the sum is too. Recover $\phi$ by integrating
$P_{\rm t}$ in time from $\phi_0$ for the ball and use
$\partial_z\phi=P_{\rm sp}$ on all annuli. This gives
$X_s$ for height with bound $C_s(\|P_0\phi_0\|_2+
(1+T_*)\|P\|_{X_a})$, $C H^s\cap C^1H^a$ and continuity
in the stated topology. Local uniqueness now applies in
the full class of [L10-04](L10-04-result.md) since smooth
interior multipliers preserve the slope bounds by (7).

## Arbitrary observation balls

For two data sets with the common bounds and solutions let
$W=\phi^1-\phi^0$. For $\sigma,\tau\in[-T_*,T_*]$,
$D=|\tau-\sigma|$ and any radius $L>D$ claim
$$
 \begin{aligned}
 \|d_X W(\tau)\|_{L^2(B_{L-D})}
    &\lesssim\|d_X W(\sigma)\|_{L^2(B_L)},\\
 \|W(\tau)-W(\sigma)\|_{L^2(B_{L-D})}
    &\lesssim D\|d_X W(\sigma)\|_{L^2(B_L)}.                       \tag{10}
 \end{aligned}
$$
Here both balls have the same arbitrary center. An estimate
by a sum of larger full base cells could charge data outside
$B_L$. Instead work in a fixed unit cell, using the complete
patch graphs on both times. In fact each agrees with its glued
solution throughout $B_3$ at all these times by the initial
$B_4$ agreement and cone uniqueness. Use $B$ for the rescaled
observation ball, $B^-$ for its concentric contraction by
$d=D/R\le1$, and $\Omega=B\cap B_3$. Only cells with
$B^-\cap B_1\ne\varnothing$ are needed. Write
$\Delta P$ for the full slope difference in the cell.

If $|p_i^1-p_i^0|\ge\delta$ for a small fixed $\delta$, the
perturbations in supremum norm are bounded by $\delta/4$
each by (2), (6) and embedding, after decreasing $\epsilon$.
Thus the pointwise ratio at the two times is bounded by
three. Use $B^-\cap B_1\subset\Omega$.

Otherwise write $U$ for the unit height difference at
$t=\sigma/R$, $v$ for its time derivative. To graph zero's
data at this face add the height and velocity
$$
 \big(\zeta(U-\fint_\Omega U),\ \zeta v\big),
 \qquad \zeta\in C^\infty_c(B_3),\quad\zeta|_{B_{5/2}}=1 .
$$
This is compatible, with slope size $O(\delta+\epsilon)$ in
$A_r$. For the cutoff on the slope use the single product
estimate behind (7) and (6) at the lower order. On $B_3$
the centered height is bounded by six times the supremum of
its gradient independently of the size of $\Omega$. Its
positive derivatives up to order two are controlled in
$L^2(B_3)$ by the constant slope difference and the two
perturbations in $H^1$. This pays for the derivative on
$\zeta$ even at the weighted order. First choose $\delta$
then $\epsilon$ for a new L10 flow at plane $p_i^0$.

Restart graph zero as well, which is allowed by (F4) and
local uniqueness, translating the time origin in the chart.
On $B$ the added slope has $L^2$ norm at most
$C\|\Delta P(\sigma/R)\|_{L^2(\Omega)}$ by (4).
Compare the two restarted solutions by (F13) on $B^-$.
The auxiliary slope equals graph one's on $B_{5/2-d}$ by
cone agreement after a constant translation in height.
This proves the required estimate on $B^-\cap B_1$ in both
cases. Square, restore $R^3$ and sum by the cover by $B_1$
and bounded overlap of $B_3$. The second estimate follows
by integrating the first at intermediate faces. Exhaustion
gives global $L^2$ comparison without any common plane.

## Persistence

At any interior face repeat the construction with the same
lower bounds on the new data whenever available. For higher
regularity $a'\ge a$ apply (3), (6)–(8) at $b=a'$ with
$m>a'$ in (F2), always using the original lower exponent
and threshold. This uses the higher order estimates of
[L9-04 (2)–(5)](L9-04-result.md) on the smooth approximants.
Uniqueness identifies the flows. On a compact time interval
with bounded $A_r$ and positive uniform margin a finite number
of such steps suffices. At a finite maximal endpoint no
sequence of times approaching it can have both a common
$A_r$ bound and a common positive timelike margin. Indeed a
single sufficiently late restart would cross the endpoint.
The initial height ball can be arbitrary at each restart.

The argument is conditional on the reviewed local inputs.
Its unweighted endpoint gap occurs already in the required
L10 local theorem, before summation of patches. The weighted
calculation above gives no replacement for a bound on
$\sum_j2^j\|P_jq\|_{L^2_t L^\infty_x}^2$ from unweighted
$H^{5/3}$ alone.

## Versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L11.md) | (L11.1)–(L11.3) | 0E53A9B2EAD2 |
| [Notation](../notes/notation.md) | Plane chart, spatial blocks | F19C3033D2F3 |
| [Smooth estimates](L9-04-result.md) | (2)–(5) | D3BEFDE71535 |
| [Completion](L10-01-flow.md) | (F1)–(F4), (F8)–(F14) | 03AA9362976A |
| [Local class](L10-02-local.md) | (1)–(8), cones | A57325F849BB |
| [Verdict](L10-04-result.md) | (1)–(4) | C771BAF60631 |
| [Parent comparison](../../tex/patching.tex) | eq:intersection, eq:synthesis | FDC328CD04DE |
