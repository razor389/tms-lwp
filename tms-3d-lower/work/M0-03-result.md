# M0-03 · Speed of observation and the slope logarithm

24 December 2026 · [M0.B](M0.md) · [Conventions](../notes/notation.md)
· [Independent calculation](M0-01-slope.md) · [Referee](M0-02-audit.md)

## Conclusion and quantifiers

The logarithm is necessary in a uniform **one-interval** slope
estimate even on smooth exact graphs. There is a distinction between
observing along a causal curve and taking the spatial supremum.
We give the dependence on observation speed in a class of small
annular data. The class is sufficient to disprove a proposed removal
of the logarithm. It leaves the full mass question of M0.B open.

Use the normalized coordinates $y=C_p X$, renamed $(t,x)$ on
the physical slices, $|p|\le A_1$, $Q_p\ge q_1>0$,
$\ell=C_p^{-T}p$. Use $dt,dx$, $d\xi=\rho^2d\rho\,d\omega$,
unitary Fourier transform, positive component norms. Let
$I=[0,d]$, $0<d\le1$, $\lambda=2^j\ge2$, $L_0=\lambda d$.
Translation of the time origin and observation in either direction
are allowed. Distinguish $L_0$ here from the null generator and $T$
from elapsed time. Take real compatible slope data
$q(0)=(\partial_t F(0),\partial_x F(0))$ supported in
$\lambda/2\le|\xi|\le2\lambda$. Set
$$
 h_0=\lambda^{5/3}\|q(0)\|_2,\qquad
 a_0=\lambda^{3/2}\|q(0)\|_2=\lambda^{-1/6}h_0,\qquad
 h_0\le c_*,\quad a_0(1+L_0)\le c_* .                     \tag{1}
$$
Here $c_*$ is a sufficiently small constant. We construct exact
smooth timelike minimal graphs, $q=dF\in C(I,H^\infty)$,
$Q(p+C_p^Tq)\ge Q_p/2$, $E=\sup_I\|q(t)\|_{H^{5/3}}\lesssim h_0$.
We use no Cauchy theorem at this order.

Write $H=H_{2/3}(I)$, with the separate time suprema of
[L0.B](L0.md), and $c_j$ as in M0. For $0\le v\le1$ put
$$
 \begin{aligned}
 N_v(q)&=\sup_{\operatorname{Lip} X\le1+v}
       \lambda^{1/2}\|(P_j q)(t,X(t))\|_{L^2_I},\\
 N_\infty(q)&=\lambda^{1/2}\|P_j q\|_{L^2_I L^\infty_x},\qquad
 W_v(L_0)=\big(\min(1,L_0)+\log(1+v L_0)\big)^{1/2}.
 \end{aligned}
$$
Here $v$ is a scalar speed allowance, $X$ a spatial observation path
in the normalized chart. Across the data of each prescribed size
$h_0>0$ in (1), the corresponding smooth solutions satisfy
$$
 \begin{aligned}
 H&\simeq c_j\simeq h_0,\qquad
 \sup N_v(q)\simeq a_0 W_v(L_0),\\
 \sup N_\infty(q)&\simeq\sup\mathcal I(I)^{1/2}
       \simeq a_0\sqrt{\log(1+L_0)} .                            \tag{2}
 \end{aligned}
$$
Each supremum in (2) is over the data, allowing different choices
for different speeds. For observations restricted to future causal
curves of the **exact** $\mathbf g_q$, the corresponding supremum is
comparable to $a_0\sqrt{\min(1,L_0)}$. All constants are uniform
in (1), the plane family and speed, with dependence on plane bounds
and fixed cutoffs. The same estimates on flat linear slopes hold
without (1)'s smallness. On flat space the causal curves have
$\operatorname{Lip} X\le1$.

## Flat sampling and positivity

First rescale $s=\lambda t$, $y=\lambda x$. For a unit-scale
half-wave with one sign and radial profile $\beta$ consider
$$
 Uf(s,y)=(2\pi)^{-3/2}\int e^{\mathrm i(y\cdot\zeta-s|\zeta|)}
                       \beta(|\zeta|) f(\zeta)\,d\zeta .
$$
Sample at $y=Y(s)$ on $[0,L_0]$. The squared adjoint norm on a
time test is the quadratic form of the sampled kernel. For
$\tau=|s-s'|$, $R=|Y(s)-Y(s')|$ its real part is
$$
 \operatorname{Re}K_\beta=
 \frac{H_\beta(R+\tau)+H_\beta(R-\tau)}{4\pi^2 R},\qquad
 H_\beta(z)=\int_0^\infty r|\beta(r)|^2\sin(rz)\,dr .             \tag{3}
$$
Indeed integration on $\mathbb S^2$ gives $4\pi\sin(rR)/(rR)$.
Take the continuous limit at $R=0$. Reversing the sign of the
half-wave preserves (3).

For upper bounds take $\beta(r)=e^{-r/2}$. All annular inputs can
be divided by this profile at fixed cost. Fubini for time tests
holds since $\beta\in L^2(\mathbb R^3)$ and time is finite.
Now $H_\beta(z)=2z/(1+z^2)^2$ by direct integration. For
$\tau\ge2$ there are three cases.

* If $0\le R\le\tau/2$, then $H_\beta$ decreases on
  $[\tau/2,\infty)$, so $\operatorname{Re}K_\beta\le0$.
* For $\tau/2<R\le\tau$ the second sine integral is nonpositive
  and the first divided by $R$ costs $C\tau^{-4}$.
* For $R>\tau$ the additional cost is at most
  $C\min(1,R-\tau)/\tau$. If $\operatorname{Lip}Y\le1+v$ this
  is bounded by $C\min(1/\tau,v)$.

For $\tau<2$ use the volume bound. On nonnegative time tests the
imaginary part cancels by Hermitian symmetry, so only this **upper**
bound enters the quadratic form. Both Schur integrals cost at most
$C W_v(L_0)^2$, integrating $\min(1/\tau,v)$ on $[2,L_0]$ if
nonempty. For unrestricted measurable paths use $v=1$ in the cost.
Split an arbitrary complex test into the positive and negative parts
of its real and imaginary parts. Apply the triangle inequality to the
four adjoint images before squaring. By duality,
$$
 \|Uf(s,Y(s))\|_{L^2_s}\lesssim W_v(L_0)\|f\|_2 .               \tag{4}
$$
For the unrestricted bound take maxima of the absolute value over
successive finite sets dense in the limit, choosing the least
maximizer measurably. Continuity in space and monotone convergence
give $L^2_sL^\infty_y$ with cost $C W_1(L_0)$.

## A cap and a family of paths

For lower bounds take nonzero smooth real radial $\beta$ supported
in a small open annulus around radius one. Since
$\pi(\zeta)=\chi(\zeta)-\chi(2\zeta)$ is one on the unit sphere,
we may suppose $\pi\ge1/2$ on this support even for a nonradial
spatial cutoff. In a smaller radial interval $|\beta|$ is bounded
below. Use a cap about the first unit vector $e$ with aperture
$\theta=c\min(1,L_0^{-1/2})$ and this radial interval. Its volume
is comparable to $\theta^2$. The unit $L^2$ input constant there
with the sign of $\beta$ yields size $\gtrsim\theta$ at $Y(s)=se$
since $s(|\zeta|-\zeta\cdot e)\lesssim L_0\theta^2$ is small.
This gives $\sqrt{\min(1,L_0)}$ in time, matching the volume bound
for a single such cap. The same test works at speed $1-\epsilon$
if $\epsilon L_0$ is sufficiently small.

Suppose $0<v\le1$. Divide time into consecutive pieces of length
$B_0=1/v$ with a possibly shorter last piece. Take independent
uniform signs $\sigma_k=\pm1$ on the pieces and use
$$
 Y(s)=(s,Z(s),0),\qquad Z(0)=0,\qquad Z'=\eta B_0^{-1/2}\sigma_k .
$$
For small fixed $\eta>0$, $\operatorname{Lip}Y\le\sqrt{1+\eta^2v}
\le1+v$. If $\tau\ge2B_0$, let $l_k$ be the lengths of intersection
of $[s,s']_*$ with these pieces in either order. Then
$\tau B_0/2\le\sum l_k^2\le\tau B_0$, since only two partial pieces
can reduce $\sum B_0 l_k$ and each costs at most $B_0^2/4$.
For $Z_*=Z(s)-Z(s')$, averaging over the finite sign choices gives
$$
 \tfrac12\eta^2\tau\le\mathbb E Z_*^2\le\eta^2\tau,\qquad
 \mathbb E Z_*^4\le3(\mathbb E Z_*^2)^2 .
$$
The last inequality follows by keeping just the even multiplicities.
Use $\tau\le R\le2\tau$, $R-\tau=Z_*^2/(R+\tau)$ and
$H_\beta(z)\ge c z-Cz^2$ for $z\ge0$, from $H_\beta'(0)>0$ and
bounded second derivative. Also $|H_\beta(R+\tau)|\lesssim\tau^{-1}$
by integration by parts. Hence
$$
 \mathbb E\operatorname{Re}K_\beta
 \ge(c'\eta^2-C'\eta^4)/\tau-C''/\tau^2\qquad(\tau\ge2B_0).      \tag{5}
$$
Choose $\eta$ small for a positive first coefficient. For
$1\le\tau\le2B_0$, use $0\le R-\tau\le\eta^2\tau/B_0$ to bound
the negative contribution by $C(\eta^2/B_0+\tau^{-2})$.
For $\tau<1$ the kernel is bounded. Test the adjoint on
$L_0^{-1/2}\mathbf1_{[0,L_0]}$. Integrating (5) with weight
$2(1-\tau/L_0)$ and including the other regions, the mean square
of the adjoint image is at least $c\log(vL_0)-C$ for $L_0\ge2B_0$.
At least one path attains that mean or more. The normalized adjoint
image gives the lower bound for large $vL_0$. The cap covers
bounded $vL_0$ and also $v=0$. With $v=1$ this saturates the
unrestricted spatial supremum bound in (4).

## Real slopes, both signs and scaling

The flat evolution of compatible data is a sum of two half-waves,
since $(\partial_t,\partial_x)$ applied to a free wave has Fourier
columns proportional to $(1,-\epsilon\zeta/|\zeta|)$ at sign
$\epsilon$ in $\exp(-\mathrm i\epsilon s|\zeta|)$. They are
orthogonal at each frequency. Thus (4) applies componentwise with
the total $L^2$ input norm. For the lower bound prescribe the
unit-scale complex time row with initial Fourier transform
$g(\zeta)=\beta(|\zeta|) f(\zeta)/\pi(\zeta)$ on its support,
zero elsewhere, and spatial rows $-\zeta g/|\zeta|$. This gives
exactly the sampled output above after $P_j$ and rescaling.
The data are compatible by inversion of $\partial_x$ away from zero.
Take the real or imaginary part with the larger observed norm.
Each has initial vector $L^2$ norm equal to $1/\sqrt2$ of the complex
norm because reality reflection interchanges the two orthogonal
columns. The symbol $\pi$ is real and even. After normalizing the
chosen data, the lower bound persists since $\|g\|_2\lesssim1$.
The other sign works by conjugation and frequency reflection.

A unit datum rescales by $a_0$ on $(s,y)=(\lambda t,\lambda x)$.
The resulting $L^2_x$ size is $a_0\lambda^{-3/2}$. Also
$\lambda^{1/2}\|\cdot\|_{L^2_t}$ becomes $\|\cdot\|_{L^2_s}$ and
the speed restriction is unchanged. Only $O(1)$ spatial blocks
meet the flat annulus, each with the same upper bound up to a
constant. Thus (2) holds in the flat model, including the full
positive sum. For $H$ and $c_j$ use the support, flat energy and
the initial lower bound by reconstruction in these neighboring
blocks. We verify the corresponding estimates for the nonlinear
evolution next.

## An exact construction with an explicit error

Write $r=5/3$. At fixed $\lambda$ use
$$
 \|z\|_{\mathscr X}=(2\pi)^{-3/2}\|\widehat z\|_1+
                          \lambda^{3/2}\|z\|_2 .
$$
It controls the spatial supremum. Fourier convolution gives the
algebra inequality by using one $L^2$ factor in the second term.
By annular support $\|q(0)\|_{\mathscr X}\le C a_0=:a_1$.
The time system in [L0-02, (E3)](L0-02-energy.md) is
$\partial_t q=\mathsf A^i(q)\partial_i q$ with symmetric constant
matrices at zero, so the linear propagator is isometric in
$\mathscr X$ and preserves support. The rational matrices near
zero have a power series with coefficient sums at most $C_1^m$
for the terms of degree $m\ge2$ including the differentiated input.
This follows by geometric expansion of their denominators,
bounded away from zero uniformly on the plane family.

Let $q^{(1)}$ be the flat solution. For $n\ge2$, integrate the
degree-$n$ products of the previous terms from zero with this
propagator. With $C_2$ large independent of (1),
$$
 \operatorname{supp}\widehat q^{(n)}\subset\{|\xi|\le2n\lambda\},\qquad
 \|q^{(n)}(t)\|_{\mathscr X}\le
      a_1\,2^{1-n}n^{-2}\exp(C_2 a_1\lambda n |t|).              \tag{6}
$$
Support follows by summing the input degrees. In a product of $m$
terms of degrees $n_i\ge1$, $\sum n_i=n$, the derivative costs
$2n\lambda$. Summing $\prod n_i^{-2}$ costs at most
$C_3^{m-1}n^{-2}$ by splitting the two-factor convolution at half
its output and iterating. Integrating the product exponential gives
a factor at most $1/(C_2 a_1\lambda n)$ times its final value.
Thus after division by the bound in (6) the contribution is at most
$$
 \frac2{C_2}\sum_{m=2}^n C_1^m(2C_3)^{m-1}a_1^{m-2}\le1
$$
for small $a_1$ and then large $C_2$. Take $c_*$ small enough in
(1) that $C_2 a_1 L_0\le(\log 2)/2$. The sum converges in every
spatial order by support and geometric decay. It solves the integral
equation by absolute summation and is smooth in time by the equation.
The spatial rows integrate to $q=dF$, using the initial height and
integrating the time component. The slope stays $O(a_0)$ uniformly,
giving the stated timelike margin.

For uniqueness here among smooth solutions in the given small slope
ball, subtract their time systems. The symmetrizer of the principal
part at $q$ is $\operatorname{diag}(1,-H_q^{ij}/H_q^{00})$ with
positive spatial block. The forcing is pointwise bounded by a
constant times the difference times the other spatial derivative.
Spatial integration by parts in the symmetrized energy costs only
bounded first derivatives of the two solutions. With zero initial
difference Gronwall gives zero. These constants may depend on
higher norms and play no part in (2).

Let $F_n$ denote the degree-$n$ nonlinear source, with $F_1=0$.
The same convolution bound **before** time integration and (6)
give, with $b_n'=2^{-n/2}$ unrelated to the block coefficients,
$$
 \|q^{(n)}\|_{L^\infty_I\mathscr X}\lesssim a_0 b_n',\qquad
 \|F_n\|_{L^\infty_I\mathscr X}\lesssim\lambda a_0^2 b_n',
 \qquad \|\partial_t q^{(n)}\|_{L^\infty_I\mathscr X}
             \lesssim n\lambda a_0 b_n' .                       \tag{7}
$$
Indeed the source bound retains the $n^{-2}$ convolution factor
and loses only one $n$ on differentiation. The last estimate adds
the constant differential operator. Thus there are no blocks with
$\mu_l>4n\lambda$ for this term. The separate suprema in its
$b_l$ cost $C n\lambda\lambda^{-3/2} a_0 b_n'$ apiece.
The square sum with weights $\mu_l^{2/3}$ costs at most
$C(n\lambda)^{5/3}\lambda^{-3/2}a_0 b_n'$ by geometric summation
down to the ball. Summing in $n$ gives $E\lesssim H\lesssim h_0$.
At time zero, reconstruction from $|l-j|\le2$ gives
$h_0\lesssim c_j$. Conversely $c_j\lesssim H$ by Cauchy–Schwarz
with decays $2^{-(j-l)/3}$ below $j$ and $2^{-2(l-j)/3}$ above.
These estimates justify the time supremum order in (2).

For the nonlinear error $z=q-q^{(1)}$, the retarded integrals have
only time-row inputs by (E3). These are sums of the two acoustic
columns off the single point $\xi=0$. In particular no transverse
stationary mode enters. Apply the rescaled (4) to each $P_l F_n(s)$,
with $s$ fixed before taking the observation norm. The estimate is
valid on a subinterval of length at most $d$ in either direction.
It holds up to the ball since division by the exponential profile
is bounded on the full rescaled support $|\zeta|\le2$. The spatially
constant frequency is a set of Fourier measure zero. Minkowski gives
$$
 \begin{aligned}
 N_v(z)&\lesssim \lambda^{3/2} W_v(L_0)
       \sum_{n\ge2}\|F_n\|_{L^1_I L^2_x}
       \lesssim a_0^2 L_0 W_v(L_0),\\
 \left(\sum_{l\ge0}\mu_l\|P_l z\|_{L^2_I L^\infty_x}^2\right)^{1/2}
 &\lesssim\sum_{n\ge2}(n\lambda)^{3/2}
       \sqrt{\log(1+4n L_0)}\,\|F_n\|_{L^1_I L^2_x}
 \lesssim a_0^2 L_0\sqrt{\log(1+L_0)} .                          \tag{8}
 \end{aligned}
$$
Here the second line uses geometric summation for $\mu_l\le4n\lambda$,
$\log(1+4n L_0)\le4n\log(1+L_0)$ and (7). The first also holds
for $N_\infty$ with $W_1$. Since $a_0 L_0$ can be taken uniformly
small, the flat lower bounds survive and the upper bounds give (2).

Finally $\mathbf g_q=m+O(a_0)$ with $T=-nH_qdt$ future. In graph
time a future causal path satisfies
$\mathbf g_q((1,\dot X),(1,\dot X))\le0$ almost everywhere. Hence
$|\dot X|\le1+C a_0$, and every path with $|\dot X|\le1-C a_0$
is causal for a sufficiently large uniform $C$. In (4), (8),
$\log(1+C a_0 L_0)\lesssim\min(1,L_0)$ by (1). For the reverse
bound use the cap test at speed $1-C a_0$, reducing $c_*$ so the
additional phase $O(a_0 L_0)$ is small. This proves the claim for
causal paths on these graphs. It does not impose a speed bound on
the location of a spatial maximum.

## Consequence for M0.B

For $d=\lambda^{-1/3}$, one may take $h_0=c\lambda^{-1/2}$ for
a sufficiently small fixed $c>0$. There are exact graphs with
$$
 \lambda^{1/2}\|P_j q\|_{L^2_I L^\infty_x}
 \gtrsim \lambda^{-1/6}\sqrt{\log\lambda}\,c_j
 \simeq \lambda^{-1/6}\sqrt{\log\lambda}\,H .                    \tag{9}
$$
The small data here satisfy even the old mass budget
$\mathcal I(I)\lesssim \lambda^{-1/3}$ by (2). For example take
$M\simeq\lambda^{2/3}$ in [L4](L4.md). Then $M(1+Md)\lesssim\lambda$,
$\mathcal J\lesssim\mathcal I(I)$ by the geometric kernel of
[L3-04](L3-04-result.md), and
$D^2+(\lambda/M)\mathcal J\lesssim h_0^2\log\lambda\to0$.
Consequently a bound by $C\lambda^{-1/6}H$ or
$C\lambda^{-1/6}c_j$ uniformly on individual intervals fails also
under small optical budgets.

Squared and summed on $\lambda^{1/3}$ intervals, the estimates
with a logarithm would allow $C(\log\lambda)c_j^2$ at this index.
Independent inputs on different intervals can attain the cost.
A single actual solution has a common Cauchy evolution. Even on
$d=1$ the family in (1) satisfies
$\mathcal I(I)\lesssim\lambda^{-1/3}\log(1+\lambda)H^2$.
Thus (9) gives no failure of
$$
 \mathcal I(J)\ \stackrel{?}{\lesssim}\ H_{2/3}(J)^2
$$
for general small exact graphs. The unresolved step is to control
the accumulation of the positive observations on the actual
intervals, with all spatial input scales present. The scalar bound
along a causal path in this calculation cannot be substituted for
the spatial supremum in that sum.

[The independent derivation](M0-01-slope.md) gives separate tests.
This note uses (1) for its nonlinear bounds. No Jacobi pairing,
general graph dispersion estimate or well-posedness claim follows.

## Inputs and comparison

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](M0.md) | B, conditional count | BABAB7C2EDEA |
| [Conventions](../notes/notation.md) | Plane and spatial blocks | F19C3033D2F3 |
| [L0](L0.md) | B, definition of the separate block suprema | 134432C285CE |
| [Slope system](L0-02-energy.md) | (E3), series method at (E15) | 69B891CCC577 |
| [Coarse coefficient](L3-04-result.md) | (1), square sum for the smaller coefficient | 47582C77F0D3 |
| [Comparison card](L4.md) | Interval hypotheses | 26B8928326BA |
| [Plane tests](../../work/A1-01-tests.md) | (T1), (T2) and sign average | 21068FEAA507 |
