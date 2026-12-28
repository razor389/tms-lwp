# O1-01 · The corrected oscillatory integral on one slab

21 December 2026 · [Optical construction](O1-01.md) · [Derivative estimates](O1-01-derivatives.md)

## Statement and input scales

Use the slab, phases, and parameters of O1-01. Write $\ell=|I|$,
$X=X_I$, $D=(M\ell X)^{1/2}$, $P=1+M\ell$,
$M\simeq\lambda^{2/3}$, $\ell,X\le\delta\lambda^{-1/3}$, so $MP\lesssim\lambda$.
The input is spatial Fourier data on $\mathbb R^3$, with the unitary
Fourier convention. Take a real smooth radial cutoff $\chi(\xi/\lambda)$
supported where $1/2<|\xi|/\lambda<2$. Put
$$
 U=|\xi|u(t,x,\xi/|\xi|),\quad C=|\xi|c(t,x,\xi/|\xi|),\quad
 \Phi=U+h C,\quad \Phi_\pm(t,x,\xi)=\pm\Phi(t,x,\pm\xi).
$$
These are homogeneous of degree one in $\xi$ away from zero. For either sign let
$$
 T_\pm f(t,x)=(2\pi)^{-3/2}\int e^{i\Phi_\pm(t,x,\xi)}
                       \chi(\xi/\lambda) f(\xi)\,d\xi .
$$
We prove
$$
 \boxed{
 \sup_{t\in I}\big(\|T_\pm f\|_2+\lambda^{-1}\|\partial_{t,x}T_\pm f\|_2\big)
 \lesssim\|f\|_2,\qquad
 \lambda^{-1}\|\square_{\mathbf g}T_\pm f\|_{L^1_I L^2_x}
 \lesssim \big(\epsilon D+D^2+X+(\lambda/M)X\big)\|f\|_2 .}
 \tag{P1}
$$
Both terms on the left use the full output, including spatial frequency
zero. Only the input has been cut off. The constants use finitely many
derivatives of the fixed profile. In particular the relative error in (P1)
is $O(\delta)$, with no sum of individual cap norms. This is a statement
about the scalar graph wave operator on these explicit integrals.

## A fixed time $L^2$ estimate

We give the operator proof since the sign or size of a pointwise defect
alone would not yield (P1). Suppress $t$ and use the plus sign, the other
following by reflection and complex conjugation. From the derivative
calculation, for $k\ge0$, $j\ge1$ and $|\xi|\simeq\lambda$,
$$
\begin{aligned}
 |\partial_x^k\partial_\xi^j(\partial_x U,C)|
   &\lesssim_{k,j} M^k M^{1-j},&
 |\partial_x\partial_\xi U-I_3|&\ll1,\qquad |\partial_\xi C|\lesssim\epsilon .
\end{aligned} \tag{P2}
$$
For $j=1$ these bounds hold at every nonzero frequency by homogeneity.
We allow a smooth amplitude $a_0(x,\xi)$ supported in the same annulus
with seminorms
$$
 |\partial_x^k\partial_\xi^j a_0|\le C_{kj} M^{k-j},\qquad k,j\ge0 .
 \tag{P3}
$$
An additional bounded multiplication in $x$ outside the integral is allowed.
The assertion is a uniform $L^2_\xi\to L^2_x$ bound with a constant linear
in a finite maximum of the seminorms.

The actual height tail at a fixed time belongs to the class of real functions
$H$ satisfying
$$
 \||\xi|^{11/4}\widehat H\|_2\le C_0\epsilon,\qquad
 \int (M+|\xi|)|\widehat H(\xi)|\,d\xi\le C_0\epsilon M^{-1/4}.
 \tag{P4}
$$
For the Fourier cutoff this follows from spatial $d\phi\in H^{7/4}$,
the support $|\xi|\ge M$, and Cauchy–Schwarz. For a smooth compactly
supported convolution in physical space with unit mass and zero first
moments use $|1-\widehat{\kappa}(\xi/M)|\lesssim\min(1,|\xi/M|^2)$
in multiplier normalization. On a dyadic shell $r\le M$ the $M$ part
of the last integral then costs at most
$C\epsilon M^{-1} r^{3/4}$, summing to $C\epsilon M^{-1/4}$.
The first bound follows from the bounded multiplier. These calculations
use only spatial derivatives of the height, with constant modes annihilated.
The class (P4) is preserved by multiplying the Fourier transform by
any real even function taking values in $[0,1]$.

### Localization to a spatial cube of side $M^{-1}$

For the phase $U+HC$, fix a smooth spatial cutoff $\alpha$ in a cube
of side $O(M^{-1})$, with $\|\partial_x^k\alpha\|_\infty\lesssim_k M^k$.
Let $\mathcal B$ be the supremum of the norm of the resulting operator
$\alpha T_H$ over (P4) and cube centers for this amplitude. It is finite
at fixed $\lambda$ by the volume bound $C(\lambda/M)^{3/2}$ on its
Hilbert–Schmidt norm. We first prove $\mathcal B\lesssim1$ when the
needed seminorms in (P3) are bounded by one. No $\xi$ derivatives of the
amplitude are needed in this local step.

In $(\alpha T_H)^*(\alpha T_H)$ split input pairs $(\xi,\eta)$ into
cubes in a common dyadic grid of side $d=2^l M$, $l\ge0$.
Use neighboring cubes at the bottom, with touching closures counted
as neighbors. All other pairs use the largest scale with nonneighboring
cubes whose parents are neighbors. This partitions up to null sets,
and at each scale a cube has a bounded number of partners. Thus a
uniform operator bound on one pair at a given scale costs only a constant
multiple of that bound at that scale, by Cauchy–Schwarz on the cube
indices. Bottom neighbors cost $O(1)$ by the crude kernel size $CM^{-3}$
and frequency volume $O(M^3)$.

For a separated pair $|\xi-\eta|\simeq d$. Set $\kappa=d(M/d)^{1/20}$.
Let $H_0$ be $H$ smoothed by a real even multiplier in $[0,1]$ equal to
one on $|\xi|\le\kappa$ and zero for $|\xi|\ge2\kappa$.
For the phase difference $F=(U+H_0 C)(x,\xi)-(U+H_0 C)(x,\eta)$,
$$
 |\partial_x F|\gtrsim d,\qquad
 |\partial_x^k F|\lesssim_k d\,\kappa^{k-1}\quad(k\ge1).
$$
Indeed $\partial_\xi\partial_x U$ is close to the identity,
$|H_0|\lesssim\epsilon M^{-5/4}$ and
$|\partial_x^k H_0|\lesssim_k\epsilon M^{-1/4}\kappa^{k-1}$
for $k\ge1$. Integrate the first $\xi$ derivative of each homogeneous
factor on the straight segment, using continuity at zero if it crosses
zero. In particular $H_0\partial_x\partial_\xi C=O(\epsilon M^{-1/4})$.
Repeated integration by parts in $x$ using
$\partial_x F\cdot\partial_x/(i|\partial_x F|^2)$ bounds the local
kernel by $C_N M^{-3}(\kappa/d)^N$. The Schur bound for the pair is
$C_N(d/M)^3(\kappa/d)^N$, summable for $N>60$.

For the error set $H_\theta=H_0+\theta(H-H_0)$, $0\le\theta\le1$, so $H_\theta$ is
in the same class. Differentiating the paired exponential in $\theta$
produces, up to sign,
$$
 i(H-H_0)(x)\big(C(x,\xi)-C(x,\eta)\big).
$$
Subtract $C(x,\xi_c)$ from both entries for any common center within
$O(d)$ of both cubes. The two differences are each $O(d)$ by (P2).
Each resulting integral is a product of two local operators, one adjointed.
One has norm at most $\mathcal B$ by sharp input restriction.
The other has Hilbert–Schmidt norm at most
$$
 C d^{3/2}d\|H-H_0\|_2
 \lesssim \epsilon d^{5/2}\kappa^{-11/4}
 =\epsilon M^{-1/4}(d/M)^{-9/80}. \tag{P5}
$$
No derivative falls on $H-H_0$. Integrating in $\theta$ and summing dyadic
$d$ gives $\mathcal B^2\le C+C\epsilon M^{-1/4}\mathcal B$.
This proves the local bound uniformly. The use of the difference of
two frequencies here is essential to the power $d$ in (P5).
Estimating $\lambda h$ by the absolute tail alone gives only
$O(\epsilon\lambda M^{-5/4})$.

### Summing the spatial cubes

Partition space in disjoint cubes of side $M^{-1}$, and write $T_i$
for the restriction of $T_H$ to cube $i$, using a smooth majorizing
cutoff in the local bound. For two centers $x_i,x_j$ at distance
$R\gg M^{-1}$ we prove
$$
 \|T_i T_j^*\|_{2\to2}\lesssim (MR)^{-5}. \tag{P6}
$$
In the phase difference temporarily replace $H(x),H(y)$ by independent
parameters $z/M,w/M$. Write $X=M(x-x_i)$, $Y=M(y-x_j)$ and
$$
 \Delta=U(x,\xi)-U(y,\xi)+M^{-1}(z C(x,\xi)-w C(y,\xi)).
$$
On a fixed enlargement of these eight bounded variables,
$|\partial_\xi\Delta|\gtrsim R$ and
$|\partial_\xi^l\Delta|\lesssim_l R M^{1-l}$ for $l\ge1$.
The upper bounds persist after any fixed number of derivatives in
$(X,Y,z,w)$. For the undifferentiated $U$ difference integrate along
the segment from $y$ to $x$, and for the other terms use (P2).
The lower bound follows from the near-identity mixed derivative for
$U$ and $R\gg M^{-1}$.

Integrate by parts five times in $\xi$ with
$\partial_\xi\Delta\cdot\partial_\xi/(i|\partial_\xi\Delta|^2)$.
After extracting $(MR)^{-5}$ the coefficients multiplying the same
paired exponential have bounded derivatives through order ten in the
eight variables, by (P2)–(P3). Multiply by smooth cutoffs in those variables
equal to one on the cubes and on $z=MH(x), w=MH(y)$. Expand the coefficients
in a Fourier series on a larger box. The sum of the $L^\infty_\xi$ norms
of the Fourier coefficients is bounded by
$C\sum_{\nu\in\mathbb Z^8}(1+|\nu|)^{-10}$.
Upon substitution the Fourier factors are separate bounded multipliers
in $x$ and $y$. Each term is a product of the two local operators with
amplitude one on the annulus and an intervening bounded frequency
multiplier. For amplitude one use a slightly larger smooth annular cutoff,
equal to one on the required input region. The local estimate proves (P6).
This procedure differentiates neither $H$ in the far interactions nor
any outside multiplier in $x$.

Nearby pairs use the local bound on both sides. The discrete Schur test
sums $(1+M|x_i-x_j|)^{-5}$ in either index. Apply it first on finite
unions of cubes to $TT^*$ and then exhaust space. This proves the claimed
global fixed-time estimate. If the amplitude is a finite sum
$\sum_\nu b_\nu(t,x)a_\nu(t,x,\xi)$, with (P3) constants bounded by
$A_\nu(t)$, the same argument costs $C\sum_\nu\|b_\nu(t)\|_\infty A_\nu(t)$.

## Amplitudes of the graph wave error

Here $H=h(t)$ and $C=|\xi|V(a)$. The spatial derivatives at scale $M$
and the frequency derivatives at scale $1/M$ in (P3) are controlled by
[the derivative estimates](O1-01-derivatives.md). Write
$A(t)=\min(\sqrt M B(t),\epsilon M^{3/4})$,
$K_0=\epsilon A(t_*)+MX$, $E(t)=A(t)+K_0$.
After division by $|\xi|$, the smooth factors $dU,C,dC,\partial^2 C$
and $\mathbf D_a^2 U$ have seminorms bounded respectively by
$C, C\epsilon, C E(t), C M E(t), C K_0$ on the annulus.
Here $d$ and $\partial^2$ are spacetime coordinate derivatives, and
we use the letter $C$ also for an absolute constant in estimates.
The rough factors $h,dh,Q^{-1},\mathbf g^{-1}$ multiply outside.
In particular $d\Phi=dU+C\,dh+h\,dC$ gives the first bound of (P1).

For the plus exponential the scalar operator gives exactly
$$
 \lambda^{-1}\square_{\mathbf g} e^{i\Phi}=
 e^{i\Phi}\lambda^{-1}\big(-p_{\mathbf g}(d\Phi)+i\square_{\mathbf g}\Phi\big).
$$
The other sign reverses the imaginary contribution after the frequency
reflection. Use the **signed** defect identity before taking norms.
By the finite product rule above the operator costs at time $t$ are at most
$$
\begin{aligned}
 C\lambda\big(\|dh\|_\infty^2+\|h\|_\infty E+
              \|h\|_\infty^2 E^2\big)
 &\quad\text{for the principal defect},\\
 C\big(K_0+\|dh\|_\infty E+\|h\|_\infty M E\big)
 &\quad\text{for the transport term}.
\end{aligned}
$$
Indeed $\square_{\mathbf g}$ has no contracted Christoffel term in these
coordinates. The coefficient of $\partial^2 h$ cancels before the split.
The amplitude $\chi$ only depends on the input frequency, so no amplitude
derivative occurs in the wave equation. With a spacetime amplitude $b$ the
additional terms would be
$e^{i\Phi}(\square_{\mathbf g} b+2i\,\mathbf g^{-1}(db,d\Phi))$.
Use $\|E\|_{L^2_I}\lesssim\sqrt{MX}$,
$\|dh\|_{L^2_I L^\infty}+M\|h\|_{L^2_I L^\infty}\lesssim\sqrt{X/M}$,
$M\|h\|_\infty\lesssim\epsilon$ and
$\ell K_0\lesssim\epsilon D+D^2$ to obtain (P1).
All identities can first be used on smooth input data and then passed to
$L^2$ by the bounds. No output support, dispersive estimate, or estimate
on a sum of retarded errors has been used.
