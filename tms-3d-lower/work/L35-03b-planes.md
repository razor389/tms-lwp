# L35-03b · Independent review of changing planes and physical continuity

26 December 2026 · [Card](L35.md) · [Derivation](L35-01-planes.md)
· [Flow manuscript](../tex/flow.tex)

I first derived the comparison and tested the tilt using the card and
the reviewed inputs. I then checked L35-01 and the manuscript, including
the revision distinguishing observations from the time slice state.
The verdicts concern the stated local inputs. The comparison on arbitrary
balls has its own review.

| Statement | Verdict |
|---|---|
| (L35.1), L35-01 (9), eq:fl-change | Supported on the entire admissible plane family with room for two changes of data face. Some families require one derivative. |
| (L35.2), L35-01 (19), eq:fl-cell and §§3–4 | Supported for $b=r,a$, including $b=2$ and the weighted logarithm at equality. The same estimates propagate any fixed higher order at the original lower threshold. |
| L35-01 (21), §6.1 | Supported. Bounded weight and ordinary convergence give the unweighted energy conclusions. They can fail to give either sharp weighted conclusion. |
| L35-01 (22)–(26), §6.2 | Supported for the state topology at a fixed nonzero time in a common local slab. The projected observation estimate eq:fl-split is valid for $b>2$. |
| Flow law, persistence and (L35.4) | Supported for the stated maximal flow and the indicated competitor class. No uniform higher bound or height ball enters the restart radius. |
| General unweighted $s=8/3$ | Unresolved at (11) below. |

## 1. What changes when the plane changes

Fix finite $a=s-1\ge5/3$, $r=\min(a,7/4)$, $\rho=r-3/2$,
$\Delta=r-5/3$, $A_r(V)=\|V\|_{H^r}+1_{\{\Delta=0\}}Z(V)$.
Use the blocks, $d_j^b$, $X_b$, $Z_J$, $\mathcal I$ and $F_b$ in
eq:fl-norms and eq:fl-mass, including the ball $j=0$.
The unit physical variables are $(\sigma,y)$. Take compatible real
traces $E=(f_1,\partial_y f_0)$ in $H^r$, with the weight at equality.
For $|p|\le A_1$, $Q_p\ge q_1>0$ use the chart of eq:fl-chart,
with $\sigma-\sigma_0$ at a restart. For $P=p+U=(v,w)$ put
$m=\operatorname{diag}(-1,1,1,1)$, $\mathbf g=m+P\otimes P$, $Q=1-v^2+|w|^2$,
$H=\mathbf g^{-1}$ and $P^\sharp=m^{-1}P$.
Then $H=m^{-1}-P^\sharp\otimes P^\sharp/Q$,
$n^2=Q/(1+|w|^2)$, $T=-nH\,d\sigma$ and
$\partial_\sigma=nT+vw\cdot\partial_y/(1+|w|^2)$.
The physical volume is $\sqrt Q\,d\sigma\,dy$, the chart volume
$\sqrt{Q/Q_p}\,dt\,dx$. All estimates use positive component norms
and coordinate Lebesgue measures. The slope bound and timelike
margin control $n,1/n$ and the shift. The chart preserves the slices.

With $D_p,n_p,\beta_p$ as in eq:fl-chart, $dx=\det D_p\,dy$,
$dt=n_p\,d\sigma$, $0<c\le n_p\le1$. For the two slope maps,
$$
 \begin{aligned}
 q(0)&=\big(n_p^{-1}(f_1-\beta_p\cdot\partial_y f_0),
                         D_p^{-T}\partial_y f_0\big)\circ D_p^{-1},\\
 U&=C_p^Tq\circ C_p,\qquad
 \partial_\sigma U=C_p^T\big((n_p\partial_t+
                 D_p\beta_p\cdot\partial_x)q\big)\circ C_p .
 \end{aligned}                                                     \tag{1}
$$
The inverse differentiation uses
$n_p^{-1}(\partial_\sigma-\beta_p\cdot\partial_y)$.
With $\xi_y=D_p^T\xi_x$, a block in either direction meets
only $|j-l|\le C$ from the other coordinates, also at the ball
by the lower singular value bound. Project after composition,
using the uniform $L^1$ kernel. The time dependent spatial
translation preserves each slice norm. These facts give the
two chart bounds with shifted weights as well.

The flux is $Q^{-1/2}m^{-1}P$ and its differential $Q^{-1/2}H$.
L33 Lemma 1 and L31's global time regularity in (1) give, in
$C_\sigma L^2_y$,
$$
 \partial_\sigma U=\mathsf A^i(p+U)\partial_i U,\qquad
 \mathsf A^i(P)=
 \begin{pmatrix}
 2vw_i/(1+|w|^2)&(Q\delta^{ij}-w_iw_j)/(1+|w|^2)\\
 \delta_l^i&0
 \end{pmatrix}.                                                    \tag{2}
$$
Indeed $H^{00}=-(1+|w|^2)/Q$ and $H^{0i}=vw_i/Q$.
The mixed curls $\partial_\sigma w_i=\partial_i v$ give two
copies of $H^{0i}\partial_i v$ in the scalar equation.
All coefficients in (2) extend smoothly to bounded sets even
when the segment between the two slopes leaves $Q>0$.
The actual launches stay timelike by the common threshold.
The use of L13 eq:frame-main and L16 eq:cur-codazzi in the
background discussion of L35-01 is consistent with their full
covariant derivatives, including time and all frame columns.
The present estimate uses L31 on genuine solutions only.

Write $S_p(\sigma)E=U(p,E)(\sigma)$. By L31 Lemmas 1–2 and (1),
let $C_*\ge1$ bound propagation of $A_r$ and same-plane
$L^2$ comparison for $|\sigma|\le1$, on
$A_r\le c_*\varepsilon_r$. The strict choice $\varepsilon_r=\sqrt\Delta$
in L35-01 suffices here. The manuscript uses the stronger
$\varepsilon_r=\Delta^{3/4}$, and both use $1$ at equality.
Take $C_*^2\max(A_r(E),A_r(E'))\le c_*\varepsilon_r$.
Comparison constants depend on the plane family and profiles. They are
independent of the two planes, cutoff scales, higher norms and time direction.

Take the L31 squared envelope at order $r$ with integer two
and multiply by $\mu_j^{-2(r-1)}$, $\mu_j=2^j$. This gives
$$
 d_j^1(q;[-1,1])^2\lesssim
 \sum_{l\le j}2^{-2(j-l)}d_l^1(q(0))^2+
 \sum_{l>j}2^{-4(l-j)}d_l^1(q(0))^2 .                             \tag{3}
$$
Here the left supremum is inside the block bounds on $[-1,1]$.
The estimate passes on each block from smooth approximants.
Sum, then use (1) to obtain $\sup\|\partial_y U\|_2\lesssim\|E\|_{H^1}$.

Fix $0\le d\le1/2$ and $\epsilon=\pm1$. For $0\le x'\le d$
set $V(x')=S_p(\epsilon x')E$ and $Y(x')=S_{p'}(\epsilon(d-x'))V(x')$.
The defect of $p'+V$ in the signed system on $p'$ is
$$
 f(x')=\epsilon\big(\mathsf A^i(p+V)-\mathsf A^i(p'+V)\big)
           \partial_i V,\qquad
 \|f(x')\|_2\lesssim |p-p'|\|E\|_{H^1}.
$$
Only the top row contributes. The bottom three rows vanish even
for negative time. At each new face the spatial row is compatible.
The first $C_*$ pays for $V(x')$ and the second for
$S_{p'}(\epsilon h)V(x')$ where $x'+h$ is on the segment.
Restart that exact launch at $x'+h$. L33 Lemma 7 identifies the
two versions up to the target by equality on arbitrary initial
balls. Both have the required local reference bound by compact
multiplication and either $Z$ or the power gap above $5/3$.
Both time directions are available even when $h<0$.
One same-plane comparison gives
$$
 \begin{aligned}
 \|Y(x'+h)-Y(x')\|_2
 &\le C_*\|V(x'+h)-S_{p'}(\epsilon h)V(x')\|_2\\
 &\le C_*|h|\|f(x')\|_2+o_{x'}(|h|).
 \end{aligned}
$$
The second step uses strong $L^2$ derivatives at the initial face.
The argument of L32 §6 applies directly with this increment.
Subtract $C_*\int_0^{x'}\|f(v')\|_2\,dv'+\eta x'$ from
$\|Y(x')-Y(0)\|_2$. The continuous difference has strictly
negative upper right derivative before the end. A positive
final value forces an earlier minimum, an impossibility.
Let $\eta\downarrow0$ and change the initial trace on $p'$.
Interchanging the two members gives
$$
 \|S_{p'}(\epsilon d)E'-S_p(\epsilon d)E\|_2
 \lesssim\|E'-E\|_2+d|p'-p|\min(\|E\|_{H^1},\|E'\|_{H^1}).          \tag{4}
$$
At $E=E'=0$ the perturbation difference vanishes. The full
difference then equals $p'-p$, with infinite global $L^2$ norm
for distinct planes.

For the optional smoothing check L35-01 (10), put
$\alpha=2r-5/2\in[5/6,1]$. For increment block $k$ and
differentiated block $l$, the first kernel moment gives
$\min(1,2^{k-j})$. The remaining factor after Bernstein on
the lower block is
$$
 \mu_{\min(k,l)}^{3/2}\mu_l^{1-r}\mu_k^{-r}=
 \mu_k^{-\alpha}
 \begin{cases}
  2^{-(r-1)(l-k)}&k\le l,\\
  2^{-(5/2-r)(k-l)}&k>l .
 \end{cases}
$$
Both coefficient differences use the same increment estimate,
with $\|d\mathsf A\|\lesssim |p|+\sup\|V\|_{H^r}$ on the
encountered sets. The product of the minimum with
$\mu_k^{-\alpha}$ is at most $2^{-\alpha j}$. The remaining
kernel sums against the two $\ell^2$ sequences of separately
maximized blocks. This covers the ball, separated frequencies
and comparable inputs returning to low output, also at $\alpha=1$.

## 2. The two limits in frequency and time

Fix $b\ge r$, $p^n\to p$, $E^n\to E$ in $H^b$, and $Z(E^n-E)\to0$
if $r=5/3$ for the weighted conclusions. Keep the above room.
The input tails are uniformly small by convergence and (1).
For $N>b$ integral, the squared envelope and the time row at
order $b$ have kernels at output $j$, input $l$,
$$
 \begin{aligned}
 K_{jl}&=2^{-2(N-b)(j-l)_+-2(1+b)(l-j)_+},\\
 D_{jl}&=2^{-(N+1-b)(j-l)_+-(b-1)(l-j)_+}.
 \end{aligned}                                                     \tag{5}
$$
Indeed L29 Lemma 3 holds for every order above $-1$ at one
threshold. Use the common contractive trace cutoff of L31 §3
and pass first on each block. In L31 eq:lim-time one can
multiply at order $r$ by $\mu_j^{b-r}$, taking $N>b$ already
in the telescope. This gives the second kernel acting on
$d_l^b(q)$. The truncated right sides converge in $C L^2$
by convergence of slopes in $C H^1$ and uniformly in space.
Spatial derivatives follow from the spatial block support.
For $j\ge m$ split at $l=m/2$, using geometric decay below
and the full summable kernels above. For $Z$, use $b=5/3$
in the first line and $w_j^2/w_l^2\le1+|j-l|$ before Young
in $\ell^3$. All tails remain uniform after (1).

Finite physical blocks converge by (4). This and (5) give
$X_b$ convergence, hence $C H^b$ and uniform spatial convergence.
The difference of (2) is bounded in $C L^2$ by a constant times
$$
 \|\partial_y[U]\|_{C L^2}
 +\big(|[p]|+\|[U]\|_{C L^\infty}\big)\|\partial_y U\|_{C L^2}.
$$
Brackets denote differences, and $U$ on the right is the limit.
This supplies the finite time derivative blocks. Together with
(5) it gives $X_{b-1}$ convergence for every derivative.
Ordinary convergence with a bounded weight at equality suffices
up to this point for all unweighted energy conclusions.

For the observations put $X_j=\mu_j\|P_j q\|_{L^2_KL^\infty_x}^2$,
$X=\sum_jX_j$, $h=|K|$. Start with $K$ in one closed chart half.
L31 uses L25 at weight $1/2$, both signs included, $X\le1$.
The following estimates can first be used on smooth approximants
with the same uniform tails. At fixed $K$ the left sides pass by
finite block convergence and monotone limits. The right sides
are bounded by input envelopes or (5) uniformly in $K$.

* At $b=5/3$ let $C_j^2=\sum_l2^{-|l-j|/4}d_l^{5/3}(q(0))^2$,
  $z_j=w_j C_j$, $L_h=\log_2(1/h)$, $\ell(h)=1+L_h$. By
  L31 eq:lim-tail the cost for $j\ge m$ after dividing by
  $F_{5/3}(h)$ is at most a constant times
$$
 \sum_{j\ge m}(1+|j-L_h|)^2 2^{-|j-L_h|/3}z_j^2
 +\ell(h)h^{2/9}(h^{-1/3}X)^{2/3}\|z_{\ge m}\|_6^2 .               \tag{6}
$$
  Indeed $\ell(h)/(1+j)\le1+|j-L_h|$. The first sum costs
  $C\|z_{\ge m}\|_\infty^2$ and the second coefficient is
  bounded by L31 eq:lim-mass. Weighted convolution gives
  uniform $\ell^6$ tails. A bounded weight alone need not
  have these tails.
* For $5/3<b<2$ use $B_l$ of eq:fl-higher, with all four
  derivative suprema, and
  $C'_j(b)=\mu_j^{b-1}\sum_l\min(1,\mu_l/\mu_j)B_l$.
  The summable kernel on $\mu_l^{b-1}B_l$ has exponents
  $2-b$ for $l\le j$ and $b-1$ for $l>j$. The order $r$
  factor of L31 eq:lim-block is $\mu_j D_j(K)^2$ in that
  notation. Thus, using the count on $K$ itself,
$$
 \frac{X_j}{h^{2b-3}}\lesssim
  y^{-(2b-3)}(1+y^{1/3})\log(1+y)\, C'_j(b)^2,\qquad
  y=\mu_jh,\quad j\ge1 .                                          \tag{7}
$$
  The coefficient is bounded for fixed $b$, by $2b-3<1$
  below one and $2b-3>1/3$ above. Use $X_0\lesssim hB_0^2$.
  The $C'(b)$ tails follow from (5). At $b=r>5/3$, the
  stronger trace size $e=\|q(0)\|_{H^r}\lesssim\Delta^{3/4}$ also gives
  the gap-uniform version in L35-01 (13). Indeed
  $\Delta^{-3}e^4$ and $\Delta^{-1}e^{4/3}$ are bounded.
* For $b\ge2$, use $X_j\lesssim h\mu_j^4\sup\|P_j q\|_2^2$
  directly, including the ball. At $b=2$ the first kernel
  in the definition of $C'_j(b)$ would no longer decay on
  $l\le j$. Bernstein avoids that sum.

Split any crossing interval at zero, using $F_b(h_\pm)\le F_b(h)$.
Both charts transfer the tails by bounded index changes. From
chart to unit physical interval of length $h$ use the Jacobian
$n_p^{-1}$ on the squared observation and $F_b(n_p h)\le F_b(h)$.
In reverse the ratio $F_b(h/n_p)/F_b(h)$ is bounded for
$0<h\le n_p$, using $n_p\ge c$. For the difference of two
unit physical perturbations the finite outputs satisfy
$$
 \frac{\sum_{j<m}\mu_j\|P_j[U]\|_{L^2_KL^\infty_y}^2}{F_b(h)}
 \lesssim 2^{4m}\frac{h}{F_b(h)}\sup_I\|[U]\|_2^2,\qquad
 I=[-1/2,1/2].                                                     \tag{8}
$$
The quotient is bounded, including $h/F_2(h)=1$. First
choose $m$ for the separate tails in (6)–(7) or the Bernstein
bound, then pass in (8) by (4). This proves the normalized
convergence uniformly over all positive lengths. For $b<2$,
$h/F_b(h)\to0$ also proves little-oh for the mass of a single
graph, uniformly on a convergent family.

## 3. Physical synthesis and restarts

Use one dyadic $R=2^{-k}$ satisfying eq:fl-scale in a
neighborhood with a larger upper bound on $A_r(G)$
and decreased positive margin. The data are in
$H^{a+1}\times H^a$, with $Z$ on the slope
$G=(\phi_1,\partial_z\phi_0)$ at equality.
At any launch time $\tau_c$ take $\sigma=(\tau-\tau_c)/R$
and $y=z/R-i$ in cell $i$. The weak flux integral acquires
$R^3/\det C_p$ on passing to chart variables, since the
height is divided by $R$ and the slope values are unchanged
by dilation. Each cell uses its own $C_{p_i}$.

On a subset $D$ use the lists $\mathcal A_b(D),B_k(D),T_6(D)$
of §4. L34 Lemma 2 applies to differences at fixed $R$.
For $b\ge r$ the square estimate uses any even integer $m_0>b$
in eq:asm-kernel, giving positive exponents $m_0-b,b-3/2$.
Thus for $D=\{i:|i|>A\}$ these input sizes vanish uniformly
as $A\to\infty$ on a convergent data sequence, by approximation
by the limit and a finite initial list. For the last two sizes
at equality this uses convergence in $Z$. In $B_k$ the square
sum over cells is inside the sixth power norm. Exchanging
them is obstructed by L34 eq:asm-disjoint.

Use L34 eq:asm-tail on the two separate lists in eq:fl-sum.
Partition derivatives cancel for the full sum only.
The derivative costs $R^{-1}R^{3/2-(b-1)}=R^{3/2-b}$.
For $K$ of length $d$ put $h=d/R$. L34 eq:asm-interval
keeps $n_{p_i}^{-1}$ inside the cell sum at intervals of
length $n_{p_i} h$. The resulting normalized bounds are
$$
 \frac{\mathcal I(\mathcal T_R^D(p+U),K)}{F_b(d)}
 \lesssim_b
 \begin{cases}
 R^{-\min(2b-3,1)}\mathcal A_b(D)^2& b>5/3,\\
 R^{-1/3}\big(B_k(D)^2+(1+k)T_6(D)\big)& b=5/3 .
 \end{cases}                                                      \tag{9}
$$
The second line follows from eq:asm-logcell and
$h^{2/3}(1+k+\log_2(1/h))\lesssim 1+k$.
This proves the required spatial tail for observations.
For $Z_J$ use L34 eq:asm-z.

On the remaining finite list the plane constants converge
separately. Apply (4)–(8) and L34 eq:asm-out to the differences.
For $Z_J$ use $w_j\le w_k w_l w_{|j-k-l|}$. For observations,
block order $1/2$ cancels the dilation, with constant-row cost
$h\sum_i|[p_i]|^2$. The ratio $F_b(h)/F_b(Rh)$ is bounded at
fixed $R$, by $R^{-1/3}(1+k)$ at equality. To isolate physical
outputs $j\ge m>k$, split the input at $l=(m-k)/2$. The lower
part gains a vanishing kernel tail, and the upper part uses
the normalized cell tails. This argument also justifies moving
time centers on common subintervals. Pull back first to relative
time. For a fixed solution translate the finite blocks by strong
$L^2$ continuity and (8), keeping the high tails of the original
interval lengths. For varying affine slice maps on the common
time domain, use their uniform Jacobian bounds and density of
compact smooth functions on a compact range in $L^2$.

The height difference $W$ has
$\sup_J\|P_0 W\|_2\le\|P_0 W(\tau_c)\|_2+(R/2)\sup_J\|P_0[P_{\rm t}]\|_2$
and $\mu_j\|P_jW\|_2\le2\|P_j[P_{\rm sp}]\|_2$ for $j\ge1$.
The ball is necessary, as is seen from
$L^{-3/2}\psi(z/L)$ with fixed nonzero smooth compact $\psi$
and zero velocity as $L\to\infty$. Thus the solution norms
of eq:fl-flow and eq:fl-equality are continuous in the stated
data topology. At equality bounded $Z(G)$ and ordinary
convergence still suffice for the unweighted energy conclusions.
The limit has bounded $Z$ by finite partial sums.

The uniqueness class is that of L34 Lemma 1, using L33
Lemma 7 with the constructed graph as reference and local
$L^\infty_\tau H^{5/3}_z$ slopes up to included faces for the
timelike competitor, with positive margin on compact
subcylinders. This gives the flow law on overlaps in either
direction. On a compact interval enlarged back to zero,
continuity into $C_0$ gives continuity of the infimum of $Q$.
The positive margin and the continuous state path give a
common lower-order mesh radius. Iterate continuity at finitely
many mesh points with strict room in the bounds. Supremum
block norms glue by finite sums, and the observation over an
interval of length at most one splits at faces with smaller
denominators bounded by the full denominator. The same proof
with (5) and L34 eq:asm-kernel propagates any $b>a$ on this
mesh. Higher regularity implies the lower topology even at
weighted equality. Uniqueness therefore identifies the maximal
intervals. All Sobolev orders give smoothness by (2) and
spatial embedding. Local smoothness alone supplies no global
higher Sobolev assumption.

If the divergence in (L35.4) failed at a finite endpoint,
a sequence approaching it would have bounded $A_r$ and a
common positive margin. The same radius works at every member
even if the higher norms or the height ball tend to infinity.
One sufficiently late restart then crosses the endpoint.

## 4. Tests on bounded balls

For the spatial tilt of §6.2 set $p_c=(0,c,0,0)$,
$v_c=(1+c^2)^{-1/2}$, $\xi=(-v_c,1,0,0)$,
$\lambda=2^j$, $\delta_j=\delta$ in the strict case and
$\delta/w_j$ at equality. For $P=p_c+h_j\xi$ with
$h_j=\delta_j\lambda^{-a}\cos(\lambda(y_1-v_c\sigma))$,
$$
 Q(P)=\frac{(1+c^2+c h_j)^2}{1+c^2},\qquad
 Q(P)H(\xi,\xi)
 =Q_{p_c} m^{-1}(\xi,\xi)-m^{-1}(p_c,\xi)^2=0 .
$$
The Hessian is a scalar multiple of $\xi\otimes\xi$,
so these are exact graphs with uniform margin. Choose fixed
$0<c<1/2$ and $c'=c+\lambda^{-1}$. Cut off the perturbation
height and velocity at the initial face, preserving the gradient
by differentiating the cut height. The multiplier estimates
of L35-01 (23) follow from translating the Fourier transform
of the smooth cutoff. Below and above $j$ away from the central
blocks use arbitrary decay in $\max(\mu_l,\lambda)$ times the
volume factor $\mu_l^{3/2}$. The sole velocity difference costs
an extra $\lambda^{-1}$. This pays the endpoint weight as well.

The common interior at $|\sigma|=d\le1/2$ contains $B_1$ by
L33 Lemma 7, whether the cutoff is one on $B_2$ or $B_3$.
On that ball the $L^2$ difference of the first spatial
perturbations is bounded below by $c_1(c)d\delta_j\lambda^{-a}$
for every fixed $d>0$ and large $j$. Indeed
$\lambda(v_{c'}-v_c)d\to-cd(1+c^2)^{-3/2}$, and integrating
the squared sine against the disk areas gives half the ball
volume in the limit for either time direction. For any
$0\le b<1$ the proposed right side of (4) at order $b$
would be $O(\delta_j\lambda^{-a}(\lambda^{-1}+d\lambda^{b-1}))$.
Negative orders are smaller still. Replacing $E_{c'}$ by
$E_c$ at the new plane costs $O(\delta_j\lambda^{-a-1})$
by same-plane comparison. This shows the derivative loss for
identical perturbation traces and tests the linear factor in $d$.

Now cut off the full height and velocity on the original
physical slice. These states can be in any small data ball
about zero and have mutual distance $O_a(\lambda^{-1})$.
The initial margin follows from the small velocity. For a
fixed nonzero time on the common slab the projected difference
on $B_1$ has the same lower bound up to $O_N(\lambda^{-N})$.
Indeed $P_j$ annihilates the constant, equals one on both
wave frequencies and has a Schwartz kernel tail outside the
buffer to the cone boundary. The uniform external slope bound
follows from L34. Multiplying by $\lambda^a$ in the strict case
or $w_j\lambda^{5/3}$ at equality gives a positive lower bound.
This proves the asserted nonuniformity of the **state map**.

A separate test at $a=5/3$ uses zero height and
$\phi_1=(\delta/w_j)\lambda^{-1/6}\psi(\lambda z)$ as in L31
eq:lim-pulse. The data tend ordinarily to zero and
$Z(G)\simeq\delta$. The projected time derivative bound
$C(\delta/w_j)\lambda^{5/6}$ keeps a nonzero projected velocity
of size $\gtrsim(\delta/w_j)\lambda^{-1/6}$ for $0\le\tau\le c/\lambda$.
This yields the lower bound in §6.1 and defeats convergence in
$\mathcal M_{5/3}$ and $Z_J$ for that weaker input hypothesis.

**Scope of observations.** The first manuscript abstract could
be read as attributing failure of uniform continuity of the
interval norm to the tilted state example. This inference
would fail for $a>2$. The revised abstract and eq:fl-split
resolve the issue. In fact a common $L^\infty_\tau L^2_z$
estimate for differences from the initial face follows even
without the arbitrary ball theorem. In each L34 cell apply
L31 eq:lim-balls on $B_3$ from zero for $|\sigma|\le1/2$.
Its target contains $B_2$ and the data on $B_3$ are the
given slopes in scaled coordinates. Restore $R^{3/2}$ and
sum squares by bounded overlap. For $a>2$, Bernstein gives
$$
 \mathcal M_a([P];J)^2\lesssim
 2^{4m}\|[G]\|_2^2+
 2^{-2(a-2)m}\big(\|P^0\|_{X_a}+\|P^1\|_{X_a}\big)^2 .            \tag{10}
$$
Thus the observation is uniformly continuous on bounded order
$a$ data with a common margin on the common local slab.

The lower observation $\mathcal M_r$ is also uniformly
continuous when $r<a$. Then $r=7/4$. Choose
$r<b_+<\min(a,2)$. In (7) at $b=r$ use
$C'_j(r)=2^{-(b_+-r)j}C'_j(b_+)$. For chart outputs $j\ge m\ge1$
the normalized squared tail is at most
$C 2^{-2(b_+-r)m}\|E_i\|_{H^{b_+}}^2$ in each cell.
Sum over all cells using L34 eq:asm-square, (1) and the same
split of eq:asm-out after (9). For low inputs the geometric
output tail multiplies the bounded full normalized input
sum, including the constants. High inputs have the just
proved decay. At fixed $R$ these bounds are uniform on the
data ball. Finish by (8) in physical variables and the
global $L^2$ comparison above. The case of the top observation
for $a\le2$ has a separate test in [L35-03c](L35-03c-focus.md).
No conclusion about it is needed for this audit.

## 5. First unsupported endpoint estimate

No failing line remains in the assigned assertions under their
stated hypotheses. For an unweighted extension, one would need
a common smooth lifespan and, along this route,
$$
 \mathcal I(q,K)\ \stackrel{?}{\lesssim}\
       |K|^{1/3}\|q(0)\|_{H^{5/3}}^2                               \tag{11}
$$
for small unweighted data on that interval. The excess count
in L31 eq:lim-tail uses $\|z\|_6^2$ even before logarithmic
normalization. A single high annulus with fixed order $5/3$
size excludes bounding that coefficient by the unweighted
square sum. This is an obstruction to the coefficient bound.
The equality pulse tests the stronger logarithmic divisor.
Neither test refutes (11). A direct test for repair is whether
the signed graph estimates can replace that excess contribution
by $C|K|^{1/3}\|q(0)\|_{H^{5/3}}^2+\mathcal I(q,K)/2$ under
the small mass bootstrap, with no weighted input.

## Inputs and locators

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L35.md) | (L35.1), (L35.2), (L35.4) | F004FA6B44B4 |
| [Conventions](../notes/notation.md) | Chart, signs and blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | Lemma 1, eq:frame-main | B24472725A08 |
| [L16](../tex/current.tex) | Lemma 2, eq:cur-codazzi | 726E074326D3 |
| [L25](../tex/counting.tex) | Lemmas 1–3, eq:cnt-opt, eq:cnt-block | 4B6C648D4DDB |
| [L29](../tex/comparison.tex) | Lemma 3, eq:cmp-small, eq:cmp-tail | 55FF8359763C |
| [L31](../tex/completion.tex) | Lemmas 1–3, eq:lim-envelope, eq:lim-time, eq:lim-tail, eq:lim-balls and §5 | 7E3A111AEA50 |
| [L32](../tex/uniqueness.tex) | §6, eq:path-increment, eq:path-fixed | 6963A4D21C4D |
| [L33](../tex/local.tex) | Lemmas 1, 4, 7, eq:loc-solved, eq:loc-product and eq:loc-step | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 1–4, eq:asm-kernel, eq:asm-out, eq:asm-tail, eq:asm-z, eq:asm-interval and eq:asm-logcell | A0A8C1491A0F |
| [Plane calculation](L35-01-planes.md) | §§1–5, (1)–(26) | 541863B605DD |
| [Flow manuscript](../tex/flow.tex) | Revised abstract, §§1–4 and §§6–8, eq:fl-split and eq:fl-restart | 7D2DE3FFE08C |
