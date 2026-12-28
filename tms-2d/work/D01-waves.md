# D01a · Scalar comparison on a short interval

22 December 2026 · Research derivation · [Conventions](../notes/notation.md)

Fix $1/3\le\gamma\le 3/8$. The ambient graph and all the norms below are two-dimensional in space.
The ideas of [the parent optics calculation](../../tex/optics.tex) are used here with a new
estimate for two time derivatives of the slope. We give the argument to specify what needs checking.

## 1. Statement

Suppose $q=dF\in C_I H^\infty$ solves the normalized graph equation on a closed interval $I$
of positive length $d_I$, $\sup_I\|q\|_{H^{1+\gamma}}\le\varepsilon$. For $\lambda=2^j\ge2$ set
$$
 M=2^{\lfloor 2j/3\rfloor},\quad a=S_{\log_2 M}F,\quad h=F-a,\quad
 d_I,\ \mathcal I(I)\le\delta\lambda^{-1/3},\qquad
 W_\lambda(d)=\lambda^{3/4}\min(1,(\lambda d)^{1/4}).
$$
Define $h$ by the high spatial blocks of $F$ using its spatial gradient. The aperture on $I$ is
$\min(1,(\lambda d_I)^{-1/2})$, so $\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim M^{-1}$.
All cutoffs below have fixed rescaled supports. Decrease $\varepsilon,\delta$ as necessary after fixing them.

For any smooth real radial annular cutoff $\chi$, we construct a scalar $\psi_f$ linear in
$f=(f_+,f_-)\in L^2_\xi\oplus L^2_\xi$. Each $\psi_f$ is locally $C^2$ up to both time faces.
Write $\mathcal A_t f=(\lambda\psi_f,i\partial_t\psi_f)(t)$,
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t))$ with four output rows. The assertions are
$$
\begin{aligned}
 \sup_I\|\mathcal B_t\|_{2\to2}&\lesssim_\chi 1,\\
 \sup_I\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
   &\lesssim_\chi\varepsilon+\delta,\qquad D_x=-i\partial_x,\\
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}&\lesssim_\chi\delta\|f\|_2,\\
 \|(\lambda\psi_f,d\psi_f)\|_{L^4_D L^\infty_x}
   &\lesssim_\chi W_\lambda(|D|)\|f\|_2\quad(D\subset I\text{ measurable}),\\
 \mathcal M(\zeta)&=2\chi(\zeta)^2
   \begin{pmatrix}1&0\\0&|\zeta|^2\\ i\zeta&0\end{pmatrix}.
\end{aligned} \tag{1}
$$
The trace estimate includes every spatial output. Only the input is cut off. The same phase works
for all trace times, even when the trace is chosen after inspecting a curl.

## 2. Coarse derivatives and the high frequency product

Use $\widetilde B=B+\varepsilon$, $X_I=\int_I\widetilde B^2\,dt\le 2\mathcal I(I)+2\varepsilon^2d_I$,
and choose an interior anchor $t_*$ with $\widetilde B(t_*)^2\le 2 X_I/d_I$. Put
$$
 A=\min(M^{1/2}\widetilde B,\varepsilon M^{1-\gamma}),\quad
 K=A(t_*)+M X_I,\quad E_1=A+K,\quad P=1+Md_I,\quad D_1=\sqrt{M d_I X_I}.
$$
Cauchy–Schwarz gives
$$
 D_1\lesssim\delta,\quad d_I K+\int_I A\lesssim D_1+D_1^2,\quad
 \|E_1\|_{L^2_I}\lesssim\sqrt{M X_I},\quad
 E_1/M\lesssim\varepsilon M^{-\gamma}+\delta M^{-1/2},\quad MP\lesssim\lambda .
$$
With $\partial$ including time, for $l=2,3$ and any fixed $k\ge0$,
$$
\begin{aligned}
 \|(M^{-1}\partial_x)^k\partial^l a\|_\infty&\lesssim_k M^{l-2}A,\\
 M\|h\|_\infty+\|dh\|_\infty&\lesssim\min(M^{-1/2}B,\varepsilon M^{-\gamma}),\\
 \||\xi|^{2+\gamma}\widehat h\|_2&\lesssim\varepsilon,\qquad
 \|(M+|\xi|)\widehat h\|_1\lesssim\varepsilon M^{-\gamma}.
\end{aligned} \tag{2}
$$
Indeed $\|q_j\|_\infty\lesssim\min(\mu_j^{-1/2}B,\varepsilon\mu_j^{-\gamma})$ by Bernstein.
Sum the tails, inverting a spatial derivative for $h$. For the Fourier integral use
$\int_{|\xi|\gtrsim M}|\xi|^{-2-2\gamma}d\xi\lesssim M^{-2\gamma}$.
The algebra estimate for $H^{1+\gamma}$ follows from Fourier convolution and
$\|\widehat q\|_1\lesssim\varepsilon$. Thus any analytic coefficient $J(q)-J(0)$ has
$H^{1+\gamma}$ norm $O(\varepsilon)$ by summing its power series. It acts on $H^\gamma$
by the algebra bound, its $L^\infty$ bound and interpolation. In particular
$\|\partial q\|_{H^\gamma}\lesssim\varepsilon$ by the solved equation.

To estimate $S_{\log_2 M}(J(q)\partial_i q)$, inputs $\mu\le16M$ on the differentiated factor
sum geometrically to $O(A)$. For $\mu>16M$ only coefficient frequencies $\gtrsim\mu$ contribute.
Bernstein on the output bounds their total by
$$
 C M \sum_{\mu>16M}\varepsilon\mu^{-1-\gamma}
        \min(\mu^{1/2}B,\varepsilon\mu^{1-\gamma})
 \lesssim \varepsilon M^{-\gamma} A .
$$
This includes returns to the unit ball. It proves the second derivative estimate.
The pure time term at third order comes from
$$
 q_{tt}=\partial_i(J^i J^k\partial_k q)
       +dJ^i[q_t]\partial_iq-dJ^i[\partial_iq]q_t.
$$
The divergence costs $O(MA)$ after the cutoff. Placing the larger differentiated input in $L^2$
and the smaller in $L^\infty$ in the products would leave a dyadic factor
$\mu^{1/2-\gamma}$ for $\mu>M$. This does not sum. Instead use
$H^\gamma\subset L^{2/(1-\gamma)}$ on both factors, then the cutoff from
$L^{1/(1-\gamma)}$ to $L^\infty$. The cost is
$$
 C\varepsilon^2 M^{2-2\gamma}\le C M A. \tag{3}
$$
Here $2-2\gamma\le3/2$ and $\widetilde B\ge\varepsilon$. This explains the extra term in
$\widetilde B$. Spatial derivatives after the cutoff give the stated powers of $M$.
These conclusions also hold for a general dyadic cutoff in place of $M$.

## 3. The coarse eikonal

Use the future root of $\mathbf g_{da}^{-1}(du,du)=0$ with $u(t_*,x,\omega)=x\cdot\omega$.
Extend homogeneously to $\mathcal U(t,x,\eta)$ on $\eta\ne0$. Write
$$
 Y=d\mathcal U,\quad V=H_{da}Y,\quad W=V/V^0=(1,w),\quad
 S=\mathbf D_a^2\mathcal U,\quad \mathcal C=(\ell+da)(V),\quad
 Z_i=\partial_{\eta_i}\mathcal U,\quad B_{ij}^*=\partial_{x^j}Z_i .
$$
Here $\mathbf D_a$ belongs to the coarse graph. Its Christoffel symbols are
$U_{da}\partial^2a$ and its curvature is the Gauss product of $a_{da}\partial^2 a$.
Their respective bounds $O(A)$ and $O(A^2)$ hold with arbitrary fixed scaled spatial derivatives.
This uses the full Gauss tensor, including its Ricci traces.

For $\eta$ in a fixed annulus the Hamiltonian is
$\mathcal H=n_a|\zeta|_{g_a^{-1}}-\beta_a\cdot\zeta$.
The equations $\dot x=\partial_\zeta\mathcal H$, $\dot\zeta=-\partial_x\mathcal H$ with
$\zeta(t_*)=\eta$ give $|\zeta-\eta|\lesssim D_1$ since $|\partial_x\mathcal H|\lesssim A|\zeta|$.
While the map from initial positions is invertible, transport $x\cdot\eta$ from the anchor.
Homogeneity gives $\frac{d}{dt}(\zeta\cdot\delta x)=0$ for every variation of initial position.
Consequently $Y_{\rm sp}=\zeta$, $Y_0=-\mathcal H$, $V^0=|\zeta|_{g_a^{-1}}/n_a\simeq1$
and $\dot x=w$. On the sphere $L'_a=V$, $L_a=b_aV$ and $V^0=1/(n_ab_a)$.

The eikonal and the covector commutator give
$$
 S(V,\cdot)=0,\quad
 \partial Y=S+\mathbf\Gamma_a Y,\quad
 \mathbf D_{a,V} S=-S H_{da} S-\mathbf R_a(\cdot,V,\cdot,V).
 \tag{4}
$$
At the anchor $S_{ij}=-\mathcal C\,\partial_{ij}a$ and $S(V,\cdot)=0$ fixes the other slots.
After division by $V^0$, integration along a ray in either direction bounds $|S|$ by
$C K+C\int(A|S|+|S|^2)$ since $\int A^2\le M X_I$.
The bound $2CK$ improves to $3CK/2$ for small $\delta$ by the bounds on $d_I K,\int A$.
The zero case is flat. Thus $|\partial_x w|\lesssim E_1$. The position Jacobian differs
from identity by at most $\exp(C\int E_1)-1<1/2$. On every slice the displacement is
Lipschitz with constant below $1/2$. Contraction gives a global inverse.
At fixed cutoff the Hamilton system has bounded derivatives on the momentum annulus,
so the strict margin continues this construction to both faces.

Let $\mathcal D$ range over $M^{-1}\partial_x,P^{-1}\partial_\eta$. With
$\mathcal T=\partial_t+w\cdot\partial_x$, label differentiation gives
$\mathcal T Z_i=0$ and $\mathcal T B^*=-B^*\partial_xw$ with $B^*(t_*)=I_2$.
For each fixed order $k$,
$$
 |\mathcal D^k S|\lesssim_k K,\qquad
 |\mathcal D^k(B^*-I_2)|\lesssim_k D_1+D_1^2,\qquad
 |\mathcal D^k\partial_x w|\lesssim_k E_1. \tag{5}
$$
Here and below $B^*$ denotes the matrix of derivatives, unrelated to the scalar control norm.
At order zero integrate the transport equation. At order $k>0$ first bound derivatives
of $Y_{\rm sp}$ by $O_k(E_1/M)$ for pure spatial derivatives using (4), and by
$O_k(1/P)$ for terms containing a label derivative using $\partial_\eta Y_{\rm sp}=B^*$
in label-first ordering. Composition gives these bounds on $Y_0,V,W,\mathcal C$.
Commuting through transport produces terms
$M(\mathcal D^\beta w)(M^{-1}\partial_x)\mathcal D^{k-|\beta|}G$ with $1\le|\beta|\le k$.
For $G=S$ the top-order coefficient is bounded by $C_k(E_1+M/P)$,
the lower terms by $C_k((E_1+M/P)K+A^2)$. The initial size is $O_k(A(t_*))$ by the slot formulas.
Since $Md_I/P\le1$, Gronwall gives the first bound. Equation (4) and the root formula
then give the third. Apply the same commutator to $B^*-I_2$ with source bounded by
$C_k(E_1+(E_1+M/P)(D_1+D_1^2))$ and zero initial value. This yields the middle bound.

Euler's identity yields $Y_{\rm sp}=(B^*)^T\eta$.
The unscaled first label derivatives of $Y$ are $(-B^*w,B^*)$, with all scaled
derivatives bounded. In particular $\|w-\omega\|_{C^1_\omega}\lesssim\epsilon_g$ on the sphere,
where $\epsilon_g=\varepsilon+D_1+D_1^2$ here denotes the small geometric error.
The coarse covariant Hessian of $\ell(y)+a$ is $a_{da}^2\partial^2a$, so
$$
 d\mathcal C=S(U_{da},\cdot)+a_{da}^2\partial^2a(V,\cdot),\qquad
 |\mathcal D^k d\mathcal C|\lesssim_k E_1,\qquad
 |\mathcal D^k\partial^2\mathcal C|\lesssim_k ME_1.
$$
Indeed (4) bounds $\partial_t S$ with scaled derivatives by
$O_k(MK+AK+K^2+A^2)\lesssim_k ME_1$. Apply (2) for $\partial^3a$.
Also $|\partial_\eta d\mathcal C|\lesssim M$, by differentiating $(-B^*w,B^*)$
in spacetime and using $\mathcal T B^*=-B^*\partial_xw$, $|\partial_t w|\lesssim E_1$.

## 4. Correcting the phase

On the sphere write $c=\mathcal C|_{\mathbb S^1}$ and $\widetilde u=u+hc$. Then
$$
 \|d(hc)\|_{L^\infty_x C^1_\omega}\lesssim\min(M^{-1/2}B,\varepsilon M^{-\gamma}).
 \tag{6}
$$
The ambient coarse null vector $E_{da}V=E_qV-Z Vh$ pairs with $\nu_q$ as $-a_q Vh$.
Its tangent projection has covector $du+c\,dh$ and squared norm $-a_q^2(Vh)^2$.
Restoring $h\,dc$ and using $\partial^2u=S+c\partial^2a$ gives
$$
\begin{aligned}
 H_q(d\widetilde u,d\widetilde u)&=-a_q^2(Vh)^2+
  2hH_q(du+c\,dh,dc)+h^2H_q(dc,dc),\\
 \square_{\mathbf g}\widetilde u
 &= H_q^{\alpha\beta}(S_{\alpha\beta}+2\partial_\alpha c\,\partial_\beta h)
    +h\square_{\mathbf g}c .
\end{aligned} \tag{7}
$$
The trace of $c\partial^2(a+h)$ vanishes by the equation for $F$.

For each $\epsilon=\pm1$ define $U=\epsilon\mathcal U(t,x,\epsilon\xi)$,
$C_\epsilon=\epsilon\mathcal C(t,x,\epsilon\xi)$ and $\Phi_\epsilon=U+h C_\epsilon$.
In the following fixed-sign calculations write $C_\epsilon=C_{\rm ph}$.
Set
$$
 \psi_f(t,x)=\frac{1}{2\pi\lambda}\sum_{\epsilon=\pm1}
   \int_{\mathbb R^2}e^{i\Phi_\epsilon(t,x,\xi)}\chi(\xi/\lambda)f_\epsilon(\xi)\,d\xi.
$$
Use $[\,\cdot\,]_k$ for supremum of derivatives through order $k$ in $M^{-1}\partial_x,M\partial_\xi$
on any fixed compact annulus in $\xi/\lambda$. Homogeneity and $MP/\lambda\lesssim1$ give
$$
\begin{aligned}
 [\partial_\xi\partial_x U-I_2]_k+[(dU-(-\epsilon|\xi|,\xi))/\lambda]_k
    &\lesssim_k\varepsilon+\delta,\\
 [\partial_\xi C_{\rm ph}]_k+[C_{\rm ph}/\lambda]_k&\lesssim_k1,\\
 [dC_{\rm ph}/\lambda]_k+M^{-1}[\partial^2 C_{\rm ph}/\lambda]_k&\lesssim_k E_1,\\
 [\mathbf D_a^2 U/\lambda]_k&\lesssim_k K .
\end{aligned} \tag{8}
$$
For the first frequency derivative of the degree-one quantities use the unscaled label bounds.
In particular the estimates on $\partial_\xi(\partial_x U-\xi)$ and $\partial_\xi C_{\rm ph}$
with scaled spatial derivatives hold on all $\xi\ne0$.

## 5. Fixed time, including the rough tail

Fix one sign and one time. Write $\Phi=U+hC_{\rm ph}$.
The quantity $\lambda\|h\|_\infty$ can be large. Keep $h$ in the exponential.
Set $\rho=C_0\varepsilon M^{-\gamma}$ and $z_x=Mh(x)/\rho$ (zero in the flat case).
Consider paired kernels
$$
 \mathcal K[A] (x,y)=(2\pi)^{-2}\int
 e^{i(\Phi(x,\xi)-\Phi(y,\xi))} A(x,y,z_x,z_y,\xi)\,d\xi.
$$
Use the seminorm in (8) with $M^{-1}\partial_y,\partial_z,\partial_w$ added for the independent
variables of $A(x,y,z,w,\xi)$, on a fixed enlarged bounded range of $z,w$. We show
$$
 \|\mathcal K[A]\|_{2\to2}\lesssim[A]_{15},\qquad
 \|\mathcal K[G(\xi/\lambda)]-G(D_x/\lambda)\|_{2\to2}
 \lesssim_G\varepsilon+\delta \tag{9}
$$
for smooth amplitudes supported in a fixed rescaled annulus. The one-point operator with
phase $\Phi$, amplitude $a_1(x,z_x,\xi)$ and factor $(2\pi)^{-1}$ then has norm
$O([a_1]_{15})$ by applying the first bound to its product with its adjoint, first on finite boxes.

**Local operators.** Hold $U,C_{\rm ph}$ fixed. On the spatial grid of side $M^{-1}$ take smooth
bumps $\alpha_i$ equal to one on their cubes and supported on fixed dilates, with bounded scaled derivatives.
Let $S_{i,h_0}$ be the one-point operator with amplitude $\alpha_i(x)\mathbf1_\Omega(\xi)$ for
a fixed enlarged annulus $\Omega$ at scale $\lambda$, and with $h$ replaced in the phase by any real $h_0$ satisfying
$$
 \||\xi|^{2+\gamma}\widehat h_0\|_2\le C_0\varepsilon,\qquad
 \|(M+|\xi|)\widehat h_0\|_1\le\rho .
$$
The supremum $\mathfrak B$ of these norms is finite at fixed scale, by the Hilbert–Schmidt
bound $O(\lambda/M)$. In $S_{i,h_0}^*S_{i,h_0}$ partition frequency pairs using one dyadic grid.
Pair all neighbors at side $M$, including coincident squares. Otherwise use the largest side
$d\ge M$ for which the two squares are nonneighbors, hence their parents touch or coincide.
The rectangles are disjoint up to null sets. Each square has boundedly many partners at a given side.
Cauchy–Schwarz in the square indices bounds each scale by a constant times its largest pair norm.
The neighboring pairs cost $O(1)$ by kernel size $O(M^{-2})$ and square area $M^2$.

On a separated pair $|\xi-\xi'|\simeq d$, put $q_d=d/M$ and $\kappa=M q_d^{4/5}$.
Smooth $h_0$ by a real even multiplier in $[0,1]$ equal to one up to $\kappa$ and zero from $2\kappa$,
giving $h_s$. Then $\|h_s\|_\infty\lesssim\rho/M$,
$\|\partial_x^k h_s\|_\infty\lesssim_k\rho\kappa^{k-1}$ for $k\ge1$,
and $\|h_0-h_s\|_2\lesssim\varepsilon\kappa^{-2-\gamma}$.
Integrating a frequency derivative along the segment (split at zero by homogeneity),
(5), Euler's identity and (8) give for the smoothed phase difference $F_s$
$$
 |\partial_x F_s-(\xi-\xi')|\lesssim(\delta+\rho)d,\qquad
 |\partial_x^k F_s|\lesssim_k d\kappa^{k-1}\quad(1\le k\le17).
$$
Integrate 16 times by parts in $x$ with $\partial_x F_s\cdot\partial_x/(i|\partial_x F_s|^2)$.
A derivative of order $k$ of the vector coefficient costs $O_k(\kappa^k/d)$.
The kernel costs $O(M^{-2}(\kappa/d)^{16})$, hence the pair costs $O(q_d^{-6/5})$ by Schur.

Return to $h_0$ along $h_s+\theta(h_0-h_s)$, $0\le\theta\le1$, within the same class.
Differentiating the paired exponential inserts a factor
$i(h_0-h_s)(C_{\rm ph}(x,\xi)-C_{\rm ph}(x,\xi'))$ up to sign.
Subtract one common center value $C_{\rm ph}(x,\xi_c)$ in both terms. Each difference is $O(d)$
by (8). Factor each pair as the product of two restricted operators, one adjointed.
The unchanged one costs $\mathfrak B$, the other has Hilbert–Schmidt norm at most
$$
 C d^2\|h_0-h_s\|_2\lesssim
 \varepsilon M^{-\gamma}q_d^{(2-4\gamma)/5}.
$$
The sum through $q_d\lesssim\lambda/M\lesssim M^{1/2}$ costs
$O(\varepsilon M^{(1-7\gamma)/5})$, at most $O(\varepsilon M^{-4/15})$ in our range.
Thus $\mathfrak B^2\lesssim1+\varepsilon\mathfrak B$, proving a uniform bound.

**Two spatial cubes.** Let $R$ denote the distance of their centers. First treat
$M(x-x_i),M(y-x_j),z,w$ as six independent coordinates in a fixed enlarged box.
Use the paired phase
$$
 \Delta=U(x,\xi)-U(y,\xi)+(\rho/M)(zC_{\rm ph}(x,\xi)-w C_{\rm ph}(y,\xi)).
$$
For large $MR$ we have $|\partial_\xi\Delta|\gtrsim R$ by the mixed matrix in (8).
The derivatives $(M\partial_\xi)^l\Delta$, $1\le l\le6$, cost $O(MR)$
with up to ten box derivatives. For the $U$ difference use the segment from $y$ to $x$
on the first frequency derivative. A box derivative of positive order on an endpoint supplies $M^{-1}$.
For the correction use $\partial_\xi C_{\rm ph}$ in (8).
Five integrations by parts with $v\cdot(M\partial_\xi)/(iMR|v|^2)$, $v=R^{-1}\partial_\xi\Delta$,
give $(MR)^{-5}$ times an amplitude with ten bounded box derivatives at cost $C[A]_{15}$.
For bounded $MR$ retain the original amplitude. Cut off in the enlarged box and expand in
Fourier series. The coefficient suprema in frequency cost
$C[A]_{15}(1+MR)^{-5}\langle n\rangle^{-10}$, $n\in\mathbb Z^6$.
After substituting $z_x,z_y$, each mode is a bounded multiplier on each physical side
and a frequency multiplier between $S_{i,h}$ and $S_{j,h}^*$. Summing the modes and using
discrete Schur in the two spatial indices proves the first estimate in (9).

**The trace.** Set $x_\theta=y+\theta(x-y)$, $J_h=\int_0^1\partial_xh(x_\theta)\,d\theta$ and
$$
 B_c=\int_0^1\big(\partial_x U(x_\theta,\xi)-\xi+
   (\rho w/M)\partial_x C_{\rm ph}(x_\theta,\xi)\big)\,d\theta+J C_{\rm ph}(x,\xi).
$$
At $w=z_y,J=J_h$, the phase difference is $(x-y)\cdot(\xi+B_c)$.
Keep $J\in\mathbb R^2$ independent in a small ball. By (5), (8) and homogeneity,
$|\partial_\xi B_c|+|B_c|/|\xi|\lesssim\delta+\rho+|J|<1/2$ on $\xi\ne0$ for these parameters.
The change $\xi\mapsto\xi+B_c$ extends across zero and is globally invertible by contraction.
Pulling back the flat multiplier kernel gives the difference amplitude
$$
 G(\xi/\lambda)-G((\xi+B_c)/\lambda)\det(I_2+\partial_\xi B_c).
$$
Its support remains in an enlarged annulus. At $J=0$ its order-15 seminorm is
$O_G(\varepsilon+\delta)$ by (8), with segment derivatives carrying bounded weights.
Through order four in $J$ the corresponding differentiated seminorms are bounded uniformly,
using the affine dependence and one further scaled spatial derivative of $\partial_\xi C_{\rm ph}$.

Taylor expand in $J$ through degree three. For each positive degree use
$$
 (J_h)_i=(2\pi)^{-1}\int_0^1\int i\zeta_i\widehat h(\zeta)
   e^{i\theta x\cdot\zeta}e^{i(1-\theta)y\cdot\zeta}\,d\zeta\,d\theta .
$$
The separate modulations preserve both $L^2$ norms and the coefficient mass is $O(\rho)$.
Apply the first estimate of (9) to each coefficient of the polynomial. For the remainder
substitute the actual parameters and take only scaled frequency derivatives through order five.
Its cost is $O_G(\rho^4)$. The phase gradient in frequency has size at least $|x-y|/2$
and scaled derivatives bounded by $C|x-y|$ by the formula for $B_c$. Integrating by parts
five times for $M|x-y|\ge1$ gives the kernel majorant
$C_G\rho^4\lambda^2(1+M|x-y|)^{-5}$, valid by volume also near the diagonal.
Its Schur cost is $O_G(\varepsilon^4 M^{1-4\gamma})$. This proves (9) without differentiating
the actual chord parameter in the spatial variables.

## 6. Energy and initialization

The signed column for $\mathcal B_t$ is
$(1,-\partial_t\Phi_\epsilon/\lambda,i\partial_x\Phi_\epsilon/\lambda)^T$ times the cutoff.
Keeping the exponential, replace it by $(1,\epsilon|\zeta|,i\zeta)^T$ with $\zeta=\xi/\lambda$.
The coarse difference costs $O_\chi(\varepsilon+\delta)$ by (8)–(9). Put $dh,h$
outside the operators for the other terms, giving
$O_\chi(\|dh\|_\infty+\|h\|_\infty E_1)\lesssim_\chi\varepsilon M^{-\gamma}$.
This proves boundedness and allows the same replacement in $\mathcal B_t\mathcal A_t^*$.
The independent sign spaces give only equal-sign pairs. Use (9) on each flat column times
the adjoint of its top two rows times $\chi^2$. Odd entries cancel on summation, giving (1).

The wave factor is $-H_q(d\Phi_\epsilon,d\Phi_\epsilon)+i\square_{\mathbf g}\Phi_\epsilon$.
Use (7), with factors $|\xi|^2,\epsilon|\xi|$, respectively. Pull all the coefficients
$H_q,a_q,h,dh$ outside the corresponding operators. By (8)–(9), after division by $\lambda$,
the norm is bounded by a constant times
$$
 \lambda(\|dh\|_\infty^2+\|h\|_\infty E_1+\|h\|_\infty^2 E_1^2)
   +K+(\|dh\|_\infty+M\|h\|_\infty)E_1.
$$
Use (2), $\|E_1\|_2\lesssim\sqrt{M X_I}$ and $\|h\|_\infty E_1\lesssim\varepsilon M^{-\gamma}$.
The integral costs $O_\chi(\lambda M^{-1}X_I+D_1+D_1^2+X_I)\lesssim_\chi\delta$.
For each fixed smooth graph and cutoff the Hamilton flow and its inverse are smooth on
the frequency annulus, including one-sided derivatives at the faces. On a compact
spacetime set, the exponential and its first two derivatives are bounded there.
Since $\chi(\xi/\lambda)f_\epsilon(\xi)$ is integrable by Cauchy–Schwarz, differentiation
under the integral gives local $C^2$ regularity up to the faces for every $f$.
The local majorant may depend on higher norms. It enters none of the estimates in (1).

## 7. Angular length on the circle

Take $t\ge s$, $\tau=t-s$, $R=|x-y|$, $S_0=R+\tau>0$.
A difference $\Delta$ takes the value at $(t,x)$ minus that at $(s,y)$ at fixed label.
For $\nu\ge\lambda^{-1}$ we claim
$$
 |\{\omega\in\mathbb S^1:|\Delta\widetilde u|\le\nu\}|
 \lesssim\min(1,\sqrt{\nu/S_0}). \tag{10}
$$
Integration of (6) along the straight segment gives
$\|\Delta(hc)\|_{C^1_\omega}\lesssim S_0\kappa_1$ with
$\kappa_1=\min(\varepsilon M^{-\gamma},M^{-1/2}\sqrt{\mathcal I([s,t])/\tau})$.
Use only the first entry at equal times. For $\tau>0$,
$\kappa_1^2\lesssim\delta/(\lambda\tau)$.
The position at $s$ of the coarse ray through $(t,x)$ is
$Y_s=x-\tau\omega+\mathfrak r(\omega)$ with
$\|\mathfrak r\|_{C^1_\omega}\lesssim\epsilon_g\tau$.
Indeed the label derivative of the trajectory satisfies
$\dot J=(\partial_x w)J+\partial_\theta w$, $J(t)=0$. Integrate (5) first to bound
$|J(l)|\lesssim t-l$, then subtract $(l-t)\omega'$ and integrate the velocity error.

Write $Z_\eta=(Z_1,Z_2)$ at $\eta=\omega$. Its transport gives
$\Delta Z_\eta=(I_2+O(D_1+D_1^2))(Y_s-y)$ by the spatial segment at $s$.
Euler's identity and differentiation at the fixed endpoints give separately
$\Delta u=\omega\cdot\Delta Z_\eta$ and $\partial_\theta\Delta u=\omega'\cdot\Delta Z_\eta$.
Thus no derivative of the averaged mixed matrix is needed.

Assume $\nu\le c_0 S_0$ for small $c_0$, since larger levels are trivial.
For $R<\tau/2$ the strip is empty by the preceding formulas.
Otherwise the map $\omega\mapsto(x-y+\mathfrak r(\omega))/|x-y+\mathfrak r(\omega)|$
is a contraction in chord distance with constant $O(\epsilon_g\tau/R)$.
At its fixed point $\omega_0$ write $x-y+\mathfrak r(\omega_0)=r_0\omega_0$.
Then $r_0=R+O(\epsilon_g\tau)\simeq S_0$. Parametrize either semicircle from $\omega_0$ by
$\theta\in[0,\pi]$. Subtracting $\mathfrak r(\omega_0)$ gives
$$
\begin{aligned}
 \Delta\widetilde u&=r_0\cos\theta-\tau+O(\mathcal E),\\
 \partial_\theta\Delta\widetilde u&=-r_0\sin\theta+O(\mathcal E),\\
 \mathcal E&=\epsilon_g(|r_0-\tau|+\tau\theta)+S_0\kappa_1 .
\end{aligned}
$$
The value excludes $\theta\ge2\pi/3$. On the strip absorb the $\epsilon_g|r_0-\tau|$ error to get
$|r_0-\tau|\lesssim\nu+S_0(\theta^2+\epsilon_g\theta+\kappa_1)$.
The derivative error is therefore $O(S_0(\epsilon_g\theta+\epsilon_g\nu/S_0+\kappa_1))$.
For $R\ge2\tau$ the value also excludes a fixed cap at the pole, so the derivative is
$\le-cS_0$ on the strip. Otherwise $\tau\simeq S_0$ and $\kappa_1\lesssim\sqrt{\delta\nu/S_0}$.
Remove $\theta<C_*\sqrt{\nu/S_0}$. Its length already fits (10).
On the retained strip $\partial_\theta\Delta\widetilde u\le-c\sqrt{S_0\nu}$
by taking $C_*$ large and $\varepsilon,\delta,c_0$ small. A gap within the strip on a retained
arc would require equal boundary values at its ends with negative derivative at both,
impossible since the intervening values lie in one complementary half-line.
Its length is at most $2\nu/(c\sqrt{S_0\nu})$. This proves (10) on both arcs.

## 8. The spacetime estimate

For one sign use $\xi=\epsilon\lambda r\omega$, $d\xi=\lambda^2 r\,dr\,d\omega$.
The rows for $(\lambda\psi_f,d\psi_f)$ have amplitudes $1,i\epsilon r\,d\widetilde u$
times $\chi(r)$ and constant Fourier normalization. In the product with the adjoint,
two radial integrations by parts bound the integrand by
$C_\chi\lambda^2(1+\lambda|\Delta\widetilde u|)^{-2}$ after radial integration.
Use (10) at levels $2^k/\lambda$ and sum $2^{-2k}2^{k/2}$. The bound is
$C_\chi\lambda^2(1+\lambda S_0)^{-1/2}$, including the diagonal by the volume bound.
Time convolution against $|\tau|^{-1/2}$ maps $L^{4/3}$ to $L^4$ by fractional integration.
Thus the paired operator maps $L^{4/3}_tL^1_x$ to $L^4_t L^\infty_x$ at cost
$C_\chi\lambda^{3/2}$. Duality gives $C_\chi\lambda^{3/4}$ for each row.
For the supremum one may use a countable dense subset of the unit ball of $L^1_x$.
Take the largest absolute pairing among the first $n$ tests at each time with a measurable
first maximizing index, insert its conjugate phase and the cube of its size as a weight,
and pass to the limit by monotone convergence. This requires no identification of the full dual
of $L^\infty_x$. Direct input Cauchy–Schwarz gives $C_\chi\lambda |D|^{1/4}$ as well.
Adding both signs proves the last norm in (1).

On the zero perturbation $u=x\cdot\omega-(t-t_*)$ and $\mathcal C=\ell(|\eta|,\eta)$.
For the local parallel model $F=f(z)$, $a=a(z)$, $z=x\cdot\omega_0-t$,
$\mathbf g_{da}(m^{-1}dz,\cdot)=(1+\ell(m^{-1}dz)a')dz$,
and likewise for $f'$. In direction $\omega_0$ the corrected phase depends only on $z$
up to a constant. Both defects vanish. This checks the identities locally without claiming
finite transverse norms for the plane wave.
