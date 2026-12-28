# F2-01 · What the frame frequency cancels

21 December 2026 · [Experiment](F2.md) · [Full estimate by scalar transfer](F2-01.md)

This calculation diagnoses the spatial correction to (B8). The proof
of (1)–(2) in F2-01 is independent of any quantization of that correction.

## Low coefficient and both roots

Use the $a^i,d^{ik}$ of [(B3)](F1-01-blocks.md) and let $A$ be one
component. Write $\mu=2^j$, fix $m_0\ge6$, $j\ge m_0$, and retain
$A_<=S_{j-m_0}A$ at scale $\kappa=2^{j-m_0}$. Both terms of
$[A_<,P_j]\partial_i$ see only an enlarged spatial annulus about $\mu$.
For $\partial_i\mapsto i\xi_i$, $P_j$ with symbol $\rho_j$ and kernel $K_j$,
Taylor expansion in $z=x-y$ gives
$$
 [A_<,P_j]\partial_i f
 =-\partial_\ell A_<\,(\xi_i\partial_{\xi_\ell}\rho_j)(D_x) f
 -\int_0^1(1-r)\int K_j(z)z_\ell z_b
    \partial_{\ell b}A_<(x-rz)\partial_i f(x-z)\,dz\,dr .
$$
Indeed the Fourier transform of $z_\ell K_j$ is $i\partial_{\xi_\ell}\rho_j$.
By the Hölder estimate of (B4) the second term is bounded in $L^2$ by
$C\epsilon B\kappa^{3/2}\mu^{-1}\|\widetilde P_j f\|_2$ on that annulus.
Thus even the remainder grows like $\sqrt\mu$ at fixed gap.
Choosing $\kappa\le\mu^{2/3}$ controls this remainder alone.
Comparable coefficient inputs and high inputs with low output retain
the (B4) bound at weight $1/4$. The finite bottom range $0\le j<m_0$
uses (B4) as well, without a homogeneous inversion at zero frequency.

Write $\xi$ for spatial frequency, $\zeta=(\xi_0,\xi)$,
$$
 p_{\mathbf g}=\mathbf g^{00}(\xi_0^2+a\cdot\xi\,\xi_0+d^{ik}\xi_i\xi_k),
 \quad \Delta=((a\cdot\xi)^2/4-d^{ik}\xi_i\xi_k)^{1/2},\quad
 \tau_\pm=-a\cdot\xi/2\pm\Delta .
$$
For $\xi\ne0$, $\zeta_\pm=(\tau_\pm,\xi)$ and
$H_\pm=\partial_t-\partial_\xi\tau_\pm\cdot\partial_x+
\partial_x\tau_\pm\cdot\partial_\xi$, let $\ell_a=Y_a^\alpha\zeta_\alpha$.
With the Poisson bracket differentiating $p_{\mathbf g}$ first in frequency,
$$
 \{p_{\mathbf g},\ell_a\}
 =2\mathbf g(\mathbf D_{\zeta^\sharp}Y_a,\zeta^\sharp),\qquad
 H_\pm(\ell_a|_{\zeta_\pm})=
 \frac{\{p_{\mathbf g},\ell_a\}|_{\zeta_\pm}}{\pm 2\mathbf g^{00}\Delta}.
$$
The first equality follows by differentiating the inverse metric using
$\mathbf D\mathbf g=0$. The second uses implicit differentiation of both
simple roots, including the time derivative. For the standard seeds
$R_\pm=|(\ell_i|_{\zeta_\pm})_{1\le i\le3}|\simeq|\xi|$, so
$|H_\pm R_\pm|\lesssim B^2|\xi|$ by [F0-01](F0-01.md).
The same calculation applies at scale $\kappa$ with the graph of
$S_{j-m_0}\phi$ and the matching partial frame. In fact the slope is
$S_{j-m_0}q$ and F0-01 (6) estimates precisely its projected derivatives.
Ordinary derivatives of this metric and frame, including $\partial_t$,
cost $C\epsilon\sqrt\kappa B$ and their tails cost
$C\epsilon B/\sqrt\kappa$. Here the coefficient formed from the coarse
slope is generally different from $S_{j-m_0} A(q)$.

At the level of the differential symbol computed with one common metric,
insert the polarization $F_\alpha=\zeta_{\pm,\alpha}c$. The principal
commutator from the first Taylor term is
$\pm 2\Delta (H_\pm\rho_j)c$, since
$$
 \partial_x\tau_\pm=-\frac{\partial_x a^i\,\xi_i\tau_\pm+
                              \partial_x d^{ik}\xi_i\xi_k}{\pm 2\Delta}.
$$
Thus the real principal pairing in (B8) is
$J^0(\zeta_\pm)H_\pm(\rho_j^2)|c|^2$, where
$J^0(\zeta_\pm)=-(\pm\mathbf g^{00}\Delta)\ell_0|_{\zeta_\pm}>0$.
A radial cutoff evaluated at $R_\pm$ instead has Hamilton derivative
$O(B^2)$ on its support.

## Weight test and the failed inference

For a frozen null covector $\zeta_\pm$ the current has spatial velocity
$V_\pm=-\partial_\xi\tau_\pm$. A correction to its time density by
$d_j J^0$, $d_j=\rho_j(R_\pm)^2-\rho_j(\xi)^2$, must include the spatial
part. Differentiating the full weighted current tests
$-d_j J^0(\partial_t+V_\pm\cdot\partial_x)v$ against $w_\lambda$.
This vanishes for $\zeta_\pm$ parallel to an exact $dv$.

For example freeze the affine slope $q=A\,dx^1$ and take
$v=-t+\sqrt{1+A^2}x^1$,
$\zeta_-=\xi_1dv/\sqrt{1+A^2}$ with $\xi_1>0$. Here
$\mathcal G_v(\zeta_-)=0$ in the one-form convention,
$Y_0=T$, $Y_1=(1+A^2)^{-1}\partial_1$,
$J^0=\xi_1^2/(1+A^2)$ and $R_-=\xi_1/(1+A^2)$.
On a strictly increasing part of the annulus, choose $A\ne0$ small
so $d_j<0$. The time correction alone gives
$-d_j J^0\partial_t v=d_j J^0<0$ on the pure missing covector.
This is a local frozen test. An affine graph of nonzero slope is outside
the global Sobolev hypotheses.

Quantizing the scalar radius would still require control of high
coefficient frequencies and of the good contractions of the operator
output in the weighted cross term. Moving $W_\lambda(v-\tau)$ through
a scale $\mu$ convolution gives only $C\min(1,\lambda/\mu)$ by the
kernel first moment. This is small for $\mu\gg\lambda$ and of order one
for $\mu\simeq\lambda$ or $\mu\ll\lambda$. Moving a phase direction through
a projection has no derivative bound in the hypotheses. Thus the frozen
calculation does not by itself establish the corrected operator estimate.
The [graph averages](F2-01-frame.md) use a full current for each smoothed
one-form and the [scalar transfer](F2-01-transfer.md) controls the
remaining terms by a vertical time trace in all three frequency ranges.
