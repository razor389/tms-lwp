# A1-01 · Sharpness tests for the affine comparison

21 December 2026 · [Upper bounds](A1-01.md) · [Angular estimate](A1-01-geometry.md)

## Exact plane, both signs and a cap

On the exact graph $F=0$ in the normalized coordinates,
$v=x\cdot\omega-(t-t_*)$. For $t>s$, $\tau=t-s$,
$x-y=\tau\omega_0$, the area in (G1) is exactly $2\pi\nu/\tau$
when $0<\nu\le2\tau$, by $z=1-\omega\cdot\omega_0$.
The scalar row of (G8) has kernel
$$
 \frac{\lambda^2}{4\pi^2 i\epsilon\tau}
   \int_0^\infty r\chi(r)^2(1-e^{-2i\epsilon\lambda\tau r})\,dr .
$$
The magnitude is asymptotic to $c_\chi\lambda^2/\tau$ with
$c_\chi>0$ as $\lambda\tau\to\infty$. An opposite-sign
composition $T_+(t)T_-(s)^*$ at $x=y$, $t+s=2t_*$ has kernel
$(2\pi)^{-3}\lambda^3\int_{\mathbb R^3}\chi(\zeta)^2\,d\zeta$.
The proposed time decay fails for that composition. In both tests
the endpoints of an interval of length $\delta\lambda^{-\alpha}$
with midpoint anchor suffice, since $X_{\sigma,I}=0$.

For the spacetime lower bounds let $I'=[t_0,t_0+d]$, $d>0$,
$L_0=\lambda d$. Use just the plus sign. On a fixed subannulus of
the plateau $a_0<|\xi|/\lambda<A_0$ restrict to a cap about
$\omega_0$ of aperture
$\vartheta=c\min(1,L_0^{-1/2})$ with $c>0$ small. Take its
characteristic function divided by the square root of its volume,
times $e^{i(t_0-t_*)|\xi|}$. At
$$
 x=(t-t_0)\omega_0+y,\qquad
 |y_\parallel|\le c'/\lambda,\qquad
 |y_\perp|\le c'/(\lambda\vartheta)
$$
the phase after this modulation is bounded in absolute value by
$C_{A_0}(\lambda d\,\vartheta^2+c')$. Choose $c,c'$ small.
The scalar output has size at least $c''\lambda^{3/2}\vartheta$
there, and the normalized time row has the same lower bound up
to a constant by the positive radial weight after a unit rotation.
Spatial volume at each time is comparable to
$\lambda^{-3}\vartheta^{-2}$. Consequently the respective lower bounds are
$$
 \lambda\min(L_0^{1/2},1)
 \quad\text{in }L^2_{I'}L^\infty_x,\qquad
 \lambda^{2/3}\min(L_0^{1/3},1)
 \quad\text{in }L^3_{I'}L^6_x
 \tag{T1}
$$
up to fixed factors. This already attains the short-time bounds
and the full $L^3 L^6$ bound.

## The logarithm on a single annulus

For $L_0$ large we prove the additional factor
$\sqrt{\log L_0}$ in the first lower bound. Work first at unit
frequency on $[0,L_0]$ and take a nonzero real smooth radial
$\beta$ supported inside the plateau, $|\beta|\le1$. Put
$$
 \mathcal W f(t,x)=(2\pi)^{-3/2}
  \int e^{i(x\cdot\zeta-t|\zeta|)}\beta(|\zeta|)f(\zeta)\,d\zeta .
$$
For a measurable bounded path $X(t)$, integrate this output along
the path. The squared norm of the resulting linear functional on
$L^2_\zeta$ is the double integral over $[0,L_0]^2$ of the real
part of the kernel of $\mathcal W(t)\mathcal W(s)^*$ at
$(X(t),X(s))$. Indeed the compact input support permits Fubini
and the imaginary part is antisymmetric. Since the output is
continuous in space, this norm squared is at most
$L_0\|\mathcal W\|_{2\to L^2_t L^\infty_x}^2$.

Use a finite average over independent signs $\epsilon_j=\pm1$
of equal weight. Let $S_m=\sum_{j=1}^m\epsilon_j$, $S_0=0$ in
this test, and set
$$
 X(t)=(t,\eta S_{\lfloor t\rfloor},0),\qquad 0<\eta<1/4 .
$$
No speed condition is needed for sampling a spatial supremum.
For $t-s=\tau\ge2$, write $R=|X(t)-X(s)|$ and $a=R-\tau$.
The spherical integral of $e^{ir(X(t)-X(s))\cdot\omega}$ is
$4\pi\sin(rR)/(rR)$. Thus the real kernel is
$$
 \frac{H(a)+H(R+\tau)}{4\pi^2 R},\qquad
 H(z)=\int_0^\infty r\beta(r)^2\sin(rz)\,dr . \tag{T2}
$$
For every $z\ge0$, $H(z)\ge c_\beta z-C_\beta z^2$
by Taylor's inequality with bounded second derivative and
$H'(0)>0$. Also $|H(R+\tau)|\le C_\beta/\tau$ by integration
by parts.

Let $n=\lfloor t\rfloor-\lfloor s\rfloor$ and
$U=S_{\lfloor t\rfloor}-S_{\lfloor s\rfloor}$. Then
$\tau/2\le n\le2\tau$, $|U|\le n$, $\tau\le R\le2\tau$,
and
$$
 a=\frac{\eta^2 U^2}{R+\tau},\qquad
 \mathbb E U^2=n,\quad \mathbb E U^4=n+6\binom n2=3n^2-2n .
$$
Only monomials with even powers of every sign survive the average.
Hence $\mathbb E(a/R)\gtrsim\eta^2/\tau$ and
$\mathbb E(a^2/R)\lesssim\eta^4/\tau$ by the deterministic bounds
on the denominators. The expectation in (T2) is at least
$$
 (c\eta^2-C\eta^4)/\tau-C/\tau^2 .
$$
Fix $\eta$ small enough to leave a positive coefficient. The
absolute kernel is bounded for $|t-s|<2$. Integrating the expectation
over both triangles now gives at least $c' L_0\log L_0-C' L_0$,
using $\int_2^{L_0}(L_0-\tau)\tau^{-1}d\tau$ for the main term.
Some choice of the finitely many signs attains this average or more.
The functional bound proves
$\|\mathcal W\|_{2\to L^2_t L^\infty_x}\gtrsim\sqrt{\log L_0}$
for $L_0$ sufficiently large. For the normalized time derivative
the same calculation replaces $\beta(r)^2$ by $r^2\beta(r)^2$.
The maximizing input can depend on the row.

Take a unit input attaining the path functional norm by the
Hilbert space pairing. In the original frequency integral set
$$
 f_+(\xi)=\lambda^{-3/2}e^{i(t_0-t_*)|\xi|}
                \beta(|\xi|/\lambda) f(\xi/\lambda),\qquad f_-=0.
$$
Its norm is at most one. Since $\chi=1$ on its support, the scalar
output is $\lambda^{3/2}\mathcal W f(\lambda(t-t_0),\lambda x)$.
The mixed norm gains $\lambda$. Together with (T1), including the
bounded range of $L_0$, this proves necessity of the orders in
[A1-01 (2)](A1-01.md) even for the time row separately.

All these inputs are realized by [the projected inverse](A0-01.md)
on the plane. At any $s_1\in I$ take the traces of the corresponding
wave. On the band the two columns of $\mathcal A_{s_1}$ form the
invertible matrix with columns
$e^{-i\epsilon(s_1-t_*)|\xi|}(1,\epsilon|\xi|/\lambda)^T$.
The adjoint applied to band data vanishes outside the band, so
the right inverse there recovers the prescribed input exactly.
The data size $D_0$ is comparable to the input norm. For real
data choose the real or imaginary part of the physical wave with
the larger output norm, before multiplying its time trace by $i$.
For $(Jf)_\epsilon(\xi)=\overline{f_{-\epsilon}(-\xi)}$ the inputs
are $(f+Jf)/2$ and $(f-Jf)/(2i)$ respectively. They stay in the
band and the sum of the two output norms bounds the complex one.

## A parallel local graph calculation

In the [parallel test of (D10)](A0-01-phase.md) take
$z=x\cdot\omega_0-t$, $F=f(z)$, $a=a(z)$, $V_0=m^{-1}dz$,
$\alpha_0=\ell(V_0)$ and $d_a=1+\alpha_0 a'$. Along a pair
$x-y=\tau\omega_0$ the value of $z$ is fixed. At label $\omega_0$
we have $u=z+t_*$, $V=V_0/d_a$, $w=\omega_0$, $B=I_3$ and
$c=\alpha_0/d_a$. Thus $\Delta v=0$. For a unit tangent direction
$e'\perp\omega_0$, write $E'=(0,e')$. The homogeneous derivative
$\partial_{\eta,e'} d\mathscr U=(0,e')$ as a covector by (D5)–(D7).
Raising with $\mathbf g_a$ gives
$E'-(a'/d_a)\ell(E')V_0$, hence
$$
 \partial_{\eta,e'} w=d_a e',\qquad
 \partial_{\eta,e'}\mathscr C=\ell(E')/d_a .
$$
The first angular difference vanishes by transport of
$\partial_\eta\mathscr U$ and constancy of $z$.

One can also check the quadratic variation explicitly here.
Differentiating the transport equation for $\partial_\eta\mathscr U$
once along $e'$ gives
$\partial_{\eta,e'}^2\mathscr U=-(t-t_*)d_a$
at $\omega_0$, since $B=I_3$ and $z$ is constant on the ray.
Pair its spacetime differential with $\mathbf g_a^{-1}(\ell+da)$.
The term from differentiating $t-t_*$ agrees at the two endpoints,
so $\Delta\partial_{\eta,e'}^2\mathscr C=-\tau\alpha_0^2 a''/d_a$.
The degree-one radial contribution to the spherical Hessian cancels
because $\Delta v=0$. Thus
$$
 \nabla_{\mathbb S^2}^2\Delta v(\omega_0)
 =-\tau\big(d_a+h\alpha_0^2 a''/d_a\big)g_{\mathbb S^2}.
$$
For small $|a'|+|ha''|$ the area near this direction has the same
order as in the plane test. These profiles solve the equation
because $dz$ is null even for the full metric. Nonconstant plane
profiles need not have finite transverse Sobolev norms on
$\mathbb R^3$. This is a local check only. The upper bound uses
no second angular derivative of the correction.

## Failure of a value-only argument

The derivative component of (G3) has a real role. Consider an
**enlarged class** of corrections to the flat phase, with no graph
equation. Fix $1/2<\sigma\le2/3$ and small $e,\delta>0$. Let
$I=[0,\tau]$, $\tau=M^{-1}$, $\lambda\simeq M^{1+\sigma}$,
$\rho=eM^{-1/4}$, and $z=1-\omega\cdot\omega_0$.
Add the smooth homogeneous phase correction on the sphere
$$
 H_\lambda(t,\omega)=t z\,\varphi(z/\rho^2),
$$
where $0\le\varphi\le1$ is one through one and zero from $1+\kappa$
on, for a fixed $0<\kappa<1/4$. This has
$\|dH_\lambda\|_\infty\lesssim\rho^2$ and
$\|dH_\lambda\|_{L^\infty C^1_\omega}\lesssim_\kappa\rho$.
For a scalar budget function $B_\sigma=M^\sigma\rho^2$ on $I$,
$$
 \tau,\quad X_{\sigma,I}=M^{2\sigma-1}\rho^4
 \ \le\ \delta\lambda^{-\alpha}
$$
for all sufficiently large $M$. The value estimate
$|dH_\lambda|\lesssim M^{-\sigma}B_\sigma$ holds.
The analogous first angular derivative has size $\simeq\rho$
at some directions with $z<\rho^2$, larger than $\rho^2$.

At $x-y=\tau\omega_0$ between the two endpoints the modified phase
difference is $-\tau z(1-\varphi(z/\rho^2))$. It vanishes on a cap
of area $2\pi\rho^2$, and $\lambda\tau\rho^2\simeq
e^2 M^{\sigma-1/2}\to\infty$. Thus (G1) fails at $\nu=\lambda^{-1}$.
The scalar kernel also violates (A1) for these symbols.
The cap contributes a positive $c_\chi\lambda^3\rho^2$.
The transition contributes at most $\kappa$ times that size in
absolute value by its area. On the rest of the sphere two radial
integrations give at most
$C_\chi\lambda^3\int_{(1+\kappa)\rho^2}^2(1+\lambda\tau z)^{-2}dz
=o(\lambda^3\rho^2)$.
This example preserves the value estimate and the crude angular
bound, while violating the integrated angular control used in
(G3). It is not a correction $hc$ from (D2), (D7).
