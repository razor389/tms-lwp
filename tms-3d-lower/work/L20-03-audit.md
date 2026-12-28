# L20-03 · Referee report on the coarse graph and its null rays

25 December 2026 · [Card](L20.md) · [Conventions](../notes/notation.md)

I derived the cutoff split, Hamiltonian, Hessian transport and
mixed derivative bounds before reading the new proof drafts.
I then checked the two notes, the manuscript and the specific
L3 comparisons. The following are referee findings. The project
verdict is separate.

| Assertion | Finding |
|---|---|
| (L20.1), Lemma 1 | Supported, including the ball and additional scaled spatial derivatives on the coarse terms. The smaller additive term in eq:ray-sharp is sharp with a fixed first term. |
| Pure $M\Lambda$ bound | Holds uniformly for all traces on a given plane exactly when $\ell_0=0$. Test (R3) applies to every nonzero time tilt. |
| (L20.2), Lemma 2 | Supported for small $E,D$. Both constructions give the global position inverse with strict margin, all fixed orders and one ordinary label derivative on the momentum. |
| Normalization and wave identity | Supported. The pure third time derivative enters $\partial_t^2 c$. Test (R6) also defeats absorption into $\Lambda R/M$ alone after multiplication by $h$. |
| Additional statements in the notes | The tail estimates, pointwise defects, coarse launch at its own anchor and fixed cutoff count hold with their stated qualifications. The corrected operator estimate (R7) is a separate question. |

## Scope and versions

The graph equation, elementary estimates and the reviewed modules
through L19 were allowed. Only L13–L14 are needed for the estimates
and for realizing the data. L19 identifies the later objective.
No result on optical operators or existence at low regularity
is assumed.

| File | SHA-256 prefix | Locator |
|---|---|---|
| [Card](L20.md) | CA1FBC96FBFC | (L20.1)–(L20.2) |
| [Notation](../notes/notation.md) | F19C3033D2F3 | Plane chart and spatial blocks |
| [Parent conventions](../../notes/notation.md) | CC6E497A2751 | Optical functions, curvature slots and flux |
| [Frame](../tex/frame.tex) | B24472725A08 | eq:frame-chart, eq:frame-vertical, eq:frame-symbols, eq:frame-solved, eq:frame-slope, §3.1 |
| [Source](../tex/source.tex) | 002E316EA05A | Lemma 1, eq:src-quadratic, eq:src-middle, eq:src-mixed, §4 |
| [Propagation](../tex/propagation.tex) | 38C7D1A39BB5 | eq:pr-after and closing mass question |
| [Earlier card](L3.md) | 58AE306DDD2A | A–B, questions |
| [Earlier synthesis](L3-04-result.md) | 47582C77F0D3 | (1), (3)–(6), comparisons |
| [Ray calculation](L20-01-rays.md) | E5A563CF26C6 | (1)–(15), tests and count |
| [Cutoff calculation](L20-02-cutoff.md) | 91EE1AA85452 | (1)–(15) and the second height test |
| [Manuscript](../tex/rays.tex) | 652A7846F055 | §§1–3 |
| [Review copy](../review/2026-12-25-rays.html) | 45443DF53B3B | Source annotations and links |

Take all smooth exact graphs in $y=C_pX=(t,x)$ preserving the
original slices with $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C(J,H^\infty)$, $0<|J|\le1$ closed. Put
$E=\sup_J\|q\|_{H^{1+\gamma}}$ small, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$. Use positive component norms in $dt,dx$
and increasing-time derivatives from inside each face.
Constants in the upper bounds depend on the compact plane bounds,
cutoff, fixed annuli and indicated derivative orders. The thresholds
for the two lemmas are independent of derivative order, higher graph
norms, interval, frequency, label, sign and $\gamma$ in this range.
The estimates are conditional on this given graph.

## Coarse coefficients

For $M=2^k$, $k\ge0$, write $A=\mathsf S_kF$, $v=dA$,
$h=F-A$, $d_l=\|P_lq\|_\infty$, $f_l=\mu_l^{1+\gamma}\|P_lq\|_2$,
$c_l=\sqrt{\mu_l}d_l$, $e=\|(f_l)_{l>k}\|_2$ on a slice.
Bounded frequency overlap gives $\|f\|_{\ell^2}\lesssim E$ and
three-dimensional Bernstein gives
$d_l+\|\partial_xP_lq\|_3\lesssim\mu_l^{-\delta}f_l$.
Then
$$
 \Lambda=\sum_l\min(M,\mu_l)d_l\lesssim EM^{1-\delta},\qquad
 \Lambda/\sqrt M=\sum_l 2^{-|k-l|/2}c_l.
$$
The diagonal and Young give both inequalities in
$\int_I B^2\simeq\sum_k\mathcal J_k(I)$, with $B=\|c\|_{\ell^2}$
and $\mathcal J_k=\int_I\Lambda_k^2/M$. Each comparison is on
one slice before integration. For the older coefficient
$b_M^1=\Lambda/\sqrt M+EM^{-\delta}B$ one uses additionally
$\sum_k M^{-2\delta}\lesssim1$.

After choosing one height constant, bounded spatial gradient gives
at most linear growth. Convolution preserves constants, and
$F_t=q_{\rm t}$ together with the iterated solved rows justifies
commutation through both faces. On $l>k$ invert the spatial gradient
on the annulus, gaining $\mu_l^{-1}$ in kernel $L^1$.
Telescoping gives $M^2\|h\|_\infty+M\|dh\|_\infty\lesssim\Lambda$.
For L20-02 (3), the $L^2_\xi$ weights on $h,h_t$ cost $f_l$
by this same inversion and direct projection respectively. Each
weighted $L^1_\xi$ term there costs $C(M/\mu_l)^\delta f_l$ by
the square root of frequency volume. This majorant sums in
$\ell^2_k$ by Young. The unweighted squared tails sum to
$\sum_l l f_l^2$ by counting. Neither calculation differentiates
the full tail repeatedly in space.

For a fixed smooth matrix $G(q)$ bounded with its first derivatives,
the output $\mathsf S_k(G(q)\partial_i q)$ costs $C\Lambda$.
The lower inputs cost $\mu_l d_l$ each. Above $M$ move the
derivative to the kernel or $G$. The two costs are $CMd_l$ and
$CM\|\partial_xq\|_3d_l$ by the kernel $L^1$ derivative and
$L^{3/2}$ norms. This includes the first overlapping annulus.
Applying L13 eq:frame-solved to $q$ before projecting gives the
whole first row of eq:ray-coarse by spatial Bernstein on $v$ and
its time derivative. Solving the trace equation at $v$ would
already fail in the L13 §3.2 example.

Write $\kappa=\ell_0$, $z=\partial_xq_{\rm t}$,
$W_{ij}=\partial_i(q_{\rm sp})_j$, $w=\operatorname{tr}W$ in this
paragraph. In $\partial_t^2q$ subtract
$\partial_i(A^i A^j\partial_jq)$ with the solved matrices at $q$.
The remainder is the difference of derivatives of $A^i$ in
eq:ray-time. At quadratic order the $00$ row terms give
$2\kappa(|z|^2-w^2)$. The $0j$ terms give another copy plus
$\ell_i(wz_i-W_{ij}z_j)$. The latter equals
$\ell_i\partial_j(q_{\rm t}(\delta_{ij}w-W_{ij}))$ by closure.
This verifies the sign and factor four in L20-02 (7).
Both divergences cost $CM\Lambda$ by the preceding kernel estimate.

For a product of two spatial slope derivatives times a bounded
coefficient, two lower inputs cost $C\Lambda^2$ and one upper
input costs $CM^{3/2-\gamma}e\Lambda$ per unit coefficient norm.
For both above $M$, let $\mathcal E(L),\mathcal B(L)$ be the
$\ell^2$ tails of $f,c$ on $\mu_l>L$, $L\ge M$.
For the smaller input $\mu_n\le L$ sum the larger first using
$\sum_{l\ge n}\mu_l^{-\gamma} f_l\lesssim\mu_n^{-\gamma}e$.
The two regions cost at most
$$
 \begin{aligned}
 C M^{3/2}e\sum_{M<\mu_n\le L}\mu_n^{1-\gamma}d_n
 &\lesssim M^{1/2}\Lambda e L^{1-\gamma},\\
 C\min\{M^3L^{-2\gamma}\mathcal E(L)^2,\,
 M^{3/2}L^{-\delta}\mathcal E(L)\mathcal B(L)\}
 &\quad(\text{both above }L).
 \end{aligned}                                                     \tag{R1}
$$
The first alternative for the upper pair uses both factors in
$L^2$ and the kernel in $L^\infty$. The other uses the larger
input and the kernel in $L^2$. The smaller input then contributes
$2^{-(l-n)/2}c_n$ after extracting $\mu_l^{-\delta}f_l$.
Cauchy–Schwarz along each diagonal sums this geometric loss.
This accounts for both placements and arbitrary coefficient
frequencies, including return to the ball. Scaled spatial
derivatives can act on the output kernel throughout.

Taking $L=M$ gives the proposed $E^2M^{2-2\delta}$ since
$3-2\gamma=2-2\delta$. For the cubic remainder use
$\vartheta=1/(2(1-\gamma))$, $L=M^\vartheta$. In the middle
region the coefficient costs $O(E)$, and in the upper region
it costs $O(\Lambda)$. Since $\gamma\vartheta\ge1$, the whole
remainder costs $CE^2M\Lambda$ even at equality.

For $\kappa e\ne0$ use
$L_*=(\sqrt M/(|\kappa|e))^{1/(1-\gamma)}\ge M$ in the time tilt.
The middle term times $|\kappa|$ costs $CM\Lambda$.
The upper alternatives times $|\kappa|$ are bounded by
$$
 C\min\left\{
 |\kappa|^{(1+\gamma)/(1-\gamma)}
 e^{2/(1-\gamma)}M^{(3-4\gamma)/(1-\gamma)},\,
 M^{3/2}(|\kappa|e M^{-\delta})^\vartheta\mathcal B(L_*)\right\}.
                                                                    \tag{R2}
$$
When $\kappa e=0$ both extras vanish. Before taking absolute values,
only the signed projection of the two inputs above $L_*$ in L20-02
(9) remains modulo $O(M\Lambda)$. The split depends on the slice
and is never differentiated. The second alternative recovers
L14 eq:src-mixed and L3-04 (3). Squaring after division by $M^{3/2}$
and summing over $k$ costs $O(B^2)$ by the diagonal convolution
and $\delta\vartheta\ge1/4$. It also gives the first branch of the
older $M A^1$ estimate in L3-04 (1), while the coarse $E$ bound
gives the other branch. The first alternative in (R2) ranges from
$|\kappa|^5e^6 M$ to $|\kappa|^7e^8$ and costs at most $CE^6M$.

## Exact tests of the additional term

On any admissible plane with $\kappa\ne0$ take the L14 §4 real
even profile of value one and zero Laplacian at the origin, with
Fourier support inside radius $1/4$. For dyadic $H\ge16M$, set
$$
 \alpha=\sigma M^{3/2}H^{-1-\gamma},\qquad
 F_t(0)=f=\alpha\psi(Mx)\cos(Hx_1),\qquad
 F(0)=\iota\,(\alpha/M)\psi(Mx)\cos(4Mx_1)
$$
with $\sigma>0$ small, $\iota=0,1$. These are compatible data.
By support, scaling and reconstruction of $f(0)$,
$E_0\simeq e\simeq\sigma$, $\Lambda(0)\simeq M\alpha$,
$B(0)\simeq\sqrt H\alpha$. L13 §3.1 gives exact smooth graphs
for $2H|t|\le(\log 2)/2$, $E\lesssim\sigma$, $Q\ge Q_p/2$.
Indeed the matrices at zero are symmetric for every plane in
the chart and the rational coefficient series have uniform radii.
The degree $j$ bound uses support radius $2Hj$ and cancels this
derivative cost by integrating $\exp(2Hj|t|)$. This application
uses neither a uniform lifespan nor a stability theorem.

For $\iota=0$ put $b'=\ell_{\rm sp}$, $d'=1-|b'|^2$.
At the face the true shift is $f b'$ and its derivative is
$(\kappa+d'f)\partial_x f+f b'(b'\cdot\partial_x f)$.
Differentiating the solved time row therefore gives
$\Delta f+2\kappa(|\partial_x f|^2-f\Delta f)$ plus cubic
terms. The odd carrier harmonics and the double carrier miss
the output. The remaining envelopes pass unchanged. At zero
their two quadratic contributions have opposite signs before
subtraction. Thus
$$
 A_{ttt}(0,0)=2\kappa\alpha^2H^2,\qquad
 \frac{|A_{ttt}(0,0)|}{M\Lambda(0)}
 \simeq |\kappa|\sigma H^{1-\gamma}/\sqrt M .                      \tag{R3}
$$
For $\iota=1$ the same first formula has error $O(M\Lambda)$.
The velocity square in the residual is unchanged and the
spatial divergence square costs $O(M^2\alpha^2)$. The other
terms were estimated above. Sending $H$ to infinity at fixed
$M=1$ disproves the single-term bound. Conversely $\ell_0=0$
removes this obstruction on every graph, including pure spatial
tilts, since $\ell_0=p_0/(\sqrt{Q_p}\sqrt{1+|p_{\rm sp}|^2})$.

For any fixed multiple of $M\Lambda$ to be subtracted, choose
$H$ dyadically just above
$C_*(\sqrt M/(|\kappa|\sigma))^{1/(1-\gamma)}$ with $C_*$
sufficiently large. The remainder is comparable to the first
term in (R2) with constants depending on $C_*$. Its ratio
to $B$ is comparable to $M^{3/2}(|\kappa|\sigma M^{-\delta})^\vartheta$.
One can take $\sigma$ a sufficiently small fixed multiple of any
prescribed small upper bound on $e$. This checks sharpness in
$M,e$ and also in $|\kappa|$ when varying through admissible
nonzero tilts approaching zero.

## Hamiltonian, curvature and inverse

Fix a closed $I\subseteq J$, $d=|I|>0$, $P_M=1+Md$,
$D^2=d\int_I\Lambda^2=Md\mathcal J$. If $\mathcal J=0$ continuity
and the diagonal imply $q=0$ throughout $I$. Otherwise choose one
interior $t_*$ with $d\Lambda_*^2\le2M\mathcal J$ by averaging.
Write $K=\Lambda_*+M\mathcal J$, $R=\Lambda+K$ and take $D$ small.
Then
$$
 \begin{aligned}
 \int_I\Lambda&\le D,&
 \mathcal J&\le D\|\Lambda/M\|_\infty\lesssim E M^{-\delta}D,\\
 dK&\le\sqrt2D+D^2,&
 dK^2&\le (4+2D^2)M\mathcal J,\\
 \int_I R&\lesssim D,&
 \int_I R^2&\lesssim M\mathcal J,\qquad
 \sup_I R/M\lesssim E M^{-\delta}.
 \end{aligned}                                                     \tag{R4}
$$
Thus $P_M K/M\lesssim E M^{-\delta}+D$. This controls the
unweighted mass at the chosen cutoff. Holding any such interval
with $\mathcal J>0$ fixed and taking $\lambda\to\infty$ disproves an inference
to small $(\lambda/M)\mathcal J$. For the larger L3-04 budget
use its own good anchor, $A^1\lesssim E M^{1-\delta}$,
$\Lambda\lesssim A^1\le\sqrt M\,b_M^1$ and its assumed small
$\mathcal J^1$ to obtain (4) there. Each bad anchor set above
twice the mean has measure strictly less than half the length,
so a common choice for the two norms is also possible.

**Inhomogeneous ball.** I flagged the scale invariance wording
in the earlier abstract. For a dyadic $L>1$ take small nonzero
compatible data with Fourier support inside $1/(4L)$ and use
L13 §3.1. The graph $F_L(t,x)=L^{-1}F(Lt,Lx)$ has slope
$q(Lt,Lx)$ and solves the same equation in the same plane chart.
Both launch cutoffs $M$ and $LM$ see only the ball, so their
$\Lambda$ at zero agree. The slope hypotheses hold after taking
the original amplitude small. On intervals at zero of lengths
$d,d/L$ the ratio $D_{LM}/D_M$ tends to $1/L$ as $d\downarrow0$
by continuity. The revised abstract requires only smallness.

**Geodesic equations.** Put $Y=d\mathcal U$, $V=H_vY$,
$W=V/V^0=(1,w)$, $\zeta=Y_{\rm sp}$,
$\rho^2=g_v^{ij}\zeta_i\zeta_j$. Block inversion gives
$H_v(Y,Y)=\rho^2-(Y_0-\beta_v\cdot\zeta)^2/n_v^2$.
Hence the future root is $Y_0=-\mathcal H$ with
$\mathcal H=n_v\rho-\beta_v\cdot\zeta$, $V^0=\rho/n_v$ and
$w=-\beta_v+n_v g_v^{-1}\zeta/\rho$. In particular the shift
sign in the velocity is negative. For the Hamilton solution
$(X,\zeta)$ launched at $(x_*,\eta)$, $1/2\le|\eta|\le2$,
$|\dot\zeta|\le C\Lambda|\zeta|$ keeps $|\zeta-\eta|\lesssim D$
in either orientation. Speed is bounded. For fixed $M$ the
spatial and momentum derivatives of the ODE coefficients are
bounded on an enlarged annulus. Thus the flow exists through
the closed faces and its position derivative is uniformly
continuous in time over the initial points.

Degree one implies $\frac{d}{dt}(\zeta\cdot\delta X)=0$ for
both launch variations. On an invertible slice it follows
from $\mathcal U(t,X,\eta)=x_*\cdot\eta$ that
$Y_{\rm sp}=\zeta$, $Y_0=-\mathcal H$ and
$\partial_\eta\mathcal U=x_*$. Conversely any smooth future
phase has the same Hamiltonian curves by differentiation and
is constant along them. Positive scaling of the label preserves
position and scales momentum, proving homogeneity and uniqueness
once the position inverse is global.

**Hessian.** Let $A_{\alpha\beta}=\partial_{\alpha\beta}A$ and
$S=(\mathbf D^v)^2\mathcal U$. The vertical projection gives
$\mathbf\Gamma_v=U_v\otimes\partial^2 A$,
$\Theta_v=a_v\partial^2 A$. Its trace on the connection gives
$\partial_\alpha\log\varrho_v=(\partial_\alpha v)(U_v)$,
as used on the coordinate density in L20-02. Commuting the
ambient derivatives with the upward normal gives
$\mathbf R^v_{\alpha V\beta V}
=\Theta_{v,\alpha\beta}\Theta_v(V,V)
-\Theta_v(\partial_\alpha,V)\Theta_v(\partial_\beta,V)$.
The signed trace retains
$(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)$.
For the covector $Y$, $S(V,\cdot)=0$ gives
$$
 \begin{aligned}
 V^\rho\mathbf D^v_\rho S_{\alpha\beta}
 &=-(\mathbf D^v_\alpha V^\rho)S_{\rho\beta}
        -V^\rho V^\sigma\mathbf R^v_{\sigma\beta\rho\alpha}\\
 &=-(SH_vS)_{\alpha\beta}-\mathbf R^v_{\alpha V\beta V}.
 \end{aligned}
$$
Passing to ordinary transport adds both positive terms
$A_{\alpha V} S(U_v,\partial_\beta)+A_{\beta V}S(\partial_\alpha,U_v)$
before dividing by $V^0$. No derivative of the curvature in
time enters.

Here is a nonzero sign test when the horizontal plane is
admissible. Take $p=0$, $M=1$, $F_t(0)=0$, $F(0)=a f$ for
small $a>0$ and an even radial Schwartz profile of Fourier
support inside $1/4$ with Hessian $I_3$ at zero. A rescaled
negative radial Fourier bump gives this jet. Use L13 §3.1 and
take a short interval with good anchor zero. At the origin
$v=0$, $A_{ij}=a\delta_{ij}$, $A_{0i}=0$,
$A_{00}=3a+O(a^3)$ by the solved equation. Launch $\eta=(1,0,0)$.
There $S=0$, $V=(1,\eta)$. Directly on the launch slice
$Y_0=-\sqrt{1-(\partial_1 A)^2/(1+|\partial_x A|^2)}$.
Hence $\partial_{22}Y_0=0$
at the origin. Since $\mathcal C=(\ell+v)(V)$ vanishes there and
$W\mathcal C=4a+O(a^3)$, differentiating
$S_{22}=\partial_{22}\mathcal U-\mathcal C A_{22}$ gives
$W S_{22}=-4a^2+O(a^4)=-\mathbf R^v_{2V2V}$.

**Continuation.** At launch $S_{ij}=-\mathcal C A_{ij}$ and
$S(W,\cdot)=0$ recover $S$ with cost $C\Lambda_*$. Along any
ray while the inverse exists,
$|S|\le CK+C\int_{\rm segment}(\Lambda|S|+|S|^2)\,dt$
using positive length. The bound $2CK$ improves to $3CK/2$
by (R4), uniformly over all initial positions. Thus
$|\partial_x w|\lesssim R$. The forward derivative
$J_X=\partial_{x_*}X$ solves $\dot J_X=(\partial_x w)J_X$,
so $\|J_X-I_3\|\le\exp(C\int_I R)-1<1/4$ after decreasing
the fixed threshold. Starting with $\|J_X-I_3\|<1/2$ makes
the inverse equation a global contraction on $\mathbb R^3$.
Uniform time continuity at fixed cutoff and the strict gain
exclude a first loss in either direction. In particular
$\det J_X>0$ and every singular value lies between $3/4$
and $5/4$. The mixed matrix is $\mathcal Z=J_X^{-1}$ along
each ray, with the order of slots in the card.

## Derivatives and the independent linear system

Let $\mathcal D$ range over $M^{-1}\partial_x,P_M^{-1}\partial_\eta$,
$\mathcal L=\partial_t+w\cdot\partial_x$. At order $l\ge1$
remove one label derivative from $\mathcal D^lY_{\rm sp}$ if
available, costing $C_l/P_M$ by the preceding order of
$\mathcal Z$. With only spatial derivatives use
$\partial Y=S+\mathcal C\partial^2 A$ at order $l-1$ for cost
$C_l R/M$. Composition preserves the two bounds for
$Y_0,V,W,\mathcal C,1/V^0$. In particular the coefficient in
each transport commutator is bounded by $C_l R_1$,
$R_1=R+M/P_M$, with $\int_I R_1\lesssim D+1$. Only one
derivative on $w$ can leave an order $l$ derivative on the
transported field. After placing these terms in the linear
rate, the source costs are
$$
 \begin{array}{c|c|c}
 \text{field} & \text{initial cost} & \text{source cost}\\ \hline
 S & C_l\Lambda_* & C_l(R_1K+\Lambda^2)\\
 \mathcal Z-I_3&0&C_l(R+R_1D).
 \end{array}                                                       \tag{R5}
$$
First estimate $S$ using the connection and Gauss bounds.
This gives $[\partial Y]_l+[\partial V]_l+[\partial W]_l\lesssim_l R$.
Only then use $\mathcal L\mathcal Z=-\mathcal Z\partial_x w$.
Gronwall in (R5) proves all three estimates with the original
threshold. The identities $Y_{\rm sp}=\mathcal Z^T\eta$,
$\partial_\eta Y_0=-\mathcal Z w$ also give the unscaled first
label bounds and the flat differences in L20-01 (10). On the
sphere use tangential label derivatives, or extend the normalized
fields as degree zero. Higher angular derivatives of order $j\ge1$
then cost at most $C_j P_M^{j-1}(E+D)$ on those differences.

I separately checked L20-01 (4)–(7) before inversion. For a
variation $A_a=\partial_a(t,X)$, $B_a=\mathbf D^v_a V$, write
$r=1/V^0$. Differentiating $rV$ gives the projection
$r(I_4-W\otimes dt)(B_a-\mathbf\Gamma_v(A_a,V))$.
The full Hamiltonian $\mathfrak p=H_v(Y,Y)/2$ satisfies
$\partial_y\mathfrak p=V^0\partial_y\mathcal H$ at fixed covector
on the left and fixed $\zeta$ on the right. The Hamilton system
therefore gives $\mathbf D^v_t V=0$ along the position curve.
The commutator for $B_a$ is
$H_v\mathbf R^v_{\cdot V W A_a}=-rH_v\mathbf R^v_{\cdot V A_a V}$,
including the sign in the second row of (4).

In the initial position columns divide the position difference
by $\Delta=D+D^2$ and the covariant variation by $K$.
The off-diagonal rates are $O(K/\Delta)$ and
$O(\Delta\Lambda^2/K)$, with bounded integrals by (R4).
The source costs $\Lambda/\Delta,\Lambda^2/K$ have bounded
integrals too. In label columns use the fixed traversed length
$s=|t-t_*|$ to divide the position variation. The corresponding
off-diagonal rates are $1/s,s\Lambda^2$ on this segment, of
bounded integrals even as $s\downarrow0$. At positive order each
scaled derivative of position costs $O_l(1/M)$ by the preceding
variation bounds and $d/P_M\le1/M$. A scaled derivative on $V$
costs $C_l R/M$ starting in position or $C_l(1+d\Lambda)/P_M$
starting in label. Thus each differentiated block has the same
integrable bound after rescaling. Returning from launch to final
variables costs a coefficient bounded through every scaled order
by $C_l Md/P_M$ in the extra label term. This proves the stated
linear-system alternative without using the Hessian bootstrap
as an input.

## Normalizations, the correction and the launch

On the unit sphere $u=\mathcal U|_{\mathbb S^2}$,
$L'_v=V$ is affine, $dt/ds_{\rm aff}=V^0$,
$b_v^{-1}=-T_vu=\rho$, $N_v=(0,g_v^{-1}\zeta/\rho)$,
$L_v=b_v L'_v=T_v+N_v$ and $W=n_vL_v$.
The time lapse is $1+O(E)$, the null lapse $1+O(E+D)$.
The coarea factor is
$dV_{\mathbf g_v}=\varrho_v\,dt\,dx=n_v b_v\,dt\,du\,d\mu_{\gamma_v}$.
Pairing against the normalized $L_v$ leaves
$n_v\,dt\,d\mu_{\gamma_v}$ up to orientation. The section metric
is uniformly comparable to the Euclidean restriction by the
small slope. The slice form costs $O(\Lambda)$ and
$\chi_{AB}=b_v S_{AB}$ costs $O(K)$. Taking the full trace of
the Hessian equation in the null frame eliminates the slots
paired with $V$. This gives
$L_v(\operatorname{tr}\chi)=L_v(\log b_v)\operatorname{tr}\chi
-|\chi|^2-\mathbf{Ric}_v(L_v,L_v)$ with
$|\chi|^2=|\widehat\chi|^2+(\operatorname{tr}\chi)^2/2$.
In Gauss the two transversal terms in the Ricci contraction
cancel, leaving the screen formula in L20-01 after (11).

Both signed phases $\Psi_\epsilon=\epsilon\mathcal U(t,x,\epsilon\xi)$
launch at $x\cdot\xi$, with time derivative
$\beta_v\cdot\xi-\epsilon n_v|\xi|_{g_v^{-1}}$ there. The two
signs multiply to one in the mixed matrix, homogeneous of
degree zero. On $q=0$ this gives the two shifted-time flat phases,
including on a plane with nonzero physical shift. For a parallel
profile $F=f(z')$, $z'=x\cdot\omega-t$, put $V_0=m^{-1}dz'$.
Then $\mathbf g_v(V_0,\cdot)=(1+\ell(V_0)f_c')dz'$
for the coarse profile $f_c$. On the exact graph the same formula
holds with $f$. Both phases in the parallel test depend only on
$z'$ up to a constant, so both defects vanish. This verifies
the sign locally. The profile has infinite transverse volume.

From $\partial_\alpha V=H_vS_{\alpha\cdot}-U_v A_{\alpha V}$
and $1-(\ell+v)(U_v)=a_v^2$ one obtains
$\partial_\alpha\mathcal C=S_{\alpha U_v}+a_v^2 A_{\alpha V}$.
Thus $[d\mathcal C]_l\lesssim_l R$ and
$[\partial_\eta d\mathcal C]_l\lesssim_l P_M K+\Lambda$.
Charging $P_M$ to $\Lambda(t)$ here would require control of
$d\Lambda(t)$ for the next estimate. The pulse in L20-01 after
(12) has $D=c$ and $d\sup\Lambda=c\sqrt M$, a numerical
obstruction to that shortcut. By (R4) the actual bound yields
$\|d(hc)\|_{L^\infty_x C^1_\omega}\lesssim\Lambda/M$ for
$c=\mathcal C|_{\mathbb S^2}$. Riccati gives
$[\partial_t S]_l\lesssim_l MK+R^2$ by the next spatial order.
Consequently all terms of $\partial_{\alpha\beta}\mathcal C$
cost $C_lMR$ except the displayed $a_v^2 V^0 A_{ttt}$ in the
$00$ row. Its additional cost after multiplying by $h$ is at
most $C_l E^6\Lambda/M$ from (R2), of integral $C_l E^6 D/M$.

On the traces of (R3) shrink a symmetric interval by continuity
so that zero is a good anchor, $D$ is small and
$M\mathcal J\le\Lambda(0)$. Then $R(0)\simeq M\alpha$.
At launch $v$ vanishes identically on the slice, the Hessian of
$A$ has only the $00$ entry, curvature vanishes by Gauss, and
$S=\partial_t S=0$ by the spatial launch data and transport.
Hence uniformly in direction
$$
 \partial_t^2c(0,0,\omega)=
 2Q_p^{-1}\kappa\alpha^2H^2+O(M^2\alpha),\qquad
 h(0,0)=\iota\alpha/M .                                          \tag{R6}
$$
For $\iota=0$ the error improves to $O(M^2\alpha^2)$ since
$A_{tt}=\mathsf S_k(b'\cdot\partial_x(f^2))$ on the slice.
For either choice (R6) rules out a uniform $CMR$ bound.
For $\iota=1$ the other terms of eq:ray-wave cost $O(M\alpha^2)$
and $-H_q^{00}\ge1/2$. Thus the wave row itself divided by
$\Lambda R/M$ in absolute value is unbounded as $H\to\infty$
at fixed $M$. A fixed sufficiently large dyadic multiple
$\lambda$ of $M$ and further shortening accommodate both
frequency conditions. The lower bound does not exclude an
additional $K$ term or a bound after time integration.

For the upper estimates, the ambient null vector
$\mathcal E_v V$ pairs with the true unit normal to give
$-a_q Vh$ and restricts on the true tangent space to $du+c\,dh$.
Subtracting the normal projection gives the negative square
in L20-01 (13). Adding $h\,dc$ gives both remaining terms.
The wave row follows separately from
$\partial^2u=S+c\,\partial^2A$ and
$H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$ in the harmonic
chart. Thus for $\widetilde u=u+hc$ the respective absolute
costs are $C\Lambda R/M^2$ and
$C(K+\Lambda R/M+E^6\Lambda/M)$. Their $L^1_I L^\infty_{x,\omega}$
costs are $C\mathcal J/M$ and $C(D+D^2+\mathcal J)$ by (R4).
This also verifies the coarser $E^2 M^{-2\delta}\Lambda$ term in
L20-01. These bounds on the products allow scaled derivatives
on the coarse coefficients only, retaining $H_q,h,dh$ in
ordinary supremum.

**The restricted launch and count.** At its own anchor the
coarse operator in L20-01 (14) has output rows
$(\mathrm i|D_x|\psi,\partial_t\psi)$. Its first row is exactly
$(1,1)$ on the input band. The second row differs from $(-1,1)$
by a smooth scaled annular symbol of size $O(E)$ through four
frequency derivatives. On a larger periodic cube four integrations
by parts give coefficient suprema $O(E\langle m\rangle^{-4})$.
The exponent exceeds three, so summing translations followed by
multiplication proves the unrestricted output error in $L^2$.
Orthogonal projection and Neumann inversion give the stated band
inverse with $O(E)$ leakage. For the corrected launch a Taylor
expansion with assumed small $\lambda\|h\|_\infty$ would fail
already at $M=1$. Fix small height data supported near the two
carriers $\pm4\mathbf e_1$, with zero velocity, and use L13 §3.1.
Here $h(0)=F(0)\ne0$ independently of $\lambda$. Taking intervals
of length $\lambda^{-2}$ around zero satisfies both extra budgets
for large $\lambda$ and gives a good anchor at zero. On any
admissible nonzero tilt there is a direction $\omega$ with
$\ell(1,\omega)\ne0$. For it even $\lambda\|hc\|_\infty$
grows at launch since $v=0$ and $c=\ell(1,\omega)$ there.

Restricting a flow preserves its original constants. For the
horizontal low velocity data in L20-01, $w(0)=\sqrt{1-f^2}\,\omega$
and $\partial_t\mathcal Z(0)=-\partial_xw(0)$ is nonzero somewhere.
Thus shrinking about a nearby time leaves a fixed nonzero mixed
matrix difference while the new $D$ tends to zero. This checks
the need to distinguish a new launch.

For $M\le\lambda$, $M<C_0\lambda$, the length threshold is
$(C_0\lambda-M)/M^2$. The aperture
$\min(1,(\lambda d)^{-1/2})$ gives transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$.
The mass and length budgets are additive, and
$\sum_i D(I_i)\le D(J)$ by Cauchy–Schwarz on disjoint pieces.
Union of the three greedy cut sets gives the bound in L20-01,
including the initial piece. Arbitrarily many bursts obey this
same inequality. For bounded $\mathcal J(J)$ and
$M\simeq\lambda^{2/3}$ the count is $O(\lambda^{1/3})$ at high
frequency and the square root cost is $O(\lambda^{1/6})$.

## Boundary of the report

I found no remaining unsupported step in the two stated lemmas.
The first operator implication outside these calculations is
L20-01 (15). With $\Phi_\epsilon=\epsilon|\xi|\widetilde u
(t,x,\epsilon\xi/|\xi|)$, smooth amplitude supported on
$|\xi|\simeq\lambda$, and both additional frequency budgets,
the test is
$$
 \left\|(2\pi)^{-3/2}\int e^{\mathrm i\Phi_\epsilon}
        \sigma(t,x,\xi)f(\xi)\,d\xi\right\|_{L^2_x}
 \stackrel{?}{\lesssim}
 \sum_{|\alpha|+|\beta|\le15}
 \|(M^{-1}\partial_x)^\alpha(M\partial_\xi)^\beta
           \sigma\|_\infty\|f\|_{L^2_\xi}.                        \tag{R7}
$$
The first ordinary label derivative of the correction is
controlled. Further label derivatives in the present estimates
can cost powers of $P_M$, and scaled spatial derivatives of the
rough factors are unavailable.
One can test (R7) by comparing pairs of input frequencies and
using the difference of the vertical coefficients before taking
absolute values. The wave multiplier on a constant amplitude
has terms $-H_q(d\Phi_\epsilon,d\Phi_\epsilon)$ and
$\mathrm i\square_{\mathbf g}\Phi_\epsilon$ with factors
$|\xi|^2,\epsilon|\xi|$ on the two unsigned rows. The additional
variable-amplitude terms in L20-01 follow by the product rule.
The projected corrected launch at arbitrary times, the wave error
in operator norm, dispersion, transfer and slope mass improvement
remain separate. No unweighted endpoint result follows from the
inclusive range of $\gamma$ here.

The local check `python -B tools/check.py` passed. I also ran
`manuscript_tex` for rays dated 2026-12-25. It checked nesting,
25 equations, 38 references, 31 labels and all 326 source
annotations in the review copy. The [scale check](../../tools/scales.py)
(3C2D7010F297, powers at $s=8/3$) confirmed the arithmetic
at exponents $1/3,2/3$. These tests check consistency. Native
TeX layout remains unchecked.
