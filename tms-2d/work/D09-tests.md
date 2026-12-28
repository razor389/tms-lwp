# D09e · Sharpness of the recovery error on tilted graphs

22 December 2026 · [Recovery](D09-recovery.md) · [Refined estimate](D09-tilt.md) · [Smooth construction](D02-01.md)

## 1. The lower bound

The factor $\varepsilon r^{1/3}$ in D09b (1) is necessary
over plane families containing a fixed spatial tilt
$p=(0,p_1,0)$, $p_1\ne0$. Fix such a plane. We construct
smooth exact graphs satisfying D06a (1) and nonzero finite
energy one-forms with $\mathcal LG=0$ for which
$$
 \|\mathcal R_G(t)\|_2\gtrsim_{p,\psi}
           \varepsilon r^{1/3} E_G,\qquad 0\le t\le s_* r,
 \tag{1}
$$
with fixed $s_*>0$ and arbitrarily small dyadic $r$.
On these examples $r\mathcal A_r(B^2)\lesssim\varepsilon^2r^{2/3}$.
The constants may depend on the fixed test data.
Use any nonzero real even $\psi$ as in D09a.
The proof also works for any fixed smooth family of profiles
satisfying the support, integral and identity-matrix conditions
in D09. The form will be the differential of a scalar wave.

The construction exploits the difference between a spatial
convolution in graph coordinates and a test on a projected
chord. In the tangent coordinates of the base plane the
wave gradient will be affine up to a quadratic error. In
graph coordinates it has a term linear in the height.

## 2. The background

Let $f$ be real Schwartz with Fourier support in
$3<|\xi|<4$ and $P_1^\psi f(0)\ne0$. Such an $f$ exists
because the Fourier transform of a nonzero compactly supported
$\psi$ cannot vanish on this open annulus. Its Taylor expansion
at any point converges everywhere by compact support. Choose
a nonnegative even smooth Fourier bump on a symmetric pair
of balls where the real transform has the same strict sign.
Fix a small spatial disk $\mathcal D$ about zero on which
$|P_1^\psi f|$ is bounded below.

Use unit variables $(s,z)$. On $[0,L_0]$ with $L_0\ge c_*^{-1}$
fixed, solve the normalized graph equation with data
$$
 F^\alpha(0,z)=\alpha f(z),\qquad
 \partial_s F^\alpha(0,z)=0 .
$$
For all small $\alpha>0$, $q^\alpha=dF^\alpha$ satisfies
$\sup_s\|q^\alpha\|_{H^5}\lesssim\alpha$ with a strict
timelike margin. Indeed the local regularization in D02 §9
through the limit of (16), with the small-ball symmetrizer,
gives $|\mathcal H_3'|\lesssim\mathcal H_3^{3/2}$. For
$\alpha L_0$ small the $H^3$ norm stays $O(\alpha)$ by
continuation. Equation (17) then controls every higher fixed
norm. The solved equation also gives
$\|\partial_s q^\alpha\|_{H^4}\lesssim\alpha$.
This is the high regularity construction only.

Take
$$
 F_r(t,x)=r F^\alpha(t/r,x/r),\qquad
 \alpha=c_1\varepsilon r^{1/3},\qquad I=J=[0,L_0r] .
$$
Write $F=F_r$, $q=dF$. As in D08d §1,
$$
 \sup_I\|q\|_{H^{4/3}}\lesssim \alpha r^{-1/3},\qquad
 \sum_l\|q_l(t)\|_\infty\lesssim\alpha,\qquad
 B(t)^2\lesssim\alpha^2/r . \tag{2}
$$
The sum uses the scale invariant Fourier $L^1$ norm of the
slope. Above $r^{-1}$ the bound
$\|q_l\|_\infty\lesssim\alpha(2^l r)^{-2}$ follows from
three spatial derivatives in $L^2$. Thus (2) follows by
scaling and geometric summation. With $c_1$ small and
$\varepsilon,\delta$ fixed, both $L_0r$ and
$\mathcal I(I)\lesssim L_0\alpha^2$ are $o(r^{1/3})$.
The exact rescaled solutions satisfy the required budgets.

Since $q(0)$ lies above $3/r$,
$S_jq(0)=0$ and $e^{(j)}(0)=I_3$. For $0\le s\le1$,
$$
 \|S_jq(rs)\|_\infty+\|e^{(j)}(rs)-I_3\|_\infty
                       \lesssim \alpha s . \tag{3}
$$
This follows by integrating D08a (9) using (2).
For every time, the product and Gram formulas of D08a §§3–4
give the uniform expansion
$$
 e=I_3-U_0\otimes q+O(\alpha^2),\qquad
 U_0=(0,u_*,0)^T,\qquad u_*=\frac{p_1}{\sqrt{1+p_1^2}} .
 \tag{4}
$$
Indeed $U_{s_l}=U_0+O(\alpha)$, the sum of block sizes is
$O(\alpha)$ and the Gram correction is $O(\alpha^2)$.

## 3. A wave on the projected plane

Let $\pi_0=m^{-1}E^T\bar m$ be projection in base frame
components. Define
$$
 Y(P)=r^{-1}\pi_0 X(P)=r^{-1}\big(P+U_0 F(P)\big).
$$
The time coordinate is $Y^0=s=t/r$. At fixed $s$ the spatial
map from $z=x/r$ to $Y_{\rm sp}$ is identity plus a
perturbation with Lipschitz constant $O(\alpha)$ and uniformly
bounded displacement. It is a diffeomorphism by contraction.
Its Jacobian and inverse are uniformly bounded.
Each component of $X$ is harmonic since the graph is minimal
in these coordinates. Also
$$
 r^2 H_q(dY^a,dY^b)=m^{ab}-N_0^a N_0^b,\qquad N_0=\pi_0\nu_q .
 \tag{5}
$$
Indeed $E_q H_q E_q^T=\bar m^{-1}-\nu_q\nu_q^T$ by tangent
and normal decomposition. Apply $\pi_0$ on both slots.
Here $N_0$ denotes projected normal components, with
$|N_0|\lesssim\alpha$ by $\pi_0\nu_0=0$ and smoothness.

Let $Z_1$ solve $\square_m Z_1=0$ on $[0,L_0]$ with height
zero and smooth compactly supported velocity equal to $z^1$
on a sufficiently large fixed ball. Formula (2) of D09a
at identity, multiplied by $a_*=-1$ and with that velocity
as test, gives a smooth compactly supported wave on each
slice. Its derivation used no spatial cancellation. On the
region reached from centers $x/r\in\mathcal D$, $0\le s\le1$
by any of our kernels, it gives exactly
$$
 Z_1(Y)=Y^0Y^1 .
$$
For example choose the ball to contain all spatial points
within distance $L_0+2$ of $\mathcal D+\{|z|\le C_0\}$.
The bounded perturbation of the argument is less than one
for small $\alpha$.

Set $\Phi_{\rm app}=r Z_1(Y)$ and $G_{\rm app}=d\Phi_{\rm app}$.
By harmonicity and (5),
$$
 \square_{\mathbf g}\Phi_{\rm app}
       =-r^{-1} N_0^aN_0^b\,(\partial_a\partial_b Z_1)(Y).
$$
The support at each time has spatial area $O(r^2)$ by the
change of variables above. Thus
$$
 \sup_I\|G_{\rm app}(t)\|_2\lesssim r,\qquad
 \|\square_{\mathbf g}\Phi_{\rm app}\|_{L^1_I L^2_x}
                              \lesssim r\alpha^2 . \tag{6}
$$
Its frame column satisfies
$w_{\rm app}=e^T G_{\rm app}=dZ_1(Y)+O(\alpha^2)$ in components,
since $(I_3+U_0\otimes q)e=I_3+O(\alpha^2)$ by (4).

## 4. Different responses of the two tests

Fix $P=(rs,rz)$ with $0\le s\le1$ and $z\in\mathcal D$.
In the spatial test at this time the coordinate time component is
$$
 (G_{\rm app})_{\rm t}(rs,rz')
 = (z')^1+u_*\big(F^\alpha(s,z')+
                                  s\partial_s F^\alpha(s,z')\big)
 = (z')^1+\alpha u_* f(z')+O(\alpha s).
$$
The first term integrates to zero by parity and zero mass.
Consequently
$$
 (P_r^\psi G_{\rm app})_{\rm t}(P)=
                  \alpha u_* P_1^\psi f(z)+O(\alpha s).
 \tag{7}
$$

In the chord average we instead have
$$
 \theta=Y(R)-Y(P)+O(\alpha s),\qquad
 dV_{\mathbf g}(R)=r^3\big(1+O(\alpha^2)\big)\,dY(R).
 \tag{8}
$$
For the first equality use (3) to bound $\pi-\pi_0$ by
$C\alpha s$ on a chord of size $O(r)$. The measure identity
is D08b (8) with base slope zero and $q(R)=O(\alpha)$,
or the determinant of $I_3+U_0\otimes q(R)$ in (5).
Use the determinant identity with the base projection
$\pi_0$, independently of $A(P)$.

Change variables to $\xi=Y(R)-Y(P)$ in the average.
The time difference $\xi^0$ is exactly $\tau/r$. Both the
original profile and $K_{I_3}(\xi)$ have their full support
inside $J$ and within the fixed displacement ball after
enlarging $C_0$ at the outset. By (3), (8) and uniform
first derivatives, replacing $K_A(\theta)$ by $K_{I_3}(\xi)$
costs $O(\alpha s)$ in this integral. The leading column
$dZ_1(Y(P)+\xi)$ is affine in $\xi$. Its integral against
$K_{I_3}$ vanishes since the spatial mass and first spatial
moments vanish for each $\xi^0$. The mass correction is
$O(\alpha^2)$ by D08c (4) and (2), with bounded input on
the support. Multiplication by the bounded center coframe
and inverse density gives
$$
 |\varrho^{-1}G_{K_A}[w_{\rm app}]\,(P)|\lesssim\alpha s+\alpha^2 .
 \tag{9}
$$
Choose $s_*>0$ sufficiently small and then $r$ small enough.
Equations (7)–(9) yield a lower bound $c\alpha$ throughout
the indicated disk for $0\le s\le s_*$. Its spatial $L^2$
norm on $r\mathcal D$ is at least $c' r\alpha$.

## 5. Exact homogeneous inputs

Solve $\square_{\mathbf g}\Phi=0$ with the data of
$\Phi_{\rm app}$ at zero and put $G=d\Phi$. Only existence
on a fixed smooth background is used. For completeness,
the gradient system has the prescribed smooth matrices
$\mathsf A^i(q)$ and positive symmetrizer $\mathsf S(q)$
of D02 §9. Insert $J_R$ on both sides of the principal
spatial differentiation as in D02 (16), here with $R$ a
frequency parameter. At each integer order $m$ differentiating
the coefficients costs a finite constant depending on the
given smooth graph. The top term integrates by parts by
symmetry, with $[J_R,\mathsf S]$ costing $O_q(R^{-1})$
in $L^2$ by the kernel moment against a derivative costing
$O(R)$. Gronwall gives uniform $H^m$ bounds on this fixed
slab for the regularized gradients. The residual tends to
zero in $C_I L^2$ by the $H^2$ bound and
$\|(1-J_R)f\|_2\lesssim R^{-1}\|\partial_x f\|_2$.
Energy at order zero and interpolation give convergence
in every fixed spatial order. The last two rows recover the
spatial gradient by integration of the time component.
Harmonic coordinates give the stated scalar equation.

Now D08c (1) applied to the gradient difference, with zero
initial trace and (6), gives the **uniform** estimate
$$
 \sup_I\|G-G_{\rm app}\|_2\lesssim r\alpha^2 .
$$
The same bound holds after the spatial convolution or the
variable-profile reconstruction by absolute kernel majorants
and fixed translations as in D09b (8). It preserves the lower
bound $c' r\alpha$ up to a fixed factor. Also $E_G\simeq r$
by (6) and the initial velocity on a fixed unit-scale ball.
This proves (1) with $dG=0$ and $\mathbf D^\mu G_\mu=0$.

Thus $\|\mathcal R_G\|_{L^4_{J'}L^2_x}\gtrsim
r^{1/4}\alpha E_G$ on this family. Since $\mathcal I(I)
\lesssim\alpha^2$, the exponent $1/2$ of $\mathcal I(I)$
in the tilt term of D09c (5) cannot be increased for fixed
nonzero tilt and fixed small $\varepsilon$. Time reversal gives
the other orientation. The construction tests this recovery
procedure. It gives no lower bound for the regularity of the
nonlinear Cauchy problem.

## 6. A flat source test

On $q=0$, take $G(t,x)=\chi(t/r)W_1(x/r)\,dt$ on $[0,L_0r]$
with $\chi$ smooth, one near zero, supported for nonnegative
arguments in $[0,c/4)$, and $W_1$ smooth compactly supported
with $P_1^\psi W_1\ne0$. The forward profiles at $q=0$
sample only times at least $cr$ later, including the unit bump.
Thus the averaged term is zero near the testing face.
Here $\|\mathcal LG\|_{L^1_JL^2_x}\simeq r$ by direct scaling
and $\|\mathcal R_G\|_{L^4_{J'}L^2_x}\simeq r^{5/4}$.
This realizes the $r^{1/4}$ factor of the source contribution
in D09c (5), with all geometric errors zero.
