# D12c · Propagation from either time face

22 December 2026 · [Thin averages](D12-averages.md) · [Current](D08-current.md) · [Reconstruction](D11-energy.md)

## 1. The spatial test at all frequencies

Write $W_\sigma=\|w\|_{X_\sigma}$ and use D12b (1).
The convolution convention for $U_j$ gives the symbol
$$
 m_\psi(\zeta)=\int e^{iz\cdot\zeta}\psi(z)\,dz
   =|\zeta|^2\int\cos(z\cdot\zeta)\psi_0(z)\,dz .
$$
On $1/2\le|\zeta|\le2$ it is bounded below by
$|\zeta|^2\cos(1/2)$. For all $\zeta$ it is bounded
in absolute value by $C\min(|\zeta|^2,|\zeta|^{-2})$,
using integration by parts at infinity and zero value at
the origin. Consequently, for $j\ge1$,
$$
 \|P_j w(t)\|_2\lesssim\|U_j(t)\|_2,\qquad
 \sum_{j\ge1}\mu_j^{2\sigma}\|U_j(t_0)\|_2^2
      \lesssim\|w(t_0)\|_{H^\sigma}^2 . \tag{1}
$$
For the second inequality let $a=|\xi|>0$. The sum of
weighted squared multipliers is at most
$$
 C\left(a^{-4}\sum_{2\le\mu_j\le a}\mu_j^{2\sigma+4}
       +a^4\sum_{\mu_j>a,\ j\ge1}\mu_j^{2\sigma-4}\right)
       \lesssim (1+a^2)^\sigma.
$$
This also covers $a<1$ and the sum vanishes at zero.
Use Plancherel on the full spatial plane. The spatial
test is smooth in position and has no sharp frequency
restriction on its input. This proves D02 (10).

## 2. Two applications of the current

Let $t_m$ be the midpoint. For $8\eta r_j\le|J|$ use the
column forms $G_{j,b}^\iota$ in D12b. D08c §1 gives for
either half and any trace $s$ on that half,
$$
 \sup_{t\in J^\iota}\|G_{j,b}^\iota(t)\|_2
 \lesssim\|G_{j,b}^\iota(s)\|_2+
          \|\mathcal LG_{j,b}^\iota\|_{L^1_{J^\iota}L^2_x}.
$$
For clarity the current is $-S[G]^\alpha{}_\beta e_0^\beta$,
$S[G]=G\otimes G-\mathbf g H_q(G,G)/2$. The slice mass is
$\int S[G] (T,e_0)\,d\mu_g\simeq\|G\|_2^2$.
Here $T=n^{-1}(\partial_t-\beta^i\partial_i)$ with
$\beta^i=g^{ij}\mathbf g_{0j}$ and
$dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho\,dt\,dx$.
D08c (2) bounds the mass derivative in absolute value by
$C\|\mathcal L G\|_2\|G\|_2+C B^2\|G\|_2^2$.
The exponential costs at most $\exp(C\mathcal I(J))$.
This argument applies in both directions and uses only
$\mathcal I(J)\le1$ and small $E$.

Let $\iota_0$ be the sign of the half containing $t_0$,
$\iota_1=-\iota_0$ and $M_j^\iota=\sup_{J^\iota}\|F_j^\iota\|_2$.
Convert between the coframe and coordinates at bounded cost.
First use $s=t_0$, then $s=t_m$,
$$
\begin{aligned}
 M_j^{\iota_0}&\lesssim\|U_j(t_0)\|_2+
                     R_j^{\iota_0}+Z_j^{\iota_0},\\
 M_j^{\iota_1}&\lesssim M_j^{\iota_0}+R_j^{\iota_0}+
                         R_j^{\iota_1}+Z_j^{\iota_1}.
\end{aligned}
$$
The two errors on the second line compare two different
averages at $t_m$ with the same $U_j(t_m)$. Returning to
$U_j$ on each half adds at most its own comparison error.
Using (1) and D12b (3) gives
$$
 \mu_j^\sigma\sup_J\|P_j w\|_2
 \lesssim\mu_j^\sigma\|U_j(t_0)\|_2+
       \Omega_j(\eta)+\eta^{-1}\mathcal I(J)\Omega_j .
 \tag{2}
$$
Only two current applications occur at each such frequency.

## 3. The remaining scales and strict absorption

If $j\ge1$ but $|J|<8\eta r_j$, use D11c (1) for the
time translation by $t-t_0$ with $C_0\ge8$. The bounded
$L^2$ multiplier $P_j$ gives
$$
 \mu_j^\sigma\sup_J\|P_j(w(t)-w(t_0))\|_2
       \lesssim \Omega_j(\eta).
$$
The number of these indices need not be uniformly bounded.
The common sequence is square summable before restricting
to them. The ball uses $\sup_J\|w\|_2$ from D11a (2).

Use the $\ell^2$ triangle inequality, (1), D11a (2) and
D11c (1) with both $\theta=\eta$ and $\theta=1$. We obtain
$$
\begin{aligned}
 W_\sigma
 &\le C E_{\sigma,0}
       +C\big(\eta^\sigma+\eta^{-1}\mathcal I(J)\big)H_\sigma,\\
 H_\sigma+\|\Theta\|_{X_\sigma}
 &\le C'(E_{\sigma,0}+W_\sigma).
\end{aligned} \tag{3}
$$
The first line implies D02 (11), including its version with
$\mathcal I(J)$ in place of $\mathcal M$. In this proof
smallness of $E$ relative to $\eta$ enters the support
and the spatial comparison.

Fix $\eta<1/16$ so $CC'\eta^{1/3}<1/4$. Next take $e_*$
small enough for D11 and D12a (9) uniformly in the planes.
Finally choose $m_*\le1$ with $CC'm_*/\eta<1/4$. These
constants are independent of $\sigma$ and the higher
initial norm. Substitution in (3) now gives a coefficient
strictly below $1/2$ on $W_\sigma$. All sums are finite
before absorption by smoothness. Thus
$$
 W_\sigma+H_\sigma+\|\Theta\|_{X_\sigma}\lesssim E_{\sigma,0}.
 \tag{4}
$$
This proves D12 (1) and D12a (2) since $H_\sigma$ controls
the full array of slope and derivative norms there.
No comparison wave, dispersive estimate or construction
from rough data has entered the proof.

## 4. Larger integrated norms on a given graph

With the same small $E$, (4) implies the estimate with
right hand side $C\exp(C\mathcal I(J)) E_{\sigma,0}$
for arbitrary finite $\mathcal I(J)$. Indeed partition $J$
from $t_0$ in the required direction into at most
$1+\mathcal I(J)/m_*$ subintervals of mass at most $m_*$
by the continuous cumulative integral. On each piece use
(4) with the block suprema recomputed there. The terminal
$H^{1+\sigma}$ norm costs at most a fixed multiple of the
entering norm, by Plancherel and the block estimates. These
constants multiply. For the full $X$ norm use at each block
the sum of squared suprema on the pieces to dominate the
squared supremum on $J$. The additional square root of the
count is bounded by the same type of exponential. The frame
is defined on each slice and agrees at the common endpoints.
This consequence keeps the small slope assumption throughout.
