# A17-01 · Comparison with the momentum on each graph

22 December 2026 · [High outputs](A17-01-tail.md) · [Duality](A15-01-dual.md) · [Result](A17-01.md)

Use two smooth backgrounds in the open set $\mathcal U$
of [the result](A17-01.md) with slopes $q_n,q_l$, and write
$A_n=A(q_n)$, $A(q)=Q(q)^{-1/2}\mathbf g^{-1}$.
Use $Z_n[E],Z_l[E]$ with common smooth data $E$ at $t_0\in I$.
Put $r=3/4$, $s=7/4$, $G_E=q[E]$,
$\rho=\|q[D_n]-q[D_l]\|_{H^r}$ at zero. Then
$$
 \|q_n-q_l\|_{X_r}\lesssim\rho . \tag{C1}
$$
Indeed the data in $\mathcal U$ have a fixed margin inside
the enlarged bounds. By [A15 (P2)](A15-01-pairs.md)
small $\rho$ implies uniform closeness of their initial slopes,
so the full smooth data segment meets [A15 (L1)](A15-01-linear.md).
Apply the smooth segment step of [A16 (T6)](A16-01-pairs.md).
Above that threshold use the separate $X_s$ bounds.
This also passes to rough pairs by A13 convergence.

## The time faces

On graph $n$ set
$$
 \begin{gathered}
 z=Z_n[E]-Z_l[E],\qquad
 \mathcal R^a=(A_n^{ab}-A_l^{ab})\partial_b Z_l[E],\qquad
 \partial_a(A_n^{ab}\partial_b z)=-\partial_a\mathcal R^a,\\
 p=\pi_{z,n}-\mathcal R^0=\pi_{Z_n[E],n}-\pi_{Z_l[E],l},
 \qquad \pi_{w,n}=-A_n^{0b}\partial_b w .
 \end{gathered} \tag{C2}
$$
Thus $p(t_0)=-\mathcal R^0(t_0)$, even though $dz(t_0)=0$.
For every terminal test wave $w$ on $n$, the oriented identity
[A15 (N4)](A15-01-dual.md) is
$$
 \left[\int(z\pi_{w,n}-wp)\,dx\right]_{t_0}^t
    =\int_{t_0}^t\!\!\int \mathcal R^a\partial_a w\,dx\,dt' .
$$
With $\Delta A=A_n-A_l$, (C1) and the smooth coefficient
extension give $\|\Delta A\|_{C_I(L^3\cap L^4)}\lesssim\rho$
by Sobolev. Hence by [A16 (1)](A16-01.md)
$$
 \|\mathcal R\|_{C_I L^{6/5}}\lesssim \rho\|G_E\|_2,\qquad
 \|\mathcal R\|_{C_I L^2}\lesssim\rho\|G_E\|_{H^r} . \tag{C3}
$$
These use $L^3 L^2\subset L^{6/5}$ and $L^4 L^4\subset L^2$
as spatial products. In particular $L^{6/5}\subset\dot H^{-1}$
by duality against $\dot H^1\subset L^6$.
Apply (N5) with zero nondivergence source, then restore
$\pi_{z,n}=p+\mathcal R^0$ at the terminal face by (N1)–(N2).
It follows that
$$
 \|z\|_{C_I L^2}+\|p\|_{C_I\dot H^{-1}}
       +\|dz\|_{C_I\dot H^{-1}}\lesssim\rho\|G_E\|_{H^r} .
 \tag{C4}
$$
Here $L^2$ control of a face by itself would fail to
control the singular Fourier weight at zero.
For $k\le K$ the $X_r$ cost is at most
$C2^{(1+r)K}\rho\|G_E\|_{H^r}$ by Plancherel on each
output, including the ball. Alternatively for $G_E$ only
in $L^2$, the second bound in (C3) can use
$\|\Delta A\|_{C_I L^\infty}\|G_E\|_2$. This also vanishes
for converging backgrounds.

## The sum at order minus one

For later use take any smooth Sobolev flux $\mathcal R$
on a single smooth graph with zero initial height and velocity
and the equation in (C2). Suppress $n$ and use
$B=Q^{-1/2}n^{-2}$ with $n$ now the time lapse,
$\beta$ the shift, $C^{ij}=Q^{-1/2}g^{ij}$ as in (L2).
The corrected system reads
$$
 \begin{aligned}
 z_t&=B^{-1}p+\beta^i\partial_i z+B^{-1}\mathcal R^0,\\
 p_t&=\partial_i(C^{ij}\partial_jz+\beta^i p)
             +\partial_i(\mathcal R^i+\beta^i\mathcal R^0).
 \end{aligned} \tag{C5}
$$
One obtains the stronger inhomogeneous sum
$$
 \boxed{\displaystyle
 \|dz\|_{X_{-1}}\lesssim
       \|\mathcal R(t_0)\|_2+\|\mathcal R\|_{L^1_I L^2}
                      +\|\mathcal R^0\|_{X_{-1}}
       \lesssim \|\mathcal R\|_{C_I L^2}.} \tag{C6}
$$
Indeed propagate the homogeneous canonical state
$(0,-\mathcal R^0(t_0))$, then integrate homogeneous
states from time $t'$ with height and momentum
$$
  (f,p')=
  \left(B^{-1}\mathcal R^0,\
         \partial_i(\mathcal R^i+\beta^i\mathcal R^0)\right)(t').
$$
These obey $\|f\|_2+\|p'\|_{H^{-1}}\lesssim\|\mathcal R(t')\|_2$.
For the velocity of the jump use $B^{-1}p'+\beta^i\partial_i f$
at that face. The coefficients multiply $H^{-1}$ uniformly
by duality from $H^1$ by [A16 (P1)–(P2)](A16-01-products.md).
Thus [A16 (1)](A16-01.md) at $-1$ bounds the ordinary
gradient of each propagated wave in $X_{-1}$ at this cost.
The oriented formula for the state follows by differentiating
the integrals on the fixed smooth graph and using uniqueness
of (L3). Indeed (L4) at each integer order bounds propagation,
and continuity in the starting time follows by comparing at
the later face and using those bounds one order higher.
When differentiating the integrated height, the moving
endpoint adds $B^{-1}\mathcal R^0(t)$ to the velocity.
This costs $C\|\mathcal R^0\|_{X_{-1}}$.

For clarity the path multiplier used here follows by expansion.
For $H$ in $X_s$ and $V$ in $X_{-1}$, low $H$ times $P_jV$
uses its uniform supremum and finite overlap. With $P_iH$
above $V$ by at least five, use
$\|S_{i-5}V\|_\infty\lesssim 2^{5i/2}\|V\|_{X_{-1}}$
and take the weight $2^{-i}$ at comparable outputs.
For comparable inputs $i,j$ returning to $k\le i+C$,
the weighted cost is
$$
 C 2^{k/2+(1-s)i}
   (2^{si}\|P_i H\|_{C_I L^2})(2^{-j}\|P_jV\|_{C_I L^2})
$$
by the spatial $L^1$ product and projected Bernstein.
The output square sum costs $O(2^{(3/2-s)i})$ times the
parentheses, summable by Cauchy–Schwarz. Constants can be
separated. This proves the path bound also at the ball.
Take suprema on the restricted time interval of each jump
before Minkowski in the square sum in both time directions.
Finally $C_I L^2\subset X_{-1}$ by summation, proving (C6).
For the special flux (C2), interpolate the weighted block
sums in (C6), (C3) and the two individual order-$r$ bounds.
This gives
$$
 \|dZ_n[E]-dZ_l[E]\|_{X_a}
   \lesssim \min(1,\rho)^{(r-a)/(r+1)}\|G_E\|_{H^r},
             \qquad -1\le a<r . \tag{C7}
$$
A direct sum of (C4) at $a=-1$ would have a logarithmic loss.
