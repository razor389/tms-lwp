# L12-04 · Independent audit of the strict argument

24 December 2026 · [Card](L12.md) · [Conventions](../notes/notation.md)
· [Physical statement](L11-04-result.md)

## Independent test

I tested the card from its starting versions before reading the L12
derivations. I find (L12.1), (L12.2) and the transfer to L11-04
(1)–(3) supported by those inputs in the strict range. The most
sensitive points are the complement of the scalar trace, absorption
independent of order, and the order of the limits in comparison.
The tests below include failures of stronger intermediate estimates.

Take $a=s-1>5/3$, $r=1+\gamma=\min(a,7/4)$,
$\rho=r-3/2$, $\vartheta=2\rho$, $\Delta=\gamma-2/3>0$.
Write $(t,x)=C_p(\tau,z)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$P=p+C_p^T q$, $q=dF$, $\mathbf g=\mathbf g_q$.
Use the [L7-04](L7-04-result.md) $b_l,H_\gamma,D_j,c_j,W_\gamma$,
including time derivatives, the ball and separate suprema.
Norms use positive components and $dt,dx$ or $d\tau,dz$.
Smallness can depend on the plane bounds, gap and fixed profiles.
Allow arbitrary real compatible smooth slopes $v\in H^\infty$
at zero with $e=\|v\|_{H^r}$ small. All estimates on an existing
half apply throughout each closed initial segment $J$ of length
at most one, in either direction. Write $K\subseteq J$ for an
arbitrary closed interval of length $h>0$.

### Obtaining an exact input

Use [L9-01 (C1)–(C10)](L9-01-construction.md) first. The
symmetrizer has spatial block $(H_q^{ij})$ in the plane chart.
For instance $p=(2,2,0,0)$ has $Q_p=1$ but the corresponding
physical block has eigenvalue $-3$. In the chart $H_0=m^{-1}$
and compactness gives a uniform coefficient ball. For cutoff
radius $R'$ the commutator with the symmetrizer costs
$C(R')^{-1}(|p|+\|v_{R'}\|_\infty)\|\partial_xv_{R'}\|_\infty$
on $L^2$, canceling the extra derivative on the smoothed field.
The residual tends to zero in $C L^2$ at cost
$C(R')^{-2}\|v\|_{H^3}$. In particular the mixed curl can have
the nonzero term $(J_{R'}^2-I)\partial_i v_{R',{\rm t}}$.
On $|t|\le c_*/(1+\|v\|_{H^3})$ take the limit for fixed data
in $C H^m$ for every fixed $m$ by the difference estimate and
interpolation with order $m+1$. The time integral of $q_{\rm t}$
recovers the height with $dF=q$. All geometric estimates below
start on that exact solution.

### From both current faces to one observation

Temporarily assume $E=\sup_J\|q(t)\|_{H^r}\le\varepsilon$ and
$\mathcal I(J)\le1$. Sobolev embedding gives
$|Q(P)-Q_p|\le C(E+E^2)\le q_1/4$. The following checks identify
which parts of L0–L6 are used.

* In [L0-01 (G7)–(G10)](L0-01-geometry.md) each inhomogeneous
  term contains an undifferentiated $q_l$, even in the time row.
  Indeed $U_v-(I-U_v\otimes q_l)U_{v_-}=a_{v_-}^2 H_v q_l$
  for $v=\mathsf S_l q$, $v_-=\mathsf S_{l-1}q$. The normalized
  frame satisfies $\|\mathbf D e_b\|_\infty\lesssim B^2$ for
  $0\le b\le3$ by $\sum_l\|q_l\|_\infty\Lambda_l\lesssim B^2$.
  The return of two high derivatives to the low cutoff in
  [L0-02 (E6)](L0-02-energy.md) costs at most
  $C\mu_l^{2-\gamma}EB\lesssim\mu_l^{3/2}B$.
  The estimate uses the actual $\partial_t\mathsf S_l q$.
  One cannot replace $\partial_t^2\mathsf S_lq$ by a bound
  $C\mu_l\Lambda_l$ on time tilts. In L0-02 (E15)–(E17),
  a carrier at $M$ with envelope at fixed $\mu_l$ has ratio
  $\gtrsim_p\eta\mu_l^{-1/2}M^{1-\gamma}$ to that bound,
  with $H^r$ size $O(\eta)$ on the exact short interval.
* For the four columns $G_b=\Theta(\cdot,e_b)$, divergence and
  exterior derivative cost $CB^2|\Theta|$ in positive norm.
  For example $(dG_b)_{\mu\nu}=\Theta_{\nu\alpha}
  (\mathbf D_\mu e_b)^\alpha-\Theta_{\mu\alpha}
  (\mathbf D_\nu e_b)^\alpha$. The one-form current has face
  $\varrho_q\mathfrak j^0dx=S(T,e_0)d\mu_g$, $T=-nH_qdt$,
  $dV_{\mathbf g}=\varrho_qdt\,dx=n\,dt\,d\mu_g$.
  [L1-04 (1)–(4)](L1-04-result.md) recover
  $H_\gamma\simeq\|P_0q(0)\|_2+W_\gamma$ using the solved
  time row, so no inverse derivative is used on the ball.
* For $\lambda=2^j\ge2$ set $r_j=1/\lambda$. On any interval
  of length at least $r_j$, use [L2-04 (3)–(8)](L2-04-result.md).
  The projected simultaneous derivative of the chord costs
  $B(t)^2+B(t')^2+r_j^{-1}\mathcal I([t,t']_*)$. The divergence
  at the input comes from integration by parts in graph volume.
  The corrected kernel and its commutator kill constants.
  At fixed displacement the source difference costs
  $C\mathcal I(K)D_j(K)$ in $L^1_K L^2$ over valid pairs by
  [L0-04 (7)](L0-04-result.md). Integrate the displacement
  afterwards. This yields (16) of L6-04 for the averaged columns
  on each half. The flat tests have equal norm at the midpoint
  including the two stationary modes. Their residual costs
  $C(|p|+E)E\lambda D_j$ by [L1-02 (B11)–(B12)](L1-02-reconstruction.md)
  for time shifts $O(r_j)$. On shorter intervals and the ball
  (B9) suffices. Young on the two geometric tails of $D_j$
  and absorption on a common partition by $\mathcal I$ in
  L2-04 (9)–(10), with weight one, give
  $H_\gamma(J)+W_\gamma(J)\lesssim e$. This precedes the
  dispersive improvement of the mass.

At frequency $\lambda$ and fixed $M=2^k\le\lambda$ consider
a piece $I\subseteq K$ on which
$$
 U+V+\mathcal I(I)\le c_0,\qquad
 U=M^2|I|/\lambda,\qquad V=(\lambda/M)\mathcal J_k(I),\qquad
 \mathcal J_k(I)=\int_I\Lambda_k^2/M\,dt.                         \tag{R1}
$$
Then $M(1+M|I|)/\lambda\le2$ and $D^2=UV$. Take one interior
$t_*$ with $|I|\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$, including
the zero case. In [L3-04 (4)–(10)](L3-04-result.md) use $i=0$,
$v_{\rm c}=d\mathsf S_k F$, $L'=H_{v_{\rm c}}du$,
$bL'=T_{v_{\rm c}}+N_{v_{\rm c}}$ on the coarse metric.
Its Ricci term includes the coarse mean curvature. For the
corrected phase the exceptional derivative is multiplied by
$F-\mathsf S_k F$, giving $CE^2M^{-2\rho}\Lambda_k$
in the wave error. The scale $M\partial_\xi$ is permitted since
$M\le2\lambda/(1+M|I|)$. Neither a null sheet of the corrected
phase nor a bound on $\lambda/M$ is needed.

I checked the projection in [L4-04 (8)–(10)](L4-04-result.md)
against [L6-04 (10)–(15)](L6-04-result.md). Use the smooth
radial plateau one on $[a_0,b_1]$, $0<a_0<1/4$, $b_1>4$,
both phases $\epsilon|\xi|\widetilde u(t,x,\epsilon\xi/|\xi|)$
and all directions with $d\xi=\varrho^2d\varrho\,d\omega$.
Write $\Pi_l$ for the sharp projection of $l$ data rows and
$\mathcal A=(\lambda\psi,\mathrm i\partial_t\psi)$,
$\mathcal B=(\mathcal A,\partial_x\psi)$ as maps of the two
inputs. At **every** $s_0\in I$ the limiting multiplier of
$\mathcal B\mathcal A^*$ has first rows
$2\operatorname{diag}(1,|\xi|^2/\lambda^2)$ on the band, last
rows $(2\mathrm i\xi/\lambda,0)$. Sign-odd entries cancel.
The error $\eta_*=C_{\rm band}(E+D+D^2)$ is uniform.
For $S=\Pi_2\mathcal A\mathcal A^*\Pi_2$ and $d=\Pi_2d$,
$\eta_*\le a_0^2$ gives $S\ge a_0^2$ on the band and
$$
 f=\mathcal A^*\Pi_2 S^{-1}d,\qquad
 \Pi_2\mathcal A f=d,\qquad
 \|(1-\Pi_5)\mathcal B f\|_2\le\eta_*a_0^{-2}\|d\|_2 .           \tag{R2}
$$
The last inequality uses vanishing of the flat multiplier in the
complement. It includes low output. The temporal trace includes
$\mathrm i$ and the spatial trace follows from differentiating
the first projected row. L4-04 (11) rules out a uniform inverse
for a sharp input at the same band edges. For this same $f$ the full scalar
forcing costs $C_{\rm band}(D+D^2+\mathcal J_k+V)\|f\|_2$
in $L^1_I L^2_x$. [L5-04 (5)–(9)](L5-04-result.md) use
same-sign kernels before summing the two outputs. Use full
aperture and ordinary time. The packet radius
$\max(\lambda^{-1},\sqrt{|I|/\lambda})\lesssim M^{-1}$ and
the angular error $\mathcal J_k([s,t])/(M|t-s|)$ near the cone
fit (R1) down to width $\lambda^{-1}$.

In L6 the averaged form on a source piece $P'$ omits frequencies
at cost $C(a_0^2+b_1^{-2}+(|p|+E)E)E_G(P')$. If
$a_0\lambda |P'|\ge1$, on each half choose $s_0$ by the
integral of its spatial curls. Longitudinal extraction loses
at most $4\mathcal F_{G_*}/(a_0\lambda |P'|)$, so the source
coefficient is independent of the band. The factor $a_0^{-1}$
on the data norm of $(\lambda w_0,\mathrm i w_1)$ affects only
the scalar comparison constants. Short pieces use Bernstein.
The comparison residual is an unrestricted one-form, with its
full curl, so the projected observation supremum applies to it.
In L6-04 (15) fix the number of equal source cuts first, then the
two band edges and plateau, then the smallness of $\varepsilon,c_0$.
Take the finite intersection for reciprocal times
$$
 \{1/2,1/3\}\ \cup\ \{7,8,9,11,12,13\}/28 .
$$
For $p_t>3$ the ordinary graph norm follows by interpolation
with (18) from $p_t=3$. For actual columns use (16) on the
average and (17) on the error, then spatial inversion on annuli.
Thus the row $\lambda P_jq$ has input size $D_j(I)$.
All source cuts share the anchor and phase of $I$. Across
different pieces in (R1) only observations of the exact field
are summed.

### Strict estimate on nested intervals

Here is a direct count requiring no joint estimate of excess
counts. Put $X=\mathcal I(K)$. From (2) of [L7-04](L7-04-result.md)
or Cauchy–Schwarz, $\mathcal J_k(K)\lesssim X$. Take $M$
dyadic within a factor two of
$\max(1,\min(\lambda,(\lambda^2 X/h)^{1/3}))$ with $M\le\lambda$.
At the lower cutoff both costs are $O(h/\lambda)$, at the
upper cutoff $O(X)$. Otherwise both are at most
$C(\lambda h)^{1/3}X^{2/3}$. The continuous additive cost (R1)
gives $N_j\lesssim1+(\lambda h)^{1/3}X^{2/3}$ pieces.
This works at $X=0$ and for arbitrarily separated bursts.

For $c_j=\lambda^\gamma D_j(K)$, sum (19) of L6-04, using
$D_j(I)\le D_j(K)$ and retaining the logarithm even for $h<r_j$.
Then
$$
 \begin{aligned}
 \lambda\|P_jq\|_{L^2_KL^\infty_x}^2
 &\lesssim \lambda^{-\vartheta}\log(1+\lambda h)
       (1+(\lambda h)^{1/3}X^{2/3})c_j^2\\
 &\lesssim (h^\vartheta+C_\Delta h^{1/3}X^{2/3})c_j^2 .
 \end{aligned}                                                     \tag{R3}
$$
Use $\log(1+y)\lesssim y^\vartheta$ and
$\sup_j(1+j)2^{-2\Delta j}\lesssim1+\Delta^{-1}$ separately.
The ball costs $C h b_0(K)^2$. Since
$\|c\|_2\lesssim H_\gamma(K)\le H_\gamma(J)\lesssim e$,
this proves (L12.2). Young gives $X\lesssim h^\vartheta e^2+
C_\Delta h e^6$. First take the coefficient and observation
thresholds above, also those for L8 and M0-09. Take the initial
threshold so $E\le C e<\varepsilon/2$ and the last bound for
$K=J$ is below $1/2$. The two bootstrap quantities are continuous
for the fixed smooth solution. This strictly improves both,
and (R3) on every $K$ gives the required interval power.
The first failed step at $\Delta=0$ in this argument is the
bounded logarithmic weight in (R3). A single unit entry at
$j\to\infty$ defeats that scalar majorant alone.

### Higher energy and restart

The order-dependent inequality $C_m E<1/2$ would be insufficient.
I checked the uniform alternative in [L8-04 (6)–(9)](L8-04-result.md).
For $m\ge2$, $V_i=\mathbf D^{i-1}\Theta$, normalize the spatial
$\dot H^m$ norm of $q$ to one by dilation unless it vanishes.
Both $\dot H^{3/2}$ and the bound on
$\int |\partial_x q(y)||x-y|^{-2}dy$ are scale invariant.
Before dilation the latter follows from $L^{10/3}$ near $x$
and $L^2$ outside. In particular at least half the rays from
each point have bounded integral of the spatial connection.
With $p_i=2m/i$ and $\beta_i=(2m-1/2)/i$ for $i<m$, one has
$3/2<i+3/2-3/\beta_i<m$, so $\|V_i\|_{\beta_i}\lesssim_m1$
by summing the lower slice derivatives. Average the connection
equation on the good rays to get, for any length $R_0>0$,
$$
 \|V_i\|_{p_i}\lesssim_m R_0^{-3(1/\beta_i-1/p_i)}
       +R_0^{1-3/(2m)}\|V_{i+1}\|_{p_{i+1}} .
$$
If $\|V_m\|_2\to0$, take the upper limit first and $R_0\to\infty$
second at each descending step. Products of the $V_i$ of
total order $m$ then vanish in $L^2$. This contradicts the
normalized spatial rows from $\partial_x q=a_q^{-1}\Theta_{x\cdot}$.

With the outer derivative free and all other slots contracted
against frame columns, L8-04 (3)–(5) include curvature acting
on every derivative slot. The mixed cubic at $m=4$ is retained.
For the three highest homogeneous indices $k\ge l\ge i$ in
a product of total order $m+1$, assign powers $m-1,1,1$.
This dominates the original product of frequency powers even
below one. Put the highest input in $L^2$ and set
$x_l=2^{l/2}\|\dot P_lq\|_\infty$. The remaining two sums cost
$\sum_k(\sum_{l\le k}2^{-(k-l)/2}x_l)^2\lesssim B^2$ including
negative indices by the low blocks. Further inputs cost
$\sum_l\|\dot P_l q\|_\infty\lesssim E$ each. Thus (17)–(18)
give $e^{C_m\mathcal I(J)}$, without absorbing a term depending
on $m$. Order one uses the Codazzi columns and order zero
the positive integral in L1-04 (3). The mixed spacetime
refinement (10)–(11) uses the same finite reciprocal times
as above and can be omitted in the continuation argument.

Order three and the coefficient margin give restart time
$c_*/(1+C_3\|v\|_{H^3})$ near a proposed end by L9-04 (1).
It is positive for the fixed trace. Smooth uniqueness crosses
the end through an overlap. Uniformity of that restart time
on the lower ball would be unjustified. For instance use
$F_0=0$, $F_1=\eta\lambda^{-\rho}g(\lambda x)$ for nonzero
real annular Schwartz $g$. Then $e\simeq\eta$,
$\|v\|_{H^3}\simeq\eta\lambda^{3-r}$,
$B(0)^2\simeq\eta^2\lambda^{1-2\rho}$ and
$\|\partial_x q(0)\|_\infty\simeq\eta\lambda^{1-\rho}$.
Small fixed $\eta$ works at every permitted tilt. The first
local construction realizes these traces. Taking successively
shorter intervals at zero rules out a uniform replacement
of $\int\|\partial_x q\|_\infty dt$ by $C\mathcal I$.

### Jacobi data and finite increments

For two smooth traces at the same plane join the data by the
straight segment, and take a parameter step $\delta$. On the
first of the two exact graphs write $z=dV$ for the slope
increment. The smooth symmetrized difference energy through
order two in [L9-02 (4)](L9-02-comparison.md) uses, for example,
uniform $H^5$ bounds along this one segment. Hence
$\|z\|_{C H^2}+\|\partial_t z\|_{C L^2}\le C_{\rm pair}\delta$.
A single vertical constant puts $V(0)$ in $L^6$ by inversion
of its curl-free gradient in $\dot H^1$ and Sobolev. Integrating
$z_{\rm t}$ in $H^1$ preserves this choice.

With $\mathcal P(q)=C_p a_q m^{-1}P$ we have
$d\mathcal P_q=a_qH_q$, $\varrho_q a_q=Q_p^{-1/2}$.
The normal translation equation gives
$(\square_{\mathbf g}+\Theta:\Theta)a_q=0$ with signed
contraction. For $Z=a_qV$, direct expansion gives
$$
 \begin{aligned}
 (\square_{\mathbf g}+\Theta:\Theta)Z
 &= a_q\square_{\mathbf g}V+2H_q(da_q,dV)\\
 &=\partial_\alpha(a_qH_q^{\alpha\beta}z_\beta)
 =-\partial_\alpha
     (\mathcal P(q+z)-\mathcal P(q)-a_qH_q z)^\alpha .
 \end{aligned}                                                     \tag{R4}
$$
The second equality uses $d\log\varrho_q=-d\log a_q$.
The last expression is $O_{\rm pair}(\delta^2)$ in $L^1L^2$
including the time derivative. The $L^3$ bound for
$d(a_q^{\pm1})$ and Sobolev in both directions give
$\|dZ(t)\|_2\simeq\|z(t)\|_2$. In particular $Z\in L^6$
on every slice and has finite energy. On a fixed smooth graph
$\|\Theta:\Theta\|_3$ is bounded, giving finite $\|\square_{\mathbf g}Z\|_{L^1L^2}$
before [M0-09 (1)–(4)](M0-09-result.md) is applied.

For that estimate the third input is $dZ$ with zero curl
and divergence $\square_{\mathbf g}Z$. Use (R1) and
$N_j\lesssim1+(\lambda h)^{1/3}$ also for this unrestricted
form. Inversion gains $\lambda^{-1}$ on annuli. On the ball
the third spatial exponent is at least $28/3>6$.
Starting at $(8,8,12)/28$ move $1/28$ from the highest
frequency to the lowest. The sum of time reciprocals is one,
the spatial sum is $1/2$ and the transfer costs
$2^{-(\max-\min)/12}$ since the power per unit of reciprocal
time is $7/3$. Each first input gains $h^\Delta$ from
$\lambda^{-\Delta}\min(1,(\lambda h)^{2/(3p_t)})$.
Summing the third index gives the summable kernel
$C(1+|j-l|)2^{-|j-l|/12}$. This makes the coefficient of
$\sup\|dZ\|_2+\|\square_{\mathbf g}Z\|_{L^1L^2}$ at most
$C h^\vartheta H_\gamma(K)^2$ in the potential source.
Absorb using L2 and the current on each half.
Summing the resulting comparisons along a mesh of size $1/n_*$ gives
$$
 \sup_J\|q^1-q^0\|_2\le C\|v^1-v^0\|_2+C_{\rm pair}/n_* .
$$
Send $n_*\to\infty$ for each pair before taking rough limits.
This proves the last line of (L12.1).

### Smooth comparison on arbitrary balls

[L9-02 (3), (8)](L9-02-comparison.md) use distinct planes.
The stress current for the height difference with multiplier
$T$ on the first graph is future causal or zero, hence
$|\mathfrak j^{\rm sp}|\le \mathfrak j^0$ since
$m\le\mathbf g$ as quadratic forms. The moving boundary
contributes $-\sqrt Q(\mathfrak j^0\pm\omega\cdot\mathfrak j^{\rm sp})$
in either time direction. The difference of inverses uses
the two individual margins. The cone-dependent energy constant
suffices for agreement. Uniform comparison uses small
perturbations on the two planes. If their separation exceeds
a fixed small number, use pointwise comparability to plane
separation. For nearer planes the physical interpolating
segment remains in $Q_p\ge q_1/2$ by boundedness of $dQ$.

For $d\le1$ extend the base height difference modulo its
average by reflection and the velocity by a collar, as in (8).
Fix the extension first. At each interpolation point add
$1/n_*$ of this extension on its own plane. For large enough
$n_*$ these are small smooth perturbations and agreement
identifies the next slope on the contracted ball. Summing
the uniform fixed-plane comparison charges only the $L^2$
cost of the extension. Now shrink the collar. For $1<d\le2$
use two such steps.

Reversing these limits can fail even for affine graphs.
Take $p^0=0$, $p^1=\delta\,d\tau$, $0<\delta\ll1$, in a
family admitting both. These are exact with zero perturbation,
$Q^1=1-\delta^2$. Any smooth velocity extension equal to
$\delta$ on $B_L$ and zero beyond $L+\epsilon$ satisfies
$$
 \|\partial_z w_*\|_2^2\ge 4\pi L^2\delta^2/\epsilon             \tag{R5}
$$
by Cauchy–Schwarz along each radial segment. No fixed mesh
controls the added $H^r$ slope as $\epsilon\downarrow0$.
This tests a proposed order of limits, leaving (3) intact.

### Completion and comparison with a moving launch

For any $a'\ge r$ choose an integer $m>a'$. Comparing with the
exact solution from $\mathsf S_j v$ by (L12.1), using order
$m$ only on the latter, gives [L9-04 (5)](L9-04-result.md).
The convolution tails have exponents $a',m-a'$ and the ball
uses order zero. Thus convergence of data in $H^{a'}$ gives
uniformly small high outputs in $X_{a'}$. Use $C L^2$ comparison
for the finitely many remaining blocks. Uniform slope convergence
passes $Q$, flux and curl. Integrating the velocity recovers
the height.

The commutator in [L10-01 (F6)–(F7)](L10-01-flow.md) uses
$\min(1,2^{k-j})2^{-(2\gamma-1/2)k}\le2^{-(2\gamma-1/2)j}$
times a summable two-sided kernel. Weighting the derivative by
$2^{\gamma j}$ leaves $2^{-\rho j}$ even at $\gamma=3/4$.
Consequently $c_j(K)$ has uniformly vanishing square tails
over convergent data and all $K$ by majorization from the
containing half. Restrict (R3) to $j\ge L$ before summing.
Since $X\lesssim h^\vartheta e^2$ and
$1/3+2\vartheta/3\ge\vartheta$, the cost is
$o_L(1)h^\vartheta$. Low blocks of differences cost
$C_Lh\|q^1-q^0\|_{C L^2}^2$. Split crossing intervals at zero.
This proves strong mass convergence, including its interval
power, first for smooth sequences and then by completion.

For any distributional competitor use [L10-02](L10-02-local.md)
up to included faces, with $Q\ge q_*>0$ and bounded
$L^\infty_\tau H^r_z$ slope after interior cutoffs on compact
subcylinders. With $\pi=P_{\rm t}/\sqrt Q$, $w=P_{\rm sp}$
the time derivatives of $(\pi,w)$ equal
$(\operatorname{div}(w/\sqrt Q),\partial_z P_{\rm t})$.
They are locally bounded in $L^2$. Invert
$P_{\rm t}=\pi\sqrt{1+|w|^2}/\sqrt{1+\pi^2}$, pass the
slice bounds by lower semicontinuity and interpolate to
$C H^{r'}_{\rm loc}$ for $3/2<r'<r$. The right sides are now
continuous in local $L^2$ and the inverse difference quotient
gives $C^1 L^2_{\rm loc}$ for the slope. The comparison uses
these traces and no mass assumption.

Rescale a small physical cylinder to unit radius. At every
elapsed time $v_0\in[0,b]$, $0<b<1$, center the compatible
extension at the current center slope. Mollify with compact
spatial radius $\eta<1/2$. On $B_1$ this gives exactly the
convolution of the full slope. The local derivative never
differentiates the exterior choice of plane. The residual in
either direction is $O(\eta^\rho)$ in $C L^2(B_1)$ by the
Hölder difference inside the convolution in L10-02 (6).
At $v_0+d$ compare to the smooth solution launched at $v_0$
using base radius $1-v_0-d$ and duration $b-v_0-d$. The
target radius is $1-b$. Both signed small steps are permitted,
giving continuity of the restricted target map. The upper right
derivative of distance to its starting value costs the residual
times one uniform constant. Subtract its integral and an
arbitrarily small positive linear function. A positive final
increase would force an earlier minimum. This gives (7)–(8)
there. Compare the two initial smooth launches, then send
$\eta\downarrow0$. Apply locally on a compact subcone by
finite time steps and all admissible centers, then exhaust
the open cone. Only agreement is propagated by this covering.

### Physical radius, synthesis and arbitrary observations

The initial perturbation velocity in the chart equals
$n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0)\circ D_p^{-1}$.
We have $0<c\le n_p\le1$, $dx=(\det D_p)dz$ on slices and
$dt=n_p\,d\tau$. The shear translates each spatial slice.
Uniform bounds on $D_p^{\pm1}$ give finite block overlap,
including the ball. To compare perturbations on changing
planes use [L10-01 (F14)](L10-01-flow.md) first on smooth
graphs. The physical solved coefficient has denominator
$1+|P_{\rm sp}|^2$ and is Lipschitz on bounded sets. The
path on the second plane therefore has defect at most
$C|p^1-p^0|\|\partial_z V^0\|_2$, for perturbation $V^0$.
Apply the target comparison once, then order one. This controls
the low blocks on changing planes and the same tail bounds
as above suffice for joint continuity.

For physical data $G=(\phi_1,\partial_z\phi_0)$ as in L11-04,
fix a compact plane family covering $M+1,3q_0/4$ and the
enlarged margins for smooth comparison. Reserve the fixed
cutoff and chart costs and enough room for propagation and a
smooth restart. Next fix the small separation used in the
auxiliary comparison below. Last choose a dyadic $R_*$
so $C R_*^\rho(M+1)$ fits all perturbation thresholds and
is small relative to that separation. These are finitely many
lower-order costs. [L11-01 (2)–(5)](L11-01-patching.md) at
every dyadic $R\le R_*$ give
$$
 \sup_i\|E_i\|_{H^r}\lesssim R^\rho(M+1),\qquad
 \sum_i(|p_i|^2+\|E_i\|_{H^{a'}}^2)
 \lesssim_{a'}R^{2a'-3}D_{a'}^2,\qquad a'\in\{r,a\}.              \tag{R6}
$$
Here $p_i=G(Ri)$ and $D_{a'}=\|G\|_{\dot H^{a'}}+R^{-a'}\|G\|_2$.
The derivative on the height cutoff uses the centered gradient.
The initial agreement radius $4R$ leaves $3R$ throughout
$[-R/2,R/2]$. Gluing uses the proved local uniqueness and gives
$Q\ge9q_0/16$ even for the enlarged data bounds with point samples.

The synthesis factor in L11-04 (6), after summing the two
geometric tails at weight $b'$, is $R^{1/p_t+3/p_x-b'}$ in
$L^{p_t}_\tau L^{p_x}_z$. Use $(p_t,p_x,b')=(\infty,2,a)$ for slopes
and $(\infty,2,\gamma)$ with an extra $R^{-1}$ for their
derivatives. The partition derivatives cancel by agreement.
For $(2,\infty,1/2)$ the factor is one. Multiplying
$(|K|/R)^\vartheta$ by $R^{2r-3}$ gives $|K|^\vartheta$
in the mass including the plane terms. For continuity first
discard uniformly small cell tails using (R6) for input
differences and the synthesis bound on any subset, then use
joint continuity in the finite list. The height ball uses
the initial ball and the time integral. Higher orders require
only increasing $m$ in the output estimate after smallness is set.

For (3) of [L11-04](L11-04-result.md) the comparison duration
in unit coordinates is at most one. Let $B$ denote the rescaled
base ball, $B^-$ its contraction and $\Omega=B\cap B_3$
in each relevant cell. For nearby planes add the unit height
difference $U$ modulo its mean on $\Omega$, and its velocity,
cut off inside $B_3$ and unchanged modulo the constant on
$B_{5/2}$. The added global slope size is bounded by a fixed
multiple of the separation and the perturbation sizes since
$\sup_{B_3}|U-\fint_\Omega U|\le6\sup_{B_3}|\partial_y U|$.
The slope cost on $B$ uses only the actual difference on
$\Omega$ by [L11-02 (4), (10)](L11-02-comparison.md).
Integrating the segment between two points of $\Omega$ in
the endpoint whose coefficient is at least $1/2$ cancels
the averaging volume even as $|\Omega|\to0$. Apply L10-01
(F13) after an admissible restart, then agreement on
$B^-\cap B_1$. For separated planes use pointwise comparison.
The $B_1$ cover and bounded $B_3$ overlap give (3) by square
summation, then integration on the fixed final ball.
This uniform quantitative statement concerns the constructed
flows. For arbitrary competitors only local quantitative
comparison and propagation of equality were needed.
A late restart from bounded lower slope and positive margin
crosses a purported finite maximal end regardless of the
height ball size.

## Review of the three L12 derivations

**[L12-01](L12-01-observation.md).** I recover (O1)–(O14).
The $1/16$ time radius for the flat residual uses
[the original profile](L2.md), while the perturbed support
fits the larger $1/8$ radius. In (O9) the stronger inverse
bound follows from $S_s\ge D_0^2$ and inversion of
$D_0^{-2} S_s$ by a convergent series about $2I$.
With $d=(\lambda w_0,\mathrm i w_1)$ the first row costs
$Ca_0^{-1}E_G$ and is unchanged under $D_0^{-i}$. Only
the time row picks up $a_0^{-i}$. Thus (O11) puts no
band-dependent constant on the source in (O12). The
independent order-three restart needs smallness for just
this one fixed order. The concentration test is valid by
solving the unit-scale data before dilation. The unit band
changes over $[0,c]$ by at most $C c d\lambda^{-\rho}$ from
the solved row and Bernstein. Its lower bound after dilation
is $\gtrsim h^\vartheta e^2$ for the mass on $h=c/\lambda$.
As a separate test, $\phi=f(z^1-\tau)$ has $Q=1$,
$\Theta=f''(dz^1-d\tau)^{\otimes 2}$ and $\mathbf R=0$
by Gauss. For the common direction the coarse and corrected
optical functions are functions of that same argument. With
small smooth compactly supported $f$ in one variable, one
can multiply both traces by a compact spatial cutoff equal
to one on $B_2$. Smooth cone agreement gives
the same exact graph on $B_{2-|\tau|}$ locally in time.
No such identification of spatial Fourier cutoffs on the
smaller ball follows.

**[L12-02](L12-02-energy.md).** The quantitative optimization
in (9) is consistent with the descending limit above. In its
notation $u_i/(u_i+v)>0$ for every $1\le i<m$. The product of
these exponents may deteriorate with $m$ and only the norm
conversion constant changes. Equation (10) counts all low
outputs of opposed frequencies. At $p_x<6$ the interpolation
in (3) has weight $3/p_t$, avoiding the invalid low-frequency
gain from using L6-04 (17) there. The same list of exponents
works for (12)–(14) and the optional mixed estimate.
For the $C_iw$ term the two frequency powers interpolated at
weight $\alpha$ give $2\alpha-1$, sufficient when $\lambda h\ge1$.
Equations (15)–(17) meet the hypotheses in (R4), with the
$L^6$ choice made for each increment. For (18) both tail
exponents $a,m-a$ are positive and only the comparison solution
needs order $m$. The cone and extension checks above apply.

At the center of the tilted test after (18), write
$D=1-2\ell_0 A-(1-|\ell_{\rm sp}|^2)A^2$. Block inversion gives
$H^{ij}=\delta_{ij}-A^2\ell_i\ell_j/D$ and $H^{0i}=A\ell_i/D$.
The time row is then
$$
 \partial_t^2F=2 A^2\ell_{\rm sp}\cdot v_*+
            3 D A b_*-|\ell_{\rm sp}|^2 A^3 b_* .
$$
Subtracting from $3 A b_*$ and multiplying by $a_0$ gives
the displayed Taylor source of L12-02. Both leading orders
therefore occur. Under dilation by $\lambda$ its spacetime
$L^1 L^2$ cost on the small box is at least
$c_p A^d\lambda^{-3/2}$ while the squared $L^2$ trace distance
is comparable to $A^2\lambda^{-3}$. Thus a uniform quadratic
remainder in that distance fails even for $d=3$ and
$A=\epsilon\lambda^{-\rho}$. The mesh limit at fixed smooth
data removes this obstruction.

**[L12-03](L12-03-completion.md).** The stronger estimates
(1)–(5) and (9) pass the following tests. For the weights
$2^{-|l-j|/8}$ in L2-04 (9)–(10) the two margins are at least
$1/8$. Keeping the centered term and then convolving with
the $D_j$ kernel leaves a positive decay exponent $1/16$
independent of $K$. In (R3) put $y=\lambda h$ and write the
excess coefficient as
$$
 h^\vartheta y^{-2\Delta}\log(1+y)\, X^{2/3}.
$$
For $0<y\le1$ the factor before $X^{2/3}$ is at most
$h^\vartheta$. Above one it is at most
$h^\vartheta(\log 2+1/(2\exp(1)\Delta))$. Consequently
$$
 X\le C h^\vartheta e^2+
      C\Delta^{-3}h^{3\vartheta}e^6,\qquad
 \Delta^{-1}X^{2/3}\lesssim c^{4/3}
              \quad\text{when }e\le c\Delta^{3/4},\quad c\le1.  \tag{R7}
$$
The exponent $3/4$ is sufficient. No optimality follows.
The right side of the per-block estimate for
$h^{-\vartheta}\lambda\|P_jq\|_{L^2_K L^\infty}^2$ is now
bounded by $C(k_{1/16}*d)_j^2$ on the initial data, uniformly
in $K$. This proves (4) without exchanging a supremum and
a sum. The fixed losses of cutoff and restart fit a smaller
$c$. Equation (5) has positive decay as soon as $m>b$.

For (9) the mean planes obey $Q(p_i)\ge2q_0/3$ by small
$R^\rho(M+1)$ and hence give $Q\ge q_0/2$. For the mass row
of (8) set $R=2^{-k}$ and
$$
 A_n=\left(\sum_i\left[
 2^{n/2}\sup_{U}|U|^{-\vartheta/2}
      \|P_n V_i\|_{L^2_U L^\infty}\right]^2\right)^{1/2}
      +\mathbf1_{\{n=0\}}\|(p_i)\|_2 .
$$
For physical interval $K$, use $U=K/R$ in every cell,
bounded overlap before projection, and the spatial derivative
bound on the products. The contribution of unit block $n$ at
physical output $j$ in the normalized mass row is at most
$$
 C_m R^{-\vartheta/2}\,
 2^{(j-k-n)/2}\min(1,2^{-m(j-k-n)}) A_n .                         \tag{R8}
$$
The factor $|K|^{-\vartheta/2}$ has been charged and
$|U|^{(1-\vartheta)/2}\le1$ for the affine term. Thus even
a different $K$ at each output is allowed. The scale
$R^{-\vartheta/2}=R^{3/2-r}$ agrees with the derivative row.
Convolution with (7)–(8) of L12-03 leaves exponential decay
on each side since one can take $c'$ strictly below all the
input rates. The unit ball yields
$2^{-c'|j-k|}R^{-r}\|G\|_2$, and each positive unit input
$l$ yields the physical input $l+k$ by exact dyadic dilation.
This proves the asserted stronger order of norms. It also
justifies recovering continuity by finite physical frequencies
from global comparison, with uniform high tails on convergent
data. This route avoids a separate continuity assertion in
the plane parameter.

The checks of the moving launch, mean subtraction and two
auxiliary launches agree with the physical comparison above.
These arguments leave no unsupported strict implication in
the tested composition. In a manuscript retain the smooth
plateau and the five-row comparison, the localized error in
L6-04 (17), the solved time row in (R4), the collar limit
in (R5), and the order of the interval supremum in (R8).
The unrestricted endpoint and sharp dependence of the data
radius on the gap remain outside this verdict.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L12](L12.md) | (L12.1)–(L12.2) and scope | 2B72244F02A4 |
| [notation](../notes/notation.md) | Chart, KRS frame and spatial blocks | F19C3033D2F3 |
| [L0-04-result](L0-04-result.md) | (1)–(8), both densities | D3AA92EC7352 |
| [L0-01-geometry](L0-01-geometry.md) | (G3)–(G10), (G13)–(G14) | C4F7A45D3F07 |
| [L0-02-energy](L0-02-energy.md) | (E1), (E3)–(E9), (E15)–(E17) | 69B891CCC577 |
| [L1-04-result](L1-04-result.md) | (1)–(4), (10)–(11) | C6F2E0B6C6CA |
| [L1-02-reconstruction](L1-02-reconstruction.md) | (B1)–(B13), flat test and ball | 3A8E1E07937E |
| [L2-04-result](L2-04-result.md) | (1)–(10), zero mass and midpoint | D13B131FD99B |
| [L3-04-result](L3-04-result.md) | (1)–(2), (4)–(10), branch $i=0$ | 47582C77F0D3 |
| [L4-04-result](L4-04-result.md) | (1)–(2), (7)–(11), smooth plateau | 490EEDC2A1A4 |
| [L5-04-result](L5-04-result.md) | (1)–(9), full aperture | 4EC3D07D5F48 |
| [L6-04-result](L6-04-result.md) | (1)–(19), both halves and source cuts | 314073B00788 |
| [L7-04-result](L7-04-result.md) | (1)–(8), $\sigma=1/2$ | 8BC8E2A85622 |
| [M0-09-result](M0-09-result.md) | (1)–(4), $L^6$ representative and conversion | 7400816B4E6F |
| [L8-04-result](L8-04-result.md) | (1)–(11), (15)–(18), slice argument | 0100205AC34C |
| [L9-01-construction](L9-01-construction.md) | (C1)–(C10), exact limit | 97745D9A1C3D |
| [L9-02-comparison](L9-02-comparison.md) | (1)–(8), physical side flux and extension | 1EE5B2996E5D |
| [L9-04-result](L9-04-result.md) | (1)–(5), smooth continuation and tails | D3BEFDE71535 |
| [L10-01-flow](L10-01-flow.md) | (F1)–(F14), time flux and variation in plane | 03AA9362976A |
| [L10-02-local](L10-02-local.md) | (1)–(8), shrinking cones and coverage | A57325F849BB |
| [L10-04-result](L10-04-result.md) | (1)–(5), local class | C771BAF60631 |
| [L11-01-patching](L11-01-patching.md) | (2)–(5), point samples | D675474C02A5 |
| [L11-02-comparison](L11-02-comparison.md) | (4), (6)–(10), prescribed observation ball | 8E6D82704A7C |
| [L11-04-result](L11-04-result.md) | (1)–(3), (5)–(7), continuation | 320CD7CBBEC9 |
| [L2](L2.md) | B, fixed profiles on the two halves | 585378C78709 |
| [L12-01-observation](L12-01-observation.md) | (O1)–(O14), order three and concentration | 12227FCFAC23 |
| [L12-02-energy](L12-02-energy.md) | (1)–(18), moving cones and stress tests | 3D6387B9771C |
| [L12-03-completion](L12-03-completion.md) | (1)–(9), moving launch and physical comparison | ABCCDD73C261 |
