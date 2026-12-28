# M0-02 · Independent tests of the slope logarithm

24 December 2026 · [Card, part B](M0.md) · [Conventions](../notes/notation.md)

## Claim tested

In the slice-preserving chart $y=C_p X$, renamed $(t,x)$, let
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ be a smooth
exact graph slope, $0<|J|\le1$, $E=\sup_J\|q\|_{H^{5/3}}\le\varepsilon$.
Take a closed $I\subset J$, $\lambda=\mu_j=2^j$, $j\ge1$,
$|I|=\lambda^{-1/3}$. With positive component norms in $dt,dx$
and the separate suprema of [L0.B](L0.md), the proposed estimate
$$
 \lambda^{1/2}\|P_j q\|_{L^2_I L^\infty_x}
 \stackrel{?}{\lesssim}\lambda^{-1/6} H_{2/3}(I)              \tag{R1}
$$
is **false** with a constant uniform in the graph, higher norms,
frequency and time direction. The examples work for any fixed
admissible plane, with $\mathcal I(J)$ arbitrarily small. Replacing
$H_{2/3}(I)$ by $c_j(J)$ or $H_{2/3}(J)$ gives the same failure.
The summed positive mass is a separate question.

I derived the flat lower bound, the speed test and the infinitesimal
graph realization from the statement before reading the M0 drafts.
Here is a stronger angular test, followed by the graph calculation.

## Additional flat test with both aperture and speed prescribed

Let $0<\theta\le1$ in radians, $0\le v\le1$, $R=\lambda|I|>0$.
Use a fixed open radial interval about $1$ with closure in $(1/2,2)$.
Restrict $f\in L^2_\xi$ to $|\xi|/\lambda$ in this interval and
$\angle(\xi,\omega_*)\le\theta$. Write
$$
 V_\epsilon f(t,x)=(2\pi)^{-3/2}\int
 e^{i(x\cdot\xi-\epsilon t|\xi|)} f(\xi)\,d\xi,\qquad \epsilon=\pm1 .
$$
The supremum over Euclidean $(1+v)$-Lipschitz paths $X$ of the
squared $L^2_\xi\to L^2(I,dt)$ norm along $(t,X(t))$ satisfies
$$
 \sup_X \|V_\epsilon(\,\cdot\,)(t,X(t))\|_{2\to2}^2
 \simeq \lambda^2\big(\min(R\theta^2,1)
                 +\log(1+R\min(v,\theta^2))\big).               \tag{R2}
$$
For $L^2_I L^\infty_x$ take $v=1$ on the right. The constants are
independent of all displayed parameters except the radial interval.
Rescale to $\lambda=1$, $I=[0,R]$ by time translation and the unitary
frequency dilation. The amplitude gains $\lambda^{3/2}$ and the time
norm gains $\lambda^{-1/2}$. Time reversal handles the second sign.
Use the first sign below.

### Two upper bounds

Extend to all directions and radii using the multiplier
$e^{-|\xi|^2/2}$, dividing the data by it on their support. Put
$h=|t-s|$, $d=|X(t)-X(s)|$. The real part of the Gram kernel is
$$
 \frac{C}{d}\left((d+h)e^{-(d+h)^2/4}
                     +(d-h)e^{-(d-h)^2/4}\right),\qquad C>0.       \tag{R3}
$$
Indeed the spherical integral at radius $\rho$ is
$4\pi\sin(\rho d)/(\rho d)$ and the remaining sine integral is the
derivative of a Gaussian transform. At $d=0$ use continuity. For
$h\ge1$, $d<h/2$ the mean value theorem gives rapid decay in $h$.
For $h\ge1$, $d\ge h/2$ the positive part is bounded by
$C(1+h)^{-2}+C\min(v,h^{-1})$ since $d-h\le vh$. For $h<1$
use the bounded kernel.

The positive part suffices. For real nonnegative time tests the
imaginary part integrates to zero and negative values can be dropped.
Split the real and imaginary parts of an arbitrary test into positive
and negative parts and use the triangle inequality for the adjoint
norm. The sum of the four squared input norms is the squared test
norm. Integrating the positive majorant in either variable thus
costs $C(\min(R,1)+\log(1+vR))$ for the squared operator norm.
At $v=0$ taking absolute values of the complex kernel at the start
would lose this improvement.

For the second bound use a smooth radial multiplier supported away
from zero, equal to one on the data radii, and keep the angular
indicator. For any measurable path the absolute kernel costs
$C\min(\theta^2,(1+h)^{-1})$. The first bound is the cap area.
For $h\ge1$ integrate twice by parts radially, obtaining at most
$C(1+|h-\omega\cdot(X(t)-X(s))|)^{-2}$ for $t>s$.
If $d<h/2$ use the separation in $h$. Otherwise integrate over the
sphere with area element $2\pi\,dz$ in the cosine $z$ relative
to the displacement, giving $C/d$. The time cost is
$C\log(1+R\theta^2)$. Spatial continuity and selection from a
countable dense set of points allow this uniform path bound for
$L^2_I L^\infty_x$. For instance select measurably a point attaining
at least half the pointwise supremum when positive. Taking the
smaller of the two bounds gives the upper side of (R2), splitting
at $R\theta^2=1$ and $v=\theta^2$.

### Lower bound and the angular truncation

The normalized indicator of a subcap of aperture
$c\min(\theta,R^{-1/2})$ on a fixed subannulus has phase of
absolute value at most $C c^2$ at $X(t)=t\omega_*$. Its real
part there gives the first term of (R2) after squaring and
integrating. In particular for the coherent aperture
$\theta=\min(1,R^{-1/2})$ this already suffices.

Put $v_*=\min(v,\theta^2)>0$. In axes with $\omega_*=(1,0,0)$ let
$$
 X(t)=(t,w(t),0),\qquad
 w(0)=0,\quad w'(t)=a\sqrt{v_*}\,\sigma_k
 \quad(k/v_*<t<(k+1)/v_*),
$$
where $0<a\ll1$ is fixed below and the finitely many $\sigma_k$ are
independent uniform signs. The speed is $\sqrt{1+a^2v_*}\le1+v$.
Use a nonzero real smooth radial multiplier $\beta$ supported in the
data interval, $|\beta|\le1$. For the unrestricted angles the real
kernel, as in [the parent test, (T2)](../../work/A1-01-tests.md), is
$$
 \frac{S(d-h)+S(d+h)}{4\pi^2d},\qquad
 S(z)=\int_0^\infty \rho\,\beta(\rho)^2\sin(\rho z)\,d\rho .
                                                                  \tag{R4}
$$
Here $S$ decays rapidly and for $z\ge0$ satisfies
$S(z)\ge c z-C z^2$ by $S'(0)>0$ and bounded second derivative.

For $t>s$ we have $h\le d\le 2h$,
$d-h=(w(t)-w(s))^2/(d+h)\le a^2\theta^2 h/2$.
The displacement makes angle at most $a\theta$ with the axis.
Thus for a direction at angle $\alpha\ge\theta$ to the axis,
$$
 h-\omega\cdot(X(t)-X(s))
 \ge d(1-\cos((1-a)\alpha))-(d-h)\ge c h\alpha^2
$$
for sufficiently small $a$. Three radial integrations by parts
bound the discarded angles by
$C\int_\theta^\pi \alpha(1+h\alpha^2)^{-3}d\alpha
\le C h^{-1}(1+h\theta^2)^{-2}$.
For $h\ge\theta^{-2}$ this integrates to a constant. For
$h<\theta^{-2}$ use the cap kernel directly at cost $C\theta^2$.
On $\theta^{-2}\le h\le4/v_*$ the first term in (R4) costs
$C a^2 v_*$ by the speed bound on $w$, and the second costs
$C h^{-2}$. All these contributions are bounded in time integral
independently of $v_*,\theta,R$.

For $h\ge 4/v_*$ let $r_k$ be the lengths cut out of the sign
intervals by $[s,t]$. Then
$(h-2/v_*)/v_*\le\sum_k r_k^2\le h/v_*$. The second moment of
$w(t)-w(s)$ is $a^2v_*\sum_k r_k^2\simeq a^2 h$ and its fourth
moment is at most three times the squared second moment by expanding
the signs. Hence the expectation of (R4) is bounded below by
$(c a^2-C a^4)/h-C h^{-2}$. Fix $a$ leaving a positive coefficient.
Pair the cap operator adjoint with $R^{-1/2}\mathbf1_{[0,R]}$.
Integrating over the two time triangles, the expected squared norm
is at least $c'\log(Rv_*)-C'$ for $Rv_*\ge4$, since the weight
in $h$ is $2(1-h/R)$. Some choice of signs attains the average
or more. For bounded $Rv_*$ the coherent subcap suffices. This proves
(R2), including $v=0$ by the first test. The unrestricted lower
bound uses just $v=1$. Fixed narrow caps can thus produce a logarithm
as $R\to\infty$.

## Independent passage to an exact graph

For $\theta=1$ and $v=1$, restrict the open annulus in (R2) so
$\pi(\xi/\lambda)=\chi(\xi/\lambda)-\chi(2\xi/\lambda)\ge1/2$.
Continuity and the values at radii $1,2$ give this uniformly in
angle. Use a unit input $f$ with the lower bound. Define a flat
height by applying $V_+$ to $i f/(|\xi|\pi(\xi/\lambda))$ and taking
the real or imaginary part with larger observed norm after applying
$P_j\partial_t$. This works since $\pi$ is real and even. Before
taking the real part, the temporal and spatial Fourier column is
$(1,-\xi/|\xi|)f/\pi$. Conjugation reflects the spatial frequency
and changes the sign of the half-wave. The two resulting columns
are pointwise orthogonal in the positive norm. Thus either real
choice has initial slope size comparable to one in $L^2$. Normalize
it to one and write $V$ for this real flat slope. For
$I=[0,\lambda^{-1/3}]$, $J=[0,1]$,
$$
 \|P_j V\|_{L^2_I L^\infty_x}\gtrsim\lambda\sqrt{1+j},\qquad
 c_j(K)\simeq H_{2/3}(K)\simeq\lambda^{5/3},\quad K=I,J .       \tag{R5}
$$
Here the sequences in (R5) are formed from $V$. Only boundedly many
blocks meet the initial annulus, which is preserved by the flat group.
Spatial and time derivatives each cost $O(\lambda)$ and the initial
$P_j$ slope has norm at least $1/2$.

The interval $J$ is longer than the direct construction at
[the former scale, (E15)](L0-02-energy.md). For an independent
realization fix $\lambda$ first. Write (E3) there as
$\partial_t q=A^i(0)\partial_i q+G^i(q)\partial_iq$.
The constant matrices are real symmetric. The rational matrices
$G^i$ vanish at zero with Taylor coefficient sums at degree $k$
bounded by $C^{k+1}$ by expansion in the small coefficient ball.
Use $\|z\|_*=\|\widehat z\|_1+\|\widehat z\|_2$, a convolution
algebra norm up to a fixed constant. Form $q=\sum_{n\ge1}r^n V_n$
with $V_1=V$ and integrate each higher order source from zero by the
constant group. This group is isometric in the norm. Inductively
$$
 \operatorname{supp}\widehat V_n\subset\{|\xi|\le2n\lambda\},\qquad
 \|V_n(t)\|_*\le u_n e^{n|t|},\qquad
 \sum_{n\ge1}u_n z^n=U(z),\quad
 U=u_1 z+\frac{C\lambda U^2}{1-C U}.                           \tag{R6}
$$
Take $u_1=\|V(0)\|_*$ and enlarge $C$. For $m\ge2$ inputs of
total degree $n$ the differentiated factor costs at most $2n\lambda$.
The time integral of $e^{n|s|}$ from either face costs at most
$e^{n|t|}/n$ in elapsed time. The resulting $m$-fold coefficient
convolution is majorized by the displayed geometric series. Using
$|t|^{n-1}$ in place of the exponential would fail already on a
cubic source with three degree-one inputs.

The small root of this quadratic equation is analytic at zero.
Choose $r>0$ sufficiently small at fixed $\lambda$ that $er$ is
strictly inside its radius. The support bound in (R6) absorbs any
fixed number of spatial derivatives in the convergent series on
$|t|\le1$. Absolute convergence gives the integral equation and
then the differential equation with smooth time dependence. Integrate
the temporal component from the initial height to recover $F$ by
the spatial rows. For small $r$, $Q(p+C_p^Tq)\ge Q_p/2$. No spatial
cutoff or propagation beyond a local domain of dependence is used.

In particular $q/r\to V$ in $C_J H^4\cap C^1_J H^3$ as $r\downarrow0$.
For a difference $z$ in this topology, the individual $b_l$ are
bounded by $C\mu_l^{-3}\|z\|_{C H^4\cap C^1 H^3}$. Thus the weighted
sequence norms and $c_j$ converge by the kernel of
[L0-04, (8)](L0-04-result.md). Also
$B_z(t)^2\lesssim\sum_l\mu_l^4\|P_l z(t)\|_2^2\lesssim\|z(t)\|_{H^2}^2$
by Bernstein. These bounds include the ball and permit the indicated
suprema **inside** the sums. Consequently (R5) gives a ratio
$\gtrsim\sqrt{1+j}$ in (R1) by choosing $r$ after each $\lambda$.
This argument needs no uniform convergence in $\lambda$.

## Review of the two derivations

### [M0-01](M0-01-slope.md), (B1)–(B8)

**(B1) fails. The counterexamples in (B2) and the calculations in
(B3)–(B8) are supported** for the stated families. The conditional $(r,s)$
calculation has power $\lambda^{1-1/r}b_j$ before time Hölder,
since $1/2+2/r-1+3/s=1-1/r$. Its loss at $(3,6)$ is
$(\lambda|I|)^{1/6}=\lambda^{1/9}$. For (B3) the angular integral
costs $(1+\mu|t-s|)^{-1}$ at large displacement and radial
integration gives that factor at small displacement. Each sign uses
its own Gram kernel. For the deterministic path in (B4) all periods
divide $P$. At each $1\le\tau\le P/4$ one dyadic period in
$[2\tau,4\tau)$ contributes at least $2P\tau$ before deletion.
The missing part costs $C\tau^2$ by the uniform square-root
increment. Thus for $\tau\le c_0P$ the first sine term in (R4)
contributes $\gtrsim\kappa^2 P/\tau$ after integration in the
starting point. The other term is integrable and the short strip
costs $O(P)$. Taking the adjoint image of the constant time test,
then the physical real part as in (B5), preserves the lower bound.

For (B6)–(B8) put $A=A_\lambda=a_\lambda\lambda^{-5/3}$,
$L_\lambda=\sqrt{1+j}$. Keep the stated small data restriction
on $a_\lambda$. The estimates use only the annular support,
compatibility and initial $L^2$ norm $A$, so apply to every datum
with these properties. I checked the projection in (B7) explicitly.
Writing $S=\operatorname{diag}(1,-H_w^{ij}/H_w^{00})$,
$\mathcal N=\mathcal N_{\rm t}\, (1,0,0,0)$, for every spatial
multi-index $\alpha$ one has
$$
 \langle S\partial_x^\alpha w,\Pi_R\partial_x^\alpha\mathcal N\rangle
 =\langle \partial_x^\alpha w_{\rm t},\partial_x^\alpha\mathcal N_{\rm t}\rangle
 =\langle S\partial_x^\alpha w,\partial_x^\alpha\mathcal N\rangle .
$$
Only the time row is projected and this **test** row is in the band.
For the principal part $SA^i$ has both off-diagonal entries
$-H_w^{ij}/H_w^{00}$ in positions $0j,j0$. The spatial block of
$S$ is uniformly positive by small slope. Thus integration by parts
leaves only coefficient derivatives at top order. Denote by $Z$
the sum of scaled $L^\infty$ norms through order four in M0-01.
The most differentiated factor in the source through order seven
or the commutator through order eight has order at most eight.
The next one has order at most $\lfloor9/2\rfloor=4$. After the
scaled weights one derivative costs $\lambda$. The coefficient
difference, its first differential times another factor, or its
higher differentials times at least two other factors all cost
$C(|p|Z+Z^2)$. This gives $G=\lambda(|p|Z+Z^2)$ in (B7).
The projected nonlinear time derivative in $L^\infty$ costs
$C\lambda^{3/2}GY_8$ by Fourier Cauchy–Schwarz. It is $O(\lambda Z)$
under the temporary smallness. No $L^\infty$ bound for the sharp
cutoff enters.

In (B8) the flat group sees only longitudinal waves since the
initial spatial row is a gradient and the forcing is temporal.
Minkowski on the retarded subinterval and $L^2$ contraction of
$\Pi_R$ suffice even at low output. For $l>j$ the two scaled
tails in (B8), relative to $l=j$, are bounded respectively by
$C2^{-2(l-j)}\sqrt{1+l-j}$ and
$C2^{-11(l-j)/2}\sqrt{1+l-j}$. Below $j$ the exponents are $1$
and $3/2$ towards the ball. Hence on a bootstrap interval $K=[0,t]$
$$
 \int_K G \lesssim_{C_*}
 |p|\,\lambda^2 L_\lambda A+\lambda^3 L_\lambda^2 A^2
 = |p|a_\lambda\lambda^{1/3}L_\lambda
      +a_\lambda^2\lambda^{-1/3} L_\lambda^2=\nu_\lambda           \tag{R7}
$$
by time Hölder and $|K|\le1$. In (B6) the first
term vanishes on the horizontal plane and is $o(1)$ for
$a_\lambda=a_*\lambda^{-1/2}$ uniformly in the plane family.
The strict improvement follows by fixing the bootstrap constant
before taking $\lambda$ large. The extra small factor for the error
in (B8) is $\nu_\lambda$.

For fixed $\lambda$ the unprojected residual is
$O((1+R/\lambda)^{-7}\sup_J GY_8)$ in $C_J L^2$. The same positive
energy on the difference controls the residual by integration,
since the coefficient difference is multiplied by a uniformly
bounded first derivative. Higher smooth bounds follow successively
from $\lfloor(m+1)/2\rfloor+3/2<m-1$ for $m\ge9$ in the differentiated
energy. Interpolation thus gives convergence in every fixed spatial
order. The spatial rows again recover the exact height.
Project the bounds on $q$ in $H^8_\lambda$ and on
$\lambda^{-1}\partial_tq$ in $H^7_\lambda$ to get separate
suprema. Explicitly,
$b_l(J)\lesssim\lambda A(1+\mu_l/\lambda)^{-7}$. Summing against
$\mu_l^{2/3}$ costs $C\lambda^{5/3}A$ in $\ell^2$. The projected
trace at $j$ gives the reverse size for (B5). This proves (B2)
using the flat lower bound on $I$ and the error bound on $J$.

### [M0-03](M0-03-result.md), (1)–(9)

**Supported** for the annular data and smallness in (1). Here
$L_0=\lambda d$ and $a_0=\lambda^{3/2}\|q(0)\|_2$. Formula (3)
agrees with (R4) with a different profile for the upper estimate.
For the exponential profile its sine transform has derivative
$2(1-3z^2)/(1+z^2)^3$, so the decreasing range needed in (4)
includes $z\ge1$. The sign split used for (R3) checks the Schur
step. For the path in (5) at most two partial intervals of size
$B_0=1/v$ contribute deficits $l_k(B_0-l_k)\le B_0^2/4$ each.
Thus the variance lower bound holds already at $\tau=2B_0$.
The flat lower and upper costs agree including $L_0<1$ and $v=0$.
Recovery of a compatible real slope follows as in (R5).
For general annular data $\pi$ need not be bounded below throughout
their support. The lower bound on $c_j$ here uses reconstruction
over the neighboring blocks, as required.

For nonzero data the induction in (6) uses a time integral bounded
by $1/(C_2 a_1 n\lambda)$ times the last exponential. The single
derivative costs $2n\lambda$. After dividing by the output bound
the resulting power of $a_1$ is $m-2$ on products of degree $m$.
The quadratic term therefore requires a large $C_2$. For zero data
the zero solution suffices. In (7) one still has $n^{-1}$ after
the source derivative and before time integration. Together with
$\mu_l\le4n\lambda$ this justifies summing all low outputs of each
degree with separate time suprema. The weighted cost relative to
$h_0=\lambda^{1/6}a_0$ is $O(n^{5/3}2^{-n/2})$.

For (8), fix the source time first. The two propagating columns
span the temporal axis at every nonzero spatial frequency. Because
the group is diagonalized there in the positive norm, the ball
also works by division by the nonvanishing exponential profile.
The degree-$n$ source costs
$C\lambda^{-3/2}a_0^2 L_0\,2^{-n/2}$ in $L^1_I L^2_x$.
For the mass, geometric summation of $\mu_l^3$ before the square
root and
$\log(1+4nL_0)\le4n\log(1+L_0)$ then cost at most
$C n^2\lambda^{3/2}\sqrt{\log(1+L_0)}$. This proves the small
relative error $O(a_0 L_0)$ in the asserted upper and lower tests.
These are suprema over data of prescribed size. A general datum
of that size need not attain the path or spatial lower bounds.

For causal observations use absolutely continuous paths in graph
time. The future sign follows from
$\mathbf g_q(T,(1,\dot X))=-n$ with $T=-nH_qdt$. With
$\mathbf g_q=m+O(a_0)$, the quadratic inequality for the speed
gives the outer bound $1+C a_0$ and the inner ball $1-Ca_0$.
Both estimates in the causal test of M0-03 follow since
$a_0 L_0\le c_*$ and $a_0\le c_*$. Taking $h_0=c\lambda^{-1/2}$
for $d=\lambda^{-1/3}$ gives $a_0 L_0=c$, consistent with (1)
for small $c$. The logarithmic lower bound (9) follows.

## Additional consequence for exact causal paths under (B6)

Take the normalized plane chart and $J=[0,1]$ of M0-01. Fix
$0<a_\lambda\le a_*\ll1$ satisfying (B6) and use **all** real
compatible slope data supported on
$\lambda/2\le|\xi|\le2\lambda$ of size
$\|q(0)\|_2=A=a_\lambda\lambda^{-5/3}$. Construct the exact
solutions by (B7)–(B8). For sufficiently large $\lambda$ and any
closed interval $K=[t_1,t_2]\subset J$ of length $d>0$,
$$
 \sup_{q(0)}\ \sup_{X\ {\rm future\ causal\ for}\ \mathbf g_q}
 \lambda^{1/2}\|(P_j q)(t,X(t))\|_{L^2(K,dt)}
 \simeq a_\lambda\lambda^{-1/6}\sqrt{\min(1,\lambda d)} .          \tag{R8}
$$
The paths are spatial observations on $K$, absolutely continuous
in graph time, and may depend on the solution. The supremum uses
the causal condition of the **exact** metric. The lower bound
will choose separate cap data depending on $K$. The deterministic
observation used in (B4) imposes no such causal restriction.

Indeed put $\delta(t)=|p|Z(t)+Z(t)^2$ for the exact solution.
The pointwise smallness and integrated bound in (B7)–(B8) yield
$$
 |\mathbf g_q-m|\lesssim\delta,\qquad
 \lambda\int_J\delta\lesssim\nu_\lambda,\qquad
 \|\mathcal N(q)\|_{L^1_J L^2_x}\lesssim A\nu_\lambda .           \tag{R9}
$$
For the first use $|\ell|\lesssim |p|$ and $|q|\le Z$. A causal
$X$ has $|\dot X|\le1+C\delta$ almost everywhere. Project its
velocity radially onto the closed unit ball and integrate from the
same starting point to obtain a $1$-Lipschitz path $Y$ with
$\lambda\|X-Y\|_\infty\lesssim\nu_\lambda$. This step concerns
paths in the normalized chart and changes no foliation.

On $|\xi|\le2\lambda$ expand $e^{i(X-Y)\cdot\xi}$ in multi-indices.
For a flat annular half-wave, each term is a scalar time factor
times a wave with input $(i\xi)^\alpha f$ along $Y$. By (R3) after
rescaling, the norm of that term on $K$ is bounded by
$$
 C\lambda\sqrt{\min(1,\lambda d)}
 \frac{(2\lambda\|X-Y\|_\infty)^{|\alpha|}}{\alpha!}\,\|f\|_2 .
$$
Summation costs at most an additional $e^{C\nu_\lambda}$.
The expansion converges absolutely by compact frequency support.
Apply this to the two propagating modes of the projected initial
data and of each projected temporal forcing. For source time $s$
use $K\cap[s,1]$, whose length is at most $d$, and integrate in
$s$ by Minkowski. By (R9) the contribution from the forcing to
the left side of (R8) is at most
$C\lambda^{3/2}A\nu_\lambda\sqrt{\min(1,\lambda d)}$.
The free part has the same upper bound without $\nu_\lambda$.

For the reverse estimate use the coherent cap of aperture
$c\min(1,(\lambda d)^{-1/2})$ near $\omega_*$ in (R2), phased to
start at $t_1$. Multiply the initial positive-branch input by
$e^{i t_1|\xi|}$ and take the real height as in (R5) with a
nonnegative cap profile. Normalize its initial slope size to $A$.
On the resulting exact graph take
$$
 X(t)=\omega_*\int_{t_1}^t (1-C\delta(s))\,ds .
$$
For large fixed $C$ and small $\|\delta\|_\infty$ this is causal,
by substitution into the first bound of (R9). The flat phase
in the projected time row changes by at most $C'\nu_\lambda$
from its value on $(t-t_1)\omega_*$. It stays small uniformly for
small $c$ and large $\lambda$. The real part therefore retains the
cap lower bound. Subtract the preceding forcing error to obtain
(R8). Reversing the direction of integration and the flat time
phase gives the same test from the right time face.

In particular (R8) allows the fixed small horizontal data size in
(B2). There the bound by $a_0(1+L_0)$ in M0-03 need not be small.
The restriction to causal observers remains essential.

## Budgets, accumulation and first unresolved line

With $|I|=\lambda^{-1/3}$ and $M\simeq\lambda^{2/3}$ dyadic,
choose a small fixed prefactor for $M(1+M|I|)\le C_0\lambda$.
For [the smaller coefficient of L3](L3-04-result.md),
$\Lambda_k/\sqrt M$ has weights $2^{-|l-k|/2}$ on
$\mu_l^{1/2}\|P_lq(t)\|_\infty$. Cauchy–Schwarz gives
$\mathcal J\lesssim\mathcal I(I)$. In M0-03, (9), this yields
$D^2+(\lambda/M)\mathcal J\lesssim h_0^2\log\lambda=o(1)$.
For the larger family of (B2), use instead
$\min(M,\mu_l)/\sqrt M\le\sqrt M$ and sum (B8).
Then
$$
 \mathcal J\lesssim M\lambda^2(1+j)A^2,\qquad
 D^2+(\lambda/M)\mathcal J
 \lesssim a_\lambda^2(1+j)\lambda^{-1/3}=o(1).
$$
The mean-value anchor exists by continuity. Thus the smallness
conditions of [the L4 card](L4.md) hold in both tests. The older
condition $\mathcal I(I)\lesssim\lambda^{-1/3}$ additionally needs
$a_\lambda^2(1+j)=O(1)$ in (B2). It excludes the fixed-size
horizontal family at large $j$.

The first failed inference is removal of the logarithm in (R1).
At that length $R=\lambda^{2/3}$ and the squared local cost relative
to $H_{2/3}^2$ in (B2) is $\simeq\lambda^{-1/3}(1+j)$.
It tends to zero even for the entire unit interval in those examples.
For a general flat solution, (B3) over the whole interval yields
$$
 \mathcal I(J)\lesssim
 \sum_{l\ge0}\mu_l^{-1/3}(1+l)\,
       \mu_l^{10/3}\|P_l q(0)\|_2^2
 \lesssim\|q(0)\|_{H^{5/3}}^2 .
$$
The ball costs a constant and the remaining weights are bounded.
Fresh copies on $\lfloor\lambda^{1/3}\rfloor$ intervals can realize
the larger factor $1+j$ while keeping every block supremum unchanged.
Such an array has independent initial traces. It tests the use of
the old grid without any propagation between neighboring intervals.
The majorant $\sum_j(1+j)c_j^2$ has unbounded ratio to
$\sum_j c_j^2$, already by (B2). This gives no divergence
of the mass.

A falsifiable sufficient replacement for that count is a joint
bound for each $j\ge1$ on the **same** smooth graph,
$$
 \sum_{I\in\mathcal P_j}\lambda
      \|P_jq\|_{L^2_I L^\infty_x}^2
 \stackrel{?}{\lesssim} c_j(J)^2,                              \tag{R10}
$$
where $\mathcal P_j$ is a finite partition of $J$ into closed
intervals with disjoint interiors. The ball follows by Bernstein.
The sequence kernel in (8) of L0-04 would then sum (R10).
If a revised cover retained the old local logarithmic cost with
$c_j(J)$ fixed across the cover, at most $C\lambda^{1/3}/(1+j)$
intervals would suffice by addition. On $J=[0,1]$ the old time
cap $C\lambda^{-1/3}$ already forces at least $c\lambda^{1/3}$
intervals. The smaller count would require different hypotheses.
Neither such a revised cover nor (R10) is proved here. The original question
$\mathcal I(J)\stackrel{?}{\lesssim}H_{2/3}(J)^2$
on arbitrary small exact graphs remains open here even under a
fixed small mass bootstrap. The path estimate (R8) cannot bound the
spatial supremum. This review makes no inference about Jacobi
pairing, existence for general data or well-posedness.

## Checked versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](M0.md) | Setting, conditional count and B | BABAB7C2EDEA |
| [Conventions](../notes/notation.md) | Plane chart and spatial blocks | F19C3033D2F3 |
| [L0](L0.md) | B, separate block suprema | 134432C285CE |
| [L0 energy](L0-02-energy.md) | (E3), (E15) and its time range | 69B891CCC577 |
| [L0 result](L0-04-result.md) | Solved system before (2), kernel (8) | D3AA92EC7352 |
| [L3 result](L3-04-result.md) | Smaller coefficient and hypotheses before (2) | 47582C77F0D3 |
| [L4](L4.md) | Interval and scale hypotheses before A | 26B8928326BA |
| [Parent flat test](../../work/A1-01-tests.md) | (T1), (T2) and finite signs | 21068FEAA507 |
| [Slope derivation](M0-01-slope.md) | (B1)–(B8), normalization and budgets | B243BBADBE83 |
| [Speed and slope](M0-03-result.md) | (1)–(9), exact causal curves and accumulation | 10908E1049C2 |
