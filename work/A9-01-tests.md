# A9-01 · Tests of the cone and the data quotients

21 December 2026 · [Cones](A9-01-cones.md) · [Path](A9-01-path.md) · [Result](A9-01.md)

## Characteristic speed

Use the graph metric $\mathbf g_p=m+p\otimes p$ of a timelike
plane, $Q_p=1+m^{-1}(p,p)$. Suppose $\mathbf g_p^{-1}(\xi,\xi)=0$
for a nonzero covector $\xi$. Put $d=m^{-1}(p,\xi)$. Then
$$
 m^{-1}(\xi,\xi)=d^2/Q_p,\qquad
 Q(p+u_0\xi)=Q_p(1+u_0d/Q_p)^2,\qquad
 \mathbf g_{p+u_0\xi}^{-1}(\xi,\xi)=0
 \tag{T1}
$$
whenever $1+u_0d/Q_p\ne0$. Indeed the inverse correction is
$(d+u_0d^2/Q_p)^2/Q(p+u_0\xi)$. Thus
$p\cdot(t,x)+H(\xi\cdot(t,x))$ for smooth $H$ with small derivative
is an exact timelike solution by its rank-one Hessian.

Write $p=(a,w)$, $b_0=|w|$. Consider a side
$v=R-cs-|x-x_*|$, $c\ge0$, $s=\epsilon t$. In [C1](A9-01-cones.md)
now $\sigma=(c-\epsilon\beta_{\rm sh}\cdot\omega)/n$.
The conormal vector $K$ is future causal precisely when
$c\ge\epsilon\beta_{\rm sh}\cdot\omega+nr$. On the plane the
least such $c$ for all directions and either time sign is
$$
 c_*(p)=\max_{0\le y\le b_0}
 \frac{|a|y+\sqrt{Q_p}\sqrt{1+b_0^2-y^2}}{1+b_0^2}
 =
 \begin{cases}
 1 & |a|\le b_0,\\
 (|a|b_0+\sqrt{Q_p})/(1+b_0^2) & |a|> b_0 .
 \end{cases} \tag{T2}
$$
Indeed $y=|w\cdot\omega|$ and the unconstrained maximizing
value is $|a|$. For fixed $p$ and $c_*(p)<c\le1$, continuity and
A7 ensure the same causal condition on all sufficiently small
solutions about $p$. The threshold can now depend on the gap.
The [subdivision proof](A9-01-balls.md) for this same plane gives
(B5) on $B_{R-c|t|}$ whenever $|t|\le1$ and $c|t|<R$.
Decrease the threshold also for the modified solutions by increasing
the subdivision count. In (C3) the moving term is $c\epsilon J^0$
in the side integrand before adding $\omega_i J^i$.
The measure (C2) and the sign argument (C4) persist, so (C5)
applies to the two small solutions. In the restoration use
$\varepsilon<R-ct_1$. At $c=1$ the general proof always applies.

For $0\le c<c_*(p)$ take a maximizing forward direction $\omega$
and $\xi=(c_*(p),\omega)$. This is a null covector by the equality
condition. Compare the plane and (T1) using nonconstant
$H\in C_c^\infty((2,2+c_*(p)-c))$ of sufficiently small amplitude.
Localize the two Cauchy perturbations relative to $p$ by a fixed
smooth compact cutoff equal to one near $\overline B_4$, centered
at zero. The A7 solutions coincide with the models through
$B_3$ at $t=1$ by [C5 at speed one](A9-01-cones.md).
The data coincide on $B_2$. For $H'(s_0)\ne0$ the slopes at
$t=1$ differ at $(s_0-c_*(p))\omega\in B_{2-c}$, hence on an
open subset there. This disproves the slower estimate.
For $c=c_*(p)<1$ first reduce $|a|$ by an arbitrarily small
amount. The speed strictly increases since
$|a|/\sqrt{Q_p}>b_0$. Use this new plane for both models, and
localize the entire difference from the **original** plane in
each data set. First choose the plane change and then the wave
small enough for any positive threshold. This rules out the
attainment of the slower limiting speed on a whole neighborhood.
The backward construction uses $\xi=(-c_*,\omega)$ with the
maximizer for $\epsilon=-1$.

In every nonempty family $|p|\le A_1$, $Q_p\ge q_1$ one can take
$a=0$, $|w|^2=\max(q_1-1,0)$. Hence the common speed one in
(B5) is optimal even among equal-plane pairs.

## Why the high norms in (D4) matter

Use $p=0$, $C_p=I$, and a fixed $\chi\in C_c^\infty$ equal to
one near $\overline B_3$. For small $\kappa,d>0$ let
$f_0^\theta=\kappa\chi |x|^2/2$, $f_1^\theta=d\theta\chi$.
At $(t,x)=(0,0)$ the solved graph equation gives
$\partial_t^2 f^\theta=3\kappa(1-d^2\theta^2)$. Thus at base
parameter zero the time derivative of the time row of
$Z_{h_1}-Z_{h_2}$ there equals $-3\kappa d^2(h_1-h_2)$.
For distinct positive steps it is nonzero also in spatial $L^2$
by smoothness. This tests the linear time power. An estimate
with a power greater than one on $|h_1-h_2|$ on this fixed path
would imply constancy in the step by subdivision, a contradiction.

For a family with bounded small data and a fixed direction, take
small fixed $a,d,\varepsilon>0$ with $a+d<1$ and set
$$
 c_\theta=-\sqrt{1-(a+d\theta)^2},\qquad
 A_\lambda=\varepsilon\lambda^{-7/4}/\log(2+\lambda),\qquad
 \lambda=2^j\longrightarrow\infty .
$$
Use the **straight** compact data segment
$$
 f_0^\theta=\chi A_\lambda\lambda^{-1}\sin(\lambda x^1),
 \qquad f_1^\theta=\chi\big(a+d\theta+c_0 A_\lambda\cos(\lambda x^1)\big).
 \tag{T3}
$$
Here $c_0=c_{\theta=0}$. The endpoints converge strongly in
$H^{11/4}\times H^{7/4}$ to smooth data by Fourier translation.
The direction $(0,d\chi)$ is independent of $\lambda$.
Replacing $c_0$ by $c_\theta$ in the auxiliary velocity data
costs at most $C A_\lambda|\theta|$ in evolved slope $L^2$
by [D7](A9-01-path.md). Both data families satisfy the same
small threshold. Inside $B_{3-t}$ for $0\le t\le1$, (C5) and
(T1) identify the auxiliary solution with
$$
 (a+d\theta)t+A_\lambda\lambda^{-1}
          \sin\big(\lambda(x^1+c_\theta t)\big)
$$
since $(c_\theta,1,0,0)$ is null on the plane $(a+d\theta,0)$.

Take $h=\lambda^{-1}$ and a nonzero smooth $\chi_1\ge0$ supported
in $B_1$. At time one integrate the first spatial row of
$d(f^{2h}-2f^h+f^0)$ for the actual segment (T3) against
$\chi_1 e^{-i\lambda(x^1+c_0)}$. The result is
$$
 \frac{A_\lambda}{2}\big(e^{ic'_0}-1\big)^2\int\chi_1\,dx
                   +O(A_\lambda/\lambda) .
$$
Indeed $\lambda(c_{kh}-c_0)=kc'_0+O(\lambda^{-1})$ for $k=1,2$.
The other exponential is bounded by integration by parts, and
the $L^2$ replacement costs at most the displayed error.
Here $0<c'_0=ad/\sqrt{1-a^2}<\pi$. The test has $H^{-m}$ norm
$O_m(\lambda^{-m})$ for every integer $m\ge0$ by splitting the
translated Fourier transform at $|\xi|=\lambda/2$ and using the
Schwartz tail below that frequency. Since $Z_{2h}-Z_h$ at
base zero divides this second difference of slopes by $2h$,
$$
 \|Z_{2h}-Z_h\|_{C_{[0,1]}H^m}
 \gtrsim_m \varepsilon\lambda^{m-3/4}/\log(2+\lambda) . \tag{T4}
$$
Already for $m=0$ the ratio to $h$ diverges. In fact no uniform
power greater than $3/4$ of the step holds there using only
bounded endpoint norms, even on this convergent family. This
does not assert a matching upper bound at $3/4$.
The uniform estimate (D7) concerns the slopes themselves.
