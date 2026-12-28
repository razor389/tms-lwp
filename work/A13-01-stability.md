# A13-01 · Stability and uniqueness in physical balls

21 December 2026 · [Chart comparison](A13-01-balls.md) · [Patching](A13-01-charts.md) · [Result](A13-01.md)

Use the class, common choices and graphs of (C1)–(C8), including
the enlarged family. Write $q^b=d\phi^b$ for two such graphs,
$\Delta$ for graph one minus graph zero. All norms below are
in $dx$ with positive component squares. For arbitrary
$t_0,t\in I=[-R,R]$, $H=|t-t_0|$, $B_\rho=B(x_*,\rho)$,
$H<\rho$, one has
$$
 \boxed{\begin{aligned}
 \|\Delta q(t)\|_{L^2(B_{\rho-H})}
 &\le C\|\Delta q(t_0)\|_{L^2(B_\rho)},\\
 \|\Delta\phi(t)-\Delta\phi(t_0)\|_{L^2(B_{\rho-H})}
 &\le C H\|\Delta q(t_0)\|_{L^2(B_\rho)} .
 \end{aligned}} \tag{S1}
$$
Here $C$ depends on $P,q_*$ and fixed profiles. In particular
it is independent of the radius of the observation ball, the
lattice scale and the undifferentiated height. For $t_0=0$
adding $\|\Delta\phi_0\|_{L^2(B_\rho)}$ gives [L3 (4)](L3-01.md).
The proof uses only local regularity prior to exhaustion.

## Summing the local differences

First let $H\le R$. In each $i$ chart apply (B3) with
$$
 a=t_0/R,\quad \tau=t/R,\quad h=H/R,\quad
 B=B((x_*-x_i)/R,\rho/R).
$$
By (C8) the chart values in $B_3$ at $a$ are the actual
physical values, including at $|a|=1$. The same is true in
$B_1$ at $\tau$. The two factors $R^3$ in the squared slope
norms are identical. Thus, writing $B_r^i=B(x_i,r)$,
$$
 \int_{B_{\rho-H}\cap B_R^i}|\Delta q(t)|^2\,dx
 \le C_{\rm loc}^2
 \int_{B_\rho\cap B_{3R}^i}|\Delta q(t_0)|^2\,dx . \tag{S2}
$$
The left balls cover space, and at most $7^3$ of the enlarged
balls contain any point. Sum the inequalities. This bounds the
first line of (S1) with $C_1=\max(1,7^{3/2}C_{\rm loc})$.

If $R<H\le2R$, use the **physical** estimate first to the
midpoint on $B_\rho$, then from the midpoint on $B_{\rho-H/2}$.
The elapsed lengths are $H/2\le R$ and the final radius is
$\rho-H$. The constant $C_1^2$ covers both cases. No single
auxiliary chart is evolved over more than one normalized unit.
Integrate the velocity difference between $t_0,t$ on the fixed
ball $B_{\rho-H}$, contained in every intervening output ball.
Minkowski gives the second line of (S1), for either time sign.
The height scaling in (C3) is consistent with this factor,
since $R^{5/2}h=R^{3/2}H$.

At $t_0=0$ let $\rho\uparrow\infty$. Comparing first with the
zero graph, which belongs to the family, gives
$$
 \|q(t)\|_2\le C\|q[D]\|_2,\qquad
 \|\phi(t)\|_2\le\|\phi_0\|_2+C|t|\|q[D]\|_2. \tag{S3}
$$
In particular the physical quantities needed for whole-space
comparison are finite at every time. The same exhaustion for
any pair and either starting time gives the corresponding global
Lipschitz estimate in $H^1\times L^2$. Interchanging the times
gives the reverse global estimate on this family.

## Competitors and traces

Let $\psi$ be defined on the intervening open balls
$B_{\rho-|s'-t_0|}$ from $t_0$ to $t$, with full data agreeing
at $t_0$ on $B_\rho$. Suppose that it solves the same divergence
equation in distributions. The conclusion applies in either class
below.

* The state $(\psi,\partial_t\psi)$ is locally continuous in
  $\mathcal H^{7/4}$ and $Q(d\psi)>0$ pointwise.
* More generally assume [A11 (2)](A11-01.md). The state belongs
  locally to $L^\infty_t\mathcal H^{7/4}_x$ on compact subcylinders
  through the included faces, $Q(d\psi)>0$ almost everywhere and
  $(\partial_t\psi,\partial_x\psi)/\sqrt{Q(d\psi)}$ is locally
  integrable in the interior. Agreement uses the canonical state
  traces continuous locally in $\mathcal H^r$ for $0\le r<7/4$
  and weakly continuous at $7/4$. No momentum trace is assumed.

Then
$$
 (\psi,\partial_t\psi)(t)=(\phi,\partial_t\phi)(t)
        \quad\text{on } B_{\rho-H}. \tag{S4}
$$
Take $H>0$, the other case being immediate for given data.
At $x\in B_{\rho-H}$ choose $|x-x_i|<R$. There exists a radius
$$
 H<a_*<\min\{\rho-|x-x_*|,\ 4R-|t_0|-|x-x_i|\}.
$$
Indeed the second entry exceeds $2R$ and the first exceeds $H$.
At $t_0$ on $B(x,a_*)$ the chart agrees with the reference and
hence with $\psi$. At every intervening time $s'$ the ball about
$x$ of radius $a_*-|s'-t_0|$ lies in the stated competitor domain
and in $O_i(s')$, by $|s'|\le|t_0|+|s'-t_0|$. Under the dilation
(C3) the competitor becomes $R^{-1}\psi(R\tau,x_i+Rz)$ with the
same slope values. The local state bounds, traces and integrable
interior current transfer by fixed dilation, and the equation
transfers by the test pairing of (C6). The chart itself is
a timelike A10 solution with an allowed exterior constant.
Apply A11 (3) on the ball of radius $a_*/R$ at $t_0/R$.
Its two observation times may be two units apart. This gives
agreement on $B(x,a_*-H)$ at $t$ and proves (S4). The reference
alone is required to be everywhere timelike in the second case.

Exhaustion gives uniqueness on every common full-space interval
with matching data. Applying this comparison to two constructions
also removes dependence on the choice of admissible radius,
cutoffs or centers on their common interval. A height constant
may be restored after comparison if only slopes agree on the
connected base. A domain with an incoming side boundary need
not contain the comparison balls, as shown in
[the tests](A13-01-tests.md).
