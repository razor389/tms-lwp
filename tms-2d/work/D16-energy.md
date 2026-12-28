# D16a · The canonical energy on a fixed smooth graph

22 December 2026 · [Question](D16.md) · [Original argument](D03-stability.md) · [Current](D08-current.md)

## 1. Statement

Work in the normalized harmonic chart of the conventions
at the end. Fix $|p|\le A_1$, $Q_p\ge q_1>0$. Let $q=dF$
be the perturbation slope of an existing smooth timelike
minimal graph with $q\in C_J H^\infty$ on a closed
interval $0<|J|\le1$. Assume
$$
 E=\sup_J\|q(t)\|_{H^{4/3}}\le e_*,
 \qquad \mathcal I(J)=\int_J B^2\,dt\le1,\qquad
 B^2=\sum_{j\ge0}\mu_j\|P_j q(t)\|_\infty^2 . \tag{1}
$$
Put $H=H_q=\mathbf g^{-1}$, $\varrho=\sqrt{|\det\mathbf g|}$
and $\mathfrak a^{\alpha\beta}=\varrho H^{\alpha\beta}$.
For $\square_{\mathbf g}z=f$ use
$$
 Z_z=(z,\pi_z),\qquad
 \pi_z=-\mathfrak a^{0\beta}\partial_\beta z,\qquad
 \mathcal H^\theta=H^\theta_x\times H^{\theta-1}_x .
$$
On a closed subinterval $K$ of length $h>0$ set
$$
\begin{aligned}
 S(K)&=L^{20/3}_K L^5_x,& S_0(K)&=L^8_K L^{14/3}_x,\\
 \alpha_S&=1/20,&\alpha_{S_0}&=3/56 .
\end{aligned}
$$
Use $dt,dx$, time outermost. A prime on a mixed space
denotes its dual exponents. All spatial norms are on
$\mathbb R^2$.

**Proposition.** Fix $s_0\in K$, $R\in\{S,S_0\}$ and
$\varrho f\in R'(K)$. For $Z_z(s_0)=D\in\mathcal H^{1/2}$
there is a solution on $K$ satisfying
$$
\begin{aligned}
 &\sup_{t\in K}\|Z_z(t)\|_{\mathcal H^{1/2}}
 +h^{-1/20}\|z\|_{S(K)}
 +h^{-3/56}\|z\|_{S_0(K)}\\
 &\hspace{22mm}\lesssim \|D\|_{\mathcal H^{1/2}}
        +h^{\alpha_R}\|\varrho f\|_{R'(K)} .
\end{aligned} \tag{2}
$$
For free waves the trace time may lie anywhere in $J$.
The solution lies in $C_K\mathcal H^{1/2}$ in the canonical
state and is unique in this class on the given smooth graph.

D08a,c and D10a (2), D15a (2) suffice for D03b (1)
without time powers. For (2) use also D13a (2), applicable
by (1). The threshold and constant in (2) depend only on
the plane bounds and cutoffs. D16b–d give the proof, D16e
the sharp powers and D16f uniqueness with traces recovered
from the height.

## 2. The momentum and the shift

Use the spatial inverse $g^{ij}$ of $g_{ij}=\mathbf g_{ij}$,
the shift $\beta^i=g^{ij}\mathbf g_{0j}$ and $n^{-2}=-H^{00}$.
Then
$$
\begin{aligned}
 T&=n^{-1}(\partial_t-\beta^i\partial_i),
 & H^{0i}&=n^{-2}\beta^i,\qquad
 H^{ij}=g^{ij}-n^{-2}\beta^i\beta^j,\\
 \varrho&=n\sqrt{\det g},
 & \pi_z&=\sqrt{\det g}\,Tz .
\end{aligned} \tag{3}
$$
With $c=n/\sqrt{\det g}$ and $a^{ij}=\varrho g^{ij}$,
the exact first order equations are
$$
\begin{aligned}
 \partial_t z&=c\pi_z+\beta^i\partial_i z,\\
 \partial_t\pi_z&=\partial_i(a^{ij}\partial_j z+
                       \beta^i\pi_z)-\varrho f .
\end{aligned} \tag{4}
$$
Indeed $\mathfrak a^{i\beta}\partial_\beta z=
a^{ij}\partial_j z+\beta^i\pi_z$ and the coordinate
divergence of $\mathfrak a^{\alpha\beta}\partial_\beta z$
equals $\varrho f$. The graph formulas and (1) give
$c,c^{-1}=1+O(E)$, $\beta=O(E)$, $a^{ij}=\delta^{ij}+O(E)$.
All first spatial derivatives of these coefficients are
bounded in $L^3$ by $CE$, by composition and
$H^{1/3}\subset L^3$ as proved in D16b.

Use real states and the bilinear form
$$
 \Omega(Z_z,Z_y)=\int (z\pi_y-\pi_z y)\,dx .
$$
For smooth Sobolev solutions of
$\square_{\mathbf g} z=f$, $\square_{\mathbf g} y=f_y$,
substitution of (4) gives
$$
 \Omega(Z_z,Z_y)(t)-\Omega(Z_z,Z_y)(s)
   =\int_s^t\!\int\varrho(f y-z f_y)\,dx\,d\tau .
 \tag{5}
$$
The two $c\pi_z\pi_y$ terms cancel directly. Integrate
both spatial divergences by parts. The two shift terms
cancel their partners in the time derivatives of the
heights, and symmetry of $a^{ij}$ eliminates the two
spatial products. The same proof with compact cutoffs
and spatial exhaustion works for smooth waves with finite
continuous $L^2$ norms of the heights and their full differentials
and integrable $L^2$ sources. As in D15d §6 mere smoothness
and bounded $L^2$ heights would not justify the pairing.
The identity is oriented, with no reflection of the metric.
Complex estimates follow by applying the real estimates
to both parts.

## 3. Smooth propagation with fixed coefficients

Let $U(t,s)$ be free propagation on the canonical states.
We first construct it on smooth Sobolev data. With
$G=dz$ the system to solve is
$$
 \partial_t G=\mathsf A^i(q)\partial_i G+
                         (f/H^{00},0,0)^T,\qquad
 G(s)=(c\pi_z+\beta^i\partial_i z,\partial_x z)(s).
 \tag{6}
$$
Use D14a (4) for the matrices and symmetrizer. The
spatial block of the symmetrizer is from $H$, whereas
(4) uses the spatial inverse. The leading equation in (6)
uses harmonicity and the lower two rows give
$\partial_t G_i=\partial_i G_0$.

For clarity the qualitative argument of D10d §2 extends
to (6) as follows. With $J_R=\chi(D_x/R)$ real even as in
D14a §3, smooth the initial data and the source by $J_R$,
and use $J_R(\mathsf A^i(q)\partial_i J_R G_R)$ for
the principal part. For each fixed cutoff this is a
linear integral equation with continuous bounded operators
on every $H^m$ on $J$. The successive integrals converge
in either direction by the factorial bound on ordered time
integrals. For each integer $m\ge0$ the energy
$\mathcal H_m$ of D14a with symmetrizer $\mathsf S(q)$ obeys
$$
 |\mathcal H_m'|\le C_{m,q}
                  \big(\mathcal H_m+\|f\|_{H^m}^2\big).
$$
In D14a (6) the commutator $[J_R,\mathsf S(q)]$ costs
$O_q(R^{-1})$ by the first kernel moment, cancelling the
derivative of $J_R$. The time derivative of $\mathsf S(q)$
is bounded. Each spatial derivative on a coefficient leaves
at most $m$ on $G_R$. These constants may use higher
smooth graph norms and are independent of $R$.

On the resulting bounded sets in $C_J H^2$, removing
either cutoff in the principal part costs $O_q(R^{-1})$
in $C_J L^2$, by the $H^1$ tail bound. The smoothed source
also converges there for smooth Sobolev forcing. The order
zero energy for (6) with residual differences proves the
Cauchy property in $C_JL^2$. Interpolation with the higher
uniform bounds gives convergence in each $C_J H^m$.
Recover $z(t)=z(s)+\int_s^t G_0(\tau)\,d\tau$.
The exact lower rows give $\partial_i z=G_i$, and the
upper row gives the scalar wave equation. This also proves
uniqueness for smooth Sobolev solutions and the composition
law $U(t,s)U(s,l)=U(t,l)$.

## 4. Two uniform orders

For free propagation the quantitative bounds are
$$
 \sup_{s,t\in J}\|U(t,s)\|_{\mathcal H^b\to\mathcal H^b}
             \lesssim1,\qquad b=0,1 . \tag{7}
$$
Indeed $\mathcal L(dz)=(\square_{\mathbf g}z,d^2z)=0$.
The D08a frame $e$ with $e_0$ future has
$\|\mathbf D e(t)\|_\infty\lesssim B(t)^2$ on each slice.
Its construction is independent of the short interval.
For $S[G]=G\otimes G-\tfrac12\mathbf g\,H(G,G)$ use
the current $-S[G]^\alpha{}_\beta e_0^\beta$ of D08c
(2)–(3). With $G=dz$ its positive mass satisfies
$$
 \mathcal M=\int_{\Sigma_t} S[G] (T,e_0)\,d\mu_g
     \simeq\|G(t)\|_2^2,\qquad
 |\mathcal M'|\lesssim B^2\mathcal M .
$$
Here $T^\flat=-n\,dt$, $d\mu_g=\sqrt{\det g}\,dx$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$. Only
the symmetric deformation contributes to this current.
The integral hypothesis in (1) gives
$\sup_J\|dz(t)\|_2\lesssim\|dz(s)\|_2$ in either direction.
Recover the height ball by integrating $\partial_t z$ in
$L^2$ using $|J|\le1$. Equations (3)–(4) give (7) at
$b=1$.

The pairing $\Omega$ identifies the dual of $\mathcal H^b$
with $\mathcal H^{1-b}$. Indeed in the Fourier pairing
the weights $\langle\xi\rangle^b,\langle\xi\rangle^{b-1}$
match the reciprocal weights on the two opposite slots.
Test smooth data against arbitrary smooth terminal states
$Y$ and use (5),
$$
 \Omega(U(t,s)D,Y)=\Omega(D,U(s,t)Y).
$$
At $b=0$ the right side costs at most
$C\|D\|_{\mathcal H^0}\|Y\|_{\mathcal H^1}$. This proves (7)
including the $H^{-1}$ momentum and all trace times.
Density extends both bounds. The half order will follow
directly by frequency summation.
