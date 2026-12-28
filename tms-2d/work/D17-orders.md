# D17g · Propagation at nearby trace orders

22 December 2026 · [Half order](D17-solution.md) · [Block estimates](D16-blocks.md) · [Time restriction](D16-retarded.md)

## 1. The extension

Keep D17a §1. We allow unequal regularity on the two
waves in the duality argument. The resulting interval
of trace orders is
$$
                         1/6<b<5/6 .
$$
The estimate here concerns spatial blocks. Only at
$b=1/2$ do we need the two unweighted spatial exponents
of D17a. No endpoint claim is made for this interval.

With $\mu_j=2^j$, let $M_j$ and $\mathcal B_j$ be as
in D16b (3). For a state $Z_z=(z,\pi_z)$ put
$$
\begin{aligned}
 M_j&=\min(h\mu_j^{2/3},\mu_j^{-1/3}+h+\mathcal I(K))^{1/4},\\
 \mathcal B_j(Z_z;K)
   &=\sup_K\|P_jZ_z\|_{\mathcal H^{1/2}}
      +M_j^{-1}\mu_j^{-1/3}\|P_jz\|_{L^4_K L^\infty_x},\\
 \mathcal Y_{b,K}(z)
   &=\left(\sum_{j\ge0}\mu_j^{2b-1}\mathcal B_j(Z_z;K)^2\right)^{1/2}.
\end{aligned} \tag{1}
$$
For brevity write $\mathcal B_j(z)$ for this block
norm on $K$. For $P_V v=0$, $w=av$, $y$ free with
$Z_y(s_0)=Z_w(s_0)$, the estimates are
$$
\begin{aligned}
 \mathcal Y_{b,K}(w)&\lesssim_b \|v[s_0]\|_{\mathcal H^b},\\
 \mathcal Y_{b,K}(w-y)&\lesssim_b h^{2\sigma}\varepsilon_\sigma^2
                                           \|v[s_0]\|_{\mathcal H^b},
 \qquad 1/3\le\sigma\le1/2 .
\end{aligned} \tag{2}
$$
The first also controls all four traces in D17b (3)
with the time supremum inside the spatial square sum.
Constants may depend on $b$. The smallness hypothesis
is unchanged.

For free waves D16b (5) gives
$\mathcal Y_{b,K}(y)\lesssim_b\|Z_y(s_0)\|_{\mathcal H^b}$.
Indeed the kernel $2^{-|i-k|/2}$ acquires the weight
$2^{(b-1/2)(i-k)}$ and remains summable for $0<b<1$.
The new issue is the product inside the retarded operator.

## 2. One projected source

For $0\le\theta\le1$ write
$$
 R_\theta=L^{4/\theta}_K L^{2/(1-\theta)}_x,\qquad
 A_{\theta,j}=\mu_j^{5\theta/6-1/2}M_j^\theta .
$$
Use $\infty$ at zero reciprocal and use conjugate
exponents in $R_\theta'$ even at the ends. Interpolation
on one block gives
$\|P_j z\|_{R_\theta}\lesssim A_{\theta,j}\mathcal B_j(z)$.
As in D16b this holds for free wave outputs with an
enlarged cutoff and the corresponding block norm.

Take smooth Sobolev sources $G_j$ supported in a fixed
enlargement of annulus $j$, with a ball when $j=0$.
Assume the indicated source norm is finite. For the
solution of $Pz=G_j$ with zero data at $s_0$ we claim
$$
 \mathcal B_i(\mathcal T G_j)
   \lesssim 2^{-|i-j|/2}A_{\theta,j}\|G_j\|_{R_\theta'}.
 \tag{3}
$$
We give details because neither a spatial square sum
in $L^\infty$ nor its dual is available.

For a measurable $A\subset K$, pull the source back
to $s_0$ as $D_A=\int_A U(s_0,r)(0,-G_j(r))\,dr$.
In the pairing D16c (2), project the free height with
a cutoff equal to one on the reflected source support.
Use the preceding interpolation and D16b (4) at order
$1-d$ on this test. For $d=0,1$ this gives
$$
 \|D_A\|_{\mathcal H^d}\lesssim
     \mu_j^{d-1/2}A_{\theta,j}\|\mathbf1_A G_j\|_{R_\theta'} .
$$
This uses only Hölder for $L^1,L^\infty$. Propagating
at order $d$ to output $i$ costs $\mu_i^{1/2-d}$ by
D16b (4). Minimize over $d$ for each pair of indices.
This proves the bound in (3) for a fixed integral,
with the source restricted to $A$.

## 3. Time restriction and the two frequency ranges

To recover the moving integral use D16c §§2–3 on
each side of $s_0$, omitting zero sides. Bisect by
the average of normalized length and normalized source
mass, here the $p'$ power of the spatial source norm
with $1/p'=1-\theta/4$. Use as source the child nearer
$s_0$, with negative sign on the backward side, and
as target the farther child. The disjoint targets at
level $l$ give a maximum for the trace and a fourth
sum for the other term. Thus the cost relative to the
right side of (3) is $C2^{l(1/4-1/p')}$, summable
also for $\theta=0,1$.

The uncounted part at depth $l$ is a partial integral
within one remaining interval. Interpolate the last two
bounds for $D_A$ by the Fourier Cauchy–Schwarz inequality
to get an $\mathcal H^{1/2}$ bound of
$C A_{\theta,j}2^{(1-l)/p'}\|G_j\|_{R_\theta'}$ there.
D16b (5) carries this to every trace time. This is uniform
even at the exterior faces, assigning each division point
to the farther child. At fixed output the limit also
identifies the spacetime term by Bernstein. This proves (3).

Now $M_j\lesssim h^{1/12}\min(1,(\mu_j h)^{1/6})$
by D16b §4. With $r=\mu_j h$ we have
$$
 A_{\theta,j}\lesssim h^{1/2-3\theta/4}F_\theta(r),
 \qquad
 F_\theta(r)=
 \begin{cases}
 r^{\theta-1/2}&r\le1,\\
 r^{5\theta/6-1/2}&r>1.
 \end{cases} \tag{4}
$$
If $r\ge s>0$ and $0\le\theta\le1/5$, then
$$
 F_\theta(r) F_1(s)\le(s/r)^{1/3}. \tag{5}
$$
For $r\ge1$ use $F_\theta(r)\le r^{-1/3}$ and
$F_1(s)\le s^{1/3}$. If $r\le1$ the product is
$r^\theta(s/r)^{1/2}$.

## 4. The potential between two blocks

Use D17c §3. Write $B_{\mathcal V}$ as the sum of the
four products of $\Theta_l,\Theta_u$ contracted with
the bounded coefficients $\varrho H H$. For one such
term $C_m$, let $m$ count the upper factors,
$0\le m\le2$. Write $m_l=\|\Theta_l\|_{L^\infty L^4}$
and $m_u=\|\Theta_u\|_{L^{10}L^{10/3}}$.

Apply (3) to $G_j=P_j(C_m P_k z)$. This projects the
whole product including its density. Choose
$$
 (\theta,\eta)=
 \begin{cases}
 (m/10,1)&j\ge k,\\
 (1,m/10)&j<k .
 \end{cases}
$$
Hölder gives
$$
 \|G_j\|_{R_\theta'}
 \lesssim h^{3/4-m/8} m_l^{2-m}m_u^m
                  A_{\eta,k}\mathcal B_k(z).
 \tag{6}
$$
Indeed projection has bounded spatial kernel norm.
The spatial reciprocals of the two forms sum to
$1/2+m/20$. Adding $(1-\eta)/2$ gives $(1+\theta)/2$.
The time slack is $1-(\theta+\eta)/4-m/10=3/4-m/8$.

By (4)–(5),
$$
 A_{\theta,j}A_{\eta,k}\lesssim
       h^{1/4-3m/40}2^{-|j-k|/3}.
$$
Adding the power in (6) yields $1-m/5=(2-m)/2+3m/10$.
Thus the coefficient after summing the four products
is at most $C M^2$ for $M$ of D17c (6). Sum in $j$
using
$$
 \sum_{j\ge0} 2^{-|i-j|/2}2^{-|j-k|/3}
                       \lesssim 2^{-|i-k|/3} .
$$
Consequently
$$
 \mathcal B_i(\mathcal T(B_{\mathcal V}z))
       \lesssim M^2\sum_{k\ge0}2^{-|i-k|/3}\mathcal B_k(z).
 \tag{7}
$$
The estimates apply first to smooth Sobolev heights,
with finite truncations. For those heights the products
converge in $L^1_KL^2$ by first increasing the output
cutoff and then the input cutoff, since the factors
are smooth with bounded derivatives. D16d (4) and
fixed-output Bernstein identify the limits. The
right side converges by the smooth bounds.

## 5. Summation, trace maps and completion

Multiply (7) by $\mu_i^{b-1/2}$. The new convolution
kernel is bounded by $2^{-(1/3-|b-1/2|)|i-k|}$, so
Young gives
$$
 \mathcal Y_{b,K}(\mathcal T(B_{\mathcal V}z))
    \lesssim_b M^2\mathcal Y_{b,K}(z)
    \lesssim_b h^{2\sigma}\varepsilon_\sigma^2\mathcal Y_{b,K}(z).
 \tag{8}
$$
At either endpoint of the stated range the actual
weighted majorant from (7) is one on a full triangular
half of the index pairs. Applied to a sequence constant
$N^{-1/2}$ on $N$ consecutive indices, its outputs on
that interval have $\ell^2$ norm
$\sqrt{(N+1)(2N+1)/6}$. This only rules out the last
summation of that majorant.

For smooth solutions the norms in (1) are finite since
$M_j\ge h^{1/4}$. Use (8) at $\sigma=1/3$ in D17d (3).
On intervals of length at most $h_b>0$ choose
$C_b h_b^{2/3}c_*^2\le1/2$ and absorb. Starting at $s_0$
subdivide each side into at most $1+1/h_b$ such pieces.
Restart with the terminal normal state on each piece.
Its $\mathcal H^b$ norm is controlled by (1) there by
bounded overlap. This costs a constant depending only
on $b$ and the fixed bounds. Sum the piece estimates
by the triangle inequality using $M_j(I)\le M_j(K)$
for $I\subset K$. This gives the first bound of (2)
with normal data. For the difference on all of $K$ use
(8) once at the desired $\sigma$.

For any of the trace maps and inverse maps in D17b
write $A(t)$ for the corresponding matrix of operators.
It maps $\mathcal H^d$ to itself for $d=0,1$ by D17b.
On a projected input and output, using the better of the
two estimates gives
$$
 \|P_j A(t)P_k Z\|_{\mathcal H^b}
  \lesssim\min_{d=0,1}2^{(b-d)(j-k)}\|P_k Z\|_{\mathcal H^b}.
$$
Thus both conversions hold with the supremum before
the square sum for $0<b<1$. This proves (2) with the
stated data. Complete by smooth approximation. At every
fixed output the spacetime limit is identified by
continuous trace convergence and Bernstein. The limiting
height has continuous traces in $\mathcal H^b$ and satisfies
the equation on the smooth graph. D17d §3 gives uniqueness.
