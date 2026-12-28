# A8-01 · Sharp short-time powers on exact graphs

21 December 2026 · [Intervals](A8-01-intervals.md) · [Current](A8-01-current.md) · [Comparison](A8-01-energy.md) · [Result](A8-01.md)

We test (P1), (E7) and the **two-sided** flux estimate (W7).
We first take $p=0$ so $y=(t,x)$, $Q_p=1$ and $a=Q^{-1/2}$.
We use homogeneous Jacobi waves, with smooth compact data. The
observed intervals start at zero and shrink to zero.

## A concentrated graph

Let $\lambda\gg1$ be dyadic, $\varepsilon>0$ small and
$\delta=\varepsilon\lambda^{-1/4}$. Take
$$
 f_0(x)=\delta\lambda^{-1}\Phi(\lambda x),\qquad f_1=0
$$
with $\Phi$ smooth compactly supported, equal to $|x|^2/2$
on $|x|\le1$. Then $E_0\simeq\varepsilon$ by Fourier scaling
of the nonzero gradient. Choose $\varepsilon$ uniformly small
for [A7 (1)](A7-01.md). In variables $(s,\zeta)=(\lambda t,\lambda x)$
write
$$
 \widehat f(s,\zeta)=\lambda f(s/\lambda,\zeta/\lambda),\qquad
 \widehat q=d\widehat f .
$$
Hats here mean rescaled quantities. On $0\le s\le1$ every fixed
integer spatial norm $\|\widehat q(s)\|_{H^m}$ is $O_m(\delta)$.
Indeed the original homogeneous norms at orders zero and $m$ cost
$C_m\delta\lambda^{j-3/2}$ for $j=0,m$, and rescaling cancels
these factors. Successive time substitution by A6 (E1) and spatial
Sobolev give the same bound for each fixed number of spacetime
derivatives in $L^\infty$. In particular, at corresponding points
$$
 \widehat{\mathbf g}=\mathbf g,\qquad
 \widehat\Theta=\lambda^{-1}\Theta,\qquad
 \widehat{\mathcal V}=\lambda^{-2}\mathcal V,\qquad
 \|\widehat{\mathcal V}\|_{C^l}\lesssim_l\delta^2 . \tag{S1}
$$
These are component comparisons for the graph of $\widehat f$.
At $(s,\zeta)=(0,0)$ the metric is flat, the spatial second form
is $\delta I_3$, the mixed row vanishes and
$\widehat\Theta_{00}=3\delta$ by minimality.
Hence $\widehat{\mathcal V}(0,0)=12\delta^2$ and
$\widehat{\mathcal V}\ge c_1\delta^2$ on
$[0,c_0]\times B(0,c_0)$ for fixed $c_1,c_0>0$.
We may decrease these constants. The opposite sign occurs for
$f_0=0$, $f_1(x)=\delta\psi_0(\lambda x)$ with
$\psi_0(\zeta)=\zeta_1$ near zero and a smooth compact cutoff.
Then $\widehat{\mathcal V}(0,0)=-2\delta^2$ by the mixed row.
We use the positive example below.

Take $I=[0,c/\lambda]$, $d=c/\lambda$, for a small fixed
$0<c\le c_0$ to be chosen. The lower bound just proved gives
$\|\Theta\|_{L^3_I L^6_x}\gtrsim_c\delta\lambda^{1/6}
=\varepsilon\lambda^{-1/12}$ and
$\int_I\|\Theta\|_6^2\,dt\gtrsim_c\delta^2$.
Also, for $r=1/2,11/18$,
$$
 X_{r,I}\gtrsim_c \delta^2\lambda^{2r-1}
       =\varepsilon^2\lambda^{-(3/2-2r)} . \tag{S2}
$$
In fact $\widehat q$ has a spatial increment of size $\gtrsim\delta$
between zero and a fixed small multiple of the first coordinate
vector at $s=0$, persisting for $s\le c$ by the time derivative
bound. For $|h|\le1$ the original increment is bounded by
$\sum_j C\min(1,2^j|h|)\|P_jq\|_\infty\lesssim_r |h|^r B_r$
by Bernstein and two geometric sums. Use $|h|\simeq\lambda^{-1}$.
We will also use
$$
 B(t)^2\lesssim\lambda\delta^2 \qquad (t\in I). \tag{S3}
$$
For $2^j\le\lambda$ use $\|P_jq\|_\infty\lesssim\delta$.
For $2^j>\lambda$ use
$\|P_jq\|_\infty\lesssim2^{-j}\lambda\delta$ by spatial
differentiation on the annulus and the scaled bounds.

## The actual homogeneous waves

Take real $W,\psi\in C_c^\infty$, with $\psi\ge0$ nonzero
supported inside $B(0,c_0)$ and $W=1$ on a neighborhood of
$\overline{B(0,c_0)}$. In the rescaled metric solve
$$
 (\square_{\widehat{\mathbf g}}+\widehat{\mathcal V})\widehat w_\pm=0,
 \qquad
 (\widehat w_\pm,\partial_s\widehat w_\pm)(0)=(W,\pm\psi)
$$
and let $\widehat w_{{\rm sc},+}$ solve the scalar wave equation
on the same metric with the plus data. These are the equations for
$w(t,x)=\lambda^{1/2}\widehat w(\lambda t,\lambda x)$ in the original
scale by (S1). In particular $\|dw(t)\|_2=\|d\widehat w(s)\|_2$.
By [the smooth construction (E2)–(E5)](A8-01-energy.md) applied
in rescaled variables the solutions and their gradients are
bounded in each fixed $C H^m$, uniformly on $0\le s\le1$.
The initial profiles are fixed, and the coefficient bounds in
(E3) are uniform by (S1) and the bounds preceding it. Time
derivatives are uniformly bounded at each fixed spatial order
by differentiating (E2). No bound with unscaled high norms enters.

In particular $\widehat w_\pm=W+O(s)$ in $L^\infty\cap L^2$,
and $d\widehat w_\pm=(\pm\psi,\partial_\zeta W)+O(s)$ in $L^2$.
For sufficiently small fixed $c$, the lower bound in (S1)
therefore gives
$$
 \|\mathcal Vw_\pm\|_{L^1_I L^2_x}
   =\|\widehat{\mathcal V}\widehat w_\pm\|_{L^1_{[0,c]}L^2_\zeta}
   \gtrsim_c\delta^2\simeq_c E_0^2d^{1/2}. \tag{S4}
$$
This attains (P1) even with zero external forcing.

Put $R=\widehat w_+-\widehat w_{{\rm sc},+}$. It solves the
scalar wave equation with zero data and source
$-\widehat{\mathcal V}\widehat w_+$. This source and its first
time derivative are $O_m(\delta^2)$ in $C H^m$. By (E4) for
the exact scalar system and (E2), $R,dR$ are $O_m(\delta^2)$
in $C H^m$, and $\partial_s^3 R=O(\delta^2)$ in $C L^2$.
Since $R$ and $\partial_s R$ vanish initially,
$$
 \partial_s^2 R(0)=-\widehat{\mathcal V}(0)W/
                       \widehat{\mathbf g}^{00}(0),\qquad
 \|\partial_s^2 R(0)\|_2\gtrsim\delta^2 .
$$
Taylor's formula in $L^2$ now gives
$$
 \|d(w_+-w_{{\rm sc},+})(c/\lambda)\|_2
       \ge\|\partial_s R(c)\|_2\gtrsim_c\delta^2 . \tag{S5}
$$
This attains (E7). All scaled initial gradient norms are fixed.

## Signed variation of the time flux

Let $\mathcal H_\pm$ be the two fluxes in (W6).
We check that cancellation cannot give a better uniform time
power for their absolute changes. Write
$Y(s,\zeta)=Y_0(s/\lambda,\zeta/\lambda)$ componentwise.
This is the original multiplier evaluated at corresponding points.
One must retain its original frequency cutoffs. Then $Y^0$ is
bounded below by a positive constant, $|Y|\lesssim1$ and
$$
 \|\widehat{\mathbf D}Y\|_\infty
  =\lambda^{-1}\|(\mathbf D Y_0)(s/\lambda)\|_\infty
  \lesssim \lambda^{-1} B(s/\lambda)^2\lesssim\delta^2
$$
by [the A4 current](A4-01-oneform.md) and (S3), using component
norms. This scaling follows because each Christoffel symbol
contains one derivative of the metric.

In (W6) use $dt=ds/\lambda$, $dx=\lambda^{-3}d\zeta$,
$dw=\lambda^{3/2}d\widehat w$ and (S1). Thus the derivative of
$\mathcal H_\pm(s/\lambda)$ in $s$ uses exactly the rescaled
integrand with $Y$ above. Write $\widehat G_\pm=d\widehat w_\pm$.
At $s=0$ the two arrays $\widehat G_\pm$ are pointwise equal or
opposite since $\psi\,\partial_\zeta W=0$. Their stresses coincide
when evaluated at **any common metric**. The uniform $O(s)$ errors
in the gradients in $L^2$ therefore imply
$$
 \|S_{\widehat{\mathbf g}(s)}[\widehat G_+(s)]-
   S_{\widehat{\mathbf g}(s)}[\widehat G_-(s)]\|_{L^1_\zeta}
 \lesssim s .
$$
Consequently the difference of the deformation terms in the
derivatives costs $O(s\delta^2)$. For the potential terms use
the $L^2$ errors in the heights and gradients, keeping $Y$,
$\widehat{\mathcal V}$ and $\widehat\varrho$ at the current time.
This gives almost everywhere
$$
 \frac{d}{ds}\big(\mathcal H_+(s/\lambda)-\mathcal H_-(s/\lambda)\big)
   =2\int\widehat\varrho\,\widehat{\mathcal V}\, W Y^0\psi\,d\zeta
          +O(s\delta^2)\gtrsim\delta^2
$$
for sufficiently small fixed $c$ and $0\le s\le c$.
Here the sign is positive because $f_G=-\mathcal V w$ in (W6).
The leading integral is bounded below by (S1) on the support
of $\psi$. Integrating and using $\mathcal H_\pm(0)\simeq1$ gives
$$
 \max_{\pm}\frac{|\mathcal H_\pm(c/\lambda)-\mathcal H_\pm(0)|}
                     {\mathcal H_\pm(0)}
       \gtrsim_c\delta^2\simeq_c E_0^2d^{1/2}. \tag{S6}
$$
The upper bound follows by (W7) in both directions with zero
forcing. Thus the square-root time power is sharp even for the
absolute variation of the signed-current flux. The examples
require no assertion of sharpness for the separate deformation
term or the ordinary unweighted vertical norm.

## Transferring the test to any admissible plane

The same lower bounds hold uniformly at each allowed $p$. In
the normalized chart choose $F(0,z)=\delta\lambda^{-1}\Phi(\lambda z)$,
$F_\tau(0,z)=0$. Equivalently
$$
 f_0(x)=\delta\lambda^{-1}\Phi(\lambda D_p x),\qquad
 f_1=\beta_p\cdot\partial_x f_0 .
$$
The bounds for $D_p,C$ and their inverses give $E_0\simeq\varepsilon$
by the same scaling. Take $\lambda$ large enough that $\lambda n_p\ge1$
uniformly. Set $s=\lambda\tau$, $\zeta=\lambda z$ and rescale
$F$ as above, retaining the same plane and constant normalization.
By the homogeneous comparison in [A7 (1)](A7-01.md),
$\|\widehat q\|_{C H^m}\lesssim_m\delta$ for every fixed order.
At the origin the normalized metric is flat, $a=\gamma_p$ and now
$\widehat{\mathcal V}(0,0)=12\gamma_p^2\delta^2$.
The uniform positive lower bound on $\gamma_p$ and the coefficient
bounds in (G1) give the same cylinder and derivative estimates
in (S1) with constants depending on the plane bounds alone.
The proof of (S2)–(S5) uses only these properties and the normalized
symmetrizer. In (S6), although individual Christoffel symbols in
rescaled coordinates can be $O(\delta)$, the full covariant
derivative of the retained multiplier is still $O(\delta^2)$ by
(S3) and the A4 frame bound. This yields the same signed difference
and absolute flux lower bound. The corresponding vertical data
given by (G6) have comparable initial energy with constants uniform
over the planes. Normalized and original interval lengths differ
by the bounded factor $n_p$ with bounded reciprocal.
