# L8-04 · Higher energies and the mixed cubic source

24 December 2026 · [Card](L8.md) · [Conventions](../notes/notation.md)
· [Commutation](L8-01-commutation.md) · [Energy](L8-02-energy.md)
· [Fresh review](L8-03-audit.md)

## Result on a given graph

Use the original slices in $y=C_p X$ renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$.
Let $q=dF\in C(J,H^\infty)$ on a smooth exact minimal graph,
$J$ a closed interval of length in $(0,1]$. Assume
$$
 2/3\le\gamma\le3/4,\qquad
 E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon,\qquad
 \mathcal I(J)=\int_J B^2\,dt\le1,\qquad
 B^2=\sum_{j\ge0}\mu_j\|P_jq(t)\|_\infty^2,\quad \mu_j=2^j .
$$
Use positive component norms in $dx,dt$. Let $m$ denote an integer
order here, and set $V_r=\mathbf D^{r-1}\Theta$ for $r\ge1$,
with derivatives ordered outermost first. For $m\ge2$ put
$$
 W=V_{m-1},\quad w_A=W(e_{a_1},\ldots,e_{a_m}),\quad
 G_{A,\nu}=(V_m)_{\nu I}e_{a_1}^{i_1}\cdots e_{a_m}^{i_m},
 \quad I=(i_1,\ldots,i_m).
$$
All contracted indices range from zero to three. Keep $\nu$ free
in coordinates. Use the full L0 frame. For every closed interval
$K\subseteq J$ of length $h>0$ put
$$
 \mathcal LG=(\mathbf D^\nu G_\nu,dG),\qquad
 \mathcal E_K(G)=\sup_K\|G\|_2+\|\mathcal LG\|_{L^1_KL^2_x},\qquad
 \kappa_K=h^{2\gamma-1}H_\gamma(K)^2
$$
using $b_l(K),H_\gamma(K),D_j(K),c_j(K)$ of [L7-04](L7-04-result.md).

**Orders two and three.** All four tests (L8.1)–(L8.4) hold.
In particular (L8.3) includes the full $W$ and the power of $h$
at both ends of the regularity range.

**Extension.** For every integer $m\ge2$, every $s_0\in K$,
$$
 \begin{aligned}
 \mathcal E_K(G)&\lesssim_m \|q(s_0)\|_{\dot H^m},\\
 \big\||V_{r_1}|\,|V_{r_2}|\,|V_{r_3}|\big\|_{L^1_KL^2_x}
   &\lesssim_m\kappa_K\mathcal E_K(G),
 \qquad r_i\ge1,\quad r_1+r_2+r_3=m+1 .                         \tag{1}
 \end{aligned}
$$
For every $t_0\in J$ and integer $m\ge0$,
$$
 \sup_J\|q(t)\|_{\dot H^m}\lesssim_m\|q(t_0)\|_{\dot H^m},
 \qquad
 \sup_J\|q(t)\|_{H^m}\lesssim_m\|q(t_0)\|_{H^m}.                 \tag{2}
$$
Here $\dot H^0=L^2$. For $m\ge2$ we will also obtain
$\|\mathcal LG(t)\|_2\lesssim_m B(t)^2\|G(t)\|_2$ by a separate
slice estimate. The mixed products in (1) enter from $m=4$ on.

There is one $\varepsilon>0$ for all these orders. It depends
only on the plane bounds and fixed cutoffs and profiles in the
finite set of L0–L7 estimates used below. Constants may also
depend on $m$. All are uniform in the displayed range of
$\gamma$, higher norms, truncations, lengths and time direction.
No existence statement enters these estimates.

## Trace and exterior derivative

Use $H=H_q=\mathbf g^{-1}$, $\Theta=a_q\partial q$ with the
upward normal, and
$\mathbf R_{\alpha\beta\mu\nu}
 =\Theta_{\alpha\mu}\Theta_{\beta\nu}-\Theta_{\alpha\nu}\Theta_{\beta\mu}$.
On a covariant tensor $U$ write
$(\mathscr R_{\mu\nu}U)_I
 =-\sum_b\mathbf R^\sigma{}_{i_b\mu\nu}U_{I[b\mapsto\sigma]}$.
This is the commutator in coordinates, including all derivative
slots of $U$. By Codazzi and $H^{\mu\nu}\Theta_{\mu\nu}=0$,
$\mathbf D^\nu\Theta_{\nu\beta}=0$. Hence
$$
 \begin{aligned}
 \square_{\mathbf g}\Theta_{\alpha\beta}
 &=H^{\mu\nu}(\mathscr R_{\mu\alpha}\Theta)_{\nu\beta}\\
 &=-(\Theta H\Theta H\Theta)_{\alpha\beta}
     -(\Theta:\Theta)\Theta_{\alpha\beta}
     +(\Theta H\Theta H\Theta)_{\alpha\beta}\\
 &=-(\Theta:\Theta)\Theta_{\alpha\beta}.
 \end{aligned}                                                   \tag{3}
$$
The first cube uses $\mathbf{Ric}=-\Theta H\Theta$ and
$H^{\mu\nu}\mathbf R^\sigma{}_{\nu\mu\alpha}
 =-\mathbf{Ric}^{\sigma}{}_\alpha$.
Here $\Theta:\Theta=\operatorname{tr}(H\Theta H\Theta)$ is signed.

Move the inner wave derivative through $\mathbf D_\alpha$,
then the outer one. With $\square_{\mathbf g}=\mathbf D^\mu\mathbf D_\mu$,
$$
 \begin{aligned}
 (\square_{\mathbf g}\mathbf D U)_{\alpha I}
 -\mathbf D_\alpha(\square_{\mathbf g}U)_I
 =H^{\mu\nu}\big\{(\mathscr R_{\mu\alpha}\mathbf D U)_{\nu I}
            +\mathbf D_\mu(\mathscr R_{\nu\alpha}U)_I\big\}.       \tag{4}
 \end{aligned}
$$
The first action includes $\nu$, producing
$\mathbf{Ric}^\sigma{}_\alpha\mathbf D_\sigma U_I$.
The last derivative is covariant in all slots, including $\nu,\alpha$.
It contributes both $\mathbf D\mathbf R$ on $U$ and a second
curvature action on the $I$ slots of $\mathbf D U$. At $U=\Theta$
these terms and $\mathbf D$ of (3) all have size
$O(|\Theta|^2|\mathbf D\Theta|)$. Putting an original form slot
first instead would already require
$\mathbf D_\nu\mathbf D_\alpha\Theta_{\beta\eta}
 =\mathbf D_\beta\mathbf D_\nu\Theta_{\alpha\eta}
   +(\mathscr R_{\nu\beta}\Theta)_{\alpha\eta}$
by Codazzi. We use (4) throughout.

Taking trace and curl of $G_A$ therefore gives, before the
terms where the derivative hits a frame column, precisely
$(\square_{\mathbf g}W)(e_A)$ and
$(\mathscr R_{\mu\nu}W)(e_A)$ for curl in order $\mu,\nu$.
Here $e_A$ denotes the list of contracted columns. In the
product rule each differentiated column has full covariant
derivative $O(B^2)$ by [L0-01 (G10)](L0-01-geometry.md).
Gauss, $\mathbf D H=0$ and induction in (4) yield
$$
 |\mathcal LG|\lesssim_m B^2|G|+
     \sum_{r_1+r_2+r_3=m+1,\ r_i\ge1}|V_{r_1}||V_{r_2}||V_{r_3}| .
                                                                  \tag{5}
$$
At $m=2,3$ the only triples up to order are $(1,1,1)$ and
$(1,1,2)$ respectively, giving (L8.1). At $m=4$ there is also
$(1,2,2)$. See the [independent commutation](L8-01-commutation.md)
for tests of the slots. Discarding differentiated curvature
would change the equation.

## Comparing positive slice norms with one threshold

Write $D^{[m]}=\|\partial_x^m q\|_2=\|q\|_{\dot H^m}$ with all
ordered spatial derivatives. We need
$$
 \|G\|_2\simeq_m\|V_m\|_2\simeq_m D^{[m]},\qquad
 \|w\|_6\lesssim_m D^{[m]}.                                      \tag{6}
$$
The first comparison is pointwise before integration by L0.
For the second, [L0-01 (G2)](L0-01-geometry.md) solves
$\partial_t q=\mathsf A^i(q)\partial_iq$ by dividing by
$H^{00}$, retaining the mixed $H^{0i}$ terms. Inductively the
coordinate entries of $V_r$ are sums of
$$
 A(q)\prod_{b=1}^d \partial_x^{s_b}q,\qquad
 s_b\ge1,\qquad\sum_b s_b=r ,                                    \tag{7}
$$
with uniformly smooth tensor coefficients. A time derivative
on a factor uses the solved equation before expansion.
Connection terms add one derivative factor since
$\mathbf\Gamma^\kappa_{\alpha\beta}=U_q^\kappa\partial_\alpha q_\beta$.
For the rows with the first $r$ slots spatial the linear term
is $a_q\partial_x^r q$ with the last component arbitrary.
The quadratic terms have coefficients $O_m(|p|+E)$ since
$\partial_q a_q$, $U_q$ and $\partial_q\mathsf A^i$ vanish at
$p=q=0$. This retains terms linear in the tilt.

For total order $m$, Hölder with exponents $2m/s_b$ bounds the
product in $L^2$ by $C_m\|q\|_\infty^{d-1}D^{[m]}$. Indeed for
$Z_j=\|\partial_x^j q\|_{2m/j}$, $Z_0=\|q\|_\infty$,
integration by parts in one ordered derivative gives
$Z_j^2\le C_m Z_{j-1}Z_{j+1}$ for $0<j<m$. This uses the
derivative of $|u|^{2m/j-2}u$, Hölder and division by
$Z_j^{2m/j-2}$. Apply first to compact inputs and pass by
high Sobolev approximation. Discrete convexity of
$\log Z_j-j(m-j)\log(C_m)/2$ gives the bound, with zero input
immediate. This proves the upper estimate for $V_m$.
The spatial derivative of every coordinate term (7) of order
$m-1$ has total order $m$. Apply the slice Sobolev inequality
of [M0-09 after (2)](M0-09-result.md) before contracting with
the bounded frame to get the second estimate of (6).
The same $L^6$ bound holds for a pure product without $A$.

For fixed $m=2,3$ one can absorb $C_m E D^{[m]}$ in the spatial
rows. For arbitrary orders this would impose a new threshold
at each $m$. Here is a uniform alternative, rechecking the
spatial segment argument of [the parent](../../tex/evolution.tex).

On the original slice,
$$
 \|q\|_\infty+\|q\|_{\dot H^{3/2}}+
 \sup_x\int_{\mathbb R^3}\frac{|\partial_x q(y)|}{|y-x|^2}\,dy
 \lesssim E .                                                     \tag{8}
$$
For the integral use $L^2$ outside the unit ball and $L^{10/3}$
inside, since $2\cdot10/7<3$. The derivative in $L^{10/3}$
costs at most $C\sum_{l\ge0}\mu_l^{8/5}\|P_lq\|_2\lesssim E$
as $1+\gamma\ge5/3>8/5$. If $D^{[m]}>0$, dilate $q(x)$ to
$q(\rho x)$ and $V_r(x)$ to $\rho^r V_r(\rho x)$ with
$\rho=(D^{[m]})^{-1/(m-3/2)}$. This normalizes $D^{[m]}=1$
and preserves (7), (8) and the spatial connection equations.
Only these slice facts will be used in the scaled variables.

Set $p_r=2m/r$ for $1\le r\le m$ and $\beta_r=(2m-1/2)/r$
for $1\le r<m$. Then $\|V_r\|_{\beta_r}\lesssim_m1$ for
$r<m$. Indeed the spatial Bernstein power
$r+3/2-3/\beta_r$ is strictly between $3/2$ and $m$
(check $r=1,m-1$). Sum the estimates for $\partial_x^r q$
over homogeneous annuli using (8) below one and $D^{[m]}=1$
above it. Both sums are geometric. Apply Hölder to (7) using
$\sum_b 1/\beta_{s_b}=1/\beta_r$.

For each $x$, polar integration in (8) gives at least half the
directions with $\int_0^\infty|\partial_x q(x+u\omega)|\,du\lesssim1$.
On each such ray $\partial_\omega V_r$ has size bounded by
$|V_{r+1}|+C_m|\partial_xq||V_r|$, since all the spatial
connection matrices are $O(|\partial_xq|)$. Integrate backwards
from $x+d\omega$ by Gronwall. Average the resulting bound over
these directions and $R<d<2R$ with normalized measures, then
enlarge to the whole sphere. For every $R>0$ this gives
$$
 |V_r|\lesssim_m R^{-3}\mathbf 1_{|x|\le2R}*|V_r|+
      (|x|^{-2}\mathbf 1_{|x|\le2R})*|V_{r+1}| .
$$
For $Y_r=\|V_r\|_{p_r}$, convolution yields
$$
 Y_r\lesssim_m R^{-3(1/\beta_r-1/p_r)}
                 +R^{1-3/(2m)}Y_{r+1}.                          \tag{9}
$$
The second kernel uses reciprocal exponent $1-1/(2m)>2/3$.
If $Y_m\to0$ along normalized slices, take the upper limit
at each fixed $R$ then send $R\to\infty$ in (9).
Descending in $r$ gives $Y_r\to0$ for every $r$.
But differentiating $\partial_i q_\nu=a_q^{-1}(V_1)_{i\nu}$
spatially $m-1$ times gives products of $V_{s_b}$ with the
same positive orders summing to $m$. Each connection adds a
$V_1$, and differentiation of a coefficient does likewise.
Hölder with $p_{s_b}$ would give $1=D^{[m]}\to0$.
Undoing the common scaling proves (6), also for $D^{[m]}=0$
by the upper bound.

## Projecting the lower field

Use $a\in\{11/28,12/28,13/28\}$, $1/z=1/2-a$,
$Y(a)=L^{1/a}_KL^z_x$, $\lambda=\mu_j$ and
$$
 \psi_j(a)=h^{a/3}\min(1,(\lambda h)^{2a/3})\lambda^{7a/3-1}.
$$
The spatial equation is $\partial_i w=G_i+C_i w$,
where $C_i$ inserts $e^{-1}\mathbf D_i e$ in each argument.
We have
$$
 \|C(t)\|_\infty\lesssim_m B(t)^2,\qquad \|C(t)\|_3\lesssim_m E .
$$
For the latter, the spatial derivative of a projection
$I-U_{s_l}\otimes q_l$ in [L0-01 (G6)](L0-01-geometry.md)
costs $C(\|\partial_x q_l\|_3+\|q_l\|_\infty\|\partial_xs_l\|_3)$.
Sum by (G3) with bounded surrounding products, differentiate
the smooth Gram normalization and add the connection
$O(|\partial_xq|)$. For $m=2,3$ the slice inequality
$\|w\|_6\lesssim\|G\|_2+C_m E\|w\|_6$ permits direct
absorption. Equation (6) works at all orders.

For $j\ge1$ invert the projected spatial gradient with a multiplier
of order $-1$ smoothly restricted to a slightly larger annulus.
On $P_j G_i$ this costs $C\lambda^{-1}$ times the unrestricted
one-form bound of [L7-04 (6)](L7-04-result.md) at $\sigma=1/2$.
It gives $C_m\psi_j(a)\mathcal E_K(G)$, using the count
$N_j\lesssim1+(\lambda h)^{1/3}$ and both signs. The hypotheses
on the given smooth graph ensure finiteness before this step.
On $P_j(C_iw)$ the inverted costs in $L^\infty_K L^z_x$ and
$L^1_K L^z_x$ per unit $\sup_K\|G\|_2$ are at most
$$
 C_m E\lambda^{3a-1},\qquad C_m\mathcal I(K)\lambda^{3a-2}.
$$
Use $L^3 L^6\to L^2$ spatially for the first and
$L^\infty L^6\to L^6$ for the second. Interpolation with
weight $a$ on the second gives $C_m\lambda^{2a-1}$, sufficient
for $\lambda h\ge1$. Otherwise use $h^a$ times the first cost.
The ball follows from $z>6$ and (6) at fixed scale. Thus
$$
 \|P_j w\|_{Y(a)}\lesssim_m\psi_j(a)\mathcal E_K(G).               \tag{10}
$$
All products precede projection, so no high inputs returning to
low output have been discarded.

To get (L8.3) apply [M0-09 (2)–(3)](M0-09-result.md) with
(10) in the third slot. In detail let
$\epsilon=\gamma-2/3$. Each of the first two fields $\Theta$
has bound $\psi_j(a_i)\mu_j^{1-\gamma}c_j(K)$ up to a constant
by L7, using fixed-scale Bernstein for the ball. Start with
$(a_1,a_2,a_3)=(2/7,2/7,3/7)$. Move $1/28$ from a highest
to a lowest input index, with fixed tie breaking and no shift
when all coincide. The time reciprocals sum to one and the
space reciprocals $1/2-a_i$ sum to $1/2$. For either first
field use
$\mu_j^{-\epsilon}\min(1,(\mu_jh)^{2a_i/3})\le h^\epsilon$
since $2a_i/3\ge1/6$. Drop the third minimum.
For indices $j,l,k$ the resulting Hölder bound is
$$
 C_m h^{2\gamma-1}2^{-(\max(j,l,k)-\min(j,l,k))/12}
            c_j(K)c_l(K)\mathcal E_K(G).                          \tag{11}
$$
Here $2\gamma-1=1/3+2\epsilon$. Summing in $k$ leaves at most
$C(1+|j-l|)2^{-|j-l|/12}$. Apply Young and
$\|c(K)\|_{\ell^2}\lesssim H_\gamma(K)$ by [L0-04 (8)](L0-04-result.md).
This proves (L8.3) using bounded frame inversion *after*
multiplication. It applies to every $m\ge2$. This step uses
only the trilinear summation from the Jacobi problem.

## Mixed products at higher orders

We prove the second line of (1) with its time power for every
distribution of derivatives. First transfer (10) to
$\partial_x^{m-1}q$. Solving the spatial rows in (7) gives
$$
 \partial_x^{m-1}q=A(q,e)w+\sum_{s}A_s(q)R_s,\qquad
 R_s=\prod_{b=1}^d\partial_x^{s_b}q,\quad
 d\ge2,\quad s_b\ge1,\quad \sum_b s_b=m-1 .
$$
For $m=2$ the sum is empty. All coefficients are smooth on the
fixed sets of slopes and frames. On a slice each such coefficient
$A$ satisfies
$$
 |A(x-y)-A(x)|\lesssim_m\min(1,|y|^{1/2}B).
$$
Indeed for $q$ and all $s_l=\mathsf S_l q$ the increment costs
$C\sum_{l\ge0}\min(1,\mu_l|y|)\|P_lq\|_\infty\lesssim |y|^{1/2}B$
by Cauchy–Schwarz. Telescope the products in (G6). The increments
of the $q_l$ sum by the very same estimate, and those of $U_{s_l}$
come with $\|q_l\|_\infty$, summable by (G3). The Gram normalization
is smooth. This proves the claim for $e$ as well.

Let $z$ be as in (10). For $f=w$ or $R_s$, the kernel of the
commutator gives at each $t$, for $j\ge1$,
$$
 \|[P_j,A]f\|_z
 \lesssim_m \lambda^{3a-1}\min(1,\lambda^{-1/2} B)D^{[m]} .       \tag{12}
$$
Use Young from $L^6$ with the absolute kernel
$C_m\lambda^3|K_*(\lambda y)|\min(1,|y|^{1/2}B)$ in reciprocal
exponent $1+1/z-1/6=4/3-a$, $K_*$ Schwartz. The $L^6$ input
bound was shown with (6). No support property of the commutator
is used.

The same right side controls $P_j R_s$ in $L^z$. To see this,
write $\dot q_l=\dot P_l q$ on homogeneous annuli, extending
the differences of $\chi$ to $l\in\mathbb Z$, and
$d_l=\|\dot q_l(t)\|_\infty$. Two useful bounds are
$$
 \sum_l\sup_K d_l\lesssim H_\gamma(K),\qquad
 \sum_l\mu_l d_l^2\lesssim B(t)^2.                               \tag{13}
$$
For $l\ge1$ use (G3) with block suprema from $H_\gamma(K)$.
For $l\le0$ only the original blocks $0,1$ are needed. Use
Bernstein with factor $\mu_l^{3/2}$ on their $L^2$ norms
for the first estimate and uniformly bounded $L^1$ kernels
on their $L^\infty$ norms for the second. Also
$\sum_l d_l\lesssim E$ slice by slice.

Order the inputs of $R_s$ by decreasing frequency with maximum
$k$. Spatial support of the pure product before multiplication
by $A_s$ requires $N=\mu_k\gtrsim_m\lambda$ for output $P_j$.
Place the first block in $L^2$ at cost $C_m N^{s_1-m}D^{[m]}$,
the others in $L^\infty$. For any one of the other inputs,
$$
 \sum_{l\le k}(\mu_l/N)^{s_b}d_l
       \lesssim \min(E,N^{-1/2}B)
$$
by (13), since $s_b\ge1$. Bound each remaining sum by $CE$.
Thus for fixed maximum the $L^2$ product costs at most
$C_m N^{-1}\min(1,N^{-1/2}B)D^{[m]}$.
Sum down to $N\gtrsim_m\lambda$ and pay $\lambda^{3a}$
by Bernstein on the projection. This proves the bound of (12)
for $P_jR_s$ including high inputs with cancellation.

For either error,
$$
 \|\min(1,\lambda^{-1/2}B)\|_{L^{1/a}_K}
 \le\min(h^a,\lambda^{-a}\mathcal I(K)^a)
$$
since $1/a>2$. Multiplication by $\lambda^{3a-1}$ thus costs
at most $\psi_j(a)$. For the term $A P_j w$ use (10).
The ball uses $L^6$ as in (6). It follows that
$$
 \|P_j\partial_x^{m-1}q\|_{Y(a)}
       \lesssim_m\psi_j(a)\mathcal E_K(G)\quad(j\ge0),\qquad
 \mu_k^{m-1}\|\dot q_k\|_{Y(a)}
       \lesssim_m\psi_k(a)\mathcal E_K(G)\quad(k\in\mathbb Z).     \tag{14}
$$
For the second claim use smooth annular inversion of the
ordered derivatives at $k\ge1$. At $k\le0$ use Bernstein on
$\dot q_k$ with $\|\dot q_k\|_2\lesssim_m\mu_k^{-m} D^{[m]}$.
This gives $h^a\mu_k^{3a-1}$, exactly the same formula on
extending $\psi$ to negative indices. A factor of
$\mu_0^{m-1}$ on an undifferentiated inhomogeneous ball
would in general require additional low-frequency information.

By (7) the triple in (1) gives bounded coefficients times
products with $d\ge3$ derivative orders, $s_i\ge1$,
$\sum_i s_i=m+1$. Order their homogeneous indices
$k_1\ge k_2\ge\cdots\ge k_d$. Then
$$
 \prod_i\mu_{k_i}^{s_i}
 \le\mu_{k_1}^{m-1}\mu_{k_2}\mu_{k_3}.                           \tag{15}
$$
Keep one derivative on each of the second and third inputs
and transfer all remaining powers to the highest. This
inequality also holds below one. Apply Bernstein on each input
at its assigned Lebesgue exponent before using (15).
Use (14) on the highest, and L7-04 (6) for
$\mu_k\dot q_k$ at $k\ge1$ on the next two with the same
bounds as for $\Theta$ above (11).
At $k\le0$, Bernstein costs
$C h^{a_i}\mu_k^{1+3a_i}(b_0(K)+b_1(K))$ for $\mu_k\dot q_k$.
Thus use $\mu_k^{1+\gamma}(b_0(K)+b_1(K))$ in place of
$c_k(K)$ on those indices. This extended sequence still has
$\ell^2$ norm $O(H_\gamma(K))$. All other factors sum in
$L^\infty_{t,x}$ by (13) and $H_\gamma(K)\lesssim E$ by
[L2-04 (1)](L2-04-result.md) under the mass hypothesis.
Now (11) sums unchanged on $\mathbb Z$, using the highest as
the third slot. This proves (1) for mixed products. Finite
partial sums suffice throughout. The smooth data give convergence
of differentiated series, including the low end by Bernstein,
and the estimates control the absolute sums uniformly. No
output separation, orthogonality of products or interchange of
a supremum and a square sum is needed.

## A second bound on each slice

For the same products, apply (15) with $L^2$ on the highest
input and $L^\infty$ on the others. Sum the extra inputs
by $\sum d_l\lesssim E$. For the three retained inputs set
$x_l=\mu_l^{1/2}d_l$ and bound
$\mu_k^m\|\dot q_k\|_2\lesssim_m D^{[m]}$ separately at each $k$.
The entire $L^2$ product is bounded by
$$
 C_m D^{[m]}\sum_{k\in\mathbb Z}
    \left(\sum_{l\le k}2^{-(k-l)/2}x_l\right)^2
 \lesssim_m D^{[m]}B^2 .                                        \tag{16}
$$
This is Young with a summable one-sided kernel and (13).
It uses the two lower positive derivative factors to pay
$N^{-1}$ at the top frequency. This sum was also obtained
in the [review](L8-03-audit.md). The [independent slice proof](L8-02-energy.md)
splits the spatial series at a point-dependent scale.
Combining (5), (6) and (16) gives
$$
 \|\mathcal LG(t)\|_2\lesssim_m B(t)^2\|G(t)\|_2 .                \tag{17}
$$
This estimate needs no bound on $\mathcal I(J)$. The factor
$B^2$ may be large on a given slice.

## Full current and absorption

For each one-form put $f=\mathbf D^\nu G_\nu$, $K_G=dG$,
$S_{\alpha\beta}=G_\alpha G_\beta-\mathbf g_{\alpha\beta}H(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$.
Sum these currents over $A$. On the original slices,
$T=-nH\,dt$, $\partial_t=nT+\beta_{\rm sh}$,
$\varrho_q=Q_p^{-1/2}/a_q$ and $dV_{\mathbf g}=\varrho_q dt\,dx
=n\,dt\,d\mu_g$. For each summand,
$$
 \begin{aligned}
 \varrho_q\mathfrak j^0\,dx&=S(T,e_0)d\mu_g\simeq |G|^2 dx,\\
 \varrho_q^{-1}\partial_\alpha(\varrho_q\mathfrak j^\alpha)
 &=-fG(e_0)-G^\alpha e_0^\beta(K_G)_{\alpha\beta}
      -S^{\alpha\beta}\mathbf D_\alpha(e_0)_\beta .
 \end{aligned}                                                    \tag{18}
$$
These are [L1-01 (C1)–(C5)](L1-01-current.md) including the
shift, with the upper face positive. The spatial cutoff error
vanishes by $\sup_J\|G\|_2<\infty$ from smoothness. For the sum
$\mathcal F$ of face integrals, (17) gives
$|\mathcal F'|\lesssim_m B^2\mathcal F$. Gronwall from any
$s_0\in K$ in either direction yields
$$
 \sup_K\|G\|_2\lesssim_m
     e^{C_m\mathcal I(K)}\|G(s_0)\|_2 .
$$
Integrate (17) as well for $\mathcal E_K(G)$. With (6) this
proves the remaining part of (1) and (2) for $m\ge2$.
For $m=1$ use the L1 Codazzi columns $\Theta(\cdot,e_b)$
and $\partial_i q_\nu=a_q^{-1}\Theta_{i\nu}$ with (G2).
The undifferentiated slope, including the ball for all the
inhomogeneous norms, uses the conserved slope integral in
[L1-01](L1-01-current.md). In particular (2) with a factor
$e^{C_m\mathcal I(J)}$ works for arbitrary finite mass.

Alternatively, without (16), on any subinterval $I$ let
$P=\|\mathcal LG\|_{L^1_I L^2_x}$ and $U=\sup_I\|G\|_2$.
The second line of (1), (5) and (18) imply
$$
 P\le C_m(\mathcal I(I)U+\kappa_I(U+P)),\qquad
 U\le C(\|G(s_0)\|_2+P),\quad s_0\in I .
$$
Here $\mathcal I(J)\le1$ and $\kappa_I\lesssim |I|^{1/3}E^2$
by L2. On pieces with $|I|+\mathcal I(I)\le\tau_m$ choose
$\tau_m>0$ small enough to absorb the $P$ on the right after
substituting the second bound. Cut from $s_0$ in both directions
by this continuous additive quantity. At most
$2+(|K|+\mathcal I(K))/\tau_m$ pieces suffice, common to all
frequencies for this $m$. Iterate the face bound and sum $P$.
This gives the same uniform threshold, with order-dependent
constants. In particular (L8.4) does not require the term
$\kappa_I$ to be small with an order-independent implicit constant.

## Conditional continuation

Take small smooth slope data at $t_0$ as in [L7-04 (1), (8)](L7-04-result.md)
with $\sigma=1/2$. For $2/3<\gamma\le3/4$ use small
$\|q(t_0)\|_{H^{1+\gamma}}$ with threshold allowed to depend
on the gap. At $\gamma=2/3$ assume also small
$\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jq(t_0)\|_2)_j\|_{\ell^6}$.
Choose the data to give the present $E$ and mass bounds by L7
and to keep the slope strictly inside the coefficient ball.
Every existing closed one-sided subinterval starting at $t_0$
of length at most one then has $Q\ge3Q_p/4$ and (2).
In particular the $H^3$ slope stays bounded by a fixed multiple
of its initial size.

If smooth local theory supplies continuation for bounded slope
$H^3$ with this coefficient margin, this rules out an open
end at distance at most one in either normalized time direction.
In fact, given local existence for each compatible smooth trace,
(2) at all orders suffices. At a putative end, (G2) and
the product rule give bounded $\partial_t q$ in every spatial
$H^r$ using finitely many higher orders in each estimate.
Thus $q$ has a common strong limit in all these spaces.
It has zero spatial curl, and integrating $q_{\rm t}$, the time
component, recovers $F$ with this limiting spatial gradient.
Solving at the limit and matching all time derivatives by (G2)
extends the graph. Uniqueness in the smooth class would give
a canonical branch.

The first remaining construction step is to produce the
compatible solution itself, with a uniform local estimate for
regularized slopes $v_R$ such as
$$
 \sup_{|t-t_0|\le c/(1+\|q(t_0)\|_{H^3})}
       \|v_R(t)\|_{H^3}\stackrel{?}{\lesssim}\|q(t_0)\|_{H^3}.
$$
These regularizations need a separate energy before passage to
the exact equation. No construction, rough uniqueness, localized
comparison or continuous dependence follows here. The unweighted
mass problem at $8/3$ and the separate potential and true-sheet
questions in [M0](M0.md) remain open.

## Versions used

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L8.md) | A–C and extension | 01B82C2B63A6 |
| [Conventions](../notes/notation.md) | Chart, signs, blocks | F19C3033D2F3 |
| [Frame](L0-01-geometry.md) | (G1)–(G10) | C4F7A45D3F07 |
| [Input sum](L0-04-result.md) | (8) | D3AA92EC7352 |
| [Current](L1-01-current.md) | (C1)–(C6), (C10) | 5E965E162F25 |
| [Propagation](L2-04-result.md) | (1) | D13B131FD99B |
| [One-forms](L6-04-result.md) | (1), (10), (18) | 314073B00788 |
| [Count](L7-04-result.md) | (1), (3)–(8) | 8BC8E2A85622 |
| [Jacobi sum](M0-09-result.md) | (2)–(3) and slice inequality | 7400816B4E6F |
| [Parent comparison](../../tex/evolution.tex) | ev:jets, ev:ray, ev:lowerexponents, ev:lowerinduction, ev:commute | 8E3D0C10B86B |
