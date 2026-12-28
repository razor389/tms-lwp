# L7-01 · Interval count, time norms and the slope bootstrap

24 December 2026 · Independent derivation of [L7.A–B](L7.md)
· [Conventions](../notes/notation.md)

**Conclusion.** On a given smooth exact graph, (L7.1)–(L7.2)
hold. The implication (L7.3) and both strict improvements hold
for $\gamma>\sigma+\alpha/2$. In particular $\sigma=1/2$ works
for every $2/3<\gamma\le3/4$. At equality a trace weight
$(A+l)^{1/2}$ on the slope blocks suffices. The unweighted
estimate there remains open. The ordinary $L^3_t L^6_x$ bound
has a separate threshold. At that threshold spatial square
summation suffices for the full field.

## Graph, equations and the commutator used

Use $y=C_p X$, renamed $(t,x)$, preserving the original graph
slices. Take $|p|\le A_1$, $Q_p\ge q_1>0$,
$Q(p+C_p^Tq)\ge Q_p/2$, $q=dF\in C(J,H^\infty)$,
$J$ closed with $0<|J|\le1$, either face $t_0$,
$2/3\le\gamma\le3/4$, $E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le\varepsilon$.
Use positive component norms in $dt,dx$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$
for the graph divergence, retaining the shift in $T=-nH_q\,dt$.
The equation is $dq=0$, $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$.
Here $H_q=\mathbf g_q^{-1}$ and $\Theta=a_q\partial q$.
All estimates below allow the same constants on smooth exact
approximants under these hypotheses. Constants can depend on
$A_1,q_1$, $C_0\ge2$, the fixed cutoffs and profiles, fixed time
and spatial exponents, $\sigma$, and the positive gaps specified
below. They are independent of interval lengths, frequency and
weight truncations, higher norms, the plane in this family and
the time direction.

Quantize in space by $D_x=-\mathrm i\partial_x$,
$\mathsf S_l=\chi(D_x/\mu_l)$, $\mu_l=2^l$,
$P_l=\mathsf S_l-\mathsf S_{l-1}$, $\mathsf S_{-1}=0$.
Write $q_l=P_lq$ including the ball, $s_l=\mathsf S_lq$.
Use the exact products before projection,
$$
 \partial_t s_l=\mathsf S_l(A^i(q)\partial_iq),\qquad
 \partial_t^2s_l=\mathsf S_l\big[
 \partial_i(A^i A^h\partial_hq)
 +dA^i[\partial_tq]\partial_iq-dA^i[\partial_i q]\partial_tq\big],
$$
with the matrices of [L0-04 (2)–(3)](L0-04-result.md) from
$\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$,
$H_q^{00}\partial_t q_{\rm t}
=-2H_q^{0i}\partial_i q_{\rm t}-H_q^{ih}\partial_i q_h^{\rm sp}$.
Subscripts $\rm t,sp$ denote components. Derivatives at a face
are one-sided. No extra bound $\|\partial_t^2s_l\|_\infty
\lesssim\mu_l\Lambda_l$ is used.

For the multiplier, $\mathbf\Gamma^\alpha_{\mu\nu}
=U_q^\alpha\partial_\mu q_\nu$ and
$\partial_\mu\log\varrho_q=U_q^\nu\partial_\mu q_\nu$ give
$$
 \varrho_q^{-1}(\mathbf D_\mu(\varrho_q Z))^\alpha
 =\partial_\mu Z^\alpha+
 (U_q^\alpha Z^\nu+Z^\alpha U_q^\nu)\partial_\mu q_\nu .
$$
The stress paired with $\mathbf D e_0$ only sees
$\,{}^{(e_0)}\pi/2$ by symmetry. With $G^{(b)}=\Theta(\cdot,e_b)$,
Codazzi gives
$(dG^{(b)})_{\mu\nu}=\Theta_{\nu\delta}\mathbf D_\mu e_b^\delta
-\Theta_{\mu\delta}\mathbf D_\nu e_b^\delta$.
This uses all the columns and unsymmetrized entries in
[L0-04 (1),(6)](L0-04-result.md). Their bound is
$C\sum_l\|q_l\|_\infty\Lambda_l\lesssim B^2$ by the kernel
$2^{-|l-k|/2}$ on $\sqrt{\mu_k}\|q_k\|_\infty$.

For a closed $K\subseteq J$ set
$$
 \begin{aligned}
 b_l(K)&=\mu_l\sup_K\|q_l\|_2+
       \sum_{\nu=0}^3\sup_K\|\partial_\nu q_l\|_2,\qquad
 H_\gamma(K)=\|(\mu_l^\gamma b_l(K))_l\|_{\ell^2},\\
 D_j(K)&=\sum_{l\ge0}\min(1,\mu_l/\lambda)b_l(K),\qquad
 c_j(K)=\lambda^\gamma D_j(K),\qquad \lambda=\mu_j,\\
 w_{ab}&=\Theta(e_a,e_b),\qquad
 V_j=((G^{(b)})_{b=0}^3,w,\Theta,\partial_{t,x}q,\lambda q).
 \end{aligned}
$$
To see the frequency cost entering the count, take the mass-corrected
chord kernel $\mathcal K(P,R)$ on either half of $K$ in
[L2-04 (4)–(6)](L2-04-result.md), $r=\lambda^{-1}\le |K|$,
$j\ge1$. Its coefficients use the projection at the output $P$
and the input volume at $R=P+h$, $h=(\tau,z)$. The worst
commutator is
$$
 [e_c,\mathcal T]w(P)=
 \int\big[(e_c^P+e_c^R)\mathcal K+
     (\operatorname{div}_{\mathbf g}e_c)(R)\mathcal K\big]
     (w(R)-w(P))\,dV_{\mathbf g}(R).
$$
The sign is from the adjoint in graph volume. Interior support
removes boundary terms and $\mathcal T1=0$ allows subtraction.
The bracket costs
$C r^{-4}\mathbf1_{|h|<r/3}
(B(t)^2+B(t+\tau)^2+r^{-1}\mathcal I(K\cap[t-r,t+r]))$.
For fixed $h$ the three time integrals cost at most
$\mathcal I(K),\mathcal I(K),2\mathcal I(K)$, respectively.
The difference in $L^2_x$ costs $C D_j(K)$, using a segment with
the time derivative for $l\le j$ and both values for $l>j$.
This gives $C\mathcal I(K)D_j(K)$ in $L^1_tL^2_x$ after the
displacement integration. The source translation in [L0-04
(7)](L0-04-result.md) keeps its displacement fixed until after
the time integral as well. For any disjoint-interior pieces at
each $j$, their summed commutator costs, times $\lambda^\gamma$,
are bounded by $C\mathcal I(J)c_j(J)$. In fact
$$
 c_j(J)=\sum_l
 2^{-(1-\gamma)(j-l)_+-\gamma(l-j)_+}\,\mu_l^\gamma b_l(J),
 \qquad
 \|c(J)\|_{\ell^2}\lesssim H_\gamma(J).                       \tag{1}
$$
This is the $\theta=1$ kernel of [L0-04 (8)](L0-04-result.md).
Both tails are in $\ell^1$ uniformly, with all high inputs to
low output included. Use the separate block suprema before Young's
inequality. For the shorter pieces and the ball L6 has a direct
estimate. The main observations below have no factor $\mathcal I(K)$.

The scalar change of equation internal to L6 is
$\mathcal L(G_*-d\psi)=\mathcal L G_*-(\square_{\mathbf g}\psi,0)$
with $\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)$.
On the exact graph the scalar operator is
$H_q^{\mu\nu}\partial_{\mu\nu}$ in these coordinates.
Only the coarse optical function uses $d\mathsf S_k F$.
We use no Jacobi estimate or equation for a smoothed graph.

## The admissible intervals

Fix $1/2\le\sigma<1$. Put $d=|J|$,
$B_\sigma^2=\sum_l\mu_l^{2\sigma}\|q_l\|_\infty^2$,
$B=B_{1/2}$, $X(K)=\mathcal I_\sigma(K)=\int_K B_\sigma^2\,dt$,
$X=X(J)$. For $M=\mu_k$ the exact formula for
$\Lambda_k=\sum_l\min(M,\mu_l)\|q_l\|_\infty$ is
$$
 M^{\sigma-1}\Lambda_k
 =\sum_l
 2^{-(1-\sigma)(k-l)_+-\sigma(l-k)_+}\,\mu_l^\sigma\|q_l\|_\infty .
$$
This extends [L0-01 (G5)](L0-01-geometry.md) through the ball. By
Cauchy–Schwarz in $l$ then integration,
$$
 \mathcal J_k(K)=\int_K\Lambda_k^2/M\,dt
 \le C_\sigma M^{1-2\sigma}X(K),\qquad
 C_\sigma=\sum_{h\in\mathbb Z}2^{-2(1-\sigma)h_+-2\sigma(-h)_+}.
                                                                    \tag{2}
$$
The constant grows as $\sigma\uparrow1$.
Also $\mathcal I(K)\le X(K)$.

Let $\beta=1/(1+\sigma)$, $\alpha=2\beta-1=(1-\sigma)\beta
=1-2\sigma\beta>0$, $j\ge1$ and $k=\lfloor\beta j\rfloor$.
Then $\lambda^\beta/2<M\le\lambda^\beta\le\lambda$. For a closed
piece $I$ put
$$
 U=\frac{M^2|I|}{\lambda}\le\lambda^\alpha|I|,\qquad
 V=\frac{\lambda}{M}\mathcal J_k(I)
 \le 2^{2\sigma}C_\sigma\lambda^\alpha X(I),\qquad
 D^2=M|I|\mathcal J_k(I)=UV.                                    \tag{3}
$$
Choose $0<c\le1$ with
$c\max(1,2^{2\sigma}C_\sigma)\le\eta_0$ using the L6 thresholds
for the requested observations. If $|I|+X(I)\le c\lambda^{-\alpha}$,
then $U,V,D,\mathcal I(I)\le\eta_0$ and
$M(1+M|I|)=M+\lambda U\le2\lambda\le C_0\lambda$. This also
works for $k=0$.

Cut from either face at equal increments of the accumulated
$(1+B_\sigma^2)dt$, taking
$$
 N_j=\left\lceil c^{-1}\lambda^\alpha(d+X)\right\rceil
 \le 1+c^{-1}\lambda^\alpha(d+X) .                              \tag{4}
$$
The accumulated function is continuous and strictly increasing
in that traversal. This gives positive lengths and disjoint interiors.
On each such $I$ choose an interior $t_*$ with
$|I|\Lambda_k(t_*)^2\le 2M\mathcal J_k(I)$ by averaging, arbitrary
in the zero case. Keep this anchor for every restriction, the two
signs and the internal source cuts of [L6-04 (13)–(15)](L6-04-result.md).
The coarse $u$ has $u(t_*)=x\cdot\omega$,
$L'=H_{d\mathsf S_k F}du$, $bL'=T+N$ for that coarse metric.
Both signed comparison phases
$\epsilon|\xi|\widetilde u(t,x,\epsilon\xi/|\xi|)$, $\epsilon=\pm1$,
are included before the spatial output projection. Every new piece
meets (3) afresh. The observation is on the same $q$ throughout.

## Ordinary time and Lorentz time

Take $P_j$ as the **output** multiplier. Inputs in $D_j$ are
unrestricted. For $2<p_t<\infty$ write $a=p_t$, $z=p_x$ with
$1/a+1/z=1/2$. Put $F_j(t)=\|P_jV_j(t)\|_z$ and
$A_j=\lambda^{2/a}D_j(J)$.
For ordinary time on a measurable subset of one piece $I$,
of length $d_I'$,
[L6-04 (2),(18)–(19) and the refinement after (18)](L6-04-result.md)
give
$$
 \begin{aligned}
 \|P_jV_j\|_{L^2 L^\infty}
 &\lesssim\lambda\sqrt{\log(1+\lambda d_I')}\,D_j(I),\\
 \|F_j\|_{L^{a,2}}+\|F_j\|_{L^a}
 &\lesssim_a\lambda^{2/a}\min(1,(\lambda d_I')^{1/a})D_j(I),
 \qquad
 \sup_I F_j\lesssim_a\lambda^{3/a}D_j(I).
 \end{aligned}                                                  \tag{5}
$$
Indeed the observation mass in an $r$-window is at most
$\min(d_I',r)$, and the last bound follows by spatial Bernstein.
In the first line use
$m\log(1+d_I'/m)$ increasing in $m$ and
$\log(1+s)\simeq s$ for $0\le s\le1$. The projection of $\lambda q$
is divided by $\lambda$ to recover $q_j$. A zero length observation
costs zero in the integral norms.

For $h=\lambda d/N_j$, add squares over ordinary time,
use $D_j(I)\le D_j(J)$ and apply concavity of $\log(1+s)$.
This proves (L7.2), retaining the local version
$$
 \begin{aligned}
 \lambda^{2\sigma}\|q_j\|_{L^2_J L^\infty_x}^2
 &\lesssim \lambda^{2\sigma}
       \sum_I\log(1+\lambda|I|)D_j(I)^2\\
 &\le \lambda^{2\sigma-2\gamma}N_j\log(1+h)c_j(J)^2 .
 \end{aligned}                                                   \tag{6}
$$
For $h\le1$ the count in $N_j\log(1+h)$ cancels up to constants.
For the ordinary finite exponents add $a$th powers to get
$$
 \|F_j\|_{L^a(J)}
 \lesssim_a A_j\min(N_j,\lambda d)^{1/a}
 \lesssim_{a,c}\lambda^{(2+\alpha)/a-\gamma}c_j(J)
 \quad\text{in the last bound if }X\le1 .                     \tag{7}
$$
These formulas also hold on a measurable subset with $d$ replaced
by its length in $h$ and in (7), keeping the partition
of $J$ and restricting each observation and piece length.
For $j=0$, spatial fixed-scale Bernstein gives
$\|q_0\|_{L^2_JL^\infty}\lesssim d^{1/2}b_0(J)$.
By the solved equation and bounded coefficients,
$\|V_0\|_{L^\infty_JL^2_x}\lesssim D_0(J)$, so the projected
ordinary and Lorentz finite-exponent costs are $C_a d^{1/a}D_0(J)$.

For $L^{a,2}$ use the convention
$\|F\|_{a,2}^2=2\int_0^\infty v^2|\{t:F(t)>v\}|^{2/a}\,dv/v$
on a nonnegative scalar. Put $\rho_a=1/2-1/a$. Then
$$
 \|F_j\|_{L^{a,2}(J)}
 \lesssim_a A_j\min(N_j,\lambda d)^{1/a}
      \big[\min(N_j,1+\log_+ h)\big]^{\rho_a}.                \tag{8}
$$
Here $\log_+ h=\max(0,\log h)$. For $h\le1$ integrate the
supremum bound in (5). For $h>1$ the direct cover inequality
from $2/a<1$ gives $C_a A_j\sqrt{N_j}$. For the other bound suppose
$A_j>0$ and split the integral at $v_0=A_j(N_j/d)^{1/a}$.
The part below costs at most $d^{2/a}v_0^2$. The upper limit
can be taken to be $C_a A_j\lambda^{1/a}$ by (5).
By Hölder in $dv/v$, the remaining part is at most
$C_a(1+\log h)^{1-2/a}\|F_j\|_{L^a(J)}^2$.
Use (7) and take square roots. The zero case is immediate.

**Check of (8) with independent data.** For equal lengths
$d/N_j$ the factor in (8) is optimal given these local observations,
even for flat gradients restarted independently. If $h\ge1$
choose $m_0=\min(N_j,1+\lfloor\log_R h\rfloor)$,
$R=4^a$ and durations $s_i=R^i/\lambda$ for $0\le i<m_0$.
Assign at least $\lfloor N_j/m_0\rfloor$ pieces to each duration.
On each use a free wave in elapsed time $\tau$ with Fourier integral
$$
 (2\pi)^{-3/2}\int e^{\mathrm i(x\cdot\xi-\epsilon\tau|\xi|)}
     |\xi|^{-1} f_i(\xi)\,d\xi,\qquad
 d\xi=\rho^2d\rho\,d\omega,\quad \epsilon=\pm1.
$$
Take $f_i$ a nonnegative rescaled bump of unit $L^2_\xi$ norm
at $|\xi|/\lambda$ close to one where the symbol of $P_j$
is at least $1/2$, in a cap about $\omega_0$ of aperture
$c_1(\lambda s_i)^{-1/2}$. Its $L^1$ norm is comparable to
$(\lambda^2/s_i)^{1/2}$ by the frequency volume.
For $0\le\tau\le s_i$ and
$x=\epsilon\tau\omega_0+y$ with
$|y_\parallel|\le c_1/\lambda$, $|y_\perp|\le c_1\sqrt{s_i/\lambda}$,
the phase is $O(c_1+c_1^2)$ by the quadratic angular defect.
Choose $c_1$ small. Differentiating in time gives, after projection
and a constant phase rotation, a real part bounded below by
$c_2(\lambda^2/s_i)^{1/2}$. The spatial volume is comparable to
$s_i/\lambda^2$. The spatial $L^z$ norm is therefore at least
$c_3(\lambda^2/s_i)^{1/a}$, with unit-order gradient energy and
zero divergence and curl. These are tests of (5) with the L6
one-form input in place of $D_j$. On the plane the optical budgets
hold whenever $M(1+Md/N_j)\le C_0\lambda$.

Take disjoint level ranges between half and all of these lower
bounds, which are separated by a factor four. The Lorentz square
is at least
$c_a\sum_i(\lambda^2/s_i)^{2/a}(N_js_i/m_0)^{2/a}
\simeq_a\lambda^{4/a}N_j^{2/a}m_0^{1-2/a}$.
For $h<1$ take $s_i=1/\lambda$ and use the whole available
$d/N_j$ on every piece. This also tests the short power in (7).
The example allows unrelated data at adjacent faces. It gives
no lower bound on one solution across the cuts.

## The slope and its initial trace

Write $\delta=\gamma-\sigma$, $g_*=\delta-\alpha/2$.
Whenever $X\le1$, (4) and (6) give
$$
 X\lesssim_c b_0(J)^2+
         \sum_{j\ge1}2^{-2g_*j}(1+j)c_j(J)^2 .                 \tag{9}
$$
If $g_*>0$ then
$\sup_{j\ge1}(1+j)2^{-2g_*j}\lesssim1+g_*^{-1}$,
so (1) proves (L7.3). Even
$\sum_j\mu_j^\sigma\|q_j\|_{L^2_J L^\infty_x}\lesssim_{c,g_*}H_\gamma(J)$
by Cauchy–Schwarz, with the additional geometric sum costing
$(1-2^{-2g_*})^{-1}$ up to a constant.

For $g_*=0$ the first unsupported inequality in this argument is
$$
 \sum_j (1+j)c_j(J)^2\ \stackrel{?}{\lesssim}\ H_\gamma(J)^2 .
                                                                    \tag{10}
$$
As a sequence inequality this fails by concentrating
$\mu_l^\gamma b_l$ at one large index, since the kernel in (1)
has diagonal one. In (6) at $d=1$, $N_j\simeq_c\lambda^\alpha$
for $X\le1$, the factor $\log(1+h)$ itself grows like $1+j$.
For $g_*<0$ the majorant also has power growth. These failures
concern the positive majorants, leaving the graph question in
[L7.C](L7.md).

For a precise substitute let $w_l^*=(A+l)^\theta$, $\theta\ge0$
fixed. Denote by $H_*$ and $E_{*,0}$ the respective $\ell^2$
norms of $w_l^*\mu_l^\gamma b_l(J)$ and
$w_l^*\mu_l^{1+\gamma}\|q_l(t_0)\|_2$. For $\theta=0$
the latter is equivalent to $\|q(t_0)\|_{H^{1+\gamma}}$ by
Plancherel, the telescoping partition and finite overlap.
Take $A\ge\max(1,8\theta/\log 2)$, so $A=8$ works at $\theta=1/2$.
In [L2-04 (9)–(10)](L2-04-result.md) take
$$
 \omega_l=\left(\frac{A+\min(l,L)}{A+L}\right)^\theta,\qquad
 \frac{\omega_j}{\omega_l}\le
   \exp\big(\theta(j-l)_+/A\big)\le2^{(j-l)_+/8}.
$$
This has $0<\omega_l\le1$ and gaps
$1-\gamma-1/8\ge1/8$, $\gamma\ge2/3$. The same ratios apply
to (1). Multiply by $(A+L)^\theta$ and pass to the limit by
monotone convergence. Thus
$$
 \|(w_j^*c_j(J))_j\|_{\ell^2}\lesssim H_*,
 \qquad H_*\lesssim e^{C\mathcal I(J)} E_{*,0}.                \tag{11}
$$
The mass in this exponential is the full $B^2$ integral.
L2 partitions by this mass with a common partition for all
frequencies. No factor $N_j$ occurs in (11).
At $g_*=0$, $\theta=1/2$, (9) yields
$X\lesssim_c H_*^2$ if $X\le1$. This conclusion requires the
stronger trace for the return to data.

There is also a length gain. Use $\theta=0$ for $g_*>0$,
$\theta=1/2$ for $g_*=0$. With $0<\delta\le1/4$ we claim
$$
 X\le C_1 H_*^2(d^{2\delta}+d+X).                              \tag{12}
$$
Indeed $f(n)=n\log(1+\lambda d/n)$ is increasing, concave
and subadditive on $n\ge0$ with $f(0)=0$. Split the count
in (4) into $1$ and $c^{-1}\lambda^\alpha(d+X)$.
The first part in (6) costs
$\lambda^{-2\delta}\log(1+\lambda d)\lesssim_\delta d^{2\delta}$.
For the other, the ratio inside the logarithm is at most
$c\lambda^{1-\alpha}$, giving
$C_c(d+X)(1+j)2^{-2g_*j}$.
Use (1) or (11) with the weight just specified, and include
$d b_0(J)^2$ from the ball. This proves (12) also without
an upper bound on $X$.

**Choice and improvement of constants.** Fix the plane bounds,
profiles, $C_0$, exponents, weights and the L2 gaps first.
Use the L2 and L6 thresholds, then choose $c$ as in (3).
Decrease $\varepsilon$ as needed for all these inputs and so
that $E\le\varepsilon$ implies
$Q(p+C_p^T v)\ge3Q_p/4$ for $v=q,s_l$ uniformly.
Indeed [L0-01 (G3)](L0-01-geometry.md) gives
$\sum_l\|q_l(t)\|_\infty\lesssim E$ by the gap
$\gamma-1/2\ge1/6$ and the plane matrices are uniformly bounded.
Fix $0<\eta\le1$. Under the two assumptions $E\le\varepsilon$
and $X\le\eta$ one has $\mathcal I(J)\le X\le1$,
$H_*\le C_2 E_{*,0}$ by (11), and $E\le C_3 H_*$ by the
slope terms, including the ball, with finite overlap.
Take $E_{*,0}$ so small that
$$
 C_3 C_2 E_{*,0}\le\varepsilon/2,\qquad
 C_1 C_2^2 E_{*,0}^2\le\eta/8 .
$$
Apply (12) on each closed subinterval $K\subseteq J$, using
$H_*(K)\le H_*(J)$ and absorbing the $X(K)$ term.
As $|K|\le |K|^{2\delta}$ this gives
$$
 E\le\varepsilon/2,\qquad
 X(K)\le 4 C_1 C_2^2 E_{*,0}^2\,|K|^{2\delta}
       \le(\eta/2)|K|^{2\delta}.                               \tag{13}
$$
For $g_*>0$ this uses only the original trace. For equality
the weighted smallness is a separate hypothesis.

Starting from either face of the given smooth solution,
the running supremum of the Sobolev norm is continuous.
The accumulated mass is continuous as well. For example a bounded
$H^4$ norm on this graph dominates the tails of $B_\sigma^2$
uniformly by Bernstein, with exponent $2\sigma+3-8<0$.
This bound is only used for continuity. The running infimum of
$Q(p+C_p^Tq)$ is continuous by continuity of $q$ in $L^\infty_x$.
The initial inequalities are strict with the choices above
(enlarge $C_2,C_3$ to cover the trace equivalence).
At any positive first exit from the three bounds
$\varepsilon,\eta,Q_p/2$, (13) and $3Q_p/4$ exclude equality.
This proves the bounds on the whole given interval. It supplies
no continuation past the smooth interval, construction of
approximants, Jacobi stability, uniqueness, continuous dependence
or physical localization.

## Finite exponents, absolute sums and the second threshold

Put $g_a=\gamma-(2+\alpha)/a$ and use $\rho=0$ for ordinary
time, $\rho=\rho_a$ for Lorentz time. If $X\le1$, the finite
exponent majorants in (7)–(8) are
$C_{a,c}2^{-g_a j}(1+j)^\rho c_j(J)$.
For $g_a>0$ the absolute sum is bounded by $C H_\gamma(J)$
with Cauchy–Schwarz factor
$(\sum_j 2^{-2g_a j}(1+j)^{2\rho})^{1/2}$.
At $g_a=0$ the ordinary estimate still square-sums. Absolute
summation from (11) requires $\theta>\rho+1/2$ in this
calculation. At equality the sum $\sum_j (1+j)^{-1}$ diverges.
For the slope at $g_*=0$ the analogous absolute condition is
$\theta>1$. These conditions for arbitrary sequences follow
also by testing the truncated Cauchy–Schwarz weight itself
as the weighted input, since $c_j\ge\mu_j^\gamma b_j$.

Under (13), on $J$ or on any subinterval of length $d$,
(4) gives $N_j\lesssim_c1+(\lambda d)^\alpha$ because
$2\delta\ge\alpha$. The same bound holds with only $X\le1$
if we allow a different $M$. When $\lambda d\ge1$ take the
dyadic floor of $\lambda^\beta d^{-\beta/2}$, between $1$ and
$\lambda$ since $3\beta/2\le1$. Cut by equal small or smaller
increments of the sum of the three measures
$$
 (M^2/\lambda)\,dt + (\lambda/M)(\Lambda_k^2/M)\,dt+B^2\,dt .
$$
Then $D^2=UV$ from (3) supplies the remaining budget. By (2)
the count is at most
$C_{\sigma,c}(1+\lambda^\alpha d^{1-\beta})
\lesssim_{\sigma,c}1+(\lambda d)^\alpha$
since $1-\beta=\sigma\beta\ge\alpha$. For $\lambda d<1$
take $M=\lambda$ and the same cut for bounded count. Each
piece uses its own anchor as above.

In either case the finite time norm of $P_j V_j$ costs at most
$$
 C_{a,c,\sigma}\lambda^{2/a-\gamma} c_j(J)
 \begin{cases}
    (\lambda d)^{1/a},&\lambda d\le1,\\
    (\lambda d)^{\alpha/a}(1+\log(\lambda d))^\rho,
        &\lambda d>1 .
 \end{cases}                                                    \tag{14}
$$
If $g_a>0$ and $\gamma<3/a$ the absolute sum costs
$C d^{\gamma-2/a}H_\gamma(J)$.
Indeed after removing this power of $d$, the two weights are
$(\lambda d)^{3/a-\gamma}$ and
$(\lambda d)^{-g_a}(1+\log(\lambda d))^\rho$,
uniformly square summable on the indicated sides.
For $\gamma=3/a$ counting the first range instead gives
$C d^{1/a}\sqrt{1+|\log d|}\,H_\gamma(J)$.
For $\gamma>3/a$ the low sum is dominated by the ball and
the total costs $C d^{1/a}H_\gamma(J)$.

For the fixed fields in $V_j$ one may sum squares before
reconstruction. Here is an elementary check for any finite
$z\ge2$ on a smooth real component $f$ in $L^z_x$.
Telescope $\int|\mathsf S_j f|^z-\int|\mathsf S_{j-1}f|^z$.
Write $a_j=\|P_jf\|_z$. The Taylor remainder costs
$C_z\|f\|_z^{z-2}a_j^2$ by Hölder and the uniform kernel bounds.
For $j\ge1$ use
$P_j f=\lambda^{-1}\partial_i \mathcal B_{ij}P_j f$
where $\mathcal B_{ij}$ has symbol
$-\mathrm i\zeta_i/|\zeta|^2$ at $\zeta=\xi/\lambda$
with smooth annular enlargement. Integrate by parts on
$|\mathsf S_{j-1}f|^{z-2}\mathsf S_{j-1}f$ in the linear term.
Its cost is at most
$C_z\|f\|_z^{z-2} a_j\sum_{l<j}2^{l-j}a_l$
by spatial Bernstein. The ball contributes $O(\|f\|_z^{z-2}a_0^2)$.
Use discrete Young and convergence of the cutoffs in $L^z$
to obtain $\|f\|_z^2\lesssim_z\sum_j a_j^2$.
For the fixed rows use this at each time, followed by Minkowski
in $L^{a/2}_t$. The row $\lambda q$ varies with $j$ and was
already treated block by block.

For the corresponding Lorentz step set $\tau=2/a\in(0,1)$.
The square of the time norm is
$\int_0^\infty |\{H>v\}|^\tau\,dv$ for $H(t)=\|f(t)\|_z^2$.
This functional is subadditive on nonnegative functions.
Indeed $\sup_{|S|\le b}\int_S H=\int_0^\infty
\min(b,|\{H>v\}|)\,dv$ by taking the top values, splitting a
level set as needed in ordinary time. Integrating this supremum
against $\tau(1-\tau)b^{\tau-2}db$ gives the functional by
Fubini. Subadditivity follows from that of the supremum and
monotone convergence.

Consequently at $g_a=0$, (14) gives the **full** fixed fields in
$L^a_tL^z_x$ with cost $C d^{\gamma-2/a}H_\gamma(J)$.
The Lorentz version follows with $H_*$ of weight exponent
$\theta=\rho_a$, since $1+\log(\lambda d)\lesssim1+j$ on
the high range. These are estimates from square summation.

For $a=3,z=6$ the power is $(2+\alpha)/3-\gamma$.
At $\sigma=1/2$ this is $7/9-\gamma$, giving $1/9$ at
$\gamma=2/3$, hence the $2/9$ loss on squaring this unit-time
majorant as in [M0](M0.md). At $\gamma=3/4,\sigma=11/18$
the slope and mixed gaps are respectively $19/1044$ and
$1/348$, recovering both strict sums. The increasing slope
threshold $\sigma+\alpha/2$ and decreasing mixed threshold
$(2+\alpha)/3$ meet at $6\sigma^2+\sigma-3=0$,
$2+\gamma=(25-\sqrt{73})/6$.
At this intersection (13) needs the extra half logarithm in
the trace in this proof, and the ordinary mixed bound uses
the square sum. These tests determine the costs of these
estimates only. The separate potential, flux and comparison
questions of [M0](M0.md) are untouched by this argument.

## Local versions used

This derivation includes the packet and sequence tests above.
Independent review is separate.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L7](L7.md) | Setting, A–B | B359D4E548DC |
| [Conventions](../notes/notation.md) | Chart, frame and blocks | F19C3033D2F3 |
| [Connection](L0-01-geometry.md) | (G1)–(G5) | C4F7A45D3F07 |
| [Frame and translations](L0-04-result.md) | (1)–(3), (6)–(8) | D3AA92EC7352 |
| [Propagation](L2-04-result.md) | (1), (4)–(6), (8)–(10) | D13B131FD99B |
| [Localized observation](L6-04-result.md) | (1)–(2), (11)–(19), Lorentz refinement and ball | 314073B00788 |
| [Observation audit](L6-03-audit.md) | Lorentz assertion and boundary | 85E5218E619F |
| [M0](M0.md) | Conditional count and B | BABAB7C2EDEA |
| [Parent comparison](../../work/M1-02.md) | The independent cost of the time partition | CFB57C4F2015 |
| [Parent energy note](../../notes/energy.md) | F0–F1, multiplier and curl comparison only | A666B27E3CDD |
