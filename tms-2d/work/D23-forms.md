# D23d · A common bound for the second forms

23 December 2026 · [Cell bounds](D23-blocks.md) · [Truncations](D19-summation.md) · [Jacobi source](D18-frequency.md)

## 1. The additional information in the initial norms

We prepare the proof of D23b (1) at the two Besov
endpoints. In this part and D23e use the global bound
$R^{1/3}M\le c^{1/3}$, as holds at the prescribed $R$.
Keep $W=P(R\,\cdot)$ and its tilde from D23a.
We will use the small sequence
$$
 g_j=\mu_j^{4/3}\|P_j(W,\widetilde W)\|_2\quad (j\ge1),
 \qquad \|g\|_{\ell^2}\lesssim R^{1/3} M .
$$
The full low block at $j=0$ need not be small. For the
Besov estimates put $\omega_j=1$. A second choice
$\omega_j=(1+j)^{1/4}$ will give a sufficient condition
for the two Sobolev endpoints. In both cases write
$L_\omega=\|(\omega_j g_j)_{j\ge1}\|_{\ell^2}$.

Consider all pairs $X_i,Y_i$ of D23a §3 on close cells,
in their normalized charts. Include simultaneous smooth
truncations $S_N$ there and each point of the straight
segment between the truncated perturbation data.
For any such datum $Z$ there is a common sequence $a_j$
such that
$$
 \|P_j Z\|_{\mathcal H^{7/3}}\le a_j,\qquad
 \|\omega a\|_{\ell^2}
     \lesssim \delta+R^{1/3} M + L_\omega . \tag{1}
$$
Here and below the sequence is independent of the
cell, plane, path parameter and truncation. For $\omega=1$
the bound can be made arbitrarily small by first fixing
$\delta$ small and then choosing $c$ small. For the other
weight we require only finiteness with a prescribed bound.

This is stronger than a uniform bound on the norm of
each datum. We will use it before summing the differences
of solutions. There is no square sum over cells in (1).

## 2. Low and high spatial inputs

Before the change of chart split the data at $S_0$.
For every integer $m\ge1$,
$$
       \|\partial_y^m S_0 W\|_\infty\lesssim_m
                             \|W\|_{\dot H^{4/3}} .
$$
The squared Cauchy–Schwarz kernel has finite integral
$\int_{|\xi|\le2}|\xi|^{2m-8/3}\,d\xi$. Apply D23a §2
to the low data alone. After subtracting their own plane
and mean, derivatives of the velocity remainder and the
gradient of the height remainder, including order zero,
are bounded on $B_5$ by $C_m R^{1/3}M$. Use the fundamental
theorem of calculus for order zero. The mean condition
then bounds the height itself. Multiplication by $\chi$
gives arbitrarily rapid block decay with this same cost.
The plane correction in $Y_i$ gives rapid decay with
cost $C\delta$.

For the high part the sum over $l\ge1$ is the full
complement of $S_0$. Invert a spatial derivative on
each height annulus. The $\mathcal H^{7/3}$ cost of that
block is $C g_l$. Before subtracting the affine terms,
the localization estimate in D23b §2 gives the output
bound $C\sum_{l\ge1}2^{-2|j-l|} g_l$ uniformly in the cell.
The sampled high slope is bounded by
$C\sum_{l\ge1}\mu_l^{-1/3}g_l$ by Bernstein. The mean
height has the same bound. These two terms occur with
fixed smooth profiles.

Returning to normalized data mixes only finitely many
neighboring indices as in D23b §3, also for the term
with the derivative of the cutoff height. The additional
$S_N$ is uniformly bounded on each block. Therefore
a fixed multiple of
$$
    2^{-j}(\delta+R^{1/3}M)+
                          \sum_{l\ge1}2^{-|j-l|}g_l
$$
suffices for $a_j$. This proves (1), since the weight
ratio costs at most $(1+|j-l|)^{1/4}$.

## 3. Propagating the common sequence

For the smooth graph from $Z$ use $q=dF$ in its
normalized chart. Let $Z_{j,r}$ denote the unit norm of
D23b §1. We claim that on every graph in §1,
$$
 Z_{j,4/3}(q)\lesssim
           \sum_l2^{-|j-l|/2}a_l . \tag{2}
$$
Apply D19d (1) to the successive truncations of $Z$
itself at height order $7/3$ with $m=2$. Choose the
smallness with room for this further cutoff. The
increments at input $l\ge j$ contribute at most
$C2^{-(13/6)(l-j)}a_l$. For $l<j$ they cost
$$
 C2^{-2(j-l)/3}\sum_{k\le l}2^{-2(l-k)/3}a_k .
$$
Sum first over $k\le l<j$ for each $k$, absorbing the
factor $j-k$ by weakening the decay to $1/2$.
D19d §§3–4 identify the sum with this same solution.
All temporal suprema are inside these estimates.
This step uses only the interior half-order comparison
for increments.

Use the two lists of components from D18e §2,
$U=\Theta_{\mu\nu}$ and $V=\varrho\Theta^{\mu\nu}$.
Both are sums of spatial derivatives of $q$ multiplied
by smooth functions of $q$, by D19e §4, also for the
time entries. Since $\sup_I\|q\|_{H^{4/3}}$ is small,
D19e §3 at $\gamma=1/3$ bounds the block map for those
products from $l$ to $j$ by $C2^{-|j-l|/2}$ on
$Z_{l,1/3}(\partial_x q)$. Indeed for $j>l+4$ the
trace and fourth norm decays are at least $1,3/4$,
and for $l>j+4$ at least $5/3,2/3$. Use Bernstein
on $\partial_x q$ in (2). Consequently for every graph
$$
 \sum_{U,V} Z_{j,1/3}(U,V)\le c_j,\qquad
 c_j=C\sum_l2^{-|j-l|/3}a_l .
$$
This dominates the component bounds in D18e §2 on
every observation interval by $M_j(h)\lesssim h^{1/12}$,
adjusting $C$ once. In particular $\|\omega c\|_2
\lesssim\|\omega a\|_2$.

## 4. A single matrix on the segment graphs

Put $\varepsilon=\delta+R^{1/3}M$. For $r=\max(j,k)$ set
$$
\begin{aligned}
 e_r &=\sum_{n\ge\max(0,r-4)}
         2^{-|n-r|/12}c_n\sum_{m\le n}2^{-(n-m)/12}c_m,\\
 T_{jk}&=\begin{cases}
     \varepsilon^2,& |j-k|\le4,\\
     e_r\,2^{-|j-k|/3},& |j-k|\ge5 .
 \end{cases}
\end{aligned}
$$
The indices are nonnegative. Constants independent of
the graph are allowed outside the matrix. We have
$$
 \sum_r e_r\lesssim\varepsilon^2,\qquad
 \sum_r \omega_r^2 e_r\lesssim\|\omega a\|_2^2 . \tag{3}
$$
Indeed move one weight to $n$ and one to $m$, at most
a polynomial cost in the two differences. Sum first
in $r$, then apply Cauchy–Schwarz and discrete Young.

For the canonical state $Z_z=(z,-\varrho H^{0\beta}
\partial_\beta z)$ use $B_j(z)$ of D18e §1 on a
closed interval $K$ of length $0<h\le1$. Its fourth
term uses the individual weight with $\mathcal I(K)$
of this graph. Let $\mathcal T$ invert
$\varrho\square_{\mathbf g}$ with zero data at a face.
D18e (1), at $\sigma=1/3$, now gives
$$
 B_i(\mathcal T(\varrho\Theta_{\mu\nu}\Theta^{\mu\nu}z))
 \lesssim h^{2/3}\sum_{j,k} 2^{-|i-j|/2} T_{jk} B_k(z).
 \tag{4}
$$
Here $j$ projects the source, $k$ the incoming scalar
and $i$ the propagated output. The contraction is signed.
For $|j-k|\ge5$ the larger form frequency $n$ is at
least $r-4$. The two remaining factors in D18e (4) have
decay $1/12$ in $n-r$ and $1/4$ in $n-m$, respectively.
This is why the same $e_r$ suffices. No supremum over
graphs is taken after estimating $\sum e_r$.
