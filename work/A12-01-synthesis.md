# A12-01 · Synthesis of spatial blocks on a rescaled lattice

21 December 2026 · [Card](A12.md) · [Zero weight](A12-01-zero.md) · [Application](A12-01-sums.md) · [Result](A12-01.md)

Put $R=2^{-J}$ for an integer $J\ge0$. On the single interval
$0\le t\le R$, let $\tau=t/R$, $y=x/R$, $z_i=y-i$ and
$$
 \mathcal T_R v(t,x)=\sum_{i\in\mathbb Z^3}\kappa(z_i)v_i(\tau,z_i),
 \qquad \kappa\in C_c^\infty(\mathbb R^3).
$$
A partition identity is unnecessary. Use the spatial blocks of
[D1](A12-01-data.md) separately in $z$ at input and $x$ at output.
Choose
$$
 2\le p,b_1\le\infty,\quad 2\le c\le\min(p,b_1),\quad c<\infty,
 \quad 1\le d\le\infty,\qquad
 Y=L^p_\tau L^{b_1}_z,\quad Y_R=L^p_t L^{b_1}_x .
$$
Use Lebesgue measure, with the inner norm in space. Put
$$
 v_{i,j}=P_j^zv_i,\quad A_j=\big\|(\|v_{i,j}\|_Y)_i\big\|_{\ell^c_i},
 \quad \alpha=1/p+3/b_1,\qquad \gamma=3(1/c-1/b_1).
$$
Take spatially tempered distributions with measurable blocks
and finite right sides below, interpreting the series first in
distributions. Scalar estimates apply to any fixed finite set
of components. Constants may depend on cutoffs and exponents.
All are uniform in the lattice and frequency truncations and $J$.

## The input and output scales

Let $m=k-J$, $m_+=\max(m,0)$, $m_-=\max(-m,0)$.
For every positive integer $M$,
$$
 \boxed{\displaystyle
 \|P_k^x\mathcal T_R v_{\cdot,j}\|_{Y_R}
 \le C_M R^\alpha 2^{-\gamma m_-}
 \left(\mathbf1_{|m_+-j|\le4}+2^{-M\max(m_+,j)}\right) A_j .}
 \tag{S1}
$$
In particular the last parenthesis is bounded by
$C_M 2^{-M|m_+-j|}$. This implies [L3 (E5)](L3-01-extensions.md)
with $c=2$, including the input and output balls.

The change to $(\tau,y)$ supplies precisely $R^\alpha$.
The physical projection becomes a multiplier $B_{k,J}$ in $y$
with symbol $\rho(2^{-m}\xi)-\rho(2^{1-m}\xi)$ for $k\ge1$,
and $\rho(2^{-m}\xi)$ for $k=0$. The kernels have uniformly
bounded $L^1$ norms by dilation, with frequency support in
$|\xi|\le 2^{m+1}$. For $k\ge1$ there is also a lower cutoff
at radius $2^{m-1}$. In particular Young's inequality gives
$$
 \|B_{k,J}w\|_{L^{b_1}_y}
    \lesssim 2^{\gamma m}\|w\|_{L^c_y}. \tag{S2}
$$

Here is the overlap estimate **before** applying $B_{k,J}$.
For $|\eta(z)|\le D_0\langle z\rangle^{-6}$,
$W(\tau,y)=\sum_i\eta(y-i)v_{i,j}(\tau,y-i)$ satisfies
$$
 \|W\|_{L^p_\tau L^{b_1}_y}+\|W\|_{L^p_\tau L^c_y}
          \lesssim D_0 A_j . \tag{S3}
$$
Indeed $\sum_i\langle y-i\rangle^{-6}$ is uniformly bounded.
Weighted Hölder gives
$$
 |W|^c\lesssim D_0^c
       \sum_i\langle y-i\rangle^{-6}|v_{i,j}(\tau,y-i)|^c .
$$
Take the triangle inequality in $L^{b_1/c}_y$ and in $L^1_y$,
using Hölder with the integrable weight in the latter. Then
take the triangle inequality in $L^{p/c}_\tau$. This proves (S3)
also at the infinite exponents. For $m>0$ use (S3) in $L^{b_1}$
and the uniform kernel bound. For $m\le0$ use (S3) in $L^c$
and (S2), obtaining $2^{-\gamma m_-}$.

This proves (S1) on $|m_+-j|\le4$. Otherwise let $n_*=\max(m_+,j)$.
The product with $S^z_{n_*-4}\kappa$ in place of $\kappa$
has zero output. In fact the low cutoff has Fourier support
of radius $2^{n_*-3}$. If $j=n_*$ then the product has frequency
at least $2^{n_*-1}-2^{n_*-3}$ and the output has radius at most
$2^{n_*-4}$. If $m_+=n_*$, the output is annular, at least
$2^{n_*-1}$, and the product has radius at most
$2^{n_*-4}+2^{n_*-3}$. Spatial translations do not change either
support. This argument can first be made for finite lists.
For the remaining smooth cutoff,
$$
 |(1-S^z_{n_*-4})\kappa(z)|
       \lesssim_M 2^{-Mn_*}\langle z\rangle^{-6}. \tag{S4}
$$
Apply Fourier inversion after up to six frequency derivatives.
Every term uses the rapid decay of $\widehat\kappa$ or a derivative
on $|\xi|\ge2^{n_*-4}$ and uniformly bounded derivatives of the
rescaled symbol. Thus (S3) and (S2) give (S1) also for separated
frequencies. The decay in (S4) replaces compact support when
summing the translated cutoff tails. No overlap bound for the
projected functions was used.

## Summation and limits

For $a>0$, and also for $a=0$ if $\gamma>0$,
$$
 \boxed{\displaystyle
 \big\|(2^{ak}\|P_k^x\mathcal T_R v\|_{Y_R})_k\big\|_{\ell^d_k}
 \ \lesssim\ R^{\alpha-a}
          \big\|(2^{aj}A_j)_j\big\|_{\ell^d_j}.} \tag{S5}
$$
Indeed take $M>a$. For $m>0$, after removing $R^{\alpha-a}$,
the kernel is bounded by $C_M2^{a(m-j)-M|m-j|}$. Sum by Young
on the integers after zero extension of the input sequence.
For $m\le0$ the kernel is bounded by
$C_M2^{(a+\gamma)m}2^{-(M+a)j}$. Sum first in $j$ by Hölder
then over $-J\le m\le0$ geometrically, including $k=0$.
This proves (S5) uniformly in $J$. The case $a=\gamma=0$
is [treated separately](A12-01-zero.md).

For $a>0$, $\sum_j A_j<\infty$ even for $d=\infty$.
Thus (S3) gives absolute convergence over $j$ in $Y_R$ of
the lattice sums at each input frequency. For a fixed $j$
the lattice tails vanish there by $c<\infty$. The limit agrees
with $\mathcal T_R v$ in distributions by spatial localization
and the partition of frequencies on each cell. For finite $d$
the right side tails tend to zero in both indices, so the
outputs converge in the indicated block norm. For $d=\infty$
pass at each output separately, then take the supremum.
Convergence in the weighted supremum norm need not follow.

At $a=0$ the estimate is on the output blocks. To justify
the same identity in distributions, first take a test smooth
compact in time and Schwartz in $y$. For $j\ge1$ insert an
annular cutoff equal to one on the $j$th input support in the
pairing against $\kappa(z)$ times the translated test. Its
adjoint on this product costs $C_{M,\mathrm{test}}2^{-Mj}
\langle i\rangle^{-6}$ in $L^{p'}_\tau L^{b_1'}_z$ for even $M$.
Indeed write the multiplier as $2^{-Mj}$ times a uniformly
$L^1$ kernel applied to $(-\Delta_z)^{M/2}$ and use the compact
support of $\kappa$. This gives absolute convergence of the
pairings by Hölder. At each output (S1) gives convergence in
$Y_R$ after the projection, since its kernel is summable in
$j$ for fixed $k,J$. For finite $d$ the block norm convergence
again follows from the input tails. The unprojected $Y_R$ limit
requires separate control at this weight.

## The energy norm

For $a>0$ and continuous $H^a$ paths take $p=\infty$,
$b_1=c=d=2$ to get
$$
 \begin{aligned}
 \|\mathcal T_R v\|_{X_a([0,R])}
 &\lesssim_a R^{3/2-a}
      \big\|(\|v_i\|_{X_a([0,1])})_i\big\|_{\ell^2_i},\\
 \|w\|_{X_a(I)}^2
 &=\sum_{k\ge0}2^{2ak}\sup_{t\in I}\|P_k w(t)\|_2^2 .
 \end{aligned} \tag{S6}
$$
The two input square sums commute. The time supremum stays on
each block. With finite right side, continuity of the sum in
$H^a$ follows by approximation with finite lists and finite
frequencies, since $X_a$ controls the uniform $H^a$ norm by
finite overlap. Equivalently apply the bound to the tail in
cells and use continuity of each localized path. The static
bound with $C H^a$ in place of both $X_a$ norms follows by
applying the spatial estimate at each time and using square
summability of the separate suprema. For the static version
$a=0$ also follows immediately by (S3) without block splitting.

These estimates prove [L3 (E5)–(E7)](L3-01-extensions.md).
Reflection to $-R\le t\le0$ uses $\tau=-t/R$ and $|dt|=R\,d\tau$.
Time index sign changes preserve positive component norms.
There is one interval per direction, with no half-wave restriction
or additional subdivision.
