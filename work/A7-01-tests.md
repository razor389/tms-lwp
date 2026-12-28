# A7-01 · Curvature, time slots and concentration

21 December 2026 · [Current](A7-01-current.md) · [Graph derivatives](A7-01-jets.md) · [Result](A7-01.md)

Use the chart and indices of (C1)–(C3). For a local formula at
$\tau=0$ cut off both the normalized initial height and velocity
by a fixed smooth compactly supported bump equal to one on the
test ball. Pull these data back using [A5 (C1)](A5-01-coordinates.md).
[A6-01](A6-01.md) gives an exact smooth Sobolev solution for
sufficiently small parameters. The solved equation
$\partial_\tau q=H^i(q)\partial_iq$ determines each finite initial
jet from spatial derivatives. Hence all the initial tests on the
interior are tests of actual solutions. We need no comparison in a
spacetime cone. The local profiles themselves need no global
Sobolev bound.

## Two curvature checks

1. Take a purely spatial plane with $\ell=c\,dz^1$, $c\ne0$.
   Prescribe $F(0)=\kappa(z^2)^2/2$ and $F_\tau(0)=2\kappa z^1$
   near zero. At the origin $q=0$ and the only nonzero entries of
   $h$ are $h_{00}=h_{22}=\kappa$, $h_{01}=h_{10}=2\kappa$.
   Differentiating $\mathbf g^{\mu\nu}h_{\mu\nu}=0$ gives
   $$
    \partial_{\beta00}F=\Delta_z\partial_\beta F
       -2\ell^{\sharp\mu}h_{\mu\nu}m^{\nu\sigma}h_{\sigma\beta},
    \qquad \ell^\sharp=m^{-1}\ell .
   $$
   For $\beta=0$ this gives $\partial_\tau^3 F=4c\kappa^2$ even
   though $\partial_z^2q=0$. Since $W_0=2c\kappa$, (J2) yields
   $\mathbf D_0\Theta_{00}=-2\gamma_p c\kappa^2$.
   Here $\Theta=\gamma_p h$. With $L=T+\partial_1$ at the origin,
   $$
    \Theta:\Theta=-6\gamma_p^2\kappa^2,\qquad
    P^1_{01}=12\gamma_p^3\kappa^3,\qquad
    \mathbf{Ric}_{LL}=5\gamma_p^2\kappa^2 . \tag{T1}
   $$
   Indeed $h(L,\cdot)=(3,2,0,0)\kappa$ and $\mathbf{Ric}_{LL}$
   is minus its signed square times $\gamma_p^2$.
2. Take $p=0$ and near zero let
   $F(0)=\kappa((z^1)^2-(z^2)^2)/2+\xi(z^1)^2z^2/2$,
   $F_\tau(0)=0$. At the origin $q=0$, $\mathbf\Gamma=0$,
   $\Theta_{11}=\kappa,\ \Theta_{22}=-\kappa$ with other entries
   zero. The spatial third derivatives give
   $\mathcal U^1_{1,12}=\mathcal U^1_{2,11}=\xi$ and
   $\mathcal U^1_{2,22}=0$. In the order of (C2), the differentiated
   $P^1$, Ricci, old derivative slot and final slot contribute
   $$
    \begin{aligned}
     P^2_{1,21}&=(-2-1-1+0)\kappa^2\xi,\\
     P^2_{1,12}&=(-2-1+0-1)\kappa^2\xi .
    \end{aligned} \tag{T2}
   $$
   For the slot terms use $\mathbf R^1{}_{221}=\kappa^2$ and
   $\mathbf R^2{}_{121}=-\kappa^2$. Dropping the old derivative
   slot violates the symmetry of the last two positions inherited
   from $\mathbf D\Theta$. For $L=T+\partial_1$ at zero,
   $\mathbf{Ric}_{LL}=-\kappa^2$ and $C^1_{L2,L2}=2\kappa^3$.

## Exact null profiles

For $u=\omega\cdot z-\tau$, $|\omega|=1$, let $\zeta=du$,
$c=\ell(m^{-1}\zeta)$ and take $F=f_*(u)$ locally. Set
$w=f_*'$ and $\varrho=1+cw>0$. By the determinant formula in
[A5 (C2)](A5-01-coordinates.md) this is the normalized volume
density. Directly
$$
 \mathbf g(m^{-1}\zeta,\cdot)=\varrho\zeta,\quad
 L'=\mathbf g^{-1}\zeta=\varrho^{-1}(\partial_\tau+\omega\cdot\partial_z),
 \quad b^{-1}=-T(u)=n/\varrho,\quad L=bL'=T+N .
$$
The optical gradient $L'$ is future affine since it is a null
gradient, with $\varrho$ constant along the generators.
At $w=0$ the normalized chart has $n=b=1$, the original lapse
is $n_p$. Also $\Theta=\gamma_p w'\zeta^{\otimes2}/\varrho$ has
zero trace. Gauss gives $\mathbf R=0$, so the commuted curvature
sources vanish. Yet $\zeta(U)=c/\varrho$ and
$\mathbf D\zeta=-(cw'/\varrho)\zeta^{\otimes2}$. Hence
$$
 \mathcal U^j=\gamma_p A_j\zeta^{\otimes(j+2)},\qquad
 A_0=w'/\varrho,\qquad
 A_{j+1}=A_j'-(j+2)\frac{cw'}{\varrho}A_j . \tag{T3}
$$
For $w=\kappa u$, induction gives
$A_j=(-1)^j(2j+1)!!\,c^j\kappa^{j+1}/\varrho^{j+1}$.
Thus the coefficient of $\zeta^{\otimes3}$ is
$-3\gamma_p c\kappa^2/\varrho^2$ and at $u=0$ the component
$(\mathbf D_0\mathbf D_0\Theta)_{00}$ is $15\gamma_p c^2\kappa^3$.
This tests the cubic term at third slope order.

To test the leading relative error for every $m\ge2$, take
$w=\kappa\exp(u)$. On a fixed ball the recurrence gives
$$
 A_j=w/\varrho-c\,d_j w^2+O_j(c^2|w|^3),\qquad
 d_0=0,\qquad d_{j+1}=2d_j+j+3,\qquad d_j=2^{j+2}-j-4 . \tag{T4}
$$
Indeed $A_j/w$ is analytic in $cw$ near zero by (T3), and
$w'=w$. This justifies differentiating the expansion to each
fixed order. Since $\partial^m q=w\zeta^{\otimes(m+1)}$, the
leading $w/\varrho$ is exactly the term subtracted in (J3).
For a nonzero plane choose $\omega$ so
$|c|=|\ell_0|+|\ell_{\rm sp}|\gtrsim |p|$. On the interior, including
in the all-time component, the error has size at least
$c_m|p|\kappa^2$ for sufficiently small $\kappa>0$.
After cutoff the slope norms $e_0+X_m(0)$ are $O_m(\kappa)$.
No bound by $C_m e_0^{1+\epsilon}X_m(0)$ with $\epsilon>0$ holds
at any fixed nonzero plane.

The zero-plane gain in (J3) is sharp as well. Start with $p=0$
and take an auxiliary plane $p'=\kappa\,dx^1$. Use its chart $C'$
and the local height $p'\cdot(t,x)+\kappa\exp(z'^1-\tau')$.
Now $|c|\simeq\kappa$. Transform the entire difference in (J3)
back by the constant matrices $C'$ in its $m+1$ slots.
The affine part has no derivatives of order two or higher and
$a_Z=Q(d\phi)^{-1/2}$ is unchanged. The matrices and inverses
are uniformly bounded. A cutoff of the original two data on a
fixed ball therefore gives lower bound $c_m\kappa^3$ with the
same $O_m(\kappa)$ upper bounds on the slope norms.

## Size of the cubic source on one slice

For $p=0$ take $F_\tau(0)=0$ and
$F(0,z)=\gamma\lambda^{-1}\chi(\lambda z)\exp(\lambda z^1)$,
where $\chi$ is smooth compactly supported, one on the unit ball,
$\lambda\ge1$ dyadic and $\gamma=\varepsilon\lambda^{-1/4}$.
The data have $H^{7/4}$ slope size comparable to small $\varepsilon$.
Within $|\lambda z|<1$ compute in rescaled variables with
$\lambda=1$ and restore the powers by homogeneity. At time zero
the leading linear jet comes from $\gamma\exp(z^1)\cosh\tau$.
Every $V_r$ there has linear part
$\gamma\exp(z^1)$ on indices $0,1$ with an even number of zeros,
and zero on other indices. The error is $O_r(\gamma^3)$.
Indeed $H^i(q)-H^i(0)$ and $a_Z-1$ are quadratic at zero slope
on this plane, and $\mathbf\Gamma=O(|q||\partial q|)$.
The initial jets are analytic in $\gamma$ by the solved equation,
also after any fixed number of spatial differentiations.

At leading order $\mathbf{Ric}^1{}_1$ and
$\mathbf R^0{}_{101}$ both equal $-\gamma^2\exp(2z^1)$.
In $P^{k+1}$ with every free index one, each of the $k+1$
old slots contributes $-\gamma^3\exp(3z^1)$, as does Ricci.
Indeed the old slot terms use $\alpha=\rho=\sigma=0$ in (C2),
so the differentiated tensor has two zeros among its indices.
The derivative of the preceding cubic contributes a factor three.
Thus, restoring scale, on the rescaled ball
$$
 P^k_{1\cdots1}=-\gamma^3\lambda^{k+2}\exp(3\lambda z^1)
       \big(c_k+O_k(\gamma^2)\big),\qquad
 c_0=0,\qquad c_{k+1}=3c_k+k+2 . \tag{T5}
$$
For $m\ge2$ the $L^2$ norm of $P^{m-1}$ is at least
$c'_m\gamma^3\lambda^{m-1/2}$ for large $\lambda$.
On the full initial slice $\|\Theta\|_6\simeq\gamma\lambda^{1/2}$
and $X_m\simeq_m\gamma\lambda^{m-3/2}$ by the fixed profiles
and the solved time equation. This attains the order in (J8).
It tests a source norm alone, leaving open cancellations after
pairing with the solution in the energy derivative.

**Direct check of (T5).** In rescaled units put $s=z^1$.
For the finite initial jets in question one may substitute
$$
 F=\gamma e^s\cosh\tau+
     \frac{\gamma^3 e^{3s}}8(\cosh\tau-\cosh3\tau)+O(\gamma^5).
$$
Indeed the cubic source for $(-\partial_\tau^2+\Delta_z)F$
is $\gamma^3 e^{3s}\cosh\tau$ by the inverse graph metric,
with zero cubic data. The solved equation determines the successive
time derivatives. This is a Taylor calculation of jets only.
Write $\mathcal U^k_{a,1\cdots1}=\partial_a\partial_1^{k+1}F+
\gamma^3 e^{3s}R^k_a+O_k(\gamma^5)$, $a=0,1$. Using
$\mathbf\Gamma^\beta_{1a}=\gamma^2\partial^\beta(e^s\cosh\tau)
\partial_{1a}(e^s\cosh\tau)+O(\gamma^4)$ with flat raising gives
$$
 R^0=-\tfrac12(\sinh\tau,\cosh\tau),\qquad
 R^{k+1}=3R^k-(\sinh\tau,(k+2)\cosh\tau).
$$
The first slot subtracts $(\sinh\tau,\cosh\tau)$ and each other
slot subtracts $(0,\cosh\tau)$. At $\tau=0$ this yields
$(R^k_0)'=1/2-3^k$ and $R^k_1=k/2+5/4-7\cdot3^k/4$.
Taking the divergence directly, the flat Hessian term, inverse
metric correction, connection on the last $k+1$ slots and remainder
give the cubic coefficient
$$
 3^{k+1}-1-(k+1)-(R^k_0)'+3R^k_1
 =-\frac{5\cdot3^k-2k-5}{4}=-c_k .
$$
The first connection slot vanishes by harmonicity. This reproduces
the recurrence without using the curvature commutator.

## Why (C5) uses the full derivative

Test replacing the full connection bound on every column by just
$\|{}^{(Y_a)}\pi\|_\infty\lesssim B^2$ for an arbitrary bounded
frame with bounded inverse. At $p=0$ choose
$F(0)=0$, $F_\tau(0,z)=\lambda^{-1}a(\lambda z)$ for a real smooth
compactly supported $a$ with $\partial_1 a\ne0$. On that slice
$B^2\simeq\lambda^{-1}$ for large dyadic $\lambda$. Indeed bound
the blocks through $\lambda$ by $C/\lambda$, and the blocks above
it by $C2^{-j}$ via one derivative. A fixed nonzero annular block
of $a$ shifted by $\log_2\lambda$ gives the reverse inequality.
Also $e_0=O(\lambda^{-3/4})$,
$|\mathbf\Gamma|\lesssim\lambda^{-1}$, $g_{ij}=\delta_{ij}$,
$\mathbf g_{0i}=0$ and the only possibly nonzero second form
entries are $\Theta_{0i}=\Theta_{i0}=Q^{-1/2}(\partial_i a)(\lambda z)$.

Keep the coordinate fields except for the first spatial column
$$
 \widetilde Y_1=\partial_1+\lambda^{-1}\Lambda_\lambda(z)
          (z^2\partial_1-z^1\partial_2),\qquad
 \Lambda_\lambda(z)=-\tfrac12\chi(z)\log(\lambda^{-2}+|z|^2)
$$
with $\chi$ smooth compactly supported and one near zero.
All columns are independent of $\tau$ in these coordinates.
The frame is uniformly invertible since
$|z|(|\Lambda_\lambda|+|\partial_z\Lambda_\lambda|)\lesssim1$.
The bare rotation has skew derivative. Thus the deformation of
every column and the full derivative of the time column cost
$O(\lambda^{-1})$ on the slice. But on the slope support
$\mathbf D_2\widetilde Y_1^1=\lambda^{-1}\log\lambda+O(\lambda^{-1})$.
The remaining components of $\mathbf D_2\widetilde Y_1$ and
$\mathbf D_0\widetilde Y_1$ cost $O(\lambda^{-1})$ there.
Consequently for $G=\Theta(\cdot,\widetilde Y_1)$, Codazzi gives
$$
 (dG)_{20}=\lambda^{-1}\log\lambda\,\Theta_{01}
                         +O(\lambda^{-1}|\Theta|),\qquad
 \|dG\|_2\gtrsim B^2\log\lambda\,\|\Theta\|_2 . \tag{T6}
$$
The fixed profile has $\|\Theta_{01}\|_2\simeq_a\|\Theta\|_2$.
This defeats the individual curl estimate under deformation
control alone. The actual frame of (R10) has the stronger hypothesis
used in (C5). No assertion about cancellation in a summed stress
current follows from (T6).
