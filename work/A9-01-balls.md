# A9-01 · Uniform smooth comparison by subdivision

21 December 2026 · [Card](A9.md) · [Path](A9-01-path.md) · [Cones](A9-01-cones.md) · [Result](A9-01.md)

This proof of [L2-01-stability (V7)](L2-01-stability.md)
uses only the fixed-plane conclusion (D7), compact-cone
agreement (C5), A7 and the extension below. It works independently
of [the direct estimate on variations](A9-01-local.md).

## Plane margin

Let $\phi^a=p^a\cdot(t,x)+f^a$, $a=0,1$, be as in
[the path proof](A9-01-path.md), $|p^a|\le A_1$, $Q(p^a)\ge q_1$.
Write $e=\max_a\|r[D^a]\|_{H^{7/4}}$,
$\Delta p=p^1-p^0$, $\delta\phi=\phi^1-\phi^0$.
We use the **full** initial difference
$$
 (g_0,g_1)=
 (\Delta p_{\rm sp}\cdot x+\Delta f_0,\ \Delta p_0+\Delta f_1),
 \qquad D_R=\|(g_1,\partial_x g_0)\|_{L^2(B_R,dx)} .
$$
A fixed vertical translation of either solution can also be included
in $g_0$. For translations $c^0,c^1$ use $c^\theta=(1-\theta)c^0+\theta c^1$
on the path outside the Sobolev parts, and keep $c^\theta$ on the
modified solution at step $\theta$ below.
Let $\eta_+$ be the common A7 and (D7) threshold for
the planes $|p|\le A_1$, $Q(p)\ge q_1/2$, and let $K_+\ge1$
bound $\|df\|_{L^\infty_{t,x}}/\|r[D]\|_{H^{7/4}}$ by A7
and Sobolev, with zero data treated directly.
Choose $\eta$ within the original threshold and satisfying
$$
 \eta\le\eta_+/2,\qquad K_+\eta\le d_0/4,\qquad
 d_0=\sqrt{2q_1},\qquad e\le\eta . \tag{B1}
$$
For $|\Delta p|\ge d_0$, the initial pointwise slope difference
is at least $|\Delta p|/2$ and the later one is at most
$3|\Delta p|/2$. Inclusion gives
$\|d\delta\phi(t)\|_{2,B_{R-|t|}}\le3D_R$.

Otherwise $p^\theta=(1-\theta)p^0+\theta p^1$ satisfies
$|p^\theta|\le A_1$ and
$$
 Q(p^\theta)=(1-\theta)Q(p^0)+\theta Q(p^1)
  -\theta(1-\theta)m^{-1}(\Delta p,\Delta p)
  \ge q_1-|\Delta p|^2/4\ge q_1/2 . \tag{B2}
$$
Here $m$ is the flat metric. Arbitrary plane interpolation can
fail, since $(\sqrt2,\pm\sqrt2,0,0)$ have $Q=1$ but their midpoint
has $Q=-1$. For (B2), convexity of the perturbation norm about
the plane $p^\theta$ puts every $D^\theta$ within $\eta_+/2$.
A7 supplies each segment solution $\phi^\theta$ in the original
coordinates. No parameter differentiability for varying planes
is needed here.

## Extension of a slope difference

We verify [H1-01-cones (C4)](H1-01-cones.md). Denote the average
of $g_0$ on $B_R=B(x_*,R)$ by $\bar g_0$ and set $h=g_0-\bar g_0$.
Then
$$
 \|h\|_{2,B_R}^2\le32R^2\|\partial_x g_0\|_{2,B_R}^2.
$$
Indeed use Jensen for the average in $y$, then bound
$|g_0(x)-g_0(y)|^2$ by $4R^2\int_0^1|\partial_xg_0((1-s)x+sy)|^2\,ds$.
Integrate in both points. Convexity keeps the segment inside.
For $s\le1/2$ change variables in $x$, otherwise in $y$, with
inverse Jacobian at most eight. One volume cancels the average.

Use $E_0=h$ in $B_R$ and on $R<r=|x-x_*|<3R/2$ take
$$
 E_0(x)=\chi(r/R)h\big(x_*+(2R-r)\omega\big),\qquad
 \omega=(x-x_*)/r ,
$$
where the smooth cutoff equals one near $1$ and vanishes near and
above $3/2$. Extend by zero farther out. The reflection has radial
derivative $-1$, two tangential factors $(2R-r)/r\in[1/3,1]$,
and absolute Jacobian at least $1/9$. The height traces agree
at $R$, so the weak first derivatives are the piecewise ones,
as is seen by integration by parts. The derivative on the cutoff
costs at most $CR^{-1}\|h\|_{2,B_R}$ in $L^2$. Set $E_1=g_1$
inside the ball and zero outside. In this section $E_0,E_1$
are the extended data. Thus
$$
 E=(E_0,E_1)\in H^1\times L^2,\quad
 \|r[E]\|_2\le C D_R,\qquad \|E_0\|_2\le C R D_R . \tag{B3}
$$
The slope constant is independent of the radius. The same construction
applied to a single smooth spatial function $v$ after subtracting
its mean gives the scale-independent inequality
$$
 \|v-\bar v_{B_R}\|_{L^6(B_R)}
       \lesssim\|\partial_x v\|_{L^2(B_R)} \tag{B4}
$$
by spatial Sobolev on the extension.

## Exact restoration and subdivision

Fix $0\le t_1\le1$, $t_1<R$, $0<\varepsilon<R-t_1$.
Choose a smooth $\zeta$ supported inside $B_R$ and equal to one
near $\overline B_{R-\varepsilon}$. With a smooth compact
approximate identity $\rho_j$ put
$$
 E_j^{\rm sm}=\zeta(h,g_1)+(1-\zeta)(\rho_j*E).
$$
These pairs are smooth and compactly supported. They converge
to $E$ in $H^1\times L^2$ since
$E_j^{\rm sm}-E=(1-\zeta)(\rho_j*E-E)$ and $\zeta$ is fixed.
A cutoff derivative growing as $\varepsilon\downarrow0$ is harmless
in this order of limits.

For each fixed $\varepsilon,j$ take an integer
$M\ge\max(1,2\|r[E_j^{\rm sm}]\|_{H^{7/4}}/\eta_+)$.
For $\theta=i/M$, $i=0,\ldots,M-1$, consider a new solution
with the **same** plane as $\phi^\theta$ and perturbation data
$D^\theta+E_j^{\rm sm}/M$. It lies within the enlarged threshold.
By (D7) the full slope difference from $\phi^\theta$ is at most
$C\|r[E_j^{\rm sm}]\|_2/M$ globally at every time.
On $B_{R-\varepsilon}$ its full data coincide with those of
$\phi^{\theta+1/M}-\bar g_0/M$ by the affine initial path.
A constant vertical shift preserves minimality.
By [the compact-cone calculation (C3)–(C5)](A9-01-cones.md)
the last two slopes agree on $B_{R-\varepsilon-|t|}$ when
$|t|\le t_1$. This exact equality uses no quantitative bound
on a compact-cone constant. Summing the $M$ differences yields
$$
 \sup_{|t|\le t_1}
 \|d\delta\phi(t)\|_{2,B_{R-\varepsilon-|t|}}
 \le C\|r[E_j^{\rm sm}]\|_2 .
$$
The count has canceled. Let $j\to\infty$, then
$\varepsilon\downarrow0$ at each time by monotone convergence.
Together with the far case this gives, for $|t|\le1$, $|t|<R$,
$$
 \boxed{\begin{aligned}
 \|d\delta\phi(t)\|_{2,B_{R-|t|}}&\le C D_R,\\
 \|\delta\phi(t)-g_0\|_{2,B_{R-|t|}}&\le C|t| D_R .
 \end{aligned}} \tag{B5}
$$
For the second line integrate $\partial_t\delta\phi$ at fixed $x$.
The final ball lies in every intervening ball. The triangle
inequality gives the asserted height bound with coefficient one
on $\|g_0\|_{2,B_R}$.

## Necessity of the qualifications

For a height equal to a nonzero constant near the ball with zero
velocity there, $D_R=0$ but any compact extension of that constant
has nonzero gradient norm. Indeed for a smooth compact extension
of the constant $c$, Cauchy–Schwarz on rays from $x_*$ gives
$c^2\le R^{-1}\int_R^\infty |\partial_r E_0|^2 r^2\,dr$ in each
direction, hence $\|\partial_x E_0\|_2^2\ge4\pi R c^2$.
Such data are realized by an arbitrarily
small multiple of a smooth cutoff on the zero plane. Subtracting
the mean in (B3) removes this obstruction.

Even for two pure planes with small nonzero velocity difference
$a$, the zero-extended velocity is $a\mathbf1_{B_R}$. For fixed $R$
a smooth approximating sequence converging to it in $L^2$ cannot
have a bounded $H^{7/4}$ subsequence. A weak limit in that space
would have a continuous representative. Also for large radii
the $L^2$ norm on the restored ball alone is $|a||B_{R-\varepsilon}|^{1/2}$.
Thus no fixed subdivision can generally be chosen before the
approximations in this proof. These examples are about the extension
method. They leave (B5) intact.

For $p^0=(0,w)$ and $p^1=(a,w)$ with $|w|\ge a>0$, take both
perturbations zero in a family containing the two planes. Then
the ratios on the two lines of (B5) to $D_R$ and $|t|D_R$,
respectively, equal $(1-|t|/R)^{3/2}$ for $0<|t|<R$.
This requires the full slope on the right and tests the linear
time power on height.
