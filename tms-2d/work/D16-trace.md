# D16f · Recovering the trace from the height

22 December 2026 · [Canonical energy](D16-energy.md) · [Completion](D16-completion.md) · [Order zero](D15-chord.md)

## 1. A trace statement with a divergence source

Assume D16a (1) on the fixed smooth graph. Let $K\subset J$
be a closed subinterval with $h=|K|>0$. Use the spatial norms
$$
 \|w\|_{H_h^b}=\|(h^{-2}+|D_x|^2)^{b/2}w\|_2,\qquad
 \mathcal H_h^b=H_h^b\times H_h^{b-1}.
$$
Write $P=\varrho\square_{\mathbf g}
=\partial_\alpha(\mathfrak a^{\alpha\beta}\partial_\beta)$.
Consider distributional solutions on $K^\circ\times\mathbb R^2$
of
$$
 Pz=G+\partial_\alpha J^\alpha,\qquad
 z\in L^1_K L^2,\quad G\in L^1_K H_h^{-1},\quad
 J^\alpha\in L^1_K L^2 . \tag{1}
$$
Here $J^\alpha$ are source components, distinct from the
time interval $J$. The source already includes the density.
Set $\Pi_z=\pi_z+J^0$, with $\pi_z$ defined by D16a in
distributions.

**Proposition.** The pair $(z,\Pi_z)$ has a unique
representative in $C_K\mathcal H_h^0$ and
$$
 \sup_{s\in K}\|(z,\Pi_z)(s)\|_{\mathcal H_h^0}
 \lesssim h^{-1}\|z\|_{L^1_K L^2}
     +\|G\|_{L^1_K H_h^{-1}}+\sum_\alpha\|J^\alpha\|_{L^1_K L^2}.
 \tag{2}
$$
In particular for a scalar source one recovers both
canonical traces from the height. The first term may
also be bounded by $h^{-1/2}\|z\|_{L^2_{t,x}}$. The proof
of (2) uses just the energy part of D16, with no
dispersive input.

First, the free propagator satisfies
$$
 \sup_{s,t\in K}\|U(t,s)\|_{\mathcal H_h^b\to\mathcal H_h^b}
        \lesssim1,\qquad b=1,0. \tag{3}
$$
Indeed D16a §4 controls $\|dy(t)\|_2$ by $\|dy(s)\|_2$.
Estimating $h^{-1}\|y(t)\|_2$ by integration from $s$
costs at most another $\sup_K\|\partial_t y\|_2$ besides
$h^{-1}\|y(s)\|_2$. Use D16a (4) to obtain (3) at order
one. Duality by $\Omega$ with the reciprocal scaled
weights gives order zero. The continuity argument of
D16d §2 at these two orders only uses the energy bounds.

## 2. A pairing before there is a trace

Let $Y=(y,\pi_y)$ be any free smooth Sobolev state.
Harmonicity gives $\partial_\beta\mathfrak a^{0\beta}=0$,
so that $\pi_z=-\partial_\beta(\mathfrak a^{0\beta}z)$.
For $\eta\in C_c^\infty(K^\circ)$ define a time distribution
$$
 \omega_Y[\eta]
  =\int_K\!\!\int\big(z(2\eta\pi_y-\eta'\mathfrak a^{00}y)
                         -\eta J^0 y\big)\,dx\,dt . \tag{4}
$$
This is the distributional interpretation of
$\Omega((z,\Pi_z),Y)$. It pairs against one smooth state,
avoiding the product of a weak momentum with a weak
height in the example of D15d §6.

Since $P(\eta y)=-2\eta'\pi_y+\eta''\mathfrak a^{00}y$,
testing (1) by $\eta y$ gives
$$
 \omega_Y'=\langle G,y\rangle
                     -\int J^\alpha\partial_\alpha y\,dx . \tag{5}
$$
In fact the time derivative on $J^0$ contributes
$-\int\eta' J^0y$ on the source side, which moves to
the left in $-\omega_Y[\eta']$. For spatial exhaustion
multiply the test by cutoffs equal to one on expanding
balls. The test and its first derivatives converge in
$C_K L^2$ and $P$ of the cut off test converges in
$C_K L^2$, by smooth Sobolev regularity on this fixed
graph. These limits suffice for (1).

Thus $\omega_Y$ has an absolutely continuous representative
on $K$. Choose a nonnegative smooth interior cutoff of
integral one with $\|\eta\|_\infty\lesssim h^{-1}$ and
$\|\eta'\|_\infty\lesssim h^{-2}$. For every $s\in K$,
$$
\begin{aligned}
 |\omega_Y(s)|&\le|\omega_Y[\eta]|+\|\omega_Y'\|_{L^1_K}\\
 &\lesssim
   \left(h^{-1}\|z\|_{L^1_K L^2}
     +\|G\|_{L^1_K H_h^{-1}}+\sum_\alpha\|J^\alpha\|_{L^1_K L^2}\right)
             \|Y(s)\|_{\mathcal H_h^1}.
\end{aligned} \tag{6}
$$
Indeed by (3) the height $y$ in the cutoff derivative
term, and in the $J^0$ term of (4), costs at most
$Ch\|Y(s)\|_{\mathcal H_h^1}$ in $L^\infty_K L^2$.
All first derivatives and $\pi_y$ cost at most
$C\|Y(s)\|_{\mathcal H_h^1}$ there.

## 3. Identification with the original height

By (6) and duality, for each $s\in K$ there is a unique
$D_s\in\mathcal H_h^0$ with
$\Omega(D_s,Y(s))=\omega_Y(s)$ for all such $Y$.
Set
$$
 \mathcal G=\big(-cJ^0,-G-\partial_i(J^i+\beta^i J^0)\big).
$$
This state belongs to $L^1_K\mathcal H_h^0$ since the
coefficients are bounded and $\partial_i$ maps $L^2$ to
$H_h^{-1}$ with norm at most one. By D16a (4) the right
side of (5) is exactly $\Omega(\mathcal G,Y)$. Integrate
(5), use D16a (5) on the free propagators and test with
arbitrary smooth terminal data to obtain
$$
 D_t=U(t,s)D_s+\int_s^t U(t,r)\mathcal G(r)\,dr . \tag{7}
$$
Thus $D_t=(w,\Pi)$ is strongly continuous by (3) and the
continuity of the free evolution. Approximate the initial
pair and all sources by smooth Sobolev data in their stated
norms. For smooth sources the equations D16a (4) with
$P w=G+\partial_\alpha J^\alpha$ have the additional
terms $\mathcal G$ in the two rows when the momentum
variable is $\Pi=\pi_w+J^0$. Prescribe the initial
ordinary momentum accordingly. The resulting smooth pair
satisfies (7) by (5). Convergence in $C_K\mathcal H_h^0$
and in distributions now gives $Pw=G+\partial_\alpha J^\alpha$
and $\Pi=\pi_w+J^0$.

It remains to exclude a distributional free height
$v=z-w$ invisible to (4). Its pairing $\omega_Y^v$ in
(4), with $J^\alpha=0$, vanishes for all free smooth
Sobolev tests, by the defining relation for $D_s$.
Given any $\psi\in C_c^\infty(K^\circ\times\mathbb R^2)$
solve $Py=\psi$ with zero terminal data by D16a §3.
Choose a smooth interior time cutoff $\chi$ equal to one
on a neighborhood of the closed time interval spanning
the support of $\psi$. Its two transitions lie in open
intervals where $y$ is free. On each, extend $y$ as a
global free test $Y_i$ using data at any one time there.
Since $\chi'_i$, the part of $\chi'$ on that transition,
is compactly supported there, spatial exhaustion gives
$$
 0=\int v P(\chi y)\,dx\,dt
  =\int v\psi\,dx\,dt-\sum_i\omega_{Y_i}^v[\chi'_i]
  =\int v\psi\,dx\,dt .
$$
Thus $z=w$ and $\Pi_z=\Pi$ distributionally. Continuity
gives the unique traces including both faces. This proves
(2). For $J^\alpha=0$ it also identifies every solution
in (1) with the scalar evolution in D16d (4), without
assuming a momentum bound at the start.

## 4. Consequences and limitations

For the source in D16a (2) take $J^\alpha=0$. Since
$R'(K)\subset L^1_K H^{-1}$, a distributional height
in $L^1_K L^2$ has the recovered canonical traces. If
one such trace is in $\mathcal H^{1/2}$, (7) and D16d
identify the solution with the one in D16a (2).
In particular uniqueness holds in this larger class
with data specified through the recovered trace.

There is also a version of the grid bound D15a (4).
Assume D15a (1) on $I$, $r=\lambda^{-1}$, and take (1)
on $I$ with $G\in L^1_I L^2$. Put $d=\min(r,|I|)$.
Then for every origin, taking the supremum over closed subintervals,
$$
 \mathcal N_I(Q_\lambda z)\lesssim_Q
 d^{-1}\!\!\sup_{\substack{K\subset I\\ |K|=d}}\|z\|_{L^1_K L^2}
    +d\|G\|_{L^1_I L^2}+\sum_\alpha\|J^\alpha\|_{L^1_I L^2}.
 \tag{8}
$$
Indeed (2) on all such $K$ bounds $Z_I=\sup_I\|z\|_2$
by this right side, using $\|G(t)\|_{H_d^{-1}}\le d\|G(t)\|_2$.
For $d<r$ there are at most two occupied cells and
Bernstein suffices. Otherwise use the smooth approximations
of §3 in D15a (3)–(4) with $\kappa=2$. Convergence in
$C_I L^2$ implies convergence in the grid norm at this
fixed output by Bernstein, since there are finitely
many cells. In the free case (2) on all of $I$ also
allows the first term in (8) to be replaced by the
single average $|I|^{-1}\|z\|_{L^1_I L^2}$.

The scale of the momentum matters. On the plane take
$K=[0,h]$ and $z=\sin(t|D_x|)|D_x|^{-1}\psi$ with
$\|\psi\|_2=1$ supported in frequency in the unit ball.
Then $\|z\|_{L^1_K L^2}\simeq h^2$,
$\|z\|_{L^2_{t,x}}\simeq h^{3/2}$ and
$\|\pi_z(0)\|_{H_h^{-1}}\simeq h$. This forces both
powers of the height averages. The unscaled $H^{-1}$
norm of this momentum is comparable to one.

Finally, still on the plane, put $z=(t-t_*)_+\psi$ for
an interior $t_*$ and nonzero $\psi\in C_c^\infty$, with
$J^0=-\mathbf1_{t>t_*}\psi$, $J^i=0$, $G=\Delta_x z$.
Equation (1) holds and $\Pi_z=0$ while $\pi_z$ jumps.
All the trace assertions here concern fixed smooth
backgrounds. Existence of a free test evolution on a
limiting rough graph is a separate question.
