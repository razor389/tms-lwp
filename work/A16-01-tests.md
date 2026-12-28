# A16-01 · Sharp orders and tests of the proof

22 December 2026 · [Comparison](A16-01-pairs.md) · [Result](A16-01.md)

Take any $A>0$, $0<q_*\le1$ in the original bounded family.
The upper and lower endpoint tests below apply to exact
solutions on the same interval $I$. Use $s=7/4$ and $r=s-1$.
The tests of projected spacetime estimates are separate from
the tests of solution differences.

## What the projection argument uses

On the zero graph a free wave
$w_\lambda(t,x)=\lambda^{1/2} w_1(\lambda t,\lambda x)$
has unit-order gradient energy when $w_1$ is a fixed nonzero
Schwartz-data free wave. Choose its Fourier profile in a
small ball in a spatial annulus where the projection is
nonzero, and its reflection for real data. Take nonzero
initial height. On $0\le t\le c/\lambda$, $\lambda=2^k$,
change variables in the exact free solution. For $G=dw_\lambda$
the $P_k$ norms in $L^3L^6,L^2L^\infty$ are respectively
comparable to $\lambda^{2/3},\lambda$. These lower bounds
also hold on the negative window. Thus even this single
packet needs the local powers of (S3), before charging slabs.
For $P_kw_\lambda$ in $L^3L^{10}$ the power on this window is
$1/2-1/3-3/10=-2/15$. This test does not force the loss
$7/87$ of (S6). For general spatial exponent $v$ it gives
$1/6-3/v$, excluding $v>18$ at unit gradient energy.
The limiting exponent of the sum (S7) is less than $18$.

On a nonzero affine plane the normalization of (C3)–(C4)
has constant coefficients. There $\mathcal V=0$ and
$\nu_m=\nu$ since $S_m$ preserves constants. On an exact null
wave $\phi=F(x^1-t)$, the slope is $q=F' du$ for $u=x^1-t$.
Then $Q=1$, $\mathbf g^{-1}du=\partial_t+\partial_1$,
$b=\sqrt{1+(F')^2}$, $L=b\mathbf g^{-1}du=T+N$.
Both $q$ and $S_m q$ lie on the same flat null line,
so $f_m\cdot f_m=0$ and $h_m=1$ even if $f_m\ne0$.
Also $\Theta=F''du\otimes du$ and $\mathcal V=0$.
Thus (N3) has zero remainder in this case. These are local
geometry or whole-plane multiplier checks. Cutting off a
plane would change a nonlocal projection.

For a test of the norm order in (C6), take $M$ disjoint cell
interiors and equal translated unit $L^2$ bumps supported
in them. Multiply each by a smooth time pulse with maximum
one on pairwise disjoint intervals. The sum has time supremum
of its $L^2$ norm one, whereas the square sum in norm of the
cell suprema is $\sqrt M$. The divergence and curl norms
are not bounded by this test. The estimates use (W3) before
taking the cell sum, retaining the integrated source.
Likewise (S2) counts the **total** additive mass, independently
of the number of pulses.

## Upper obstruction for pairs

Use [A13 (T1)–(T3)](A13-01-tests.md) with $l=s$. For fixed
$0<|t_*|\le R$, $d>0$ and $c_d=(1+d^2)^{-1/2}$, take
$$
 \begin{aligned}
 F_\lambda(u)&=\kappa\lambda^{-s-1}\sin(\lambda u),\\
 D_\lambda^d&=(d x^1\eta+\chi F_\lambda(x^1),
                     -c_d\chi F'_\lambda(x^1)),\\
 d_0&=d,\qquad d_1=d+\pi/(|t_*|\,|c'_d|\lambda).
 \end{aligned}
$$
The cutoffs are one on $B_4$, with $\eta=1$ near the support
of $\chi$ as there. Fix $d,\kappa$ small and positive, then
let $\lambda$ tend to infinity. These are smooth data with
$Q\ge1$ initially throughout the line segment of the two
data sets for large $\lambda$. The gradient is at least
$d/2$ on the velocity support and the velocity tends uniformly
to zero. Both endpoint graphs equal
$d_i x^1+F_\lambda(x^1-c_{d_i}t)$ on $B_{4-|t|}$ by
[A13 (S4)](A13-01-stability.md). The null identity in A13
(T1) verifies the graph equation, with
$\sqrt Q=c_{d_i}(1+d_i^2+d_i F'_\lambda)$ there.

For any fixed $a>r$, put $U=q^1-q^0$. Then
$$
 \|U(0)\|_{H^a}\lesssim_a
        \lambda^{-1}(1+\lambda^{a-s}),\qquad
 \|U(t_*)\|_{H^a}\gtrsim_a\lambda^{a-s}. \tag{Q1}
$$
For the first inequality the oscillatory velocities differ
by the speed change $O(\lambda^{-1})$. For the second,
the phase difference tends to $\operatorname{sgn}(t_*)\pi$.
Test the spatial slope with a nonnegative nonzero cutoff in
$B_2$ times $\cos(\lambda(x^1-c_dt_*))$. The pairing has
nonzero leading coefficient at order $\lambda^{-s}$ by the
trigonometric averages in A13 (T3), and the test norm in
$H^{-a}$ costs $C_a\lambda^{-a}$ by Fourier translation.
Thus the ratio is at least
$c_a\lambda^{1+a-s}/(1+\lambda^{a-s})$.
This includes orders above $s$ on smooth inputs if only the
order $s$ background norm controls the constant. The same
test on the spatial derivative and on $\Theta_{11}$ with
the sine at order $a-1$ gives the upper obstruction for the
differentiated tuple. It places no upper restriction on the
cutoffs of a single datum.

The conversion to the normal variable also has a genuine
restriction. Take the first datum above and a vertical wave
with initial height one on $B_2$ cut off smoothly, and initial
velocity zero. The initial vertical gradient has bounded
$H^a$ norm, while on $B_2$
$$
 \partial_1(a_*z)(0) =
  -\frac{d F''_\lambda(x^1)}
        {c_d(1+d^2+d F'_\lambda(x^1))^2}.
$$
The same sine test gives a lower bound $c_a\lambda^{a-r}$
in $H^a$. In the inverse conversion a constant normal height
there gives $\partial_1(a_*^{-1})=c_d d F''_\lambda$.
This concerns the two changes of variable on a slice.

## Lower obstruction and linear estimates

Use the concentrated profiles of
[A15 (E1)–(E6)](A15-01-tests.md). There the data are the low
profile and the same profile with one added annular increment
of slope size $h\asymp\varepsilon\lambda^{-s}$ in $L^2$.
They are exactly two finite cutoffs of a common datum and
have $Q\ge1$ initially. The increment includes both velocity
and spatial slope. A fixed ball test of the acceleration has
size comparable to $\lambda h^2$. Its time derivative costs
at most $C\lambda^2h^2$ on the interval. At
$t=\pm\delta/\lambda$ the low velocity difference therefore
has size at least $c\delta h^2$ for a fixed small $\delta$.
For every fixed $a$ this gives
$$
 \frac{\|U\|_{C_I H^a}}{\|U(0)\|_{H^a}}
       \gtrsim_a\varepsilon\lambda^{-s-a}. \tag{Q2}
$$
The same calculation at zero for the differentiated fields
gives $\varepsilon\lambda^{-3/4-a}$ up to a fixed lower
constant. Thus $a<-s$ fails already for cutoff slopes, and
$a<-3/4$ fails for the differentiated tuple.

Finally, a bound $\|dz\|_{C_I H^a}\lesssim_a\|dz(0)\|_{H^a}$
uniform over the smooth backgrounds of (C1) would imply
the corresponding pair bound on these data segments.
For (Q1) the entire segment is admissible as above. For (Q2)
replace $\alpha$ by $\theta\alpha$ in A15 (E1). Uniformly
for $0\le\theta\le1$, $|\partial_1\phi_0|\ge|d|(1-C\alpha)
\ge |d|(1/2+C\alpha)\ge|\phi_1|$ for large $\lambda$, using
the profile $d$ of that example. Convexity bounds the norm.
For each fixed $\lambda$ first project with $S_K$ and
subdivide the smooth segment as in [A15 (T6)](A15-01-tail.md).
The total projected error in $H^a$ is at most
$C_{\rm seg}2^{\max(a,0)(K+1)}h^{1/2}$ for step size $h$,
up to an order-dependent constant. Take $h\to0$ first and
then exhaust the outputs
by Plancherel at each time. Hence (Q1) and (Q2) also disprove
such a linear estimate for every $a\notin[-7/4,3/4]$.
The conclusion concerns uniformity in higher background norms.
