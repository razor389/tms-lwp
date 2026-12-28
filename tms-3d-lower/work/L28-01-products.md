# L28-01 · Products with a Jacobi field on one graph

25 December 2026 · [Card](L28.md) · [Conventions](../notes/notation.md)
· [Potential and flux questions](M0.md)

**Result.** (L28.1) holds. Its power of the length is attained on
exact graphs even by the signed energy integral of a homogeneous
Jacobi field. The absolute integrand in (M0.3) obeys the upper bound.
The estimate of the potential alone in (M0.1) remains open.

## Inputs and the product

Use the original slices in the graph chart of
[L27 §1](../tex/construction.tex), $y=C_pX=(t,x)$ with
$|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$,
$m=\operatorname{diag}(-1,1,1,1)$. Use a smooth exact
$\phi=c_0+p\cdot X+F(C_pX)$ with $q=dF\in C(J,H^\infty)$,
$Q=Q(p+C_p^Tq)\ge Q_p/2$, $0<|J|\le1$ closed. Write
$H=H_q=\mathbf g^{-1}$, $a_q=Q^{-1/2}$, $a_0=Q_p^{-1/2}$,
$\varrho=a_0/a_q$, $\Theta=a_q\partial q$,
$\partial=\partial_{t,x}$. Assume $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ sufficiently small.
Use the orthonormal frame of [L13 Lemma 1](../tex/frame.tex).

For each closed $K\subseteq J$ of length $h>0$ assume
$\mathcal I(K)=\int_K B^2dt\le1$ on this interval only. Use
positive component norms and $dt,dx$. With $\mu_j=2^j$,
$j\ge0$, use the inhomogeneous spatial blocks $P_j$ in this
chart, including the ball. Write $q_l=P_lq$ and
$$
 \begin{aligned}
 B^2&=\sum_l\mu_l\|q_l\|_\infty^2,\qquad
 b_l=\mu_l\sup_K\|q_l\|_2+\sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2,\\
 H_\gamma(K)&=\|(\mu_l^\gamma b_l)_l\|_{\ell^2},\qquad
 D_j=\sum_l\min(1,\mu_l/\mu_j)b_l,\qquad c_j=\mu_j^\gamma D_j .
 \end{aligned}
$$
The two kernels on $\mu_l^\gamma b_l$ are $2^{-(1-\gamma)(j-l)}$
for $l\le j$ and $2^{-\gamma(l-j)}$ for $l>j$. Hence
$\|c\|_{\ell^2}\lesssim H_\gamma(K)$ by Young after the separate
time suprema. By [L19 Lemma 3](../tex/propagation.tex) on $K$
with unit weights and margin at least $1/4$,
$H_\gamma(K)\lesssim E$ using either face.

Let $U_i$ be any entries of $\partial q,\Theta,\Theta(\cdot,e_b)$
or $\Theta(e_a,e_b)$. Take $Z$ locally $C^2$ through both faces
with its spatial $L^6$ representative and
$$
 \mathcal E_K(dZ)=\sup_K\|dZ(t)\|_2+
                    \|\square_{\mathbf g}Z\|_{L^1_K L^2_x}<\infty .
$$
Then with $s(j,l,m')=\max(j,l,m')-\min(j,l,m')$,
$$
 \begin{aligned}
 \|(P_j U_1)(P_l U_2)(P_{m'}Z)\|_{L^1_KL^2_x}
 &\lesssim h^{2\gamma-1} 2^{-s(j,l,m')/12}c_j c_l\,\mathcal E_K(dZ),\\
 \sum_{j,l,m'\ge0}\|(P_j U_1)(P_l U_2)(P_{m'}Z)\|_{L^1_KL^2_x}
 &\lesssim h^{2\gamma-1} H_\gamma(K)^2\,\mathcal E_K(dZ).
 \end{aligned}                                                     \tag{1}
$$
Only the plane bounds and fixed cutoffs and profiles enter the
threshold and constants. They are uniform in $\gamma$, intervals,
directions of time, truncations and higher norms.

### Mixed Hölder and the ball

For reciprocal time exponent $a$ put $Y(a)=L^{1/a}_K L^{z(a)}_x$,
$1/z(a)=1/2-a$. Use $a\in\{7,8,9\}/28$ on $U_i$ and
$a\in\{11,12,13\}/28$ on $Z$. These are finite lists strictly
inside $0<a<1/2$. At $\lambda=\mu_j$ define
$$
 R_j(a)=h^{a/3}\lambda^{7a/3}\min(1,(\lambda h)^{2a/3}).
$$
Then
$$
 \|P_j U_i\|_{Y(a)}\lesssim R_j(a)\lambda^{-\gamma}c_j,\qquad
 \|P_j Z\|_{Y(a)}\lesssim R_j(a)\lambda^{-1}\mathcal E_K(dZ).
                                                                    \tag{2}
$$
Indeed, take $\sigma=1/2$ in [L25 §§2–3.1](../tex/counting.tex).
For $j\ge1$ use its field and unrestricted one-form estimates
with $G=dZ$, $(\mathbf D^\alpha G_\alpha,dG)=(\square_{\mathbf g}Z,0)$.
The projections here are spatial outputs of those estimates.
They impose no input frequency restriction on $G$ or the graph.
For clarity the count is $N_j\lesssim1+(\lambda h)^{1/3}$.
Each piece $I$ costs $C\lambda^{2a}\min(1,(\lambda|I|)^a)$
times the corresponding norm on $K$. The transfer already includes
both signs, the angular sum and the stationary modes. Add ordinary
$1/a$ powers over the separate pieces, using
$$
 \sum_I\min(1,\lambda|I|)\le\min(N_j,\lambda h)
 \lesssim (\lambda h)^{1/3}\min(1,(\lambda h)^{2/3}).
$$
This gives $R_j(a)$ before any input summation. For $P_j Z$,
sum the spatial multipliers
$\lambda^{-1}(-\mathrm i\zeta_i/|\zeta|^2)$, $\zeta=\xi/\lambda$,
on $P_j\partial_i Z$, with a smooth enlarged annular cutoff.
Their kernels have $L^1_x$ norm $O(\lambda^{-1})$ by scaling.

At $j=0$ one has $R_0(a)=h^a$. Use the field ball estimate of L25
or $\sup_K\|U_i\|_2\lesssim D_0$ and fixed-scale Bernstein.
For $Z$, $z(a)\in\{28/3,14,28\}$, so
$$
 \|P_0 Z(t)\|_{z(a)}\lesssim\|Z(t)\|_6
                   \lesssim\|\partial_x Z(t)\|_2 .
$$
For the second inequality use the compact Sobolev proof in
[L26 §3](../tex/higher.tex), then cut off at radius $R$.
Differentiating the cutoff costs at most
$C\|Z(t)\|_{L^6(R<|x|<2R)}\to0$. A single slice $Z(s_0)\in L^6$
suffices since $\|Z(t)-Z(s_0)\|_2\le h\sup_K\|\partial_t Z\|_2$
by integration and the difference has gradient in $L^2$.
There is no $L^2$ hypothesis on $Z$ itself. A free constant in
$Z$ would violate (1) on a graph with $U_1U_2\ne0$, already for
$Z=1$ and $P_0 Z=1$.

### All orders of the three inputs

Set $\Delta=\gamma-2/3\in[0,1/12]$. For the first two slots use
$$
 \lambda^{-\Delta}\min(1,(\lambda h)^{2a/3})\le h^\Delta
$$
on both sides of $\lambda h=1$ since $2a/3\ge1/6$. Drop the
minimum in the third slot. With starting reciprocals
$a^0=(2/7,2/7,3/7)$ the residual powers of frequency are
$7(a_i-a_i^0)/3$ in all three slots. The unchanged reciprocals
give no summable decay in $m'$.

Order $(j,l,m')$ by increasing index with position breaking ties.
Give $1/28$ from the last to the first reciprocal in this order.
The three powers in sorted order are $1/12,0,-1/12$, even
when the scalar is first or in the middle. Equal frequencies
combine their powers, so all equal gives factor one.
The time reciprocals sum to one and the spatial ones to $1/2$.
Apply spatial Hölder, then time Hölder on all of $K$. The time
factor is $h^{1/3+2\Delta}=h^{2\gamma-1}$. This proves the first
line of (1) with no refinement of the three separate time grids.

For $d_0=|j-l|$, summing $2^{-s/12}$ over $m'$ gives at most
$$
 2^{-d_0/12}\left(1+d_0+2\sum_{v\ge1}2^{-v/12}\right).
$$
The term $1+d_0$ counts the inclusive interval between $j,l$.
Young and Cauchy–Schwarz on the two remaining sequences prove
the second line of (1). Rectangular sums give products of spatial
low passes. These converge on each slice by approximation in
$L^6$ for all three inputs, and hence in $L^1_KL^2_x$ by dominated
convergence using the smooth graph bounds for identification.
Thus (1) gives (L28.1), also with bounded coefficients after
multiplication. No output orthogonality is needed. A uniformly
$L^2$-bounded output projection, including the ball after high
inputs cancel, preserves the bound.

## Energy pairing and a test of sharpness

Keep the signed
$\mathcal V=H^{\alpha\mu}H^{\beta\nu}\Theta_{\alpha\beta}\Theta_{\mu\nu}$.
Take a given locally $C^2$ field with
$F_Z=(\square_{\mathbf g}+\mathcal V)Z\in L^1_KL^2_x$ and
$Z(s_0)\in L^6$, $dZ(s_0)\in L^2$ at any $s_0\in K$.
The $L^6$ trace condition follows from spatial decay to zero
and finite spatial gradient using Sobolev on $(|Z|-\eta)_+$ then
$\eta\downarrow0$. Write
$$
 A=\sup_K\|dZ\|_2,\quad f_*=\|F_Z\|_{L^1_KL^2_x},\quad
 P=\||\Theta|^2 Z\|_{L^1_K L^2_x},\quad
 \kappa=h^{2\gamma-1}H_\gamma(K)^2 .
$$

To start with a finite $A$, use [L16 Lemma 1](../tex/current.tex)
locally with $G=dZ$, $S=G\otimes G-\mathbf g H(G,G)/2$ and
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$ for a real field.
Add the two real currents for complex fields. With
$T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$ one has
$\varrho\mathfrak j^0 dx=S(T,e_0)d\mu_g\simeq |G|^2dx$ and
$|\mathfrak j^{\rm sp}|\le2\mathfrak j^0$. The divergence for the
real field is
$$
 \partial_\alpha(\varrho\mathfrak j^\alpha)
 =-\varrho\left(e_0(Z)(F_Z-\mathcal V Z)
                  +S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta\right).
$$
The upper time face has sign $+$ and the lower has sign $-$.
For $t=s_0\pm r$ integrate $\varrho\mathfrak j^0+|Z-Z(s_0)|^2$
over $|x|\le R+2(h-r)$, writing the result as $Y_R(r)$.
Either spatial flux is dominated by the loss at this moving boundary.
Since on this fixed graph $\mathcal V$ is bounded in
$L^\infty_K(L^\infty_x\cap L^3_x)$, splitting off $Z(s_0)$ gives
$$
 Y_R'\le C_q Y_R+C\sqrt{Y_R}
               \left(\|F_Z(t)\|_2+\|\mathcal V(t)Z(s_0)\|_2\right).
$$
Integrate the inequality for $\sqrt{1+Y_R}$ and let $R\to\infty$.
This proves finiteness of $A$ and of the $L^2$ norm of the height
difference. Hence $Z$ has the representative throughout $K$,
$P<\infty$ by the smooth graph $L^\infty_K L^6_x$ bound for
$\Theta$, and $\mathcal E_K(dZ)$ is finite. Discard $C_q$.

Now (1), $|\mathcal V|\lesssim |\Theta|^2$ and L16 give
$$
 P\lesssim\kappa(A+f_*+P),\qquad
 A\lesssim\|dZ(s_0)\|_2+f_*+P .
$$
Since $\kappa\lesssim E^2$, decrease $\varepsilon$ to absorb $P$
in the first and then $A$ in the second after substitution. Thus
$$
 \begin{aligned}
 A+P&\lesssim\|dZ(s_0)\|_2+f_*,\qquad P\lesssim\kappa(A+f_*),\\
 \int_{K\times\mathbb R^3}|\mathcal V Z e_0(Z)|\,dV_{\mathbf g}
 &\lesssim \kappa A(A+f_*).
 \end{aligned}                                                     \tag{3}
$$
The last inequality uses $|e_0(Z)|\lesssim |dZ|$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
This proves (M0.3) at $f_*=0$, $\gamma=2/3$ with the stated mass
assumption. For a smooth spacetime cutoff $\zeta$ the new source is
$\zeta F_Z+2H(d\zeta,dZ)+(\square_{\mathbf g}\zeta)Z$.
Both cutoff errors remain. No comparison on different rough
graphs has entered.

### The normal component of a translation

For a constant ambient vector $W$ set $z=\bar m(W,\nu)$ and write
$X_\alpha$ for the tangent columns. By [L13 §1.2](../tex/frame.tex)
and [L26 §2](../tex/higher.tex),
$$
 \partial_\alpha z=-\Theta_\alpha{}^\beta\bar m(W,X_\beta),
 \qquad
 \mathbf D_\alpha\bar m(W,X_\beta)=z\Theta_{\alpha\beta}.
$$
Taking divergence and using $\mathbf D^\alpha\Theta_{\alpha\beta}=0$
gives $(\square_{\mathbf g}+\mathcal V)z=0$. The constant negative
first spatial tangent column of the plane gives $z=a_q\partial_1 F$.
The vertical vector gives $z=a_q$, hence by the product rule
$$
 a_q(\square_{\mathbf g}+\mathcal V)(a_qv)
 =\varrho^{-1}\partial_\alpha
             (\varrho a_q^2 H^{\alpha\beta}\partial_\beta v).
$$
Indeed the chart flux $\mathcal P(v)=C_p a_v m^{-1}(p+C_p^Tv)$
has slope derivative $a_v H_v$ by L27 §1.1, and
$\varrho a_q^2=a_0 a_q$. The $L^3$ bound on $\partial_x q$ in
L26 (eq:hi-segment) and the solved time equation of L27 give
$\|d(a_q^{\pm1})\|_3\lesssim E$ on each slice. The product rule
and Sobolev in both directions give $\|d(a_qv)\|_2\simeq\|dv\|_2$
on the $L^6$ representative, including time derivatives.
Subtract a fixed vertical constant before conversion if needed.
It contributes a multiple of $a_q$ to the normal field, generally
with nonzero derivative and always outside $L^6$ for a nonzero multiple.

### An exact graph attaining the signed bound

Fix any allowed plane. Choose real $f\in C_c^\infty$ equal to
$x^1+(x^1)^2/2$ near zero. Fix $\zeta_*>0$ so small that
$$
 \int_{\mathbb R^3}\left((\Delta_x f)^2+|\partial_x^2f|^2
                -2\zeta_*^2|\partial_x f|^2\right)(\partial_1 f)^2dx>0.
                                                                    \tag{4}
$$
Use [L27 (eq:sm-local)](../tex/construction.tex) with chart data
$(\delta f,\delta\zeta_* f)$ for positive small $\delta$.
Write its exact perturbation as $F^\delta$, $q^\delta=dF^\delta$.
On a fixed two-sided interval, $q^\delta$ costs $O(\delta)$ in
each fixed spatial Sobolev order, also after any fixed number of
time derivatives by the solved equation. At $s=0$ its Hessian
$\partial q^\delta/\delta$ has spatial entries $f_{ij}$, mixed
entries $\zeta_* f_i$, and time-time entry
$\Delta_x f+O(\delta)$ in $L^2\cap L^\infty$. Each normalized
entry and $q^\delta/\delta$ varies by $O(|s|)$ in these norms.

For dyadic $\lambda\to\infty$ and fixed small $\eta,\tau>0$ set
$$
 \begin{gathered}
 \delta=\eta\lambda^{1/2-\gamma},\qquad
 F(t,x)=\lambda^{-1} F^\delta(\lambda t,\lambda x),\qquad
 Z=\lambda^{1/2}\delta^{-1}a_q\partial_1 F,\\
 K=J=[0,\tau/\lambda]\quad\text{or}\quad[-\tau/\lambda,0].
 \end{gathered}
$$
Scaling preserves the equation and the timelike margin, and $Z$
is the homogeneous Jacobi field just exhibited. We have
$E\simeq\eta$ by scaling and the initial nonzero spatial profile.
By Bernstein and Plancherel $B^2\lesssim\|q\|_{H^2}^2
\lesssim\lambda\delta^2$, so $\mathcal I(K)\lesssim\delta^2$
and $H_\gamma(K)\simeq\eta$ by L19 and the initial trace.
Moreover $A\simeq1$, $\sup_K\|Z\|_2\lesssim\lambda^{-1}$ and
$\|\mathcal V\|_\infty\lesssim\lambda^2\delta^2$, hence
$\mathcal E_K(dZ)\simeq1$. For the lower bound on $A$ use
$\partial_1^2 f$ in $\partial_1Z(0)$.

In $y=\lambda x$, $s=\lambda t$, the function
$(\delta^2\lambda^4)^{-1}\varrho\mathcal V Z e_0(Z)$ at
$(s/\lambda,y/\lambda)$ equals
$$
 a_0^4\zeta_*
 \left((\Delta_x f)^2+|\partial_x^2 f|^2
              -2\zeta_*^2|\partial_x f|^2\right)(\partial_1 f)^2(y)
     +O_{L^1_y}(\eta+\tau),
$$
where all profile factors are evaluated at $y$. Indeed
$H=m^{-1}+O(\delta)$, $a_q=a_0+O(\delta)$,
$\varrho=1+O(\delta)$ and $e_0=\partial_t+O(\eta)$ in components.
Differentiating $a_q$ in $\lambda^{-3/2}e_0(Z)$ contributes
$O(\delta)$ in $L^2_y\cap L^\infty_y$. Use the preceding
$O(|s|)$ bounds on the other normalized factors, two in $L^2_y$
and two in $L^\infty_y$. By (4) choose $\eta,\tau$ small and
fixed, uniformly in the plane family. Thus
$$
 \int_{K\times\mathbb R^3}\mathcal V Z e_0(Z)\,dV_{\mathbf g}
 \gtrsim \delta^2\simeq h^{2\gamma-1}H_\gamma(K)^2 A^2 .
                                                                    \tag{5}
$$
The constants here may depend on the fixed profile and $\tau$.
The left side is bounded above by $C A\|\mathcal V Z\|_{L^1_KL^2_x}$.
Consequently the length power is sharp also in (L28.1), since
$\mathcal V$ is a bounded linear combination of products of
entries of $\Theta$. This uses one exact graph at a time, with
no differentiability hypothesis on the data map.

## Separate tests for M0.A and C

The proof of (1) uses the angular sum inside L25 through
[L24](../tex/transfer.tex) and [L23](../tex/dispersion.tex).
It requires no characteristic trace of either factor. Removing
$Z$ changes the Hölder test. For instance at $\gamma=2/3$, using
L25 on the two $U_i$ at $(3,6)$ and $h=1$ gives a diagonal cost
$C\lambda^{2/9}c_j^2$ for $L^1_tL^3_x$. This majorant fails the
$\ell^2$ test. The following computations distinguish the
flat and exact-graph questions.

### One flat cap, the angular sum and the spatial output

Use $\epsilon=\pm1$, $\xi=\epsilon\rho\omega$,
$d\xi=\rho^2d\rho\,d\omega$, $\ell_\omega=(-1,\omega)$.
At frequency $\lambda$ write a free Hessian as a sum of
$$
 A_\epsilon[a](t,x)=(2\pi)^{-3/2}\int
   e^{\mathrm i\epsilon\rho(x\cdot\omega-t)}
   \ell_\omega\otimes\ell_\omega\,a(\xi)\,d\xi,
 \qquad a=-\rho^2\widehat f_\epsilon .
$$
Here $f_\epsilon$ is the corresponding height at time zero and
$a$ is supported in $\lambda/2\le\rho\le2\lambda$. Thus
$\|A_\epsilon\|_{L^\infty_t L^2_x}=2\|a\|_2$ in the positive
component norm. At fixed $\xi$ the two tensor factors for opposite
signs are Euclidean orthogonal. For a cap $\kappa$ of aperture
$\theta$ in $\omega$ the volume is $O(\lambda^3\theta^2)$.
Cauchy–Schwarz gives $C\lambda^{3/2}\theta\|a_\kappa\|_2$
in $L^\infty_{t,x}$, attained in order at the origin by a
normalized constant input on a full cap of fractional radial width.
The flat packet remains this large in the time-time entry for
$|t|\lesssim(\lambda\theta^2)^{-1}$, longitudinal offset
$O(\lambda^{-1})$ and transverse offset $O((\lambda\theta)^{-1})$
from the central ray, taking small constants to keep the phase small.

Pair with $B_{\epsilon'}[b_*]$ at scale $\mu\le\lambda$.
For all four sign pairs the signed tensor multiplier in $A:_m B$
is $(1-\omega\cdot\omega')^2=|\omega-\omega'|^4/4$.
At velocity distance comparable to $\theta$, on a pair of caps
of this size, expand the polynomial about one common center.
The result is a finite sum of products of bounded multipliers
on the two inputs times $\theta^4$. This justifies keeping the
symbol gain in mixed norms.

For a disjoint angular sum use nested dyadic cubes in $\mathbb R^3$
on the velocity sphere. Starting from a cube containing the sphere,
stop at the first scale where the two cubes have distance at least
their common side $\theta$. Up to the null diagonal every pair
stops once. The parent condition gives distance $O(\theta)$
and a bounded number of partners per cube at each scale. Each
cell has area $O(\theta^2)$. At fixed scale
$$
 \sum_{\kappa\sim\kappa'}\|a_\kappa\|_2\|b_{*,\kappa'}\|_2
 \lesssim\|a\|_2\|b_*\|_2 .
$$
Hence one can sum $\theta^4$ geometrically, including transverse
pairs at order one. No product output orthogonality is asserted.
In particular, on a flat interval of length $0<d\le1$,
L23 (eq:disp-set) on the two annuli with $M=1$, $q=0$ gives
the $L^1_tL^3_x$ bound
$$
 C d^{1/3}\lambda^{1/2}\mu^{5/6}\|a\|_2\|b_*\|_2                   \tag{6}
$$
by $(4,4)$ on the high and $(12/5,12)$ on the low. These use
ordinary time Hölder with $1/4+5/12=2/3$. A unit input ball
costs just Bernstein from the Hessian energy. After dividing
by $\lambda^{2/3}\mu^{2/3}$, the kernel $(\mu/\lambda)^{1/6}$
is summable on one free evolution. On a common grid of independent
pieces of length $d=\lambda^{-1/3}$ even the diagonal sum of
these upper bounds has a $d^{-2/3}$ loss.

An output ball of radius $O(M_{\rm out})$, $1\le M_{\rm out}\ll\lambda$,
costs $C d M_{\rm out}^2$ per pair of unit energies by
$L^1_x\to L^3_x$ convolution. Only comparable input sizes contribute.
Opposite signs force $\theta\lesssim M_{\rm out}/\lambda$ by the
spatial frequency sum, yielding also $(M_{\rm out}/\lambda)^4$
after the angular sum. Equal signs allow antipodal velocities.

### The flat test (M0.2) fails

Here is a verification using the constant test of L23 §3.1.
Work first at unit frequency for $0\le s\le R=\lambda^{2/3}$.
In a small fixed velocity box around the first axis with radii
near one, L23's Gaussian walk $Y(s)=(s,b' W_{\lfloor s\rfloor})$
gives a unit input $a$ with scalar row $W_\epsilon[a]$
(the time-time entry) satisfying
$$
 \int_0^R |W_\epsilon[a](s,Y(s))|\,ds\gtrsim\sqrt{R\log R}.
$$
Indeed L23 tests the sampled adjoint on $R^{-1/2}$ and obtains
squared norm $\gtrsim\log R$ for some path. Take its normalized
image as input and use the pairing. Conjugation and reflection
allow either sign. The path has speed one on each open integer
cell. No bound across a jump is needed.

Choose a nonnegative smooth unit input $b_*$ around a transverse
velocity with radii near one, of either sign, and put
$B=B_{\epsilon'}[b_*]$. Divide $a$ by
$C(\omega)=(\ell_\omega\otimes\ell_\omega):_m B(0,0)\gtrsim1$
on the first box, and set $A=A_\epsilon[a/C]$.
Subdivide each integer cell into pieces of length at most a small
fixed $\eta_0$, in total $n_*\lesssim R/\eta_0$ pieces. Translate
$B$ to each midpoint event on $Y$, calling the result $B_i$.
On the corresponding piece at the sampled point,
$$
 |A:_m B_i-W_\epsilon[a]|\lesssim\eta_0 |A|.
$$
The error summed in time costs $C\eta_0\sqrt{R\log R}$ by the
unit-scale form of L23 (eq:disp-set) and Cauchy–Schwarz.
Use $d=\lambda^{-1/3}$ before dilation. Fix $\eta_0$ small.
For independent random signs $\sigma_i$ put
$B_\sigma=n_*^{-1/2}\sum_i\sigma_i B_i$. Averaging the other
signs on piece $i$ gives
$\mathbb E|A:_m B_\sigma|\ge n_*^{-1/2}|A:_m B_i|$.
The expected squared $L^\infty_s L^2_x$ norm of $B_\sigma$
is four by one-sign propagation and orthogonality in expectation.
The integrand at a point is bounded by its spatial $L^3$ norm
times a constant by unit-ball Bernstein on the product.
Consequently some choice has ratio of the $L^1_sL^3_x$ norm to
the two slice energies at least $c\sqrt{\log R}$.

Scale the heights by $\lambda^{-1/2}$ at arguments
$(\lambda t,\lambda x)$. This preserves the Hessian energies
and multiplies the product norm by $\lambda$. Expanding real
and imaginary parts and normalizing gives real free waves of
unit Hessian energies with
$$
 \|(\partial^2 f_1):_m(\partial^2 f_2)\|_{L^1_{[0,d]}L^3_x}
 \gtrsim \lambda\sqrt{\log\lambda}.
                                                                    \tag{7}
$$
Thus the flat obstruction is transverse. Independent restarts
could repeat it, but they would require new Cauchy data.

There is also an exact-graph consequence at arbitrarily small
amplitude. Polarize (7) to select a sum or difference $f$ with
the same lower bound up to a fixed factor on its self-contraction.
Take chart data $a_* (f,\partial_t f)|_{t=0}$ with $a_*>0$
sufficiently small for each fixed $\lambda$. L27 (eq:sm-common)
at $\gamma=2/3$ applies on $J=[0,1]$ with
$\mathcal I(J)\le1$ and $H_{2/3}(J)\lesssim a_*\lambda^{2/3}$
by the annular support. At this fixed $\lambda$,
$$
 q=a_*df+O_\lambda(a_*^2)\quad\text{in }C^1_t H^2_x .
$$
Indeed L27 bounds $q$ in every fixed spatial order by $O_\lambda(a_*)$.
The solved system with its coefficient frozen at zero has
remainder $(\mathsf A^i(q)-\mathsf A^i(0))\partial_i q$
of size $O_\lambda(a_*^2)$ in $C_t H^3_x$ by differentiation.
Integrate the symmetric constant coefficient energy from the
zero difference trace and use the time equation once more.
Expansion of $\mathcal V$ therefore gives
$a_*^2 a_0^2(\partial^2f):_m(\partial^2 f)+O_\lambda(a_*^3)$
in $L^1_JL^3_x$. Decreasing $a_*$ depending on $\lambda$ yields
$$
 \|\mathcal V\|_{L^1_{[0,d]}L^3_x}
 \gtrsim d\sqrt{\log\lambda}\,H_{2/3}(J)^2 .
$$
This rules out the uniform $d H_{2/3}(J)^2$ bound per such
interval. Since $d\sqrt{\log\lambda}\to0$, it leaves (M0.1) open.

### Which trace would a characteristic proof use?

For a fixed velocity $\omega$ take $u=x\cdot\omega-t$ and
$L=\partial_t+\omega\cdot\partial_x$ in the flat case.
Restriction of $B(L,L)$ to $x=y+(r+t)\omega$, $y\perp\omega$,
inserts $(1-\omega\cdot\omega')^2$ in its integral. In the second
input variable $\eta=\epsilon'\rho'\omega'$ the Fourier variables
on the sheet are $(\eta\cdot\omega-\epsilon'|\eta|,\eta_\perp)$.
The absolute Jacobian is $1-\omega\cdot\omega'$. The map is
one-to-one off a null set by strict monotonicity for
$\eta_\perp\ne0$. Thus for each sign Plancherel gives
$$
 \int_{\mathbb R\times\omega^\perp}|B(L,L)(t,y+(r+t)\omega)|^2dt\,dy
 =\int(1-\omega\cdot\omega')^3|b_*(\eta)|^2d\eta .
$$
For partners at angle $O(\theta)$ the square root costs
$C\theta^3\|b_{*,\kappa'}\|_2$. In the first input the radial
profile $W(r,\omega)=(2\pi)^{-3/2}\int e^{\mathrm i\epsilon\rho r}
a_\kappa(\epsilon\rho\omega)\rho^2d\rho$ has
$\|W\|_{L^2_{r,\omega}}\lesssim\lambda\|a_\kappa\|_2$
by radial Plancherel. Integrate the single-velocity product in
$L^2_{t,x}$ by coarea and then use Cauchy–Schwarz over the cap,
whose area has square root $O(\theta)$. This gives
$$
 \|A_\kappa:_m B_{\kappa'}\|_{L^2_{t,x}}
 \lesssim \lambda\theta^4\|a_\kappa\|_2\|b_{*,\kappa'}\|_2 .
$$
Representing $B$ instead invokes the trace of $A(L,L)$ on the
second family and replaces $\lambda$ by $\mu$. The same angular
sum as above applies. This $L^2_{t,x}$ estimate is consistent
with (7).

On a regular true graph sheet $\{u=r\}$ choose
$L'=Hdu$, $b^{-1}=-T(u)$, $L=bL'=T+N$.
Representing the first Hessian with principal tensor
$du\otimes du$ selects $b^{-2}\Theta_2(L,L)$ in the second.
Since $dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,dr$ by coarea,
the missing analog for a partner of input size $\mathcal A_2$
would be
$$
 \sup_r\left(\int_{\{u=r\}\cap I}
             nb^{-3}|\Theta_{2,\kappa'}(L,L)|^2dt\,d\mu_\gamma
             \right)^{1/2}
 \stackrel{?}{\lesssim}\theta^3\mathcal A_2 .                     \tag{8}
$$
Here $d\mu_\gamma$ is the section area. The reverse representation
requires the corresponding first-field slot on the second family.
For a radial profile as above and bounded principal amplitude,
a thickened trace with
$\lambda(1+\lambda|u-r|)^{-N_*}$ against
$|b^{-2}\Theta_{2,\kappa'}(L,L)|^2dV_{\mathbf g}$ suffices too.
Indeed reproduce $W$ in its radial Fourier band by a smooth
enlargement and apply weighted Cauchy–Schwarz to its convolution.
This bounds $|W(u,\omega)|^2$ by the integral of $|W(r,\omega)|^2$
against that kernel for any fixed $N_*>1$ with a profile constant.

This calculation concerns the principal term only. For an amplitude
$A_*$ independent of radius,
$$
 \begin{aligned}
 e^{-\mathrm i\epsilon\rho u}\mathbf D^2(A_*e^{\mathrm i\epsilon\rho u})
 ={}&-\rho^2 A_*du\otimes du+\mathbf D^2 A_*\\
 &+\mathrm i\epsilon\rho
 (A_*\mathbf D^2 u+dA_*\otimes du+du\otimes dA_*).
 \end{aligned}
$$
The other terms, the connection correction to coordinate Hessians,
varying contractions and transfer to the full Codazzi field need
estimates. Radius-dependent amplitudes would also need control
before taking radial Plancherel. For the corrected phase of L23,
$H d\widetilde u$ need not be null or tangent to the level sets,
so (8) would require an additional change of sheets and control
of the resulting errors. No such representation or trace was
assumed in (1)–(5).

## Boundary and next use

The first unresolved standalone potential estimate is
$\|\mathcal V\|_{L^1_J L^3_x}\lesssim H_{2/3}(J)^2$ even under
$\mathcal I(J)\le1$. The unweighted mass bound itself is separate.

For two smooth exact graphs at the same plane let $W$ be the
height increment from the first graph to the second, with any
fixed constant removed to use the $L^6$ representative.
Write $q$ for the first slope. Then
$$
 R^\alpha=\mathcal P^\alpha(q+dW)-\mathcal P^\alpha(q)
                     -a_q H^{\alpha\beta}\partial_\beta W,\qquad
 F_{a_q W}=-\partial_\alpha R^\alpha .
$$
Indeed the flux difference is divergence free and
$\varrho a_q=a_0$. A sufficient next estimate for a partition
of a smooth data segment with increments indexed by $i$ is
$$
 \sum_i\|\partial_\alpha R_i^\alpha\|_{L^1_KL^2_x}
      \stackrel{?}{\longrightarrow}0
        \quad\text{as the partition mesh tends to zero}.
$$
This would allow summing (3) if all intermediate graphs meet its
hypotheses uniformly. The formula includes the time derivative of
the flux. Verification for the nonlinear comparison lies outside (1).

## Versions and check

The mixed product and the choice of a translation field were
derived before reading the previous Jacobi notes. The signed test
uses (4) to prevent spatial cancellation. The flat test rechecks the
transverse-pulse argument using the observation proof in L23.
The two auxiliary checks are the exact signed lower bound (5)
and the flat obstruction (7). A fresh referee review is separate.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [L28](L28.md) | (L28.1)–(L28.3) | 4BC0D06CDBAF |
| [M0](M0.md) | A and C | BABAB7C2EDEA |
| [Conventions](../notes/notation.md) | Slices, signs and blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | §1.2, Lemma 1 | B24472725A08 |
| [L16](../tex/current.tex) | Lemma 1, eq:cur-div, eq:cur-speed | 726E074326D3 |
| [L19](../tex/propagation.tex) | Lemma 3, eq:pr-weights, eq:pr-after | 38C7D1A39BB5 |
| [L23](../tex/dispersion.tex) | Lemma 2, eq:disp-set, §3.1 | DB6E57711D97 |
| [L24](../tex/transfer.tex) | eq:trf-goal via L25 | CD946C94DD26 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-opt, eq:cnt-fields, eq:cnt-times, eq:cnt-finite | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | §§2–3, eq:hi-gauss, eq:hi-segment, §5 | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | §1, eq:sm-local, eq:sm-solved, eq:sm-common | CF0679C22C1B |
| [Flat lead](M0-06-result.md) | (1), angular and trace tests | 5B80C7E86235 |
| [Product lead](M0-07-forcing.md) | (F1)–(F4) | 08701EE1F897 |
| [Review lead](M0-08-audit.md) | (1)–(4), short exact example | 90B65BC4559E |
| [Verdict lead](M0-09-result.md) | (1)–(4) | 7400816B4E6F |
