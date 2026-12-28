# L12-02 · One threshold for smooth continuation and comparison

24 December 2026 · Independent derivation of [L12, item 2](L12.md)
· [Conventions](../notes/notation.md)

**Verdict.** The last two lines of (L12.1) follow with the
same data threshold at every integer order. The threshold can
also cover the real-order tails and the smooth physical ball
comparison of [L9-04 (3)–(5)](L9-04-result.md). I use the
reviewed one-graph propagation of L2 and the one-interval
observations of L6, including the L3–L5 scalar construction
inside that result. I check their parameters below. The
all-order energy itself uses only L0, L1 and a slice sum once
the mass is bounded. The forced Jacobi estimate requires a
finite list of additional observations. No assertion at
$\gamma=2/3$ enters.

Let $a=s-1>5/3$, $r=1+\gamma=\min(a,7/4)$,
$\rho=r-3/2$, $\Delta=\gamma-2/3>0$ and $\vartheta=2\gamma-1$.
Use $|p|\le A_1$, $Q_p\ge q_1>0$ and the slice-preserving chart
$y=C_p X$ renamed $(t,x)$, $P=p+C_p^T q$, $q=dF$,
$\mathbf g=\mathbf g_q$, $H=H_q$, $\Theta=a_q\partial q$.
Use $m$ for the flat metric in contractions and for an integer
in derivative orders. Use positive component norms with $dt,dx$.
All constants allow the plane bounds, fixed cutoffs and the
strict gap. I work first on one closed half interval $J$ from
the initial face of length at most one. On $K\subset J$ closed,
$h=|K|>0$, put
$$
 \begin{aligned}
 \mu_l&=2^l,\qquad q_l=P_lq,\qquad
 b_l(K)=\mu_l\sup_K\|q_l\|_2+
         \sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2,\\
 H_\gamma(K)&=\|(\mu_l^\gamma b_l(K))_l\|_{\ell^2},\quad
 D_j(K)=\sum_l\min(1,\mu_l/\mu_j)b_l(K),\quad
 c_j(K)=\mu_j^\gamma D_j(K),\\
 B(t)^2&=\sum_l\mu_l\|q_l(t)\|_\infty^2,\qquad
 \mathcal I(K)=\int_K B^2\,dt,\qquad
 W_\gamma(J)=\|(\Theta(e_a,e_b))_{ab}\|_{X_\gamma(J)} .
 \end{aligned}
$$
Spatial quantization is by real even Fourier multipliers
$\mathsf S_l=\chi(D_x/\mu_l)$, $D_x=-\mathrm i\partial_x$,
$P_l=\mathsf S_l-\mathsf S_{l-1}$, $\mathsf S_{-1}=0$.
All these sums include the ball. No time projection or
paradifferential evolution is used.

## Local existence before the graph estimates

Write $q_{\rm t}$ for the time component. Exactness and the
minimal trace solve $\partial_tq=\mathsf A^i(q)\partial_iq$,
where at slope $v$
$$
 \mathsf A^i=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{ij}/H_v^{00}\\
 \delta_l^i&0
 \end{pmatrix},\quad
 \mathsf S=\operatorname{diag}(-H_v^{00},(H_v^{lj})),\qquad
 \mathsf S\mathsf A^i=
 \begin{pmatrix}2H_v^{0i}&H_v^{ij}\\H_v^{li}&0\end{pmatrix}.
$$
Since $C_p^TmC_p=m+p\otimes p$, $H_0=m^{-1}$. On one
coefficient ball $|v|\le r_0$ choose $\tfrac12 I\le\mathsf S\le2I$
and $Q(p+C_p^Tv)\ge Q_p/2$, by compactness, also for the enlarged
plane family $Q_p\ge q_1/2$ used later. The spatial block here
comes from the spacetime inverse. In physical coordinates its
eigenvalue along $p_{\rm sp}\ne0$ at the plane is
$(1-p_0^2)/Q_p$, which can be negative even at $Q_p=1$.

For smooth compatible data $v=(F_1,\partial_x F_0)\in H^\infty$,
$\|v\|_\infty\le r_0/2$, set $M_3=\|v\|_{H^3}$,
$J_R=\chi(D_x/R)$, $R\ge1$. Follow [L9-01 (C1)–(C10)](L9-01-construction.md)
with the changed equation
$$
 \partial_t v_R=J_R(\mathsf A^i(v_R)\partial_i J_R v_R),
 \qquad v_R(0)=J_R v .
$$
The vector field on the Fourier ball of radius $2R$ in $L^2$
has Lipschitz constant $C R(1+R^{3/2}D)$ on $\|v_R\|_2\le D$
inside the coefficient ball, by Bernstein. Picard iteration
therefore works for fixed $R$ with an interior margin. The initial
cutoff error in $L^\infty$ is $O(R^{-3/2}M_3)$ by Fourier
Cauchy–Schwarz, so start at $5r_0/8$ or smaller for large $R$.

With $U=\|\partial_xv_R\|_\infty$ the cutoff equation gives
$\|\partial_t v_R\|_\infty\lesssim U$. For $w=\partial_x^\alpha v_R$,
$k=|\alpha|$, coefficients at $v_R$ and $G_\alpha=
[\partial_x^\alpha,\mathsf A^i]\partial_iJ_Rv_R$, one obtains
$$
 \begin{aligned}
 \partial_t\langle w,\mathsf S w\rangle
 &=\langle w,\partial_t\mathsf S\,w\rangle-
   \langle J_Rw,\partial_i(\mathsf S\mathsf A^i)J_Rw\rangle\\
 &\quad+2\langle[J_R,\mathsf S]w,\mathsf A^i\partial_iJ_Rw\rangle
       +2\langle J_R(\mathsf S w),G_\alpha\rangle .
 \end{aligned}                                                    \tag{1}
$$
The worst commutator has kernel
$R^3 K(Rz)(\mathsf S(x-z)-\mathsf S(x))$, $K$ Schwartz.
Its norm costs $CU/R$ by the first absolute moment. The entire
third term is therefore bounded by
$$
 C U\|w\|_2\sum_{\mu_j\le4R}\frac{\mu_j}{R}\|P_jw\|_2
 \lesssim U\|w\|_2^2 .
$$
Split only the differentiated input. The ball costs $1/R$,
the transition annuli cost order one, and higher inputs vanish.
The geometric square sum and finite overlap apply on this slice.
The other factor includes all outputs, even cancellation of
opposite large frequencies back to the ball.

For $k>1$ and $l\ge1$ derivatives on the coefficient in
$G_\alpha$, apply [L9-01 (C5)](L9-01-construction.md) to
$\partial_x\mathsf A^i,\partial_xJ_Rv_R$ at order $k-1$ with
fractions $(l-1)/(k-1),(k-l)/(k-1)$. The inequality
$\|\partial_x^j f\|_{2d/j}\lesssim_d
 \|f\|_\infty^{1-j/d}\|\partial_x^d f\|_2^{j/d}$
follows by integration by parts, giving $Z_j^2\lesssim_d
Z_{j-1}Z_{j+1}$ on these norms, then discrete convexity after
subtracting a multiple of $j(d-j)$ from $\log Z_j$.
The chain rule at total order $k$ with exponents $2k/j$
bounds $\|\partial_x^k\mathsf A^i\|_2\lesssim_k\|\partial_x^kv_R\|_2$
since $\|v_R\|_\infty$ is bounded. This gives
$\|G_\alpha\|_2\lesssim_k U\|\partial_x^k v_R\|_2$,
direct also at $k=1$ and zero at $k=0$.

Sum (1) at orders through three. On $\|v_R\|_{H^3}\le D_* M_3$,
$\|v_R\|_\infty\le7r_0/8$, the two improved bounds on
$|t|\le c_* /(1+M_3)$ are
$C M_3 e^{C D_* c_*}$ and $5r_0/8+C D_* c_*$, since
$U\lesssim\|v_R\|_{H^3}$. Choose $D_*>4C$ and then $c_*>0$
for $D_*M_3/2$ and $3r_0/4$. Zero data are stationary.
Continuation for fixed $R$ covers this closed interval. Now
(1) gives all fixed-order bounds relative to their own initial
norms, uniformly in $R$.

The spatial curl stays zero but
$\partial_t(v_R)_i-\partial_i(v_R)_{\rm t}
=\partial_i(J_R^2-I)(v_R)_{\rm t}$. The full system residual
$$
 f_R=(J_R-I)(\mathsf A^i(v_R)\partial_iJ_R v_R)
       +\mathsf A^i(v_R)\partial_i(J_R-I)v_R
$$
costs $C R^{-2}M_3$ in $C_tL^2$. Use two derivatives on the
whole first product and the above inequality with $d=3$,
positive orders totaling three. The difference of two cutoff
solutions obeys the uncut symmetric energy at order zero
with source $f_R-f_{R'}$ and a zeroth-order term bounded by
$CU_{R'}|v_R-v_{R'}|$. Its Gronwall coefficient integrates to
$O(1)$ on this local interval. Hence convergence in $C_tL^2$,
then by interpolation in every fixed $C_tH^k$ for these smooth
data. Pass in the equation and recover all time derivatives by
the solved rows. The limiting $F=F_0+\int_0^t q_{\rm t}$ satisfies
$dF=q$ and the physical divergence equation. The same difference
energy with zero residual gives smooth uniqueness within the
ball. Only now use the exact graph estimates.

## The common smallness choices

Let $E=\sup_J\|q(t)\|_{H^r}$, $e=\|v\|_{H^r}$. Temporarily
take $E\le\varepsilon$, $\mathcal I(J)\le1$ on the smooth
interval of existence. Here and below $E$ may also be used on
any shorter interval. Fix the L6 constants for $C_0=2$, output
$P_j$, ordinary observation $dt$ and the following reciprocal
time exponents $\alpha=1/p_t$, $1/p_x=1/2-\alpha$.

| Use | $\alpha$ | $p_x$ |
|---|---|---|
| Mass of $\mu_j q_j$ | $1/2$ | $\infty$ |
| L6 interpolation for graph fields | $1/3$ | $6$ |
| Two factors of $\Theta,\partial q,\mu_j q$ | $7/28,8/28,9/28$ | $4,14/3,28/5$ |
| $dZ$ or the higher one-form | $11/28,12/28,13/28$ | $28/3,14,28$ |

For the two graph factors $p_t>3$. Use the spatial $L^2$
bound of [L6-04 (18)](L6-04-result.md) and its $L^3_tL^6_x$
bound with interpolation weight $3\alpha$, integrating the
third power of the latter. This avoids the invalid use of
L6-04 (17) at $p_x<6$. For the last row $p_t>2$ throughout,
and L6-04 (1) directly covers arbitrary locally $C^1$ one-forms
with finite $\mathcal E_K(G)=\sup_K\|G\|_2+
\|(\mathbf D^\nu G_\nu,dG)\|_{L^1_KL^2_x}$. All profiles
needed from L6 are fixed independently of derivative order.

In [L6-04 (13)–(15)](L6-04-result.md) take the maximum of the
band-independent constants in this finite list. Choose the
number of internal source pieces, then the data band
$[a_0\lambda,b_1\lambda]$, then a smooth input plateau, then the
slope and optical thresholds. In particular require the error
in [L4-04 (8)](L4-04-result.md) below $a_0^2$ to use (10)
at any curl-selected time, paying also its five-row complement
and (9). Use both signs with one anchor, full angular input
and the ordinary norms from [L5-04 (7)–(9)](L5-04-result.md).
Only same-sign products use decay. These cuts keep the same
two phases. Across changes of anchor sum the observations of
the given form or graph.

Here is a direct count avoiding any additional trace weight.
For $X=\mathcal I(K)\le1$ and $\lambda=\mu_j\ge2$, round
$(\lambda^2 X/h)^{1/3}$ down dyadically, clamped to $1\le M\le\lambda$
with $M=1$ at zero. Set $\Lambda_k=\sum_l\min(M,\mu_l)\|q_l\|_\infty$,
$M=2^k$, $\mathcal J_k(I)=\int_I\Lambda_k^2/M$.
The convolution kernel $2^{-|k-l|/2}$ on
$\sqrt{\mu_l}\|q_l\|_\infty$ gives $\mathcal J_k(K)\lesssim X$.
Cut $K$ by small fixed increments of
$$
 U(I)+V(I)+\mathcal I(I),\qquad
 U(I)=M^2|I|/\lambda,\qquad V(I)=(\lambda/M)\mathcal J_k(I).
$$
Thus $M(1+M|I|)/\lambda\le2$ and $D^2=U(I)V(I)$.
For [L3-04 (1)–(2)](L3-04-result.md) take $A^0=\Lambda_k$
and a common interior $t_*$ with $|I|\Lambda_k(t_*)^2\le
2M\mathcal J_k(I)$. These are precisely the L4–L6 budgets.
At the bottom clamp $U(K)+V(K)\lesssim h/\lambda$, at the
top $\lesssim X$, and in the interior both cost at most
$C(\lambda h)^{1/3}X^{2/3}$. Hence
$$
 N_j\lesssim 1+(\lambda h)^{1/3} X^{2/3}.                       \tag{2}
$$
No supremum over intervals was used to choose a common grid.

On each piece take $D_j(K)$ or $\mathcal E_K(G)$ in place
of the smaller input. Adding $1/\alpha$ powers of the observed
output costs $\lambda^{2\alpha}\min(N_j,\lambda h)^\alpha$
per unit input. Thus for the listed $2<p_t<\infty$,
$Y_\alpha=L^{1/\alpha}_KL^{1/(1/2-\alpha)}_x$, put
$$
 L_j(\alpha)=h^{\alpha/3}\min(1,(\lambda h)^{2\alpha/3})
                        \lambda^{7\alpha/3}.
$$
Then [L7-04 (3),(6)](L7-04-result.md) gives
$$
 \|P_j U_j\|_{Y_\alpha}\lesssim L_j(\alpha)\lambda^{-\gamma}c_j(K),
 \qquad
 \|P_jG\|_{Y_\alpha}\lesssim L_j(\alpha)\mathcal E_K(G)          \tag{3}
$$
for graph entries $U_j=\Theta,\partial q,\lambda q$, also at
$j=0$ by Bernstein, $L_0(\alpha)=h^\alpha$. For $p_t=2$
instead use [L6-04 (19)](L6-04-result.md). By (2) its squared
cost for $\lambda^{1/2}q_j$ is at most
$$
 C\lambda^{-\vartheta}c_j(K)^2
 \log(1+\lambda h)\big(1+(\lambda h)^{1/3}X^{2/3}\big).
$$
The first part costs $Ch^\vartheta c_j^2$. For the other,
$\lambda^{1/3-\vartheta}\log(1+\lambda h)\lesssim
(1+j)2^{-2\Delta j}\lesssim_\Delta1$. The ball costs $Ch b_0^2$.
The kernel from $\mu_l^\gamma b_l(K)$ to $c_j(K)$ decays
with rates $1-\gamma,\gamma$ on either side by
[L0-04 (8)](L0-04-result.md). Hence $\|c(K)\|_2\lesssim H_\gamma(J)$.
Use [L2-04 (1),(9)–(10)](L2-04-result.md) unweighted on $J$
from the data face, on this exact graph with $E$ small and
mass at most one, to obtain $E\lesssim H_\gamma(J)$ and
$H_\gamma(J)+W_\gamma(J)\lesssim e$. Thus
$$
 X\le C h^\vartheta e^2+C_\Delta h^{1/3}X^{2/3}e^2
 \le X/2+C h^\vartheta e^2+C'_\Delta h e^6 .                    \tag{4}
$$
Choose the data threshold for $E\le\varepsilon/2$ and
$\mathcal I(J)\le1/2$, with $\varepsilon$ below the preceding
requirements, the coefficient and full-frame requirements,
and the Jacobi absorption below. Require also
$\|q\|_\infty<r_0/2$ and $|Q(P)-Q_p|\le q_1/8$ by Sobolev
and compactness. Start at $e,0$ and use continuity on smooth
closed intervals, including the mass by Bernstein and the
smooth higher norms. Both bounds improve strictly. This
argument works for either time direction and all $K$ at once.
Only the graph interval from the original face is bootstrapped.

## Full connection and higher-order energy

The multiplier needs $\mathbf D_{(\alpha}(e_0)_{\beta)}$,
whereas the form equations below need every $\mathbf D_\alpha e_b$.
To check the stronger input let $s_l=\mathsf S_l q$,
$Y_{-1}=I$, $Y_l=(I-U_{s_l}\otimes q_l)Y_{l-1}$.
At $v=s_l$, $v_-=s_{l-1}$ put $\mathsf P=I-U_v\otimes q_l$.
The full derivative $D_{\alpha,l}=\partial_\alpha Y_l+
(U_v\otimes\partial_\alpha v)Y_l$ satisfies
$$
 D_{\alpha,l}=\mathsf P D_{\alpha,l-1}+
 \big(a_{v_-}^2 H_v q_l\otimes\partial_\alpha v_-
        -a_v^2 H_v\partial_\alpha v\otimes q_l\big)Y_{l-1}.
$$
Indeed $U_v-\mathsf P U_{v_-}=a_{v_-}^2H_v q_l$ and
$dU_v[h]=a_v^2H_v h-h(U_v)U_v$ by the projection identities
of [L0-01 (G1),(G6)–(G9)](L0-01-geometry.md). The true time
derivative is $\partial_t s_l=\mathsf S_l(\mathsf A^i(q)\partial_iq)$.
For an input $q_k$ above $l$ move $\partial_i$ outside
$\mathsf S_l(\mathsf A^i q_k)$ and subtract
$\mathsf S_l((\partial_i\mathsf A^i)q_k)$. The second costs
$C\mu_l E\|q_k\|_\infty$ by the $L^{3/2}$ kernel against
$\|\partial_i\mathsf A^i\|_3\lesssim E$. For $k\le l$ pay
$C\mu_k\|q_k\|_\infty$ directly. Thus $\|\partial s_l\|_\infty
\lesssim\Lambda_l$ as in [L0-02 (E3)–(E4)](L0-02-energy.md).
All transition products are bounded by $\exp(C\sum_l\|q_l\|_\infty)$.
The sum in this exponent and $\|\partial q\|_3$ cost $CE$
by (G2)–(G3), since $\rho>0$.

Gram normalization by $(m^{-1}Y_l^T\mathbf g_vY_l)^{-1/2}$
is smooth near the identity. Metricity differentiates its
argument linearly in $D_{\alpha,l}$. Passing to the limit
using smoothness up to the faces gives
$$
 \|e-I\|_\infty\lesssim E,\qquad
 \|\mathbf D e\|_\infty\lesssim\sum_l\|q_l\|_\infty\Lambda_l
       \lesssim B^2,\qquad \|\mathbf D e\|_3\lesssim E^2 .       \tag{5}
$$
The middle bound uses the same convolution as (2). The last
uses $\sup_l\|\partial s_l\|_3\lesssim E$ in the recurrence.
For a real one-form $G$, let $\mathcal LG=(f,\Omega)=
(\mathbf D^\alpha G_\alpha,dG)$ and
$S=G\otimes G-\mathbf g H(G,G)/2$, $\mathfrak j^\alpha=
-S^\alpha{}_\beta e_0^\beta$. Direct differentiation yields
$$
 \begin{aligned}
 \partial_\alpha(\varrho_q\mathfrak j^\alpha)&=
 -\varrho_q\{fG(e_0)+G^\alpha e_0^\beta\Omega_{\alpha\beta}
                       +S^{\alpha\beta}\mathbf D_\alpha(e_0)_\beta\},\\
 \varrho_q\mathfrak j^0\,dx&=S(T,e_0)d\mu_g\simeq |G|^2dx,
 \quad T=-nHdt,\quad \partial_t=nT+\beta_{\rm sh},\quad
 dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g .
 \end{aligned}                                                   \tag{6}
$$
Here $\varrho_q a_q=Q_p^{-1/2}$. Coercivity follows by writing
$e_0=\tau T+V$, $\tau-|V|_g=1/(\tau+|V|_g)\gtrsim1$.
The spatial cutoff flux at radius $R$ costs
$O(R^{-1}\int_K\|G\|_2^2dt)$ for the smooth finite-energy fields
used here. This verifies [L1-01 (C1)–(C5)](L1-01-current.md)
in the two applications below.

For $m\ge2$ let $V_i=\mathbf D^{i-1}\Theta$, $W=V_{m-1}$,
$G_{A,\nu}=(\mathbf D_\nu W)(e_{a_1},\ldots,e_{a_m})$, using
all ordered frame lists $A$. Keep the outermost derivative
free. The trace and curl on the tensor, before terms in which
a frame column is differentiated, are $\square_{\mathbf g}W$
and $\mathscr R_{\mu\nu}W$, respectively. Here
$(\mathscr R_{\mu\nu}U)_I=-\sum_b\mathbf R^\sigma{}_{i_b\mu\nu}
U_{I[b\mapsto\sigma]}$. For the lowest order, Codazzi,
minimality and Gauss give
$$
 \square_{\mathbf g}\Theta_{\alpha\beta}
   =H^{\mu\nu}(\mathscr R_{\mu\alpha}\Theta)_{\nu\beta}
   =-(\Theta:\Theta)\Theta_{\alpha\beta}.
$$
The first slot gives $-\Theta H\Theta H\Theta$ from
$\mathbf{Ric}=-\Theta H\Theta$ and the second gives its
opposite plus the trace term. The contraction
$\Theta:\Theta=\operatorname{tr}(H\Theta H\Theta)$ is signed.
Interchanging the two wave derivatives with $\mathbf D_\alpha$
successively gives the full commutator
$$
 \begin{aligned}
 ([\square_{\mathbf g},\mathbf D]U)_{\alpha I}
 &=H^{\mu\nu}\big((\mathscr R_{\mu\alpha}\mathbf D U)_{\nu I}
       +(\mathbf D_\mu(\mathscr R_{\nu\alpha}U))_I\big)\\
 &=\mathbf{Ric}^\sigma{}_\alpha\mathbf D_\sigma U_I+
 H^{\mu\nu}\big((\mathbf D_\mu\mathscr R_{\nu\alpha})U+
                  2\mathscr R_{\nu\alpha}\mathbf D_\mu U\big)_I .
 \end{aligned}                                                   \tag{7}
$$
In the last line the curvature action in parentheses uses $I$
only. The derivative of Gauss acts on both factors. Thus
[L8-04 (3)–(5)](L8-04-result.md) gives by induction
$$
 |\mathcal LG|\lesssim_m B^2|G|
       +\sum_{i+j+k=m+1,\ i,j,k\ge1}|V_i||V_j||V_k|.
$$
This keeps the mixed $\Theta\,\mathbf D\Theta\,\mathbf D\Theta$
terms from order four. For $m=1$ use $G_b=\Theta(\cdot,e_b)$.
Then $dG_b$ contains precisely
$\Theta_{\nu\lambda}\mathbf D_\mu e_b^\lambda-
 \Theta_{\mu\lambda}\mathbf D_\nu e_b^\lambda$ by Codazzi.
The trace has the corresponding full contraction. Merely
estimating the deformation term in (6) misses this cost.

### Quantitative lower bound without shrinking the slope ball

Write $D_m=\|\partial_x^m q\|_2=\|q\|_{\dot H^m}$ using all
ordered spatial derivatives. Frame inversion gives
$\|G\|_2\simeq_m\|V_m\|_2$. Each coordinate term of $V_i$
has the form
$$
 A(q)\prod_b\partial_x^{s_b}q,\qquad s_b\ge1,\quad \sum_b s_b=i.
                                                                    \tag{8}
$$
Indeed $\mathbf\Gamma^\sigma_{\alpha\beta}=U_q^\sigma
\partial_\alpha q_\beta$. Use
$\partial_t\partial_x^\eta q=\partial_x^\eta(\mathsf A^i\partial_iq)$
before each expansion. In particular
$\partial_t^2q=\partial_i(\mathsf A^i\mathsf A^j\partial_jq)
+d\mathsf A^i[\partial_tq]\partial_iq-d\mathsf A^i[\partial_iq]\partial_tq$
as in [L0-04 (3)–(5)](L0-04-result.md). No cutoff trace is
substituted in this row. Applying the interpolation inequality
of (1) to (8) gives
$\|V_m\|_2+\|\partial_x V_{m-1}\|_2\lesssim_m D_m$.
The coefficient of the highest spatial row is $a_q$, but
absorbing the lower products by $C_m E D_m$ would require
order-dependent smallness.

Here is a quantitative form of [L8-04 (8)–(9)](L8-04-result.md).
For $D_m>0$, dilate this slice by $q(x)\mapsto q(\sigma x)$,
$V_i(x)\mapsto\sigma^i V_i(\sigma x)$,
$\sigma=D_m^{-1/(m-3/2)}$, so $D_m=1$. Use only (8), the spatial
connection and the invariant bound
$$
 \|q\|_\infty+\|q\|_{\dot H^{3/2}}+
 \sup_x\int |x-y|^{-2}|\partial_xq(y)|\,dy\lesssim1 .
$$
Before rescaling, use $L^2$ outside the unit ball and
$L^{10/3}$ inside. The latter derivative norm costs
$C\sum_l\mu_l^{8/5}\|q_l\|_2\lesssim E$, since $r-8/5>1/15$.
No small inhomogeneous norm of the rescaled slice is used.
Put $p_i=2m/i$, $d_i=(2m-1/2)/i$ for $i<m$, $p_m=2$.
Then $\|V_i\|_{d_i}\lesssim_m1$ by Bernstein on homogeneous
annuli and (8). Indeed $3/2<i+3/2-3/d_i<m$, allowing geometric
sums below one from $\dot H^{3/2}$ and above one from $\dot H^m$,
and the reciprocals $1/d_i$ add with the derivative orders.

For every center $x$ at least half the directions have
$\int_0^\infty|\partial_xq(x+u\omega)|du\lesssim1$ by polar
integration. On them integrate
$|\partial_\omega V_i|\le C_m(|V_{i+1}|+|\partial_x q||V_i|)$
backwards from distance $s$ by Gronwall. Average over these
directions and $R<s<2R$, enlarge both positive integrals to
the sphere, and apply Young. The kernels are bounded by
$C_m R^{-3}\mathbf1_{|x|\le2R}$ and
$C_m|x|^{-2}\mathbf1_{|x|\le2R}$. For $Y_i=\|V_i\|_{p_i}$ this gives
$$
 Y_i\lesssim_m R^{-u_i}+R^vY_{i+1},\qquad
 u_i=3(1/d_i-1/p_i)>0,\qquad v=1-3/(2m)>0 .
$$
The second kernel uses reciprocal exponent $1-1/(2m)>2/3$.
Optimizing $R=Y_{i+1}^{-1/(u_i+v)}$ gives $Y_i\lesssim_m
Y_{i+1}^{u_i/(u_i+v)}$, also at zero by a limit. If $Y_m\le1$,
each $Y_i\lesssim_m Y_m^\theta$ for
$\theta=\prod_{i=1}^{m-1}(u_i/(u_i+v))>0$. Spatially differentiating
$\partial_i q_\nu=a_q^{-1}(V_1)_{i\nu}$ expresses
$\partial_x^m q$ as products of the $V_i$ of total order $m$,
since each connection or coefficient derivative adds $V_1$.
Hölder at $p_i$ yields $1\lesssim_m Y_m^\theta$.
Undo the scaling, including the trivial cases $Y_m>1$ or
$D_m=0$. Thus
$$
 D_m\simeq_m \|G\|_2,\qquad
 \|W\|_6\lesssim_m\|\partial_x W\|_2\lesssim_m\|G\|_2 .           \tag{9}
$$
Only the constants deteriorate as $m$ increases.

### Summing the commutator on a slice

Extend the annular differences to all $l\in\mathbb Z$, writing
$\dot q_l=\dot P_lq$ and $x_l=\sqrt{\mu_l}\|\dot q_l\|_\infty$.
Then $\sum_l\|\dot q_l\|_\infty\lesssim E$,
$\sum_l x_l^2\lesssim B^2$. Below index one use bounded kernels
on the original blocks 0 and 1 with the factor $\mu_l$ in
the square sum, and Bernstein from $L^2$ with $\mu_l^{3/2}$
in the absolute sum. In any cubic of (7), expansion by (8)
gives $d\ge3$ factors, total positive orders $m+1$. Order the
input indices $k_1\ge\cdots\ge k_d$. Then
$$
 \prod_b\mu_{k_b}^{s_b}\le
 \mu_{k_1}^{m-1}\mu_{k_2}\mu_{k_3}.
$$
Keep one derivative on each of the second and third factors,
move all others to the largest, even below frequency one.
Use $\mu_k^m\|\dot q_k\|_2\lesssim_m D_m$ at $k=k_1$.
Put the rest in $L^\infty$, summing factors after the third
absolutely. The two retained sums each gain $2^{-(k-l)/2}$
after distributing $\mu_k^{-1}$ between them. The entire
$L^2$ bound is
$$
 C_m D_m\sum_{k\in\mathbb Z}
       \left(\sum_{l\le k}2^{-(k-l)/2}x_l\right)^2
 \lesssim_m D_m B^2 .                                           \tag{10}
$$
This pays also for tied, transverse or opposing inputs returning
to low output, without orthogonality of products. It agrees with
[L8-04 (16)](L8-04-result.md) and the distinct pointwise split
[L8-02 (E5)](L8-02-energy.md).

By (5)–(10), $\|\mathcal LG\|_2\lesssim_m B^2\|G\|_2$.
For $m=1$ the column formula and solved time equation give
the same bound and comparison with $D_1$. Sum the face energies
(6) before applying Gronwall to obtain, from any $s_0\in K$,
$$
 \sup_K D_m+\mathcal E_K(G)
 \lesssim_m e^{C_m\mathcal I(K)}D_m(s_0),\qquad m\ge1.            \tag{11}
$$
For $m=0$ use the exact density of [L1-04 (3)](L1-04-result.md).
With $R(q)=\varrho_q-1-m^{-1}(\ell,q)$, the coordinate current
$\delta^\alpha_0 R-q_{\rm t}R_{q_\alpha}$ has zero divergence
by closure and the flux equation, since $d^2 R=\varrho_q a_q^2H$.
Its time density is $|q|^2/(2Q_p)+O(|q|^3)$ and its spatial
flux is quadratic, giving $\sup_K D_0\lesssim D_0(s_0)$
where $D_0$ here denotes the order zero norm.

In particular the exact slope stays bounded in $H^3$ by
$C_3M_3$ with the interior coefficient margin of (4).
If a maximal smooth end were at distance at most one from zero,
restart strictly within $c_* /(2(1+C_3M_3))$ of it, taking
the actual height and slope there. The local uniqueness after
(1) glues across an open overlap. This proves both closed
halves for each smooth datum. The restart distance may depend
on this datum. All exact solutions obtained this way obey
(4), (11) and the timelike margin uniformly relative to their
own initial norms.

## Finite exponents and forced Jacobi energy

Take $Z$ smooth with the $L^6$ representative and
$\mathcal E_K(dZ)<\infty$. In (3) $G=dZ$ has zero curl and
divergence $\square_{\mathbf g} Z$. For $j\ge1$ recover
$P_j Z$ from its spatial gradient against
$\lambda^{-1}(-\mathrm i\zeta_i/|\zeta|^2)$,
$\zeta=\xi/\lambda$, smoothly enlarged on the annulus.
The kernel costs $C\lambda^{-1}$ in $L^1$. For the three
third-slot exponents in the table we get
$$
 \|P_j Z\|_{Y_\alpha}\lesssim\lambda^{-1}L_j(\alpha)\mathcal E_K(dZ).
                                                                    \tag{12}
$$
At $j=0$ use fixed-scale Bernstein from $L^6$ to $p_x>6$.
The slice bound $\|Z\|_6\lesssim\|\partial_x Z\|_2$ follows
by the coordinate-line proof after [M0-09 (2)](M0-09-result.md),
with exterior cutoff cost bounded by the vanishing $L^6$ tail.

For the L8 refinement the same exponents suffice. Write
$w=W(e_A)$, $\partial_i w=G_i+C_i w$ with $C_i$ inserting
$e^{-1}\mathbf D_i e$ in each argument. Invert the projected
gradient as in (12). From (5),(9), per unit $\sup_K\|G\|_2$,
the additional projected term costs
$$
 C_m E^2\lambda^{3\alpha-1}\quad\text{in }L^\infty_KL^{p_x},
 \qquad C_m\mathcal I(K)\lambda^{3\alpha-2}
                       \quad\text{in }L^1_KL^{p_x}.
$$
Indeed spatially use $L^3L^6\to L^2$ and $L^\infty L^6\to L^6$.
For $\lambda h\le1$ multiply the first by $h^\alpha$.
Otherwise interpolation with weight $\alpha$ on the second
gives $\lambda^{2\alpha-1}\le\lambda^{-1}L_j(\alpha)$.
This verifies (12) for $w$ with input $\mathcal E_K(G)$,
using (9) on the ball.

In [L8-04 (12)–(15)](L8-04-result.md) transferring this bound
to $\partial_x^{m-1}q=A(q,e)w+\sum A_s(q)R_s$ uses only
post-projection estimates. Here $R_s$ is a pure product
of at least two positive orders totaling $m-1$ by (8).
For $[P_j,A]f$, $f=w,R_s$, telescope the projection products
in (5). The coefficient increments cost
$C_m\min(1,|y|^{1/2}B)$ at displacement $y$ by summing
$\min(1,\mu_l|y|)\|q_l\|_\infty$. Young from $L^6$, controlled
by (9) or the order-$m$ estimate on $\partial_xR_s$, gives
$C_m\lambda^{3\alpha-1}\min(1,\lambda^{-1/2}B)D_m$ in $L^{p_x}$.
For $P_jR_s$ itself take the highest homogeneous input
$N\gtrsim_m\lambda$ in $L^2$. One other order $b\ge1$ gives
$\sum_{\mu_l\le N}(\mu_l/N)^b\|\dot q_l\|_\infty
\lesssim\min(E,N^{-1/2}B)$. All other sums cost $CE$.
Total order gives $N^{-1}D_m$ before this gain. Sum over $N$
then pay $\lambda^{3\alpha}$ on the output, giving the same
bound. The minimum costs at most
$\min(h^\alpha,\lambda^{-\alpha}\mathcal I(K)^\alpha)$ in
$L^{1/\alpha}_K$. This transfers (12), with the ball again by
$L^6$. All order-dependent inversions act after (3).

For three inputs $j,l,k$ start with reciprocal times
$(8,8,12)/28$, shifting $1/28$ from a largest index to a
smallest with fixed tie breaking, no shift when all equal.
Time reciprocals sum to one, spatial reciprocals to $1/2$.
For either first factor
$\mu_j^{-\Delta}\min(1,(\mu_jh)^{2\alpha/3})\le h^\Delta$
since $2\alpha/3\ge1/6>\Delta$. Drop the last minimum.
The remaining powers before shifting vanish by
$7(2/7)/3=2/3$, $7(3/7)/3=1$. For
$d=\max(j,l,k)-\min(j,l,k)$, spatial then time Hölder on
the whole interval gives
$$
 \|(P_j\Theta)(P_l\Theta)(P_k Z)\|_{L^1_KL^2_x}
 \lesssim h^{1/3+2\Delta}2^{-d/12}c_j(K)c_l(K)\mathcal E_K(dZ).
                                                                    \tag{13}
$$
Each input has already summed its own grids. Summing in $k$
gives $C(1+|j-l|)2^{-|j-l|/12}$. Young on the two square
sequences proves [M0-09 (1)–(3)](M0-09-result.md), including
low outputs. Smooth partial sums converge locally in measure,
and bounded contractions can be taken after multiplication.
For mixed L8 products use (10)'s derivative redistribution
with the largest input in the third slot on $\mathbb Z$.
For $k\le0$ Bernstein bounds $\mu_k^{m-1}\dot q_k$ by
$C_m h^\alpha\mu_k^{3\alpha-1}\sup_K D_m$ in $Y_\alpha$.
The two lower inputs $\mu_k\dot q_k$ use (3) with $c_k$
replaced there by $\mu_k^{1+\gamma}(b_0+b_1)$, square summable.
Extra factors sum in $L^\infty_{t,x}$ by $H_\gamma(K)$.
Equation (11) never requires absorption of $C_m e^2$.

For $\mathcal V=\Theta:\Theta$, $(\square_{\mathbf g}+\mathcal V)Z=F_Z$,
put $P_Z=\||\Theta|^2 Z\|_{L^1_K L^2_x}$,
$A_Z=\sup_K\|dZ\|_2$, $B_Z=\|F_Z\|_{L^1_K L^2_x}$.
By (13) and (6), from any $s_0\in K$,
$$
 P_Z\lesssim h^\vartheta H_\gamma(K)^2(A_Z+B_Z+P_Z),\qquad
 A_Z\lesssim\|dZ(s_0)\|_2+B_Z+P_Z .
$$
Integrate the regularized square root of the face energy
using $\mathcal I(K)\le1$. On the temporary bounds of (4),
L2 from a face of $K$ gives $H_\gamma(K)\lesssim\varepsilon$.
Choose $\varepsilon$ for absorption after substitution,
giving the part of [M0-09 (4)](M0-09-result.md) needed here,
$$
 A_Z+P_Z\lesssim\|dZ(s_0)\|_2+B_Z .                              \tag{14}
$$
This estimates a given solution with no independent small
bound for $\mathcal V$ in $L^1_tL^3_x$.

## Finite increments on one plane

Fix smooth compatible $v^0,v^1$ in the data ball. The straight
segment including initial heights stays small by convexity of
the slope norm. For exact evolutions $q^\theta$,
$0\le\theta<\theta+\delta\le1$, write $q=q^\theta$ and
$z=q^{\theta+\delta}-q=dV$. The exact system gives
$$
 \partial_t z=\mathsf A^i(q)\partial_i z+
 \left(\int_0^1 d\mathsf A^i_{q+\tau z}[z]\,d\tau\right)
                   \partial_i(q+z).
$$
Bounds (11) through order five give uniform $C^2_x$ bounds
on the principal and zeroth-order matrices for this pair,
and $\partial_t\mathsf S(q)$ is bounded by the solved row.
Commuting up to two spatial derivatives leaves at most two
derivatives of $z$ in each commutator. Energy (1) without
cutoffs and substitution in the system give
$$
 \|z\|_{C_tH^2}+\|\partial_t z\|_{C_tL^2}\le C_{\rm pair}\delta .
                                                                    \tag{15}
$$
Here $C_{\rm pair}$ may depend on the two high trace norms,
uniformly in $\theta,\delta$.

Take $V(0)$ in $L^6$ by subtracting one fixed vertical constant.
On $1/N<|\xi|<N$ invert the curl-free gradient by
$-\mathrm i\xi\cdot\widehat z_{\rm sp}/|\xi|^2$. The gradients
converge in $L^2$, so the primitives are Cauchy in $L^6$.
Their limit differs from the given initial increment by a
constant. Integrate $z_{\rm t}$ in $H^1$ to retain this
representative. Set $Z=a_q V$. The solved time row and (G3)
give $\|d(a_q^{\pm1})\|_3\lesssim(|p|+E)E$.
Applying Sobolev and the product rule to both $Z=a_q V$
and $V=a_q^{-1}Z$ gives
$$
 \|dZ(t)\|_2\simeq\|z(t)\|_2 .                                   \tag{16}
$$
A pure vertical translation gives $Z=C a_q$ outside $L^6$
for $C\ne0$ and can have $dZ\ne0$ at $z=0$ without this choice.

For $\mathcal P(v)=C_p a_v m^{-1}(p+C_p^Tv)$ the rank-one
inverse gives $d\mathcal P_v=a_v H_v$. Differentiating $U_q$
gives $\mathbf D_\alpha U_q^\beta=a_q\Theta_\alpha{}^\beta$
and $\partial_\alpha a_q=-\Theta_{\alpha\beta}U_q^\beta$.
Thus Codazzi and minimality imply
$(\square_{\mathbf g}+\mathcal V)a_q=0$.
For $\mathcal R=\mathcal P(q+z)-\mathcal P(q)-a_qH_qz$,
$$
 \begin{aligned}
 (\square_{\mathbf g}+\mathcal V)Z
 &=\frac1{\varrho_q a_q}
   \partial_\alpha(\varrho_q a_q^2 H_q^{\alpha\beta}\partial_\beta V)\\
 &=\partial_\alpha(a_qH_q^{\alpha\beta} z_\beta)
 =-\partial_\alpha\mathcal R^\alpha .
 \end{aligned}                                                   \tag{17}
$$
This uses both exact flux equations and
$\varrho_q a_q=Q_p^{-1/2}$. With scalar momenta
$\pi_W=-\varrho_q H^{0\beta}\partial_\beta W$,
the vertical momentum is $a_q\pi_Z-Z\pi_{a_q}$.

Taylor's formula differentiated in all directions gives
$|\partial\mathcal R|\lesssim|z||\partial z|+
 |z|^2(|\partial q|+|\partial z|)$. By (15) and
$H^2\subset L^\infty$, $B_Z\le C_{\rm pair}\delta^2$.
Before applying (14), (16) gives finite energy, $Z\in L^\infty_tL^6$,
and smoothness gives $\|\mathcal V\|_{L^\infty_tL^3}<\infty$
with a pair-dependent bound. Thus $\square_{\mathbf g}Z\in L^1_tL^2$.
Apply (14) from zero on each half, then (16), obtaining
$$
 \sup_{[-1,1]}\|z\|_2\le C\delta\|v^1-v^0\|_2+C_{\rm pair}\delta^2 .
$$
For each fixed smooth pair sum $N$ increments of size $1/N$
before taking $N\to\infty$. The second cost $C_{\rm pair}/N$
vanishes. This proves the final line of (L12.1) without
differentiating the flow or choosing a common mesh across pairs.

## Smooth inputs for completion and comparison on balls

For $a>0$ choose integer $m>a$. Compare to the exact solution
from $\mathsf S_jv$, compatible by spatial convolution. Decrease
the data threshold by $\max(1,\|\chi\|_\infty)$ to include it.
For $j\ge1$ the last line of (L12.1) on the difference and
(11) on the smoother solution give with $d_l=\mu_l^a\|P_lv\|_2$
$$
 \mu_j^a\sup_{[-1,1]}\|P_jq\|_2\lesssim_m
 \sum_{l>j}2^{-a(l-j)}d_l+\sum_{l\le j}2^{-(m-a)(j-l)}d_l .
                                                                    \tag{18}
$$
Indeed telescope both tails on the input. At $j=0$ use the
order zero estimate and $\|v\|_2\le\sum_l2^{-al}d_l$.
Young gives $X_a$ and uniform vanishing tails for convergent
data. This places the time supremum inside each block.
No $X_0$ bound follows. At order $r$, the argument after
[L0-04 (9)](L0-04-result.md) also gives derivative tails.
Telescope $\mathsf A^i(s_l)\partial_i s_l$ at each time.
Its increment in $L^2$ plus $\mu_l^{-1}$ times its spatial
derivative costs $C\mu_l\|q_l\|_2$ by Leibniz and
$\|\partial_x^j s_l\|_\infty\lesssim_j E\mu_l^j$ for $j=1,2$.
Thus $\mu_j^\gamma b_j$ inherits the two geometric rates of
$c_j$ applied to the slope sequence. Restricting (4)'s sum to
$j\ge L$ and using $X\lesssim h^\vartheta e^2$ now gives
$$
 h^{-\vartheta}\sum_{j\ge L}\mu_j\|q_j\|_{L^2_KL^\infty}^2
 \lesssim_\Delta(1+h^{(1-\vartheta)/3}e^{4/3})
                        \|c_{\ge L}(J)\|_2^2 .
$$
Thus even nested intervals retain the time power without
raising the optical weight. Split at zero if needed.

Use physical $X=(\tau,z)$, $(t,x)=(n_p\tau,D_p(z+\beta_p\tau))$.
Then $0<c\le n_p\le1$, $dx=\det D_p\,dz$ and
$q^{\rm in}=(n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0),
D_p^{-T}\partial_z f_0)\circ D_p^{-1}$.
Translations preserve spatial norms and annuli meet only
boundedly many transformed neighbors, including the ball.
Thus on physical $[-1,1]$ the perturbation slope $P-p$
is small in $H^r$ on every face by (4) and the charts.
All these constants are uniform on the enlarged family.
Choose $\delta_*>0$ such that original planes within $\delta_*$
have their full segment in that family by the uniform bound
on $dQ$. Reserve a fixed factor in the original threshold so
that all such traces in physical coordinates, converted back
to any chart for their own perturbation, fit within half
the comparison threshold. Also keep physical perturbation
suprema below $\delta_*/4$. A further fixed reduction gives
room for one extra smooth restart as in
[L10-02 (5)–(7)](L10-02-local.md). These are finitely many
reductions involving only the lower order.

For $W=\phi^1-\phi^0$ on a compact physical cone the exact
harmonic equations give
$\square_{\mathbf g_0}W=(\mathbf g_0^{-1}-\mathbf g_1^{-1})
^{\alpha\beta}\partial_{\alpha\beta}\phi^1=O_{\rm cone}(|d_XW|)$
by the inverse difference. Use (6) for $d_XW$ with multiplier
$T$ of $\mathbf g_0$. The current is future causal or zero
since its orthonormal time component dominates
$|TW||\nabla W|_g$, hence causal also for the flat metric.
On $B_{R-u}$ at $\tau_0\pm u$ the side term is
$-\sqrt{Q(P^0)}(\mathfrak j^0\pm\omega\cdot\mathfrak j^{\rm sp})\le0$
per Euclidean area. The interior cost, including $\mathbf D T$,
is cone-dependent. Gronwall proves agreement for matching
base slopes and arbitrary height constants.

For $d=|\tau-\tau_0|\le1$, $d<R$, planes separated by at
least $\delta_*$ have slope difference comparable to the
plane difference on both slices. Use volume monotonicity.
For nearer planes interpolate the physical height and velocity
at $\tau_0$ before normalization. Relative to the interpolated
planes the perturbations are convex combinations in physical
coordinates. On $B_R$ extend $W(\tau_0)$ minus its ball average
and $\partial_\tau W(\tau_0)$ to compact smooth $V_*,w_*$ with
$$
 \|(\partial_z V_*,w_*)\|_2\le
 C\|d_XW(\tau_0)\|_{L^2(B_R)}+\eta,\qquad \eta>0 .
$$
As in [L9-02 (8)](L9-02-comparison.md), reflect radii
$s\mapsto2R-s$ up to $3R/2$ with bounded Jacobians. The
cutoff derivative $O(1/R)$ is paid by ball Poincaré after
centering. Blend into the true exterior values on a thin
collar of width $\epsilon$ where their difference from the
reflection is $O_{W,R}(\epsilon)$. The gradient change tends
to zero in $L^2$. Simply cut off the velocity on that collar.

For each fixed extension use a sufficiently fine outer mesh
$1/N$ so its $1/N$ multiple fits the spare margin at every
intermediate plane. Compare each graph to this perturbation
on its own plane by the already uniform estimate. Smooth
cone agreement identifies the perturbed slopes with those
of the next graph on the final ball. Sum the $N$ bounds,
then send $\eta\downarrow0$. This gives
$$
 \|d_XW(\tau)\|_{L^2(B_{R-d})}\lesssim
                \|d_XW(\tau_0)\|_{L^2(B_R)} .
$$
For $1<d\le2$ use two steps with the radii reduced by elapsed
time. Integration on the final ball gives the height difference
increment with factor $d$. No rough uniqueness is used.

## Stress tests and scope

* **Short packets.** On a plane, normalize a Fourier input
  in $L^2_\xi$ constant on a subannulus at $\lambda$ and cap
  of radius $\theta=c\min(1,(\lambda h)^{-1/2})$.
  Its volume is comparable to $\lambda^3\theta^2$. On a tube
  of longitudinal width $c'/\lambda$ and transverse width
  $c'/(\lambda\theta)$ around the center ray for either sign,
  the phase variation after modulation to the first face is
  $O(c'+\lambda h\theta^2)$. Thus the scalar row has size
  $\gtrsim\lambda^{3/2}\theta$ and $Y_\alpha$ norm at least
  $c_\alpha\lambda^{2\alpha}\min(1,(\lambda h)^\alpha)$.
  This tests the single-piece powers of (3).

* **All tilts and concentration.** Fix a plane. Take compact
  smooth unit-scale height and velocity $(Ag,Af)$ with
  $f(0)=1$, $\nabla f(0)=v_*$, $\nabla g(0)=0$,
  $\partial_x^2g(0)=b_* I$. Compare to the plane in (17).
  At this point $-1/H^{00}=1-2\ell_0 A-(1-|\ell_{\rm sp}|^2)A^2$
  and $H^{0i}/H^{00}=-A\ell_i$. With $a_0=Q_p^{-1/2}$ the
  solved equation gives exactly
  $$
    -\partial_\alpha\mathcal R^\alpha
    =a_0\big[(6\ell_0 b_*-2\ell_{\rm sp}\cdot v_*)A^2
              +(3-2|\ell_{\rm sp}|^2)b_*A^3\big].
  $$
  Choose $b_*=1,v_*=0$ for temporal tilt or the horizontal
  plane and $b_*=0,v_*=\ell_{\rm sp}$ for pure spatial tilt.
  The leading order is $A^d$ with $d=2$ off the horizontal
  plane and $d=3$ on it. On a fixed short time-space box
  the same lower bound persists for small $A$. Indeed (1)
  for the exact unit-scale solutions controls all fixed
  derivatives of the slope by $C_k A$, and the Taylor flux
  at zero starts at degree $d$, so the error's first derivatives
  are $O(A^d)$. Dilate $F\mapsto\lambda^{-1}F(\lambda t,\lambda x)$,
  $A=\epsilon\lambda^{-\rho}$. The $H^r$ data size is comparable
  to $\epsilon$, the $H^3$ size grows as $\epsilon\lambda^{3-r}$,
  and the ratio of the $L^1_{[0,c/\lambda]}L^2$ Taylor cost
  to the squared $L^2$ trace distance is at least
  $c_p A^{d-2}\lambda^{3/2}\to\infty$. This extends
  [L9-03 (R8)–(R9)](L9-03-audit.md). It refutes a uniform
  quadratic cost in that distance, leaving (15) intact.

  On the same unit-scale graph the signed contraction at the
  center is $a_0^2(12b_*^2-2|v_*|^2)A^2+O(A^3)$.
  Change its initial height by $A\psi$ with $\psi$ smooth
  compact and one near the center, keeping velocity fixed.
  On a smaller fixed box the increment is exactly $A$ by
  cone agreement and the contraction has magnitude $\gtrsim_p A^2$.
  After the same dilation the Jacobi product costs at least
  $c_p A^3\lambda^{-3/2}$ in $L^1L^2$, matching (13) after
  summation since $\mathcal E_K(dZ)\lesssim A\lambda^{-3/2}$
  by the smooth unit-scale bounds and
  $h^\vartheta H_\gamma(K)^2\lesssim A^2$ for $h=c/\lambda$.
  Both increments use the $L^6$ representative.

* **Thin collar.** Even constant velocity difference on the
  unit ball requires $L^2$ gradient at least
  $c|\Delta v|/\sqrt\epsilon$ if cut to zero by radius
  $1+\epsilon$, by Cauchy–Schwarz on every radius. Thus the
  collar cannot be sent to zero at fixed outer mesh. Uniform
  comparison survives because its inner mesh limit has
  already removed every pair-dependent constant.

I find no unsupported implication in item 2 with the reviewed
L2 and L6 inputs. The manuscript should keep the distinction
between (5) and the multiplier deformation, the homogeneous
lower bound (9), the order of both mesh limits, and the
separate check of scalar trace leakage in L6. This calculation
does not independently reprove the scalar parametrix or the
rough competitor argument. The common exact interval and all
stated tame constants survive smooth approximation. The local
cutoff interval, preliminary Taylor constants and exterior
extension norms need no such uniformity.

## Versions checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L12.md) | (L12.1)–(L12.2), items 2 and 4 | 2B72244F02A4 |
| [Notation](../notes/notation.md) | Chart, measure, blocks | F19C3033D2F3 |
| [Frame](L0-01-geometry.md) | (G1)–(G10) | C4F7A45D3F07 |
| [Time derivatives](L0-02-energy.md) | (E3)–(E7) | 69B891CCC577 |
| [Connection](L0-04-result.md) | (1)–(6), (8), after (9) | D3AA92EC7352 |
| [Current](L1-01-current.md) | (C1)–(C6), (C8)–(C10) | 5E965E162F25 |
| [Slope density](L1-04-result.md) | (1)–(3) | C6F2E0B6C6CA |
| [Propagation](L2-04-result.md) | (1), (9)–(10) | D13B131FD99B |
| [Coarse budget](L3-04-result.md) | (1)–(2), choice zero | 47582C77F0D3 |
| [Trace](L4-04-result.md) | (1)–(2), (8)–(10) | 490EEDC2A1A4 |
| [Scalar observations](L5-04-result.md) | (1), (6)–(9), cap test | 4EC3D07D5F48 |
| [Transfer](L6-04-result.md) | (1)–(2), (10), (13)–(19) | 314073B00788 |
| [Count](L7-04-result.md) | (2)–(8) | 8BC8E2A85622 |
| [Jacobi](M0-09-result.md) | (1)–(4), conversion | 7400816B4E6F |
| [Higher current](L8-02-energy.md) | (E5)–(E18) | 413ECB262857 |
| [Higher orders](L8-04-result.md) | (1)–(18) | 0100205AC34C |
| [Construction](L9-01-construction.md) | (C1)–(C11) | 97745D9A1C3D |
| [Comparison](L9-02-comparison.md) | (1)–(8), cone and extension | 1EE5B2996E5D |
| [Prior stress test](L9-03-audit.md) | (R6)–(R11) | 27CBEF976556 |
| [Smooth results](L9-04-result.md) | (1)–(5) | D3BEFDE71535 |
| [Mass tail use](L10-01-flow.md) | (F7)–(F9) | 03AA9362976A |
| [Moving time use](L10-02-local.md) | (5)–(7) | A57325F849BB |
| [Completion statement](L10-04-result.md) | (1)–(4) | C771BAF60631 |
