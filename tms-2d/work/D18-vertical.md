# D18c · Returning to the vertical height

23 December 2026 · [Target](D18-segment.md) · [Normal bounds](D17-orders.md) · [Scalar weights](D16-blocks.md)

## 1. A common weight for the entire segment

Under D18a §1 we may use $J=K$ in D13a (2) on every
graph in the segment. Indeed D14a (2) bounds the slope
on both halves, hence at either face of $K$. Choose a
fixed $C_0$ so
$\mathcal I_\theta(K)\le C_0 h^{2/3} E_{1/3}^2$ for
all $\theta$. Use the common weight
$$
 M_j=\min\big(h\mu_j^{2/3},
              \mu_j^{-1/3}+h+C_0 h^{2/3}E_{1/3}^2\big)^{1/4}.
 \tag{1}
$$
This dominates the individual weights of D17g (1).
For $j\ge k$,
$$
 h^{1/4}\le M_j\lesssim h^{1/12},\qquad
 2^{-(j-k)/12}\le M_j/M_k\le2^{(j-k)/6}. \tag{2}
$$
The upper bound uses the first branch at $\mu_j h\le1$
and the second above it. Each branch separately satisfies
both ratio inequalities, hence so does the minimum. In
particular $M_0=h^{1/4}$. All statements below involving
only these ratios apply to the individual weights too.

Suppress the path index and write
$$
 L_j(z)=\frac{\mu_j^{-1/3}}{M_j}
                   \|P_j z\|_{L^4_K L^\infty_x},
 \qquad A=a_q^{-1},\qquad v=A w .
$$
The time norm is taken on each block before summation.
We will use
$$
 L_i(Aw)\lesssim\sum_{k\ge0}2^{-7|i-k|/12}L_k(w).
 \tag{3}
$$
Only a slice bound on the slope is needed in (3).
In particular no spacetime bound on $\partial_t a$
or extra regularity of the data enters the argument.

## 2. Separated spatial frequencies

More generally let $A$ be any fixed smooth function of
$q$ on the coefficient ball, with uniform derivatives
there. By D14a (2) and the composition estimate
$$
 \sup_I\|A-A(0)\|_{H^{4/3}}\lesssim E_{1/3}. \tag{4}
$$
To see this, the $L^2$ bound uses the mean value formula.
Write $\partial_i A=DA(q)\partial_i q$. The matrix $DA(q)$
is bounded with spatial gradient bounded in $L^3$ by
$C\|q\|_{H^{4/3}}$. It multiplies $H^{1/3}$ by D16d §1,
using the order zero and order one product bounds. This
gives (4).

Use $w_k=P_k w$. For $|i-k|\le4$ use boundedness of
$A$, the spatial kernel norm of $P_i$, and (2).
For $|i-k|\ge5$ put $l=\max(i,k)$. Then
$P_i((S_{l-4}A)w_k)=0$ by spatial supports. Indeed the
low coefficient has radius at most $\mu_l/8$ and the
lower of the two wave frequencies has upper radius at
most $\mu_l/16$. The larger annulus has inner radius
$\mu_l/2$. This also handles the ball. The remaining
coefficient has $L^\infty_I L^2_x$ norm at most
$C E_{1/3}\mu_l^{-4/3}$ by (4). Output Bernstein gives
$$
 \|P_i(Aw_k)\|_{L^4_K L^\infty_x}
 \lesssim E_{1/3}\mu_i\mu_l^{-4/3}
                         \|w_k\|_{L^4_K L^\infty_x}.
 \tag{5}
$$
After weighting, the cost relative to $L_k(w)$, apart
from $C E_{1/3}$, is
$$
 \mu_i^{2/3}\mu_l^{-4/3}\mu_k^{1/3}\frac{M_k}{M_i}
 \le\begin{cases}
 \mu_k^{-1/3}2^{-7(i-k)/12}&i>k,\\
 \mu_i^{-1/3}2^{-5(k-i)/6}&i<k .
 \end{cases}
$$
This proves (3) by the triangle inequality. In the second
line the original high frequencies can cancel to arbitrary
low output. The factor $\mu_i$ in (5) is important there.

## 3. Transfer of the trace and the fourth norm

For a pair $Z$ write
$$
 C_j(Z;J)=\sup_{t\in J}\|P_j Z(t)\|_{\mathcal H^{1/2}} .
$$
All trace conversions of D17b (2)–(3) and their inverses
are bounded at orders zero and one. On input $k$ this
gives a bound from $C_k$ to $C_i$ by the smaller of
$2^{(i-k)/2}$ and $2^{-(i-k)/2}$, uniformly in time.
Consequently for the ordinary vertical trace and the
normal canonical state $Z_w$,
$$
 C_i(v[\,\cdot\,];K)+L_i(v)
   \lesssim\sum_{k\ge0}2^{-|i-k|/2}
                   \big(C_k(Z_w;K)+L_k(w)\big). \tag{6}
$$
All series can first be taken on smooth partial sums.
Smooth Sobolev convergence identifies the limits at fixed
output by Bernstein.

For $1/6<b<5/6$, use D17g (2) first from zero on each
half of $I$, then from one point of $K$ on $K$ itself.
The first application controls the data for the second
by D17b and D17g §5. The common weights in (1) may
replace the individual weights on the left. Applying (6)
costs the summable kernel $2^{(b-1/2)(i-k)-|i-k|/2}$
after multiplication by $\mu_i^{b-1/2}$. The trace term
on all of $I$ follows by combining the two half estimates.
We obtain, with constants uniform in the path parameter,
$$
 \left\|\left(
 \mu_i^{b-1/2}\left[C_i(v_\theta[\,\cdot\,];I)
                        + L_i(v_\theta)\right]\right)_i
       \right\|_{\ell^2}
      \lesssim_b\|D_*\|_{\mathcal H^b}. \tag{7}
$$
The Fourier weights include the unit ball.

Use D18b (2) at each fixed output, with the parameter
integral outside the time norm. Minkowski on finite
lists and then monotone convergence prove (7) for
$\Delta F$ in place of $v_\theta$. Since
$\mu_i^{b-1/2} L_i$ has factor $\mu_i^{b-5/6}/M_i$,
(2) gives D18a (2). No spatial projection has been
commuted through the variable coefficient equation.
