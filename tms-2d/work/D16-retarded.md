# D16c · Retarded forcing with frequency weights

22 December 2026 · [Canonical equations](D16-energy.md) · [Free estimates](D16-blocks.md)

## 1. The estimate between two frequencies

Assume D16a (1) and let $K\subset J$ be a closed subinterval with
$h=|K|>0$, $s_0\in K$. Use the weights $M_j$, $A_{R,j}$
and the block norm $\mathcal B_j$ of D16b on $K$.
Fix $R=L^p L^b$ equal to $S$ or $S_0$.
Put $G=\varrho f$ and
$$
 a_k=\|P_k D\|_{\mathcal H^{1/2}},\qquad
 g_k=\|P_k G\|_{R'(K)},\qquad D=Z_z(s_0).
$$
The forcing projection includes the density.

**Claim.** The solution satisfies
$$
 \mathcal B_j(Z_z;K)
 \lesssim\sum_{k\ge0}2^{-|j-k|/2}
       \big(a_k+A_{R,k}(K)g_k\big).
 \tag{1}
$$
In particular this gives a frequency square sum with
the time supremum inside for the forced canonical state.
The right side distinguishes all input and output scales,
including zero. No local gain from D13 is needed for (1).

We first prove this for smooth Sobolev data and smooth
compactly supported $G$. Write $\mathcal P Z$ for the
height component of a state. For a measurable $A\subset K$
consider the canonical state at $s_0$
$$
 D_A(G)=\int_A U(s_0,\tau)(0,-G(\tau))\,d\tau .
$$
The sign is fixed by D16a (4). The conserved pairing yields
$$
 \Omega(D_A(G),Y)
   =\int_A\!\int G(\tau,x)\mathcal P U(\tau,s_0)Y(x)\,dx\,d\tau.
 \tag{2}
$$
Together with D16b (2), (5)–(6) and half-order duality,
this gives
$$
 \|D_A(G)\|_{\mathcal H^{1/2}}
 \lesssim \sup_l A_{R,l}(K)\,\|\mathbf1_A G\|_{R'(K)} . \tag{3}
$$
The functional (2) therefore defines a state even for
arbitrary $G\in R'(K)$, without requiring
$(0,G(\tau))\in\mathcal H^{1/2}$ at individual times.

For $G_k=P_kG$ there is a better estimate. Insert on
the height in (2) an auxiliary spatial projection equal
to one on the reflected support of $P_k$, with an enlarged
ball for $k=0$. Test against $Y$ at order $1-d$ for
$d=0,1$. By D16b (4), (6) at output $k$,
$$
 \|D_A(G_k)\|_{\mathcal H^d}
 \lesssim \mu_k^{d-1/2} A_{R,k}(K)\,
               \|\mathbf1_A G_k\|_{R'(K)} . \tag{4}
$$
Indeed the factor on the free height is
$\mu_k^{1/2-(1-d)}$. This estimate uses the full input
state $Y$ at the complementary order.

## 2. An oriented time integral

Apply D16b (4) at output $j$ to the free evolution of
(4), choosing $d$ only after multiplying the two factors.
This gives
$$
 \mathcal B_j\big(U(\cdot,s_0)D_A(G_k);K\big)
 \lesssim 2^{-|j-k|/2} A_{R,k}(K)\,
                           \|\mathbf1_A G_k\|_{R'(K)} . \tag{5}
$$
Splitting the intermediate state into half-order blocks
instead would give a convolution of two geometric weights,
of size $(1+|j-k|)2^{-|j-k|/2}$. Using complementary
orders avoids this loss. Equation (5) still propagates
a fixed state. A moving upper integration limit requires
the next argument.

For zero initial data the required state is
$$
 Z(t)=\int_{s_0}^t U(t,\tau)(0,-G(\tau))\,d\tau . \tag{6}
$$
For smooth forcing this follows either from (4) of D16a
or by pairing the integral and the solution against
arbitrary smooth terminal states in D16a (5). For each
input $G_k$, split $K$ at $s_0$ into a forward and a
backward side. Order each side $I$ from $s_0$ outwards.
The sign of (6) relative to integration in positive
Lebesgue measure is $+1$ on the forward side and $-1$
on the backward side. Ignore a zero length side or one
where $g_{k,I}=\|G_k\|_{R'(I)}=0$.

For this $k$ divide $I$ recursively into consecutive
children of equal mass for the probability measure
$$
 d\nu_k(t)=\tfrac12
       \left(\frac{1}{|I|}
         +\frac{\|G_k(t)\|_{b'}^{p'}}{g_{k,I}^{p'}}\right)dt .
$$
This measure has no atoms, and its lower density makes the
intervals shrink even on gaps of the support. Assign each
division point to the child farther from $s_0$, retaining
the final face. At depth $l$ there are $2^l$ parents.
For each parent take its first child $A$ as source and
its second child $B$ as target. The level contribution
is the signed sum over these parents of
$$
 \mathbf1_B(t) U(t,s_0)D_A(G_k),\qquad
 \|\mathbf1_A G_k\|_{R'(K)}\le 2^{-l/p'}g_{k,I}.
$$
For a given time $t$, the first $L$ levels include every
preceding source time on the side except those still in
the same depth $L$ interval as $t$, up to null boundaries.
This follows by the first division separating the two times.

## 3. Summation and time powers

The target children are disjoint at fixed depth. Their
indicators commute with all spatial projections. Take
the maximum for the state and add fourth powers for
the spacetime part. Thus (5) bounds the contribution
of level $l$ in $\mathcal B_j$ by
$$
 C\,2^{l(1/4-1/p')}\,2^{-|j-k|/2}
       A_{R,k}(K)g_{k,I}. \tag{7}
$$
Use the same $M_j(K)$ throughout. Since $1/p'$ is
$17/20$ or $7/8$, (7) sums absolutely. At each $t$
the omitted integral over the last partial interval
has $\mathcal H^{1/2}$ norm at most
$$
 C\sup_n A_{R,n}(K)\,2^{(1-L)/p'}g_{k,I}
$$
by (3) and D16b (5). This tends to zero uniformly in
$t$, even at division points and both outer faces.
The limit is the oriented integral for $G_k$. At a
fixed output the uniform trace convergence identifies
the spacetime limit also, by Bernstein. Combining both
sides proves the contribution of $G_k$ to (1).

Sum in $k$ by the triangle inequality and add the free
term D16b (5). The forcing sum can first be truncated.
The partial sums of $G$ converge in $R'(K)$ by spatial
approximation to the identity and density. Equation (3)
bounds the corresponding oriented integral differences
uniformly in the trace time, and the block tails tend
to zero by (7), D16b (2) and discrete Young. This proves
(1) for smooth data and forcing. It gives
$$
 \left(\sum_j\mathcal B_j(Z_z;K)^2\right)^{1/2}
 \lesssim \|D\|_{\mathcal H^{1/2}}
       +\left(\sum_k A_{R,k}(K)^2 g_k^2\right)^{1/2}.
 \tag{8}
$$
Both the input and output time norms are taken before
the corresponding square sums. Since $M_j\lesssim1$,
(8) gives D03b (1) with the original powers on $J$.
Here (2) of D16b is applied to the source list as well
as the height. In particular we never sum mixed norms
of the data blocks in $\ell^1$.

With D13a (2), D16b (7) gives D16a (2) by (8).
For zero data the gain is $h^{\alpha_R}$ in the
canonical energy and $h^{\alpha_R+1/12}$ in
$\ell^2_j\,\mu_j^{-1/3} L^4_K L^\infty_x$, meaning
the square sum of $\mu_j^{-1/3}\|P_j z\|_{L^4_K L^\infty_x}$.
In $O(K)$ the gain is $h^{\alpha_R+\alpha_O}$.
Explicitly the powers on the forcing norms are
$$
 \begin{array}{c|cc}
        &S'(K)&S_0'(K)\\ \hline
 S(K)   &1/10&29/280\\
 S_0(K) &29/280&3/28
 \end{array}
$$
For the energy and height bounds the same conclusion
holds for a sum of the two source classes by linearity,
charging each part its own power. D16d extends the
assertions to the completed spaces.
