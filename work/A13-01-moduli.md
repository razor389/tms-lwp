# A13-01 · Quantitative estimates in weaker norms

21 December 2026 · [Stability](A13-01-stability.md) · [Energy](A13-01-energy.md) · [Tests](A13-01-tests.md) · [Result](A13-01.md)

These are consequences of (S1) and (E1)–(E6) on the common
interval $I$. Keep the actual data in the bounded family of
[A13](A13.md), or a fixed enlarged family with a common bound
on the inhomogeneous initial slope norms as well. Constants may
depend on that bound, $q_*$ and the chosen common $R$.
Use the $\mathcal U,\mathcal V$ norms of [E5](A13-01-energy.md).

## Difference quotients and the original balls

For translations by any $y\in\mathbb R^3$, the translated graph
agrees with the constructed solution for the translated data by
(S4). Use the same parameter choices and lattice, since the input
bounds are translation invariant. For $H=|t-t_0|<\rho$ and
$\delta_y q(x)=q(x+y)-q(x)$, apply (S1) to obtain
$$
 \|\delta_y q(t)\|_{L^2(B_{\rho-H})}
       \le C\|\delta_y q(t_0)\|_{L^2(B_\rho)}.
$$
Divide by $|y|$ for $y=h e_a$, $h\downarrow0$. By Plancherel and
$H^s$ regularity the quotients converge in $L^2$ to the spatial
derivatives. Together with (C5), (C7) this yields
$$
 \|(\partial q,\Theta,\mathbf\Gamma,k)(t)\|_{L^2(B_{\rho-H})}
    \le C_{P,q_*}\|\partial_x q(t_0)\|_{L^2(B_\rho)}. \tag{M1}
$$
This includes all time slots. The constant here is independent
of $R$ and of the higher slope bound $M$ in (C1).
One can also integrate the squared translation inequality against
$|y|^{-3-2a}dy$ on exhausting balls, $0<a<1$. The inner Fourier
integral of $|e^{\mathrm i y\cdot\xi}-1|^2$ with this weight
is $c_a|\xi|^{2a}$ by rotation and dilation, with finite positive
$c_a$ by the quadratic bound at zero. Thus the whole-space
$\dot H^a$ slope estimate has the same comparison constant.

## Dependence in the spacetime norms

Take two solutions, $B=\max_b\|q[D^b]\|_{H^s}$ and any $t_0\in I$.
If $B>0$ let
$$
 z=\min(1,\|\Delta q(t_0)\|_2/B),\qquad
 L_z=1+\log_2(1/z)\quad(0<z\le1).
$$
For $B=0$ or $z=0$ the slope differences and induced geometric
differences vanish by (S1). Put $\alpha=73/116$, $\gamma=1/348$.
Then for $0<\sigma<\alpha$ and $0\le\nu<\gamma$,
$$
 \boxed{\begin{aligned}
 \mathcal U_\sigma(\Delta q)
     &\lesssim_\sigma B z^{\theta}L_z^{(1-\theta)/2},
       \qquad \theta=\frac{\alpha-\sigma}{\alpha+3/2},\\
 \mathcal V_\nu\big(\Delta(\partial q,\Theta,\mathbf\Gamma,k)\big)
     &\lesssim_\nu B (z L_z)^{(\gamma-\nu)/s}.
 \end{aligned}} \tag{M2}
$$
At $\sigma=11/18,\nu=0$ the powers on $z$ are $1/117$ and
$1/609$. These are sufficient moduli, with no optimality claim.
The right side measures differences only in the slope $L^2$
norm at one time, with no plane term at spatial infinity.

First record the **individual output** bounds
$$
 \begin{aligned}
 \|P_j q^b\|_{L^2_I L^\infty_x}
    &\lesssim B\sqrt{1+j}\,2^{-\alpha j},\\
 \|P_j\Theta^b\|_{L^3_I L^6_x}
    &\lesssim B 2^{-\gamma j}.
 \end{aligned} \tag{M3}
$$
They follow before summation in (E5).
Indeed in [A12 (S1)](A12-01-synthesis.md) sum over the input
index $i'$ with kernel $C_m2^{-m|i'-(j-J)_+|}$ and
$m>\alpha+1$ fixed. Here $(j-J)_+=\max(j-J,0)$.
Apply the $\ell^2$ bounds in the cell variable to [A10 (B1)](A10-01-background.md)
and include the plane array at input zero. These array factors
are bounded by $C_R B$ by A12 (1), (D2). Use
$1+i'\le(1+j)(1+|i'-(j-J)_+|)$, then sum the geometric kernels.
Both the index shift $J$ and $R^{-1}$ for the second form are
absorbed in $C_R$. This also treats the physical unit ball.

By (S1), (E3), (M3) and Bernstein, with the case $z=1$
using the separate bounds,
$$
 \begin{aligned}
 \|P_j\Delta q\|_{C_I L^2}
 &\lesssim B\min(z,2^{-sj}),\\
 \|P_j\Delta q\|_{L^2_I L^\infty}
 &\lesssim B\min(z2^{3j/2},\sqrt{1+j}\,2^{-\alpha j}).
 \end{aligned} \tag{M4}
$$
For the first line of (M2) sum the second row with weight
$2^{\sigma j}$ up to and above the integer part of
$\log_2(\sqrt{L_z}/z)/(\alpha+3/2)$, using the first bound
below and the second above. Each sum costs at most the asserted
right side by geometric summation. Similarly, for $0<r<s$
squaring and summing the first row with weight $2^{rj}$, split
at $2^j\simeq z^{-1/s}$, gives
$$
 \|\Delta q\|_{X_r}\lesssim_r Bz^{1-r/s},\qquad
 \|\Delta q\|_{C_I C^{1/8}}\lesssim Bz^{1/14}. \tag{M5}
$$
For the last bound use the **absolute** sum of the first row
with weight $2^{13j/8}$ at the same split. A spatial increment
of a block costs $C\min(1,2^j|y|)$ times its $L^\infty$ norm by
Bernstein, giving the claimed Hölder exponent also at low output.

## A logarithmic factor in the differentiated estimate

For $U$ in $L^3_I L^6_x$ and a bounded coefficient $D_*$ uniformly
$C^{1/8}$ in space,
$$
 \|[P_j,D_*]U\|_{L^3_I L^6_x}
 \lesssim 2^{-j/8}\|D_*\|_{L^\infty_I C^{1/8}}\|U\|_{L^3_I L^6_x}.
 \tag{M6}
$$
Indeed integrate the coefficient difference against the spatial
kernel, whose absolute moment of order $1/8$ scales by $2^{-j/8}$,
also with bounded cost at $j=0$. Since $\nu<1/8$, summing
$D_*P_jU$ and this commutator shows
$\mathcal V_\nu(D_*U)\lesssim_\nu\|D_*\|_{L^\infty_I C^{1/8}}
\mathcal V_\nu(U)$. Here finite $\mathcal V_\nu$ controls the
unprojected norm by absolute summation.

Each graph has $\partial q^b=\sqrt{Q(q^b)}\Theta^b$.
The coefficient has bounded $C^{1/8}$ norm by (E3) and (C4).
Thus (M3), (M6) give the same $B2^{-\gamma j}$ bound for
$P_j\partial q^b$ since $\gamma<1/8$. For the difference of
spatial derivatives also use mixed Hölder and Bernstein,
$$
 \begin{aligned}
 \|P_j\partial_x\Delta q\|_{L^3_I L^6_x}
 &\lesssim 2^j\|P_j\Delta q\|_{C_I L^2}^{1/3}
             \|P_j\Delta q\|_{L^2_I L^\infty}^{2/3}\\
 &\lesssim B z^{1/3}(1+j)^{1/3}2^{(s/3-\gamma)j}.
 \end{aligned}
$$
Here $1-2\alpha/3=s/3-\gamma$. With weight $2^{\nu j}$ sum
this last estimate for $2^{sj}\le (z L_z)^{-1}$, and use
$CB2^{-\gamma j}$ above. Below the split $1+j\lesssim L_z$,
so the growing and decaying geometric sums both cost
$C_\nu B(z L_z)^{(\gamma-\nu)/s}$. If $zL_z\ge1$ the
separate bounds suffice.

Finally by (C5), (C7) each differentiated field is of the form
$\mathsf A(q)\partial_x q$. Extend these coefficients smoothly
with bounded first two derivatives by cutting off away from the
compact timelike slope range, prior to taking any differences.
The integral formula for the difference and (M5) give
$$
 \|\Delta\mathsf A\|_{L^\infty_I C^{1/8}}\lesssim Bz^{1/14}.
$$
There is no timelikeness requirement on a segment of slopes.
Apply (M6) to $\mathsf A(q^0)\partial_x\Delta q+
(\Delta\mathsf A)\partial_x q^1$. The second term costs
$C_\nu B^2 z^{1/14}$, absorbed on the bounded family since
$(\gamma-\nu)/s\le1/609<1/14$. This proves (M2).
