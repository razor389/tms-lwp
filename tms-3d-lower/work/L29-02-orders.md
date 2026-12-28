# L29-02 · Smooth comparison in two norms and the sum over outputs

25 December 2026 · [Card](L29.md) · [Conventions](../notes/notation.md)
· [Construction](../tex/construction.tex) · [Jacobi](../tex/jacobi.tex)

**Result.** On one fixed plane, (L29.3) holds also at $a=0$.
The direct comparison in $L^2$ gives the positive orders by
itself. For zero use a second smooth increment launched from the
observation slice. The symmetry of the derivative of the flux
gives a comparison in $\dot H^{-1}$. This supplies a factor
$2^{j-l}$ from input $l>j$ to output $j$, including the ball.
The cutoff and output tails are in (11) below.

## 1. Smooth graphs and the first comparison

Use L27 §1, $X=(\tau,z_{\rm ph})$, $y=(t,x)=C_p X$ on the original
slices, $|p|\le A_1$, $Q_p\ge q_1>0$. Thus $\phi=c_0+p\cdot X+f$,
$F=f\circ C_p^{-1}$, $q=dF$, $P=p+C_p^Tq$, $Q(P)=1+m^{-1}(P,P)$,
$H_q=\mathbf g^{-1}$ in the chart. Take smooth real traces
$q_*=(F_1,\partial_x F_0)\in H^\infty$ at zero and use $I=[-1,1]$.
Norms use $dx,dt$ and positive component lengths. Use $\mu_j=2^j$,
$\mathsf S_j=\chi(D_x/\mu_j)$, $\mathsf S_{-1}=0$,
$P_j=\mathsf S_j-\mathsf S_{j-1}$ as in the conventions. Put
$$
 \begin{aligned}
 Z(v)&=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jv\|_2)_{j\ge0}\|_{\ell^6},\\
 D_\gamma(v)&=
 \begin{cases}
 \Delta^{-1/2}\|v\|_{H^{1+\gamma}},&\Delta>0,\\
 \|v\|_{H^{5/3}}+Z(v),&\Delta=0,
 \end{cases}
 \qquad \Delta=\gamma-2/3,\qquad 2/3\le\gamma\le3/4 .
 \end{aligned}                                                    \tag{1}
$$
We require $D_\gamma(q_*)\le c$ with a single small constant
depending on the plane family and profiles. Constants in estimates
allow these dependencies and the displayed orders. The threshold
choices below use only fixed orders. Write $[q]=q^1-q^0$ for a
difference and likewise for data or fields.

First fix a threshold $c_0'>0$ for L27 Lemma 4 and L28 §4.
In fact L27 gives $Q(P)\ge3Q_p/4$, the coefficient ball
$|q|\le r/4$ and $\sup_I\|q\|_{H^{1+\gamma}}\lesssim
e=\|q_*\|_{H^{1+\gamma}}$. On either half its mass estimate
gives $\mathcal I\lesssim e^2+\Delta^{-3}e^6$ in the strict case
and $\mathcal I\lesssim e^2+Z(q_*)^6$ at equality. Thus the
smallness of $E$ in L28 and $\mathcal I\le1$ hold on each half.
This includes the entire segment of linearly interpolated data
by convexity of (1).

Here is a derivation of (L29.1)–(L29.2) used below. For one
increment let $q=q_\theta$, $z=dv=q_{\theta+\delta}-q_\theta$,
$0\le\theta\le1-\delta$, $\delta>0$. L27 gives every fixed
integer Sobolev bound on this family, with size allowed to
depend on the two smooth data. Subtract the solved systems,
$$
 \partial_t z=\mathsf A^i(q+z)\partial_i z+\mathsf B z,\qquad
 \mathsf B V=\int_0^1 d\mathsf A^i_{q+s z}[V]\,\partial_i q\,ds .
$$
The coefficients have bounded spatial derivatives through order
two by the $H^5$ bounds. The solved system bounds
$\partial_t\mathsf S(q+z)$ in $L^\infty$, where $\mathsf S$ is
the symmetrizer of L27, distinct from the spatial cutoffs.
For $w=\partial_x^\alpha z$, $|\alpha|\le2$, the source
$G_\alpha=\partial_x^\alpha(\mathsf B z)
+[\partial_x^\alpha,\mathsf A^i(q+z)]\partial_i z$
costs $C_{\rm pair}\|z\|_{H^2}$ in $L^2$. With coefficients
evaluated at $q+z$, symmetry gives
$$
 \partial_t\langle w,\mathsf S w\rangle
 =\langle w,(\partial_t\mathsf S-\partial_i(\mathsf S\mathsf A^i))w\rangle
    +2\langle w,\mathsf S G_\alpha\rangle .
$$
All fluxes are spatially integrable by Cauchy–Schwarz. Summing,
using coercivity, integrating in either direction and substituting
in the solved equation gives
$\sup_I(\|z\|_{H^2}+\|\partial_t z\|_{H^1})\le C_{\rm pair}\delta$.

Set $a_q=Q(P)^{-1/2}$ and
$$
 \mathcal P(q)=C_p a_q m^{-1}P,\quad A_q=d\mathcal P_q=a_qH_q,\quad
 J_z=\mathcal P(q+z)-\mathcal P(q),\quad R_z=J_z-A_q z .
$$
Here $\partial_\alpha J_z^\alpha=0$ in $dt\,dx$.
In the normal equation the density is
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$ with
$\varrho_q a_q=Q_p^{-1/2}$, so L28 §3 gives precisely
$(\square_{\mathbf g}+\mathcal V)(a_qv)=-\partial_\alpha R_z^\alpha$
with the signed potential. For every coordinate derivative,
$|\partial R_z|\lesssim |z||\partial z|+|z|^2|\partial q|$
by differentiating the flux difference and Taylor expanding its
coefficients. Mixed Hölder and $H^2\subset L^\infty$ give
$$
 \|\partial R_z\|_{L^1_I L^2_x}
 \lesssim |I|\sup_I\|z\|_\infty
     \sup_I(\|\partial z\|_2+\|z\|_\infty\|\partial q\|_2)
 \le C_{\rm pair}\delta^2 .                                      \tag{2}
$$
Choose the single additive constant in $v$ by the annular gradient
inverse and $L^6$ completion of L28 §3 at zero. It works on $I$
since $z_{\rm t}\in C(I,H^1)$. Apply L28 eq:jac-increment separately
on each half. This costs $C\delta\|[q_*]\|_2+C_{\rm pair}\delta^2$
for $\sup_I\|z\|_2$. Sum $M$ increments of length $\delta=1/M$,
then take $M\to\infty$ at fixed data. This proves
$$
 \sup_I\|[q]\|_2\le C\|[q_*]\|_2 .                               \tag{3}
$$
Only lower norms entered the choice of $c_0'$ and the surviving
constant. There is no assertion of a uniform quadratic Taylor
cost in the $L^2$ distance.

## 2. Restart and a second comparison

We need (3) also with the initial time moved to an arbitrary
$t_\diamond\in I$ and with a small perturbation there. First,
$$
 \sup_{t\in I}D_\gamma(q(t))\le C_*D_\gamma(q_*) .                \tag{4}
$$
For the ordinary part this is L27. At equality, take the two
halves separately in L25 eq:cnt-prop, justified by the same small
$E$ and mass as in §1. The summand at $l=j$ in $c_j$ dominates
$\mu_j^{5/3}\sup\|P_j q\|_2$. Multiply the bound for $c_j^2$ by
$1+j$ and use $(1+j)/(1+l)\le1+|j-l|$. Convolution on $\ell^3$
with $(1+|j-l|)2^{-|j-l|/4}$ gives even the $\ell^6$ bound
with block suprema first. Choose $C_*\ge1$ and require
$D_\gamma\le c_1=c_0'/(2C_*)$ initially for this step.

Suppose
$D=\|[q_*]\|_{\dot H^{-1}}<\infty$, with homogeneous norm
$\||\xi|^{-1}\widehat{[q_*]}\|_2$ on all four components.
Only the difference needs this property. Choose the unique
constant in $[F_0]$ giving
$\|[F_0]\|_2=\|[\partial_x F_0]\|_{\dot H^{-1}}$.
Indeed the curl-free gradient has an $L^2$ primitive by the
Fourier inverse $-\mathrm i\xi^T/|\xi|^2$, differing by a constant
from the original difference. Use this choice along the whole
segment of heights and evolve it by integration of the velocity.
We prove
$$
 \sup_I\big(\|[F]\|_2+\|[q]\|_{\dot H^{-1}}\big)\le C D .          \tag{5}
$$

For any two slopes in the construction let
$\overline A=\int_0^1 A_{q^0+s[q]}\,ds$ on the slice in question.
These coefficients and $1/\overline A^{00}$ are uniformly bounded
in $L^\infty$ with spatial derivative bounded in $L^3$.
Indeed $-A^{00}\gtrsim1$ on the convex coefficient ball and
$\|\partial_x q\|_3\lesssim\|q\|_{H^{5/3}}$ by Bernstein with
square summable factor $\mu_j^{-1/6}$. For any such coefficient $B_0$,
$$
 \|\partial_x(B_0h)\|_2\le\|B_0\|_\infty\|\partial_xh\|_2+
 \|\partial_x B_0\|_3\|h\|_6\lesssim\|\partial_x h\|_2 .
$$
Thus $B_0$ acts boundedly on $\dot H^{-1}$ by duality. Here
$\dot H^1$ is the completion of compact smooth tests in the
gradient norm. For an $L^2$ distribution, bounded pairing there
is equivalent to the Fourier $\dot H^{-1}$ bound. One can test on
$1/L<|\xi|<L$ against $|\xi|^{-2}$ times its transform, using
$H^1$ approximation by compact tests, then let $L\to\infty$.

Use the same mesh and notation as in §1. Prescribe real compact
smooth scalars $h,h_1$ at $t_\diamond\ne0$ and let
$\mathcal T=\|\partial_x h\|_2+\|h_1\|_2$. From the data of $F_\theta$
there, add the height and velocity
$$
 (w,\partial_t w)|_{t_\diamond}=\delta(h,l_\theta),\qquad
 l_\theta=-\frac{h_1+A_q^{0i}\partial_i h}{A_q^{00}}\bigg|_{t_\diamond}.
                                                                    \tag{6}
$$
In (6) $w$ denotes the resulting exact height increment and
$\zeta=dw$ its slope. The mixed row is required even at a fixed
plane. We have $\|(l_\theta,\partial_x h)\|_2\lesssim\mathcal T$.
These perturbation traces before multiplication by $\delta$ are
compatible and bounded in every fixed $H^m$ uniformly in $\theta$
at fixed pair and tests by L27 and the chain rule. In particular
their (1) norms are bounded at fixed $\gamma$, using $H^2$ to
dominate $Z$. For sufficiently fine mesh, (4) leaves room for
all traces in (6) below $c_0'$. Time translation preserves the
solved equations and the plane. The unperturbed restart agrees
on the segment between zero and $t_\diamond$ by L27 Lemma 3.
Thus L27 and (3) give on this whole segment
$$
 \sup\|\zeta\|_2\lesssim\delta\mathcal T,\qquad
 \sup\|z\|_2\lesssim\delta\|[q_*]\|_2 .
$$
The auxiliary increments are needed only on that segment, of
length at most one. Integrating the respective velocities gives
$\sup(\|v\|_2+\|w\|_2)=O_{\rm pair,test}(\delta)$. Also
$\sup(\|z\|_\infty+\|\zeta\|_\infty)=O_{\rm pair,test}(\delta^{1/2})$
by $H^2\subset L^\infty$ and Fourier interpolation between $L^2$
and the uniform $H^4$ bounds. Preliminary constants may use high
norms, tests and fixed $\gamma$ and are uniform in the mesh.

Define $\pi(q)=-\mathcal P(q)^0$, $\Pi_z=-J_z^0$ and similarly
for $\zeta$. A direct integration of the two divergence equations
gives
$$
 \begin{aligned}
 \Omega(t)&=\int_{\mathbb R^3}(v\Pi_\zeta-w\Pi_z)\,dx,\\
 \Omega'(t)&=\int(\zeta_\alpha J_z^\alpha-z_\alpha J_\zeta^\alpha)\,dx
           =\int(\zeta_\alpha R_z^\alpha-z_\alpha R_\zeta^\alpha)\,dx .
 \end{aligned}                                                    \tag{7}
$$
Indeed $\partial_t\Pi_z=\partial_i J_z^i$ and $A_q$ is symmetric.
The sign is for increasing $t$. Each spatial boundary error with
a cutoff at radius $R$ costs $O(R^{-1})$ by the $L^2$ bounds
on increments and flux differences. The pairing uses the coordinate
flux with $dx$, with no extra $\varrho_q$. On the plane,
$\Pi_z=a_0 z_{\rm t}+O(|z|^2)$ when $q=0$, $a_0=Q_p^{-1/2}$.
The identity uses the full time row at both faces. Mixed Hölder
gives
$$
 |\Omega(t_\diamond)-\Omega(0)|
 \lesssim \sup(\|z\|_\infty+\|\zeta\|_\infty)
              \sup\|z\|_2\sup\|\zeta\|_2
 =O_{\rm pair,test}(\delta^{5/2})
$$
since $|R_z|\lesssim|z|^2$, also for $\zeta$.

At zero, $\|v(0)\|_2\le\delta D$ and
$\|\Pi_z(0)\|_{\dot H^{-1}}\lesssim\delta D$ by the averaged
coefficient bound. Also $\|\Pi_\zeta(0)\|_2+
\|\partial_xw(0)\|_2\lesssim\delta\mathcal T$ by (3). Thus
$|\Omega(0)|\lesssim\delta^2 D\mathcal T$ with a uniform constant.
At $t_\diamond$, (6) gives
$\Pi_\zeta=\delta h_1+O_{L^2,{\rm pair,test}}(\delta^2)$ by Taylor,
so
$$
 \left|\delta\int(v h_1-h\Pi_z)(t_\diamond)\,dx\right|
 \le C\delta^2 D\mathcal T+O_{\rm pair,test}(\delta^{5/2}).
$$
The terminal error paired with $v$ is $O_{\rm pair,test}(\delta^3)$.
Sum the signed pairings at $\theta=i/M$, $0\le i<M$. Both
$v$ and the **nonlinear** $\Pi_z$ telescope since $h,h_1$ are
unchanged. Divide by $\delta$ and let $M\to\infty$. The total
error is $O_{\rm pair,test}(\delta^{1/2})$ after division. We get
$$
 \left|\int([F] h_1-h[\pi])(t_\diamond)\,dx\right|
      \le C D(\|h_1\|_2+\|\partial_x h\|_2).                      \tag{8}
$$
Test one component at a time. Now $\|[F]\|_2+
\|[\pi]\|_{\dot H^{-1}}\lesssim D$, hence
$\|[q_{\rm sp}]\|_{\dot H^{-1}}\lesssim D$. Use
$[\pi]=-\overline A^{00}[q_{\rm t}]-\overline A^{0i}[q_i]$
and the multiplier bound in both terms to conclude (5).
Neither a differentiable flow nor an independent linear wave
construction is needed. This argument also explains why testing
solely against ordinary terminal velocities would leave the
momentum estimate unproved.

## 3. Output envelopes and strong tails

Let $q^{[J]}$ be the exact slope with initial trace
$\mathsf S_Jq_*$, $J\ge0$, and $q^{[\infty]}=q$. Because
$\partial_x F_0$ is bounded, $F_0$ has at most linear growth
and is tempered. We may take data
$(\mathsf S_J F_0,\mathsf S_J F_1)$ by Schwartz convolution,
preserving compatibility and constants. Every truncated slope
lies in $H^\infty$. Plancherel, commutation with $P_l$ and the
triangle inequality on the data segment give
$$
 D_\gamma(\mathsf S_J q_*)\le C_\chi D_\gamma(q_*),\qquad
 C_\chi=\max(1,\|\chi\|_\infty).
$$
Choose $c=c_1/C_\chi$ in (1). This suffices for all pairs used
below, also for comparison of two truncated data. Reapplying a
cutoff in the proof below is unnecessary. No idempotence or
monotonicity of $\chi$ is assumed.

For $j\ge1$ take integer $m>a\ge0$. Compare to $q^{[j]}$.
By (3) and L27 at integer $m$,
$$
 \sup_I\|P_j q\|_2
 \lesssim_m \|(1-\mathsf S_j)q_*\|_2+
                      \mu_j^{-m}\|\mathsf S_j q_*\|_{\dot H^m}.
                                                                    \tag{9}
$$
For $j=0$ the last term becomes $\|\mathsf S_0 q_*\|_2$
by L27 at order zero. The first term in (9) can be replaced by
$\mu_j\|(1-\mathsf S_j)q_*\|_{\dot H^{-1}}$ by (5), also at
$j=0$, since $|\xi|\le2\mu_j$ on the output. The input difference
vanishes for $|\xi|\le\mu_j$. In particular its homogeneous norm
is finite with no assumption at zero frequency on $q_*$.

Write $d_l=\mu_l^a\|P_lq_*\|_2$. The telescoping sums for
$1-\mathsf S_j$ and $\mathsf S_j$ have index ranges $l>j$ and
$l\le j$. Plancherel and finite overlap give, for $\nu=0$ by (9)
or $\nu=1$ by (5),
$$
 \mu_j^{2a}\sup_I\|P_j q\|_2^2
 \lesssim_m
 \sum_{l>j}2^{-2(a+\nu)(l-j)}d_l^2
   +\sum_{0\le l\le j}2^{-2(m-a)(j-l)}d_l^2 .                     \tag{10}
$$
Indeed each high input only needs
$\|P_lq_*\|_{\dot H^{-\nu}}\le2^\nu\mu_l^{-\nu}\|P_lq_*\|_2$.
On low inputs use the upper derivative bound
$(2\mu_l)^m$ including the ball. At $j=0$ the low term is
$d_0^2$. The output is a projection of the entire exact graph
slope, with no restriction on products returning to low frequency.
The almost orthogonality here is on the initial slice only.

For $a+\nu>0$ both columns in (10) are summable uniformly in $l$.
Summing **after** the separate time suprema yields
$\|q\|_{X_a(I)}\lesssim_a\|q_*\|_{H^a}$ on taking
$m=\lfloor a\rfloor+1$. Finite overlap and the identity
$\sum_l P_l=1$ give the initial square norm equivalence.
Thus $\nu=0$ suffices for $a>0$. At $a=0$ its first column has
sum $l$, whereas $\nu=1$ gives a bounded column. The same argument
for slopes alone with $\nu=1$ works for $-1<a<0$, with any positive
integer $m$. At $a=-1$ this geometric summation ends.

For every $a\ge0$, integer $m>a$ and $J\ge0$ we obtain
$$
 \begin{aligned}
 &\sum_{j>J}\mu_j^{2a}\sup_I\|P_j q\|_2^2+
     \sup_{J<n\le\infty}\|q^{[n]}-q^{[J]}\|_{X_a(I)}^2\\
 &\hspace{8mm}\lesssim_{m,a}
  \sum_{l>J}d_l^2+\sum_{0\le l\le J}2^{-2(m-a)(J-l)}d_l^2 .
 \end{aligned}                                                    \tag{11}
$$
For the first term sum (10) with $\nu=1$. For the differences
at $j\le J$ the input is $\sum_{J<l\le n}P_lq_*$. By (5)
the squared weighted output costs at most
$C\sum_{J<l\le n}2^{-2(a+1)(l-j)}d_l^2$. At $J<j<n$
compare $q^{[n]}$ to $q^{[j]}$ as in (10), with the high
sum restricted to $l\le n$. At $j\ge n$ use the low sum only
through $n$ by L27 applied to $q^{[n]}$. For $q^{[J]}$ at
$j>J$ the same integer bound uses $l\le J$. Summing geometric
series proves (11). The second sum on its right tends to zero
by splitting at a large fixed $l$ before sending $J$ to infinity.

The estimate gives uniform tails for every family with bounded
and uniformly tight input square sums. In particular if smooth
traces at this plane are Cauchy in $H^a$ under (1), their
solutions are Cauchy in $X_a$. For finitely many low outputs
use (3) and $a\ge0$, and for the others use (11) on each
solution. This also gives continuity in time into $H^a$ by
finite approximation. For the weighted $\ell^6$ norm at equality,
multiply (10) at $a=5/3$ by $1+j$ and use
$(1+j)/(1+l)\le1+|j-l|$ on each geometric kernel. Young on
$\ell^3$ and approximation by finite input sequences give the
corresponding tight weighted tails under convergence in $Z$.

The mass norm has a related continuity check if the traces are
Cauchy in (1) at **fixed** $\gamma$. On each whole half $K$
apply L25 eq:cnt-opt, eq:cnt-block with $\sigma=1/2$,
$\beta=2/3$, $\alpha=1/3$, $\rho_*=2\gamma-1$. Then
$N_j\lesssim 1+\mu_j^{1/3} R_j$ with $\|R\|_{\ell^{3/2}}\lesssim1$
using $\mathcal I(K)\le1$. Write $c_j=c_j(K)$ as in L25 and
$z_j'=\sqrt{1+j}\,\mu_j^{-\Delta}c_j$. By Hölder on the second
part of the count,
$$
 \sum_{j>J}\mu_j\|P_j q\|_{L^2_K L^\infty_x}^2
 \lesssim \sum_{j>J} c_j^2+\|(\mathbf1_{j>J}z_j')_j\|_{\ell^6}^2 .
$$
Here $\mu_j^{-\rho_*}\log(1+\mu_j)\lesssim1$ and
$1/3-\rho_*=-2\Delta$. Both tails vanish uniformly by L25
eq:cnt-prop and the weighted convolution of §2. For the latter
use the bounded weight $\sqrt{1+j}\mu_j^{-\Delta}$ at fixed
positive gap, and the $Z$ tails at equality. Finite output
differences use (3) and spatial Bernstein. This proves the Cauchy
claim for the block $L^2_t L^\infty_x$ norm just displayed,
without invoking a limiting equation.

## 4. Height and physical variables

Assume $P_0 F_0\in L^2$. Apply $P_0$ to L27 eq:sm-height and use
the order zero bound. On annuli invert the spatial gradient.
This gives
$$
 \begin{aligned}
 \sup_I\|P_0 F\|_2&\le \|P_0F_0\|_2+C\|q_*\|_2,\\
 \mu_j\sup_I\|P_j F\|_2&\le2\sup_I\|P_j q_{\rm sp}\|_2
                \qquad(j\ge1),\\
 \|F\|_{X_{1+a}(I)}
 &\lesssim_a\|P_0 F_0\|_2+\|q_*\|_{H^a}\qquad(a\ge0).
 \end{aligned}                                                    \tag{12}
$$
The first two inequalities also hold for differences with the
first using (3). Thus convergence of the height ball suffices
in addition to the slope hypotheses for the strong Cauchy assertion.
For $J\ge1$ the initial ball is unchanged by $\mathsf S_J$.
One cannot discard it. Take $F_1=0$,
$F_0=\eta L^{-1/2}\psi(x/L)$ for a nonzero real Schwartz function
with Fourier support in the unit ball, $L\ge1$. At fixed
$\gamma$ choose $\eta>0$ small. All fixed nonnegative slope
norms stay bounded and meet (1) at the required lower order,
whereas $\|P_0F_0\|_2=\eta L\|\psi\|_2$.

In physical variables,
$$
 \begin{gathered}
 t=n_p\tau,\qquad x=D_p(z_{\rm ph}+\beta_p\tau),\qquad
 d_X f=C_p^T q(C_pX),\\
 q_*=C_p^{-T}(f_1,\partial_{z_{\rm ph}}f_0)\circ D_p^{-1},
 \qquad F_1=n_p^{-1}(f_1-\beta_p\cdot\partial_{z_{\rm ph}}f_0)
                  \circ D_p^{-1}.
 \end{gathered}
$$
Use $[-1/n_p,1/n_p]$ and $dx=(\det D_p)\,dz_{\rm ph}$,
$dt=n_p\,d\tau$. The translation contributes only a Fourier
phase at each time and $\xi_{\rm ph}=D_p^T\xi_x$. The singular
values of both matrices and inverses are uniformly bounded.
Thus the $L^2$ and $\dot H^{-1}$ comparisons transfer on one
plane, including the velocity. For $P_j^{\rm ph}$ the overlap
bound is
$$
 \sup_\tau\|P_j^{\rm ph}d_X f\|_2
 \lesssim\sum_{|l-j|\le C}\sup_I\|P_l q\|_2 ,
$$
also in reverse by the same support calculation, including
$j=0$. Each side uses its own spatial Lebesgue measure. The
fixed weights $\mu_j^a$ and $\sqrt{1+j}\,\mu_j^{5/3}$ are
comparable on this range. For the height ball one may also need
finitely many adjacent annuli, covered by the spatial slope.
For the mass use the same overlap and the bounded $L^1$ kernels
on $L^\infty_x$. This transfers (1), (10)–(12) with at most a
fixed decrease in the lower threshold and order-dependent norm
constants. To obtain (11) for physical cutoffs specifically,
repeat the proof there using the transferred (3), (5) and L27
integer bounds. The normalized and physical cutoffs need not
coincide. Shifting the time origin to $\tau_0$ translates the
normalized spatial argument by $D_p\beta_p\tau_0$ and changes
the affine constant by $p_0\tau_0$. No spatial norm of an
affine function is used.

## 5. Checks and boundary

For a single annulus $l$ the input factor in (5) is exactly of
size $\mu_l^{-1}$ times its $L^2$ size at time zero. This tests
the homogeneous power even on smooth exact graphs from arbitrarily
small annular velocity traces. At $a=0$ the first column in
(9) can charge this input at every $0\le j<l$ without decay.
Here is a separate check of why (3) and integer slice bounds
alone do not imply $X_0$ control.

Take real Schwartz $\psi_j$ of $L^2$ norm one with Fourier
support in small opposite balls near $\pm\mu_j(1,0,0)$, obtained
by dyadic dilation. There the symbol of $P_j$ exceeds $1/2$
by continuity. For each $L\ge5$ define a linear comparison
model on compatible data by adding to the flat wave height
the function
$$
 \langle F_1,\psi_L\rangle
 \sum_{j=1}^{L-3}\mu_j^{-1}\eta(\mu_j(t-2^{-j}))\psi_j(x),
 \qquad
 \eta\in C^\infty_c((-1/8,1/8)),\quad \eta'(0)=1 .
$$
The added term vanishes with its time derivative at zero.
The flat wave slope preserves the $L^2$ norm at each Fourier
frequency by the sine and cosine formulas, including both
half-wave signs. For either sign on a cap of aperture $\vartheta$
at radius $\mu$, the unitary Fourier integral with
$d\xi=\rho^2 d\rho\,d\omega$ has $L^2_x$ norm equal to the
$L^2_\xi$ norm of its slope amplitude and $L^\infty_x$ norm
at most $C\mu^{3/2}\vartheta$ times this norm by Cauchy–Schwarz.
Over $O(\vartheta^{-2})$ caps of bounded overlap use Plancherel
for the $L^2$ square sum. A triangle bound in $L^\infty$ loses
the cap factor by Cauchy–Schwarz. Neither (7) nor this test
requires a characteristic flux.

The pulses have disjoint time supports. At each time the added
slope costs at most $C_m\mu_L^m|\langle F_1,\psi_L\rangle|
\lesssim_m\|q_*\|_{\dot H^m}$ for every integer $m\ge0$ by the
support of $\widehat\psi_L$. In particular the model obeys
(3) from zero. For $F_1=A\psi_L$, $F_0=0$, at $t=2^{-j}$ the
output $P_j$ of the time component has norm at least $|A|/2$
since the flat part is at frequency $\mu_L$. Thus $X_0$ costs
at least $c\sqrt{L}|A|$ for input cost $|A|$, even when $A$
is arbitrarily small. This is a test of the attempted inference
from the two norms. The added pulses do not solve the graph
equation and have no reason to obey (7).

The proof uses the exact graphs and a common plane. One
remaining formula for the next comparison module, for distinct
admissible planes, is
$$
 \|d_X[\phi](\tau)\|_{L^2(B_{R-|\tau-\tau_0|})}
 \stackrel{?}{\lesssim}
 \|d_X[\phi](\tau_0)\|_{L^2(B_R)},\qquad
 \tau,\tau_0\in[-1,1],\quad |\tau-\tau_0|<R
$$
on arbitrary concentric physical balls. The Cauchy estimates
above leave rough construction and the uniqueness class separate.
At $8/3$ the weighted hypothesis remains in force throughout.

## Local versions and review

I derived the bounds before checking L9. The earlier positive
order sums agree with (9) after a triangle estimate on the
input blocks. The second comparison (5) supplies the additional
decay at order zero. This note includes a self-check. Independent
review of (5)–(11) is pending.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L29.md) | (L29.1)–(L29.3) | 9AED08E0C771 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-opt, eq:cnt-block, eq:cnt-prop | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | §1, eq:sm-solved, eq:sm-symmetric, Lemmas 3–4, eq:sm-height, eq:sm-common, §6.1 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | §§1–4, eq:jac-vertical, eq:jac-increment | 6EC8BB96984C |
| [L9 lead](L9-02-comparison.md) | (1), (2), (4)–(7) | 1EE5B2996E5D |
| [L9 audit](L9-03-audit.md) | (R6)–(R10) | 27CBEF976556 |
| [L9 verdict](L9-04-result.md) | (2), (3), (5) | D3BEFDE71535 |
