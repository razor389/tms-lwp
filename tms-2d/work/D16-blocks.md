# D16b · Spatial sums and free propagation

22 December 2026 · [Energy](D16-energy.md) · [Order zero](D15-chord.md) · [One-forms](D10-oneforms.md)

## 1. The spatial square sum and its dual

For a finite family $v_j$ on spatial annuli of sizes
$\mu_j=2^j$ with a ball at zero, and $2\le b<\infty$,
$$
 \left\|\sum_j v_j\right\|_b
        \lesssim_b\left(\sum_j\|v_j\|_b^2\right)^{1/2}.
 \tag{1}
$$
Here the radii of the rescaled annuli stay in a fixed
compact subset of $(0,\infty)$. To verify (1), let
$u_j=\sum_{k\le j}v_k$, $u_{-1}=0$ and
$A=\max_j\|u_j\|_b$. Telescope $\int|u_j|^b$ up to a
maximizing index. In each difference subtract the real
linear term
$$
 b\,\operatorname{Re}\int
        |u_{j-1}|^{b-2}\overline u_{j-1}v_j\,dx .
$$
Taylor's formula bounds the integrated remainder by
$C_b A^{b-2}\|v_j\|_b^2$, using Hölder with the intermediate
points on the segment between the partial sums. The linear
term vanishes at $j=0$. For $j\ge1$ write
$v_j=\partial_i V_j^i$ by the multiplier
$-i\xi_i/|\xi|^2$ with a smooth annular cutoff. Then
$\|V_j\|_b\lesssim2^{-j}\|v_j\|_b$. Integration by parts,
the bound on the derivative of $|u|^{b-2}\bar u$ and
Bernstein bound the linear term by
$$
 C_b A^{b-2}\|v_j\|_b\sum_{k<j}2^{k-j}\|v_k\|_b .
$$
The integration by parts is valid by spatial exhaustion
since the undifferentiated product is integrable. Sum
the geometric convolution and divide by $A^{b-2}$ if
$A>0$. This proves (1) including tails. Taking the blocks
of one function and applying Bernstein gives
$H^{1-2/b}\subset L^b$.

For $V=L^p_K L^b_x$ with $2\le p,b<\infty$, use Minkowski
in $L^{p/2}_K$ after (1). Dualizing gives
$$
 \left\|\sum_j v_j\right\|_V
 \lesssim_{p,b}\|(\|v_j\|_V)_j\|_{\ell^2},\qquad
 \|(\|P_j G\|_{V'})_j\|_{\ell^2}\lesssim_{p,b}\|G\|_{V'}.
 \tag{2}
$$
For the second bound test a finite list against arbitrary
$w_j$ with $\sum\|w_j\|_V^2\le1$. The sum $\sum P_j^* w_j$
is bounded in $V$ by the first bound and uniform spatial
kernel norms. Take the supremum and increase the list.
Both formulas will be used at zero net frequency power.

## 2. One output and both energy orders

Assume D16a (1). Fix $s_0\in J$, a closed subinterval $K\subset J$
of length $h>0$ and $j\ge0$, $\lambda=2^j$. Put
$$
\begin{aligned}
 M_j(K)&=\min\big(h\lambda^{2/3},
                      \lambda^{-1/3}+h+\mathcal I(K)\big)^{1/4},\\
 \mathcal B_j(Z;K)&=\sup_{t\in K}\|P_j Z(t)\|_{\mathcal H^{1/2}}
      +\lambda^{-1/3} M_j(K)^{-1}
               \|P_j z\|_{L^4_K L^\infty_x}.
\end{aligned} \tag{3}
$$
Here $z$ is the first entry of $Z$. For free states we
may take the supremum in the first term on all of $J$.
For either $b=0,1$ we claim
$$
 \mathcal B_j(U(\cdot,s_0)D;K)
     \lesssim\lambda^{1/2-b}\|D\|_{\mathcal H^b}. \tag{4}
$$
This holds also for a fixed enlarged annular output at
each $j\ge1$ and a smooth enlarged ball at $j=0$.
First take smooth Sobolev data.

The first term is immediate by D16a (7) and the Fourier
weights on the output. For $j\ge1$ cut $K$ at successive
masses $\delta\lambda^{-1/3}$ of $(1+B^2)dt$. Include
the last positive remainder. The number of pieces is
at most
$$
 1+\delta^{-1}\lambda^{1/3}(h+\mathcal I(K)).
$$
On each piece $I$ use D15a (2) on $z$. For a second
estimate use D10a (2) on the unrestricted coordinate form
$dz$ with $\mathcal L(dz)=0$. For $P_j=P(D_x/\lambda)$
the required annular inversion is
$$
 P_j z=\lambda^{-1}\sum_{i=1}^2 Q^i(D_x/\lambda)\partial_i z,
 \qquad Q^i(\zeta)=\frac{-i\zeta_i}{|\zeta|^2}P(\zeta).
$$
Fix the thresholds once for the finite list of output
symbols. By D16a (7), the two bounds are
$$
 \|P_j z\|_{L^4_I L^\infty_x}\lesssim
 \lambda^{3/4}\min(1,\lambda|I|)^{1/4}
 \min\big(\|D\|_{\mathcal H^0},\lambda^{-1}\|D\|_{\mathcal H^1}\big).
$$
The short estimates use both wave signs. The initial
trace need not lie in $I$.

Add fourth powers. The sum of $\min(1,\lambda|I|)$
is bounded by both the piece count and $\lambda h$.
Since $3/4+1/12=5/6$, this gives
$$
 \|P_j z\|_{L^4_K L^\infty_x}\lesssim
 M_j(K)\lambda^{5/6-b}\|D\|_{\mathcal H^b}.
$$
At the ball $M_0=h^{1/4}$. Bernstein and D16a (7)
give the same conclusion from either order. This proves
(4) without commuting a projector through the evolution.

## 3. Input blocks and exact exponents

Project both entries of the canonical data. Let
$$
 a_k=\|P_k D\|_{\mathcal H^{1/2}},\quad
 w_{j-k}=2^{-|j-k|/2},\quad d_j=\sum_{k\ge0}w_{j-k}a_k .
$$
On input $P_k D$ the cost in (4) is at most
$C(\lambda/\mu_k)^{1/2-b}a_k$. Taking the better order
for each pair gives
$$
 \mathcal B_j(U(\cdot,s_0)D;K)\lesssim d_j,\qquad
 \|d\|_{\ell^2}\lesssim\|D\|_{\mathcal H^{1/2}} . \tag{5}
$$
The second inequality follows by discrete Young and
bounded overlap. This includes the input ball and all
large inputs returning to low output. The canonical
evolution does not preserve spatial annuli. The sum
over inputs is justified first for finite sums, then
by convergence at order one for smooth data. Equation
(5) extends free evolution by density to continuous
$\mathcal H^{1/2}$ traces.

Define the weights
$$
 A_{S,j}(K)=M_j(K)^{3/5},\qquad
 A_{S_0,j}(K)=\lambda^{-1/84} M_j(K)^{1/2}.
$$
For any state with finite right side and $O=S,S_0$,
$$
 \|P_j z\|_{O(K)}\lesssim A_{O,j}(K)\mathcal B_j(Z;K).
 \tag{6}
$$
In $S$ give weight $3/5$ to $L^4_K L^\infty$ and $2/5$
to $L^\infty_K L^2$. The power
$(3/5)(1/3)-(2/5)(1/2)$ vanishes. For $S_0$ use equal
weights to obtain $L^8_K L^4$ with power $-1/12$.
Spatial Bernstein from $4$ to $14/3$ costs $\lambda^{1/14}$.
This leaves $-1/84$. Equations (4) and (6) hold with
the same changes of output cutoff, by the same proof.

## 4. The time gains

With D16a (1) alone in the count, $M_j\lesssim1$.
This gives both unweighted free estimates by (2), (5)
and (6). To quantify the time gain invoke D13a (2) with
either face of $J$. Its initial norm is at most $E$.
Thus $\mathcal I(K)\lesssim h^{2/3} E^2$. At
$\lambda\le h^{-1}$ the first branch of (3) gives
$M_j\le h^{1/12}(\lambda h)^{1/6}$. At
$\lambda>h^{-1}$ the second branch gives
$M_j\lesssim h^{1/12}$. In particular
$$
\begin{aligned}
 A_{S,j}(K)&\lesssim h^{1/20},\\
 A_{S_0,j}(K)&\lesssim h^{3/56}
       \min\big((\lambda h)^{1/14},(\lambda h)^{-1/84}\big).
\end{aligned} \tag{7}
$$
The first estimate uses $1/20=(1/12)(3/5)$, and the
second uses $3/56=1/24+1/84$. The second line is even
square summable in $j$ with norm $O(h^{3/56})$, by
geometric sums on opposite sides of $\lambda=h^{-1}$.
Hence the $S_0$ blocks sum absolutely at this power.
For $S$ the high branch need not decay with $j$. Here
(2) retains the exact exponent. This proves the free
part of D16a (2).
