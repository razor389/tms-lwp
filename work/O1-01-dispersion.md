# O1-01 · Dispersion for the corrected integral

21 December 2026 · [Optics](O1-01.md) · [Derivatives](O1-01-derivatives.md) · [Operator](O1-01-operator.md) · [Initialization](O1-01-initialization.md)

Use the same interval and cutoffs as in the operator calculation.
For $\psi_f=\lambda^{-1}(T_+ f_++T_- f_-)$ and $f=(f_+,f_-)$ we prove
$$
 \boxed{\displaystyle
 \|(\lambda\psi_f,\partial_{t,x}\psi_f)\|_{L^2_I L^\infty_x}
 \lesssim \lambda\sqrt{\log(2+\lambda\ell)}\,\|f\|_{L^2_\xi}.} \tag{S1}
$$
The logarithm is kept. For each fixed $2<p<\infty$,
$1/p+1/q=1/2$ we also have
$$
 \|(\lambda\psi_f,\partial_{t,x}\psi_f)\|_{L^p_I L^q_x}
 \lesssim_p\lambda^{2/p}\|f\|_{L^2_\xi}. \tag{S2}
$$
These estimates concern the explicit integrals. We use a sublevel bound
for the corrected difference itself, without treating $\lambda h$ as small.

## A sublevel estimate with two spacetime points

Fix $t>s$ in $I$, set $\tau=t-s$, $R=|x-y|$ and
$\Delta v(\omega)=v(t,x,\omega)-v(s,y,\omega)$.
For $\lambda\tau\ge1$, $b_0\ge\lambda^{-1}$ the claim is
$$
 \big|\{\omega\in\mathbb S^2:|\Delta v(\omega)|\le b_0\}\big|
 \lesssim \min(1,b_0/\tau). \tag{S3}
$$
Surface measure is the ordinary unit sphere measure. It suffices to
consider $b_0/\tau$ smaller than a fixed small constant.

Write $Y(\omega)$ for the spatial point at time $s$ on the coarse ray
through $(t,x)$ at label $\omega$. With
$\eta=\epsilon^2+\epsilon D+D^2$, (D3) gives
$$
 Y=x-\tau\omega+O_{C^1_\omega}(\eta\tau).
$$
Indeed the spatial velocity is $\omega+O_{C^1_\omega}(\eta)$ at fixed
spacetime point, and the integral of its spatial Lipschitz norm is
$O(\eta)$. Differentiate the backward characteristic with terminal point
$x$ fixed, and integrate the linear variational equation by Gronwall.
For $U(t,x,\xi)=|\xi|u(t,x,\xi/|\xi|)$ define
$Z=\partial_\xi(U(t,x,\xi)-U(s,y,\xi))|_{\xi=\omega}$.
The transport of $\partial_\xi U$ and (D3) give
$$
 Z=\partial_\xi U(s,Y,\omega)-\partial_\xi U(s,y,\omega)
   =(I_3+O(\eta))(Y-y),\qquad
 \Delta u=\omega\cdot Z,\qquad \partial_\theta\Delta u=\omega'\cdot Z .
 \tag{S4}
$$
The last equality holds on every unit-speed meridian. It follows by
differentiating the phase in the direction $\omega'$, without differentiating
the matrix error in (S4).

By (3) of the main calculation and (D2)–(D4),
$|c|+|\partial_\omega c|\lesssim\epsilon$ and
$|dc|+|d\partial_\omega c|\lesssim M$. Hence
$$
 \|\Delta(h c)\|_{C^1_\omega}
 \lesssim\epsilon\min\big(M^{-5/4},M^{-1/4}(\tau+R)\big). \tag{S5}
$$
For $R\le2\tau$ the geometric mean is at most
$C\epsilon M^{-3/4}\sqrt\tau\lesssim\epsilon\sqrt{\tau/\lambda}$.
This size is measured against angular displacement on the cone.
No second angular derivative of $v$ is needed here.

Fix a small cone width $c_1>0$ before taking $\epsilon,\delta,b_0/\tau$
small. If $R\le(1-c_1)\tau$, the sublevel is empty by (S4)–(S5) and
the flat gap $R-\tau$. If $R\ge(1+c_1)\tau$, use polar angle about
$(x-y)/R$. In value and first angular derivative the phase is
$R\cos\theta-\tau$ up to $C(\eta+\epsilon)R$. On the sublevel
$\sin\theta\gtrsim\sqrt{c_1}$ and
$\partial_\theta\Delta v\le-c R\sin\theta$. Thus the measure is
$O(b_0/R)$ by the meridian argument below.

In the remaining range take $\omega_0$ minimizing $|Y(\omega)-y|$.
There is a comparison direction $(x-y)/R$, so the minimum is at most
$(c_1+C\eta)\tau$. At the minimum, $Y_0-y$ is orthogonal to the image
of the tangent plane by $\partial_\omega Y=-\tau I_{\rm tan}+O(\eta\tau)$.
Consequently for $\beta=(Y_0-y)\cdot\omega_0$,
$Y_0-y=\beta\omega_0+O(\eta|\beta|)$ and
$|\beta|\le(c_1+C\eta)\tau$. On each meridian from $\omega_0$ at polar
angle $\theta$, integrating the derivative estimate for $Y$ gives
$$
 Z=(\tau+\beta)\omega_0-\tau\omega+O\big(\eta(|\beta|+\tau\theta)\big).
$$
Equations (S4)–(S5) then yield, with
$E_*=\eta(|\beta|+\tau\theta)+\epsilon\sqrt{\tau/\lambda}$,
$$
 \Delta v=\beta\cos\theta-\tau(1-\cos\theta)+O(E_*),\qquad
 \partial_\theta\Delta v=-(\tau+\beta)\sin\theta+O(E_*).
$$
The sublevel requires $\theta<1$ by the first formula, with the chosen
small constants. The inner cap $\theta\le\sqrt{b_0/\tau}$ costs
$O(b_0/\tau)$ in area. On the rest of the sublevel
$\sqrt{\tau/\lambda}\le\tau\theta$. The value formula and
$\cos\theta\ge\cos 1$ first give
$|\beta|\lesssim b_0+\tau\theta^2+(\eta+\epsilon)\tau\theta
\lesssim\tau\theta$. The derivative formula now gives
$\partial_\theta\Delta v\le-c\tau\theta$ there.

In the coordinate $z=1-\cos\theta$ the derivative is therefore
$\le-c\tau$ at every point of this sublevel along the remaining meridian.
Each value in the interval $[-b_0,b_0]$ can be taken at most once there.
Two strictly downward crossings would require an intervening crossing
with nonnegative derivative. The one-dimensional change of variables
thus gives length at most $2b_0/(c\tau)$ in $z$. Integrate in azimuth,
and add the inner cap. The exterior case uses the same argument with $R$
in place of $\tau$ and no excluded cap. This proves (S3).

## Operator bounds

For one sign let $T$ be $T_\pm$ or a component of
$\lambda^{-1}\partial_{t,x}T_\pm$. The kernel of $T(t)T(s)^*$ is a
radial oscillatory integral with phase $\pm\rho\Delta v(\omega)$ after
direction relabeling. Its amplitudes, including the normalized derivatives,
are uniformly bounded with all scaled radial derivatives since
$v$ is independent of $\rho$. Integrate by parts in $\rho$ three times,
using the trivial bound where the phase difference is small. Then
$$
 |K(t,x,s,y)|\lesssim
 \lambda^3\int_{\mathbb S^2}(1+\lambda|\Delta v|)^{-3}d\omega
 \lesssim\frac{\lambda^3}{1+\lambda|t-s|}.
 \tag{S6}
$$
For $\lambda|t-s|\ge1$ sum the dyadic sublevels of (S3).
For shorter differences just use the sphere area. Reverse the times by
adjoint symmetry. This is a same-sign calculation. In the flat model
the opposite signs at $t+s=2t_*$ have no such time decay.
Estimate the two input signs separately and use the triangle inequality.

Young's inequality on the time interval bounds $TT^*$ from
$L^2_I L^1_x$ to $L^2_I L^\infty_x$ by
$C\lambda^2\log(1+\lambda\ell)$. Pair against test functions and use the
norming predual $L^2_I L^1_x$ to get (S1), with the harmless enlargement
of the logarithm. This includes $\lambda\ell<1$.
For (S2) interpolate (S6) with the uniform fixed-time $L^2\to L^2$
bound on $T(t)T(s)^*$ from (P1). The $L^{q'}_x\to L^q_x$ bound is
$C\lambda^{4/p}|t-s|^{-2/p}$. The one-dimensional fractional integral
of order $1-2/p$ maps $L^{p'}$ to $L^p$. For example extend the input
$g$ by zero and split at radius $r$ about $t$. The near contribution
is at most $C_p r^{1-2/p}\mathcal M g(t)$ by a dyadic sum, with
$\mathcal M$ the centered time maximal function. The far contribution
is at most $C_p r^{-1/p}\|g\|_{p'}$ by Hölder. Choose
$r=(\|g\|_{p'}/\mathcal M g(t))^{p'}$ and use the strong $L^{p'}$
maximal inequality for $p'>1$. Taking the square root of the resulting
$TT^*$ bound proves (S2). All input supports are as in (P1), with no
Fourier confinement assumed for the output.
