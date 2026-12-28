# D19d · Summation and the limit of the smooth solutions

23 December 2026 · [Target](D19-construction.md) · [Lower order](D19-momentum.md) · [Higher orders](D19-orders.md)

## 1. The increments

Fix real $s\ge7/3$. Take an integer $m\ge2$ with $m+1>s$
and put $d=m+1-s>0$. The choice $m=\lfloor s\rfloor$ works.
Write $C_S\ge1$ for a uniform bound for the spatial cutoffs
$S_l$ on $H^{4/3}$. First fix a smooth data threshold
$\epsilon_*$ allowed throughout D19a–c. In the proposition
take $C_S c<\epsilon_*$. All applications to truncated
data use the smooth estimates at $\epsilon_*$, including
D18. No iteration of the cutoff bound is needed.

Keep $F^l$ from D19a §3. For $l\ge0$ write
$$
 f_l=F^l-F^{l-1},\qquad c_l=\|P_l D\|_{\mathcal H^s},\qquad
 u_l=\sum_{0\le j\le l}2^{-d(l-j)}c_j .
$$
Then
$$
 \mathcal W_{k,s}(f_l)\lesssim_m
 \begin{cases}
    2^{-(s-1/6)(l-k)}c_l,& k\le l,\\
    2^{-d(k-l)}u_l,& k>l .
 \end{cases} \tag{1}
$$
Indeed the input difference is $P_lD$, including the
case $l=0$ where the comparison graph is the plane.
D19b (1) and finite overlap give
$$
 \mathcal W_{k,1/2}(f_l)\lesssim_s
          2^{-|k-l|/3}\mu_l^{1/2-s}c_l .
$$
Multiply by $\mu_k^{s-1/2}$ for the first bound. For the
second use D19c (2) separately with data $S_l D,S_{l-1} D$.
The sum of the data costs is at most $C_m\mu_l^d u_l$.
Multiply the two bounds by $\mu_k^{-d}$.

For $s<23/8$ take $m=2$. Then $d=3-s>23/8-s$, so both
geometric factors in the high estimate are stronger
than required in the question. One may increase $m$
while keeping the same smallness threshold $c$.

## 2. A tail bound in input and output

Write $\|F\|_{\mathcal W^s}=\|(\mathcal W_{k,s}(F))_k\|_{\ell^2}$.
By Plancherel with finite overlap, $\|c\|_{\ell^2}\simeq_s
\|D\|_{\mathcal H^s}$. For any finite set of increments
$\Lambda$, (1), the triangle inequality at fixed output
and Young's inequality yield
$$
 \left\|\sum_{l\in\Lambda} f_l\right\|_{\mathcal W^s}
          \lesssim_{m,s}\|\mathbf1_\Lambda u\|_{\ell^2}.
 \tag{2}
$$
Indeed $c_l\le u_l$ and the two one-sided kernels are
summable. This sums the interval suprema before any
choice of a common observation interval.

Set $T_N(D)=u_N+\|(c_l)_{l>N}\|_{\ell^2}$. Then
$$
\begin{aligned}
 \sup_{l\ge N}\|F^l-F^N\|_{\mathcal W^s}
    &\lesssim_{m,s} T_N(D),\\
 \sup_{l\ge0}\|(\mathcal W_{k,s}(F^l))_{k>N}\|_{\ell^2}
    &\lesssim_{m,s} T_N(D).
\end{aligned} \tag{3}
$$
For the first line split $u_l$ at $N$ for $l>N$. The
early part equals $2^{-d(l-N)}u_N$ and the later part
is a summable convolution on the tail. For the second
line, $l\le N$ implies
$$
     \mathcal W_{k,s}(F^l)\lesssim_m 2^{-d(k-N)}u_N,\qquad k>N,
$$
by D19c (2) on the whole truncated graph. If $l>N$
add $F^l-F^N$ using the first line. Thus no factor
counting intermediate truncations occurs. In particular
$T_N(D)\to0$ since $u\in\ell^2$. On any sequence
$D^n\to D$ in $\mathcal H^s$ this decay is uniform.
In fact the reverse triangle inequality gives
$$
       |T_N(D^n)-T_N(D)|\lesssim_{m,s}\|D^n-D\|_{\mathcal H^s}
$$
uniformly in $N$, and a finite initial list has vanishing tails.

## 3. The limit and its equation

The norm $\mathcal W^s$ dominates the supremum of the
ordinary $\mathcal H^s$ trace by spatial Plancherel. Thus
(3) gives a limit $(F,v)$ in $C(I,\mathcal H^s)$. By
integrating $F_t^l$ in $H^{s-1}$ we obtain $F_t=v$,
with the stated initial data since $S_lD\to D$.
For each fixed $k$, convergence of traces gives convergence
in $\mathcal W_{k,s}$ by spatial Bernstein and
$h^{1/4}/M_k(h)\le1$. This argument is uniform in the
position and length of $K$. Fatou over $k$ in (3) gives
the same bounds with $F^\infty=F$. In particular $F^l\to F$
in $\mathcal W^s$.

For the slope bound alone, replace $c_l$ in §1 by
$e_l=\|P_l q[D]\|_{H^{s-1}}$. For $l\ge1$ we have
$c_l\lesssim_s e_l$ by annular inversion. D19c (1) uses
only slope data at both truncations. For $l=0$ use
D19c (1) on $F^0$ for every output, with cost
$C_m 2^{-dk}e_0$. Hence (2) and the limit give
$$
 \|q\|_{\mathcal Z^{s-1}}\lesssim_s E_{s-2}(D),\qquad
 \|F\|_{\mathcal Z^s}\lesssim_s\|D_0\|_2+E_{s-2}(D).
 \tag{4}
$$
The second bound follows from (2) with the original $c_l$.
We used $m=\lfloor s\rfloor$ here. At different orders
the same truncations converge to the same trace.

In particular $q^l=dF^l\to q$ in $C(I,H^{s-1})$ and
uniformly on $I\times\mathbb R^2$ since $s-1>1$.
The margin passes to the limit. On smooth graphs D14a
and the harmonic coordinates give, with $y=(t,x)$,
$$
 \partial_\alpha(\varrho U_q^\alpha)=
   \varrho\square_{\mathbf g}(\ell(y)+F)
   =\varrho H_q^{\alpha\beta}\partial_{\alpha\beta}F=0 .
$$
The currents $\mathcal J(q^l)-\mathcal J(0)$ converge
to $\mathcal J(q)-\mathcal J(0)$ in $C(I,L^2)$ by
the slope ball bound. Pairing against compactly supported
test derivatives proves (1) of D19a in distributions.
The stronger acceleration trace is proved in D19e.

## 4. Continuity and independence of the approximation

For two data $D,\widetilde D$ apply D19b (1) to the
truncations with the same $l$. Pass to the limit at
each fixed output. The input majorant converges since
the initial difference converges in $\mathcal H^{1/2}$
and the kernel is summable. Thus
$$
 \mathcal W_{k,1/2}(\Delta F)
   \lesssim \sum_j2^{-|k-j|/3}
                          \|P_j(D-\widetilde D)\|_{\mathcal H^{1/2}}.
 \tag{5}
$$
If $D$ is smooth, the same estimate comparing $S_l D$
directly with $D$ identifies the constructed solution with
the D14a solution.

The right side in (5) is at most
$C_s 2^{-k/3}\|D-\widetilde D\|_{\mathcal H^s}$.
Indeed $2^{-|k-j|/3}\le 2^{-k/3}2^{j/3}$ and the
remaining data weights decay as $2^{-(s-5/6)j}$.
Sum outputs $k\le N$ with the additional factor
$\mu_k^{s-1/2}$ and use (3) above $N$. This gives
$$
 \|\Delta F\|_{\mathcal W^s}\lesssim_{m,s}
       T_N(D)+2^{(s-5/6)N}\|D-\widetilde D\|_{\mathcal H^s}.
 \tag{6}
$$
Here $T_N(\widetilde D)$ was absorbed using §2. The
estimate holds for every integer $m\ge2$ with $m+1>s$,
with $d=m+1-s$ in $T_N$. Choose $N$ at the base datum
first and then let $\widetilde D\to D$. This proves
continuity. In particular every smooth sequence converging
strongly to data in the open set is eventually admissible
and has the same solution limit.

The bound at order $s$ uses a tail depending on the base
datum. A bound for the full norm alone would only give
$T_N(D)\lesssim_{m,s}\|D\|_{\mathcal H^s}$ without
uniform decay on its ball. D19f examines this distinction.
