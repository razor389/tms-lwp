# A18-01 · First derivatives and the direct flux bound

22 December 2026 · [Fields](A18-01-fields.md) · [Test](A18-01-packet.md) · [Result](A18-01.md)

Take smooth graphs of [A17](A17-01.md) and two smooth Sobolev vertical
waves $z,w$ with $\|dz(0)\|_{H^r},\|dw(0)\|_{H^r}\le1$.
All estimates use the common $I$, positive component norms
and physical $dt,dx$. Set
$$
 s=7/4,\quad r=3/4,\quad \sigma=11/18,\quad\omega=7/18,\qquad
 Z(K)=\sup_{j\ge0}2^{-\omega j}\|P_j K(t)\|_\infty,\qquad
 B=1+\sum_{j\ge0}2^{\sigma j}\|P_j q(t)\|_\infty .
$$
Write $\partial q$ for all ordinary derivatives. We claim
$$
 \boxed{\displaystyle
 K=(\partial q,dz,dw),\qquad
 \|K\|_{X_r}+\|B+Z(K)\|_{L^2_I}\lesssim 1 .} \tag{W1}
$$
[A13 (2)](A13-01.md), [A16 (P4)](A16-01-products.md)
and [A16 (1)](A16-01.md) give all except $Z(dz),Z(dw)$.

## Two conversions

By the spatial kernel calculation of (P4) on a slice,
$$
 Z(C H)\lesssim\|C\|_\infty Z(H)+[C]_{C^\sigma}\|H\|_4 . \tag{W2}
$$
Indeed the commutator with $P_k$ costs
$C'2^{(3/4-\sigma)k}[C]_{C^\sigma}\|H\|_4$, and
$3/4-\sigma<\omega$. For $v=a_*z=\mathcal P y$ as in
[A16 (E1)–(E5)](A16-01-energy.md) use
$\|dy\|_{X_r}+\|Z(dy)\|_{L^2_I}+\|dv\|_{X_r}\lesssim1$
by those estimates and [A16 (F2)](A16-01-free.md).
With $y_j=P_j y$, $\lambda=2^j$, $m=j+J_*$, $M=2^m$,
$$
 dv=dy+\sum_j(c_m P_jdy+dc_m y_j),\qquad
 c_m=-\tfrac12 f_m\cdot f_m,\quad f_m=\nu(q)-\nu(S_m q).
$$
Here the dot is the signed ambient pairing.
By [A16 (N4)–(N5)](A16-01-normal.md),
$\sum_j\|c_mP_jdy\|_\infty\lesssim
\sum_j M^{-1/2}\lambda^\omega Z(dy)\lesssim Z(dy)$.
For the second sum, use
$\|y_j\|_\infty\lesssim\lambda^{-1/4}$ by spatial inversion
and Bernstein, and $[y_j]_{C^\sigma}\lesssim 1+Z(dy)$
by the same inversion at supremum order since
$\sigma+\omega=1$. The height ball uses (P3).
Each $dc_m y_j$ is a sum of products of $\partial q$
or $S_m\partial q$ with a coefficient $C_j$ of the form
$f_m y_j$ times a smooth function of $(q,S_mq)$. Hence
$$
 \|C_j\|_\infty\lesssim M^{-1/4}\lambda^{-1/4},\qquad
 [C_j]_{C^\sigma}\lesssim \lambda^{-1/4} B+
                                M^{-1/4}(1+Z(dy)).
$$
Use (W2), (P4) and $H^r\subset L^4$ and sum to bound
$Z(dv)\lesssim B+Z(dy)$.

By (P3), $\|v\|_\infty\lesssim1$, and
$[v]_{C^\sigma}\lesssim1+Z(dv)$ by inversion on each annulus
and summing the increments
$\min(1,2^j|h|)2^{-\sigma j}$ under translation by $h$.
Now $dz=a_*^{-1}dv+v\,d(a_*^{-1})$ is bounded in $Z$ by
(W2) again, using $d(a_*^{-1})=D_q(a_*^{-1})\partial q$.
The same proof for $w$ gives (W1). No height $L^2$ cost enters.

In particular
$$
 \|K\|_{L^3_I L^{21/4}_x}\lesssim1 . \tag{W3}
$$
On a block, interpolate $C_I L^2$ with $L^2_I L^\infty$
using weights $8/21,13/21$. The time exponent $42/13$ exceeds
three and the spatial cost is
$2^{(-8r/21+13\omega/21)j}=2^{-17j/378}$, summable to the ball.

## What the flux alone gives

Put $\rho=r-\omega=13/36$.
For the flux $R^a=D_q A^{ab}(q)[dz]\,\partial_b w$ in (I1),
$$
 \|R\|_{C_I L^2}+\|R\|_{L^2_I H^\rho}\lesssim1,\qquad
 \|dY\|_{X_{\rho-1}}\lesssim1,\qquad \rho-1=-23/36 . \tag{W4}
$$
For the first term use $L^4$ twice. Telescope $S_j dz\,S_j dw$.
In $L^2_x$ each increment costs
$C2^{-\rho j}(e_j(z)Z(dw)+e_j(w)Z(dz))$ with
$e_j(z)=2^{rj}\|P_j dz\|_{C_I L^2}$. The output kernel
$2^{\rho(k-j)}$ for $k\le j+C$ is summable, including
comparable inputs returning to the ball. Take $\ell^2$
and then $L^2_I$. The exterior coefficient multiplies
$H^\rho$ by (P1)–(P2). Using $r$ in place of $\rho$ here
would leave a factor $2^{\omega j}$. The [packet test](A18-01-packet.md)
also rules out that direct flux bound on solutions.

For clarity, apply [A17 (C5)–(C6)](A17-01-comparison.md)
with $B_{\rm v}=a_*n^{-2}$ and $\beta=\beta_{\rm sh}$.
The initial homogeneous velocity is $-B_{\rm v}^{-1}R^0(0)$,
bounded in $L^2$. The jumps in height and corrected momentum are
$$
 \left(B_{\rm v}^{-1}R^0,\ \partial_i(R^i+\beta^iR^0)\right)
                 \quad\text{in }L^1_I(H^\rho\times H^{\rho-1}).
$$
Convert to velocity by $B_{\rm v}^{-1}$ times momentum plus
$\beta^i$ times the spatial height gradient, using (P1)
and its slice dual. Apply A16 (1) at $\rho-1$ from each jump.
The moving endpoint adds $B_{\rm v}^{-1}R^0(t)$ to the velocity
in $C_I L^2\subset X_{\rho-1}$. As in (C6), take each
restricted block supremum before Minkowski in the square sum
on both time sides. This proves (W4). The sharper estimate
below uses the signed divergence of this flux.
