# D24d · Stability on the small perturbation ball

23 December 2026 · [Recovery](D15-average.md) · [Propagation](D16-blocks.md) · [Jacobi field](D17-geometry.md) · [Smooth paths](D18-derivative.md)

## 1. The scalar estimate without an input derivative

Take a free smooth Sobolev wave $z$ on the exact graph.
On a slab $I$ of D24b (1), write $Z_I=\sup_I\|z\|_2$.
D15a §§2–4 and D15c give
$$
                  \mathcal N_I(Q_\lambda z)\lesssim Z_I .
 \tag{1}
$$
Use Bernstein if $|I|\lesssim r$. Otherwise take the
projected chord of D24b §4, now written
$r\vartheta=\pi(X(R')-X(P_*))$ with $\pi$ the projection
in the partial orthonormal frame at $P_*$. Use the form
with entries $\int r^{-3} K_a(\vartheta) z(R')\,dV_{\mathbf g}(R')$
in the full coframe, $K_a=\partial_a K$. The symmetric
Hessian cancels from the curl. For the divergence use
$$
 r^2\square_{\mathbf g,R'}K
     =(m^{ab}-(\pi\nu)^a(\pi\nu)^b)K_{ab}
$$
and integrate by parts onto the free wave. D15a (6)–(10)
bound the errors in $L^1_tL^2_x$ by $C_K m_I Z_I$.
Thus D24b (6) applies without knowing $\partial_t z$ in
an input norm.

Use $K=\eta^{-1}k(\iota\vartheta^0/\eta)\psi_0(\vartheta_{\rm sp})$
with signed $k$ in $(1,2)$, $\int k=1$, $\int s k(s)\,ds=0$.
D15c §§2–3 commute
the output before flattening this average. In
$\partial_\alpha\partial_\beta(\varrho H_q^{\alpha\beta}z)=0$
the two time moments remove the velocity trace. With
$Y=\mathcal N_I(Q_\lambda z)$ the result is
$Y\le C_\eta Z_I+(C\eta+C_\eta E)Y$.
Choose this independent $\eta$ small, then reduce the
slope threshold. Since $Y$ is finite, this proves (1).

## 2. Free propagation at two orders

On any closed $K$ of length $0<h\le1$ use
$Z_z=(z,\pi_z)$ with $\pi_z=-\varrho H_q^{0\beta}\partial_\beta z$.
Take the smooth graph in D24c on either half, or restrict
to $K$ across zero. In the latter case (5) there holds
on $K$ by splitting at zero with a fixed factor. D16a §§2–4
construct free evolution $U(t,s)$ on smooth data. The
current of $dz$ and time integration of the height give
order one. Conservation of
$\Omega(Z_z,Z_y)=\int(z\pi_y-\pi_z y)\,dx$ gives order zero
by duality, with the momentum in $H^{-1}$.

For $s_0\in K$, $D=Z_z(s_0)$ and $b=0,1$, use (1) and
D24b (6) on $dz$ respectively. In the second case invert
a spatial derivative at the output. Count as in D24c (4).
D16b (3)–(5) give
$$
\begin{aligned}
 &\sup_K\|P_j Z_z\|_{\mathcal H^{1/2}}
    +\lambda^{-1/3}M_j(K)^{-1}\|P_jz\|_{L^4_KL^\infty_x}\\
 &\qquad\lesssim\lambda^{1/2-b}\|D\|_{\mathcal H^b}.
\end{aligned} \tag{2}
$$
Here $\lambda=2^j$, $M_0=h^{1/4}$ by Bernstein.
For canonical input $P_kD$ take the better of the two
orders. The factor on $\|P_kD\|_{\mathcal H^{1/2}}$ is
$2^{-|j-k|/2}$, including low returns.

Interpolation in D16b (6)–(7) gives the costs
$M_j^{3/5}\lesssim h^{1/20}$ in $S$ and
$\lambda^{-1/84}M_j^{1/2}\lesssim h^{3/56}$ in $S_0$.
For the latter use Bernstein from $4$ to $14/3$ and split
at $\lambda=h^{-1}$. D16b (1)–(2) sums spatial outputs
by a square sum with the time norms inside. No annulus
invariance of the evolution is assumed.

## 3. An oriented forcing estimate

Write
$$
 \mathcal X_K(z)=\sup_K\|Z_z\|_{\mathcal H^{1/2}}
     +h^{-1/20}\|z\|_{S(K)}+h^{-3/56}\|z\|_{S_0(K)} .
$$
Only one dual source space is needed. For
$G=\varrho\square_{\mathbf g}z$, the momentum equation has
source $-G$. On a fixed smooth graph,
$$
 \mathcal X_K(z)\lesssim
       \|Z_z(s_0)\|_{\mathcal H^{1/2}}+h^{1/20}\|G\|_{S'(K)} .
 \tag{3}
$$
Here $S'=L^{20/17}L^{5/4}$. To see this directly from §2,
for measurable $A\subset K$ take the state
$D_A=\int_A U(s_0,t)(0,-G(t))\,dt$ first on smooth sources.
By D16c (2)–(3), pairing it with $Y$ by $\Omega$ integrates
$G$ against the free height from $Y$. Thus
$\|D_A\|_{\mathcal H^{1/2}}\lesssim h^{1/20}\|\mathbf1_A G\|_{S'}$.
For $G\in S'$ this duality defines the state even though
the spatial embedding alone gives only $G(t)\in H^{-3/5}$
almost everywhere.

Use the bisection in D16c §2 on each side of $s_0$ with
the full $G$ in place of $G_k$. Give equal weight to
normalized length and normalized $\|G(t)\|_{5/4}^{20/17}dt$.
Skip zero sides. On the second child propagate the state
from the first, with minus sign on the backward side.
Restrict both entries of the state to each target without
differentiating indicators. At depth $l$ on either side
there are $2^l$ disjoint targets. Use the
maximum for traces and the time exponents $20/3,8$ for
heights. With the same weights on $K$, the level costs
at most
$$
 C\,2^{l(3/20-17/20)}h^{1/20}\|G\|_{S'} .
$$
The last partial source has uniformly vanishing trace
cost by the estimate for $D_A$. This identifies the sum
in distributions and proves (3), with completion by
density at fixed metric. The frequency refinement of D16c
is optional here.

## 4. Integration of the vertical variation

On one fixed plane let $v$ vary the height, $a=a_q$, $w=av$.
D17a (2)–(5) give
$$
 \partial_\alpha(\varrho a^2 H_q^{\alpha\beta}\partial_\beta v)
 =\varrho a(\square_{\mathbf g}+\mathcal V)w,\qquad
 \mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}.
 \tag{4}
$$
The potential is signed. With $\pi_v^V=a^2\pi_v$,
$\pi_w=a^{-1}\pi_v^V+v\pi_a$, where
$\pi_z=\sqrt{\det g}\,n^{-1}(\partial_t-\beta^i\partial_i)z$.
D17b (2)–(4) give two-way ordinary trace bounds at $1/2$.
Use $L^\infty$ and gradient in $L^3$ for multipliers on
$H^{\pm1/2}$ and $\|v\pi_a\|_{H^{-1/2}}\lesssim\|v\|_4\|\pi_a\|_2$.

D24c (2), (4)–(5) and interpolation with weight $2/5$
on $L^4L^\infty$ give
$\|\Theta\|_{L^{10}_K L^{10/3}}\lesssim h^{1/30}E_0$
as in D17c (3). In (3) the homogeneous variation has
$G=-\varrho\mathcal V w$. Hölder has spatial sum $4/5$
and time slack $1/2$, so
$$
 h^{1/20}\|G\|_{S'}\lesssim
 h^{1/20+1/2+2/30+1/20}E_0^2\mathcal X_K(w).
$$
Absorb by one fixed reduction. Use each half from zero
for traces, then any $K$ from a trace in $K$.

Interpolate the ordinary data on a straight segment in the
small slope ball. D17d §2 and D18a (4)–(8), D18b §§1–2
justify differentiation on this fixed smooth segment.
At $m=2$, order six in D24c (6) suffices for the difference
quotient limit. Integrate $v$ with ordinary data $\Delta D$
as in D18b §3. Uniformly for $K\subset[-1,1]$, $0<h=|K|\le1$,
$$
\begin{aligned}
 &\sup_{[-1,1]}\|\Delta F[t]\|_{\mathcal H^{1/2}}
                       +h^{-1/20}\|\Delta F\|_{S(K)}\\
 &\qquad+h^{-3/56}\|\Delta F\|_{S_0(K)}
             \lesssim\|\Delta D\|_{\mathcal H^{1/2}} .
\end{aligned} \tag{5}
$$
