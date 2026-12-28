# A8-01 · Shift, sign, low frequencies and smoothing

21 December 2026 · [Geometry](A8-01-geometry.md) · [Current](A8-01-current.md) · [Sharpness](A8-01-sharpness.md) · [Result](A8-01.md)

Use plane bounds admitting the stated examples. The data for
nonflat backgrounds below pull back by [A5 (C1)](A5-01-coordinates.md).
They are smooth Sobolev data with small $E_0$, so [A7](A7-01.md)
supplies exact solutions. Computations of initial jets use the
solved time equation on the initial slice only.

## A plane with nonzero shift

Take $p=(1,4/3,0,0)$ and $f=0$. Then $Q_p=16/9$,
$d_p=5/3$, $\gamma_p=3/4$, $n_p=4/5$,
$\beta_p=(12/25,0,0)$ and $\varrho=1$. In the $0,1$ block
$$
 (\mathbf g_x^{\alpha\beta})=
 \begin{pmatrix}-25/16&3/4\\3/4&0\end{pmatrix},\qquad
 \pi_v^x=\tfrac{75}{64}\partial_t v-\tfrac9{16}\partial_1 v,\qquad
 \pi_v^y=\tfrac9{16}\partial_\tau v^c=\tfrac35(\pi_v^x)^c . \tag{T1}
$$
Here $\pi_w^y=\tfrac43\pi_v^y$.
For $u=z^1-\tau=\tfrac53 x^1$, the future optical gradient is
$L'=\partial_\tau+\partial_{z^1}=\tfrac54\partial_t$.
Indeed $T=\tfrac54\partial_t-\tfrac35\partial_1$,
$N=\tfrac35\partial_1$, $b^{-1}=-T(u)=1$ and $L=L'=T+N$.
In particular $\partial_t u=0$ leaves a nonzero momentum.

For a smooth compactly supported real $\chi(x)$, set
$v_1=\chi$, $v_2=t^2\chi/2$, $h_i=\mathcal L_xv_i$. Then
$$
 \Omega_x(t)=\tfrac{75}{64}t\|\chi\|_2^2,\qquad
 v_2h_1-v_1h_2=\tfrac{75}{64}\chi^2-\tfrac98 t\chi\partial_1\chi .
$$
The mixed term integrates to zero. In the normalized chart the
pairing equals $\Omega_x(\tau/n_p)$, whose derivative agrees with
(G8) since $\gamma_p d_p=1/n_p$. Where $\chi$ is locally one,
$\mathcal L_xv_2=-75/64$, $w_2=75\tau^2/128$ and
$\square_{\mathbf g}w_2=-75/64$, while
$\mathcal L_y v_2^c=-225/256$. Dropping the determinant from the
density transform changes this last value.

To detect the mixed row even after integration take
$v_1=\partial_1\chi$, $v_2=t\chi$. Integration by parts gives
$\Omega_x(t)=-(9/8)t\|\partial_1\chi\|_2^2$. Writing
$\Delta_\perp=\partial_2^2+\partial_3^2$, the sources are
$h_1=(3/4)\Delta_\perp\partial_1\chi$ and
$h_2=(3/4)t\Delta_\perp\chi+(9/8)\partial_1\chi$.
The transverse terms cancel in the integrated identity, leaving
$\Omega'(\tau)=-(45/32)\|\partial_1\chi\|_2^2$ in (G8).

## Signed potential and the additive constant

On this same reference plane prescribe near $z=0$
$F(0)=\kappa c(z^1)^2/2$ and $F_\tau(0)=\kappa r z^1$,
using a fixed smooth compact cutoff equal to one there.
Take $c,r$ fixed and $\kappa$ small. At the origin $q=0$,
$U=(-9/20,4/5,0,0)$ and the only possibly nonzero block of
$H=\partial_y^2 F$ is $\kappa\left(\begin{smallmatrix}c&r\\r&c\end{smallmatrix}\right)$.
The $00$ entry follows from minimality. Thus
$$
 \Theta=\gamma_p H,\qquad
 \mathcal V=2\gamma_p^2\kappa^2(c^2-r^2) . \tag{T2}
$$
The potential takes both signs and vanishes for $c=\pm r$.
For a coordinate check at this point, differentiating the trace
equation gives
$\square_{\mathbf g}q_\nu=2U^\alpha H_{\alpha\beta}m^{\beta\mu}H_{\mu\nu}$.
The determinant derivative in (G2) gives
$D_q a=-\gamma_p U$ and
$D_q^2a=\gamma_p(2U\otimes U-\gamma_p^2 m^{-1})$ at $q=0$.
In $\square_{\mathbf g}a$ the two $U$ terms cancel, leaving
$-2\gamma_p^3\kappa^2(c^2-r^2)$ as required by (G3).

Take $c=0,r=1$ and $v=1$ locally. Then $\pi_v^y=0$ but
$\pi_w^y=\partial_\tau a=-3\kappa/5$. This detects the correction
in (G7). If a global $v=1$ were allowed as a representative of
zero in the homogeneous seminorm, $dv=0$ but $d_yw=d_ya$ would
be nonzero on an open set. Thus (G6) genuinely uses a choice of
representative.

## Low frequencies on the zero graph

At the data time take $v_0=R^{-1/2}\chi(x/R)$ for nonzero smooth
compact $\chi$, $v_1=0$ and $R\ge1$. Then
$\|\partial_xv_0\|_2=\|\partial_x\chi\|_2$ and
$\|v_0\|_2=R\|\chi\|_2$. Hence a height estimate needs its initial
$L^2$ term. For a failure of the global pairing use
$$
 v_1(t,x)=\langle x\rangle^{-1},\qquad
 v_2(t,x)=t\langle x\rangle^{-2},\qquad
 \langle x\rangle=(1+|x|^2)^{1/2}.
$$
Both heights are in $C\dot H^1$, both velocities in $C L^2$,
and $\square_m v_i\in L^1_KL^2$ by differentiation. Yet at $t=0$
the density in (G8)'s pairing is $\langle x\rangle^{-3}$, with
logarithmically divergent integral. Pointwise cancellation of the
momentum correction does not imply existence of the global pairing.

## A smoothing bound that fails across backgrounds

The commutator in [the weak trace argument (W5)](A8-01-current.md)
need not be small uniformly on a single slice. Take
$p=(1/2,0,0,0)$, $z=x$, $n_p=\sqrt3/2$, $\ell_0=1/(2n_p)$.
Fix a nonzero real Schwartz function $\psi$ with spatial Fourier
support in $3<|\xi|<4$. For dyadic $\lambda\gg1$ prescribe
$F(0)=0$, $q_0(0,z)=\delta\psi(\lambda z)$ with
$\delta=\varepsilon\lambda^{-1/4}$ and small fixed $\varepsilon$.
Then $E_0\simeq\varepsilon$. On this slice the spatial block of
the metric is the identity, the mixed row vanishes and
$\mathbf g_{00}=-1+2\ell_0 q_0+q_0^2$, giving
$H^i_{0j}=(1-2\ell_0 q_0-q_0^2)\delta_{ij}$ for spatial $j$.
Use normal data $w_0=\lambda^{1/2}\psi(\lambda z)$ and $w_1=0$.
Then $G=(0,\partial_z w_0)$ has fixed $L^2$ norm,
$J_\lambda G=0$ and
$$
 \sum_i([J_\lambda,H^i]\partial_i G)_0
 =\lambda^{5/2}
 J_1\big((-2\ell_0\delta\psi-\delta^2\psi^2)\Delta\psi\big)
                                      (\lambda z) . \tag{T3}
$$
Its $L^2$ norm is comparable to $\lambda\delta$ since
$\int\psi\Delta\psi=-\|\partial_z\psi\|_2^2<0$ gives nonzero
output near frequency zero and $J_1$ is one there.
In contrast $B^2+\|\Theta\|_6^2\lesssim\delta^2\lambda$
by the annular support and solved time equation. Thus a uniform
bound of this commutator by the geometric energy coefficient
times $\|G\|_2$ fails on the initial slice. The convergence in
(W5) takes the cutoff to infinity at a fixed graph and input.

## A fixed graph with varying inputs

Even with one fixed graph, the commutator in (W5) need not tend
to zero in operator norm on a slice. Keep the plane of (T3) and
use $F(0)=0$, $q_0(0,z)=\varepsilon z^1\chi(z)$ with $\chi=1$
on a neighborhood of the support of a fixed nonzero
$b_0\in C^\infty_c$. Set $A=1-2\ell_0q_0-q_0^2$. On this support
$\partial_z A=-2\varepsilon(\ell_0+\varepsilon z^1)e_1$.
For the real even cutoff $\rho$ of A6 (E5) choose
$\xi=\sigma e_1$, $1<\sigma<2$, with $\partial_1\rho(\xi)\ne0$,
possible since the cutoff changes from one to zero.
Take $w_0=R^{-1}b_0(z)\cos(R\xi\cdot z)$ and $w_1=0$.
The norm of its gradient tends to $|\xi|\|b_0\|_2/\sqrt2$.
The commutator time row is
$$
 [J_R,A]\Delta w_0
 =-|\xi|^2b_0\sin(R\xi\cdot z)\,
       \partial_\xi\rho(\xi)\cdot\partial_z A+O_{L^2}(R^{-1}). \tag{T4}
$$
Indeed on an input $e^{iR\xi\cdot z}b$ the demodulated symbol is
$\rho(\xi+\eta/R)$ at frequency $\eta$. Taylor expansion leaves
an $L^2$ error bounded by $CR^{-2}\|\partial_z^2 b\|_2$. The
constant terms cancel and the first order term in the commutator
is $-iR^{-1}b\,\partial_\xi\rho(\xi)\cdot\partial_z A$.
Apply this to the leading amplitude $-R|\xi|^2 b_0$ of the
Laplacian and take real parts. The remaining amplitudes cost
$O(R^{-1})$ after commutation. Squaring and integrating the
oscillation gives limiting norm
$|\xi|^2\|b_0\,\partial_\xi\rho(\xi)\cdot\partial_z A\|_2/\sqrt2>0$
for small fixed positive $\varepsilon$.
