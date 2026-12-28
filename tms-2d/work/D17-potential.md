# D17c · Estimating the potential

22 December 2026 · [Statement](D17-geometry.md) · [Second form](D13-dispersion.md) · [Spatial sums](D16-blocks.md)

## 1. Spatial outputs of the second fundamental form

Keep D17a §1 with $1/3\le\sigma\le1/2$. Use positive
coordinate norms for $\Theta$, including all time entries.
For $\lambda=2^j$, $j\ge0$, set
$$
 d_j=\lambda^\sigma\sup_J\|P_j\Theta\|_2+
     h^{-1/12}\lambda^{\sigma-5/6}
                        \|P_j\Theta\|_{L^4_K L^\infty_x}.
$$
By D13a (1), $\|d\|_{\ell^2}\lesssim\varepsilon_\sigma$.
With $0\le\theta\le1/2$, $r=2/(1-\theta)$, $2\le p\le\infty$
and $1/p\ge\theta/4$, we have
$$
 \|P_j\Theta\|_{L^p_K L^r_x}\lesssim d_j
 \min\left(h^{1/p}\lambda^{\theta-\sigma},
           h^{1/p-\theta/6}\lambda^{5\theta/6-\sigma}\right).
 \tag{1}
$$
The first branch alone holds for every $2\le p\le\infty$
by Bernstein in two space dimensions. Only the second
branch requires $1/p\ge\theta/4$.
For the second interpolate the two output norms with
weight $\theta$ on $L^4_K L^\infty$. Embedding in time
costs $h^{1/p-\theta/4}$ and the fourth norm contributes
$h^{\theta/12}$. When $\theta=0$ just use the first term.
Both estimates include the ball.

For $5\theta/6\le\sigma\le\theta$ use the first bound
at $\lambda h\le1$ and the second at $\lambda h>1$.
D16b (1)–(2) give
$$
 \|\Theta\|_{L^p_K L^r_x}
       \lesssim h^{1/p+\sigma-\theta}\varepsilon_\sigma .
 \tag{2}
$$
Indeed the two remaining factors
$(\lambda h)^{\theta-\sigma}$ and
$(\lambda h)^{5\theta/6-\sigma}$ are at most one.
The square sum follows by applying the spatial inequality
before Minkowski in $L^{p/2}$, also for the supremum.
No summation in $\ell^1$ is needed at equality. In particular
$$
 \|\Theta\|_{L^{10}_K L^{10/3}_x}\lesssim
          h^{1/30}\varepsilon . \tag{3}
$$

## 2. Two spacetime pairs

For $R,O$ chosen separately from $S,S_0$ write
$R=L^{p_R}_K L^{b_R}_x$ and similarly for $O$.
Set $\alpha_R=1/p_R+2/b_R-1/2$, so
$\alpha_S=1/20$, $\alpha_{S_0}=3/56$. A prime denotes
the dual exponents. The endpoint estimate is
$$
\begin{aligned}
 h^{1/20}\|\varrho\mathcal V z\|_{S'}
 &\lesssim h^{1/20+1/2}\|\Theta\|_{L^{10}_K L^{10/3}_x}^2\|z\|_S\\
 &\lesssim h^{2/3}\varepsilon^2\,h^{-1/20}\|z\|_S .
\end{aligned} \tag{4}
$$
Indeed $2(3/10)+1/5=4/5$ in space and
$17/20-2/10-3/20=1/2$ in time. We used (3) and
$|\varrho\mathcal V|\lesssim|\Theta|^2$. There is no
projection on the product. The estimate includes returns
to the ball from any combination of high inputs.

More generally take
$$
 \theta=1/b_R+1/b_O,\qquad r=2/(1-\theta),\qquad p=4/\theta.
$$
For $5\theta/6\le\sigma\le\theta$,
$$
 h^{\alpha_R}\|\varrho\mathcal V z\|_{R'}
 \lesssim h^{2\sigma}\varepsilon_\sigma^2 h^{-\alpha_O}\|z\|_O .
 \tag{5}
$$
Indeed $2/r+1/b_O=1-1/b_R$ and
$\ell=1-1/p_R-1/p_O-2/p\ge0$. The total power from
Hölder and (2), with both wave weights, is
$$
 \alpha_R+\alpha_O+\ell+2(1/p+\sigma-\theta)=2\sigma .
$$
Here are the three lower endpoints of this calculation.
$$
 \begin{array}{c|ccc}
 (R,O)&\theta&r&5\theta/6\\ \hline
 (S,S)&2/5&10/3&1/3\\
 (S,S_0),\ (S_0,S)&29/70&140/41&29/84\\
 (S_0,S_0)&3/7&7/2&5/14
 \end{array}
$$
For the last line one may lower $p=28/3$ to $8$ in (2).
At $\sigma=1/3$ the high power in (1) for that line is
$1/42$. The first line avoids this loss and still gives
both output norms by the scalar estimate.

## 3. A bound up to slope order three halves

To pass beyond $\sigma=2/5$ in the error estimate, split
the second form itself. There is no need to change the
wave norms. Write
$$
 \Theta_l=\sum_{2^j h\le1}P_j\Theta,\qquad
 \Theta_u=\Theta-\Theta_l,\qquad
 M=h^{1/2}\|\Theta_l\|_{L^\infty_K L^4_x}
      +h^{3/10}\|\Theta_u\|_{L^{10}_K L^{10/3}_x}.
$$
For the entire range $1/3\le\sigma\le1/2$,
$$
 M\lesssim h^\sigma\varepsilon_\sigma . \tag{6}
$$
Use the first branch of (1) with $\theta=1/2$ on the
lower outputs and the second with $\theta=2/5$ on the
upper outputs. The weights on $d_j$ after multiplication
by the time powers in $M$ are respectively
$$
 h^\sigma(\lambda h)^{1/2-\sigma},\qquad
 h^\sigma(\lambda h)^{1/3-\sigma}.
$$
Sum squares as in §1.

Define the sum norm of density sources
$$
 \|G\|_{\mathcal N_K}
  =\inf_{G=G_1+G_2}\left(
  \|G_1\|_{L^1_K L^{4/3}_x}+h^{1/20}\|G_2\|_{S'}\right).
$$
The point of (6) is the pair of bounds
$$
 \|\Theta z\|_{L^2_{t,x}}\lesssim M\mathcal X_K(z),
 \qquad \|\Theta F_1\|_{\mathcal N_K}
                      \lesssim M\|F_1\|_{L^2_{t,x}} . \tag{7}
$$
Here $F_1$ is an arbitrary scalar or array, with products
taken componentwise or by bounded contractions. For lower
outputs use $\sup_K\|z\|_4\lesssim\mathcal X_K(z)$ and
Cauchy–Schwarz in time in the second inequality. For
upper outputs the first product gains
$h^{1/2-1/10-3/20}h^{1/20}=h^{3/10}$.
The second gains $h^{1/20}h^{17/20-1/10-1/2}=h^{3/10}$.
The spatial reciprocals are $3/10+1/5=1/2$ and
$3/10+1/2=4/5$.

Apply the second estimate to $F_1=\varrho\Theta^{\alpha\beta}z$
and the first to the lower-index tensor. Thus
$$
 \|\varrho\mathcal V z\|_{\mathcal N_K}
      \lesssim M^2\mathcal X_K(z)
      \lesssim h^{2\sigma}\varepsilon_\sigma^2\mathcal X_K(z) .
 \tag{8}
$$
This treats the two cross terms as well as both equal
ranges. All raising of indices is outside the spatial
projection estimates. Only the undifferentiated metric
and density enter the contractions.
