# A17-01 · High outputs of the vertical propagator

22 December 2026 · [Card](A17.md) · [Normal identity](A16-01-normal.md) · [A16 energy](A16-01-energy.md) · [Result](A17-01.md)

Use the smooth physical family and projections of
[A16 (1)](A16-01.md) with $s=7/4$, $r=3/4$. Define
$$
 T_a(K,U)^2=\sum_{k>K}2^{2ak}\|P_k U\|_{C_I L^2}^2,\qquad
 U_a(K,G)=\int_I T_a(K,G(t))\,dt .
$$
On a slice omit the time supremum. Only $k\ge0$ occur, so
negative thresholds include the whole norm. We claim for
$z=Z[E]$, data at any $t_0\in I$ with
$\|E\|_{\mathcal H^{r+\delta}}\le1$, $\delta>0$, $K\ge0$,
$$
 \boxed{\displaystyle
 T_r(K,dz)\lesssim_\delta
 2^{-\min(\delta,2/9)K}
 +\sum_{h=0}^K 2^{-(K-h)/4}T_s(h-C,q).} \tag{H1}
$$
$C$ is a fixed integer which can increase finitely many
times. All constants allow the enlarged bounds, fixed profiles
and $J_*$ of A16. No constant uses higher background norms.

## Products above a spatial threshold

For $C_0$ a constant plus an $X_s$ function with sum of norms
at most one, and $\|G\|_{X_r}\le1$,
$$
 T_r(K,C_0G)\lesssim T_r(K-C,G)+2^{-K/4}. \tag{H2}
$$
Telescope $S_i C_0\, S_i G$ from $i=K-5$. The first
product does not reach these outputs. Increments with $P_iG$
cost its weighted tail by the uniform supremum of the other
partial sum and the summable kernel $2^{r(k-i)}$ for
$k\le i+C$. With $P_i C_0$ use
$\|S_iG\|_{C_I L^\infty}\lesssim 2^{(3/2-r)i}$.
This costs $2^{-(s-3/2)K}$ by the same kernel. Small $K$
use [A16 (P1)](A16-01-products.md). The slice proof is
identical. Another rule used below is that multiplication
by $v$ supported in $|\xi|\le 2^{K-5}$ costs only
$\|v\|_\infty$ times the other factor's tail at $K-C$.
Indeed only indices within a fixed distance of each output
can contribute. Take time suprema per block or integrate
the slice inequality as appropriate.

Write $F=\partial q$ for the full array, $F_m=S_m F$, and
$\tau(K)=T_r(K,F)$. By the solved equation
[A14 (B1)](A14-01-background.md) and (H2),
$$
 \tau(K)\lesssim T_s(K-C,q)+2^{-K/4}. \tag{H3}
$$
Every smooth coefficient of $(q,S_m q)$ below has bounded
constant plus $X_s$ norm by (P2), uniformly for the allowed $m$.
All contractions use the physical chart. The dot on normals
is the signed ambient product.

## Input decomposition

Keep $a_*=Q^{-1/2}$, $w=a_* z=\mathcal P y$ of
[A16 (E1)–(E5)](A16-01-energy.md). To distinguish the
normalized operator from the vertical density, write
$\mathcal D=\mathfrak a^{ab}\partial_a\partial_b$,
$\mathfrak a^{ab}=\mathbf g^{ab}/\mathbf g^{00}$.
For $y_j=P_j y$, $\lambda=2^j$, $m=j+J_*$, $M=2^m$,
use $f_m=\nu-\nu(S_m q)$, $c_m=-f_m\cdot f_m/2$ and
$\mathscr B_m$ of [A16 (N2)–(N3)](A16-01-normal.md).
With $G=\mathcal D y$ we have
$$
 \begin{aligned}
 G&=-\sum_{j\ge0}\big(c_m P_j G+c_m[\mathcal D,P_j]y+
       \mathscr B_m y_j+2\mathfrak a^{ab}\partial_a c_m\partial_b y_j\big),\\
 d(w-y)&=\sum_{j\ge0}(c_m P_jdy+dc_m\, y_j).
 \end{aligned} \tag{H4}
$$
In particular the tail of the inverse of $\mathcal P$ is
never assumed. Write $\sigma=11/18$, $\omega=7/18$,
$B=1+\sum_i2^{\sigma i}\|P_i q(t)\|_\infty$ and
$Z=\sup_i2^{-\omega i}\|P_i dy(t)\|_\infty$.
We use (E1)–(E5) and [A16 (F2)](A16-01-free.md) at order $r$,
$$
 \|dy\|_{X_r}+\|dw\|_{X_r}+\|dz\|_{X_r}
 +\|B+Z\|_{L^2_I}+\|G\|_{L^1_I H^r}\lesssim1 .
$$
The $L^2$ height at $t_0$, integration of the velocity,
and the slice $L^2$ inverse of $\mathcal P$ also bound
$z,w,y$ in $X_s$ by spatial inversion off the ball.

We show
$$
 U_r(K,G)+T_r(K,d(w-y))
       \lesssim \tau(K-C)+2^{-2K/9}. \tag{H5}
$$
For $m>K-10$ sum in the full norms. The table in (E4)
with $r_0$ replaced by $r$ has $\epsilon=0$ since the
order-$r$ energy is already bounded. Its rows cost
$C\lambda^{-2/9}(B^2+BZ)$ for $j\ge1$.
For the commutator, (N4)–(N5) and (P1) give, with
$\gamma=25/16$,
$$
 \|c_m\|_{H^\gamma}\lesssim M^{-\sigma-3/16}B,\qquad
 \|c_m[\mathcal D,P_j]y\|_{H^r}
       \lesssim M^{-\sigma-3/16}\lambda^\omega B(B+Z)
$$
by (P5) at $r$. The two terms with $c_m P_j$ cost
$C M^{-7/16}$ each by (E2). For $dc_m\,y_j$ use
$\|dc_m\|_{X_r}\lesssim M^{-3/16}$ and
$\|y_j\|_{X_\gamma}\lesssim\lambda^{-3/16}$.
These bounds sum to $O(2^{-2K/9})$ since $J_*$ is fixed.
For $K\le J_*+12$ the full estimates suffice throughout.

## Remaining inputs with $m\le K-10$

All factors expressly called supported below have spatial
support in $|\xi|\le 2^{K-5}$, including the indicated
products of cutoffs. No support restriction is put on a
nonlinear coefficient. The following bounds refer to each
$j$ before summation.

* The supported factors $P_jG,P_jdy$ cost $C\lambda^{3/4}$
  in $L^1_I L^\infty$ and $C_I L^\infty$ respectively
  by Bernstein. The $X_s$ bound of $c_m$ gives a tail
  $C2^{-K}$ in order $r$. The total after summation is
  $O(2^{-K/4})$. For $dc_m\,y_j$, (H2) applied to the
  chain rule with $F,F_m$ gives
  $T_r(K-C,dc_m)\lesssim\tau(K-C')+2^{-K/4}$.
  Multiply by $\|y_j\|_{C_I L^\infty}\lesssim\lambda^{-1/4}$
  and sum. This includes the height ball.

* Since $\mathfrak a^{00}=1$, the commutator is
  $$
   \sum_{i=1}^3\sum_{b=0}^3(1+\mathbf1_{b=0})
     \left(\mathfrak a^{ib}\partial_iP_j(dy)_b
       -P_j(\mathfrak a^{ib}\partial_i(dy)_b)\right).
  $$
  The differentiated factor in
  the first term costs $C\lambda^{1+\omega}Z$ in $L^\infty$.
  The second sum costs $C\lambda^{1+\omega}(B+Z)$ there.
  Indeed insert $S_{j+2}$ on the whole commutator identity,
  use the first bound and (P5), and pay $\lambda^{3/4}$
  from $H^r$ to $L^\infty$ on the projected commutator.
  The supported factors are thus separated from $c_m\mathfrak a$
  or $c_m$, each of $H^s$ norm at most $CM^{-\sigma} B$
  by (P1), (N4)–(N5). The integrated tail sums to
  $C2^{-K}\sum_{j\le K}\lambda^{1+\omega-\sigma}
  \lesssim 2^{-2K/9}$.

* In $\mathscr B_m y_j$ expand the middle line of (N3).
  Up to smooth coefficients the three products are
  $$(\partial^2 S_m q)y_j,\qquad F_m F_m y_j,\qquad F F_m y_j .$$
  The first two are supported. For all slots,
  $$
   \|\partial^2 S_m q\|_\infty\lesssim M^{1+\omega}B .
  $$
  Indeed $\|F_m\|_\infty\lesssim M^\omega B$ by (P4).
  For two time derivatives project $\mathcal D S_m q$
  by $S_{m+2}$ and subtract the projected non-$00$ terms.
  The latter cost $CM^{1+\omega}B$ by Bernstein on $F_m$.
  The former costs $CM^{3/4+\omega}B$ by the estimate
  on $\mathcal D S_m q$ in the proof of (N7).
  For $j\ge1$ use $\|y_j\|_\infty\lesssim\lambda^{-1+\omega} Z$
  by inversion on the annulus. At $j=0$ use the bounded height.
  Thus the first two supported products cost
  $C\lambda^{2\omega}$ in $L^1_I L^\infty$ by Cauchy–Schwarz
  for the first and the uniform height supremum for the second.
  Their coefficient tails sum at cost
  $C2^{-K}\sum_{j\le K}\lambda^{2\omega}\lesssim 2^{-2K/9}$.
  For the third, $F_m y_j$ is supported and costs
  $C\lambda^{2\omega-1}$ in $L^1_I L^\infty$.
  Apply (H2) to the coefficient times $F$ and sum.

* Finally $\mathfrak a\,dc_m=-f_m\cdot H$ componentwise,
  with $H=\mathfrak a\,df_m$. Then
  $T_r(K,H)\lesssim\tau(K-C)+2^{-K/4}$ and
  $\sup_i2^{-\omega i}\|P_iH(t)\|_\infty\lesssim B(t)$
  by (H2) and (P4). On each slice,
  $$
   T_r(K,f_m H)\lesssim M^{-\sigma}B
       \big(\tau(K-C)+2^{-K/4}\big)+2^{-\sigma K}B .
  $$
  Indeed in the telescope of (H2) the $H$ increment uses
  (N5) for the lower $f_m$ sum. The $f_m$ increment at $i$
  costs $C2^{(r-s+\omega)i}B$ after taking the full
  $H^r$ norm, by the upper support and the bound for $S_iH$.
  Multiply the tail at $K-C$ by the supported $dy_j$ at
  cost $C\lambda^\omega Z$, integrate and sum.
  The first coefficient sums since $\omega-\sigma=-2/9$.
  The second gives $C2^{(\omega-\sigma)K}$.

This proves (H5), including outputs from all higher frequency
interactions and the two time slots. Only $L^1_I H^r$ tails
were used for the source.

## Free propagation and the two conversions

At the initial face $dw=a_* dz+(da_*)z$. Apply (H2) to
the bounded coefficients $a_*$ and $z\,D_q a_*$, then
subtract $d(w-y)$ by (H5). This gives
$$
 T_r(K,dy(t_0))+U_r(K,G)\lesssim
       \tau(K-C)+2^{-\min(\delta,2/9)K}.
$$
The two slice orders of [A15 (F2)](A15-01-fractional.md)
give the weighted kernel
$2^{r(k-j)}\min(1,2^{j-k})$ on the initial gradients
and on the jumps $(0,P_jG(t'))$ by [A16 (F2)](A16-01-free.md).
For $j>K$ take Young in $\ell^2$ then Minkowski in $t'$.
For each $j\le K$ the $\ell^2$ cost over $k>K$ is
$C2^{-(K-j)/4}$ times the input tail at $j-1$.
The time supremum for each output precedes the square sum,
on the appropriate side of each jump, in either direction
from $t_0$. Thus $T_r(K,dy)$ has the bound (H1) with $\tau$
in place of $T_s$, since $2/9<1/4$.
Add the correction in (H5), then use
$dz=a_*^{-1}dw+(da_*^{-1})w$ and (H2).
The fixed shifts are absorbed by increasing $C$.
Insert (H3), using $(1+K)2^{-K/4}\lesssim2^{-2K/9}$.
This proves (H1). No sharpness of the power $2/9$ is claimed.
