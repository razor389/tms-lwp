# A11-01 · Local identification by rescaling

21 December 2026 · [Traces](A11-01-traces.md) · [Path estimate](A11-01-local.md) · [Result](A11-01.md)

We give a second application of (L2). It needs a single cutoff
at a time and no global summation or patching theorem.

## Statement

Let two heights $\psi^0,\psi^1$ on the open spatial balls
$B_{R-b}$ at $t=t_0+\epsilon b$, $0\le b\le H$, $0<H<R$,
$\epsilon=\pm1$, satisfy (T1)–(T2) locally with (T1) up to
included time faces. Thus the endpoint states are locally bounded
in $L^\infty_t\mathcal H^s_x$, $s=7/4$, with $Q>0$ a.e. and
locally integrable graph current solving the divergence equation
in the interior. Use the canonical traces of (T8). Suppose
$Q(d\psi^0)>0$ pointwise throughout these balls, including the
faces. Then
$$
 \begin{split}
   (\psi^1,\partial_t\psi^1)=(\psi^0,\partial_t\psi^0)
          &\quad\text{at }t_0\text{ on }B_R\\
   \Longrightarrow\quad
   (\psi^1,\partial_t\psi^1)=(\psi^0,\partial_t\psi^0)
          &\quad\text{at }t_0+\epsilon b\text{ on }B_{R-b}
                    \quad(0\le b\le H).
 \end{split} \tag{S1}
$$
For $H=0$ the statement for given traces is immediate.
All data include the height. Agreement of slopes alone suffices
for agreement up to a common additive height difference, by
subtracting the initial constant on the connected ball.

In particular any A10 graph on $I$ is eligible as $\psi^0$
for **every** $D\in\mathcal B_\delta$ and arbitrary included
$t_0,t_0+\epsilon H\in I$. We also recover local strong endpoint
continuity for a single (T1)–(T2) solution near each point where
its continuous slope is timelike. No positivity assertion is
made elsewhere without comparison to a timelike solution.

## Scaling a single state path

Work first on a compact cylinder with a little extra spatial
room and with (T1) on the larger cylinder. Fix a base time $t_*$
and centers $y$ in a compact spatial set in its interior, such
that $p=d\psi(t_*,y)$ ranges in $|p|\le A_1$, $Q_p\ge q_1>0$.
These plane bounds are fixed **before** choosing the radius.
They can differ from the parameters used to construct a given
reference solution. Use (T8)–(T9) and let $M$ bound the spatial
$H^s$ norms of $q=d\psi$ localized by one fixed cutoff equal
to one on a neighborhood of all these centers throughout the
time interval. All times include their canonical state values.
In the following $C$ may depend on these local bounds and gaps.

For small $0<\rho\le1$ put $\sigma=(t-t_*)/\rho$,
$z=(x-y)/\rho$, $c_y=\psi(t_*,y)$ and
$$
 \Psi(\sigma,z)=\rho^{-1}(\psi(t_*+\rho\sigma,y+\rho z)-c_y),
 \qquad f_y=\Psi-p_0\sigma-p_{\rm sp}\cdot z .
$$
The spacetime slopes of $\Psi$ are precisely $q(t,x)$.
The graph metric in the rescaled variables for $\Psi$ has
components $(m+q\otimes q)(t,x)$, with the common ambient
dilation removed. The solved equation is preserved because
both $\partial_\sigma^2\Psi$ and $\mathcal A(d\Psi)$ acquire
one factor $\rho$ relative to the physical second derivatives.
For $\chi\in C_c^\infty(B(0,2))$ equal to one near
$\overline B(0,1)$ use the global state
$$
 E_y(a)=\chi(z)(f_y,\partial_\sigma f_y)(\epsilon a,z),
       \qquad 0\le a\le d\le1/2 . \tag{S2}
$$
Take $\rho,d$ so the required spatial and one-sided time intervals
are available. The sign affects the elapsed parameter alone.

For a fixed smooth compact $\zeta$ in the doubled unit ball we have
$$
 \|\zeta(z)(q(t,y+\rho z)-q(t,y))\|_{H^s_z}
              \le C_\zeta M\rho^{1/4}. \tag{S3}
$$
To see this apply Fourier inversion to the physical cutoff slope.
For $|\xi|\le\rho^{-1}$ the $H^2_z$ norm of
$\zeta(z)(e^{i\rho z\cdot\xi}-1)$ is at most $C_\zeta\rho|\xi|$
by the product rule. Cauchy–Schwarz gives the factor
$$
 \rho\left(\int_{|\xi|\le\rho^{-1}}
            |\xi|^2\langle\xi\rangle^{-2s}\,d\xi\right)^{1/2}
 \lesssim \rho^{s-3/2}.
$$
For higher physical frequencies the whole-space $H^s_z$ norm
before applying $\zeta$ costs at most $CM\rho^{s-3/2}$ by
Plancherel, since $\langle\rho\xi\rangle\lesssim\rho|\xi|$
there and the $L^2$ scaling is $\rho^{-3/2}$. The omitted value
at the center has the same bound by Cauchy–Schwarz on the
Fourier $L^1$ tail. Multiplication by $\zeta$ is bounded as in
[M6](A11-01-momentum.md). These bounds include the low output.

With $v=\partial_t\psi$, $W=\partial_x\psi$, $t=t_*+\rho\sigma$,
$$
 \begin{aligned}
 f_y(\sigma,0)&=\int_0^\sigma(v(t_*+\rho b,y)-p_0)\,db,\\
 f_y(\sigma,z)&=f_y(\sigma,0)
     +z\cdot\int_0^1(W(t,y+\theta\rho z)-p_{\rm sp})\,d\theta .
 \end{aligned}
$$
The pointwise identities follow from (T8) and continuity of the
state below the endpoint with $r>3/2$, integrating the height
in time and in space. Apply (S3) also at scale $\theta\rho$
with the fixed cutoffs $z_j\chi$ and $z_j\partial_i\chi$.
The spatial differences vanish for $\theta=0$. One can first
use smooth spatial approximations, then pass in $C^0$ and by
weak lower semicontinuity in $H^s$. This controls both the
height and the gradient term $(\partial_z\chi)f_y$. Together
with (S3) on both slope components and (T9) it yields
$$
 \sup_{a\le d}\|E_y(a)\|_{\mathcal H^s_z}
  \le C_\chi\left(M\rho^{1/4}+
       \sup_{0\le b\le d}|q(t_*+\epsilon\rho b,y)-p|\right)
  \le C\rho^{1/4}. \tag{S4}
$$
The constants are uniform in the centers and $d$. The first
component uses $\|w\|_{H^{s+1}}\simeq\|w\|_2+\|\partial_z w\|_{H^s}$.

Choose $\rho$ sufficiently small for the A10 threshold at the
chosen plane bounds. Then $E_y(a)\in\mathcal B_\delta$ for
all $a$. It is continuous in $\mathcal H^0_z$ by the lower-order
continuity with $\rho$ fixed. On $B(0,1)$ the solved system (T8)
gives exactly (L1) with $g_0=0$, also at $a=0$ by the one-sided
trace result. Consequently (L2) gives
$$
 E_y(a)=\mathcal S^p_{\epsilon a}E_y(0)
                \quad\text{on }B(0,1-a),\qquad 0\le a\le d . \tag{S5}
$$
This identifies the given graph there after restoring its affine
part, height constant and scale. For one timelike base point,
restrict (S5) to a fixed smaller spatial ball, for example
$B(0,1/3)$, and use both available time directions. A10 (2)
and its regularity statement, followed by fixed cutoffs and
inverse scaling, give $\psi\in C_tH^{s+1}_{x,\mathrm{loc}}\cap
C_t^1H^s_{x,\mathrm{loc}}\cap C_t^2H^{s-1}_{x,\mathrm{loc}}$
on the resulting neighborhood, one-sided at a time face.
The two directions start from the same state in (S5).

## Propagation with the exact radius

Use $H<R'<R$ and the closed set of agreement times from (L4).
Lower-order continuity from (T8) suffices for closedness. At
$b_*<H$ in this set put $L=R'-b_*$ and $t_*=t_0+\epsilon b_*$.
The reference has a positive minimum of $Q$ on $\overline B_L$
at $t_*$. Both states have the same continuous slopes and height
there by agreement and the spatial gap to the outer ball. There
is a common short cylinder over a slightly larger ball for
(T1), using a finite cover of the compact base and reducing the
time length. Thus one choice of plane bounds, then one $\rho<L$,
works in (S2)–(S5) for both solutions and **all** centers
$y\in\overline B_{L-\rho}$. Reduce $\rho$ to keep the doubled
balls in the spatial neighborhood and the time length $\rho/2$
within the available cylinder and $H-b_*$.

At each $y$ the two affine parts and $c_y$ coincide. The two
cutoff inputs at $a=0$ agree on $B(0,1)$ because $B(y,\rho)
\subset B_L$. They may differ on the annulus. Apply (R4) to
these two constructed evolutions and (S5) to each solution.
For $0\le a\le1/2$ this gives physical agreement at
$t_*+\epsilon\rho a$ on the union
$$
 \bigcup_{y\in\overline B_{L-\rho}} B(y,\rho(1-a))=B_{L-\rho a}.
 \tag{S6}
$$
The equality follows by radial projection onto the closed ball
of centers and the triangle inequality. No summability in $y$
is used. This extends agreement through $b_*+\rho/2$.
Closedness and exhaustion by $R'$ prove (S1). In particular
no spacetime bound, approximation property or strong endpoint
continuity was imposed on the second graph.
