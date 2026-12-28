# O1-01 · Cauchy traces at an arbitrary time in the slab

21 December 2026 · [Phase](O1-01.md) · [Fixed-time operator bounds](O1-01-operator.md)

Use the notation and hypotheses of (P1)–(P6) of the operator calculation.
Write $o(1)$ for a bound tending to zero as $\epsilon+\delta\to0$,
uniform in the slab, $M,\lambda,t,t_*$ and higher graph norms.
We will need a smooth radial input cutoff $\chi$ **equal to one** on the
fixed compact data band $r_-\le|\xi|/\lambda\le r_+$, $0<r_-<r_+<\infty$.
Take $\chi$ supported on a slightly larger fixed annulus. All previous
estimates apply by changing fixed annulus constants. A cutoff that vanishes
on part of the data band cannot give this conclusion even for the flat wave.

## A two-point version of the fixed-time estimate

Let $\Phi=U+h C$ at a common time as in (P1), in actual frequency
variables. Put $\rho_0=C_0\epsilon M^{-1/4}$, with $C_0$ sufficiently
large for (P4). Using also (3) of O1-01 for the time component of $dh$,
$$
 M\|h\|_\infty+\|dh\|_\infty+
 \int|\xi|\,|\widehat h(\xi)|\,d\xi\lesssim\rho_0.
$$
Treat the flat case $\epsilon=0$ directly. Write
$z=Mh(x)/\rho_0$, $w=Mh(y)/\rho_0$.
For kernels of the form
$$
 (2\pi)^{-3}\int e^{i(\Phi(x,\xi)-\Phi(y,\xi))}
                A(x,y,z,w,\xi)\,d\xi \tag{I1}
$$
assume $A$ supported in a fixed frequency annulus in $\xi/\lambda$ and
bounded together with its derivatives through order 15 in
$M^{-1}\partial_x,M^{-1}\partial_y,\partial_z,\partial_w,M\partial_\xi$
on fixed enlargements of the $z,w$ ranges. The $L^2\to L^2$ norm is
bounded by a constant times the maximum of those seminorms.

Indeed apply (P6) on pairs of cubes. For nearby cubes Fourier expand
$A$ itself in the eight local variables with smooth cutoffs.
The resulting terms are bounded multiplications in $x,y$ sandwiching
two local operators with a frequency multiplier between them.
Ten derivatives give absolute summation. For distant pairs first integrate
by parts five times in $\xi$ as in (P6), with parameters
$\rho_0 z,\rho_0 w$ in place of the local height variables there.
The same expansion after differentiation gives the additional summable
factor $(MR)^{-5}$. This proves the assertion also for a sum or integral
of such kernels times products $b_1(x)b_2(y)$ at the cost of the
integral of $\|b_1\|_\infty\|b_2\|_\infty$ times the seminorm bound.

## Approximate identity for each sign

For any fixed smooth annular weight $m_0$ we claim, uniformly in $t$,
$$
 \left\|T_\pm(t)m_0(\xi/\lambda)T_\pm(t)^*
       -(\chi^2m_0)(D_x/\lambda)\right\|_{2\to2}=o(1). \tag{I2}
$$
Here the central multiplier acts on the input space $L^2_\xi$.
No angular symmetry of $m_0$ is required. Use the plus sign and write
$G=\chi^2 m_0$. The other sign uses the replacements
$U(x,\xi)\mapsto-U(x,-\xi)$ and $C(x,\xi)\mapsto-C(x,-\xi)$.
For $x_s=y+s(x-y)$ the exact difference is
$$
 \begin{aligned}
 \Phi(x,\xi)-\Phi(y,\xi)&=(x-y)\cdot(\xi+B_0+J C(x,\xi)),\\
 B_0&=\int_0^1\big(\partial_xU(x_s,\xi)-\xi+
             (\rho_0 w/M)\partial_x C(x_s,\xi)\big)\,ds,\\
 J&=\int_0^1\partial_x h(x_s)\,ds .
 \end{aligned} \tag{I3}
$$
For each $x,y$, first regard $w$ and the three entries of $J$ as
independent parameters in fixed bounded sets. With $B=B_0+J C$,
(P2) and (D3) give
$$
 \|\partial_\xi B\|_\infty+\sup_{\xi\ne0}|B|/|\xi|
      \lesssim\epsilon D+D^2+\rho_0+\epsilon |J|\ll1
$$
where the $J$ term uses its bound on the parameter set. Homogeneity
gives the estimate at all radii. The map $\xi\mapsto\xi+B$ extends
to a global bi-Lipschitz bijection fixing zero by contraction and has
positive determinant off zero. Thus the flat kernel with symbol
$G(D_x/\lambda)$ is exactly (I1) with amplitude
$$
 G((\xi+B)/\lambda)\det(I_3+\partial_\xi B)
$$
at the actual parameters. Only the integration variable in this kernel
identity has been changed. In particular $J$ has not been differentiated
in $x,y$.

Subtract this amplitude from $G(\xi/\lambda)$. The resulting function
of $J,w,x,y,\xi$ has all fixed scaled derivatives bounded on a common
enlarged annulus, using (P2), homogeneity and $M/\lambda\lesssim1$.
For example, $\partial_\xi B_0$ uses mixed derivatives of $U$,
and the factor $M^{-1}$ on $\partial_x C$ pays for the spatial derivative.
The value at $J=0$ is $O(\epsilon D+D^2+\rho_0)$ uniformly on the enlarged
$w$ set. The scaled derivatives through order 15 at $J=0$ are $o(1)$
by interpolation with order 30. Equivalently, Taylor interpolation on
scaled coordinate balls of radius $r$ bounds an order $k\le15$ derivative
by $C_k(r^{-k}\|\cdot\|_\infty+r^{30-k})$ there, then take $r$ tending
to zero. The functions extend by zero outside the enlarged annulus.
Consequently the zero-order term costs $o(1)$ by (I1).

Expand through degree seven in $J$ at zero. For each entry of $J$ use
$$
 J_i=(2\pi)^{-3/2}\int_0^1\int i\zeta_i\widehat h(\zeta)
        e^{isx\cdot\zeta}e^{i(1-s)y\cdot\zeta}\,d\zeta\,ds .
$$
This is an integral of separated bounded factors with total coefficient
mass $O(\rho_0)$. Each term of degree $k=1,\ldots,7$ therefore costs
$O(\rho_0^k)$ by (I1).
The integral Taylor remainder and its first five scaled $\xi$ derivatives
are $O(\rho_0^8)$ at the actual parameters. For this term use only
$\xi$ integration by parts. From (I3),
$|\partial_\xi(\Phi(x,\xi)-\Phi(y,\xi))|\gtrsim|x-y|$ with derivatives
of order $j\ge1$ of the phase difference bounded by
$C_j |x-y|M^{1-j}$. The crude kernel bound is thus
$$
 C\rho_0^8\lambda^3(1+M|x-y|)^{-5}.
$$
Its Schur cost is $C\rho_0^8(\lambda/M)^3\lesssim\epsilon^8 M^{-1/2}$.
This proves (I2), including the part of the rough chord that cannot be
differentiated at the coarse spatial scale.

## Inverting the projected data

Let $r=|\xi|/\lambda$ and let $E_{\rm band}$ be the orthogonal Fourier
projection to the data band on each coordinate of a two-vector.
For $f=(f_+,f_-)$ define
$$
 \psi_f=\lambda^{-1}(T_+ f_+ + T_- f_-),\qquad
 \mathcal A_t f=(\lambda\psi_f(t), i\partial_t\psi_f(t)).
$$
At each time the row $i\lambda^{-1}\partial_t T_\pm$ differs in operator
norm by $o(1)$ from $T_\pm(\pm r\,\cdot)$, and
$\lambda^{-1}\partial_{x_i}T_\pm$ differs by $o(1)$ from
$T_\pm(i\xi_i/\lambda\,\cdot)$. Indeed
$(\partial_t U+|\xi|)/\lambda$ and $(\partial_x U-\xi)/\lambda$
are $O(\epsilon^2+\epsilon D)$ on the support by the ray bounds,
with all scaled derivatives bounded by (D2). Interpolate to the finite
orders in (P3) just as for (I2), using twice the required order.
The two correction terms $C\,dh/\lambda$ and $h\,dC/\lambda$ cost
$O(\rho_0)$ by (P1)–(P4) and $E(t)\lesssim M$.
The minus branch has the same spatial sign and the opposite temporal sign.

Using (I2) with weights $1,r,r^2,i\xi_i/\lambda$ and their products
on the annulus (extend by a smooth cutoff there),
$$
 \mathcal A_t\mathcal A_t^*=
 \begin{pmatrix}
 2\chi^2(D_x/\lambda)&0\\
 0&2(r^2\chi^2)(D_x/\lambda)
 \end{pmatrix}+o_{2\to2}(1). \tag{I4}
$$
The off-diagonal flat terms cancel between the two signs.
The first row after $\lambda^{-1}\partial_{x_i}$ has the same
comparison with the differentiated flat multiplier by the separate
gradient calculation. We have not differentiated an operator norm estimate.

Fix any $s\in I$, including a slab endpoint.
For data $d_0=(\lambda w_0,iw_1)$ supported on the band, set
$$
 f=\mathcal A_s^* E_{\rm band}
      (E_{\rm band}\mathcal A_s\mathcal A_s^* E_{\rm band})^{-1}d_0 ,
$$
where the inverse is on the band. Equation (I4) and the lower bound
$\min(2,2r_-^2)$ there give a uniformly bounded inverse by a Neumann series
for sufficiently small $\epsilon,\delta$ depending on the fixed profiles.
Then $\|f\|_2\lesssim\|d_0\|_2$, $E_{\rm band}\mathcal A_s f=d_0$, and
$$
 \lambda\|\psi_f(s)-w_0\|_2+
 \|\partial_x(\psi_f(s)-w_0)\|_2+
 \|\partial_t\psi_f(s)-w_1\|_2
 \le o(1)\|d_0\|_2 . \tag{I5}
$$
Indeed the complementary projection kills the flat terms of (I4)
and its scaled first-row spatial derivatives on band inputs.
This controls leakage in the entire energy norm at the initialization
time. The data are exact only after projection. In particular (I5)
does not assert an exact inverse on all frequencies or an exact
solution of the wave equation.
