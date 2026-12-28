# L9-02 · Comparing smooth graphs by finite data increments

24 December 2026 · [L9](L9.md) · [Conventions](../notes/notation.md)
· [Jacobi forcing](M0-09-result.md)

## Statement

Assume the smooth construction and integer bounds (L9.1)–(L9.4).
We use only the one-graph assertions in C, separately for each
smooth datum. We derive a comparison uniform in the higher norms,
then estimates at all positive real slope orders. The construction
and its integer bounds use neither of these conclusions.

Use $|p|\le A_1$, $Q_p\ge q_1>0$ and the chart $y=C_pX$ renamed
$(t,x)$ with $q=dF$. Write $\rho=1+\gamma$, $2/3\le\gamma\le3/4$.
Define for a slope $z$ on one slice
$$
 \mathfrak a_\gamma(z)=
 \|z\|_{H^\rho}+
 \mathbf1_{\{\gamma=2/3\}}
 \big\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_j z\|_2)_{j\ge0}\big\|_{\ell^6}.
$$
Use smooth compatible data $q^{\rm in}\in H^\infty$ at zero with
$\mathfrak a_\gamma(q^{\rm in})$ sufficiently small. Constants
and the threshold allow the fixed plane bounds, profiles and
the L7 gap dependence. We may decrease the threshold by fixed
factors below. It is independent of all higher norms, comparison
radii and requested derivative orders. On $I=[-1,1]$ we get
for the same plane and both normalized time directions
$$
 \sup_I\|q^1-q^0\|_2
 \lesssim \|q^{1,\rm in}-q^{0,\rm in}\|_2 .                      \tag{1}
$$
Each solution satisfies, with the supremum inside the sum,
$$
 \|q\|_{X_a(I)}
 =\left(\sum_{j\ge0}\mu_j^{2a}\sup_I\|P_j q(t)\|_2^2\right)^{1/2}
 \lesssim_a\|q^{\rm in}\|_{H^a},\qquad 0<a<\infty .               \tag{2}
$$
In physical coordinates $X=(t_{\rm ph},x_{\rm ph})$ write
$\phi=c+p\cdot X+f$. For two such graphs allow **different**
planes and arbitrary constants. Take both physical initial
perturbation slopes sufficiently small in $\mathfrak a_\gamma$.
For $s,t\in[-1,1]$ in physical time, $d=|t-s|<R$ and
$B_R=B(x_*,R)$ an arbitrary physical ball, set
$\Delta\phi=\phi^1-\phi^0$. Then
$$
 \begin{aligned}
 \|d_X\Delta\phi(t)\|_{L^2(B_{R-d})}
     &\lesssim \|d_X\Delta\phi(s)\|_{L^2(B_R)},\\
 \|\Delta\phi(t)-\Delta\phi(s)\|_{L^2(B_{R-d})}
     &\lesssim d\,\|d_X\Delta\phi(s)\|_{L^2(B_R)} .                \tag{3}
 \end{aligned}
$$
All slope norms include the time component. Norms use positive
components and Lebesgue measure in the indicated coordinates.
We work only with smooth solutions here.

## The global comparison

First fix the plane and the two smooth traces. Join these traces
linearly, also interpolating their initial heights. Let $q_\theta$
be the exact slope with parameter $\theta\in[0,1]$. Convexity keeps
the size small. By L7 and L9 all solutions are defined on $I$
with $Q(p+C_p^Tq_\theta)\ge3Q_p/4$, small $E$ and mass at most
one on each half. Each fixed integer Sobolev norm is uniformly
bounded along this family, possibly in terms of the two high norms.

For one increment $0<\delta\le1-\theta$ abbreviate $q=q_\theta$,
$z=q_{\theta+\delta}-q_\theta=dV$, where $V$ is the height increment.
First we only need
$$
 \sup_I(\|z\|_{H^2}+\|\partial_t z\|_2)\le C_{\rm pair}\,\delta .       \tag{4}
$$
Indeed in the solved system of [L0-01 (G2)](L0-01-geometry.md),
$$
 \partial_t z=\mathsf A^i(q)\partial_i z+
 \left(\int_0^1 d\mathsf A^i_{q+\tau z}[z]\,d\tau\right)
                  \partial_i q_{\theta+\delta}.
$$
The second term is a matrix times $z$. Its matrix and the
principal coefficients have bounded spatial derivatives through
order two by the smooth bounds above, for example using $H^5$.
The time derivative of $\mathsf S(q)$ is also bounded by (G2).
Commute at most two spatial derivatives. Once a derivative hits
a principal coefficient the remaining order on $z$ is at most
two. Pair each row with the positive symmetrizer $\mathsf S(q)$
of L9 and integrate the symmetric leading term by parts. The
absolute energy derivative is at most a pair-dependent constant
times the energy. This proves (4) by Gronwall and substitution
in the equation. Only this preliminary estimate uses the pair
of high norms.

We can subtract a **fixed** constant from $V$ to take $V(0)$
in $L^6$. In fact the spatial gradient $g_0$ is curl free in
$L^2$. Invert it with $-\mathrm i\xi\cdot\widehat g_0/|\xi|^2$
on $1/N<|\xi|<N$. The gradients converge in $L^2$ by Plancherel,
so the functions are Cauchy in $L^6$ by the slice inequality
after [M0-09 (2)](M0-09-result.md). The limiting gradient is
$g_0$ and the difference from $V(0)$ is constant. Integrate the
time component of $z$ in $H^1$ to retain this representative.
For $a_q=Q(p+C_p^Tq)^{-1/2}$ use
$\|\partial_{t,x}(a_q^{\pm1})\|_3\lesssim (|p|+E)E$
by (G2)–(G3). Sobolev and the product rule in both directions
give $\|d(a_q V)\|_2\simeq\|z\|_2$ on every slice with uniform
constants.

Use the physical divergence flux transported by the constant
chart,
$$
 \mathcal P(v)=C_p Q(P_v)^{-1/2}m^{-1}P_v,\qquad
 P_v=p+C_p^Tv,\qquad d\mathcal P_v=a_v H_v .
$$
The last identity follows from differentiating the physical
flux and $C_p(m+P_v\otimes P_v)^{-1}C_p^T=H_v$.
Both $\mathcal P(q+z)$ and $\mathcal P(q)$ have zero coordinate
divergence. Thus for
$\mathcal R=\mathcal P(q+z)-\mathcal P(q)-a_q H_q z$,
$$
 \begin{aligned}
 (\square_{\mathbf g}+\Theta:\Theta)(a_q V)
    &=\partial_\alpha(a_q H_q^{\alpha\beta}\partial_\beta V)
      =-\partial_\alpha\mathcal R^\alpha,\\
 |\partial\mathcal R|&\lesssim
       |z||\partial z|+|z|^2(|\partial q|+|\partial z|),
       \qquad \partial=\partial_{t,x}.                          \tag{5}
 \end{aligned}
$$
For the first identity use $\varrho_q a_q=Q_p^{-1/2}$ and
$(\square_{\mathbf g}+\Theta:\Theta)a_q=0$ from [M0-09](M0-09-result.md).
The product rule leaves $a_q\square_{\mathbf g} V+2H_q(da_q,dV)$,
which equals the displayed divergence by the density identity. The second line follows by differentiating the
integral Taylor remainder in **all** coordinate directions.

Consequently $\|\partial\mathcal R\|_{L^1_I L^2_x}
\lesssim_{\rm pair} \delta^2$ by (4), $H^2\subset L^\infty$ and the
uniform smooth bounds along this particular segment. The forced
estimate [M0-09 (4)](M0-09-result.md) on each half with
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$ in its current
now gives
$$
 \sup_I\|z\|_2
 \le C \delta\,\|q^{1,\rm in}-q^{0,\rm in}\|_2 + C_{\rm pair} \delta^2 .     \tag{6}
$$
Only the first constant must be uniform. Sum along $N$ equal
increments of length $1/N$. The second term sums to
$C_{\rm pair}/N\to0$. This proves (1) without assuming
differentiability of the solution map. The dependence in (4)
would prevent using that estimate alone in (1).

## Real slope orders

Let $q^{[j]}$ be the **exact** solution from
$\mathsf S_j q^{\rm in}$. This trace is compatible. Apply the
multiplier to the slope and take a spatial primitive at zero
if the height has no $L^2$ hypothesis. The trace norm
$\mathfrak a_\gamma$ grows by at most $\max(1,\|\chi\|_\infty)$
by Plancherel, so a fixed threshold suffices. For integer $m>a$
and $j\ge1$, apply (1) to the difference and (L9.4) to
the smoother solution. Thus
$$
 \sup_I\|P_j q(t)\|_2
 \lesssim_m \|(1-\mathsf S_j)q^{\rm in}\|_2+
      \mu_j^{-m}\|\mathsf S_j q^{\rm in}\|_{\dot H^m}.
$$
Use the actual zeroth order bound for $j=0$. With
$d_l=\mu_l^a\|P_lq^{\rm in}\|_2$, the right side multiplied
by $\mu_j^a$ is bounded up to a constant by
$$
 \sum_{l\ge j}2^{-a(l-j)}d_l+
       \sum_{0\le l\le j}2^{-(m-a)(j-l)}d_l .                    \tag{7}
$$
Indeed $\mathsf S_j$ telescopes and the ball only requires an
upper bound on its derivative. For $j=0$ use
$\|q^{\rm in}\|_2\le\sum_l\mu_l^{-a}d_l$. Young and finite
overlap give (2). This proof retains an explicit tail bound
before the square sum. At $a=0$ its first kernel loses summability.
Order zero here uses (1) and $\sup_I\|q\|_2$, with no $X_0$ claim.
In particular for $s>11/4$ use $\gamma=3/4$ in the hypotheses
and $a=s-1$ in (2).

## Local agreement in the physical chart

For two $C^2$ timelike minimal graphs on a compact physical
cone, put $W=\phi^1-\phi^0$, $P_i=d_X\phi^i$ and
$\mathbf g_i=m+P_i\otimes P_i$. Harmonicity follows directly
from the trace of the graph connection. Therefore
$$
 \square_{\mathbf g_0} W
  =(\mathbf g_0^{-1}-\mathbf g_1^{-1})^{\alpha\beta}
                      \partial_{\alpha\beta}\phi^1,\qquad
 |\square_{\mathbf g_0} W|\le C_{\rm cone}|d_X W| .
$$
Use the algebraic inverse difference with
$\mathbf g_1-\mathbf g_0=d_X W\otimes P_1+P_0\otimes d_X W$.
This uses only the two individual timelike margins.

Take $T=-n\mathbf g_0^{-1}dt_{\rm ph}$ future directed with the
shift retained, $S=d_X W\otimes d_X W-\mathbf g_0
\mathbf g_0^{-1}(d_X W,d_X W)/2$, and
$\mathfrak j^\alpha=-S^\alpha{}_\beta T^\beta$.
The face density $\sqrt{Q(P_0)}\mathfrak j^0\,dx_{\rm ph}
=S(T,T)d\mu_g$ is comparable to $|d_X W|^2dx_{\rm ph}$ on the cone.
In a $T$-orthonormal frame the time component is
$((TW)^2+|\nabla W|_g^2)/2$ and dominates $|TW||\nabla W|_g$.
Thus $\mathfrak j$ is future causal or zero, and
$m(\mathfrak j,\mathfrak j)\le\mathbf g_0(\mathfrak j,\mathfrak j)\le0$.
In particular $|\mathfrak j^{\rm sp}|\le\mathfrak j^0$ in physical
coordinates. Its coordinate divergence with the density equals
$$
 -\sqrt{Q(P_0)}
   \big((\square_{\mathbf g_0} W)TW+
            S^{\alpha\beta}\mathbf D_\alpha T_\beta\big)
$$
and is bounded by $C_{\rm cone}|d_X W|^2$.

At $s+\epsilon \tau$ on the shrinking $B_{R-\tau}$, $\epsilon=\pm1$,
differentiate the face integral in $\tau$. The boundary term in
Euclidean area is
$-\sqrt{Q(P_0)}(\mathfrak j^0+\epsilon\omega\cdot\mathfrak j^{\rm sp})$
for the outward unit vector $\omega$, hence nonpositive.
Gronwall shows that matching slopes on the base give matching
slopes throughout, and the heights differ by their initial
constant. This argument establishes local agreement without
a decay condition. The cone-dependent Gronwall constant by
itself would be insufficient for (3).

## A uniform comparison on balls

Work in physical coordinates from now on. A physical solution
from small data lives for at least one unit in either direction
since $0<n_p\le1$. The norm $\mathfrak a_\gamma$ of each
physical perturbation trace at any time $s$ in the interval
is bounded by a fixed multiple of its original size. For this
claim apply L7-04 (1), (8) on each normalized half. At equality
$\mu_j^{5/3}\|P_j q(t)\|_2\le c_j(J)$ on a half $J$,
so the weighted norm follows too. For a physical trace the
affine change has slope matrix $C_p^T$, spatial map $D_p$,
uniform determinant bounds and a translation. An output block
meets only input blocks with $|j-l|\le C$ including the ball,
by uniform singular value bounds. This proves norm equivalence
also for the polynomial weights, in either direction.
The same argument transfers (1) on any common plane in the
permitted family, starting at a translated data face.

We give the details for $d\le1$. Decrease the original data
threshold so all traces at $s$ can restart with room for
perturbations, also for plane bounds $|p|\le A_1$,
$Q_p\ge q_1/2$. Fix $\delta_*>0$ depending only on the plane
bounds so the segment between any two permitted original slopes
with $|p^1-p^0|<\delta_*$ stays in this enlarged set, by the
Lipschitz bound for $Q$ on the compact ball. If the separation is
at least $\delta_*$, take the perturbation suprema below $\delta_*/4$
by Sobolev. Then $|d_X\Delta\phi|$ is comparable to $|p^1-p^0|$
on each slice. This gives the first bound in (3) by volume.

For near planes interpolate the two **physical** data at $s$,
height and velocity together. The new planes are
$p_\theta=(1-\theta)p^0+\theta p^1$. The perturbation slopes
are convex combinations in physical coordinates and are small
after every change of chart. Denote the resulting exact graphs
by $\phi_\theta$. The end graphs agree with the two given
ones by local agreement. A change of initial face merely changes
the affine constant and translates the normalized spatial variable.

Write $v=\Delta\phi(s)$, $w=\partial_{t_{\rm ph}}\Delta\phi(s)$.
For every $\eta>0$ there are smooth compactly supported $v_*,w_*$
agreeing with $v-\bar v,w$ on $B_R$, $\bar v$ the ball average,
with
$$
 \|\partial_x v_*\|_2+\|w_*\|_2
   \le C\|d_X\Delta\phi(s)\|_{L^2(B_R)}+\eta .                   \tag{8}
$$
To see this, extend $v-\bar v$ on $R<r<3R/2$ by reflection
$r\mapsto2R-r$ with a cutoff one near $R$ and zero near $3R/2$,
of derivative $O(1/R)$. The reflection Jacobian in either
direction is bounded. For the cutoff use
$\|v-\bar v\|_{2,B_R}\lesssim R\|\partial_x v\|_{2,B_R}$.
Indeed apply Jensen to the average of $v(x)-v(y)$, integrate
the derivative along the segment, and split at its midpoint.
For the first half change $x$ to the segment point with
Jacobian at least $1/8$, for the second change $y$.
To smooth the seam, blend the actual exterior data into the
reflection across a collar of width $\epsilon\ll R$ outside
the ball, using the actual data on a smaller collar.
The two values differ by $O_{v,R}(\epsilon)$ there, so the
gradient cost of this change tends to zero in $L^2$. Cut off
the actual velocity outside the same ball using a collar of
width $\epsilon$ as well. This proves (8).

At $\theta=i/N$, compare $\phi_\theta$ to the graph from
its data plus $(v_*,w_*)/N$ **on the same plane** $p_\theta$.
For fixed extensions all their norms are finite. The small
trace condition holds with the required margin for all $i$
once $N$ is sufficiently large. Inside $B_R$ the new trace is
the trace of $\phi_{\theta+1/N}$ up to a constant. By local
agreement their slopes agree on $B_{R-d}$ at $t$. Apply the
physical version of (1) to the same-plane pair. Thus
$$
 \|d_X(\phi_{\theta+1/N}-\phi_\theta)(t)\|_{L^2(B_{R-d})}
 \lesssim N^{-1}(\|\partial_x v_*\|_2+\|w_*\|_2).
$$
Sum over the mesh, then send $\eta\downarrow0$ in (8).
There is no uniform bound required on the higher extension
norms or on the number of steps. The sum uses global
observations only for entire small perturbations on their own
planes. No extension of a background metric from a cone enters.

For $1<d\le2$ use two successive steps with radii reduced by
the elapsed physical times. The original solutions have the
required small traces at the intermediate face. The second
line of (3) follows by integration at fixed physical position,
since the final ball lies inside all intermediate balls.
This comparison gives no assertion for an arbitrary rough
competitor. In particular, controlling the smooth solutions
on these balls is distinct from justifying a rough restart.

## Versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L9.md) | A–C | 85F5DAB69D4A |
| [Chart](../notes/notation.md) | Plane transform and signs | F19C3033D2F3 |
| [Solved system](L0-01-geometry.md) | (G1)–(G3) | C4F7A45D3F07 |
| [One-form current](L1-01-current.md) | (C1)–(C4) | 5E965E162F25 |
| [Count](L7-04-result.md) | (1), (7)–(8) | 8BC8E2A85622 |
| [Higher orders](L8-04-result.md) | (1)–(2) | 0100205AC34C |
| [Forced Jacobi](M0-09-result.md) | (1)–(4), conversion | 7400816B4E6F |
| [Independent construction](L9-01-construction.md) | (C1)–(C11) | 97745D9A1C3D |
| [Parent comparison](../../tex/evolution.tex) | ev:balls, ev:side, ev:cone, ev:vertical, ev:jacobi, ev:variation, ev:quotient | 8E3D0C10B86B |
