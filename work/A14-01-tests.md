# A14-01 · Concentration at the lattice and sharp graph orders

21 December 2026 · [Cells](A14-01-cells.md) · [Tail](A14-01-tail.md) · [Recovery](A14-01-recovery.md) · [Result](A14-01.md)

Take the original bounded class with $A>0$, $0<q_*\le1$.
Fix $R,J_0$ first. All examples use real smooth Sobolev data
and the common exact solutions of [A13](A13-01.md).
The first two failures already concern the initial extensions.
The last tests concern the actual solution norms.

## Two failed ways to localize the increment

Let $\lambda=2^i\to\infty$, $\Lambda=R\lambda$ and
$\mu(\zeta)=\rho(\zeta)-\rho(2\zeta)$.
This symbol equals one at $|\zeta|=1$. Take real, even,
nonnegative $\chi\in C_c^\infty$ nonzero near $\pm e_1$,
supported where $\mu>1/2$ in two small balls. Use data
$$
 D_\lambda=(\varepsilon\lambda^{-5/4}\psi(\lambda x),0)
 \tag{E1}
$$
with the profiles below. Then $Q\ge1$ initially and dilation
gives $\|D_\lambda\|_{\mathcal H^s}\lesssim\varepsilon$, so
a fixed small $\varepsilon>0$ suffices. Write
$\widehat\Psi=\mu\widehat\psi$. Then
$$
 P_i\phi_0=\varepsilon\lambda^{-5/4}\Psi(\lambda x),
 \qquad G_i=(0,\varepsilon\lambda^{-1/4}
                        (\partial_x\Psi)(\lambda x)),\qquad
 h_i\asymp\varepsilon\lambda^{-7/4}.
$$

* With $\widehat\psi=-\mathrm i\zeta_1\chi(\zeta)$ the
  derivative $\partial_1\Psi(0)$ is nonzero by Fourier inversion.
  The attempted estimate
  $\|(G_i(Ra))_a\|_{\ell^2}\lesssim R^{-3/2}h_i$ fails by
  at least $\Lambda^{3/2}$ from the origin alone. This power
  suffices too by sampling the rescaled frequency ball on
  disjoint subcells. Indeed for a Schwartz kernel $K$ reproducing
  the ball of radius two, convolution with
  $\lambda^3 K(\lambda x)$ and Cauchy–Schwarz give
  $|G_i(Ra)|^2\lesssim\lambda^3\int
       (1+|\lambda x-\Lambda a|)^{-5}|G_i(x)|^2dx$.
  The lattice sum of the weights is uniformly bounded for
  $\Lambda\ge1$.
* With $\widehat\psi=\chi$ we have $\Psi(0)>0$,
  $\partial_x\Psi(0)=0$. At the central chart (C1) reads
  $H_0(z)=\varepsilon R^{-1}\lambda^{-5/4}\Psi(\Lambda z)$.
  Replacing its mean by $H_0(0)$ in the cutoff height gives
  $$
   \|\partial_z\{\eta(H_0-H_0(0))\}\|_2
       \gtrsim\varepsilon R^{-1}\lambda^{-5/4}
       \asymp \Lambda^{1/2}R^{-3/2}h_i . \tag{E2}
  $$
  Indeed on the transition of $\eta$, $|z|\ge5/2$, both
  $\Psi(\Lambda z)$ and $\Lambda(\partial_x\Psi)(\Lambda z)$
  tend uniformly to zero faster than every power. The residual
  $-H_0(0)\partial_z\eta$ has fixed positive relative norm.

The small upper bound on the point sample in (D1) is sufficient
for the timelike margin. Using that sample to pay the $L^2$
increment would give the losses above. For this specific annular
increment one may even estimate the uncentered height in the
weak norm directly, since
$\|(H_a)_a\|_{\ell^2 L^2(B_3)}\lesssim
\Lambda^{-1}R^{-3/2}h_i$ by overlap and Plancherel.
The mean subtraction in (C1) works also without a lower bound
on frequency.

## Failure of a uniform reverse for connection and slice curvature

Fix $J\ge J_0$, $n=J+2$ and nonzero real Schwartz $h$ supported
in Fourier space at $2^{J+1}<|\xi|<2^{J+2}$. Take
$D=\varepsilon(h,0)$, $\varepsilon\downarrow0$. Then $Q\ge1$
initially, $S_JD=0$, $S_nD=D$ and
$\|d_{\rm in}\|_{H^l}\asymp_{J,h,l}\varepsilon$.
By A13 (2) every fixed spatial Sobolev norm of $q,\partial q$
is $O(\varepsilon)$ uniformly in time, with $J,h$ fixed.
Since $\mathbf\Gamma=Q^{-1}q^\sharp\otimes\partial q$ in
connection matrix notation and $k_{ab}=-n(q)\mathbf\Gamma^0_{ab}$,
$$
 \|(\Delta\mathbf\Gamma,\Delta k)\|_{X_{l-1}}=O(\varepsilon^2).
 \tag{E3}
$$
Indeed through any fixed integer $m>l-1$, place a differentiated
or undifferentiated $q$ in $L^\infty$, a jet of $\partial q$
in $L^2$ and the smooth coefficients and all their needed
derivatives in $L^\infty$. Then sum the block bounds from
$C_IH^m$. This excludes a reverse linear estimate even for
the two fields together.

## Sharpness of the derivative count

Fix real Schwartz $a,b$ supported in Fourier space in $B_{1/4}$,
with $a\partial_1 b$ nonzero somewhere, and fix $c=1/2$.
Here $b$ is a scalar profile. For any real $l\ge s$ and large
$J$, set $\lambda=2^{J+2}$, $n=J+3$ and
$$
 \psi=b+\lambda^{-l-1}a\cos(\lambda x^1),\qquad
 D_\lambda=(\psi,c\partial_1\psi).
$$
By a common small scaling of $a,b$ these lie in the family
since their $\mathcal H^l$ norms are bounded by a fixed multiple
of the profile norms and
$Q=1+(1-c^2)|\partial_1\psi|^2+
          |\partial_2\psi|^2+|\partial_3\psi|^2\ge1$ at zero.
The lower cutoff retains exactly $D_{\rm low}=(b,c\partial_1 b)$,
the upper retains the full data. Thus
$\|d_{\rm in}\|_{H^l}\asymp1$ by Fourier translation. Also $P_{J+2}$
is bounded below on the oscillatory support, so the high derivative
power $2^{mi}$ in (D2) is necessary already on the initial face.

For $q=(v,W)$ the entries
$\partial_1 q_1,\Theta_{11},\mathbf\Gamma^0_{11},k_{11}$
at zero equal $C(q)\partial_{11}\psi$ with coefficients
$$
 1,\qquad Q^{-1/2},\qquad -v/Q,\qquad n(q)v/Q,
$$
respectively, by (B1) and the sign of $k$ in graph coordinates.
For each entry $F$, subtraction gives
$$
 \Delta F(0)=-\lambda^{1-l}C(q[D_{\rm low}])a\cos(\lambda x^1)
                          +O_{L^2}(\lambda^{-l}). \tag{E4}
$$
Indeed the coefficient difference is $O(\lambda^{-l})$
in $L^\infty$, and the full initial Hessian has bounded $L^2$
norm since $l>1$. When fewer than two derivatives hit the
oscillation the error has the stated order. The profile
$C(q[D_{\rm low}])a$ is Schwartz and nonzero in each case.
Pair with that profile times $\cos(\lambda x^1)$.
The squared cosine mean tends to $1/2$ after integration
against its squared profile, and the test has $H^{-r}$ norm
$O_r(\lambda^{-r})$ by Fourier translation and rapid decay.
Taking $r=l-1+\epsilon$ shows that every corresponding
$X_r$ norm costs at least $c_{l,\epsilon,a,b}\lambda^\epsilon$
for each fixed $\epsilon>0$. Thus none of the four differentiated
upper bounds admits a positive uniform gain, even for this
choice of smooth data. These examples are compatible with
[R1](A14-01-recovery.md) and the separate negative result (E3).

## A short observation window

The interval in (R2) can be reduced to $[0,2^{-J}]$ or
$[-2^{-J},0]$, since all the required times lie there and the
error estimates only decrease upon restriction. The same holds
in (R4)–(R5) and the base-order absorption. A reverse with
spatial entries alone cannot hold uniformly on shorter windows
of length $o(2^{-J})$ containing zero.

Indeed fix real Schwartz $b$ supported in Fourier space in
$B_{1/4}$ with $\partial_1 b$ nonzero. At each $J$ take
$\lambda=2^{J+2}$, $n=J+3$ and
$$
 D=\varepsilon\big(b,(\partial_1 b)\cos(\lambda x^1)\big).
$$
Here $Q\ge1$ initially, $S_J$ drops just the velocity and $S_n$
retains both entries. Thus $\|d_{\rm in}\|_{H^l}\asymp_l
\varepsilon 2^{lJ}$ with constants allowing $b$. The spatial
Hessians agree at zero, and for each fixed $J$
$$
 \|\Delta\Theta_{\rm sp}(0)\|_{H^{l-1}}
     \lesssim_{J,l}\varepsilon^3.
$$
Indeed the Hessian is $\varepsilon\partial_x^2 b$ and the
difference of $Q^{-1/2}$ is quadratic in $\varepsilon$ in every
fixed spatial $W^{m,\infty}$ by the explicit formula for $Q$.
For an interval $I'\subset I$ containing zero,
$$
 \frac{\|\Delta\Theta_{\rm sp}\|_{X_{l-1}(I')}}
      {\|d_{\rm in}\|_{H^l}}
 \ \le\ C_{J,l}\varepsilon^2+C_l |I'|\,2^J . \tag{E5}
$$
To see the second term, the time derivative of the difference
has $X_{l-1}(I)$ norm at most $C_l2^J\|d_{\rm in}\|_{H^l}$.
In (D3) use one time derivative, then up to $m-2$ spatial
derivatives with $m>l+1$. In (T2) the low and high powers
are then $l-1$ and $-(m-l-1)$ on $2^{(l+1)i}h_i$.
There are at most three input labels and $i\le J+3$.
Integrate separately on each output block and use the initial
estimate by Plancherel. For fixed $J$ this excludes a reverse
on the initial slice as $\varepsilon\downarrow0$. For growing
$J$, choose $\varepsilon_J>0$ sufficiently small to fit the
family and make the first term at most $2^{-J}$. Both terms
then tend to zero on the indicated shorter windows. This
also checks the observation scale for the extreme margin
$q_*=1$ without requiring nonzero pure velocity data there.
