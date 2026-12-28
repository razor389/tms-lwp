# D18f · Endpoint summation and bounds for two solutions

23 December 2026 · [Source estimate](D18-frequency.md) · [Vertical return](D18-vertical.md)

## 1. Results in ordinary data

Write $a_j=\|P_j D_*\|_{\mathcal H^{1/2}}$ and use the
common weight of D18c (1) in $L_j$. Define
$$
 V_j=\sup_{t\in I}\|P_j\Delta F[t]\|_{\mathcal H^{1/2}}+
                  L_j(\Delta F).
$$
Under D18a §1 one has
$$
 \|(\mu_j^{b-1/2} V_j)_j\|_{\ell^p}
       \lesssim_{b,p} \|(\mu_j^{b-1/2}a_j)_j\|_{\ell^p} \tag{1}
$$
in the following cases,
$$
\begin{array}{c|c}
 b&p\\ \hline
 1/6<b<5/6&1\le p\le\infty\\
 5/6&1\\
 1/6&\infty .
\end{array}
$$
Here $p$ in $\ell^p$ is a sequence exponent, unrelated
to the plane. The data norm is equivalent to
$B^b_{2,p}\times B^{b-1}_{2,p}$ with the inhomogeneous
spatial projections. These are estimates on smooth
solutions. No assertion of density in the full space
at $p=\infty$ is needed.

For $1/3<\sigma<5/12$, allow the constants to depend
also on $\sigma$ and an upper bound for $E_\sigma$.
Then (1) holds for every $1\le p\le\infty$ on the
closed range
$$
             |b-1/2|\le d_\sigma=2\sigma-1/3 . \tag{2}
$$
In particular a bounded $H^{11/8}$ slope gives
$1/12\le b\le11/12$, including the Sobolev case $p=2$.
This extra bound is separate from the smallness at
$H^{4/3}$. At $\sigma=5/12$ there is a different
statement at $b=0,1$, given in §4.

## 2. Summing the source before the free propagation

Use the individual weight of D18e for the normal field
on $K$. For $\delta=b-1/2$ put
$$
 N_{b,p}(z;K)=\|(\mu_i^\delta B_i(z))_i\|_{\ell^p}.
$$
By D18e (1) the matrix for the weighted source is
$T_{jk}^{\delta}=2^{\delta(j-k)}T_{jk}$, followed by
the convolution kernel $2^{\delta(i-j)-|i-j|/2}$.
The latter has bounded $\ell^1$ norm for $|\delta|<1/2$.
We first bound the source matrix on $\ell^p$.

At $\sigma=1/3$ the near part has bounded row and
column sums of size $O(E_{1/3}^2)$. If $|\delta|<1/3$,
the far part is bounded by $C E_{1/3}^2$ times the
summable kernel $2^{-(1/3-|\delta|)|j-k|}$. At the
upper endpoint $\delta=1/3$ the column sums of the
far part are bounded by
$$
          \sum_{j>k}e_j + e_k\sum_{j<k}2^{-2(k-j)/3}
                     \lesssim E_{1/3}^2 .
$$
This is the $\ell^1$ estimate. At $\delta=-1/3$ take
the transpose to get the $\ell^\infty$ bound. Replacing
$e_j$ by its supremum before this step would leave the
triangular sum of D17g §5.

For $\alpha=\sigma-1/3>0$ and $|\delta|\le d_\sigma$,
the far part satisfies
$$
 T^\delta_{jk}\le e_{\max(j,k)}2^{-2\alpha\min(j,k)}
 \quad (|j-k|\ge5).
$$
Its sum over both indices is at most
$2(\sum_r e_r)\sum_{l\ge0}2^{-2\alpha l}$.
The near part also sums over both indices by
$2^{-\alpha\max(j,k)}$. This proves boundedness on every
$\ell^p$ there. Combining the matrices for $|\delta|<1/2$,
$$
 N_{b,p}(\mathcal T(B_{\mathcal V}z);K)
      \lesssim_{\sigma,b} h^{2/3}E_\sigma^2 N_{b,p}(z;K)
 \tag{3}
$$
in all cases of (1)–(2).

## 3. Recovering ordinary differences

Start on an interval of length at most $\ell\le1$ with
arbitrary smooth ordinary data for the vertical variation.
Change to normal canonical data at the initial face by
D17b (3). As in D18c (6) this costs a summable kernel
at $|\delta|<1/2$. D16b (5) uses the same kernel on
the free evolution $y$ of those data. By D17d (3),
$$
             w=y-\mathcal T(B_{\mathcal V}w).
$$
All norms are finite on the smooth path. Choose $\ell$
with $C_{\sigma,b}\ell^{2/3} E_\sigma^2\le1/2$ in (3)
and absorb. This gives the normal estimate from the
ordinary data in (1), with either time orientation.

Divide each half of $I$ from zero into at most
$\lceil1/\ell\rceil$ intervals. Restart with the terminal
normal traces, each controlled by the preceding estimate.
This gives the bound on the traces on all of $I$.
Now restart on $K$ at its left face, subdividing if needed.
Both branches defining the individual $M_i$ increase
under interval inclusion since $\mathcal I$ integrates
a nonnegative function. Hence we may use $M_i(K)$ on all
pieces and add by the triangle inequality. The finite
iteration depends only on the stated bounds. Use D18c (6)
to return to ordinary data and replace the individual
weight by the common one. Finally use D18b (2), first
on finite lists. This proves (1)–(2).

There is a simultaneous estimate for all intervals,
$$
               V_i\lesssim\sum_k 2^{-|i-k|/3}a_k . \tag{4}
$$
On each fixed graph solve the linearized equation with
ordinary data $P_k D_*$. Apply the two endpoint estimates
just proved for the variation. Finite overlap at input
gives the smaller of $2^{(k-i)/3}$ and $2^{(i-k)/3}$
times $C a_k$. Sum the variations at fixed output and
then integrate along the original segment. Smooth linear
energy identifies the sum. For $1/6<b<5/6$, multiply
the right side of (4) by $C\mu_i^\delta$ to get the
sequence $d_i$ in D18d §3 by Young and D18c (2).
The sharper endpoint sums in (1) used the matrix of
§2 before taking this majorant.

## 4. At the two energy orders

If $E_{5/12}$ is bounded, for $b=0,1$ we have
$$
 \sup_{t\in I}\|\Delta F[t]\|_{\mathcal H^b}
    +\sup_i\mu_i^{b-1/2}L_i(\Delta F)
       \lesssim_{E_{5/12}}\|D_*\|_{\mathcal H^b}. \tag{5}
$$
Here the time supremum is outside the Hilbert norm.
The outer kernel of §2 has lost summability at these
two orders. Instead use
$$
 N^*_{b}(z;K)=\sup_K\|Z_z\|_{\mathcal H^b}
                       +\sup_i \mu_i^\delta B_i(z).
$$
The free estimate follows from D16a (7) and D16b (4).
For one projected source use D17g §2. At each $t$ take
the portion of $G_j$ between the data time and $t$,
with the appropriate sign. Pull it to the data time
by pairing against free solutions at $1-b$, then use
D16a (7) to propagate to $t$. The result for the first
term is $C\mu_j^\delta A_{\theta,j}\|G_j\|_{R_\theta'}$.
The same bound for the second term follows from D18e (3)
since $\mu_i^\delta 2^{-|i-j|/2}\le\mu_j^\delta$.

Repeat the source estimates of D18e with this bound,
then sum absolutely. Since $\alpha=1/12$ and
$|\delta|=d_\sigma=1/2$, §2 gives
$$
\begin{aligned}
 N^*_b(\mathcal T(B_{\mathcal V}z);K)
   &\lesssim h^{2/3}\sum_{j,k}T^\delta_{jk}\mu_k^\delta B_k(z)\\
   &\lesssim h^{2/3} E_{5/12}^2 N^*_b(z;K).
\end{aligned}
$$
Absorb and iterate as in §3. For ordinary traces use
D17b (3) directly at orders zero and one. For the fourth
norm use D18c (3) since $7/12>1/2$. Parameter integration
proves (5). The same single input proof of (4) now gives
exponent $1/2$ there under this additional bound. For
$1/3<\sigma<5/12$, (2) gives exponent $d_\sigma$ by
the same argument.
