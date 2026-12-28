# D18e · Keeping the two frequencies of the second form

23 December 2026 · [Previous estimate](D17-orders.md) · [Block weights](D18-vertical.md)

## 1. A refinement for the Jacobi source

We refine D17g (7) before summing the projected source.
The main point is that a large separation between the
incoming wave frequency and the outgoing source frequency
requires a large frequency in the coefficient.

Work on any graph of the segment over the interval $K$
in D18a. Put
$$
 \tfrac13\le\sigma\le\tfrac5{12},\qquad
 \alpha=\sigma-\tfrac13,\qquad d_\sigma=\tfrac13+2\alpha .
$$
Write $B_{\mathcal V}=\varrho\Theta_{\mu\nu}\Theta^{\mu\nu}$.
For the moment let $M_j$ be the individual weight of D17g (1)
on this graph. For a smooth scalar $z$ write
$$
 B_j(z)=\sup_K\|P_j Z_z\|_{\mathcal H^{1/2}}
          +\mu_j^{-1/3}M_j^{-1}\|P_j z\|_{L^4_K L^\infty_x},
 \qquad Z_z=(z,-\varrho H^{0\beta}\partial_\beta z).
$$
Let $\mathcal T G$ be the scalar solution with
$\varrho\square_{\mathbf g}\mathcal T G=G$ and zero
data at any one $s\in K$.

**Claim.** There is a nonnegative sequence $(e_r)_{r\ge0}$
depending on the graph and $K$ with
$\sum_r e_r\lesssim E_\sigma^2$. For $r=\max(j,k)$ put
$$
 T_{jk}=
 \begin{cases}
 E_\sigma^2\,2^{-\alpha r},& |j-k|\le4,\\
 e_r\,2^{-2\alpha r}2^{-|j-k|/3},& |j-k|\ge5.
 \end{cases}
$$
For smooth Sobolev heights $z$,
$$
 B_i(\mathcal T(B_{\mathcal V}z))
 \lesssim_\sigma h^{2/3}
       \sum_{j,k\ge0}2^{-|i-j|/2}T_{jk}B_k(z). \tag{1}
$$
The constant is finite at $\sigma=1/3$. Its bounds for
$\sigma>1/3$ need not be uniform as $\sigma$ decreases
to $1/3$. The separate factor $2^{-2\alpha r}$ will
allow a larger range if $E_\sigma$ is controlled.

## 2. Putting the metric factors inside the projections

Write $B_{\mathcal V}$ as a finite sum of $U V$ with
$U$ a component of $\Theta$ and $V$ the corresponding
component of $\varrho\Theta^{\mu\nu}$. By D14a (2),
for $Z=U,V$ the sequences
$$
 c_j(Z)=\mu_j^\sigma\sup_K\|P_jZ\|_2+
       h^{-1/12}\mu_j^{\sigma-5/6}
                                      \|P_jZ\|_{L^4_K L^\infty}
$$
have $\ell^2$ norm $\lesssim E_\sigma$. For $U$ apply
the bound on each half meeting $K$ and add, since
each length is at most $h$. For $V$ one must justify
multiplication before using any Fourier support.

Let $A$ denote any component of $\varrho H H$. It satisfies
D18c (4). At orders zero and one it is a multiplier by
D17b §2, giving the summable kernel
$\min_{d=0,1}2^{(\sigma-d)(i-k)}$ for the weighted
$L^\infty_K L^2_x$ blocks. For the fourth norms use (5)
of D18c. The cost when $|i-k|\ge5$ is at most
$$
 C E_{1/3}\mu_i^{\sigma+1/6}
       \mu_{\max(i,k)}^{-4/3}\mu_k^{5/6-\sigma}.
$$
For $i\ge k$ this equals $C E_{1/3}\mu_k^{-1/3}$
times $2^{-(7/6-\sigma)(i-k)}$. For $k>i$ it is
$C E_{1/3}\mu_i^{-1/3}$ times
$2^{-(1/2+\sigma)(k-i)}$. Neighboring frequencies
use boundedness of $A$. This proves the assertion.

Let $c_j$ denote the sum of these sequences over the
fixed list of components. For $0\le\theta\le1$ define
$R_\theta=L^{4/\theta}_K L^{2/(1-\theta)}_x$,
with the limiting exponents $\infty$. Interpolation gives
$$
\begin{aligned}
 \|P_j Z\|_{R_\theta}
    &\le h^{\theta/12}\mu_j^{5\theta/6-\sigma}c_j,\\
 \|P_k z\|_{R_\theta}
    &\lesssim h^{\theta/12}\mu_k^{5\theta/6-1/2}B_k(z).
\end{aligned} \tag{2}
$$
The second line uses $M_k\lesssim h^{1/12}$ on the
individual graph. Both estimates include the ball.

## 3. Projected source and the near frequencies

For $G_j=P_j G$ and $\theta\in[0,1]$,
D17g (3) gives
$$
 B_i(\mathcal T G_j)\lesssim
    2^{-|i-j|/2} A_{\theta,j}\|G_j\|_{R_\theta'},\qquad
 A_{\theta,j}=\mu_j^{5\theta/6-1/2}M_j^\theta . \tag{3}
$$
The prime uses conjugate exponents, in particular
$L^1$ against $L^\infty$. No duality with the entire
dual of $L^\infty$ is needed. This is the retarded
bound with its diagonal limit and both time orientations.
The exponent on the free test in (3) is exactly the
one on the second line in (2).

First let $|j-k|\le4$, $G_j=P_j(U V P_k z)$.
For $\alpha=0$ use
$\|U\|_{L^{10}L^{10/3}}+\|V\|_{L^{10}L^{10/3}}
 \lesssim h^{1/30}E_{1/3}$ by D17c (3) and bounded
metric coefficients. Use $\theta=3/5$ in (3) and
the same weight on the wave in (2). D17c (4) and
boundedness of $P_j$ give
$$
 A_{\theta,j}\|G_j\|_{R_\theta'}
       \lesssim h^{2/3}E_{1/3}^2 B_k(z).
$$

For $\alpha>0$ give each form the weight
$\beta=2/5+3\alpha/5$ and each wave, including the
free test, $\theta=3/5-3\alpha/5$. Each of the four
frequency powers in (2) is $-\alpha/2$. Sum the two
form bounds using $\sum_l\mu_l^{-\alpha/2}c_l
\lesssim_\alpha E_\sigma$. The remaining wave factors
give $2^{-\alpha r}$ up to a constant. Since the four
weights sum to two, their spatial reciprocals sum to
one, their time reciprocals to $1/2$. Thus the time
power is $1/2+2/12=2/3$ after Hölder, proving the
first line of the claim.

## 4. Separated frequencies

Let $|j-k|\ge5$, $r=\max(j,k)$, $l=\min(j,k)$.
Decompose the two form factors with indices $n\ge m$,
taking both assignments and counting equality once.
For $P_j((P_n U)(P_m V)P_k z)$ to be nonzero one needs
$n\ge r-4$. Indeed the largest wave annulus starts
at $\mu_r/2$ and the other three radii would otherwise
each be at most $\mu_r/16$. This uses the Fourier
support of the full projected factors of §2.

Use the following four interpolation weights.
$$
 \begin{array}{c|cccc}
 \text{factor}&\text{form at }n&\text{form at }m&
              \text{wave at }r&\text{wave at }l\\ \hline
 \text{weight}&0&7/10&3/10&1
 \end{array}
$$
If $j=r$, the test in (3) has weight $3/10$ and
the input wave weight one. If $k=r$, interchange them.
The spatial kernel norm of $P_j$ is bounded even when
the source is estimated in $L^1_x$. The four weights
sum to two, so the time gain is again $h^{2/3}$.
Apart from $c_n c_m B_k(z)$ the base-two frequency
exponent from (2)–(3) is exactly
$$
\begin{aligned}
 -\sigma n+(7/12-\sigma)m-r/4+l/3
   &=-\tfrac13(r-l)-2\alpha r\\
   &\quad -(2\sigma-7/12)(n-r)\\
   &\quad -(7/12-\sigma)(n-m).
\end{aligned} \tag{4}
$$
Both coefficients on the last two differences are at
least $1/12$. The possible negative part of $n-r$ is
bounded. Thus up to a fixed constant we may use
$$
 e_r=\sum_{n\ge\max(0,r-4)}
          2^{-|n-r|/12} c_n
                   \sum_{0\le m\le n}2^{-(n-m)/12}c_m .
$$
Sum first in $r$, then use Cauchy–Schwarz and discrete
Young. This gives $\sum_r e_r\lesssim\sum_n c_n^2$.
Together with (3) this proves (1). The decomposition
is justified on smooth data by finite truncations.
The factors converge in arbitrarily high Sobolev norms
uniformly on $K$, so the sources converge in $L^1_KL^2$.
Use D16d (4) at order zero and fixed-output Bernstein
to identify the limits.
