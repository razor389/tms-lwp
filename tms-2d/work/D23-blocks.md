# D23b · Frequency estimates in physical coordinates

23 December 2026 · [Stability](D23-stability.md) · [Fixed chart](D19-dependence.md) · [Summation](D19-summation.md)

## 1. Input and output norms

Write $\mu_j=2^j$, $j\ge0$, and let $P_{j,R}$ have the
symbol of $P_j$ evaluated at $R\xi$. This includes a ball at
$j=0$. Use the weight of D19a §2,
$$
 M_j(h)=\min(h\mu_j^{2/3},\mu_j^{-1/3}+h+h^{2/3})^{1/4}.
$$
In the notation of D23a, put
$$
\begin{aligned}
 Z^R_{j,r}(F)&=\mu_j^r\sup_{I_R}\|P_{j,R}F(t)\|_2\\
   &\quad + R^{3/4}\mu_j^{r-5/6}
     \sup_{J}\frac{\|P_{j,R}F\|_{L^4_J L^\infty_x}}{M_j(|J|/R)},\\
 V^R_{j,b}(F)&= Z^R_{j,b}(F)+R Z^R_{j,b-1}(dF),\\
 A^R_{j,b}(f,v)&=\mu_j^b\|P_{j,R} f\|_2+
                        R\mu_j^{b-1}\|P_{j,R}v\|_2.
\end{aligned}
$$
Take all closed $J\subset I_R$ with $0<|J|\le R$.
The interval supremum precedes the frequency sum,
including for the ordinary velocity.

Under D23a, for $1/6<b<5/6$, $1\le p\le\infty$,
$$
 \|(V^R_{j,b}(\Delta\phi))_j\|_{\ell^p}
       \lesssim_b \|(A^R_{j,b}(\Delta D))_j\|_{\ell^p}. \tag{1}
$$
The constants allow the same dependence as D23a.
For $p=2$ the right hand norm is equivalent to
$W_R^b(\Delta D)$. The stronger endpoint statements
are proved separately in D23d–e.

At $R=1$ omit the superscript. With $U$ from D23a §2
each physical expression equals $R^2$ times its unit
counterpart. For the fourth norm the height costs $R$
and time contributes $R^{1/4}$. The derivative has
one fewer factor of $R$. It suffices to work at unit scale.

## 2. Multiplication and summation at separated frequencies

Let $\lambda_i$ be translates of a fixed smooth compactly
supported function on the lattice. The partition of
D22b §2 has this form by periodicity. Write $\|\cdot\|_2$
also for $L^2_x(\ell^2_i)$ on arrays. For an input block
at $l$ and output at $j$, localization and synthesis
$$
       u\mapsto(\lambda_i u)_i,\qquad
       (u_i)_i\mapsto\sum_i\lambda_i u_i
$$
have $L^2$ norm $\lesssim_N2^{-N|j-l|}$ for every
integer $N>0$. Indeed apply D22a (5) at $N,-N$ and take
the smaller bound. Individual translations of the entries
are harmless. The same bound holds with a cutoff on one
cell alone.

For the fourth norm, if $u_{i,l}$ are blocks at $l$,
$$
 \left\|P_j\sum_i\lambda_i u_{i,l}\right\|_{L^4_KL^\infty}
 \lesssim_N 2^{-N|j-l|}
       \left(\sum_i\|u_{i,l}\|_{L^4_KL^\infty}^2\right)^{1/2}. \tag{2}
$$
At each time use the supremum of the input norms over $i$.
For $j>l$ differentiate the products through even order
$N$ and invert on the output. Bounded overlap gives the
cost $C_N2^{Nl}$ before inversion. For $l>j$ invert
$(-\Delta_x)^{N/2}$ on the input annulus, obtaining a
factor $2^{-Nl}$ with uniformly integrable normalized
kernels. Move derivatives onto the output kernel and the
cutoffs. Each derivative costs at most $C2^j$. In the
integral against the translated kernel the differentiated
cutoffs have bounded overlap at every integration point.
This includes $j=0$. For $j=l$ use the kernel bound directly.
Then $L^4_K\ell_i^\infty$ is bounded by $\ell_i^4 L^4_K$
and hence by $\ell_i^2 L^4_K$.

The ratios $M_l(h)/M_j(h)\le 2^{|j-l|/6}$ from D19a (2)
cost a fixed exponential in the separation. Choosing a
larger $N$ absorbs all such factors and the frequency
powers. In $d(\lambda_i u_i)$ the term $d\lambda_i\,u_i$
costs the height bound, since its target order is lower.

## 3. Uniform bounds on a single chart

At unit scale put $a_l=A_{l,1/2}(\Delta(f,v))$ and
$a_{i,l}=A_{l,1/2}(\eta\,\Delta(f,v)(i+\cdot))$.
For any fixed large $N$ we have
$$
\begin{aligned}
 \|(a_{i,l})_i\|_2 &\lesssim_N \sum_m 2^{-N|l-m|}a_m,\\
 m_i^*&=|\Delta h_i|+|m_i|
           \lesssim_N\sum_l 2^{-Nl}a_{i,l} .
\end{aligned} \tag{3}
$$
Here $m_i$ denotes the averaged slope difference in D23a §4.
The second line follows by inserting enlarged annular
projections on the smooth tests in D23a §2. The ball
uses the unprojected test norms. In particular it costs
no point evaluation of an input block.

For close planes take $G_i$ from D23a §3. Then
$$
        V_{j,1/2}(G_i)\lesssim
                         \sum_l 2^{-|j-l|/3} a_{i,l} . \tag{4}
$$
Indeed the input is the cutoff difference minus a cutoff
of $\Delta h_i$. Its block bounds follow from §2 and (3).
The affine chart of D21b (2) has spatial singular values
bounded above and below. It mixes only a bounded number of
neighboring annuli, with the ball also meeting a fixed
number. Translations depending on time preserve both
spatial norms. On each such block spatial differentiation
in the velocity conversion costs $C\mu_j$ and the target
order is one lower. The time conversion costs $n_p^{-1/4}$
in the fourth norm with $M_j(n_p h)\le M_j(h)$. Apply
D19d (5) in the normalized chart and return, restoring
the smooth offset. The exponentially decreasing kernels
of §2 preserve the decay in (4).

For distant planes we have the stronger estimate
$$
       V_{j,b}(G_i)\lesssim_b 2^{-j(7/3-b)}m_i^*,
                       \qquad 0<b<1 . \tag{5}
$$
Use D19a (3) for each solution separately and the
same chart comparison. The cutoff affine terms have
rapid block decay by $h^{1/4}\le M_j(h)$. Equation (5)
also gives (4) by (3).

## 4. The physical frequency sum

Apply §2 to the sum in D23a §4. At each fixed output
we may take the temporal suprema before the cell square
sum on the right. Thus
$$
 V_{j,1/2}(\Delta U)
  \lesssim_N \sum_l2^{-N|j-l|}
                   \|(V_{l,1/2}(G_i))_i\|_2
  \lesssim \sum_m2^{-|j-m|/3}a_m .
$$
For finite lists this follows by (2)–(4) and Minkowski.
For the full series the tails converge in the trace norm
of D23a. At any fixed output Bernstein and
$h^{1/4}/M_j(h)\le1$ give convergence also in the
weighted fourth norm. The input dyadic expansions can
first be summed in the top Sobolev order on each chart.

Return to physical variables. Reweighting gives
$$
 V^R_{j,b}(\Delta\phi)\lesssim
 \sum_m 2^{(b-1/2)(j-m)-|j-m|/3} A^R_{m,b}(\Delta D).
 \tag{6}
$$
Both tails of the kernel sum for $1/6<b<5/6$, which
proves (1). The argument needs only the local smallness
of D23a, with no global frequency envelope assumption.

At $b=5/6$ (6) has a triangular part $\sum_{m\le j}A_m$.
At $b=1/6$ the direction is reversed. Even the respective
$\ell^1$ and $\ell^\infty$ conclusions would fail for
these numerical operators. The separate endpoint estimates
of D19f (3) on each cell by themselves present another
problem. Interchanging $\ell^2_i\ell^p_j$ and
$\ell^p_j\ell^2_i$ on the identity matrix of size $n$
changes $\sqrt n$ into $n^{1/p}$. One needs both
directions for localization followed by synthesis.
D23d–e keep the information about the two factors of
the second fundamental form before the triangular estimate.
