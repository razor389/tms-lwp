# A8-01 · The Jacobi potential on short intervals

21 December 2026 · [Card](A8.md) · [Geometry](A8-01-geometry.md) · [Result](A8-01.md) · [Tests](A8-01-tests.md)

Use the smooth graph and normalized chart of (G1). Fix a closed
$I\subset[0,n_p]$ of length $0<d\le1$, with $d\tau\,dz$ for
mixed norms and positive component sums. The projections $P_j$
are the inhomogeneous spatial blocks in $z$ of [A5](A5-01-slabs.md),
including the ball $P_0$. Put
$$
 B_\sigma^2=\sum_{j\ge0}2^{2\sigma j}\|P_j q\|_\infty^2,\qquad
 X_{\sigma,I}=\int_I B_\sigma^2\,d\tau,\qquad B=B_{1/2}.
$$
We obtain a refinement of [L2-01-stability (V5)](L2-01-stability.md)
with the same data threshold. For any $w\in L^\infty_I\dot H^1_z$
use its $L^6$ representative. Then
$$
 \boxed{\begin{aligned}
 \int_I(B^2+\|\Theta\|_6^2)\,d\tau&\lesssim E_0^2 d^{1/2},\\
 \|\mathcal V w\|_{L^1_I L^2_z}
 &\lesssim E_0^2 d^{1/2}\|\partial_z w\|_{L^\infty_I L^2_z}.
 \end{aligned}} \tag{P1}
$$
Only $A_1,q_1$ and the fixed profiles enter the constants.
No uniform high derivative bound is assumed.

## Full interval estimate and tail

Write $T_j=P_j\Theta$. By [A5 (S6)](A5-01-slabs.md) on the whole
normalized interval and [A7 (2)](A7-01.md),
$\|T_j\|_{L^3_I L^6_z}\lesssim E_0\,2^{-j/348}$.
For each pair of inputs, write $T_j:T_k$ with both inverse
metrics outside the projections. Hölder with exponents $6,6,6$
in space, $3,3,\infty,3$ in time (the fourth factor is $1$),
and spatial Sobolev give
$$
 \|(T_j:T_k)w\|_{L^1_I L^2_z}
 \lesssim d^{1/3} E_0^2 2^{-(j+k)/348}
               \|\partial_z w\|_{L^\infty_I L^2_z}. \tag{P2}
$$
Summing absolutely gives (V5) as stated. In particular the sum
over $\max(j,k)>J$ gains $C2^{-J/348}$ at this time power.
The sums represent the actual product by convergence in $L^3L^6$
of the spatial series and boundedness of the inverse metric.
All temporal signs and spatial directions are included. No output
separation is required, even when the two high inputs or a metric
factor produce low output. For any $H\in L^1_I L^2_z$,
$$
 \left(\sum_{l\ge0}\|P_l H\|_{L^1_I L^2_z}^2\right)^{1/2}
 \le \int_I\left(\sum_{l\ge0}\|P_l H(\tau)\|_2^2\right)^{1/2}\,d\tau
 \lesssim\|H\|_{L^1_I L^2_z}
$$
by Minkowski and finite overlap. Thus the same estimates allow
this output square sum. We next improve the interval dependence.

## Counting on the interval being estimated

Use the partition **inside $I$** from the proof of (S6),
[A5 (S1)–(S2)](A5-01-slabs.md). Fix
$$
 \sigma=11/18,\quad\alpha=(1-\sigma)/(1+\sigma)=7/29,\quad
 \theta=3/2-2\sigma=5/18,\quad D=d+X_{\sigma,I}.
$$
Here $\theta-\alpha=19/522>0$ and $1/4-\alpha=1/116>0$.
For $j\ge1$, $\lambda=2^j$, successive increments of
$\int(1+B_\sigma^2)\,d\tau$ of size $\delta\lambda^{-\alpha}$
and a possible last shorter one give
$m_j=\lceil\delta^{-1}\lambda^\alpha D\rceil$ slabs.
The fixed profile and smallness hypotheses are those of A5 by A7.
The graph is smooth and the untruncated mass is finite. No part
of the interval can be omitted when counting it. Summing the
two bounds of (S1) on disjoint interiors, removing one spatial
derivative on the slope annulus and using concavity in the lengths
as in (S2), gives
$$
 \begin{aligned}
 \|P_j q\|_{L^2_I L^\infty_z}^2
  &\lesssim E_0^2\lambda^{-3/2} m_j\log(1+\lambda d/m_j),\\
 \|T_j\|_{L^3_I L^6_z}^3
  &\lesssim E_0^3\lambda^{-1/4}\min(m_j,\lambda d).
 \end{aligned} \tag{P3}
$$
The bound for $\sup_I\|q\|_{H^{7/4}}$ used here follows from the
whole solution. The unit block costs $CE_0^2 d$ and $CE_0^3 d$,
respectively, by the solved equation and Bernstein.

For $r\in\{1/2,\sigma\}$ put $\theta_r=3/2-2r$. In the first
line of (P3), for $\lambda\le d^{-1}$ use
$m_j\log(1+\lambda d/m_j)\le\lambda d$. Above $d^{-1}$ use
$m_j\lesssim 1+\lambda^\alpha D$ and
$\log(1+\lambda d/m_j)\le\log(1+\lambda d)$. By Tonelli,
$$
 \begin{aligned}
 X_{r,I}&\lesssim E_0^2\left(d+
 d\sum_{2\le\lambda\le d^{-1}}\lambda^{1-\theta_r}
 +\sum_{\lambda>d^{-1}}\lambda^{-\theta_r}
             (1+\lambda^\alpha D)\log(1+\lambda d)\right)\\
 &\lesssim E_0^2\left(d^{\theta_r}+D d^{\theta_r-\alpha}\right).
 \end{aligned} \tag{P4}
$$
All sums are dyadic. In the high sum group by
$2^l<\lambda d\le 2^{l+1}$, $l\ge0$.
Both $\sum_l(1+l)2^{-\theta_r l}$ and
$\sum_l(1+l)2^{-(\theta_r-\alpha)l}$ converge.

First take $r=\sigma$. Let $C_0$ dominate the constant in (P4).
Choose $0<d_*\le1$ with
$C_0\eta_0^2 d_*^{\theta-\alpha}\le1/2$.
For $d\le d_*$ absorb the $X_{\sigma,I}$ term, using
$d^{1+\theta-\alpha}\le d^\theta$. For $d>d_*$ use the whole
interval bound (S6) with cost $d_*^{-\theta}d^\theta$.
This gives $X_{\sigma,I}\lesssim E_0^2 d^\theta$ and therefore
$D\lesssim d^\theta$. Taking $r=1/2$ in (P4) now gives
$$
 X_{1/2,I}\lesssim E_0^2 d^{1/2}. \tag{P5}
$$
The split in $d$ avoids any further reduction of the A7 threshold.

## Second form and potential

Below $d^{-1}$ use the second line of (P3) with $\lambda d$.
Above it use $m_j\lesssim 1+\lambda^\alpha d^\theta$. This yields
$$
 \begin{aligned}
 \sum_{j\ge0}\|T_j\|_{L^3_I L^6_z}
 &\lesssim E_0\left(
 d^{1/3}\sum_{1\le\lambda\le d^{-1}}\lambda^{1/4}
 +\sum_{\lambda>d^{-1}}\big(\lambda^{-1/12}
                  +d^{\theta/3}\lambda^{-1/12+\alpha/3}\big)\right)\\
 &\lesssim E_0\left(d^{1/12}+d^{1/12+(\theta-\alpha)/3}\right)
 \lesssim E_0 d^{1/12}. \tag{P6}
 \end{aligned}
$$
The high tail uses $1/12-\alpha/3=1/348$.
Consequently $\|\Theta\|_{L^2_I L^6_z}\lesssim E_0d^{1/4}$.
Together with (P5) this proves the first line in (P1).
Use the same absolute pair sum as in (P2), now with (P6) on
each input. The time power is $1/3+2/12=1/2$.
Equivalently, at almost every time
$$
 \|\mathcal Vw\|_2\lesssim\|\Theta\|_6^2\|\partial_z w\|_2 . \tag{P7}
$$
This proves the second line. The new power is for intervals.
The proof does not replace the length of a containing interval
by the measure of an arbitrary set of observation times.
