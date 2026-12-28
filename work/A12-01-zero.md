# A12-01 · What happens at zero block weight

21 December 2026 · [Synthesis](A12-01-synthesis.md) · [Tests](A12-01-tests.md) · [Result](A12-01.md)

Use the notation of (S1)–(S6). The first failed line of the
original argument at $a=0$ would be
$$
 K_{0,M}(d')=\min(1,2^{-Md'})\ \stackrel{?}{\in}\ell^1(\mathbb Z).
 \tag{Z1}
$$
This kernel is one for every $d'\le0$. Even $J=0$ does not
repair this particular convolution. We give the exact alternative
for the **projected** norms.

For fixed nonzero smooth compact $\kappa$, $2\le p,b_1\le\infty$,
$2\le c\le\min(p,b_1)$ finite, $1\le d\le\infty$, let
$\mathcal N_J$ be the least constant in
$$
 \big\|(\|P_k^x\mathcal T_R v\|_{Y_R})_k\big\|_{\ell^d_k}
        \le \mathcal N_J\|(A_j)_j\|_{\ell^d_j},\qquad R=2^{-J}.
$$
Then, with $1/\infty=0$ and $s_+=\max(s,0)$ for a scalar $s$,
$$
 \boxed{\displaystyle
 \mathcal N_J\simeq R^{1/p+3/b_1}
 \begin{cases}
 1,& c<b_1,\\
 (1+J)^{(1/d-1/p)_+},& c=b_1 .
 \end{cases}} \tag{Z2}
$$
Constants can depend on the fixed profiles and exponents.
At $c=2$ the triples $(p,b_1,d)=(3,6,1),(2,\infty,2)$ have no
loss. For $X_0$ the triple $(\infty,2,2)$ gives $\sqrt{1+J}$.
For static $L^2$ the bound is uniform after the volume factor.
These are operator norms for arbitrary lists.

## Common input for the low outputs

For $c<b_1$ the upper bound is (S5). For $c=b_1$, $k>J$
is again covered by the same convolution. The following step
treats $0\le k\le J$ simultaneously. For $j\le4$ take
$\eta_j=\kappa$, and for $j>4$ take
$\eta_j=(1-S^z_{j-4})\kappa$. The separation in (S4) applies
to **every** $k\le J$ with this choice. Thus in $(\tau,y)$
all these outputs are $B_{k,J}W$ for the same function
$$
 W(\tau,y)=\sum_j\sum_i \eta_j(y-i)v_{i,j}(\tau,y-i),\qquad
 \|W\|_{L^p_\tau L^{b_1}_y}\lesssim\|(A_j)_j\|_{\ell^d}.
$$
Indeed (S3) bounds the sum at each $j$ by $C_M2^{-Mj}A_j$,
enlarging the constant for $j\le4$.

For each time and $2\le b_1<\infty$ we have
$$
 \left(\sum_{k=0}^J\|B_{k,J}W\|_{b_1}^{b_1}\right)^{1/b_1}
       \lesssim_{b_1}\|W\|_{b_1}. \tag{Z3}
$$
At $b_1=2$ this is Plancherel and bounded frequency overlap.
For $b_1>2$ use the uniform $L^\infty$ operator bound $C$.
At level $\lambda>0$ the part of $W$ of size at most
$\lambda/(2C)$ contributes at most $\lambda/2$ at every output.
Apply Chebyshev and the square estimate to the rest, obtaining
$$
 \sum_{k=0}^J|\{y:|B_{k,J}W|>\lambda\}|
 \lesssim\lambda^{-2}\int_{|W|>\lambda/(2C)}|W|^2\,dy .
$$
Integrate against $b_1\lambda^{b_1-1}d\lambda$ and interchange
the positive integrals. This proves (Z3). Since $p\ge b_1$,
$\ell^p_k L^p_\tau L^{b_1}_y$ on these outputs is bounded by
$L^p_\tau\ell^{b_1}_k L^{b_1}_y$, also for $p=\infty$.
Comparing $\ell^d$ to $\ell^p$ over $J+1$ indices gives (Z2)
after restoring $R^\alpha$. This proof uses the limiting
argument at $a=0$ in [the synthesis note](A12-01-synthesis.md).

## Tests of the operator norm

For the lower bound independent of $J$ after scaling, use one
cell with $v_0(z)=\overline{\kappa(z)}e^{2\mathrm i z^1}$ constant
in time. Its input norm is a finite fixed number. At $k=J+1$
the normalized multiplier is the unit-chart annulus $P_1$.
It is one at $2e_1^{\rm flat}$ and the Fourier transform of
$\kappa v_0$ there is nonzero. This gives $c_0R^\alpha$
in (Z2), and $c_a R^{\alpha-a}$ for the positive weights
in (S5) with their corresponding weighted input norms.
Here the imaginary unit is $\mathrm i$ and $i$ indexes a cell.
For real cutoffs a bound for all real inputs gives the complex
bound up to a factor two by taking real and imaginary parts.

Suppose $c=b_1$ and $d<p$. Take $J\ge1$, a nonzero Schwartz
$\psi$ with Fourier support in a sufficiently small ball about
zero and $\zeta\in C_c^\infty((0,1))$ of maximum one.
Let $g=\overline\kappa$, $\zeta_k(\tau)=\zeta(J\tau-k+1)$ for
$1\le k\le J$, and
$$
 v_i(\tau,z)=g(z)R^{3/b_1}\psi(R(i+z))
           \sum_{k=1}^J\zeta_k(\tau)e^{\mathrm i2^{k-J}(i_1+z^1)}.
 \tag{Z4}
$$
Time supports are disjoint. On each cell all spatial derivatives
through any fixed order $M$ are bounded by
$C_M R^{3/b_1}\langle Ri\rangle^{-6}$ on a fixed compact support
since $2^{k-J}\le1$. Passing $M$ even derivatives to annular
inputs and summing over the lattice gives $A_j\lesssim_M2^{-Mj}$
for every $j\ge0$, treating the ball directly. Thus the input
norm is uniformly bounded even with continuous paths.

At the rescaled times in the $k$th window the physical output
is
$$
 R^{3/b_1}\zeta_k(t/R)\psi(x)e^{\mathrm i2^k x^1} H(x/R),
       \qquad H(y)=\sum_i(\kappa g)(y-i).
$$
This smooth periodic factor has positive mean $\int|\kappa|^2$.
All nonzero Fourier modes shift by $2\pi n/R$, $0\ne n\in\mathbb Z^3$,
outside $P_k^x$ since $k\le J$ and $2\pi-1>2$.
The unshifted profile after projection has $L^{b_1}$ norm bounded
below uniformly. Pair with $\psi(x)e^{\mathrm i2^kx^1}$ using
complex conjugation in the integral. The symbol of $P_k$ is
at least $1/2$ on its Fourier support by continuity at
$2^k e_1^{\rm flat}$ for the fixed dilated symbol. Hölder gives
the lower bound. Consequently each such output contributes
$\gtrsim R^\alpha J^{-1/p}$. Taking $\ell^d$ proves the remaining
lower bound in (Z2). Lattice truncation at each fixed $J$ also
gives finite examples by the rapidly decreasing cell tails.

## Block convergence versus function convergence

At $a=0$ even finite $d$ need not give an unprojected $Y_R$
limit. For example let $b_1=\infty$, $d=2$, $J=0$, take one
cell constant in time, and choose $z_*$ with $\kappa(z_*)\ne0$.
Let $\omega$ be real Schwartz with Fourier support in a fixed
annulus and $\omega(0)=1$. Use
$$
 v_0(z)=\sum_{j\ge1}j^{-1}\omega(2^j(z-z_*)).
$$
This converges absolutely in $L^1$, and the input block norms
belong to $\ell^2$ by finite overlap and uniform kernel bounds.
For $|z-z_*|\simeq2^{-n}$ all terms through $j=n-C$ contribute
at least $1/(2j)$ with a fixed large $C$. The rest cost $O(1/n)$
by rapid decay and the bounded transition range. Thus $\kappa v_0$
is essentially unbounded. This leaves the projected assertion
(Z2) intact. For $d=1$ the unweighted block sum already supplies
function convergence by the triangle inequality.
