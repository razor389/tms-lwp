# L52-02 · Local construction and restart from the actual trace

27 December 2026 · [Card](L52.md) · [Article, edition 10](../review/2026-12-27-publication-10-final/main.tex)

**Conclusion.** Compatible smooth data give an exact smooth graph for
$|t|\le c_* /(1+\|q_*\|_{H^3})$ in the fixed chart, uniformly in the
admissible plane and without a small Sobolev norm. For the longer
interval the only additional inputs here are §12 on a given exact
graph and the conditional integer estimate (9) below. Together they
give $[-1,1]$ under the strict trace hypothesis, with one threshold
for every order. I derived the local argument first with unfiltered
initial data and then checked the projected initialization of L27.
The proof below covers both. This is an independent derivation with
self-tests, pending review of the integrated §13.

## 1. Chart, data and equations

Use [§2](../publication/sections/geometry.tex), eq:chart,
eq:coefficients, eq:slices, eq:connection and eq:solved. For
$|p|\le A_1$, $Q_p\ge q_1>0$, set $y=C_pX=(t,x)$,
$t=n_p\tau$, $x=D_p(z+\beta_p\tau)$,
$\phi=c_0+p\cdot X+F(C_pX)$ and $P(v)=p+C_p^Tv$. For physical
perturbation data $f_0,f_1$ at zero the required chart traces are
$$
 F_0=f_0\circ D_p^{-1},\qquad
 F_1=n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0)\circ D_p^{-1},
 \qquad q_*=(F_1,\partial_x F_0).
$$
Take real smooth $F_0,F_1$, $q_*\in H^\infty$. No integrability
of $F_0$ is assumed. Norms use positive component lengths and
$dt,dx$. Constants allow only $A_1,q_1$, fixed profiles and indicated
orders unless specified.

The chart flux $\mathcal P(v)=C_p a_v m^{-1}P(v)$ has differential
$a_v H_v$. Thus for $q=dF$ the physical divergence equation is
equivalent to $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$.
Using the mixed derivative equations gives
$$
 \begin{aligned}
 \partial_tq&=A^i(q)\partial_i q,\qquad
 A^i(v)=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{ij}/H_v^{00}\\
 \delta_l^i&0
 \end{pmatrix},\\
 \mathsf S(v)&=\operatorname{diag}(-H_v^{00},(H_v^{lj})),\qquad
 \mathsf S A^i=
 \begin{pmatrix}2H_v^{0i}&H_v^{ij}\\H_v^{li}&0\end{pmatrix}.
 \end{aligned}                                                     \tag{1}
$$
Choose $0<\kappa<1$ uniformly so on $|v|\le\kappa$ the coefficients
extend smoothly to a neighborhood, $Q(P(v))\ge3Q_p/4$ and
$I_4/2\le\mathsf S(v)\le2I_4$. This uses $H_0=m^{-1}$ in the
chart. Since $dH_v=-H_v(d\mathbf g_v)H_v$, each of $A^i,\mathsf S,
\mathsf S A^i$ has first differential $O(|p|+|v|)$ there.
The symmetrizer uses $H^{ij}=g^{ij}-n^{-2}\beta_{\rm sh}^i
\beta_{\rm sh}^j$ on a graph with $\partial_t=nT+\beta_{\rm sh}$.
Using $g^{ij}$ alone breaks symmetry at nonzero shift. In physical
coordinates the admissible timelike example $p=(2,2,0,0)$ has
$Q_p=1$ but physical inverse entry $H_{\rm phys}^{11}=-3$.
The chart keeps the physical slices and restores positivity.
The coordinate energy below is integrated in $dx$. The distinct
geometric volume is $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.

## 2. Regularization and energy

Suppose $\|q_*\|_\infty\le\kappa/2$, $M_3=\|q_*\|_{H^3}$.
For $R\ge1$ set $J_R=\chi(-\mathrm i\partial_x/R)$ with the
real even spatial cutoff of eq:blocks. Use
$$
 \partial_t v_R=J_R(A^i(v_R)\partial_i J_Rv_R),\qquad
 v_R(0)=q_*^R,\qquad q_*^R=q_*\ \text{or}\ J_R q_* .                 \tag{2}
$$
For the projected initialization restrict to
$C R^{-3/2}M_3\le\kappa/8$. Indeed the Fourier $L^1$ tail is
bounded by $C(\int_R^\infty \rho^{-4}d\rho)^{1/2}
\|q_*\|_{\dot H^3}$. Either initialization gives
$\|q_*^R\|_\infty\le5\kappa/8$ and
$\|q_*^R\|_{\dot H^m}\lesssim\|q_*\|_{\dot H^m}$, including $m=0$.

For fixed $R$ work on the affine space $q_*^R+Z_R$, where $Z_R$
is the closed real $L^2$ subspace supported in Fourier space on
$|\xi|\le2R$. The right side takes values in $Z_R$. On
$\|v\|_2\le D$, $\|v\|_\infty<\kappa$ it has norm at most $C R D$
and Lipschitz constant at most $C R(1+R^{3/2}D)$ in $L^2$.
Indeed differences lie in $Z_R$ so their suprema cost at most
$C R^{3/2}$ times their $L^2$ norms. Integrating (2) on a small
closed ball of continuous paths around the initial value preserves
the ball and contracts by a factor at most $1/2$ for short times.
Iteration gives existence and uniqueness. A bound on $D$ and a
positive distance to $\kappa$ give a fixed positive continuation
time at this $R$. The increment has bounded frequency and the
initial value is smooth. Differentiating the right side thus gives
smoothness in every Sobolev order, including time derivatives.

Write $v=v_R$, $J=J_R$, $U=\|\partial_xv\|_\infty$,
$V=\|v\|_\infty$, $\delta_v=|p|+V$. For $z=\partial_x^\alpha v$,
$|\alpha|=m$, let $G_\alpha=[\partial_x^\alpha,A^i(v)]\partial_iJv$.
In real $L^2(dx)$, self-adjointness and (1) give the exact identity
$$
 \begin{aligned}
 \partial_t\langle z,\mathsf S z\rangle
 &=\langle z,(\partial_t\mathsf S)z\rangle
    -\langle Jz,\partial_i(\mathsf S A^i)Jz\rangle\\
 &\quad+2\langle[J,\mathsf S]z,A^i\partial_iJz\rangle
      +2\langle J(\mathsf S z),G_\alpha\rangle .
 \end{aligned}                                                     \tag{3}
$$
Spatial exhaustion at radius $D$ costs $C D^{-1}\|Jz\|_2^2$.
The kernels have bounded $L^1$ norm, so (2) gives
$\|\partial_t v\|_\infty\lesssim U$. The derivatives of both
coefficients in the first line cost $C\delta_v U$.

For the outer commutator the kernel formula is
$$
 [J,\mathsf S]z(x)=\int R^3 K(Rh)
  (\mathsf S(v(x-h))-\mathsf S(v(x)))z(x-h)\,dh .
$$
Its first moment and spatial Plancherel give
$$
 \begin{aligned}
 \sum_{l\ge0}\|P_l[J,\mathsf S]z\|_2^2
 &\lesssim R^{-2}(\delta_v U)^2\sum_{j\ge0}\|P_jz\|_2^2,\\
 \|\partial_iJz\|_2^2
 &\lesssim\sum_{\mu_j\le4R}\mu_j^2\|P_jz\|_2^2
 \lesssim R^2\|z\|_2^2 .
 \end{aligned}                                                     \tag{4}
$$
In the first line reconstruct $z=\sum_jP_jz$ before taking the
translated $L^2$ norm, using finite overlap. The output sum includes
the ball and all products returning from above $R$. There is no
triangle sum over input bands. The second line retains the whole
transition region $R<|\xi|<2R$. This proves the required cancellation
of the two powers in (3).

For completeness, for $b\ge1$ integral and $w\in H^\infty$,
$$
 Y_j=\|\partial_x^j w\|_{2b/j}\lesssim_b
 \|w\|_\infty^{1-j/b}\|\partial_x^b w\|_2^{j/b},
 \qquad 0\le j\le b,\qquad Y_0=\|w\|_\infty.                     \tag{5}
$$
For $0<j<b$ integrate one derivative by parts in the $2b/j$ power
of the tensor norm and apply Hölder to the orders $j-1,j+1$
and the remaining power at $j$. This gives
$Y_j^2\le C_bY_{j-1}Y_{j+1}$. Interpolate the convex sequence
$\log Y_j-j(b-j)\log C_b/2$ between its endpoints. Vanishing
norms imply $w=0$ by Plancherel. Smooth spatial truncation
justifies the integration by parts.

For $a=A^i,\mathsf S,\mathsf S A^i$, (5) and the chain rule give
$\|\partial_x^m a(v)\|_2\lesssim_m\delta_v\|\partial_x^m v\|_2$
for $m\ge1$. A product of $d\ge2$ positive orders summing to $m$
costs $C_m V^{d-1}\|\partial_x^m v\|_2$ and a single factor uses
the first differential. In $G_\alpha$ the term with $j\ge1$
derivatives on $A^i$ is paired with $m-j+1$ on $Jv$.
Apply (5) to $\partial_x A^i$ and $\partial_x Jv$ at order $m-1$.
The two fractions $(j-1)/(m-1),(m-j)/(m-1)$ add to one, giving
$\|G_\alpha\|_2\lesssim_m\delta_v U\|\partial_x^m v\|_2$.
At $m=1$ use the coefficient derivative in $L^\infty$ directly.
At $m=0$ this term vanishes.

Summing (3) at exactly order $m$ yields
$$
 |E_{m,R}'|\lesssim_m\delta_v U E_{m,R},\qquad
 E_{m,R}=\sum_{|\alpha|=m}\langle z,\mathsf S z\rangle
           \simeq_m\|v\|_{\dot H^m}^2 .                            \tag{6}
$$
Use also the sum over $0\le m\le3$. For $M_3>0$ assume temporarily
$\|v\|_{H^3}\le K_0 M_3$, $V\le7\kappa/8$ from zero in either
direction up to $T_*=c_* /(1+M_3)$. Since
$|\xi|\langle\xi\rangle^{-3}\in L^2(\mathbb R^3)$,
$\int U\,dt\lesssim K_0c_*$ on each segment. Equations (6) and
(2) yield
$$
 \|v(t)\|_{H^3}\le C\exp(CK_0c_*)M_3,\qquad
 V(t)\le5\kappa/8+C K_0 c_* .
$$
Choose $K_0$ large and then $0<c_*\le1/2$ small so the first bound
is at most $K_0M_3/2$ and the second at most $3\kappa/4$.
Continuity and fixed-$R$ continuation give $J_*=[-T_*,T_*]$.
For $M_3=0$ the solution is zero. At every fixed integer order
(6) now gives $\sup_{J_*}\|v_R\|_{\dot H^m}\lesssim_m
\|q_*\|_{\dot H^m}$ with this same $c_*$. No estimate for an
exact graph has been applied to (2).

## 3. Convergence, reconstruction and uniqueness

The spatial curl is preserved, but the mixed defect is
$\partial_t(v_R)_l-\partial_l(v_R)_{\rm t}
=(J_R^2-1)\partial_l(v_R)_{\rm t}$. The full residual satisfies
$$
 \begin{aligned}
 f_R&=\partial_t v-A^i(v)\partial_i v\\
    &=(J-1)(A^i(v)\partial_iJv)+A^i(v)\partial_i(J-1)v,\\
 \|f_R\|_{C(J_*,L^2)}&\lesssim R^{-2} M_3 .
 \end{aligned}                                                     \tag{7}
$$
Indeed $J-1$ maps $\dot H^2$ into $L^2$ at cost $C R^{-2}$.
For the differentiated first product the positive derivative
orders on $v,Jv$ sum to three. Apply (5) with $b=3$,
$\|Jv\|_\infty\lesssim V$ and the uniform order three estimate.
The second term follows by Plancherel.

For two slopes $v,\widetilde v$ in the ball with respective
residuals $f,\widetilde f$ relative to (1), set $h=\widetilde v-v$.
Then
$$
 \partial_t h=A^i(v)\partial_i h+
  \int_0^1 dA^i_{v+\sigma h}[h]\,d\sigma\ \partial_i\widetilde v
   +\widetilde f-f .                                                \tag{8}
$$
For the cutoff slopes or exact ones the $L^\infty$ time derivative
is bounded by $C U(v)$ with $U(v)=\|\partial_xv\|_\infty$.
Use (3) at order zero with no cutoff, symmetrizing at $v$,
and the last two terms in (8) as sources. For
$N_\eta=(\langle h,\mathsf S(v)h\rangle+\eta^2)^{1/2}$ this gives
$$
 |N_\eta'|\le C(U(v)+U(\widetilde v))N_\eta+C\|\widetilde f-f\|_2 .
$$
Integrate in either direction, then let $\eta\downarrow0$.
For two approximations, $D=\min(R,R')$, the initial difference
is bounded by $C D^{-3}M_3$ and the integrated Lipschitz coefficient
is uniformly bounded. Hence
$\|v_R-v_{R'}\|_{C(J_*,L^2)}
 \lesssim(D^{-3}+T_*D^{-2})M_3$.
This suffices without the sharper cutoff comparison of L27.

For each fixed $m$ interpolate with the uniform bound in
$C(J_*,H^{m+1})$ by Fourier Hölder to obtain convergence in
$C(J_*,H^m)$ to a common $q$. The same holds for $J_Rv_R$ by
$\|(1-J_R)Z\|_{H^m}\lesssim R^{-1}\|Z\|_{H^{m+1}}$. In the
products on the right of (2) use one differentiated field in
$L^2$ and convergence of the others uniformly by two further
Sobolev orders. Remove the outer multiplier by the same estimate.
Passing in the time integral yields (1) in every $C(J_*,H^m)$,
including the time row. The next derivative of (2) is
$$
 J_R\big(dA^i_{v_R}[\partial_t v_R]\,\partial_i J_Rv_R
       +A^i(v_R)\partial_i J_R\partial_t v_R\big).
$$
The same argument gives convergence at every fixed number of
time derivatives by induction, with one-sided traces at the faces.
The exact second derivative can now also be written
$\partial_i(A^i A^l\partial_l q)
+dA^i_q[\partial_t q]\partial_iq-dA^i_q[\partial_i q]\partial_t q$.

Set $F(t,x)=F_0(x)+\int_0^t q_{\rm t}(s,x)\,ds$.
By $\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$ and compatibility
at zero, $dF=q$. The first row of (1) gives the trace equation,
hence the physical divergence equation by the flux formula.
This fixes the height itself and both physical traces. The solution
has $\|q\|_\infty\le3\kappa/4$, $Q(P(q))\ge3Q_p/4$ and inherits
all the integer bounds from (6). For $P_0F_0\in L^2$ the height
ball is controlled by $\|P_0 F_0\|_2+
C|t|\sup\|q\|_2$. For $j\ge1$,
$\mu_j\|P_jF\|_2\le2\|P_jq_{\rm sp}\|_2$.

For a timelike $C^2$ competitor on a full slab with perturbation
slope continuous in $H^3$ on compact subintervals, (1) gives a
continuous $L^2$ time derivative while it stays in the ball.
The estimate from (8) with zero residuals gives equality on this
part of their common interval, since the Lipschitz integrals are
finite there. The $3\kappa/4$ margin and $H^3$ continuity preclude
a first exit in either direction. The height integral gives equality
of heights. At any face with $\|q(s_0)\|_\infty\le\kappa/2$ use
the actual $F(s_0),q_{\rm t}(s_0)$ as compatible data and translate
time in the fixed chart. Uniqueness gives agreement on overlaps.
In physical coordinates a recentered chart at $\tau_0$ translates
the normalized spatial argument by $D_p\beta_p\tau_0$ and changes
the affine constant by $p_0\tau_0$. The time lengths in physical
coordinates are the chart lengths divided by $n_p$.

## 4. Interval independent of higher norms

Take as input the [L52](L52.md) conditional integer bound on
a smooth exact graph, $5/3\le r=1+\gamma\le7/4$,
$E\le\varepsilon_{\rm int}$, $s_0\in K\subseteq J$, $|J|\le1$,
with $\varepsilon_{\rm int}$ independent of $m$,
$$
 \sup_K\|q(t)\|_{\dot H^m}\le C_m
 e^{C_m\mathcal I(q,K)}\|q(s_0)\|_{\dot H^m},\qquad m\ge0.         \tag{9}
$$
The energy in (9) differs from (6). In [§3](../publication/sections/energy.tex)
eq:divergence, the multiplier term tests only the symmetric part
of $\mathbf D e_0$ against the stress. In eq:column-source the
curls involve every $\mathbf D_\alpha e_b$, including $\alpha=0$.
The needed full estimate is [§2](../publication/sections/geometry.tex)
eq:transport and eq:frame-control, with the sum
$$
 \sum_j d_j\Lambda_j
 =\sum_{j,k\ge0}2^{-|j-k|/2}
 (\sqrt{\mu_j}d_j)(\sqrt{\mu_k}d_k)\lesssim B^2 .
$$
The time row there uses $\mathsf S_j(A^i(q)\partial_i q)$ on an
exact graph. For $k>j$ the identity
$\mathsf S_j(A^i\partial_iq_k)=\partial_i\mathsf S_j(A^i q_k)
-\mathsf S_j((\partial_i A^i)q_k)$ costs
$C\mu_j(1+\|\partial_xA^i\|_3)d_k$ in supremum, including the ball,
using kernel norms $L^1$ for the derivative and $L^{3/2}$ otherwise.
For $k\le j$ the cost is $C\mu_k d_k$. The spatial $L^3$ derivative
bound follows from $\sum_k\mu_k^{3/2}\|q_k\|_2\lesssim E$ at these
orders. Thus all rows enter the indicated sum. These facts explain
where (9) uses more than the coordinate symmetrizer or a multiplier
deformation estimate alone.

Let $0<\Delta=r-5/3\le1/12$, $\rho=2r-3$ and
$e_{\rm in}=\|q_*\|_{H^r}\le c\sqrt\Delta$.
By $H^{5/3}\subset L^\infty$ start inside the restart radius.
On **every existing closed segment from zero** of length at most
one use [§12](../publication/sections/counting.tex), Proposition 29,
eq:count-result, on the exact solution. Choose $c$ once so
$E\le\varepsilon_{\rm int}$, $\sup\|q\|_\infty\le\kappa/4$
and $\mathcal I\le1$, by $E\le C e_{\rm in}$ and
$\mathcal I\le C(c^2\Delta+c^6)$. Apply (9) with $s_0=0$
at orders zero and three on that whole segment to get
$\sup\|q\|_{H^3}\le C_3M_3$. Every restart now gives length
at least $c_* /(1+C_3M_3)$, increasing $C_3$ to at least one.
A finite number of such steps reaches either closed face at
distance one. All estimates at each step use the original trace
and the extended exact segment. In particular no iteration of
the constant $C_3$ occurs.

On each $I=[0,1],[-1,0]$ and closed subinterval $K\subseteq I$
of length $d>0$, run §12 from zero on $I$ and use (9) on $I$.
Restriction yields
$$
 \begin{aligned}
 E(I)+H_\gamma(I)+W_\gamma(I)&\lesssim e_{\rm in},
     &Q(P(q))&\ge3Q_p/4,\\
 \mathcal I(q,K)&\lesssim d^\rho e_{\rm in}^2+
                   \Delta^{-3}d^{1+6\Delta}e_{\rm in}^6,\\
 \sup_K\|q(t)\|_{\dot H^m}&\lesssim_m\|q_*\|_{\dot H^m}
                \qquad(m=0,1,\dots).
 \end{aligned}                                                     \tag{10}
$$
The $H_\gamma,W_\gamma$ of eq:propagation-norms retain the separate
suprema before the block square sum. This order does not follow
from (9). The sharper uniform quadratic mass bound holds when
$e_{\rm in}\le c\Delta^{3/4}$. The common time and constants of
(10) are uniform for smooth approximations with this strict lower
trace control, using the first threshold for (10) itself.
The local time and the number of restarts can depend on $M_3$.

At $r=5/3$ sections 1–3 above and (9) remain available. If a
different argument keeps $E$ sufficiently small and $\mathcal I\le1$
on existing exact segments, the same restart reasoning applies.
This is the use in [the short comparison](../tex/uniqueness.tex),
eq:path-envelope through eq:path-improve. No extra weighted trace
bound is used for that step. No unconditional common interval at
the unweighted endpoint follows here.

## 5. Downstream comparison and tests

For an exact compatible segment of traces with bounds (10), write
$q=q_\theta$, $\widetilde q=q_{\theta+\delta}$, $h=\widetilde q-q$.
Use (8) with zero residuals. The coefficient of $h$ in its integral
term and its first two spatial derivatives are bounded by a constant
depending on the fixed smooth pair. In fact their $H^5$ bounds,
uniform along the segment by (10), control three spatial derivatives
in $L^\infty$. Equation (1) controls $\partial_t\mathsf S(q)$.
For $|\alpha|\le2$, the source after commuting $\partial_x^\alpha$
through (8) has $L^2$ norm at most $C_{\rm pair}\|h\|_{H^2}$,
since the commutator with the principal term contains a derivative
on the coefficient. The order zero symmetric energy summed on these
derivatives in both directions, followed by (8), yields
$$
 \sup_I(\|h\|_{H^2}+\|\partial_t h\|_2)\le C_{\rm pair}\delta
 \quad\text{when}\quad h(0)=\delta(q_*^1-q_*^0).
$$
For the vertical increment $d v=h$ the divergence of the flux
remainder $\mathcal P(q+h)-\mathcal P(q)-a_q H_qh$ therefore costs
$O_{\rm pair}(\delta^2)$ in $L^1_I(L^2\cap L^{6/5})$. Differentiate
the integral Taylor remainder in **all** coordinates and place one
factor $h$ in $L^\infty$ or $L^3$ against $\partial h$ in $L^2$.
The terms $|h|^2|\partial q|$ use the second $h$ in $L^\infty$.
This changes from the slope system to the forced vertical equation.
See [comparison](../tex/comparison.tex), eq:cmp-solved through
eq:cmp-remainder, and eq:path-pair in the short comparison. The
uniform test restart in eq:cmp-test requires one fixed decrease
of the strict trace threshold using $\sup_I\|q\|_{H^r}\lesssim
e_{\rm in}$, so that there is room for a smooth perturbation at
any observation time. For exact truncated traces in eq:cmp-low
also allow $\max(1,\|\chi\|_\infty)$ on the initial lower norm.
No sharp rates for the cutoff **equation** are used in these steps.

Three checks distinguish the statements.

1. For $F_0=0$, $F_1=A\psi(Rx)$ take a real Schwartz profile with
   Fourier support in opposite compact regions where $0<\chi<1$
   in the transition annulus. At zero the mixed defect in (2)
   has $L^2$ size comparable to $A R^{-1/2}$ for either initialization.
   This realizes the $R^{-2}M_3$ scale and rules out treating (2)
   as a graph. With $A=\eta R^{3/2-r}$ the exact trace has
   $e_{\rm in}\simeq\eta$ but $M_3\simeq\eta R^{3-r}$, so the
   uniform conclusion cannot rely just on the local lower bound
   for time.
2. For a purely temporal plane with $0<|p_0|<1$, write
   $b_*=\ell_0$, $q=(w,a)$ here. On the exact solution,
   $\mathsf S=I+2b_*w\operatorname{diag}(1,0,0,0)+O(|q|^2)$ and
   $\partial_t w=\operatorname{div}a+
   2b_*(a\cdot\partial_x w-w\operatorname{div}a)
   +O(|q|^2|\partial_x q|)$ by (1). Use smooth compact data
   $w=\eta h_1$, $a=\eta\partial_x h_0$ with $h_1$ nonzero
   and $h_0=|x|^2/2$ near its support. For the exact coordinate
   energy $E_1$ at spatial order exactly one, differentiating
   the time block cancels the integral of
   $\sum_i\partial_i w\,a\cdot\partial_x\partial_i w$ after
   spatial integration by parts. The remaining cubic terms give
   $$
    E_1'(0)=4b_*\int
      (\partial_iw\,\partial_i a_l\,\partial_lw
         -|\partial_xw|^2\operatorname{div}a)\,dx+O(\eta^4)
     =-8b_*\eta^3\|\partial_xh_1\|_2^2+O(\eta^4).
   $$
   This violates $|E_1'|\lesssim B^2E_1$ as $\eta\to0$ since
   $B(0)^2E_1(0)=O(\eta^4)$. The graph exists by sections 1–3.
   This test concerns the coordinate energy only.
3. For $F_0=\eta L^{-1/2}\psi(x/L)$ with nonzero low frequency
   Schwartz profile, $F_1=0$, $L\to\infty$, all fixed nonnegative
   slope norms stay bounded whereas $\|P_0F_0\|_2\simeq\eta L$.
   The actual height ball cannot be estimated from these slope
   bounds alone.

**Reconciliation.** [L27 manuscript](../tex/construction.tex),
eq:sm-symmetric, eq:sm-identity, eq:sm-res, eq:sm-height and
eq:sm-common, and [L27 verdict](L27-04-result.md) (1)–(3)
agree for projected data. The radius is called $\kappa$ here to
reserve $r$ for the Sobolev index. The smaller §2 ball gives the
stronger local margin $3Q_p/4$. The proof of convergence above
uses only the integer residual and (8) in place of eq:sm-low and
the sharper real-order cutoff rates. No paper external to the
article inputs was used.

**Remaining gap after (9).** For two smooth exact graphs at one
plane the first uniform comparison still to prove is
$$
 \sup_{[-1,1]}\|q^1-q^0\|_2\ \lesssim\ \|q_*^1-q_*^0\|_2
$$
independently of higher norms. Estimate (8) alone retains a
Lipschitz integral. Passing from the quadratic error on increments
to a uniform estimate needs the forced vertical or normal argument.
The dual estimate, completion and rough uniqueness are separate.
