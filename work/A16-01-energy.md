# A16-01 · Vertical energy at order three quarters

22 December 2026 · [Free waves](A16-01-free.md) · [Products](A16-01-products.md) · [Normal](A16-01-normal.md) · [Comparison](A16-01-pairs.md) · [Result](A16-01.md)

Let $z$ be a smooth Sobolev vertical wave on a smooth
physical graph as in (C1), with data at any $t_0\in I$.
Set $a_*=Q^{-1/2}$ and $w=a_*z$. By [A14 (V2)](A14-01-variation.md),
$$
 \mathcal L^\phi z=\partial_a(a_*\mathbf g^{ab}\partial_b z)=0,
 \qquad (D+V)w=0,\qquad
 D=(\mathbf g^{00})^{-1}\square_{\mathbf g},\quad
 V=(\mathbf g^{00})^{-1}\mathcal V .
$$
Both normalizations include the shift. Keep $s=7/4$, $r=3/4$,
$\epsilon=1/128$, $r_0=r-\epsilon$, $\gamma=25/16$,
$\sigma=11/18$, $\omega=7/18$.
We prove
$$
 \boxed{\displaystyle
 \|dz\|_{X_l(I)}+\|dw\|_{X_l(I)}
       \lesssim\|dz(t_0)\|_{H^l},\qquad l=r_0,r .} \tag{E1}
$$
The key additional fact for the dual endpoint is a bound on
the error in order $r$ by the initial order $r_0$.

## Invertible change of unknown

For a fixed large integer $J_*$ put $m=j+J_*$, $\lambda=2^j$,
$M=2^m$ in each summand. Using (N2) define
$$
 \mathcal P y=\sum_{j\ge0}h_{j+J_*}P_j y
      =y+\sum_{j\ge0}c_{j+J_*}P_j y .
$$
The coefficients depend on the background and on the **input**
block of $y$. No support is imposed on them.
By (N4) and (P1) we have
$$
 \begin{aligned}
 \|(\mathcal P-1)F\|_{H^r}&\lesssim
      2^{-7J_*/16}\|F\|_{H^r},\\
 \|d(\mathcal P-1)y\|_{\mathsf H^r}
   &\lesssim 2^{-3J_*/16}\|dy\|_{\mathsf H^{r_0}} .
 \end{aligned} \tag{E2}
$$
Here $\mathsf H^l$ denotes the slice $H^l$ or path $X_l(K)$
as in (P1). For the second bound the derivative on $y$
costs $C M^{-7/16}\lambda^\epsilon\|dy\|_{\mathsf H^{r_0}}$
at $j$ by finite overlap. The other term costs at most
$C M^{-3/16}\|dy\|_{\mathsf H^{r_0}}$ by (P3), using
$\|P_jy\|_{\mathsf H^\gamma}\lesssim\|\partial_x y\|_{\mathsf H^{r_0}}$
for $j\ge1$ and the ball separately. Both costs sum.
The $L^2$ operator norm of $\mathcal P-1$ is
$O(2^{-J_*/2})$ by the supremum bound on $c_m$.
Choose $J_*\ge m_0$ so these operator costs, including both
versions of (E2), are at most $1/2$. It is fixed from now on.

On each fixed smooth graph the equation $w=\mathcal P y$
therefore determines a smooth Sobolev $y$.
Indeed the inverse on $L^2$ is a norm-convergent Neumann series.
For fixed graph, $q-S_mq$ and all its fixed derivatives decay
faster than any power of $M$ in $L^\infty$ by smooth Sobolev
persistence. So do $c_m$ and its derivatives. Thus
$\mathcal P-1$ and all its time derivatives are continuous
operator families from $L^2$ into every nonnegative integer
$H^d$ by Bernstein and absolute summation. Differentiate the
inverse identity on $L^2$, then use $y=w-(\mathcal P-1)y$
for higher spatial orders. These fixed-graph bounds justify
the computation only. All estimates below are uniform.

In particular $\|dy\|_{\mathsf H^l}\simeq
\|dw\|_{\mathsf H^l}$ for $l=r_0,r$ by absorption.
Likewise $\|dw\|_{\mathsf H^l}\simeq\|dz\|_{\mathsf H^l}$
by (P1)–(P3) for $a_*^{\pm1}$, including derivatives on the
coefficients. For the ball all heights use the $L^6$
representative. This avoids any dependence on the height
$L^2$ norm.

## The equation and its remainder

Let $y_j=P_j y$, and put
$E(t)=\|dy(t)\|_{H^{r_0}}$, $Z(t)=Z(dy)(t)$ as in (F2).
Summing (N3) gives the exact equation
$$
 \begin{aligned}
 0&=\mathcal P Dy+\mathcal R,\\
 \mathcal R&=\sum_{j\ge0}\left(
   c_m[D,P_j]y+\mathscr B_m y_j+
                     2A^{ab}\partial_a c_m\,\partial_b y_j\right).
 \end{aligned} \tag{E3}
$$
Here $\sum_j[D,P_j]y=0$ by the spatial partition of unity,
so only $c_m$ remains in the first term. These operations
are legitimate on the fixed smooth graph by convergence
with derivatives. In particular no derivative falls on
the rough potential. The claim is
$$
 \boxed{\displaystyle
 \|Dy(t)\|_{H^r}\lesssim B(t)^2 E(t)+B(t) Z(t) .} \tag{E4}
$$
The implicit constant may use the fixed $J_*$. It suffices
by (E2) to estimate $\mathcal R$.

* By (P5) at $r_0$ and (N4), the commutator costs
  $C M^{-7/16}\lambda^{\omega+\epsilon}(BE+Z)$.
  This sums because $7/16-\omega-\epsilon>0$ and $B\ge1$.
* Split either coefficient $H=\mathscr B_m,\partial_a c_m$
  at $S_j$. For any factor $v_j$ supported at
  $|\xi|\le2\lambda$,
  $$
   \|(S_j H)v_j\|_{H^r}\lesssim
                 \lambda^r\|S_jH\|_\infty\|v_j\|_2,\qquad
   \|((1-S_j)H)v_j\|_{H^r}\lesssim\|H\|_{H^r}\|v_j\|_\infty .
  $$
  In the second bound sum $P_lH$ over $l>j$ with outputs
  $k\le l+C$. Use the summable kernel $2^{r(k-l)}$ on the
  weighted inputs. Thus high-high terms returning to the ball
  are included. The exterior $A^{ab}$ multiplies $H^r$
  uniformly by (P1)–(P2).
* For $j\ge1$, use
  $\|y_j\|_2\lesssim\lambda^{-1-r_0}E$ and
  $\|y_j\|_\infty\lesssim\lambda^{-1+\omega}Z$
  by spatial derivative inversion. For $dy_j$ omit the
  inverse derivative. The four costs by (N6) are
  $$
   \begin{array}{c|cc}
        &S_j H&(1-S_j)H\\ \hline
   \mathscr B_m y_j&
      M^{2\omega}\lambda^{-1+\epsilon} B^2 E&
      M^\omega \lambda^{-1+\omega} B Z\\
   (\partial c_m)dy_j&
      M^{\omega-\sigma}\lambda^\epsilon B^2 E&
      M^{-\sigma}\lambda^\omega B Z .
   \end{array}
  $$
  Since $2\omega-1=\omega-\sigma=-2/9$, each row is
  absolutely summable in $j$. For $j=0$ use
  $\|\mathscr B_{J_*}\|_{H^r}$ from (N6) with (P3) on
  the height. The derivative row works unchanged.

This proves (E4). In particular the derivative loss on
the right is strictly smaller than the order on the left.

## Closing the estimate in both directions

For any closed subinterval $K\subset I$ let
$b_K=(\int_K B^2dt)^{1/2}$. Equations (E4) and (F2) give,
from any $c\in K$,
$$
 \begin{aligned}
 \|Dy\|_{L^1_K H^r}&\lesssim
    b_K^2\|dy\|_{X_{r_0}(K)}+b_K\|Z\|_{L^2_K},\\
 \|dy\|_{X_{r_0}(K)}+\|Z\|_{L^2_K}
   &\lesssim \|dy(c)\|_{H^{r_0}}+\|Dy\|_{L^1_K H^r}.
 \end{aligned}
$$
Choose $\delta>0$ so the combined coefficient is at most
$1/2$ for $b_K\le\delta$. Partition outwards from $t_0$
on both sides at mass $\delta^2$ for $B^2 dt$.
At most $2+\delta^{-2}\|B\|_{L^2_I}^2$ pieces suffice.
Absorb on each and use the face value as the next data.
The number and constants are uniform by (F2).
The integral of the source adds and the squared block
suprema over the union are bounded by sums over the pieces.
It follows that
$$
 \boxed{\displaystyle
 \|dy\|_{X_{r_0}(I)}+\|Z\|_{L^2_I}+\|Dy\|_{L^1_I H^r}
   +\|d(w-y)\|_{X_r(I)}
        \lesssim\|dz(t_0)\|_{H^{r_0}} .} \tag{E5}
$$
Here the last term is (E2). Now use (F2) at $r$ on the
whole interval and the two conversions. This gives (E1).
The strict gap $\epsilon$ in (E5) will make a square sum
over terminal tests possible.
