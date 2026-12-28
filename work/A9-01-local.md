# A9-01 · A localized estimate with leading constant one

21 December 2026 · [Cones](A9-01-cones.md) · [Path](A9-01-path.md) · [Result](A9-01.md) · [Sharpness](A9-01-sharpness.md)

Use the exact smooth background $\phi=p\cdot(t,x)+f$ of
[A7](A7-01.md), $|p|\le A_1$, $Q_p\ge q_1/2$, with
$E=\|df(0)\|_{H^{7/4}}$ small enough uniformly over this family.
For an original covector field $H$ on a spatial set $U$ put
$$
 M_p=C_p^{-1}C_p^{-T},\qquad
 \|H\|_{p,U}^2=\int_U H^T M_p H\,dx=\int_U |C_p^{-T}H|^2\,dx ,
$$
where $C_p$ is the slice-preserving normalization of
[A5 (C1)](A5-01-coordinates.md). This positive norm is uniformly
equivalent to the ordinary component norm. The slope change is
measured in the *constant* affine chart, always with $dx$.

Let $v$ be any real smooth solution of
$\mathcal L_x^\phi v=\partial_\alpha
(Q^{-1/2}\mathbf g_x^{\alpha\beta}\partial_\beta v)=0$
on the compact cone $0\le s=\epsilon t\le s_1<R$, $s_1\le1$,
$U_s=B(x_*,R-s)$, $\epsilon=\pm1$. No condition at infinity
is imposed on $v$. We claim
$$
 \boxed{\displaystyle
 \sup_{0\le s\le s_1}\|dv(\epsilon s)\|_{p,U_s}
 \le \big(1+C(|p|+E)E\big)\|dv(0)\|_{p,U_0}.} \tag{L1}
$$
Here $C$ depends only on the plane bounds and fixed profiles,
including when $R-s_1$ tends to zero. We prove this first for
forward time. Reflection sends $p_0$ to $-p_0$, preserves $Q_p$,
and conjugates $C_p$ and $M_p$ by $\operatorname{diag}(-1,I_3)$.
The reflected derivative has the corresponding time sign, so the
same estimate follows for backward time.

## Subtract one constant on the entire cone

Set $A(s)=\|dv(s)\|_{p,U_s}$, $M=\sup_{[0,s_1]}A(s)$,
$\rho=R-s$, and
$$
 c(s)=\fint_{B(0,1)}v(s,x_*+\rho X)\,dX .
$$
At each time, [the ball inequality (B4)](A9-01-balls.md) gives
$\|v(s)-c(s)\|_{6,U_s}\lesssim A(s)$. The derivative of the
average is the average of $\partial_t v-X\cdot\partial_x v$
at the displayed points. By Cauchy–Schwarz and scaling,
$$
 |c'(s)|\lesssim \rho^{-3/2} A(s),\qquad
 |U_s|^{1/6}|c(s)-c(0)|
 \lesssim \rho^{1/2}\big(\rho^{-1/2}-R^{-1/2}\big) M .
$$
Thus
$$
 \sup_{0\le s\le s_1}\|v(s)-c(0)\|_{6,U_s}\lesssim M . \tag{L2}
$$
The changing mean was used only for this estimate. The field
$v-c(0)$ satisfies the same equation, with no derivative of a
time-dependent correction.

## Time faces and the bulk term

Use $y=(\tau,z)=C_p(t,x)$, $q=d_y(f\circ C_p^{-1})$,
$d_p=\det D_p$, $a=(Q^{-1/2})\circ C_p^{-1}$,
$\gamma_p=Q_p^{-1/2}$, $\varrho=\gamma_p/a$ and
$w=a\big((v-c(0))\circ C_p^{-1}\big)$. On the image of the cone
[the pointwise conjugation (G4)](A8-01-geometry.md) gives
$\square_{\mathbf g_y}w=-\mathcal V w$ with signed contraction
$\mathcal V=\Theta_y:\Theta_y$. For $\tau=n_p s$ let
$\Omega_\tau=D_p(U_s+\beta_p s)$, so $dz=d_p\,dx$.
With $\delta=(|p|+E)E$, [A8 (G5)](A8-01-geometry.md) and (L2)
give
$$
 \begin{aligned}
 \|w\|_{6,\Omega_\tau}&\lesssim M,\\
 \|d_y w-\gamma_p C_p^{-T}(dv\circ C_p^{-1})\|_{2,\Omega_\tau}
 &\le C\delta A(s)+\|d_ya\|_{3}\|(v-c(0))\circ C_p^{-1}\|_{6,\Omega_\tau}
 \lesssim\delta M .
 \end{aligned} \tag{L3}
$$
No global homogeneous representative of the affine variation is
required.

Take the same full-frame multiplier $Y_0$ as in [A8 (W6)](A8-01-current.md).
Its first derivatives are continuous on this smooth background by
the frame limit used in [A7 (C5)](A7-01-current.md). In normalized
components we have
$$
 |\mathbf g_y-m|+|T-\partial_\tau|+|\varrho-1|
   +|Y_0-\partial_\tau|\lesssim\delta,\qquad
 \|\mathbf D Y_0\|_\infty\lesssim B^2,\qquad
 B^2=\sum_{j\ge0}2^j\|P_j^z q\|_\infty^2 . \tag{L4}
$$
Here $m$ denotes the flat metric. For the first three terms use
$\mathbf g_y=m+\ell\otimes q+q\otimes\ell+q\otimes q$ with
$\ell=C_p^{-T}p$. For the fourth use the slice calculation before
[A7 (V2)](A7-01-variation.md). In each frame increment the
partial column is bounded and is multiplied by a matrix of size
$C(|p|+E)|P_j^z q|$. Sum these increments, including the unit
block, using Bernstein and Cauchy–Schwarz with $2^{-j/4}$ and
the $H^{7/4}$ bound. All spatial frequency operations are on the
original full background in its normalized chart. The boundary
of $\Omega_\tau$ is never projected.

For $S=S[d_y w]$ put
$\mathcal H(s)=\int_{\Omega_\tau}S(T,Y_0)\,d\mu_g$.
The volume factor relative to $dz$ is $\varrho/n_y$ with $n_y$
the normalized lapse, $1+O(\delta)$ by the metric estimate.
The quadratic form including this factor equals
$\tfrac12|d_yw|^2+O(\delta)|d_yw|^2$. Consequently
$$
 \left|\mathcal H(s)-\tfrac12 d_p\gamma_p^2 A(s)^2\right|
 \lesssim\delta M^2 . \tag{L5}
$$
Use (L3) for the replacement, including the time slot.
The comparison constant $d_p\gamma_p^2/2$ is the same on every
time face and is bounded above and below uniformly.

Apply [the localized identity (C3)](A9-01-cones.md) in original
coordinates to $w\circ C_p$ with the pulled-back vector field
$C_p^{-1}(Y_0\circ C_p)$. Its side term is nonnegative by (C4).
The time faces are precisely $\mathcal H(s),\mathcal H(0)$ because
both charts have the same slices and future unit normal. Change
only the bulk integral to $y$, with $dV_{\mathbf g}=\varrho\,d\tau\,dz$.
For $0\le s\le s_1$ this gives
$$
 \begin{aligned}
 \mathcal H(s)-\mathcal H(0)
 &\le\int_0^{n_ps}\int_{\Omega_\tau}\varrho
   \left(\mathcal Vw\,Y_0 w
       -\tfrac12 S^{\mu\nu}{}^{(Y_0)}\pi_{\mu\nu}\right)dz\,d\tau\\
 &\lesssim M^2\int_0^{n_ps}\big(B^2+\|\Theta_y\|_{L^6_z}^2\big)\,d\tau
 \lesssim E^2 s^{1/2} M^2 . \tag{L6}
 \end{aligned}
$$
Indeed $|\mathcal V|\lesssim|\Theta_y|^2$ in positive components.
Use $6,6,6,2$ in space with (L3) and then [A8 (4)](A8-01.md).
The weaker A7 (2) already suffices for (L1). No cone boundary
norm of the height enters this estimate.

By (L5)–(L6) we have $M^2\le A(0)^2+C_0\delta M^2$.
Choose the common threshold so $C_0\delta\le1/2$ throughout the
plane family. Taking the square root with
$(1-C_0\delta)^{-1/2}\le1+2C_0\delta$ proves (L1), including
zero initial energy. The face errors in (L5) have no time power.
We do not infer a factor $s^{1/2}$ in (L1).

For a fixed plane and the data path of [D1–D6](A9-01-path.md),
apply (L1) to $v^\theta$ and integrate in $\theta$ with the same
$M_p$ at every parameter. Each initial derivative is the full
data difference and the background initial perturbation size is
at most $e$. This gives
$$
 \|d\delta\phi(t)\|_{p,B_{R-|t|}}
 \le(1+C(|p|+e)e)\|d\delta\phi(0)\|_{p,B_R}. \tag{L7}
$$
Taking $R\to\infty$ also gives the corresponding global estimate.
[A separate argument](A9-01-planes.md) treats different reference
planes without assuming a common $M_p$ along the path.
