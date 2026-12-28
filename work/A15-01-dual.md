# A15-01 · Negative energy and the exact momentum difference

21 December 2026 · [Linear waves](A15-01-linear.md) · [Pairs](A15-01-pairs.md) · [Result](A15-01.md)

Use the physical equations (L1)–(L5) and the Fourier norm
$\|u\|_{\dot H^{-1}}=\||\xi|^{-1}\widehat u\|_2$ with unitary
transform. Realize $\dot H^1$ by its $L^6$ representatives.
All pairings below use $dx$. Uniform constants use the low
bounds in (L1) and the fixed profiles.

## Momentum and the zero frequency

For $c\in L^\infty$ with $\partial_x c\in L^3$,
$$
 \|\partial_x(cu)\|_2
 \le \big(\|c\|_\infty+C\|\partial_x c\|_3\big)\|\partial_xu\|_2.
 \tag{N1}
$$
Indeed use the product rule and $\|u\|_6\lesssim\|\partial_x u\|_2$.
Approximate by compact smooth tests, first cutting off on balls
of radius $R'\to\infty$ (the cutoff derivative error costs the
$L^6$ tail), then mollifying. The dual of $\dot H^1$ under this
pairing is the displayed $\dot H^{-1}$ by Plancherel and density
of smooth Fourier tests away from zero. Thus (N1) also acts by
duality on $\dot H^{-1}$. It uses no inhomogeneous bound at zero.
The coefficients $B^{\pm1},\beta^i,C^{ij},A^{\alpha\beta}$ of
(L2) obey (N1) uniformly by (L1). In particular for $z\in L^2$
$$
 \|dz\|_{\dot H^{-1}}
   \simeq \|z\|_2+\|\partial_t z\|_{\dot H^{-1}}
   \simeq \|z\|_2+\|\pi_z\|_{\dot H^{-1}} .
 \tag{N2}
$$
Here $\|\partial_x z\|_{\dot H^{-1}}=\|z\|_2$ by summing the
three spatial squares, and both velocity conversions use (L2).
The equivalences also determine when the norms are finite.

## Testing from a terminal slice

For vertical waves $z,w$ on one graph define the coordinate current
$$
 J^\alpha=A^{\alpha\beta}(w\partial_\beta z-z\partial_\beta w),
 \quad J^0=z\pi_w-w\pi_z,\quad
 \partial_\alpha J^\alpha=w\mathcal L^\phi z-z\mathcal L^\phi w.
 \tag{N3}
$$
The cross derivatives cancel by symmetry. This is a density,
with invariant vector $J/\sqrt Q$. In particular
$J^0 dx=Q^{-1}(zTw-wTz)d\mu_g$ since
$\pi_z=a_*n^{-1}Tz$ and $n\,d\mu_g=\sqrt Q\,dx$.
Let $\mathcal L^\phi w=0$ and
$\mathcal L^\phi z=G-\partial_\alpha\mathcal R^\alpha$.
For $p=\pi_z-\mathcal R^0$ one has
$$
 \begin{aligned}
 \partial_\alpha(J^\alpha+w\mathcal R^\alpha)
       &=wG+\mathcal R^\alpha\partial_\alpha w,\\
 \left[\int(z\pi_w-wp)\,dx\right]_{t_0}^{t}
       &=\int_{t_0}^t\!\!\int
                (wG+\mathcal R^\alpha\partial_\alpha w)\,dx\,ds .
 \end{aligned} \tag{N4}
$$
The integral is oriented, including negative elapsed times.
First use smooth Sobolev waves, including the heights in $L^2$,
with smooth Sobolev $\mathcal R,G$. A cutoff at radius $R'$
has error bounded by $C/R'$ times the integral of
$\|w\|_2(\|dz\|_2+\|\mathcal R\|_2)+\|z\|_2\|dw\|_2$.
No such height bound is needed in the final estimate.

Prescribe $(w,\pi_w)(t)=(\eta,\zeta)$ arbitrary real compact
smooth with $\|\partial_x\eta\|_2^2+\|\zeta\|_2^2\le1$.
By (L5) the energy and $\|w\|_6$ cost at most a uniform
constant on the intervening interval $K$. Take the supremum in
(N4), using duality for $G$, to obtain
$$
 \boxed{\displaystyle
 \|z(t)\|_2+\|p(t)\|_{\dot H^{-1}}\lesssim
 \|z(t_0)\|_2+\|p(t_0)\|_{\dot H^{-1}}
       +\|G\|_{L^1_K\dot H^{-1}}+\|\mathcal R\|_{L^1_KL^2}.}
 \tag{N5}
$$
The terminal supremum itself verifies finiteness. For smooth
waves $\partial_t p=\partial_i(F_z^i+\mathcal R^i)-G$ gives
strong continuity in $\dot H^{-1}$ whenever the right side
of (N5) is finite on $I$. In particular for the homogeneous
equation this proves the two-way estimate from any time by
interchanging $t,t_0$ and using (N2).

On each fixed smooth graph (N5) with $\mathcal R=0$ extends
(L3) to data in $L^2\times\dot H^{-1}$ and
$G\in L^1_I\dot H^{-1}$ with solution continuous in those state
spaces. Indeed approximate by smooth inputs (annular Fourier
approximation suffices in $\dot H^{-1}$). The two rows of (L3)
pass in distributions by (N1), with time derivatives in
$L^1 H^{-1},L^1 H^{-2}$ respectively. For uniqueness, test these
distributional rows against the smooth terminal wave as in (N4).
The time product rule holds by temporal mollification in the
interior, pairing with $\pi_w$ in $H^1$ and $w$ in $H^2$,
then using state continuity to reach the faces. Spatial pairings
are justified by approximation in those spaces since fixed graph
derivatives are bounded. Substitution of (L3) cancels
the two $B^{-1}$ terms. The $C$ terms cancel by
symmetry, and the two shift pairs cancel. This gives (N4) with
$\mathcal R=0$ and hence uniqueness.

## Subdividing exact solutions

Let $D^\theta=D^0+\theta E$, $0\le\theta\le1$, be smooth
Sobolev data whose entire segment lies in the enlarged
[A13 (C1)](A13-01-charts.md) family on $I$, with a common
inhomogeneous slope bound as in (L1). Use $q^\theta=d\phi^\theta$ for the
exact solutions. Put $G_E=q[E]$, assume $\|G_E\|_{\dot H^{-1}}$
finite, and take
$z=\phi^{\theta+h}-\phi^\theta$, $0<h\le1-\theta$.
At the background $\phi^\theta$ define
$$
 \mathcal F(q)=Q(q)^{-1/2}m^{-1}q,\quad \Pi(q)=-\mathcal F^0(q),
 \qquad
 \mathcal R=\mathcal F(q^\theta+dz)-\mathcal F(q^\theta)
                                    -D\mathcal F(q^\theta)dz .
$$
Then $D\mathcal F=A$ by the graph inverse, so
$$
 \mathcal L^{\phi^\theta}z=-\partial_\alpha\mathcal R^\alpha,\quad
 \pi_z-\mathcal R^0=\Pi(q^{\theta+h})-\Pi(q^\theta).
 \tag{N6}
$$
Thus (N4) uses the exact nonlinear momentum increment on both
time faces. To recover ordinary velocities, write
$\Pi=v/\sqrt Q$ and $v=\Pi\sqrt{(1+|W|^2)/(1+\Pi^2)}$.
For either map, differences are a matrix coefficient times
differences of its arguments by integration of its differential.
Extend the forward map smoothly with bounded derivatives outside
the compact slope range by a cutoff supported in $Q>0$ before
using this formula. The inverse is smooth on all bounded sets.
Both matrix coefficients obey (N1) by (L1), the chain rule
and the first two derivative bounds. Hence
$$
 \|dz\|_{\dot H^{-1}}\simeq
        \|z\|_2+\|\Pi(q^{\theta+h})-\Pi(q^\theta)\|_{\dot H^{-1}}.
 \tag{N7}
$$
All these multipliers are continuous in time in $L^\infty$
with first spatial derivatives continuous in $L^3$.

Exhaustion in A13 (3) gives $\|dz\|_{C_I L^2}\lesssim h\|G_E\|_2$.
The separate $H^{7/4}$ bounds and the Fourier split of
[A14 (D1)–(D3)](A14-01-data.md) give $\|dz\|_{C_I L^\infty}
\lesssim h^{1/7}$. The integral remainder, with the same
smooth extension of the flux, therefore satisfies
$$
 \|\mathcal R\|_{L^1_I L^2}\lesssim h^{8/7}.
$$
There is no need to estimate a time derivative of the remainder
in a negative norm. Equations (N5)–(N7) give
$$
 \|dz\|_{C_I\dot H^{-1}}\lesssim h\|G_E\|_{\dot H^{-1}}+h^{8/7}.
$$
Sum over $1/h$ equal steps and let $h\downarrow0$ along reciprocal
integers. This proves
$$
 \boxed{\displaystyle
 \|q^1-q^0\|_{C_I\dot H^{-1}}\lesssim\|G_E\|_{\dot H^{-1}} .}
 \tag{N8}
$$
Apply it to [A14's segment](A14-01-data.md) with
$G_E=P_i q[D]$ supported in $2^{i-1}\le|\xi|\le2^{i+1}$.
Plancherel gives (A15), including continuity, on the original
interval with its original threshold. The initial slice also
gives the matching lower bound. Neither full input needs to
belong to $\dot H^{-1}$.
