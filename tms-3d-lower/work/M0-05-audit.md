# M0-05 · Independent audit of the signed Hessian tests

24 December 2026 · [M0.A and C](M0.md) · [L5](L5.md)
· [Flat calculation](M0-04-flat.md) · [Synthesis](M0-06-result.md)

## Verdict and scope

**(M0.2) is false.** Fixed transverse velocity caps already give
$\lambda\sqrt{\log\lambda}$ at $d=|I|=\lambda^{-1/3}$ with unit
Hessian energies. The first failed step is the asserted $O(\lambda)$
after the transverse products are integrated in $L^1_tL^3_x$.
The angular identity and its dyadic summation are valid. Low spatial
output need not remove the loss. The ball is harmless.

There is also a power loss for separated inputs in the proposed
count. At $\lambda=2^{9m}$, $\mu=2^{6m}$, $J=[0,1]$ and $I=[0,d]$,
there are smooth exact graphs with
$$
 \|P_j\mathcal V\|_{L^1_I L^3_x}
 \gtrsim \lambda^{-2/9}H_{2/3}(J)^2,\qquad 2^j=\lambda .       \tag{R1}
$$
In particular the proposed $\lambda^{-1/3}H_{2/3}(J)^2$ upper
bound fails also for the full signed potential. This leaves
(M0.1), the solution pairing (M0.3) and the bootstrap unresolved.

Use $y=C_p X$, renamed $(t,x)$, on the original graph slices,
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF$, $Q(p+C_p^Tq)\ge Q_p/2$.
Take $q\in C(J,H^\infty)$, $E=\sup_J\|q\|_{H^{5/3}}\le\varepsilon$,
and the separate block suprema of [L0.B](L0.md). The examples can
have $\mathcal I(J)$ arbitrarily small. Mixed norms use $dt,dx$,
positive component norms on inputs and the signed contraction on
outputs. Constants in (R1) are uniform in the plane, levels and
higher graph norms for fixed cutoffs. All flat tests allow either
time face by translation and reflection, with signs interchanged
under reflection.

I tested a moving observation paired with translated pulses and
the separated scales before reading the drafts. Below I use
the dual test of M0-04 for a separate calculation at comparable
scales. The separated construction uses direct pointwise bounds.

## Upper bounds, signs and flux in M0-04 (1)–(6)

In the plane chart $\mathbf g=m$, $n=1$. At spatial frequency
$\xi=\epsilon\rho v$ the real phase is $\epsilon\rho(x\cdot v-t)$,
$|v|=1$, $\epsilon=\pm1$. In the Fourier integral with measure
$(2\pi)^{-3/2}\rho^2d\rho\,dv$ the Hessian multiplier on
$a(\xi)=\rho^2\widehat f_\epsilon(0,\xi)$ is
$-(-1,v)^{\otimes2}$. Its Euclidean norm is two and the two
columns at fixed $\xi$ are orthogonal. Their Lorentzian product
at velocities $v,w$ is $(1-v\cdot w)^2=|v-w|^4/4$.
Changing a sign while keeping its velocity requires reflecting its
spatial frequency. Real and imaginary parts have no larger energy,
and a complex lower bound gives a real pair by expansion into four
products. For affine heights the potential vanishes, as it does
for a single rank-one null profile on the plane.

Here is my check of the scalar input. At scale $\nu$ the smooth
radial extension kernel of one sign obeys
$C\nu^3/(1+\nu|t-s|)$ by integration in the polar cosine when
$|x-y|\ge|t-s|/2$ and radial integration by parts otherwise.
Use a plateau over the support after applying the bounded tensor
factor to the input. For $2<p_t<\infty$,
$1/p_t+1/p_x=1/2$, interpolate with Plancherel at $2/p_t$.
Writing $\beta=2/p_t$, the time kernel on a set of length $a$
integrates to at most $C_\beta\nu^{2\beta}a^{1-\beta}$.
In the adjoint argument of [L5-04 (7)–(9)](L5-04-result.md)
on the plane, the two levels of the norming test have masses
$m_k=|\{\|\mathcal T g\|_{p_x}>2^k\}|$. For $k\ge l$ their
total cost after removing $C_\beta\nu^{2\beta}$ is bounded by
$$
 \sum_{k\ge l} 2^{k+l} m_k^{\beta-1}m_l^{\beta-1}
                     m_k m_l^{1-\beta}
 \lesssim \sum_k 2^{2k}m_k^\beta .
$$
Use finite levels of positive mass first. Pairing the norming
test with $\mathcal T g$ gives at least half the right sum.
This yields $\nu^{2/p_t}$ in $L^{p_t}_tL^{p_x}_x$.
Bernstein also gives $d^{1/p_t}\nu^{3/p_t}$. At $p_t=2$
Schur on the displayed kernel gives the square cost
$C\nu^2\log(1+\nu d)$ along finite measurable selections, hence
for the supremum by continuity and dense exhaustion. The input
ball follows directly by Bernstein for $d\le1$. These checks
recover M0-04 (2), independently of variable phase estimates.

In (3) the time exponents $4,12/5$ have reciprocal sum $2/3$,
and spatial $4,12$ give $1/3$. Thus the coefficient on energies
weighted by $\nu^{2/3}$ is $d^{1/3}(\mu/\lambda)^{1/6}$,
$1\le\mu\le\lambda$. It sums in both indices for one common
free evolution. With $6,2$ in time one obtains (4). Its cost for
$\mu d\le1$ is comparable to
$d\mu^{3/2}[\lambda^3\min(1,(\lambda d)^{-1})]^{1/6}$,
including when $\lambda d<1$. On the old cuts the latter bound
for $\mu\le\lambda^{1/3}$ gives $2^{(5/6)(l-j/3)}$ at
$(\mu,\lambda)=(2^l,2^j)$, summable over either index on that
region. The use of [L0-04 (8)](L0-04-result.md) is with shift
parameter one and $\gamma=2/3$.

For $u_v=x\cdot v-t$, $L_v=\partial_t+v\cdot\partial_x$,
the second input restricted to $u_v=r_0$ has frequency map
$(\eta_\parallel,\eta_\perp)\mapsto
(\eta_\parallel-\epsilon'|\eta|,\eta_\perp)$.
It is one-to-one off $\eta_\perp=0$ with derivative
$1-v\cdot w$, $w=\epsilon'\eta/|\eta|$.
In the squared $L^2(dt\,d^2y)$ norm the multiplier from
$B_*(L_v,L_v)$ contributes the fourth power, leaving the third
after the change of variables. This confirms (5) with no lapse
factor in the plane. The radial profile of the first input costs
$C\mu$ by Plancherel, and Cauchy–Schwarz over a cap of radius
$\alpha$ costs $\alpha$. At velocity distance $\theta$ this
gives $C\mu\alpha\theta^3$. The stopping cubes of M0-04 have
bounded partner number since the previous cube distance was
less than eight child side lengths. At $\alpha\simeq\theta$
the input squares sum by disjointness, giving $C\mu\theta^4$.
For (3)–(4) the expansion of $|v-w|^4$ in displacements of size
$O(\theta)$ gives the same fourth power. No spatial output
orthogonality in $L^3$ is needed. The small-angle box has volume
$\simeq\lambda^{-3}\theta^{-2}$ and lifetime
$\simeq\lambda^{-1}\theta^{-2}$, giving the two lower powers
in M0-04 directly.

At output $M\ll\lambda$ comparable inputs are necessary.
Equal signs force nearly antipodal velocities, so at cap size
$M/\lambda$ the flux cost is $CM$. Opposite signs force velocity
distance $O(M/\lambda)$ and give $C\lambda(M/\lambda)^4$.
Time and output Bernstein cost $\sqrt{Md}$. Alternatively the
$L^1_x\to L^3_x$ projection costs $CM^2$ and the time integral
costs $d$, retaining the fourth power for opposite signs. This
checks (6), including $P_0$ and smooth output balls. In particular
the ball on a whole unit grid costs $O(\lambda^{-4/3})$ on
comparable weighted inputs.

## Comparable scales and low output

I checked M0-04 (7)–(11) as follows. In units of the lower
frequency, put a unit second profile and a dual test of
$L^\infty_t L^{3/2}_x$ norm one at each center $(ih,X_i)$.
Keep the time supports of the tests disjoint inside the interval.
Multiply the copies of the two objects by the same independent
signs and divide only the wave by $\sqrt{n_0}$ for $n_0$ centers.
The expected squared wave energy is four and averaging the
pairing leaves the diagonal copies. Thus if the one-copy
functional on the first profile has Fourier weight of modulus
$\ge W_0$ on $\Omega$, the operator norm in these units dominates
$$
 W_0\left(\frac1{n_0}\int_\Omega
 \left|\sum_{i=1}^{n_0}
 e^{\mathrm i\epsilon\rho(v\cdot X_i-ih)}\right|^2d\xi\right)^{1/2}
                                                               \tag{R2}
$$
up to a constant. Indeed take the supremum on the first unit
profile after the average and use Cauchy–Schwarz in the signs
on the upper bound. Restoring units costs one lower frequency.
The weight includes the signed symbol and the spatial multiplier.

In the rotation average of M0-04 the real cross term at time
distance $\tau$ becomes $\cos(\rho\tau)\sin(\rho R)/(\rho R)$.
For the stated walk $\mathbb E(R-\tau)\gtrsim\delta^2$,
$\mathbb E(R-\tau)^2\lesssim\delta^4$ and $\tau\le R\le2\tau$.
Thus the slow sine divided by $\rho R$ has positive mean
$\gtrsim\delta^2/\tau$ for small fixed $\delta$.
The integrated fast sine costs $C/\tau^2$ per unit solid
angle, absorbed for $\tau\ge H/a_0$ with $a_0$ the radial length.
This gives their (9). For ratio $R_*=\lambda/\mu$ the transverse
test has spatial volume $\simeq R_*^{-2}$, dual amplitude
$\simeq R_*^{4/3}$ and second profile integral $\simeq R_*$.
Hence $W_0\gtrsim R_*^{1/3}$, yielding (10). For (11) the
modulated test has absolute integral $\simeq r^{-2}$ and the
second profile integral is $\simeq r^{3/2}$ at $r=M/\lambda$.
The output symbol is positive on the chosen sums, including
at $P_0$. Both bounds follow. At $r\simeq(\log\lambda)^{-1/12}$
the weaker sign in (11) still gives at least
$(\log\lambda)^{1/24}$ after division by $\lambda$.

### A separate choice of centers

Here are stronger tests of low output, also giving an independent
check at the transverse scale. Take both input scales $\lambda$,
$S=\lambda d$, $r=M/\lambda\ll1$, $M=2^k$. When
$Sr^2=M^2d/\lambda$ is sufficiently large, in physical units
$$
 \mathcal C^{P_k}_{\lambda,\lambda}(d)\gtrsim
 \lambda\sqrt{\log(Sr^2)}
 \begin{cases}
    r^{1/2} & \epsilon=\epsilon',\\
    r^4 & \epsilon=-\epsilon'.
 \end{cases}                                                   \tag{R3}
$$
At $r=1$, two fixed transverse caps give the same estimate
with factor one for all signs.

Work at unit frequency. Let $\Omega$ have radial length $c r$
and velocity radius $c r$ about $e$, with center radius in
$[2/3,1]$. Take $h=H/r$ or $H/r^2$ with fixed large $H$.
Choose the largest power of two $n_0=2^b$ with $(n_0+1)h\le S$.
Following the periodic path of [M0-01 (B4)](M0-01-slope.md)
at discrete times, take $e'\perp e$ unit and
$$
 Y_i=\sum_{a=1}^b 2^{a/2}\cos(2\pi i/2^a),\qquad
 X_i=ih e+\kappa\sqrt h\,Y_i e'.
$$
For $U_{i,l}=Y_{i+l}-Y_i$ one has
$|U_{i,l}|\lesssim\sqrt l$ by splitting at $2^a=l$ and
$\sum_{i=1}^{n_0-l}U_{i,l}^2\gtrsim n_0 l$ for
$1\le l\le c_0 n_0$. Indeed discrete orthogonality on the full
period allows retaining the term $4l\le2^a<8l$. The deleted
tail costs $O(l^2)$, absorbed by choosing $c_0$ small.

In (R2) minorize the indicator by a product of nonnegative smooth
radial and angular cutoffs at the stated widths, bounded by one
and equal to one on their middle halves. For lag $l$ set
$\tau=hl$, $R=|X_{i+l}-X_i|$. Then
$R-\tau\simeq\kappa^2 U_{i,l}^2/l\le C\kappa^2$.
For $\tau r^2\ge C_1$ the displacement direction lies in the
inner quarter of the cap. Extending the angular integral in
the real cross term to the full sphere costs at most
$$
 C r^3(\tau r^2)^{-2}+C r(\tau r)^{-2}.                        \tag{R4}
$$
Near the antipode the radial phase derivative has size
$\gtrsim\tau$, giving the second term by two integrations by
parts. Elsewhere, on dyadic angular distances $s\gtrsim r$
from the displacement direction, the angular gradient has
size $\gtrsim\tau s$. In local coordinates of diameter $s$
rescaled to one, derivatives of the cutoff are bounded and the
phase gradient is $\gtrsim\tau s^2$ with all higher derivatives
$O(\tau s^2)$. Two integrations by parts give
$Cr s^2(\tau s^2)^{-2}$, summing to the first term.

On the sphere the two sines above give a lower bound
$c r\kappa^2 U_{i,l}^2/(h l^2)-C\tau^{-2}$ by taking $\kappa$
small and integrating the fast sine in radius once. After dividing
by $n_0$ the total error in (R4) and the fast term is $O(r/h)$
by summing $l\ge\max(1,C_1/(hr^2))$. Earlier lags cost at most
$C r^3/(hr^2)$ by volume. Summing the positive term through
$c_0 n_0$ therefore bounds the integral divided by $n_0$ in
(R2) below by $c(r/h)\log(Sr^2)$ for $Sr^2$ sufficiently large.
Here $hr^2\le H$ and $\kappa,H$ are fixed. All sums are finite.

Use the frequency centers $\xi_0,\eta_0$ of M0-04 (11),
$e=\epsilon\xi_0$ and the stated normalized second profile.
For equal signs take its modulated test of size $c'r^2$ on
$|x|,|t|\le c/r$. Then $W_0\gtrsim r^{-1/2}$ and $h=H/r$.
For opposite signs take the positive test of the same size on
$|x-te|\le c/r$, $|t|\le c/r^2$. Here both velocities are within
$O(r)$ of $e$ and $|\xi+\eta|\lesssim r$. The phase is small by
the spatial sum and $|e\cdot v-1|+|e\cdot w-1|\lesssim r^2$.
Thus $W_0\gtrsim r^4 r^{-3/2}$ and $h=H/r^2$.
These give (R3). Restricting the moving test to a single time
window of length $cS$ for $Sr^2\le1$ attains $r^4 M^2d$.
At $r=1$ take perpendicular velocities and radii near
$1/\sqrt2$, so $P_j$ is positive on the sums. A fixed small
test box about zero has $W_0\gtrsim1$. This proves the stated
transverse lower bound with or without that output projection.

## Separated inputs and independent grids

Let $1\le\mu\ll\lambda$, $1\le\mu d$ and
$\mu\le\sqrt{\lambda/d}$. I obtain
$$
 \mathcal C_{\mu,\lambda}(d)\gtrsim
              \lambda^{1/3}\mu d^{1/3}.                       \tag{R5}
$$
The same holds after $P_j$ on the product. Take the high velocity
in a cap about a unit vector $e$ of aperture
$c(\lambda d)^{-1/2}$ and radius in a small fixed neighborhood
of $\lambda$ in relative units. A smooth nonnegative normalized
profile with integral comparable to the square root of its
support volume has integral $\simeq\lambda/\sqrt d$.
On $0\le t\le d$, $z=x-te$,
$$
 |z\cdot e|\le c/\lambda,\qquad |z-(z\cdot e)e|\le c\sqrt{d/\lambda},
                                                               \tag{R6}
$$
the high phase is $O(c)$ by direct expansion around $e$.
Use a normalized low profile given by a fixed smooth nonnegative
bump in a small cap about $e'\perp e$ dilated to $\mu$.
Translate its wave to $(t_i,t_i e)$ with $t_i=ih/\mu$,
$1\le i\le n_1=\lfloor\mu d/h\rfloor-1$, $h$ a large fixed
constant. Add these waves with factor $n_1^{-1/2}$.
For bounded $\mu d<4h$ use one translate at the midpoint and a
window of length $c/\mu$.

On (R6) and $|t-t_i|\le c/\mu$, the phase of the $i$th low
wave is small since $\mu\sqrt{d/\lambda}\le1$.
The velocity multiplier is bounded below and $P_j$ is positive
on every spatial sum by the narrow radial choice and
$\mu/\lambda\ll1$. Thus the real part of this term of the signed
product is $\gtrsim(\lambda/\sqrt d)\mu^{3/2}/\sqrt{n_1}$.
For the $k$th other translate the derivative of its phase in
rescaled low radius has modulus
$\gtrsim h|i-k|$ because $1-e\cdot w$ is bounded below.
All radial derivatives of the smooth profile and of the optional
projection are bounded in those units. Two integrations by parts
give a relative bound $C(h|i-k|)^{-2}$. This also bounds the
off-diagonal Gram entries for the low profiles. Hence the low
input energy is comparable to one and the remainders are absorbed
pointwise for large $h$, with constants independent of frequency.
All arguments work for each pair of signs. In the single-translate
case use $n_1=1$ throughout.

The test windows have total length comparable to $d$. The spatial
volume in (R6) is comparable to $d/\lambda^2$. Taking its cube
root and integrating the above lower bound gives (R5).
For $d=\lambda^{-1/3}$, $\mu=\lambda^{2/3}$ the cost is
$\lambda^{8/9}$ before weighting. With Hessian energies
$\lambda^{-2/3},\mu^{-2/3}$ this is $\lambda^{-2/9}$, a factor
$\lambda^{1/9}$ above the proposed individual interval cost.

Even if the two inputs restart only at their own old lengths
$d_\lambda=\lambda^{-1/3}$ and $d_\mu=\mu^{-1/3}$, an array of
independent free waves need not obey a summable pair bound.
Use $\lambda=2^{9m},\mu=2^{6m}$. On every high interval translate
the beam to start on $x=te$ and on every low interval place the
train along this same line with normalization for $d_\mu$.
The box (R6) uses $d_\lambda$ and its center remains on the line.
The test windows occupy a fixed fraction of the unit interval
even if some cross high cuts. With the same weights the cost is
at least a constant times
$$
 (\lambda\mu)^{-2/3}
 \frac{\lambda}{\sqrt{d_\lambda}}\frac{\mu}{\sqrt{d_\mu}}
 (d_\lambda/\lambda^2)^{1/3}
 =\lambda^{-5/18}\mu^{1/2}=\lambda^{1/18}.                     \tag{R7}
$$
This checks the polynomial dependence in the separate-grid
upper bound of M0-04. These arrays have no trace matching. They
give no such lower bound on a single graph.

## Exact realization of (R1)

Use the single-interval pair of (R5) with the specified weights.
Taking real and imaginary parts and then using
$4A:_m B_*=(A+B_*):_m(A+B_*)-(A-B_*):_m(A-B_*)$ gives a real
free height $f$ such that
$$
 \|P_j(\partial^2 f:_m\partial^2 f)\|_{L^1_I L^3_x}
 \gtrsim\lambda^{-2/9},\qquad H_{2/3}[df]\!(J)\lesssim1 .         \tag{R8}
$$
Here brackets indicate the field used in the block norms.
The latter bound follows from the two initial annuli, conservation
of each positive Hessian energy, and division by its radius to
bound the slope. There are only boundedly many blocks per annulus.
The data are compatible and Schwartz.

For clarity the limiting argument only needs an upper Fourier
support cutoff. For each fixed $\lambda$ prescribe slope trace
$a\,df(0)$, $a>0$. Apply the series construction of
[M0-03 (6)–(7)](M0-03-result.md) with initial algebra norm
$a_1=a\|df(0)\|_{\mathscr X}$, where
$\|z\|_{\mathscr X}=(2\pi)^{-3/2}\|\widehat z\|_1+
\lambda^{3/2}\|z\|_2$. Indeed the argument through (6) uses only
support in $|\xi|\le2\lambda$ and small $a_1(1+\lambda)$ on $J$.
The linear group of [L0-02 (E3)](L0-02-energy.md) is isometric
in this norm. The $n$th term has support in $|\xi|\le2n\lambda$,
and the source is a sum of products of at least two factors
with one derivative. Geometric decay from (6) and convolution
of $n^{-2}$ as in (7) bound the summed nonlinear source in
$C_J H^m$ by $C_{\lambda,m}a^2$ for every fixed $m$. This follows
by multiplying the algebra bound $C\lambda a_1^2 2^{-n/2}$
by $C_m(1+n\lambda)^m$ before summing. Duhamel and the equation
give a smooth exact solution with
$$
 q_a=a\,df+O_{\lambda,m}(a^2)\quad\text{in }C^1_J H^m
 \quad (a\downarrow0).                                        \tag{R9}
$$
For a time derivative first use the spatial estimate at $m+1$.
The spatial rows integrate to a height. Smallness gives the
timelike margin. The same construction integrates from either
face with the corresponding free trace.

The norm in (R9) for $m=4$ controls the separate weighted block
suprema by geometric summation, the mass square root by Bernstein,
and the Hessian in $C_J L^6$. Thus
$H_{2/3}[q_a]\!(J)\le C a+C_\lambda a^2$ with $C$ uniform.
Since $H_{q_a}\to m^{-1}$ and $a_{q_a}\to Q_p^{-1/2}$ uniformly,
$$
 a^{-2}\mathcal V[q_a]\longrightarrow
 Q_p^{-1}(\partial^2 f:_m\partial^2 f)
 \quad\text{in }C_J L^3_x .                                   \tag{R10}
$$
This is a strong norm limit of the quadratic products. The
projector has uniformly bounded $L^3$ norm. Choose $a$ sufficiently
small **after** fixing each $\lambda$ to absorb the errors in
(R8)–(R10), giving (R1). The same choice can make $E$,
$\mathcal I(J)$ and the L5 budgets as small as prescribed.
For instance take a dyadic coarse cutoff comparable to
$\lambda^{2/3}$ with a sufficiently small fixed prefactor in
L5-04 (1), and use $\mathcal J\lesssim\mathcal I$ by
[L3-04 (1)](L3-04-result.md). No regularity theorem at $8/3$
is assumed. There is no uniform lower bound here on $a$.

## Audit of M0-06 and remaining graph estimate

The second proof of (M0.2)'s failure in M0-06 (1)–(2) works.
The constant time test in [M0-02 (R2)–(R4)](M0-02-audit.md)
gives an absolute integral $\gtrsim\sqrt{R_*\log R_*}$ on a
fixed cap. Indeed its normalized adjoint has squared norm at
least $c\log(R_*\theta^2)-C$ and $\theta$ is fixed. The excluded
directions have integrable cost
$Cs^{-1}(1+s\theta^2)^{-2}$ above $s=\theta^{-2}$.
The divided first profile $f/C$ has bounded energy since the
velocities have separated closures. On the $i$th cell the
difference of the translated tensor from its center value is
$O(\delta_*)$ by the path speed and compact frequency support.
The error summed over the full path is bounded by
$C\delta_*\sqrt{R_*\log(1+R_*)}$ by the scalar supremum estimate.
Choosing $\delta_*$ small before counting cells is valid.
Convexity conditioned on the $i$th sign preserves the desired
term, and the expected square of the energy is four by the
single-sign norm identity. Dividing by $\sqrt{n_*}$ gives
$\gtrsim\sqrt{\log R_*}$. A smooth reproducing cutoff has
fixed $L^{3/2}$ kernel, so the curve lower bound transfers
to the required norm. The smooth reciprocal for fixed output
ratio applies before realification. The constants may deteriorate
as that ratio tends to zero. M0-06 (3)–(4) agree with the
separate computations above, including the distinct interval
counts.

For M0-06 (5), polarization and normalizing the initial slope
multiply the quadratic lower bound by at least $c\lambda^2$
before multiplying by $A_\lambda^2$. Thus
$\lambda^3 A_\lambda^2=a_\lambda^2\lambda^{-1/3}$.
In [M0-01 (B6)–(B8)](M0-01-slope.md) the construction requires
the initial annular size and small $\nu_\lambda$. It does not
require the particular lower observation from (B5). Indeed the
commuted energy uses the symmetric principal block, and the sharp
projection on the nonlinear temporal row drops in the pairing.
The resulting $H^7_\lambda$ forcing has time integral bounded by
$C A_\lambda \nu_\lambda$ from (B7) and $\int_J G\lesssim\nu_\lambda$.
The low blocks in (6) sum geometrically with weights $\mu_l^{2/3}$.
For the reverse inequality only the initial annulus is needed.

For the retarded estimate the input vector $(F,0,0,0)$ is the
average of the two acoustic columns times $F$ off the single
point $\xi=0$. On each remaining interval the spatial derivative
costs $\mu_l$ and $L^3_tL^6_x$ costs $\mu_l^{2/3}$ with the
ball included. The sum of the costs times
$(1+\mu_l/\lambda)^{-7}$ is $O(\lambda^{5/3})$. This gives
$O(a_\lambda\nu_\lambda)$ for the spatial derivative error.
The solved temporal row adds $O(a_\lambda\kappa)$ and both
inverse metric factors and the normal coefficient squared
differ from their plane values by $O(\kappa)$. The ratio of the
quadratic error to (5) is at most
$$
 C\lambda^{2/9}(\nu_\lambda+\kappa)/\sqrt{\log\lambda}
 \lesssim\lambda^{-1/9}\sqrt{1+j}\longrightarrow0
$$
for either amplitude regime in M0-06. This proves (7), including
the fixed small size for the horizontal plane. Projection is
bounded in $L^3$, and the all-time upper bound uses the same
two $L^3_JL^6_x$ estimates. Also
$\mathcal J\lesssim M\lambda^2(1+j) A_\lambda^2$ by (B8),
so $D^2+(\lambda/M)\mathcal J\lesssim
a_\lambda^2\lambda^{-1/3}(1+j)$ for $M\simeq\lambda^{2/3}$.
These are single-interval examples on a common exact evolution.

For genuine optical sheets $L'=H_qdu=b^{-1}L$,
$L=T+N$, so the principal tensor $du\otimes du$ selects
$b^{-2}\Theta(L,L)$. Squaring in
$dV_{\mathbf g}=n\,dt\,d\mu_g=nb\,dt\,d\mu_\gamma\,du$
gives the weight $nb^{-3}$. Swapping fields swaps the required
sheet and slot. The cap trace with cost $\theta^3$ proposed in
M0-06 remains unsupported on a graph. In particular, an integrated
phase defect gives no such trace for $\widetilde u$, whose raised
gradient need not be tangent. Derivatives of amplitudes and phase
gradients, the varying metric and the Codazzi transfer are still
required in such a proof.

A falsifiable alternative to independent interval bounds is to
test the sum of the $L^1L^3$ norms of the signed products of
$P_j\Theta,P_l\Theta$ on the common evolution over all of $J$,
with each input pair weighted by a summable kernel on $c_j,c_l$.
The flat calculation (3) supports that test with decay
$2^{-|j-l|/6}$ for a shared free evolution. The separated and
diagonal examples rule out deriving it from independent pieces.
No lower bound here violates (M0.1), and none tests the integral
with the constrained Jacobi factor $Z\,e_0(Z)$ in (M0.3).
The estimates do not control the positive slope sum for arbitrary
graphs or prove a strict bootstrap improvement.

## Reviewed versions and inputs

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Flat calculation](M0-04-flat.md) | Entire draft, (1)–(11), conditional counts and principal slots | 63D619FC11F0 |
| [Synthesis](M0-06-result.md) | Entire draft, (1)–(7), budgets and trace test | 5B80C7E86235 |
| [M0](M0.md) | Setting, A–C | BABAB7C2EDEA |
| [L5](L5.md) | Inputs, B–C | AF32E02D13A1 |
| [Local notation](../notes/notation.md) | Chart, tensors and spatial blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Optical functions, flux and localization | CC6E497A2751 |
| [L0](L0.md) | B, separate suprema | 134432C285CE |
| [Solved system](L0-02-energy.md) | (E3) | 69B891CCC577 |
| [L0 result](L0-04-result.md) | (8) | D3AA92EC7352 |
| [L3 result](L3-04-result.md) | (1) and the preceding square sum | 47582C77F0D3 |
| [Scalar dispersion](L5-04-result.md) | (1), flat specialization of (7)–(9) | 4EC3D07D5F48 |
| [M0.B construction](M0-01-slope.md) | (B3)–(B4), (B6)–(B8) and normalization | B243BBADBE83 |
| [M0.B cap test](M0-02-audit.md) | (R2)–(R4), lower bound and angular truncation | 3EA64DD3DFEB |
| [M0.B series](M0-03-result.md) | (6)–(7), upper Fourier support and quadratic source | 10908E1049C2 |
