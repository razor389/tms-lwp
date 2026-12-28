# D23e · Besov endpoints and a logarithmic Sobolev bound

23 December 2026 · [Common coefficients](D23-forms.md) · [Canonical estimates](D18-endpoints.md) · [Velocity](D19-momentum.md)

## 1. Statements at the boundary orders

Assume the global bounds of D23a and $R^{1/3}M\le c^{1/3}$.
For $b=5/6,\ p=1$ and $b=1/6,\ p=\infty$,
$$
 \|(V^R_{j,b}(\Delta\phi))_j\|_{\ell^p}
        \lesssim_{A,q_*}\|(A^R_{j,b}(\Delta D))_j\|_{\ell^p} .
 \tag{1}
$$
In unit variables these input spaces are
$B^b_{2,p}\times B^{b-1}_{2,p}$. All data are still
in $\mathcal H^{7/3}$ or higher. The subinterval
supremum is inside the frequency norm in (1).
For instance D23c also gives at $b=5/6,\ p=1$
$$
 R^{3/4}\|\Delta\phi\|_{L^4_J L^\infty_x}
       \lesssim h^{1/12}\sum_j A^R_{j,5/6}(\Delta D) .
$$

For **both** values of $b$, (1) holds with $p=2$ if
one additionally has
$$
 \sum_{j\ge1}(1+j)^{1/2}\mu_j^{8/3}
      \|P_j(W,\widetilde W)\|_2^2\le L^2 . \tag{2}
$$
Allow dependence on $L$ in this estimate. The norm
in (2) costs a quarter power of the logarithm on the
high slope. No smallness depending on $L$ is needed.
It is a separate sufficient condition at the boundary.

We prove these results by a common positive matrix
majorizing every comparison on a close cell. The
compact plane bounds, lowest slope threshold and
constants are as in D23d. We do not assume the desired
endpoint estimates on the variable planes.

## 2. A weighted matrix estimate

For a matrix $S$ write
$S^{(b)}_{jk}=2^{(b-1/2)(j-k)}S_{jk}$. Let
$H_{jk}=2^{-|j-k|/2}$ and take $T$ from D23d §4.
The matrix $H^{(b)}$ has summable kernel bounded by
$2^{-|j-k|/6}$. For $b=5/6$ the far entries of
$T^{(b)}$ are
$$
   \begin{cases}
         e_j,&j>k+4,\\
         e_k\,2^{-2(k-j)/3},&k>j+4 .
   \end{cases} \tag{3}
$$
The column sums are at most $C\varepsilon^2$ by D23d (3).
At $b=1/6$ take the transpose for the row sums. The
near entries act on every $\ell^p$ at cost $C\varepsilon^2$.
These are the two endpoint bounds needed for (1).

For (2) we have by D23d (1), (3)
$$
 \sum_j (1+j)e_j^2\le
      \left(\sum_j(1+j)^{1/2}e_j\right)^2
                  \lesssim(\varepsilon+L)^4 .
$$
Both far matrices are therefore Hilbert–Schmidt, with
norm at most $C(\varepsilon+L)^2$. In all three cases
fix $0<\ell\le1$ with
$$
 C\ell^{2/3}\|H^{(b)}T^{(b)}\|_{\ell^p\to\ell^p}\le1/2 .
$$
For the two Besov cases take $\ell=1$ after the fixed
smallness choice. For $p=2$ choose it depending also
on $L$. For the constant $C$ in the next section,
$$
       \mathcal R=(I-C\ell^{2/3}H^{(b)}T^{(b)})^{-1}
$$
is given by a nonnegative convergent series with
operator norm at most two. This matrix is independent
of the cell and all observation intervals.

## 3. Normal propagation and return to the vertical field

Use the smooth segments of D23d §1. For the vertical
variation $v$ use its ordinary data difference and the
normal field $w=a_q v$ of D18a §2. The vertical equation
is $\partial_\alpha(\varrho a_q^2 H^{\alpha\beta}
\partial_\beta v)=0$. On a time interval of length
$h\le\ell$ let $y$ be free with the same normal canonical
data as $w$ at the starting face. By D17d (3),
$$
       w=y-\mathcal T(\varrho\Theta_{\mu\nu}\Theta^{\mu\nu}w).
$$
Write $x_j=\mu_j^{b-1/2}B_j(w)$ and $a_j'$ for the
initial canonical block norms at order $b$. D16b (5)
and D23d (4) give componentwise
$$
 x\le C H^{(b)}a'+C h^{2/3}H^{(b)}T^{(b)}x,\qquad
 x\le C\mathcal R H^{(b)}a' .
$$
Smoothness makes $x$ finite in each required sequence
space, so the remainder of iteration tends to zero.
The first trace conversion costs $C H^{(b)}$ by
D17b (2)–(3), including the $v\pi_{a_q}$ term.

Subdivide both halves from zero into pieces of length
at most $\ell$. Restart at the terminal trace of each.
For an arbitrary interval of length at most one restart
from its left face with these controlled traces and
subdivide again. The individual fourth weights increase
under inclusion. Thus triangle inequalities on the
pieces cost only finite sums and products of the same
matrices, with at most $\lceil1/\ell\rceil$ steps in
each traversal. Take the sum of these products for all
possible counts. This gives one matrix for all intervals.

Return to ordinary traces and vertical heights by D18c
(6), at cost $C H^{(b)}$. Replace the individual weights
on the left by $M_j$ using D18c (1). Integrate in the
segment parameter by D18b (2). Since the majorant is
independent of the parameter and time choices, it controls
the separate supremum on each output block.

## 4. Velocity, cell synthesis and limits

Let $T_j^*$ be the weighted fourth norm of the ordinary
differential of the smooth solution difference, with
interval supremum, at order $b-1$. Let $Y_j$ bound
the height fourth term and the ordinary pair trace
at order $b$ from §3. By D19b (4), (6),
$$
 T_j^*\le C Y_j+C\varepsilon\sum_l
      2^{-\omega_b|j-l|}Y_l+
      C\varepsilon\sum_{|l-j|\le4}T_l^*,\qquad
 \omega_b=\min(7/6-b,b+1/3).
$$
The spatial differential on the trace follows from
the height by Bernstein. Here the time difference is
taken on the momentum in D19b (2), on translated
intervals of the same length. We are taking the supremum
on each block separately. Absorb the last matrix by
its positive series using $9 C\varepsilon<1/2$.
This provides the same type of majorant for the whole
$V_{j,b}$.

The initial simultaneous $S_N$ costs a bounded multiplier
on each block. Pass to the limit at every fixed output
by D19d §3, Bernstein and $h^{1/4}\le M_j(h)$. The
original input blocks can be used on the right for
every $N$. This also avoids any density assumption on
an entire endpoint Besov space.

The chart changes cost a fixed band matrix, D23b §3.
The cutoff data, fixed offsets and distant-plane estimates
cost the rapidly decreasing matrices in D23b (3), (5)
after reweighting. Thus a single nonnegative matrix $S$
bounded on the required $\ell^p$ controls every cell
output from its localized input blocks $a_{i,j}^{(b)}=
A_{j,b}(\eta\,\Delta(f,v)(i+\cdot))$. At each output
Minkowski gives
$$
 \|(V_{j,b}(G_i))_i\|_2
       \le\sum_l S_{jl}\|(a^{(b)}_{i,l})_i\|_2 .
$$
Apply D23b §2 on input and output, then sum in
$\ell^p_j$. This proves (1), including the case under
(2), with no interchange of endpoint sums.

## 5. How much of the logarithm is forced by this bound

Take the part $j>k+4$ in (3), which sends lower
input frequencies to higher outputs. If
$e_J=1$ at a single large index and the other entries
vanish, act on $J^{-1/2}$ at $0\le k<J-4$, zero
elsewhere. The output at $J$ is comparable to $\sqrt J$.
The transpose gives the lower obstruction. These
lower bounds also hold in the numerical formula in
D23d §4 with $c_J=1$ alone, since the term $n=m=J$
contributes one to $e_J$ and the other entries are
nonnegative.

More generally suppose one only knows
$\|((1+j)^\beta c_j)_j\|_2\le1$ with $0\le\beta<1/4$.
Set $c_J=(1+J)^{-\beta}$ on that one block. The
output has size at least $c\sqrt J(1+J)^{-2\beta}$,
which diverges even after multiplying the coefficient
sequence by a small fixed constant. Thus the quarter
power is sharp for this use of the positive matrix with
a power weight on the form sequence. It does not
establish a logarithmic necessity for the equation.

A weaker sufficient numerical condition for this
matrix on $\ell^2$ is
$$
         \sup_{n\ge1} n\sum_{j\ge n}e_j^2\le B^2 .
$$
Indeed group indices by $2^m\le j+1<2^{m+1}$. From an
input group $l\le m$ the cost of the partial sum at each
output in group $m$ is at most $2^{l/2}$ times the
input group norm. The $\ell^2$ norm of its coefficients
there costs $C B2^{-m/2}$ for $m\ge1$. Sum by Young.
The other triangle has geometric decay. Conversely
testing the first $n$ unit entries against outputs
$j\ge n+5$ gives this condition up to shifts and
finitely many entries. The same criterion holds by
duality at the lower order. Whether one can dispense
with such extra control for actual solutions at the
two Sobolev endpoints remains open.
