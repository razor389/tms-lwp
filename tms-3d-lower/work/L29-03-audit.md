# L29-03 · Independent review of smooth comparison and the sum over outputs

25 December 2026 · [Card](L29.md) · [Manuscript](../tex/comparison.tex)
· [Increments](L29-01-increments.md) · [Orders](L29-02-orders.md)

I derived the difference equation, the two energy comparisons, the
output bounds and the concentrated test from the card and permitted
modules before reading the three drafts. My dual argument below uses
one nonlinear increment and a linear terminal field. I find no
unsupported implication in the three manuscript lemmas. The first
open comparison along the proposed route is (A10).

| Statement | Review |
|---|---|
| Manuscript §§1–2, Increments (1)–(13), Orders §1 | Supported, including the preliminary $H^3$ dependence in Increments and the $L^1L^{6/5}$ source in the manuscript. The quadratic cost is for a fixed smooth pair. |
| Manuscript §3, Orders (4)–(8) | Supported. The shifted trace, both time faces and the two different choices of momentum work. Only the initial difference needs finite $\dot H^{-1}$. |
| Manuscript §4, Orders (9)–(12) | Supported, including $-1<a<0$ for the manuscript height bound, uniform cutoff tails, and the mass Cauchy assertion at fixed $\gamma$. The single-graph estimates concern the perturbation slope $d_X f$ in physical coordinates. |
| Manuscript §5, Increments (14)–(16), Orders §§4–5 | Supported. The two tilt obstructions concern the source. The pulse example concerns an inference from two norms. The numerical loss at $a=-1$ leaves propagation there undecided. |

## Data, coefficients and the two time directions

Use the original slices, $m=\operatorname{diag}(-1,1,1,1)$,
$P=d_X\phi$, $Q(P)=1+m^{-1}(P,P)$ and smooth exact solutions of
$\partial_{X^\alpha}(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0$ with
$\phi=c_0+p\cdot X+f$ on one plane $|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$.
Use $y=C_pX=(t,x)$ of L27 §1,
$F=f\circ C_p^{-1}$, $q=dF$, $P=p+C_p^Tq$, $H=\mathbf g^{-1}$,
$a_q=Q(P)^{-1/2}$, $a_0=Q_p^{-1/2}$. Use $dx,dt$ and positive
component norms. Write $\partial=\partial_{t,x}$ and use the spatial
blocks $P_j$ of the card with $\mu_j=2^j$, including $P_0$.

For each of two compatible $H^\infty$ slope traces
$q_*=(F_1,\partial_x F_0)$ impose the card's data hypotheses,
$2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$, $e=\|q_*\|_{H^{1+\gamma}}$.
Thus $e\le c\sqrt{\Delta}$ for $\Delta>0$, and $e+Z(q_*)\le c$
at equality, where $Z$ is the manuscript's weighted $\ell^6$ norm.
These bounds hold on the full linear segment of initial data by
convexity. On each closed half of $I=[-1,1]$, L27 Lemma 4 gives
$Q(P)\ge3Q_p/4$, $\sup\|q\|_{H^{1+\gamma}}\lesssim e$ and
$\mathcal I\le C(c^2+c^6)$, using $\Delta^{-3}e^6\le c^6$ in the
strict case. Thus L28 applies to each half with its own mass at
most one, including its current exponential, projected estimates
and absorption by $C H_\gamma^2\lesssim e^2$. We may decrease $c$
by fixed factors for restarting and truncation. The threshold is
independent of $\gamma$, output order, smooth norms, mesh, height constants
or cutoff index. Final constants allow the fixed plane bounds,
profiles and indicated orders.

For $\theta,\theta+\delta\in[0,1]$, $\delta>0$, take the exact
solutions from these data. Put $q=q_\theta$, $q^+=q_{\theta+\delta}$,
$z=q^+-q=dv$, $h=q_*^1-q_*^0$, $M=1+\max_i\|q_*^i\|_{H^3}$.
Subtraction of the time-solved equations gives
$$
 \partial_t z=\mathsf A^i(q^+)\partial_i z+Bz,\qquad
 B w=\int_0^1 d\mathsf A^i_{q+s z}[w]\,\partial_i q\,ds .
$$
Interchanging the two coefficient choices replaces $\partial_i q$
by $\partial_i q^+$ in $B$. In particular the time equation has
the mixed coefficient $-2H^{0i}/H^{00}$, and the spatial rows give
$\partial_t z_i=\partial_i z_{\rm t}$. With coefficients at $q^+$,
$\mathsf S=\operatorname{diag}(-H^{00},(H^{ij}))$ is positive and
$\mathsf S\mathsf A^i$ symmetric. For $w=D z$, $D$ a spatial
derivative of order zero through two, integration by parts gives
$$
 \frac{d}{dt}\langle w,\mathsf S w\rangle
 =\langle w,(\partial_t\mathsf S-\partial_i(\mathsf S\mathsf A^i))w\rangle
 +2\langle w,\mathsf S([D,\mathsf A^i]\partial_i z+D(Bz))\rangle .
 \tag{A1}
$$
All quadratic boundary errors are $O(R^{-1}\|w\|_2^2)$ at radius $R$.
The manuscript and Orders use $H^5$ for bounded coefficient derivatives
through two. The $H^3$ version in Increments also works. By the chain
rule, $H^2$ multiplication and L27, $\mathsf A^i-\mathsf A^i(0)$ in
$H^3$, $B$ in $H^2$ and $\partial_t\mathsf S$ in $L^\infty$ cost
$C(M)$. At two derivatives use
$\|\partial_x^2\mathsf A^i\|_3\|\partial_x z\|_6+
C\|\partial_x\mathsf A^i\|_\infty\|\partial_x^2 z\|_2$.
The two coefficient costs use $\mu_j^{5/2}\|P_j(\mathsf A^i-
\mathsf A^i(0))\|_2$, summable against the $H^3$ bound. No product
output has been excluded. Integrating (A1) both ways and using the
solved system once more yields
$$
 \sup_I(\|z\|_{H^2}+\|\partial_t z\|_{H^1})
 \le C(M)\delta\|h\|_{H^2}.                                      \tag{A2}
$$

## Flux, representative and first comparison

For $\mathcal P(q)=C_p a_q m^{-1}P$, differentiation gives
$A_q=d\mathcal P_q=a_q H$. The coordinate divergence is unchanged
by the constant chart. The weak physical measure contributes $a_0$,
so $a_0 A_q=\varrho a_q^2H$, $\varrho=a_0/a_q$. Write
$J_z=\mathcal P(q^+)-\mathcal P(q)=A_qz+\mathcal R$ and
$L_qv=\partial_\alpha(A_q^{\alpha\beta}\partial_\beta v)$.
Then $L_qv=-\partial_\alpha\mathcal R^\alpha$. For each slot,
$$
 \partial_\alpha\mathcal R
 =(A_{q^+}-A_q)\partial_\alpha z+
 (A_{q^+}-A_q-dA_q[z])\partial_\alpha q .
$$
Here $dA_q[\partial_\alpha q]z=dA_q[z]\partial_\alpha q$.
Insert (A2) in both terms, putting one undifferentiated $z$ in
$L^\infty$ or $L^3$, any second in $L^\infty$, and the differentiated
field in $L^2$. This proves
$$
 \|\partial\mathcal R\|_{L^1_I L^2_x}+
 \|\partial\mathcal R\|_{L^1_I L^{6/5}_x}
 \le C(M)\delta^2\|h\|_{H^2}^2 .                                  \tag{A3}
$$
The estimate includes $\partial_t\mathcal R^0$.

Annular inverse gradients of the initial spatial difference converge
in $L^6$ by L28 §§2–3 and the curl identity. Subtract $\delta$ times
the resulting **single** constant from the height increment. Since
$z_{\rm t}\in C(I,H^1)$, the same representative works at every time.
With $\Theta=a_q\partial q$ and indices raised by $H$, L28 gives
$$
 (\square_{\mathbf g}+\Theta_{\alpha\beta}\Theta^{\alpha\beta})(a_qv)
 =a_q\square_{\mathbf g}v+2H(da_q,dv)=L_qv,\qquad
 \|d(a_qv)\|_2\simeq\|z\|_2 .
$$
The last comparison costs $\|\partial q\|_3\lesssim e$, by the solved
rows and Bernstein with square-summable factor $\mu_j^{1/2-\gamma}$.
The current sign in Increments §4 agrees with L16 for $G=d(a_qv)$
of zero curl, with $\varrho\mathfrak j^0dx=S[G](T,e_0)d\mu_g$.
L13 controls the full frame derivative by the summable kernel
$2^{-|j-k|/2}$ on $\mu_j^{1/2}\|P_jq\|_\infty$. For $k>j$ integration
by parts costs $\mu_j$ from either differentiated kernel in $L^1$
or kernel in $L^{3/2}$ against an $L^3$ coefficient derivative.

Apply L28 eq:jac-increment separately from zero on the two halves.
Summing the resulting norms on a mesh of width $\omega$ gives
$$
 \sup_I\|q^1-q^0\|_2
 \le C\|h\|_2+C(M)\omega\|h\|_{H^2}^2 .                           \tag{A4}
$$
Let $\omega\downarrow0$ at fixed endpoints. The discarded constants
never enter the first term.

## Independent check of the negative comparison

Assume $D=\|h\|_{\dot H^{-1}}<\infty$. The chosen primitive has
$\|v(0)\|_2=\delta\|h_{\rm sp}\|_{\dot H^{-1}}$ by Plancherel,
so $v\in C(I,H^1)$. Put $\pi_q(w)=-A_q^{0\beta}\partial_\beta w$
and $\Pi_z=-J_z^0=\pi_q(v)-\mathcal R^0$. In particular
$$
 \pi_q(v)=a_q n^{-2}(z_{\rm t}-\beta_{\rm sh}^i z_i)
         =(a_q/n)T(v),\qquad
 \partial_t\Pi_z=\partial_i J_z^i .
$$
For $B=A_q$ or $B=\int_0^1 A_{q+s z}\,ds$, its entries and
$1/B^{00}$ have bounded $L^\infty$ norms and spatial gradients in
$L^3$ uniformly. This uses $-B^{00}\gtrsim1$ on the convex ball.
Each multiplier acts on $\dot H^1$ by $L^3\cdot L^6\subset L^2$ and on
$\dot H^{-1}$ by duality. For $G\in L^2$ this dual norm equals
$\||\xi|^{-1}\widehat G\|_2$, even if infinite, by testing on
expanding annuli with transform $|\xi|^{-2}\widehat G$ and
approximating in $H^1$. Inverting the full time row therefore gives
$$
 \|z(t)\|_{\dot H^{-1}}\simeq
 \|v(t)\|_2+\|\Pi_z(t)\|_{\dot H^{-1}}
 \simeq \|v(t)\|_2+\|\pi_q(v)(t)\|_{\dot H^{-1}} .                \tag{A5}
$$

For an independent test at $s\in I\setminus\{0\}$ take $L_qw=0$
between $0$ and $s$, with $(w,\pi_q(w))(s)=(f_*,g_*)$ arbitrary
real smooth compact tests. One can construct this linear field
directly on the fixed smooth graph. For $U=dw$ solve
$$
 \partial_tU=\mathsf A^i(q)\partial_i U+CU,\qquad
 CU=\left(-\frac{(\partial_\alpha A_q^{\alpha\beta})U_\beta}
 {A_q^{00}},0,0,0\right)^T,\qquad
 U_{\rm t}(s)=-\frac{g_*+A_q^{0i}\partial_i f_*}{A_q^{00}} .
$$
Take $U_{\rm sp}(s)=\partial_x f_*$. To see existence, sandwich the
spatial operator including $C$ between the L27 cutoffs $J_R$ and
start with $J_RU(s)$. This is a bounded linear evolution on $L^2$
at fixed $R$, solvable by iterated time integration. In (A1) at
each fixed integer order $k$ the extra principal term with
$[J_R,\mathsf S]$ costs $O_q(R^{-1})O_q(R)$ by L27 eq:sm-kernel.
All coefficient derivatives are bounded at fixed graph, so
$\sup\|U_R\|_{H^k}\lesssim_{q,k}\|U(s)\|_{H^k}$. The residual in
the uncut equation costs $C_{q,k}R^{-1}\sup\|U_R\|_{H^{k+2}}$
in $H^k$ by the two multiplier differences. Applying (A1) without
cutoffs to differences with these residuals gives convergence in
every $C H^k$. The mixed rows reconstruct $w$ by integrating
$U_{\rm t}$, so $w\in C H^1$, $dw=U$, and the first row gives
$L_qw=0$. L28 now yields the uniform bound
$\sup\|dw\|_2\lesssim N_*=\|\partial_x f_*\|_2+\|g_*\|_2$.

The divergence of $wJ_z-v A_qdw$ equals
$\mathcal R^\alpha\partial_\alpha w$. The spatial flux is integrable
by Cauchy–Schwarz. With oriented integration, also for $s<0$,
$$
 \left[\int(v\pi_q(w)-w\Pi_z)\,dx\right]_0^s
   =\int_0^s\!\!\int\mathcal R^\alpha\partial_\alpha w\,dx\,dt .
 \tag{A6}
$$
The initial face costs $C\delta D N_*$ by (A5). The right side
costs $C_{\rm pair}\delta^2 N_*$ by (A2) and $|\mathcal R|\lesssim
|z|^2$. Take the two test suprema separately and apply (A5) at $s$.
Summing over the mesh then taking its limit proves
$$
 \sup_I\big(\|[F]\|_2+\|[q]\|_{\dot H^{-1}}\big)\lesssim D         \tag{A7}
$$
with $[\,\cdot\,]$ denoting the endpoint difference and the specified
height representative. This derivation requires no shifted trace.

## Checks of the two terminal increments

Both drafts instead restart the exact graph. At a strict gap the
shifted $e$ is bounded by $C e(q_*)$. At equality, L25 eq:cnt-prop
on each original half, with $\sigma=1/2$ and mass already controlled,
gives
$$
 \mu_j^{10/3}\sup\|P_jq\|_2^2
 \le c_j^2\lesssim\sum_l 2^{-|j-l|/4}
                   \mu_l^{10/3}\|P_lq_*\|_2^2 .
$$
The first inequality is the diagonal term of $c_j$ in eq:cnt-sizes.
Multiply by $1+j$ and use the $\ell^1$ kernel
$(1+|j-l|)2^{-|j-l|/4}$ on $\ell^3$. Thus $Z$ propagates even
with the block suprema. A fixed reduction of $c$ gives room for
the perturbed traces and hence L27 and (A4) from $s$ to zero.
Smooth uniqueness identifies the unperturbed restart. At fixed
tests the extra velocity $-(g_*+A_q^{0i}\partial_i f_*)/A_q^{00}$
is smooth compactly supported with all fixed norms bounded uniformly
in $\theta$ at fixed endpoints. The permissible step may depend
on tests, higher norms and gap.

* In the manuscript, $w$ is the test increment divided by $\eta$.
  Its terminal linear momentum is exactly $g_*$. Its derivative costs
  $C N_*$ by (A4) after the mesh limit, and $L_qw$ tends to zero in
  $L^1 L^{6/5}$ by (A3) on the segment to a fixed admissible
  $\eta_0$. In (A6) replace $\Pi_z$ by $\pi_q(v)$ and use current
  $w A_qdv-v A_qdw$. Its divergence is $w L_qv-v L_qw$.
  The first term costs $C_{\rm pair}\delta^2 N_*$ by (A3) and
  spatial Sobolev. The other vanishes at fixed tests, $s,\theta,\delta$
  before taking either test supremum. Both face fields are in $H^1$
  by time integration. The surviving constants are uniform.
* In Orders the test increment $w$ has size $\delta$, $\zeta=dw$.
  The current $wJ_z-vJ_\zeta$ has divergence
  $\zeta_\alpha\mathcal R_z^\alpha-z_\alpha\mathcal R_\zeta^\alpha$
  by symmetry, with time component $v\Pi_\zeta-w\Pi_z$.
  Interpolating $O(\delta)$ in $L^2$ with bounded $H^4$ gives
  $O(\delta^{1/2})$ in $L^\infty$ on both increments of slope.
  Hence the integral costs $O_{\rm pair,test}(\delta^{5/2})$.
  The initial face costs $C\delta^2 D N_*$ and replacing
  $\Pi_\zeta(s)$ by $\delta g_*$ costs $O_{\rm pair,test}(\delta^3)$
  against $v(s)$. The **nonlinear** momentum and the height telescope
  in the signed terminal pairings. Dividing by $\delta$ after summing
  $1/\delta$ terms leaves $O_{\rm pair,test}(\delta^{1/2})$.
  The two limits thus give (A7) without convergence of a test field.

## Initial frequencies, tails and physical transfer

Fix $a>-1$ and an integer $k>\max(0,a)$. Let $q^{[j]}$ be the exact
solution from $\mathsf S_j q_*$ and $d_l=\mu_l^a\|P_l q_*\|_2$.
The convolution acts on the height of at most linear growth.
Compatibility survives and each smallness norm increases by at most
$\max(1,\|\chi\|_\infty)$ by commutation and Plancherel.
The discarded initial sum over $l>j$ has support $|\xi|\ge\mu_j$.
Apply (A7) to this **whole difference**. On the output
$|\xi|\le2\mu_j$ the squared bound gains $(\mu_j/\mu_l)^2$ by
bounded input overlap. On $q^{[j]}$ use L27 at order $k$ on the
annulus or order zero for $j=0$. This gives
$$
 \mu_j^{2a}\sup_I\|P_jq\|_2^2\lesssim_k
 \sum_{l\le j}2^{-2(k-a)(j-l)}d_l^2+
 \sum_{l>j}2^{-2(1+a)(l-j)}d_l^2 .                                \tag{A8}
$$
The ball uses the same gain in the second sum. Frequency
orthogonality occurs only on the initial slice. Each column
is summable after the separate time suprema. For $J\ge0$ one
also obtains, with $q^{[\infty]}=q$,
$$
 \sum_{j>J}\mu_j^{2a}\sup_I\|P_jq\|_2^2+
 \sup_{J<n\le\infty}\|q^{[n]}-q^{[J]}\|_{X_a(I)}^2
 \lesssim_{a,k}\sum_{l>J}d_l^2+
 \sum_{l\le J}2^{-2(k-a)(J-l)}d_l^2 .                            \tag{A9}
$$
For $j\le J$ apply (A7) to the difference over $J<l\le n$.
For $j>J$ apply the two bounds of (A8) separately to each cutoff,
splitting its initial sum at $\min(j,n)$ or $J$ respectively.
This proves Orders (11) and works also for $-1<a<0$. No idempotence
of $\mathsf S_j$ enters. At $j=0$ integrate $P_0q_{\rm t}$ using
(A8) itself, which suffices even for negative $a$. On $j\ge1$
invert $\partial_x$ at cost $2/\mu_j$. This proves the height
estimate given $P_0F_0\in L^2$. For $F_0=\eta L^{-1/2}\psi(x/L)$
of Orders §4 this initial ball costs $\eta L\|\psi\|_2$ while the
gradient costs $\eta\|\partial_x\psi\|_2$ and has support in the
unit ball. The low height term is essential.

For traces Cauchy in $H^a$ the right side in (A9) vanishes uniformly
by splitting at $J/2$. For finitely many outputs use (A4), with
$L^2$ convergence for negative $a$ obtained by discarding uniformly
small tails from $H^{5/3}$. The same height argument applies to
differences. Weighted tails follow from (A8) at $5/3$ by the same
$\ell^3$ convolution as for restart. At fixed $\gamma$ and data
Cauchy in Orders (1), L25 eq:cnt-opt and eq:cnt-block on each
half give $N_j\lesssim1+\mu_j^{1/3}R_j$,
$\|R\|_{\ell^{3/2}}\lesssim1$. Thus for $j\ge1$
$$
 \mu_j\|P_jq\|_{L^2_tL^\infty_x}^2
 \lesssim c_j^2+R_j(1+j)\mu_j^{-2\Delta}c_j^2,
$$
using $1/3-(2\gamma-1)=-2\Delta$. The high sum tends uniformly
to zero by Hölder and L25 eq:cnt-prop. Use the bounded weight
$(1+j)\mu_j^{-2\Delta}$ at fixed positive gap and tight $Z$ tails
at equality. Finite outputs use (A4) and Bernstein. This verifies
the asserted Cauchy property without an unweighted endpoint claim.

In $X=(\tau,z_{\rm ph})$, $dx=(\det D_p)dz_{\rm ph}$,
$dt=n_p d\tau$, $\xi_{\rm ph}=D_p^T\xi_x$ and
$d_X f=C_p^T q(C_pX)$. In particular
$\partial_\tau f=n_pq_{\rm t}(C_pX)+\beta_p\cdot\partial_{z_{\rm ph}}f$.
Changing origin by $\tau_0$ shifts the spatial argument by
$D_p\beta_p\tau_0$ and the plane constant by $p_0\tau_0$.
Translation is isometric. The matrices and inverses are uniformly
bounded, so $\dot H^{-1}$ transfers by Plancherel. Each physical
block meets only $|j-l|\le C$ chart blocks, also in the reverse
direction including zero. Apply the triangle inequality before
the time supremum, with bounded spatial kernel norms for the mass.
The geometric weights change by fixed order-dependent factors.
For physical cutoffs repeat (A8)–(A9) in those variables on
$|\tau|\le1/n_p$. Here the physical slope in manuscript lines
473–481 means $d_X f$. For $p\ne0$ the ball of $P=p+d_Xf$ would
contain a nonzero constant. On the other hand $d_X[\phi]$ is
exactly the difference of perturbation slopes on one plane.

## Adversarial tests

**One concentrated trace.** Take an admissible spatial tilt as in
Increments §5, $\zeta=p_1/\sqrt{1+p_1^2}\ne0$, and at zero take
$(F_0,F_1)=(0,A\psi)$ on the second graph, the first being the plane.
The spatial metric is $I_3$ there and
$H^{01}=-H^{00}\zeta A\psi$. Thus $\partial_t q_{\rm t}=
2\zeta A^2\psi\partial_1\psi$ and the remainder divergence equals
$a_0$ times this quantity. Its time derivative costs $O(A^2)$ in
$L^2$ on a fixed interval by L27 at order four and the solved rows.
For $\psi\partial_1\psi\not\equiv0$ this gives a fixed interval
lower bound in either direction. Under $R^{-1}F(Rt,Rx)$ the
derivative and time length cancel and the spatial $L^2$ factor is
$R^{-3/2}$. The ratio to squared slope distance is at least
$c_\psi R^{3/2}$. The trace costs $O(A R^{\gamma-1/2})$,
with an extra $\sqrt{1+\log R}$ at equality for $Z$, by finite
overlap for the annular profile or logarithmically weighted
Plancherel for the compact profile. L27 identifies the scaled
solution on this short interval. Taking the first step of length
$\delta$ replaces $A$ by $\delta A$, excluding
$o_{\rm pair}(\delta^2)$ at fixed $R$.

**The stronger step obstruction.** In Increments §6 set
$r=d_1/R$, $c_r=(1+2\zeta r+r^2)^{-1/2}$,
$\xi_r=dx^1-c_r dt$, $\Phi_r=R(x^1-c_rt)$, $w_r=A\cos\Phi_r$,
$G_r=r x^1+(A/R)\sin\Phi_r$. The vector
$(c_r,c_r^2,0,0)^T$ annihilates $\xi_r$ under evaluation and is
mapped by $\mathbf g_{dG_r}$ to $(1+w_r(\zeta+r)c_r^2)\xi_r$.
This factor stays positive. The Hessian $-AR\sin\Phi_r\,\xi_r^{\otimes2}$
has zero trace, and the small slopes give the timelike margin.
Use a common smooth compact cutoff equal to one on the ball of
radius four to define $D_r$ from the traces of $G_r$.
The first $\delta=R^{-1}$ step from $D_0$ toward
$D_0+(D_r-D_0)/\delta$ lands exactly on $D_r$. The velocity
correction costs $O(A d_1)$ times a fixed modulated cutoff before
taking derivatives. For $A=\eta R^{-\rho}$, $1+\gamma<\rho<2$,
the data have the required smallness and converge strongly in
the trace norm, since any $1+\gamma<\rho'<\rho$ dominates $Z$
at equality. In the normalized cone $|x|\le4-2|t|$ the side
form in (A1) is $\pm\mathsf S\mathsf A^i\omega_i-2\mathsf S$
for exterior unit normal $\omega$. It is negative definite by
continuity from the plane. Local Gronwall at fixed $R$ identifies
both exact graphs there.

With $q=dG_0$, $v=G_r-G_0$, one has
$a_q=a_0/(1+\zeta w_0)$ and $H\xi_0=m^{-1}\xi_0/(1+\zeta w_0)$.
Consequently $H(\xi_r,\xi_r)=2\zeta r+O(|r|(A+|r|))$, while
$H(da_q,dv)=a_0\zeta AR\sin\Phi_0
(r+(1-c_r)w_r)/(1+\zeta w_0)^3$. This gives
$$
 L_q v=2a_0\zeta ARr(\sin\Phi_0-\sin\Phi_r)
            +O(AR|r|(A+|r|)).
$$
On the stated unit cube for $1/4\le t\le1/2$, the phase difference
is $\zeta d_1 t+O(d_1^2/R)$ and the mean-phase cosine has squared
integral $1/2+O(R^{-1})$. Hence the $L^1L^2$ cost is at least
$c_\zeta A d_1^2$. Dividing by $\delta^2$ diverges. Even
$d_1=R^{-b}$ with $0<b<(2-\rho)/2$ works, since
$(A+r)/d_1\to0$, and then both endpoint traces tend to zero.
For any prescribed $a<2$ take $\rho>a$ too. The step costs
$O(\delta d_1)$ in slope $H^a$ by modulation, so a uniform
quadratic bound there also fails. These tests leave (A4) intact.

**Summation.** For a unit low velocity and a separated velocity
of size $2^{-ja}$, $0<a<k$, the ratio of the integer interpolation
cost to $H^a$ grows like $2^{ja(1-a/k)}$, unchanged by common
rescaling. Using (A4) alone for the high sum in (A8) removes
$2^{-2(l-j)}$, charging a single column $l$ times at zero.
The model in Orders §5 realizes the loss of the time suprema.
Its pulses near $2^{-j}$ have disjoint supports of half width
$2^{-j}/8$ and zero initial traces. At a fixed time their slope
costs $O_k(\mu_j^k|\langle F_1,\psi_L\rangle|)$ in $\dot H^k$.
The flat wave preserves each frequency's slope norm by the
sine and cosine rotation. For either sign the cap bound follows
from volume $O(\mu^3\vartheta^2)$ and Plancherel, losing the
factor $\vartheta$ in the triangle sum over $O(\vartheta^{-2})$
caps. At $t=2^{-j}$ the added velocity has projected norm at least
$|A|/2$ for $F_1=A\psi_L$ and $1\le j\le L-3$. This costs
$\gtrsim\sqrt L|A|$ in $X_0$ for a model outside the graph equation.
At $a=-1$ in (A8) the analogous column is again unsummable.
An additional decay in $l-j$ would repair that majorant.

## First unresolved comparison

For different reference planes under the corresponding small trace
hypotheses, on arbitrary concentric physical balls with
$\tau,\tau_0\in[-1,1]$ and $d_*=|\tau-\tau_0|<R$, the next test is
$$
 \|d_X[\phi](\tau)\|_{L^2(B_{R-d_*})}
 \stackrel{?}{\lesssim}\|d_X[\phi](\tau_0)\|_{L^2(B_R)} .          \tag{A10}
$$
The common-plane estimate cannot be directly restricted to a ball.
Test an extension after subtracting the mean height on the initial
ball, checking its lower norm and the timelike margin along the
data segment, then the side sign at **physical speed one**. The
speed-two agreement argument for the special test gives no such
uniform extension. Rough construction, competitor uniqueness and
unweighted endpoint mass remain separate.

## Local versions used

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L29.md) | (L29.1)–(L29.3) | 9AED08E0C771 |
| [Manuscript](../tex/comparison.tex) | §§1–6 | 55FF8359763C |
| [Increments](L29-01-increments.md) | §§1–6, (1)–(16) | 52D1F72E867B |
| [Orders](L29-02-orders.md) | §§1–5, (1)–(12) | FFE5C92D2806 |
| [L13](../tex/frame.tex) | Lemma 1, eq:frame-convolution, eq:frame-recurrence | B24472725A08 |
| [L16](../tex/current.tex) | §1.1, Lemma 1, eq:cur-div | 726E074326D3 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-opt, eq:cnt-block, eq:cnt-prop in Lemma 3 | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | §§1–2, eq:sm-kernel, eq:sm-identity, Lemmas 3–4, §6.1 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | §§1–4, eq:jac-prop, eq:jac-vertical, eq:jac-convert, eq:jac-increment | 6EC8BB96984C |
