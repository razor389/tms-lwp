# D14d · Tests on the initial slice

22 December 2026 · [Construction](D14-limit.md) · [Covariant energies](D14-covariant.md)

## 1. Sharp powers of the smoothing scale

All data below are compatible, smooth and small in the
$H^{4/3}$ slope norm. For these slice calculations the local
construction of D14b §§1–4 suffices. The timelike margin and
smoothness hold on a neighborhood of zero. We need no
estimate on the length of that neighborhood.

For the residual in D14b (3), let $F_0=0$ and take
$$
 F_1=R^{-3}\psi(x)\cos(\kappa R x_1),\qquad
                 \chi(\kappa e_1)=1/2,\qquad 1<\kappa<2 ,
$$
where $e_1$ here is the first Euclidean coordinate vector.
Such a $\kappa$ exists by continuity. Take a fixed nonzero
real Schwartz function $\psi$ supported in a small ball in
Fourier space. The $H^3$ slope norm is bounded. At zero,
D14b (2) gives the first spatial residual
$$
 \partial_1(J_R^2-I)J_R F_1 .
$$
On both Fourier translates the absolute multiplier is
bounded below by $cR$ for large $R$, by evenness and
continuity. Its $L^2$ output is at least $c_\psi R^{-2}$.
This also shows the failure of exactness at finite $R$.

For D14b (6) take instead $\kappa=3$, amplitude $R^{-m}$
with integer $m\ge3$, and compare $R$ with $4R$ at time
zero. One initial cutoff kills both translates, the other
keeps them. The $H^a$ difference is comparable to $R^{a-m}$
for $0\le a\le m$, with bounded $H^m$ data. These are tests
on bounded families. For one fixed smooth datum arbitrary
powers follow by raising the order in D14b (6).

## 2. A tilted plane and the coordinate energy

Can one replace $\Delta U$ in D14a (5) by $B^2$ on exact
graphs? Fix a permitted purely temporal tilt
$\ell=(\ell_0,0,0)$, $\ell_0\ne0$, for instance from
$p=(p_0,0,0)$ with $0<|p_0|<1$. In the normalized chart
write $q=(v,r)$ with $v$ scalar. At $q=0$ the expansions
of D14a (4) give
$$
\begin{aligned}
 \mathsf S&=I_3+\operatorname{diag}(2\ell_0 v,0,0)+O(|q|^2),\\
 \partial_t v&=\operatorname{div}r+
    2\ell_0(r\cdot\partial_x v-v\operatorname{div}r)
                   +O(|q|^2|\partial_x q|),\qquad
 \partial_t r=\partial_x v .
\end{aligned} \tag{1}
$$
Indeed $H_q^{0i}=\ell_0 r_i+O(|q|^2)$ and the spatial
block has no linear variation.

Let $\lambda\to\infty$, $A=\epsilon\lambda^{-1/3}$ and
$y=\lambda x$. Choose real smooth compactly supported
profiles $\tau,\psi$ with $\psi=y_1^2/2$ on a neighborhood
of $\operatorname{supp}\tau$. Take
$$
 F_1=A\tau(y),\qquad F_0=A\lambda^{-1}\psi(y) .
$$
The slope has $H^{4/3}$ norm $O(\epsilon)$ by scaling.
For any fixed integer $m\ge1$ we find
$$
 \frac{\mathcal H_m'(0)}{A^3\lambda^{2m-1}}
 =4\ell_0\sum_{|\alpha|=m}(\alpha_1-1)
                      \|\partial_y^\alpha\tau\|_2^2
       +O_m(A+\lambda^{-2}). \tag{2}
$$
Here the constants may depend on the fixed profiles and tilt.
The quadratic part integrates to zero by symmetry of the
constant system. To compute the cubic part at order $m$,
write $f=\partial_y^\alpha\tau$. On this support
$\partial_y\psi=(y_1,0)$ and $\Delta_y\psi=1$, so the term
with $\partial_y^\alpha\Delta_y\psi$ vanishes. Differentiating
the quadratic term in (1) gives
$$
 4\ell_0\int f\big(y_1\partial_1 f+(\alpha_1-1)f\big)\,dy .
$$
Integration of the transport term gives $-2\ell_0\|f\|_2^2$,
canceled by $\partial_t\mathsf S$. The cubic terms vanish
away from the support of $\tau$. The factor
$\lambda^{2m-1}$ comes from $2m+1$ derivatives and
$dx=\lambda^{-2}dy$. Lower orders lose at least two powers
of $\lambda$. The Taylor remainder costs one more $A$
by smoothness on fixed compact profiles. This proves (2).

Choose $\tau=\tau_1(y_1)\tau_2(y_2/d)$ with both factors
nonzero and $d>0$ sufficiently small for this $m$. The
$\alpha_1=0$ term dominates as $d$ decreases. Now fix $d$.
As $\mathcal H_m(0)\simeq_m A^2\lambda^{2m-2}$, this gives
$$
 \frac{|\mathcal H_m'(0)|}{\mathcal H_m(0)}
     \simeq_m A\lambda,\qquad B(0)^2\lesssim A^2\lambda .
 \tag{3}
$$
The latter follows by summing
$\|P_j q\|_\infty\lesssim A\min(1,\lambda/\mu_j)$.
Thus the replacement fails for the coordinate energy,
even at an exact smooth slice. This test concerns an
instantaneous derivative and gives no obstruction to D14c.

## 3. The curvature term at the first commutation

Now take $p=0$, $F_1=0$ and
$F_0=A\lambda^{-1}\psi(\lambda x)$ with $\psi$ smooth,
compactly supported and equal to $|y|^2/2$ on the unit disk.
At the origin $q=0$ and, writing $h=A\lambda$ here,
minimality gives $\Theta=\operatorname{diag}(2h,h,h)$.
Thus $\Theta_{\rho\sigma}\Theta^{\rho\sigma}=6h^2$.
D14c (3) gives $-6h^3$ in the $(1,1)$ entry.

For a direct sign check use Codazzi to write that entry as
$\mathbf D^\nu\mathbf D_\nu\Theta_{11}$. At the origin
$H_q=m^{-1}$, $\partial H_q=0$ and
$\partial_{11}H_q^{\mu\nu}=-2h^2\delta_1^\mu\delta_1^\nu$.
Twice differentiating minimality gives
$m^{\mu\nu}\partial_{\mu\nu}\partial_{11}F=2h^3$.
Also $m^{\mu\nu}\partial_{\mu\nu}a_q=-6h^2$, with
$\partial a_q=0$. The ordinary wave operator on $\Theta_{11}$
therefore gives $-4h^3$. The coordinate connection vanishes
at this point, but
$\partial_\mu\mathbf\Gamma^\sigma_{\nu 1}
 =\Theta_\mu{}^\sigma\Theta_{\nu 1}$. Each covariant slot
subtracts $h^3$, giving $-6h^3$ as claimed.

On $|x|\le\lambda^{-1}$ the spatial Hessian is still $h I_2$,
the mixed entries vanish and $|q|\lesssim A$. The solved
time row and $a_q=1+O(A^2)$ therefore give the same lower
bound in absolute value up to a fixed factor. It follows that
$$
 \|(\Theta_{\rho\sigma}\Theta^{\rho\sigma})\Theta\|_2
   \gtrsim A^3\lambda^2,\qquad
 B^2\|q\|_{H^2}\lesssim A^3\lambda^2 . \tag{4}
$$
Thus the cubic source before frame contraction attains
the order of D14c (5) at $m=2$. This says nothing about
cancellation after pairing with the energy current or
about a necessary regularity for well-posedness.
