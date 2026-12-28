# L10-03 · Independent review of completion, tangents and local comparison

24 December 2026 · [Card](L10.md) · [Graph conventions](../notes/notation.md)

## Scope of the test

I first tested (L10.1)–(L10.3) from the stated smooth inputs,
then the physical cone argument. The conclusions below use
[L9-04 (1)–(5)](L9-04-result.md) and [L7-04 (1), (7)–(8)](L7-04-result.md).
All the norms use positive components and Lebesgue measures in the
displayed coordinates. Constants allow $|p|\le A_1$, $Q_p\ge q_1>0$,
the profiles, fixed exponents and a lower bound on any positive L7 gap.

Write $a=s-1$, $r=1+\gamma=\min(a,7/4)$, $a\ge5/3$, and use
$$
 Z(v)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jv\|_2)_j\|_{\ell^6},
 \qquad
 \mathfrak a(v)=\|v\|_{H^r}+\mathbf1_{\{r=5/3\}}Z(v).
$$
Real initial slopes are compatible if their spatial part is a
gradient. Take $\mathfrak a(q^{\rm in})$ sufficiently small,
leaving room for the fixed multiplier norms, one propagation
and restart in L9. The size can be chosen independently of
higher orders. The height may have a free constant.

* (L10.1) is supported in the strict range. At $a=5/3$ uniform
  admissibility of the smooth sequence gives the ordinary conclusion.
  Use convergence in $H^{5/3}$ **and** $Z$ for continuity into the
  corresponding weighted output and the mass norm proved below.
* (L10.2)–(L10.3) are supported in the strict range for the stated
  $C_tH^a$ divergence competitor. At equality the direct global
  path needs uniformly small $Z$ on the steps where L9 is used.
  The local proof permits locally essentially bounded weighted traces
  by choosing a sufficiently small radius.
* Local comparison holds on small physical cones under the hypotheses
  below. Agreement propagates through a compact cone. Neither this
  implication nor an estimate on one ball constructs a global solution
  for general data.

## Strong completion and time suprema

Let $d_l=2^{al}\|P_lq^{\rm in}\|_2$ and fix an integer $m>a$.
For $l\ge j$ set $K_{j-l}=2^{-a(l-j)}$, for $l<j$ set
$K_{j-l}=2^{-(m-a)(j-l)}$. Formula (5) of L9-04 bounds the
sequence $D_j=2^{aj}\sup_I\|P_jq\|_2$ by $C_m K*d$, extending
sequences by zero below the ball. Let $\omega_j=1$ or, at
$a=5/3$, $\omega_j=\sqrt{1+j}$. For $p_*=2$ in the first case
and $p_*=6$ in the second, splitting at $l=b/2$ gives
$$
 \|\mathbf1_{j>b}\omega_j D_j\|_{\ell^{p_*}}
 \lesssim_m \|\mathbf1_{l>b/2}\omega_l d_l\|_{\ell^{p_*}}
   +C_m2^{-c b}\|\omega_l d_l\|_{\ell^{p_*}},\qquad c>0 .       \tag{R1}
$$
Indeed the weight ratio is at most $\sqrt{1+|j-l|}$ and the
kernel still decays geometrically. Initial norm convergence makes
the right side uniformly small in the approximating family. For
the remaining finitely many outputs use the same-plane $C_I L^2$
comparison L9-04 (3) on every pair. The actual $P_0$ is included.
This proves the Cauchy assertion with the time supremum inside
the sum. Finite overlap and sum one embed $X_a$ into $L^\infty_IH^a$.
First take the limit in $C_IH^a$, then pass through finite lists
of blocks and use (R1). This proves the bounds, independence,
comparison and continuity by the same argument on converging data.
At equality an admissible sequence converging just in $H^a$ gives
this unweighted limit by comparison with $\mathsf S_j q^{\rm in}$.
These canonical approximants converge also in $Z$ by finite
tails and Plancherel.

Uniform convergence follows from $a>3/2$. Thus $Q\ge3Q_p/4$
persists and $\mathcal P(q)-\mathcal P(0)$ converges in $C_I L^2$
by a bounded derivative. Both divergence and all curls pass in
distributions. With the given primitive at zero,
$$
 F(t)=F_0+\int_0^t q_{\rm t}(v)\,dv,\qquad \partial_xF=q_{\rm sp}
$$
by the mixed curls. The increment is in $C^1_I H^a$. On the
annuli $2^j\|P_j F\|_2\lesssim\|P_j q_{\rm sp}\|_2$.
Integrate $P_0 q_{\rm t}$ from $P_0 F_0$ on the ball, also for
differences. This proves $C_I H^{a+1}\cap C_I^1 H^a$ and
continuity there and in $X_{a+1}$ for inhomogeneous heights
with converging initial heights. The initial velocity is
$q_{\rm t}(0)$. Slope convergence alone misses even an additive
constant.

For $X=(\tau,z)$ the physical formulas are
$$
 f(\tau,z)=F(n_p\tau,D_p(z+\beta_p\tau)),\quad
 d_X f=C_p^T q\circ C_p,\quad
 q_{\rm t}(0)=n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0)\circ D_p^{-1}.
$$
The space and time Jacobians are $\det D_p$ and $n_p$.
The common physical interval is at least $[-1,1]$ since the
half length is $1/n_p$. Each output meets $O(1)$ input blocks
at bounded index distance, including the ball. The shifts are
translations on each slice. Thus (R1) and weighted continuity
transfer to perturbations for fixed $p$. For two constructed
graphs pass L9-04 (4) on each bounded ball by convergence
there, retaining the affine slope difference for distinct planes.

For varying planes and converging physical perturbations, (4)
from zero gives $C_tL^2$ convergence of the perturbation slopes
on any fixed ball by adding and subtracting the plane difference
on bounded sets. Compare each graph with its own plane on
unit balls with centers in $\mathbb Z^3$ outside radius $K+3$.
Their radius-three enlargements lie outside $B_K$ and have
bounded overlap. Thus the exterior $C_tL^2$ norm beyond $K+4$
is bounded by a constant times the initial exterior $L^2$ norm
beyond $K$. This goes to zero uniformly. Input tails in the
different charts are uniformly small by finite overlap. Hence
(R1) gives joint continuity on the common physical interval.
No global $L^2$ norm of a nonzero affine slope was used.

## Mass norm

Apply L7 separately on the two closed halves $J$ of $I$.
For each fixed $j$, Bernstein transfers the $C_I L^2$ convergence
to $C_I L^\infty$ of $P_jq$. Passing first through finite lists
gives for every $K\subseteq J$ of length $h$
$$
 \mathcal I(K)\lesssim h^{2\gamma-1}\|q^{\rm in}\|_{H^r}^2
              +\mathbf1_{\{\gamma=2/3\}}h Z(q^{\rm in})^6 .    \tag{R2}
$$
Use canonical approximants when passing the trace on the right.
This step gives lower semicontinuity. In the strict range take
$\sigma=1/2+(\gamma-2/3)/2$. Since
$\gamma_\sigma=\sigma+(1+\sigma)^{-1}-1/2$,
$\gamma-\gamma_\sigma\ge(\gamma-2/3)/2$. Impose the additional
strict L7 threshold for this exponent. Then
$$
 \sum_{j>b}2^j\|P_jq\|_{L^2_KL^\infty}^2
 \lesssim 2^{-(2\sigma-1)b}h^{2(\gamma-\sigma)}
                    \|q^{\rm in}\|_{H^r}^2 .
$$
This proves strong mass convergence by the finite-block argument.

At equality a restricted form of L7-04 (7), before absorption,
gives another tail estimate. In its notation let
$X=\mathcal I(K)\le1$, $z_j=\sqrt{1+j}\,c_j(K)$,
$T_b=\mathbf1_{j>b}$. Retain only those outputs in the first
line of (7), with the same counts and full $X$ in (5). Then
$$
 \sum_{j>b}2^j\|P_jq\|_{L^2_KL^\infty}^2
 \lesssim h^{1/3}\|T_b c\|_2^2
       +h^{1/3}X^{2/3}\|T_b z\|_6^2 .                         \tag{R3}
$$
The first term uses $2^{-j/3}\log(1+2^jh)\lesssim h^{1/3}$,
the second uses $\ell^{3/2}$ for the count remainder against
$\ell^3$ for $z^2$. The per-index estimate in the proof of
L7-04 (8) bounds $c_j(K)$ by convolution of $d_l$ with two
geometrically decaying kernels, uniformly in $K$. Apply the
split of (R1) to both terms in (R3). Thus weighted trace
convergence gives strong mass convergence also at equality.
No strict gap at $\sigma>1/2$ is available there.

## Time flux and the path on one plane

For a competitor $q=dF\in C_t H^a$ start on a closed interval
where the lower norm is small. With the [chart](../notes/notation.md)
one has $d\mathcal P_v=a_v H_v$. Put
$G(v)=(\mathcal P^0(v)-\mathcal P^0(0),v_{\rm sp})$.
Spatial approximation in $H^1\cap L^\infty$ proves
$\partial_i\mathcal P^\alpha(q)=a_q H_q^{\alpha\beta}
\partial_i q_\beta\in C_tL^2$. The divergence and mixed curls give
$$
 \partial_tG(q)=(-\partial_i\mathcal P^i(q),\partial_xq_{\rm t})
       \in C_t L^2 .                                            \tag{R4}
$$
Integrate against spatial tests and use continuity up to the
faces to get the strong $C^1_t L^2$ statement. For an increment
$\Delta q=q(t+h)-q(t)$, average $dG$ along this segment.
The average is triangular with lower block the identity and
first diagonal entry uniformly negative by
$a_vH_v^{00}\le-c<0$. Its inverse converges in $L^\infty$ to
$(dG_q)^{-1}$. Applying this inverse to $\Delta G/h$ proves
$q\in C_t^1 L^2$ with
$$
 \partial_t q_{\rm t}
   =-(2H_q^{0i}\partial_i q_{\rm t}
           +H_q^{ij}\partial_i q_j^{\rm sp})/H_q^{00}.
$$
The second mixed term is from the lower rows of (R4). This is
exactly [L9-01 (C1)](L9-01-construction.md), denoted by
$\partial_t q=\mathsf A^i(q)\partial_i q$.

Set $z_j=\mathsf S_jq$. The approximation to the identity is
uniform on compact subsets of each Sobolev space by a finite
net. Thus $z_j\to q$ in $C_t H^a\cap C_t^1L^2$, so
$f_j=\partial_tz_j-\mathsf A^i(z_j)\partial_i z_j\to0$ in
$C_tL^2$. Uniform boundedness and convergence of the coefficients
in $L^\infty$ suffice. Each $z_j(v)$ is a compatible smooth
trace. Its mixed curl as a path need not be used for the flow.

Fix $t$ in this interval and $v$ between zero and $t$.
Let $Y_j(v)=\mathcal U(t-v)z_j(v)$ for the L9 smooth slope flow.
For $\delta$ with $v+\delta$ on this segment, use smooth
uniqueness and comparison once on the remaining interval to get
$$
 \begin{aligned}
 Y_j(v)&=\mathcal U(t-v-\delta)\mathcal U(\delta)z_j(v),\\
 \|Y_j(v+\delta)-Y_j(v)\|_2
   &\le C\|z_j(v+\delta)-\mathcal U(\delta)z_j(v)\|_2
     = C|\delta|\big(\|f_j(v)\|_2+o_{j,v}(1)\big).
 \end{aligned}                                                  \tag{R5}
$$
All three elapsed times lie in $[-1,1]$. Restart is allowed
by (R1) at order $r$ and, when needed, its weighted version.
This includes the reverse order of $v,v+\delta$ by uniqueness
on the overlap and one-sided increments at both endpoints.
The last equality uses the two time tangents at fixed $j,v$.
To integrate, orient $v=\epsilon b$ with
$\epsilon=\operatorname{sgn}t$ for $t\ne0$. Subtract
$C\int_0^b\|f_j(\epsilon c)\|_2\,dc+\eta b$ from
$\|Y_j(\epsilon b)-Y_j(0)\|_2$. The result is continuous with
strictly negative upper right derivative before $|t|$ for
$\eta>0$. A positive final value would force a minimum before
the end, contradicting this derivative. Let $\eta\downarrow0$.
This proves (L10.3) and hence (L10.2), without multiplying
comparison constants over a refining partition.

The constructed trace stays strictly below the restart threshold
by (R1) and the original smallness choice. For a $C_tH^a$
competitor at $a>5/3$, the component of the small lower-norm
set containing zero cannot end inside the common interval,
since agreement and continuity persist at such an endpoint.
The same reasoning works at equality with $C_t Z$ added.
Uniformly small $Z$ on the interval under comparison also works
without $Z$ continuity. At both orders equality of slopes
specifies the height up to the initial constant.

## Physical cones with rough traces

Take a compact cone $\tau=\tau_0+\epsilon b$, $0\le b\le d<L$,
$z\in\overline B_{L-b}(z_*)$, $\epsilon=\pm1$.
Work on a neighborhood, allowing one-sided traces at included
faces. Suppose $P=d_X\phi$ solves
$\partial_\alpha(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0$
in distributions, with $Q\ge q_1>0$ a.e. there. Assume
$P\in L^\infty_\tau H^r_{\rm loc}$ on compact cylinders,
$5/3\le r\le7/4$, and at equality add a local essential bound
on $Z$. Thus $\mathfrak a(\eta P(\tau))$ is essentially bounded
for each fixed smooth spatial cutoff supported in the cylinder.
Uniformly small extensions relative to a fixed plane on a
larger ball suffice for these local hypotheses.

**Representatives.** Use $\pi=-P_{\rm t}/\sqrt Q$,
$V=P_{\rm sp}/\sqrt Q$ on each interior cylinder. The spatial
chain rule holds a.e. in time with uniform $H^1$ bounds on
smaller balls. One may smoothly cut the flux off in the slope
variable outside its compact range with margin. Then
$$
 \partial_\tau(\pi,P_{\rm sp})=(-\operatorname{div}_z V,
                                      \partial_z P_{\rm t})
                             \in L^\infty_\tau L^2_z .
$$
Integrating gives a Lipschitz $L^2$ representative. The inverse
$P_{\rm t}=-\pi\sqrt{1+|P_{\rm sp}|^2}/\sqrt{1+\pi^2}$ is
Lipschitz on bounded sets, so this also holds for $P$. At each
time recover the cutoff $H^r$ and $Z$ bounds from a.e.
times by truncating the Fourier weight and the block lists.
Interpolation gives $C_\tau H^{r'}_{\rm loc}$ for
$3/2<r'<r$, hence joint continuity and the pointwise margin.
The right side above is now continuous in local $L^2$. The
same difference quotient argument as (R4) gives
$P\in C_\tau^1 L^2_{\rm loc}$ and the physical form of (C1)
with $(m+P\otimes P)^{-1}$ and $\partial_\tau$.
Its $00$ entry is $-(1+|P_{\rm sp}|^2)/Q$, irrespective
of the signs of its spatial eigenvalues. On each ball a primitive
exists by line integration of the continuous gradient, first
for interior mollifications and then by uniform convergence.
All traces refer to these representatives. Arbitrary changes
at isolated times would preserve the distributional equation.

**A trace at a small scale.** Fix an interior center $z_c$,
an outer cutoff $\eta=1$ on the working region and a uniform
bound $M$ on $\mathfrak a(W)$ for $W=\eta P(\tau)$.
Set $R=2^{-k}\le1$, $p=P(\tau,z_c)$,
$\delta_r=r-3/2\in[1/6,1/4]$, $D_j=2^{rj}\|P_jW\|_2$.
Write $y=(z-z_c)/R$. For any fixed smooth cutoff $\chi$ in
$B_4$ with $B_{4R}(z_c)$ inside the working region,
$$
 \mathfrak a\big(\chi(y)[W(z_c+Ry)-W(z_c)]\big)
          \lesssim R^{\delta_r} M .                            \tag{R6}
$$
For $j<k$ use the mean value bound on the centered block and
differentiate up to twice in $y$. Its cutoff $H^2$ cost is
at most $C R^{\delta_r}2^{-(1-\delta_r)(k-j)}D_j$
by Bernstein. $H^2$ controls both required norms. For $j\ge k$
the constant part costs $C R^{\delta_r}2^{-\delta_r(j-k)}D_j$.
Sum each geometric tail against $\ell^2$. The uncentered high
block before multiplication has $L^2_y$ norm
$R^{-3/2}\|P_jW\|_2$ and output index $i=j-k$ up to finite
overlap, with the original ball harmless at $k=0$. Thus the
$H^r$ coefficient is $R^{\delta_r}D_j$, with
$\sqrt{1+j-k}\le\sqrt{1+j}$ for the extra weight.
Multiplication by $\chi$ at input $i$ and output $l$ costs,
after weighting, at most
$$
 C\sqrt{1+|l-i|}\,
  2^{-(2-r)(l-i)_+-r(i-l)_+}.
$$
Use two derivatives of the product if $l>i$ and $L^2$ otherwise.
Young proves (R6), including low outputs. A radius between
consecutive dyadic scales only changes constants.

Choose $\chi=1$ near $B_1$ supported in $B_2$. Let
$$
 V_0(y)=R^{-1}[\phi(\tau,z_c+Ry)-\phi(\tau,z_c)]-p_{\rm sp}\cdot y,
 \qquad V_1(y)=P_{\rm t}(\tau,z_c+Ry)-p_{\rm t}.
$$
The compatible perturbation slope $(\chi V_1,\partial_y(\chi V_0))$
has $\mathfrak a$ at most $C R^{\delta_r}M$. In fact (R6)
with a larger cutoff bounds $\partial_y V_0$ on $B_2$ in
$H^1$ and $L^\infty$. Line integration from zero controls
$V_0$ there. Thus $(\partial_y\chi)V_0$ costs this much already
in $H^2$. Spatial smoothing preserves compatibility and
converges in the required norms. Add $p$ to recover the full
slope on $B_1$. The plane can vary with center and time.

**An independent comparison after completion.** First take
$d<L$, $d\le1$ in physical coordinates. Assume each slope
trace on a slightly larger ball has some compatible global
extension $E_b$ about a plane $p_b$ with uniformly small
$\mathfrak a(E_b-p_b)$. All planes lie in one admissible family.
Take the threshold small enough for one propagated trace to
serve again as input to (4) of L9-04. No continuity or
measurability of the extension choices is required.

Let $V^b$ denote the full slope of the completed physical graph
issued from $E_b$ at $\tau_b=\tau_0+\epsilon b$. Restrict
$Y(b)=V^b(\tau_d)$ to $B_{L-d}$. Then
$$
 \begin{aligned}
 \|Y(b+h)-Y(b)\|_{L^2(B_{L-d})}
 &\lesssim \|E_{b+h}-V^b(\tau_{b+h})\|_{L^2(B_{L-b-h})}\\
 &=\|P(\tau_{b+h})-V^b(\tau_{b+h})\|_{L^2(B_{L-b-h})}
   =o_b(|h|).                                                  \tag{R7}
 \end{aligned}
$$
The first line uses the remaining duration $d-b-h$.
To check it at different data faces, approximate each extension
separately by smooth traces. Translate the smooth graph issued
at $\tau_b$ to start at $\tau_{b+h}$, using its own plane and
actual trace there. By (R1) at the lower order with the chart
transfer this trace is admissible. Smooth uniqueness identifies
the two evolutions of that graph on the overlap. Apply physical
(4) from that face and take limits on the two balls. This proof
avoids any appeal to uniqueness for arbitrary rough solutions.

The physical tangents at $\tau_b$ coincide on a neighborhood
of $\overline B_{L-b}$ since their slopes there agree and the
solved system is local. This proves the last line of (R7).
The velocity always uses increasing physical time even when
$\epsilon=-1$. Both signs of $h$ are allowed within $[0,d]$.
The argument after (R5) makes $Y$ constant. In particular
$P(\tau_d)=V^0(\tau_d)$ on the final ball. For two such
competitors this and (4) give
$$
 \|P^1(\tau_d)-P^0(\tau_d)\|_{L^2(B_{L-d})}
       \lesssim\|P^1(\tau_0)-P^0(\tau_0)\|_{L^2(B_L)} .          \tag{R8}
$$
Integrating the time components on the final ball gives the
height increment bound with the additional factor $d$.

For the local $L^\infty_\tau H^r$ hypotheses apply (R6),
rescaling physical space and time by $R$ and height by
$R^{-1}$. Slopes are unchanged in value and the divergence
acquires a common factor $R$. Both $L^2$ norms in (R8)
gain $R^{-3/2}$, which cancels. Thus (R8) holds on every
sufficiently small cone. The scale is uniform on compact
sets by a finite cover, the bound on $M$ and the plane family.
Propagate agreement through the given compact cone by steps
of length at most $R/2$. At a current radius $l\ge R$ use all
balls of radius $R$ inside $B_l$. Their concentric balls of
radius $R-h$ cover $B_{l-h}$ for $0<h\le R/2$, since the
available centers have radius $l-R$. If $l<R$ use that whole
ball for the remaining time. Smaller cones with base radius
tending to $L$ suffice in the open domain. A uniform quantitative
large-cone estimate does not follow just by this covering.

The representation by a completed solution on small cones
also upgrades local traces to $C_\tau H^r$ and, at equality,
$C_\tau Z$ after spatial cutoffs. Center cones at each point
of a slice in both time directions and use a finite subcover
on compact subsets. Cutoff continuity follows from the kernel
in (R6). The dilation is fixed on each cone.

## Checks of the two drafts

I reviewed [the flow proof](L10-01-flow.md) through (F14) and
[the local proof](L10-02-local.md) through (8) after deriving
the path, tail and extension estimates. The following checks
support their claims with the stated hypotheses.

**Commutator and time derivatives.** For (F6) use $r=1+\gamma$,
$E=\sup_t\|q(t)\|_{H^r}$, $d_k(t)=2^{rk}\|P_kq(t)\|_2$.
The derivative of the solved coefficient is $O(|p|+E)$
because $\mathbf g_v$ has linear term
$\ell\otimes v+v\otimes\ell$ and quadratic remainder.
At difference input $k$ and derivative input $l$, after
putting the lower frequency in $L^\infty$, the cost against
$(|p|+E)d_k(t)d_l(t)$ is
$$
 \begin{aligned}
 &\min(1,2^{k-j})2^{3\min(k,l)/2+l-r(k+l)}\\
 &=\min(1,2^{k-j})2^{-\nu k}
       2^{-\gamma(l-k)_+-(3/2-\gamma)(k-l)_+},
       \qquad \nu=2\gamma-1/2.
 \end{aligned}                                                  \tag{R9}
$$
The spatial kernel moment giving the minimum applies to the
commutator and also to $q-\mathsf S_j q$ in the coefficient
difference. At $\gamma=3/4$ all $k\le j$ cost $2^{-j}$
before the last factor, with no decay in $j-k$. Young with
the summable $k-l$ kernel against two $\ell^2$ inputs gives
the required bound even there. Only then take the time
supremum. At $\gamma=2/3$ this gives $2^{-5j/6}$. The ball
and both signs of high frequencies returning to low output
are included. Applying this to $P_l$ as a difference of
cutoffs yields $2^{-(\nu-\gamma)l}=2^{-\delta_r l}$ after
the weight for the time derivative. This is summable even
with $\sqrt{1+l}$, as required in (F7).

For the tilted example $p=(1,3/4,0,0)$,
$\ell=(16/15,3/5,0,0)$, so $H_{(w,0)}^{0i}=w\ell_i+O(w^2)$.
With $w=\eta_j 2^{-\delta_r j}H(2^j x)$ as in the draft,
$\mathsf S_j w=0$. The surviving quadratic term has $L^2$
size
$$
 \eta_j^2 2^{(1-2\delta_r-3/2)j}
      \|\ell_{\rm sp}\cdot\partial_x\mathsf S_0(H^2)\|_2 .
$$
The profile factor is positive since $\widehat{H^2}(0)>0$
and $\ell_{\rm sp}\ne0$. The exponent is $-\nu$ and the
remainder gains $O(\eta_j 2^{-\delta_r j})$ relatively.
These are actual initial tangents of L9 smooth solutions for
the small strict or weighted choices in the draft.

**Mass and moving planes.** The restricted sum of L10-01 (F9)
extends (R3) to either regime, using
$z_j^*=\sqrt{1+j}\,2^{-j(\gamma-2/3)}c_j$. Equations
(R1) and (R9) give its required tails for the convergent
trace family. With $\vartheta=2\gamma-1$ the second term
is $o(1)h^{1/3+2\vartheta/3}$, bounded by $o(1)h^\vartheta$
because $0<h\le1$. The low output list costs $C_b h$
times the squared $C_I L^2$ distance. This verifies the
supremum over $K$ in (F10).

For (F14) let $V^i=d_X f^i$ and $\mathsf B^j$ be the
physical matrix of L10-02 (3). With physical velocities
$v=P_{\rm t}$ and spatial slopes $w=P_{\rm sp}$, its first
row is $(2vw_j,Q\delta_{jl}-w_jw_l)/(1+|w|^2)$.
Consequently
$$
 \|\partial_\tau V^0-\mathsf B^j(p^1+V^0)\partial_j V^0\|_2
 \lesssim |p^1-p^0|\|\partial_z V^0\|_2 .
$$
Even for separated planes this rational matrix has bounded
derivative on bounded sets. Only the actual launched traces
need a timelike margin. Use the physical version of (R5)
at $p^1$ with path $V^0$, integrating this defect over
duration at most one. The slope order-one bound of L9-04 (2)
and same-plane comparison at $p^1$ give (F14).
For the normalized coefficients one can use uniform derivative
bounds on close segments in $Q_p\ge q_1/2$ and divide a
uniform bound by the separation for the remaining pairs.
This verifies the quantitative continuity estimate independently
of the exterior-ball proof above.

**Local proof before completion.** L10-02 takes the opposite
sign for $\pi$ from the signed flux used here. Its formulas
(2)–(3) give the same solved matrix. Its rescaling (4)–(5)
agrees with (R6), including the weight after the shift
$j\mapsto j-k$. On $B_1$, with the compact mollifier and
extensions agreeing on $B_2$, the defect in (6) is a sum
of integrals of
$$
 \epsilon\kappa_\eta(z)
 \big[\mathsf B^i(P(\epsilon a,y-z))-
                  \mathsf B^i(Z_\eta(a,y))\big]
                    \partial_i P(\epsilon a,y-z).
$$
The bracket is $O(\eta^{\delta_r}[P]_{C^{\delta_r}(B_2)})$
by positivity of the mollifier, and the gradient is in local
$L^2$. The spatial Hölder exponent follows by splitting the
translation difference at $2^k\simeq |z|^{-1}$ as in (R6).
The comparison radii in (7) satisfy
$(1-a-h)-(b-a-h)=1-b$ for either sign of $h$. Thus the
argument of (R5) gives (8) before taking the mollifier limit.
The same comparison holds for two independently chosen plane
families. Equality on larger cones follows by the covering
argument above.

## Counterexamples and the next unsupported inference

**Nonlocal smoothing.** Two extensions of the same plane on
$B_2$ may differ by a small smooth velocity bump with nonzero
integral supported outside $B_2$. Its $\mathsf S_j$ projection
is analytic and nonzero, hence cannot vanish on $B_1$. Varying
the extension discontinuously invalidates differentiation of
such smoothed traces on $B_1$. The compact mollifier in L10-02
or the restriction before differentiation in (R7) avoids this
failure.

**Speed.** Take an admissible tilt $p=(c,c,0,0)$, $c\ne0$,
and $0<d<\min(1,L)$. To test replacing $L-d$ by $L-vd$
with $0\le v<1$, choose $0<\eta<(1-v)d$ and a nonconstant
$h\in C_c^\infty((L,L+\eta))$. Then
$$
 \phi=p\cdot X+\alpha h(\tau+z_1)
$$
has $Q=1$ and solves the equation exactly because $d(\tau+z_1)$
is null and proportional to $p$. Multiply its perturbative
height and velocity on the initial slice by a smooth compact
cutoff equal to one on $B_{L+2}(0)$. For $\alpha$ sufficiently
small these smooth compatible data satisfy L9 also at weighted
equality. The smooth cone agreement of L9-02 identifies the
resulting solution with this wave on $B_{L+2-d}$ at time $d$.
The initial slopes equal $p$ on $B_L$, yet at time $d$ differ
from $p$ on an open subset of $B_{L-vd}$. The unit speed in
(R8) is sharp over families admitting this tilt.

**Weighted traces.** Center the block in the final test of
L10-02 at $z_c=0$. For a real annular Schwartz profile $g$
seen by the projecting multiplier, set
$w_j=c_j2^{-j/6}g(2^jz)$. At $r=5/3$ its ordinary norm is
comparable to $c_j$ and its $Z$ norm to $\sqrt{1+j}\,c_j$.
At fixed $R=2^{-k}$, the $j-k$ output of the centered,
cutoff velocity still has weighted size at least
$c R^{1/6}\sqrt{1+j-k}\,c_j$ for large $j$. The cutoff
discards a Schwartz tail and the projection of the subtracted
constant times the cutoff decays faster than any power of
$2^{-(j-k)}$. This verifies divergence for $c_j=(1+j)^{-1/4}$.
For $c_j=\alpha(1+j)^{-1/2}$ with $\alpha>0$ sufficiently small
the corresponding smooth L9 graphs
converge to the plane in $X_{5/3}$ while weighted convergence
fails already at the trace.

Even a continuous unweighted path with compatible spacetime
curl and a small weighted initial trace can fail the restart
test. With the divergent choice of $c_j$ above, take large
indices, $t_j=2^{-j/2}$, and
$$
 F(t,x)=\sum_j 2^{-j}\psi(2^j(t-t_j)) w_j(x),\qquad
 \psi\in C_c^\infty((-1/4,1/4)),\quad
 \psi(0)=0,\quad \psi'(0)=1,\quad \psi''(0)\ne0 .
$$
The supports in time are disjoint. On each support $dF$
costs $O(c_j)$ in $H^{5/3}$, $\partial_t dF$ costs
$O(2^{-2j/3}c_j)$ in $L^2$, and $dF$ tends uniformly to
zero as $t\to0$. Thus $dF\in C_t H^{5/3}\cap C^1_t L^2$
with zero initial slope and a timelike margin, but at $t_j$
its slope is $(w_j,0)$. This is only a test of the path
norms. At $p=0$ the solved equation at $t_j$ would require
$\partial_t^2 F=0$ there, which fails. No failure of uniqueness
for divergence solutions follows.

For a timelike competitor with small $H^{5/3}$ trace, the
first unsupported step toward unweighted uniqueness here is
$$
 q\in C_tH^{5/3},\quad Z(q(0))\ \text{small},\quad
 \partial_\alpha\mathcal P^\alpha(q)=0,\quad q=dF
 \quad\stackrel{?}{\Longrightarrow}\quad
 \operatorname*{ess\,sup}_{|t|<d} Z(\chi q(t))<\infty
$$
for some $d>0$ on each local cutoff. The examples above
preclude obtaining this from the path norms alone. Local
essential boundedness itself suffices for (R6)–(R8).
For general strict data the next construction test is the
sum in the last section of L10-02, for patches $\chi_i$,
$$
 \sum_i\sup_{|\tau|\le T}
     \|\chi_i d_X\phi^{(i)}(\tau)\|_{H^a}^2
   \stackrel{?}{\lesssim}
 C(\text{lower norms, margin},a)\|d_X\phi(0)\|_{H^a}^2 .
$$
One must pay for the inserted plane on each patch, the
finite-radius rescaling and the height cutoff. Uniform bounds
for individual extensions do not establish this square sum.

## Reviewed versions

No external theorem on rough graph evolution is used.
The parent comparison was read after deriving the fixed-target
argument. The versions are SHA-256 prefixes.

| File | Locator | Version |
|---|---|---|
| [Card](L10.md) | (L10.1)–(L10.3), further tests | 626F9E01A53E |
| [Conventions](../notes/notation.md) | Chart, slopes and blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Graph and slice | CC6E497A2751 |
| [Frame](L0-01-geometry.md) | (G1)–(G3) | C4F7A45D3F07 |
| [Mass](L7-04-result.md) | (1), count in (5), (7)–(8) | 8BC8E2A85622 |
| [System](L9-01-construction.md) | (C1), (C10)–(C11), physical chart | 97745D9A1C3D |
| [Comparison](L9-02-comparison.md) | (1)–(3), (7), physical cones | 1EE5B2996E5D |
| [Smooth audit](L9-03-audit.md) | (R7), (R11), path test | 27CBEF976556 |
| [Smooth flow](L9-04-result.md) | (1)–(5) | D3BEFDE71535 |
| [Parent comparison](../../tex/limit.tex) | eq:tail, eq:stateball, eq:restart, eq:tangent | C022C89E6455 |
| [Flow proof](L10-01-flow.md) | (F1)–(F14), tilt and frequency tests | 03AA9362976A |
| [Local proof](L10-02-local.md) | (1)–(8), coverage and weight test | A57325F849BB |
