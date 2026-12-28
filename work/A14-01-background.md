# A14-01 · A frame and differentiated bounds at a specified scale

21 December 2026 · [Card](A14.md) · [Variation](A14-01-variation.md) · [Result](A14-01.md)

## Inputs for either graph

Use [the graph conventions](../notes/notation.md), writing $m_{\rm flat}$
for the flat metric to leave $m$ for a derivative order. Work
on $I=[-R,R]$, $0<R\le1$, in graph coordinates, with $dt,dx$
and positive component norms. Also use this calculation in unit
charts with $(\tau,z)$, $R=1$. Let
$$
 \phi=c+p\cdot(t,x)+f,\quad r=df,\quad q=p+r=(v,W),\qquad
 Q=1+m_{\rm flat}^{-1}(q,q),\quad q^\sharp=m_{\rm flat}^{-1}q .
$$
Here $p$ is constant, zero in the whole-space application.
Assume a smooth Sobolev solution of the graph equation, with
$f$ and all its derivatives continuous in spatial $L^2$, and
$|p|+|q|\le C$, $Q\ge c_*>0$. Write $\partial$ for all ordinary
spacetime derivatives. By [A13 (C5)–(C7)](A13-01-charts.md),
$$
 \begin{gathered}
 \mathbf g=m_{\rm flat}+q\otimes q,\quad
 \mathbf g^{-1}=m_{\rm flat}^{-1}-Q^{-1}q^\sharp\otimes q^\sharp,
 \quad \Theta=Q^{-1/2}\partial r,\qquad
 \mathbf\Gamma_\alpha=U(q)\otimes\partial_\alpha q,\quad U(q)=q^\sharp/Q,\\
 n(q)^2=Q/(1+|W|^2),\quad
 \beta_{\rm sh}=vW/(1+|W|^2),\qquad T(q)=n(q)^{-1}(\partial_t-\beta_{\rm sh}),\\
 (1+|W|^2)\partial_t v
     =Q\partial_i W_i-W_iW_j\partial_i W_j+2vW_i\partial_i v,\qquad
 \partial_t W_i=\partial_i v .
 \end{gathered} \tag{B1}
$$
Thus $n,n^{-1}$ and the shift are bounded. All products use
the actual graph metric, including its time-space entries.

Fix an integer $m\ge1$, $\Lambda\ge1$, and put
$$
 s=7/4,\qquad H=200(m+1),\qquad \sigma=11/18,\quad \gamma=1/696 .
$$
Use the inhomogeneous spatial blocks of [A14](A14.md). Assume
$$
 \begin{aligned}
 \|r\|_{C_I H^s}+
 \sum_{j\ge0}\left(2^{\sigma j}\|P_j r\|_{L^2_I L^\infty_x}
     +2^{\gamma j}\|P_j\Theta\|_{L^3_I L^6_x}\right)&\le K,\\
 \|r\|_{C_I H^H}+\|\Theta\|_{C_I H^{H-1}}&\le K_H\Lambda^{H-s}.
 \end{aligned} \tag{B2}
$$
Only $K_H$ may depend on the order. Constants below allow $C,c_*,K$
and the profiles, and at order $m$ also $m,K_H$. There is no
Fourier support or smallness requirement in (B2).
[Physical data](A14-01-data.md) and [localized data](A14-01-cells.md)
verify these bounds independently using A13 and A10 respectively.

## Full connection, including the time derivative

Put $B(t)=\sum_{j\ge0}2^{\sigma j}\|P_jr(t)\|_\infty$,
$D(t)=\|\partial q(t)\|_6$. By (B1), (B2), Minkowski and
absolute summation, $\|B\|_{L^2_I}+\|D\|_{L^3_I}\lesssim1$.
The factor $\sqrt Q$ is taken **after** summing $\Theta$.
For $s_j=p+S_jr$, $b_j=P_j r$,
$$
 \sum_{k>j}\|b_k\|_{C_I L^\infty}\lesssim K2^{-j/4},\qquad
 \|\partial s_j(t)\|_\infty\lesssim2^{j/2}D(t),\quad j\ge0 . \tag{B3}
$$
The first follows by Bernstein at $s>3/2$. For the second,
$S_j$ commutes with every derivative and its kernel has $L^{6/5}$
norm $O(2^{j/2})$. Thus the time estimate uses the actual time
slots of $\Theta$. No smoothed graph equation is imposed.

Choose $j_*$ once using the first bound, so all $s_j$ for
$j\ge j_*$ are within a fixed small neighborhood of $q$,
where $Q\ge c_*/2$. Start the matrix of columns
$Y^{[j_*]}=(T(s_{j_*}),\partial_1,\partial_2,\partial_3)$.
For $j>j_*$ put $U_j=U(s_j)$,
$A_j=\operatorname{Id}-U_j\otimes b_j$, $Y^{[j]}=A_jY^{[j-1]}$.
Here $U_{j_*}=U(s_{j_*})$ too. Since
$\sum_{j>j_*}\|A_j-\operatorname{Id}\|_{C_I L^\infty}$
can be made arbitrarily small, the products and inverses are
uniformly bounded. Indeed each inverse costs at most
$(1-\|A_j-\operatorname{Id}\|)^{-1}$ in uniform operator norm.
The initial basis and inverse are uniformly bounded by (B1).
The first column stays uniformly close to $T(q)$, hence future
timelike for $\mathbf g(q)$ after fixing the tail small enough.
This choice uses no $K_H$ or $m$.

Define $D_{\alpha,j}=\partial_\alpha Y^{[j]}+
(U_j\otimes\partial_\alpha s_j)Y^{[j]}$. The product rule and
$\partial_\alpha s_j=\partial_\alpha s_{j-1}+\partial_\alpha b_j$
give [the cancellation in A10 (B6)](A10-01-background.md),
$$
 \begin{aligned}
 D_{\alpha,j}-A_jD_{\alpha,j-1}
  =\big[ &(U_j-A_jU_{j-1})\otimes\partial_\alpha s_{j-1}\\
         &-(\partial_\alpha U_j+
             (\partial_\alpha s_j)(U_j)U_j)\otimes b_j\big]Y^{[j-1]} .
 \end{aligned} \tag{B4}
$$
In particular the two occurrences of $U_j\otimes\partial_\alpha b_j$
cancel. The first parenthesis costs $C|b_j|$ by smoothness on
the small neighborhood. The seed derivative costs
$C2^{j_*/2}D(t)$ and the sum of the errors costs
$C B(t)D(t)\sum_{j>j_*}2^{(1/2-\sigma)j}$. The exponent is
$-1/9$. The limit frame $Y$ therefore satisfies
$$
 \boxed{\displaystyle
 \sum_{a=0}^3\|\mathbf D Y_a(t)\|_\infty
 \le C(1+B(t))D(t)=:\mathcal B(t),\qquad
             \|\mathcal B\|_{L^1_I}\lesssim1 .} \tag{B5}
$$
Hölder gives the integral with time powers $2/3$ and $1/6$
on $|I|$. For each fixed smooth graph all the functions on the
right are uniformly bounded, possibly with a graph-dependent
bound. The series for successive differences of $D_{\alpha,j}$
also converges uniformly by (B4) and summability of $A_j-\operatorname{Id}$.
Since $s_j\to q$ in $C^1$ on that graph, this proves $C^1$
convergence of the frames. Equation (B5) controls the full
derivative, including skew slots. The seed uses the given
time slices throughout.

## Jets of the coefficients and the second form

For $1\le b\le m+1$,
$$
 \|\partial^b r\|_{C_I L^\infty}\lesssim_m\Lambda^b,\qquad
 \|\partial^b r\|_{C_I L^2}+\|\partial^b r\|_{C_I L^3}
                     \lesssim_m\Lambda^{b-1}. \tag{B6}
$$
For spatial slots sum the block bounds
$C_m2^{(b+\omega)j}\min(2^{-sj},\Lambda^{H-s}2^{-Hj})$
with $\omega=3/2,0,1/2$, respectively, splitting at $2^j=\Lambda$.
The costs are $\Lambda^{\max(0,b+\omega-s)}$ with no equality
case $b+\omega=s$. For time slots use (B1) recursively. Each
mixed derivative of order $b$ is a sum of bounded coefficients
of $q$ times products of positive spatial derivatives of $r$
of total order $b$. Put one factor in $L^2$ or $L^3$ when
required, all others in $L^\infty$. This proves (B6) also
for positive derivatives of every smooth coefficient in (B1),
counting $\partial^a\mathbf\Gamma$ as order $a+1$.

We need the following bound in spacetime,
$$
 \boxed{\displaystyle
 \sum_{a=0}^m\Lambda^{-a}
       \|\mathbf D^a\Theta\|_{L^3_I L^6_x}\lesssim_m1 .} \tag{B7}
$$
On each spatial output $j$, (B2) and $L^2\to L^6$ Bernstein
give the smaller of $C2^{-\gamma j}$ and
$C_m\Lambda^{H-s}2^{(2-H)j}$ for the undifferentiated block
in $L^3_I L^6_x$. Put $\theta=a/(H-s)$ on the second estimate.
After $a$ spatial derivatives the bound is
$$
 C_m\Lambda^a
 2^{[a-\gamma(1-\theta)+(2-H)\theta]j}
   = C_m\Lambda^a 2^{-\gamma(1-175\theta)j}.
$$
Here $1+(2-s)/\gamma=175$ and $175m<H-s$. This is summable
even for the highest $a$. To convert to mixed covariant slots,
expand $\mathbf D^a\Theta$ by (B1), counting every connection
and eliminating time derivatives. The resulting terms have
positive spatial derivatives of $r$ of total order $a+1$
times smooth undifferentiated coefficients. In one factor
write $\partial_i r_\beta=\sqrt Q\,\Theta_{i\beta}$ before
applying its other spatial derivatives. Put the resulting
derivative of $\Theta$ in $L^3_I L^6$, and use (B6) on the
remaining differentiated factors in $L^\infty$. The orders
now sum to $a$. This proves (B7) without any order-dependent
change of interval or timelike margin.
