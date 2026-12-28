# M0-04 · Signed products of flat Hessians

24 December 2026 · [Card](M0.md) · [Scalar dispersion](L5.md)
· [Conventions](../notes/notation.md)

**(M0.2) fails.** Two fixed transverse velocity caps suffice for
each of the four choices of signs. At $d=|I|=\lambda^{-1/3}$ the
operator norm is at least $c\lambda\sqrt{\log\lambda}$. The
fourth power of the relative angle survives the cap sum, but
is of order one in this example. The time sum responsible for the
lower bound is harmonic. This is a lower bound on the loss. Its
optimal order is left open.

## Flat model and mixed Hölder

Use the same graph slices in the normalized chart $y=C_p X$,
$|p|\le A_1$, $Q_p\ge q_1>0$, renamed $(t,x)$. Set the background
perturbation to zero, so $\mathbf g=m$, $T=\partial_t$, $n=1$,
$dV_{\mathbf g}=dt\,dx$. Test free waves on this plane. Use $0<d\le1$,
arbitrary time origin and either time direction. Write
$\mu=\mu_l\le\lambda=\mu_j$ for spatial input scales, with support
in $[\mu/2,2\mu]$ in radius and similarly for $\lambda$, allowing
the whole ball of radius two at index zero. Output projections, when
specified, act on the product. Put
$$
 A=\partial^2 f_1,\quad B_*=\partial^2 f_2,\qquad
 \mathcal C_{\mu,\lambda}(d)=
 \sup\frac{\|A:_m B_*\|_{L^1_I L^3_x}}
 {\|A\|_{L^\infty_I L^2_x}\|B_*\|_{L^\infty_I L^2_x}} .
$$
Take nonzero denominators and positive Euclidean component norms,
including the time row and column. The numerator contracts both
slots with $m^{-1}$, bilinearly. Lower bounds below work on prescribed
single signs with complex data. For real waves expand into real and
imaginary parts and use the triangle inequality on the four products.
The costs change by at most a fixed factor. Polarization also precludes
a uniform diagonal estimate on real waves in the same input annulus.

For one sign $\epsilon$ and $\xi=\epsilon\rho v$, $|v|=1$, use
$u_v=x\cdot v-t$, $\ell_v=(-1,v)$, $L_v=m^{-1}\ell_v=T+v$.
Thus $v$ is the velocity, equal to $\epsilon\omega$ in M0.C.
With the unitary convention the Hessian is
$$
 A_a(t,x)=-(2\pi)^{-3/2}\int
 e^{\mathrm i\epsilon\rho u_v}\ell_v\otimes\ell_v\, a(\xi)\,d\xi,
 \qquad a(\xi)=\rho^2\widehat f_{1,\epsilon}(0,\xi),\qquad
 d\xi=\rho^2\,d\rho\,dv .                                      \tag{1}
$$
The Hessian norm on each slice is $2\|a\|_2$. The two tensor
columns at the same spatial frequency are Euclidean orthogonal since
$(1,v)\cdot(1,-v)=0$. All upper bounds therefore add over signs.
One can first cut off away from the origin, then pass by $L^2$
density for the ball.

Below $p$ in a norm exponent denotes time integrability. Write
$m_p(z)=\min(1,z^{1/p})$ and use $2<p<\infty$,
$1/p+1/r=1/2$. The scalar estimates for each component, divided
by its input Hessian energy, are
$$
 L^p_I L^r_x:\quad C_p\mu^{2/p}m_p(\mu d),\qquad
 L^2_I L^\infty_x:\quad C\mu\sqrt{\log(1+\mu d)} .              \tag{2}
$$
For clarity, multiply the data by the tensor component first and
extend by a smooth radial ball cutoff equal to one on the support.
The same-sign product of the extension and its adjoint at lag $s$
has $L^1_x\to L^\infty_x$ cost $C\mu^3/(1+\mu |s|)$. Indeed for
$|x-y|\ge |s|/2$ integrate the sphere to get $4\pi\sin z/z$ at
$z=\rho|x-y|$. Otherwise integrate by parts once in radius. Use
volume for $\mu|s|\le1$. Integrating in $s$ gives the second estimate
by duality, norming the spatial supremum by averages near a countable
dense set and finite measurable selections. For the first, interpolation
with the Plancherel bound gives $L^{r'}_x\to L^r_x$ cost
$C\mu^{4/p}|s|^{-2/p}$. Here the interpolation follows by the
three-lines inequality applied to the bilinear pairing of simple
unit $L^{r'}$ tests, preserving their phases and raising their moduli
to $r'(1+z)/2$ at complex parameter $z$, evaluated at $2/p$.

In time split the convolution of $|s|^{-2/p}$ with $|w|$ at radius
$R$. Dyadic summation inside and Hölder outside give
$C_p(R^{1-2/p}\mathcal M w+R^{-1/p}\|w\|_{p'})$ with $\mathcal M$
the centered interval maximal function. Balance at
$R=(\|w\|_{p'}/\mathcal M w)^{p'}$ to get $L^p$ cost
$C_p\|w\|_{p'}$. Indeed $|\{\mathcal M w>a\}|\lesssim
a^{-1}\int_{|w|>a/2}|w|$ by selecting disjoint intervals in
decreasing length from a finite cover of a compact subset and
tripling them. Integration in $a$ gives the strong $L^{p'}$ bound.
This proves (2) by the adjoint argument, with the short-time
improvement from spatial Bernstein and energy.

Mixed Hölder with $(3,6)$ twice, then with $(4,4)$ on the high
input and $(12/5,12)$ on the low input, gives respectively
$$
 \mathcal C_{\mu,\lambda}(d)\lesssim
 d^{1/3}(\mu\lambda)^{2/3} m_3(\mu d)m_3(\lambda d),\qquad
 \mathcal C_{\mu,\lambda}(d)\lesssim
 d^{1/3}\lambda^{1/2}\mu^{5/6}.                                \tag{3}
$$
On the diagonal the first cost is $\lambda^{11/9}$ at the maximal
old length. For **one free evolution on all of $J$** the second
bound gives a summable kernel $(\mu/\lambda)^{1/6}$ on the energies
weighted by frequency to power $2/3$. Sum each displacement by
Cauchy–Schwarz and then the geometric series, including the ball.

Using $(6,3)$ on the high input and $(2,\infty)$ on the low gives
$$
 \mathcal C_{\mu,\lambda}(d)\lesssim
 \lambda^{1/3}\mu^{2/3}m_6(\lambda d)
 (\mu d)^{1/3}\sqrt{\log(1+\mu d)}.                            \tag{4}
$$
For $\mu d\le1$ this is sharp. Use a low input on a small fixed
fraction of its annulus, volume comparable to $\mu^3$. Use a high
input along a perpendicular velocity $w$ with radial width
$c\lambda$ and aperture $c\min(1,(\lambda d)^{-1/2})$. Its volume
is comparable to $V=\lambda^3\min(1,(\lambda d)^{-1})$. Take
nonnegative constant $L^2$-normalized profiles on these sets.
For $0\le t\le c d$, restrict $x-tw$ to longitudinal size
$c/\lambda$ and transverse size $c\max(1,\sqrt{\lambda d})/\lambda$.
The two phases have small absolute value by (1), since the high
time error costs $\lambda t$ times aperture squared. The product
symbol $(1-v\cdot w')^2$ for input velocities $v,w'$ is uniformly
positive. The product has size $\gtrsim\mu^{3/2}V^{1/2}$ on volume
$\simeq V^{-1}$. Its mixed norm is at least
$c' d\mu^{3/2}V^{1/6}$, as claimed. One may use a subannulus
of the input ball.

## A cap, the second input flux and the angular sum

For the first input in a velocity cap $\kappa$ of aperture
$0<\alpha\le1$, the radial profile in (1) is
$G_v(r)=\int e^{\mathrm i\epsilon\rho r}a(\epsilon\rho v)
\rho^2\,d\rho$. Radial Plancherel gives
$$
 \int_\kappa\|G_v\|_2^2\,dv
 =2\pi\int_\kappa\int |a(\epsilon\rho v)|^2\rho^4\,d\rho\,dv
 \lesssim\mu^2\|a\|_2^2 .
$$
The pairing uses $B_*(L_v,L_v)$. Coarea on $u_v=r$ is
$dt\,dx=dr\,dt\,d^2y$, $x=(r+t)v+y$, $y\perp v$, with $n=b=1$.
For the second input of sign $\epsilon'$ with profile $a'$,
$\eta=\epsilon'|\eta|w$, the exact plane flux is
$$
 \int |B_*(L_v,L_v)(t,(r+t)v+y)|^2\,dt\,d^2y
 =\int (1-v\cdot w)^3|a'(\eta)|^2\,d\eta .                    \tag{5}
$$
In fact $\eta\mapsto(\eta\cdot v-\epsilon'|\eta|,\eta_\perp)$
has Jacobian $1-v\cdot w$ and is injective off a null set by
monotonicity along $v$. The contraction gives power four before
division. This proves (5) by Plancherel over the entire sheet,
uniformly in $r$. Restricting time can only decrease the left side.

Minkowski, coarea and $|\kappa|^{1/2}\lesssim\alpha$ now give
$$
 \|A_a:_m B_*\|_{L^2_{t,x}}
 \lesssim\mu\alpha\|a\|_2
 \sup_{v\in\kappa,r}\|B_*(L_v,L_v)\|_{L^2(u_v=r)} .
$$
For two such caps at velocity separation $\lesssim\theta$ the
cost is $C\mu\alpha\theta^3\|a\|_2\|a'\|_2$. Reversing the
representation requires the flux of **$A_a(L_w,L_w)$** along
$u_w=r$ and gives $\lambda$ in place of $\mu$. No thickening
or amplitude derivatives occur for (1).

Partition velocity pairs by dyadic distance $\theta\lesssim1$,
with the top scale including antipodal pairs. One explicit rectangle
partition uses nested ambient dyadic cubes of side $\alpha$ meeting
the sphere. Stop on the first pair with cube distance at least
$4\alpha$, starting at side four and bisecting both factors.
Except on the diagonal every pair stops, with $\theta\simeq\alpha$
and bounded partner count by the preceding failed test. At each
scale disjoint input supports and Cauchy–Schwarz therefore give
$C\mu\theta^4\|a\|_2\|a'\|_2$ in $L^2_{t,x}$. No output
orthogonality is needed. The same angular sum multiplies (3)–(4)
by $\theta^4$ per scale. Indeed on each rectangle expand
$|v-w|^4/4$ about a common center as a fixed finite sum of products
of bounded input multipliers times $\theta^4$. The bounds (2) apply
to each multiplied input. These absolutely summable estimates
identify the product by finite frequency volume and dominated
convergence in the Fourier integrals.

For a check at small angle use $\mu=\lambda$ and two velocity caps
of aperture $c\theta$ with center distance $\theta$, full fixed
fractional radial widths and constant normalized profiles. On
$0\le t\le c/(\lambda\theta^2)$, take $x-tv_0$ of longitudinal
size $c/\lambda$ and transverse size $c/(\lambda\theta)$ relative
to the first center $v_0$. Both phases are small since
$1-v_0\cdot v=O(\theta^2)$ on both caps. The signed product has
size $\gtrsim\lambda^3\theta^6$ there by (1), attaining
$\lambda\theta^4$ in $L^2_{t,x}$ and $\lambda\theta^{10/3}$ in
$L^1_tL^3_x$ up to constants. This fits the old interval when
$\theta\ge\lambda^{-1/3}$. Exactly equal velocities give zero
symbol, for either choice of oscillatory signs.

At output $\lesssim\lambda$, Bernstein and time Cauchy–Schwarz
give only $C\mu\sqrt{\lambda d}$ from this flux sum. There is no
small angle for a fixed transverse rectangle.

For a spatial output $P_k$ at $M=\mu_k\ll\lambda$, necessarily
$\mu\simeq\lambda$ by spatial support. Put $r=M/\lambda$ and
$s_*=1$ for equal signs, $s_*=r^4$ for opposite signs. The projected
version $\mathcal C^{P_k}$, restricted to the specified single
sign on each input, satisfies
$$
 \mathcal C_{\mu,\lambda}^{P_k}(d)\lesssim
 s_* M^2 d,\qquad
 \mathcal C_{\mu,\lambda}^{P_k}(d)\lesssim
 \begin{cases}
 M\sqrt{Md} & \epsilon=\epsilon',\\
 \lambda r^4\sqrt{Md} & \epsilon=-\epsilon'.
 \end{cases}                                                 \tag{6}
$$
Indeed the first estimate uses the $L^1_x\to L^3_x$ output kernel
and input energies. Opposite signs force $|v-w|\lesssim r$, so
use the rectangle expansion and sum $\theta^4$ up to $Cr$ in
that estimate and in the flux estimate. For equal signs, velocities
are nearly antipodal. Partition each input into caps of aperture
$r$ with bounded overlap and bounded partner count across the
antipode. In the cap flux bound use $\alpha=r$, $\theta\simeq1$,
giving $C\lambda r$ after summation. Output Bernstein costs
$M^{1/2}$ and integration costs $d^{1/2}$. All estimates include
$P_0$. They hold also for a smooth output ball at $M$.

## A lower bound from translated pulses

Here is a test of the signed operator itself. Use units of the
lower frequency $\mu$, so the frequencies are $1$ and
$R_*=\lambda/\mu$, and the time length is $D_*=\mu d$. Restoring
units multiplies the quotient by $\mu$, since the energy preserving
rescaling of a Hessian is $\mu^{3/2}A(\mu t,\mu x)$. Let $\Pi$
be the identity or a spatial Fourier multiplier on the product,
in the rescaled variables. Take the first profile supported in
$$
 \Omega=\{\xi=\epsilon\rho v:\ \rho\in\mathcal R,\ v\in\Gamma\},
 \qquad \mathcal R\subset[1/2,2]\ \text{an interval of length }a_0>0 .
$$
Take a single second wave with Hessian $B_0$ from (1), profile
$a'$ of norm one, and a compactly supported test $\psi$ of
$L^\infty_t L^{3/2}_x$ norm at most one. Write
$$
 \begin{aligned}
 \int\psi\,\Pi(A_a:_m B_0)\,dt\,dx&=\int_\Omega a(\xi) W(\xi)\,d\xi,\\
 W(\xi)&=(2\pi)^{-3}\int a'(\eta)(1-v\cdot w)^2
 \Pi(\xi+\eta)
 \int\psi(t,x)e^{\mathrm i(x\cdot(\xi+\eta)
 -t(\epsilon\rho+\epsilon'|\eta|))}\,dt\,dx\,d\eta .
 \end{aligned}                                                \tag{7}
$$
Denote the symbol by the same $\Pi$. This pairing uses no complex
conjugation. Assume $|W|\ge W_0>0$ on $\Omega$.

Choose $h\ge H/a_0$ with $H$ a sufficiently large absolute constant,
and $\psi$ supported in $|t|\le h/4$. Take
$m_0=\lfloor D_*/h\rfloor-1\ge2$ and centers
$z_i=(ih,X_i)$, $1\le i\le m_0$. Translate both $B_0$ and
$\psi$ by each $z_i$, obtaining $B_i,\psi_i$. With independent
uniform signs $\delta_i$, use
$$
 B_* = m_0^{-1/2}\sum_i\delta_i B_i,\qquad
 \psi_*=\sum_i\delta_i\psi_i .
$$
The test norm stays at most one by disjoint time supports inside
$[0,D_*]$. The expected squared second Hessian energy is four
by orthogonality in the signs and constancy of the slice norm.
For fixed $a$ the expected pairing contains exactly the terms
$B_i,\psi_i$ by the same sign average. Thus the rescaled product
operator norm dominates, up to an absolute constant,
$$
 \sup_{\|a\|_2=1}\left|\int_\Omega a(\xi) W(\xi)
 \frac{\sum_i e^{\mathrm i(\xi\cdot X_i-\epsilon\rho ih)}}{\sqrt{m_0}}
 \,d\xi\right|
 \ge W_0\left(\int_\Omega
 \frac{|\sum_i e^{\mathrm i(\xi\cdot X_i-\epsilon\rho ih)}|^2}{m_0}
 \,d\xi\right)^{1/2}.                                        \tag{8}
$$
The supremum is taken after the sign average. This step keeps the
signed symbol inside $W$ and requires no control of overlaps
between different pulses.

Use a simple symmetric random walk $S_i$ with independent steps
$\pm1$, and one independent uniform spatial rotation $U$. For
orthogonal unit vectors $e,e'$ set
$X_i=U(ih e+\delta\sqrt h\, S_i e')$ with small fixed $\delta>0$.
For $i>k$, write $m_1=i-k$, $\tau=hm_1$, $Z=S_i-S_k$,
$R=(\tau^2+\delta^2 h Z^2)^{1/2}$. The real part of the
corresponding phase difference exponential, averaged over rotations,
is independent of $v$ and the sign. It equals
$$
 \cos(\rho\tau)\frac{\sin(\rho R)}{\rho R}
 =\frac{\sin(\rho(R-\tau))+\sin(\rho(R+\tau))}{2\rho R}.
$$
This uses the uniform sphere law of the rotated difference at
fixed length. Since $\tau\le R\le2\tau$,
$R-\tau=\delta^2 hZ^2/(R+\tau)$,
$\mathbb E Z^2=m_1$ and $\mathbb E Z^4\le3m_1^2$, the first
term has mean at least $(c\delta^2-C\delta^4)/\tau$ by
$\sin x\ge x-Cx^2$ for $x\ge0$. The second term integrated
against $\rho^2\,d\rho$ on $\mathcal R$ costs $C/\tau^2$ by
one integration by parts. Choose $\delta$ small, then $H$ large.
The mean cross term integrated on $\Omega$ is at least
$c|\Omega|/\tau$. The diagonal contributes $|\Omega|$ after
normalization, and
$m_0^{-1}\sum_{m_1=1}^{m_0-1}(m_0-m_1)/m_1\gtrsim\log m_0$.
Some deterministic centers therefore give the lower bound
$$
 c W_0 |\Omega|^{1/2}
 \big(1+h^{-1}\log m_0\big)^{1/2}                             \tag{9}
$$
in rescaled units. All sums are finite. Supremizing profiles
in (8) can be approximated in $L^2$ by smooth profiles inside
the stated open supports by (3), also after a smooth projection.
Thus the test allows smooth spatially rapidly decaying waves.

## Transverse and low output tests

Take $\mathcal R$ a fixed small interval around one, $\Gamma$
a fixed small cap about $e$ and $\Pi=1$. For the second input use
velocities $w$ in a cap of aperture $c R_*^{-1/2}$ about $e'$,
radius in $R_*\mathcal R$, and a normalized nonnegative constant
profile. Its Fourier volume is comparable to $R_*^2$. For $\psi$
take a positive constant times $R_*^{4/3}$ on
$$
 |t|\le c,\qquad |x\cdot e'-t|\le c/R_*,\qquad
 |x-(x\cdot e')e'|\le c/\sqrt{R_*}.
$$
The spatial volume is comparable to $R_*^{-2}$, so the constant
can be chosen independently of $R_*$. The phase from the second
input is small since the transverse term is $O(c^2)$ and the
longitudinal and velocity errors are $O(c+c^3)$. The phase from
the first input is $O(c)$. Both signs are allowed. The real part
in (7) gives $W_0\gtrsim R_*^{1/3}$ from the measure, test size,
profile integral $\simeq R_*$ and the transverse symbol.
With $h$ fixed in (9), restoration of units gives
$$
 \boxed{\displaystyle
 \mathcal C_{\mu,\lambda}(d)\gtrsim
 \lambda^{1/3}\mu^{2/3}\sqrt{\log(1+\mu d)}
 \quad\text{for }\mu d\ge1 .}                                 \tag{10}
$$
For bounded $\mu d\ge1$, use the short packet in (4) on a
subinterval of length $1/\mu$. The high output satisfies
$|\xi+\eta|\simeq R_*$ in scaled units. At $\mu=\lambda$ one
can also insert a single $P_j$ by taking the two radii near
$1/\sqrt{2}$, so the output multiplier is positive near radius
one by the cutoff convention. A time translation fits any interval.
Time reversal interchanges both signs. Consecutive centers of the
long test have spatial distance $\sqrt{h^2+\delta^2 h}>h$,
so a causal observation curve cannot pass through them all.

To test actual low output take $\mu=\lambda$, $M=2^k\ll\lambda$,
$r=M/\lambda$, and $\Pi(\zeta)=\chi(\zeta/r)-\chi(2\zeta/r)$
for $k\ge1$. Use the two unit spatial frequency centers
$$
 \xi_0=(\sqrt{1-r^2/4},r/2,0),\qquad
 \eta_0=(-\sqrt{1-r^2/4},r/2,0).
$$
Their sum has length $r$. Use radius intervals of length $c r$
centered at one and velocity caps of aperture $c r$ about
$\epsilon\xi_0,\epsilon'\eta_0$, with the second profile
normalized constant. The multiplier is bounded below by $1/2$
on all sums by continuity, including for $P_0$ using just
$\chi(\zeta/r)$. The symbol is comparable to $s_*$ from (6).
Take the test of size $c' r^2$ on $|x|,|t|\le c/r$, multiplied
by
$\exp(-\mathrm i(x\cdot(\xi_0+\eta_0)-t(\epsilon+\epsilon')))$.
The residual phase is small uniformly. Equation (7) gives
$W_0\gtrsim s_* r^{-1/2}$ since the test mass in absolute
value is comparable to $r^{-2}$ and the second profile integral
to $r^{3/2}$. Now $|\Omega|\simeq r^3$, $h\simeq 1/r$ and (9)
gives, for $Md$ sufficiently large,
$$
 \mathcal C_{\lambda,\lambda}^{P_k}(d)\gtrsim
 s_* M\big(1+r\log(1+Md)\big)^{1/2}.                         \tag{11}
$$
For $Md\le1$ restrict the cell to duration $c\lambda d$ in
scaled time and use a single pair. This gives $s_* M^2d$ in
physical units by the same test, matching (6) and covering the
unit output ball. For bounded $Md\ge1$ restrict to $d'=1/M$.
Thus even a low output with $r$ tending to zero sufficiently
slowly can retain a loss. For example, at $d=\lambda^{-1/3}$
take dyadic $r\simeq(\log\lambda)^{-1/12}$. The lower bound
divided by $\lambda$ grows at least as
$r^{11/2}\sqrt{\log\lambda}$ for either sign choice.

## What the old interval count would imply

Use the conditional lengths $d\lesssim\lambda^{-1/3}$ and at
most $C\lambda^{1/3}$ intervals of [M0](M0.md). Suppose an
independent flat comparison on each such interval costs input
energies $D_j,D_l$ there. The old coefficients are
$c_j=\mu_j^{2/3}D_j$, bounded in $\ell^2$ by [L0-04 (8)](L0-04-result.md)
at $\gamma=2/3$, $\theta=1$. On the diagonal (3) would give
$C\lambda^{2/9}c_j^2$. Even the best constant in the **individual**
signed estimate costs at least $c\sqrt{\log\lambda}\,c_j^2$
after multiplication by the maximal interval count at the old
length. This cost is attainable for independently repeated inputs,
for example at $\lambda=2^{3m}$ partitioning a unit interval.
The first failed line is precisely (M0.2), before any transfer.

For $\mu\le\lambda^{1/3}$ the pairwise sum using (4) has kernel
at most $C(\mu/\lambda^{1/3})^{5/6}$ on $c_l c_j$, summable in
both indices by geometric series. For $\mu\ge\lambda^{1/3}$
the independent pairwise count at maximal length would require
at least $c\sqrt{\log(1+\mu/\lambda^{1/3})}$ by (10), even for
$\mu=\lambda^{1/2}$. This last count lets the lower frequency
restart at the higher frequency cuts. Keeping separate grids can
improve the off-diagonal estimate. For example (2) on each scale's
own intervals, if available with these energies, gives the kernel
$$
 \lambda^{1/3+1/18-2/3}
 \mu^{1+1/6-2/3}\sqrt{\log(1+\mu)}
 =\lambda^{-5/18}\mu^{1/2}\sqrt{\log(1+\mu)}
$$
by $(6,3)$ and $(2,\infty)$, summing sixth and second powers
before time Hölder on $J$. This decays for $\mu\le\lambda^a$
with fixed $a<5/9$, including the input ball. For the output
ball (6) costs at most $C\lambda^{-4/3}$ on comparable weighted
inputs after adding lengths. The diagonal transverse test already
rules out a uniform summable kernel for the unrestricted independent
interval argument.

The global flat bound in (3) uses a common evolution and remains
valid. For a graph an exact optical representation of a Hessian
principal term $du\otimes du$ would require the other field in
the slot $b^{-2}\Theta(L,L)$, since $L'=\mathbf g^{-1}du=b^{-1}L$.
Squaring in coarea uses $nb\,dt\,d\mu_\gamma\,du$ and hence
$nb^{-3}|\Theta(L,L)|^2$ on the levels. The reversed representation
needs the first field on the second phase's sheets. This identifies
the principal slots alone. Neither (5) nor its angular powers
have been transferred to the corrected phases or Codazzi fields.
No inference here settles (M0.1), (M0.3), the positive slope
sum, or a bootstrap on a single exact graph.

## Local versions

The lower test uses the random displacement idea of M0-03.
The rotation average and pulse test above are direct calculations.
No paper estimate or open scalar assertion is used.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [M0](M0.md) | Setting, A (M0.2), C | BABAB7C2EDEA |
| [L5](L5.md) | B–C, conventions for signs | AF32E02D13A1 |
| [Conventions](../notes/notation.md) | Plane, frames, spatial blocks | F19C3033D2F3 |
| [L0-04](L0-04-result.md) | (8) | D3AA92EC7352 |
| [M0-03](M0-03-result.md) | Flat sampling (3)–(5) | 10908E1049C2 |
| [Parent conventions](../../notes/notation.md) | Optical functions, flux and localization | CC6E497A2751 |
| [Parent energy note](../../notes/energy.md) | M1, cap normalization question | A666B27E3CDD |
