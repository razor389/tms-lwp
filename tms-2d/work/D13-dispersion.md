# D13a · From initial energy to dispersion

22 December 2026 · [Question](D13.md) · [Energy](D12-propagation.md) · [Original statement](D02-01.md)

## 1. The estimate on a given graph

Consider a smooth timelike minimal graph in the normalized
harmonic chart of the conventions at the end. Assume
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C_JH^\infty$ on a
closed interval $0<|J|\le1$. Let $t_0$ be either time face.
Write $e_a$ for the D08a orthonormal frame, $e_0$ future, and
$w_{ab}=\Theta(e_a,e_b)$ for $\Theta=a_q\partial q$. Put
$$
 V=(w,\Theta,\partial q),\qquad
 E_{\sigma,0}=\|q(t_0)\|_{H^{1+\sigma}},\qquad
 \mu_j=2^j,\qquad q_j=P_j q .
$$
All projections are spatial. Use positive component norms in
$dt,dx$. For a closed subinterval $K$ let
$$
\begin{aligned}
 \|U\|_{X_a(K)}^2&=\sum_{j\ge0}\mu_j^{2a}
                       \sup_{t\in K}\|P_jU(t)\|_2^2,\\
 \|U\|_{Y_a(K)}^2&=\sum_{j\ge0}\mu_j^{2a}
                         \|P_j U\|_{L^4_KL^\infty_x}^2 .
\end{aligned}
$$

**Proposition.** If $E_{1/3,0}\le c$ for sufficiently small
$c$, then for every $1/3\le\sigma\le7/8$ and $K\subset J$
of length $h>0$,
$$
\begin{aligned}
 \|q\|_{X_{1+\sigma}(J)}+\|V\|_{X_\sigma(J)}
        &\lesssim E_{\sigma,0},\\
 \|q\|_{Y_{\sigma+1/6}(K)}+\|V\|_{Y_{\sigma-5/6}(K)}
        &\lesssim h^{1/12} E_{\sigma,0}.
\end{aligned} \tag{1}
$$
In particular, with $B^2=\sum_{j\ge0}\mu_j\|q_j\|_\infty^2$,
$$
 \|B\|_{L^4(K)}\lesssim h^{1/12}E_{1/3,0},\qquad
 \mathcal I(K)=\int_K B^2\,dt\lesssim h^{2/3}E_{1/3,0}^2 . \tag{2}
$$
Constants depend on the plane bounds and fixed smooth cutoffs.
They are uniform in the solution, higher norms, time direction,
intervals, regularity in the stated range, dyadic frequency and
truncation levels. The derivative $\partial$ includes time.

The proof in D13a–c uses D08–D12. Parts D13d–e give a
second argument using a single fixed profile for each time
direction. We test the powers on smooth graphs in D13f
and examine the interval count in D13g. Existence on a
common interval is a separate assertion.

## 2. One sequence for all subintervals

Start with the temporary bounds
$$
 E=\sup_J\|q\|_{H^{4/3}}\le e_*,\qquad \mathcal I(J)\le m_* .
 \tag{3}
$$
Take the thresholds of D12a sufficiently small also for the
short interval estimates below. Put
$$
\begin{aligned}
 b_l&=\mu_l\sup_J\|q_l\|_2+
                 \sum_{\alpha=0}^2\sup_J\|\partial_\alpha q_l\|_2,
 & h_l&=\mu_l^\sigma b_l,\\
 \mathfrak d_j&=\sum_{l\ge0}\min(1,\mu_l/\mu_j)b_l,
 &\Omega_j&=\mu_j^\sigma\mathfrak d_j .
\end{aligned} \tag{4}
$$
These are numbers computed on $J$. D12c (4) gives the first
line of (1) under (3) and $\|(h_l)\|_{\ell^2}\lesssim E_{\sigma,0}$.
The two tails in $\Omega_j$ have weights
$2^{-(1-\sigma)(j-l)}$ for $l\le j$ and
$2^{-\sigma(l-j)}$ otherwise. Hence
$$
 \|(\Omega_j)_{j\ge0}\|_{\ell^2}\lesssim E_{\sigma,0}. \tag{5}
$$
The tails are summable uniformly in $\sigma$.

Fix $j\ge1$, $\lambda=\mu_j$, $r=1/\lambda$. For any origin
$t_{\rm o}$ and $k\in\mathbb Z$ set
$$
 C_k=[t_{\rm o}+kr,t_{\rm o}+(k+1)r],\qquad
 \mathcal N_D(U)=\lambda^{-1}
 \left(\sum_k\sup_{t\in D\cap C_k}\|U(t)\|_\infty^4\right)^{1/4}.
$$
Use zero for empty intersections. For a finite cover of $D$
the fourth power is at most the sum of the fourth powers on
the covering pieces. This follows by taking the maximum in
each cell, including common endpoints.

**Short interval estimate.** If $I\subset J$ is closed,
$|I|>0$ and
$\max(|I|,\mathcal I(I))\le\delta\lambda^{-1/3}$ with
$\delta$ sufficiently small, then
$$
 \mathcal N_I(P_j V,\lambda q_j)\lesssim\mathfrak d_j .
 \tag{6}
$$
For $U=(P_jV,\lambda q_j)$ this implies
$$
 \|U\|_{L^4_I L^\infty_x}
 \lesssim\lambda^{3/4-\sigma}
       \min(1,(\lambda |I|)^{1/4})\,\Omega_j . \tag{7}
$$
Indeed each cell has intersection of length at most
$\min(r,|I|)$. Equation (7) implies D02 (12) with $\Omega_j$
alone. We prove (6) under (3) before removing either bound.

## 3. Spatial products at the output scale

Write $s_j=S_jq$. D11b (3)–(5) give
$w^{[j]}=\mathsf F(s_j,e^{(j)})\partial_x s_j$ with a bounded
coefficient and
$$
\begin{aligned}
 \|w^{[j]}(t)\|_\infty+\|\partial_xw^{[j]}(t)\|_2
       &\lesssim\sum_{l\le j}\mu_l b_l\le\lambda\mathfrak d_j,\\
 \|w(t)-w^{[j]}(t)\|_2
       &\lesssim\sum_{l>j}b_l\le\mathfrak d_j .
\end{aligned} \tag{8}
$$
Use spatial Bernstein on $\partial_x q_l$ for the supremum.
For the other two bounds sum respectively the derivatives
and values of the increments. This includes $l=0$ and allows
frequencies above $2\lambda$ in $w^{[j]}$. In particular
$\|P_j w(t)\|_2\lesssim\mathfrak d_j$ by one spatial
derivative on the first part. Whenever $\lambda |I|$ is
bounded by a fixed constant, Bernstein on the output and
the cell count $2+\lambda|I|$ give (6) for $P_jw$.

D11a §§3–4 give $(\Theta,\partial q)=A w$ with a smooth
matrix function of $q,e$ satisfying
$\|A\|_\infty\lesssim1$, $[A]_{C_x^{1/3}}\lesssim E$.
Explicitly, $\Theta=e^{-T}w e^{-1}$ and
$\partial q=a_q^{-1}\Theta$. For any smooth annular output
$Q_\lambda=Q_{\rm out}(D_x/\lambda)$, $D_x=-i\partial_x$,
the commutator at a fixed time obeys
$$
 \|[Q_\lambda,A]w\|_\infty
   \lesssim_Q E\left(\lambda^{-1/3}\|w^{[j]}\|_\infty+
            \lambda^{2/3}\|w-w^{[j]}\|_2\right)
   \lesssim_Q E\lambda^{2/3}\mathfrak d_j . \tag{9}
$$
Indeed multiply the Schwartz kernel $\lambda^2 k(\lambda z)$
by $|z|^{1/3}$ and take its $L^1$ and $L^2$ norms in that
order. This estimates all inputs, including two large
frequencies producing the annular output. The number of
cells meeting $I$ is at most $2+\delta\lambda^{2/3}$.
Thus the cost in $\mathcal N_I$ for $Q_\lambda=P_j$ is at
most $CE\lambda^{-1/6}\mathfrak d_j$.

Consequently (6) for $P_jw$ suffices for $P_jV$. It also
gives the last entry $\lambda q_j$. On the support of
$P_j$ invert a spatial derivative by summing the multipliers
$-i\zeta_i/|\zeta|^2$, $\zeta=\xi/\lambda$, applied to
$P_j\partial_i q$. Insert a fixed annular cutoff equal to
one on that support. Their kernels have bounded $L^1$ norms.
This works on every component of $q$, including $\partial_t F$.
