# L18-03 · Fresh review of projected chords and the averaged current

25 December 2026 · [Statement](L18.md) · [Conventions](../notes/notation.md)
· [Manuscript](../tex/chords.tex) · [Geometry](L18-01-geometry.md)
· [Energy](L18-02-energy.md)

## Findings and scope

I derived L18.1–2 from the graph equation, the five permitted
modules and elementary analysis before reading the drafts. The
L2 statements were comparison targets only.

| Claim | Referee finding |
|---|---|
| L18.1 and global distortion | Supported for all four columns and all admissible planes. Geometry alone allows every $j\ge0$ regardless of interval length. |
| L18.2 and eq:ch-flat | Supported on either closed half, including the localized $I^+=I+\iota[0,r/8]$. No prescribed size of $\mathcal I(J)$ enters. |
| eq:ch-jacobian, eq:ch-normalize and eq:ch-density-test | Supported with the signed contraction and positive Jacobian. The mean attains quadratic size on every plane. |
| Quadratic unprojected tail | False by (R3) below on smooth exact graphs. |
| Applying the sharper mean bound to the coordinate kernel difference | False by (R6) below. This supplies the calculation for the aside at lines 492–493 of the TeX. |

Use the smooth exact graph on the same physical slices in
$y=C_pX=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C(J,H^\infty)$ on a closed $0<|J|\le1$.
Take $2/3\le\gamma\le3/4$, $E=\sup_J\|q(t)\|_{H^{1+\gamma}}$
sufficiently small, $\delta_p=E(|p|+E)$. Constants use only
the plane bounds, cutoff and fixed profiles, and $C_0$ for
$|R-P|\le C_0r$. Use positive component lengths in $dt,dx$.
Keep $Q(p+C_p^Tq)\ge Q_p/2$, $T=-nH_q\,dt$,
$\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
Time partials use increasing time, taken from inside the relevant
interval at a face.

## Independent differentiation

Let $r=2^{-j}$, $d_l=\|P_lq(t)\|_\infty$,
$B^2=\sum_{l\ge0}2^l d_l^2$, $\mathcal I(K)=\int_K B^2$.
Write $\mathcal E_v h=(C_p^{-1}h,(\ell+v)(h))$,
$\ell=C_p^{-T}p$, $\mathcal B_j=\mathcal E_{s_j}e^{(j)}$,
$\mathcal B=\mathcal E_q e$, $v=s_j(P)$, $\widehat e=e^{(j)}(P)$.
Set $C=m^{-1}\mathcal B_j(P)^T\bar m$. Pairing directly gives
$$
 C\mathcal E_\sigma=\widehat e^{-1}(I+U_v\otimes(\sigma-v)),
 \qquad C\nu_\sigma=a_\sigma\widehat e^{-1}H_v(v-\sigma).
$$
For $h=R-P=(\tau,z)$ the immersion displacement $W$ equals
$\mathcal E_v h+Z_{\rm ht}\epsilon_F$. Hence
$CW=\widehat e^{-1}(h+U_v\epsilon_F)=r\vartheta$ and
$\bar m(\nu_v,W)=a_v\epsilon_F$. Integrate $q$ on the segment
to bound $|\epsilon_F|\lesssim E|h|$. Since $|U_v|\lesssim |p|+E$
and $\widehat e^{\pm1}=I+O(\delta_p)$, both
$|r\vartheta-h|\lesssim\delta_p|h|$ and
$|\partial_R(r\vartheta)-I|\lesssim\delta_p$ follow.

Write $K_{j,c}=\mathbf D^{s_j}_{e_c(P)}e^{(j)}(P)$ and
$\dot v=(e_c s_j)(P)$. Differentiating the rows of $C$ by
the ambient product rule gives for $\mathcal D_c=e_c^P+e_c^R$
$$
 r\mathcal D_c\vartheta
 = C(\mathcal B(R)-\mathcal B(P))_c
 +m^{-1}K_{j,c}^T\mathbf g_v(h+U_v\epsilon_F)
 +a_v^2 m^{-1}\widehat e^T\dot v\,\epsilon_F .                 \tag{R1}
$$
The second term equals $-\widehat e^{-1}K_{j,c} r\vartheta$ by
orthonormality. The last includes both normal pairings.
This checks L18-01 (6) and L18-02 (E3). In coordinates
$dU_v[\dot v]+U_v\dot v(U_v)=a_v^2 H_v\dot v$ gives the
same sign. The actual $\partial_t s_j=\mathsf S_j\partial_t q$
is covered by eq:frame-main, including high inputs with low output.

Put $I_*=[t,t']_*$ and $S=\sqrt r(B(t)+B(t'))+\sqrt{\mathcal I(I_*)}$.
The sums $\sum_{l>j}2^{-l}=r$ and
$\sum_l\min(2^l,2^j)^2 2^{-l}\le3/r$ give a tail $\sqrt r B$
and derivative $O(r^{-1/2}B)$ respectively. Move first along
$z$ at $t$, then along $\tau$ at $x+z$, integrating in unsigned
length. The integral of $B$ costs at most
$|z|B(t)+\sqrt{|\tau|\mathcal I(I_*)}$.
Thus $\int|\partial s_j|+\sup|s_j-v|\lesssim S$,
$\int B^2\lesssim S^2$ and $|\epsilon_F|\le\int|q-v|\lesssim rS$.
The moving terms of (R1) cost $O(rB(t)^2+\sqrt r B(t)S)$.
With $C$ fixed, $|C\partial\mathcal B_j|\lesssim B^2+|s_j-v||\partial s_j|$,
so the resolved variation costs $O(S^2)$ as well.

At either end put $V_l=\mathcal E_{s_l}Y_l$ and take $C_l$
as in eq:ch-frame. The two product rules in the drafts agree,
$$
 \Delta_l\mathcal B=(\Delta_lV)C_l+V_{l-1}\Delta_l C
             =(\Delta_lV)C_{l-1}+V_l\Delta_l C ,              \tag{R2}
$$
where $\Delta_l C=C_l-C_{l-1}$ is the Gram normalization increment.
Here $\Delta_lV=a_{s_l}\nu_{s_l}\otimes(q_l\circ Y_{l-1})$.
Removing a spacelike normal gives the negative Gram increment in
eq:ch-step and $|\Delta_l C|\lesssim d_l^2$. For $l>j$,
$|C\nu_{s_l}|\lesssim S$ at **both** ends. Each projected
tail costs at most $C'\sum_{l>j}(Sd_l+d_l^2)\lesssim S^2$.
Dividing (R1) by $r$ gives L18.1.

## Exact tests and their limits

For the tests of frequency radius $R_0\le4M$, $M=2^j$,
use eq:frame-series with data multiplied by a fixed $L_0>2e^4$,
keeping the enlarged $H^{1+\gamma}$ norm small. The induction
on each degree precedes summation. Scaling back by $L_0^{-n}$
gives the original norm times $(2L_0)^{1-n}n^{-2}e^{nR_0|t|}$.
On $|t|\le1/M$ this absorbs any fixed spatial order.
The solved rows ensure time smoothness and compatibility by
integrating the temporal component. In variables $(Mt,Mx)$
with height $MF$, homogeneity from a fixed larger amplitude
gives an $O(d^2)$ remainder after the free slope in every fixed
scaled Sobolev norm for fixed profiles of amplitude $d$.
At $p=0$ the quadratic degree vanishes. Merely decreasing
the amplitude in the original $2^{1-n}$ bound would leave
the convergence ratio unchanged.

Use $F(0)=0$, $q(0)=W\,dt$, $W=d f_1(Mx)$,
$d=\alpha M^{1/2-\gamma}$ with $\alpha>0$ small and
$\operatorname{supp}\widehat f_1\subset\{2<|\xi|<3\}$ as in
eq:ch-data. Then $E\simeq\alpha$ by scaling. In scaled
variables Bernstein and the $H^3$ bound give
$d_l\lesssim d\min((2^l/M)^{3/2},(M/2^l)^{3/2})$.
Thus $\sup_J B^2\lesssim Md^2$, $\mathcal I(J)\lesssim d^2$
on $[0,r]$ or $[-r,0]$. At most two face blocks contribute
and $B(0)^2\simeq Md^2$.

On this face $v=0$, $\widehat e=I$ and $K_{j,c}=0$ including the
time row by the recurrence and normalization. The spatial columns
are fixed by every projection. With $\kappa=\ell_0$ and
$D(W)=1-2\kappa W-(1-|\ell_{\rm sp}|^2)W^2$, orthogonality gives
$$
 e_0=\frac{(1,-W\ell_{\rm sp})}{\sqrt{D(W)}},\qquad
 C\mathcal B_{\cdot 0}=\frac{1-\kappa W}{\sqrt{D(W)}}\partial_t,
 \qquad
 \bar m(\nu_0,\mathcal B_{\cdot 0})=\frac{a_0 W}{\sqrt{D(W)}} .   \tag{R3}
$$
Since $(1-\kappa W)^2-D(W)=a_0^2 W^2$, the two values $W=d,0$
give a projected difference of order $d^2$ and a discarded
normal difference of order $d$. At equal times $\epsilon_F=0$.
Thus $|\mathcal D_0\vartheta|\simeq Md^2$ and estimating the
ambient difference first loses a factor $d^{-1}$. This is
uniform since $a_0$ is bounded above and away from zero.

The supplementary tests have the following scope.

- L18-01 (12) uses a transverse-constant null wave for an algebraic
  check. For $p=0$, $u=x\cdot\omega-t$, $F=f(u)$, $\xi=du$,
  $(\xi^\sharp\otimes\xi)^2=0$ gives
  $e^{(j)}=I-\sigma^2\xi^\sharp\otimes\xi/2$ for $s_j=\sigma\xi$.
  Differentiating $r\vartheta=h+\xi^\sharp(\sigma\Delta F-\sigma^2\xi(h)/2)$
  with $e_cu=\xi_c$ gives (12), with $b^{-1}=n$ and $L'=\xi^\sharp$.
  This profile lacks spatial $L^2$ decay. The plane $q=0$ gives
  $r\vartheta=h$, $\mathcal D_c\vartheta=0$ and $n=b=1$.
- L18-01 (13)–(16) and L18-02 following (E6) test interior
  displacements. For their nonnegative normalized Fourier density,
  $1/32<|s|<1/16$ gives
  $|(\cos(s|D|)f_1)(y)|\le\cos(1/16)<1$, also with outer
  radius four. At $P$ the mixed rows vanish after cutoff and
  $\partial_t(s_j)_{\rm t}=O(Md^2)$. The moving contribution
  is $O(d^3)$. At $R$ the projected spatial part of column zero
  is $O(d^2)$ by cancellation of $-U_0\otimes q$ in the frame.
  Its projected time component is
  $1+a_0^2 q_{\rm t}^2/2+O(d^3)$ by its signed square.
  The gap persists inside either profile for small data. This
  is a pointwise lower bound, with no conclusion about signed
  averages or energy changes. The energy draft specializes
  this test to the horizontal plane when admissible.
- For the spatial even height in L18-01, Section 5, all face
  blocks kill $\partial_t$ and vanish at the origin. The endpoint
  term of (R1) for $c=0$ vanishes. The low cutoff passes
  $AM\Delta f$, giving the stated
  $-a_0^2A^2\Delta f(0)(f(y)-f(0))\partial_t+O(A^3)$
  for $r\mathcal D_0\vartheta$. This isolates the moving term.
  The tests leave open whether the segment mass can separately
  be omitted. The global distortion test is checked again below.

## Support, signed determinant and the mean

For the averages take $j\ge1$, $r\le|J|$, $\iota=1,-1$ on the
first and second closed halves respectively. With the profiles of
eq:ch-profiles and $|\vartheta|\le\sqrt{17}/16$, global distortion
(take the relative error at most $1/64$) forces
$|h|<r/3$, $r/64<\iota\tau<r/8$, also for profile derivatives
and flat tests. The far input face is at least $3r/8$ away even
for $r=|J|$. For fixed $\theta$ in the supports,
$h\mapsto r\widehat e\theta-U_v\epsilon_F(P,P+h)$ maps the
corresponding closed displacement region to itself by smallness,
with Lipschitz constant $O(\delta_p)$. This yields coverage and
uniqueness. The same Lipschitz bound on the slab gives global
injectivity.

Write $\xi_*=q(R)-v$, $A=I+U_v\otimes\xi_*$,
$d_*=\det A=1+\xi_*(U_v)>1/2$. Since
$\mathbf g_{q(R)}=A^T\mathbf g_v A+a_v^2\xi_*\otimes\xi_*$
and $A^{-T}\xi_*=\xi_*/d_*$, taking determinants gives
$$
 \det(r\partial_R\vartheta)=\varrho_v d_*,
 \qquad
 \frac{dV_{\mathbf g}(R)}{r^4d\vartheta}=J_*=
 \frac{\varrho_{q(R)}}{\varrho_v d_*},\qquad
 J_*^2=1+\frac{a_v^2 H_v(\xi_*,\xi_*)}{d_*^2}.                 \tag{R4}
$$
The contraction can be negative. The positive square root gives
$|J_*-1|\lesssim|\xi_*|^2\lesssim\min(E^2,S^2)$. Change back
to $r^{-4}dt'\,dy'$ with bounded factor for the $S^2$ estimate.
The term $r B(t')^2$ costs at most a constant times
$\mathcal I([t,t+\iota r/8]_*)$ after spatial integration.
The profile integrals $0,1$ give eq:ch-normalize with
$\mathcal N_*\ge1/2$.

For the sharp mean test use $f_1(y)=\psi_0(\epsilon y)\cos(\omega y_1)$,
$\omega=5/2$ as in Section 3.1. In scaled variables the free
slope divided by $d$ is within $O(\epsilon)$ of
$(\cos(\omega y_1)\cos(\omega s),-\sin(\omega y_1)\sin(\omega s),0,0)$
on $|y|,|s|\le1$, by the bounded first moment of the centered
Fourier profiles before rescaling. The nonlinear slope error is
$O_\epsilon(d^2)$ by the series. At $P=0$ the inverse displacement
is $\theta+O_\epsilon(d)$ in these variables, since the scaled
slope is $O_\epsilon(d)$ and $v=0$. Thus (R4) gives
$$
 J_*-1=-\tfrac14 a_0^2 d^2
 (\cos(5\theta^1)+\cos(5\theta^0))
 +O(\epsilon d^2)+O_\epsilon(d^3).                              \tag{R5}
$$
Both cosines are positive on the supports. Against $K^\iota$
only the spatial cosine survives, with integral
$25\int g_*(z)\cos(5z_1)\,dz\ge25\cos(5/4)>0$.
Against $K_*^\iota$ both survive with the same sign. The errors
are uniform on fixed compact supports. Fix $\epsilon$ first and
then take $\alpha$ in the data small. Thus
$-\mathcal N\simeq1-\mathcal N_*\simeq-\alpha(P)\simeq d^2$
on every plane for both signs. This attains the local scale
$rB(0)^2$ and, at fixed $M$, the $E^2$ power. It does not
separately force the mass term in eq:ch-normalize.

## Counterexample for the coordinate difference

For a direct check of lines 492–493 take a real Schwartz velocity
$dV_0(x)$ of Fourier support in the unit ball, $V_0(0)=1$,
zero initial height, $0<|d|\ll1$ and $\kappa d\ge0$.
Use eq:frame-series at radius one on $[-1/4,1/4]$ and select
$J=[0,1/4]$ or $[-1/4,0]$. This fixes one smooth exact
graph with $E\simeq|d|$. At $P=0$, $v=q(P)$ and $\widehat e=e(P)$
at every scale. Put $D=D(d)$ from (R3). Then
$\varrho_{q(P)}=\sqrt D$ and $\widehat e^{-1}\theta=\theta+\theta^0 a$,
where $a=(\sqrt D-1,d\ell_{\rm sp})$. In particular
$(\partial_R(r\vartheta)-I)\partial_t=a$ at $R=P$.
Since $1-|\ell_{\rm sp}|^2=(1+|p_{\rm sp}|^2)^{-1}$ and
$|\ell|\simeq |p|$, the sign choice gives
$|a|\simeq |d|(|p|+|d|)\simeq\delta_p$. This checks the
global distortion test of L18-01.

Take $R=P+r\theta$ in the closed displacement region, with
$r\downarrow0$ dyadically. Smoothness gives $\epsilon_F=O(r^2)$
and the mean correction tends uniformly to zero by (R4).
For $K=K^\iota$ one gets uniformly there
$$
 r^4\varrho_{q(R)}\mathcal K(P,R)-K(\theta)
 \longrightarrow
 (1+a^0)K(\theta+\theta^0 a)-K(\theta)
 =a\cdot\partial_\theta(\theta^0K)+O(|a|^2).                  \tag{R6}
$$
At a maximizer of $|K|$ the modulus of the limit is at least
$(1-\sqrt D)\|K\|_\infty>0$ while
$rB(0)^2+\mathcal I([0,\iota r/8]_*)\to0$.

The coordinator's proposed uniform strengthening follows too.
For a unit direction $\omega\in\mathbb R^4$,
$\|\omega\cdot\partial_\theta(\theta^0 K)\|_\infty>0$.
Otherwise $\theta^0K$ would be constant along each entire line
in direction $\omega$, impossible by compact support and
nonvanishing. The derivative is supported in the displacement
region. Its norm is continuous in $\omega$ and hence bounded
below on the sphere for each of the two signs. Taylor's remainder
is uniform there. Thus the limiting supremum in (R6) is
$\simeq\delta_p$ uniformly as $p$ approaches zero as well.
In particular even the $E^2$ bound alone fails at fixed nonzero
tilt as $d\to0$ with $r$ sufficiently small after each $d$.
The integral of the difference still vanishes. This test gives
no lower bound for the operator applied to $w$.

## Commutation, local estimates and the current

Fix a closed positive-length $I\subseteq J^\iota$.
For every allowed displacement $I\subseteq I^+\cap(I^+-\tau)$,
$I^+=I+\iota[0,r/8]\subseteq J$. The adjoint of $e_c^R$ is
$-e_c^R-\mathbf D_\alpha e_c^\alpha(R)$ in the input graph
volume. The kernel of $[e_c,\mathcal T]$ is therefore
$\mathfrak C_c\mathcal K=(\mathcal D_c+\mathbf D_\alpha e_c^\alpha(R))\mathcal K$.
There is no boundary term. Write
$A_r(t)=r^{-1}\mathcal I([t,t+\iota r/8]_*)$.
For each of $Z,Z_*$ the commuted kernel is bounded by
$Cr^{-4}(B(t)^2+B(t+\tau)^2+A_r(t))$ on the support by (R1)
and the full connection estimate. Their integrals give the
derivatives of $\mathcal N,\mathcal N_*$, bounded by
$C(B(t)^2+A_r(t))$. Thus
$e_c\alpha=(e_c\mathcal N-\alpha e_c\mathcal N_*)/\mathcal N_*$
obeys that bound and the extra kernel term $-(e_c\alpha)Z_*$
is admissible. Both $\mathcal K$ and $\mathfrak C_c\mathcal K$
kill constants in graph volume. In $dt'\,dy'$ the difference
in eq:ch-difference has integral zero and size
$O(\delta_p r^{-4})$ by distortion, the density bound and (R4).

Let $D_j=D_j(I^+)$ from eq:ch-sizes, with the separate suprema
inside each $b_l(I^+)$. Use $w_{ab}=\Theta(e_a,e_b)$ and
$\mathcal S=(m^{ca}e_c w_{ab},e_c w_{ab}-e_a w_{cb})$, without
a density factor. At fixed $h$, eq:tr-difference gives
$$
 \sup_I\|\delta_h w\|_2\lesssim D_j,\qquad
 \int_I\|\delta_h\mathcal S\|_2\,dt\lesssim\mathcal I(I^+)D_j .
$$
These use input increments of both fields, a factor $2^{l-j}$
for $l\le j$ and both values for $l>j$. Low outputs and the ball
are included. The three commutator coefficients have time costs
at most $1,1,1/8$ times $\mathcal I(I^+)$ by translation and
Fubini. Arbitrarily many disjoint bursts contribute additively.
The drafts' symmetric window on $J$ gives $1,1,2$ instead.
Subtract constants, use Minkowski in $x$ at fixed $h$, take the
specified time norms, then integrate the $O(r^4)$ displacement
volume. This proves eq:ch-flat, the field bound and eq:ch-source.
No orthogonality of averages or smallness of mass enters.
The numerical diagonals of L18-02 (E14) have exponents
$1-\gamma,\gamma$ after weighting, both bounded away from zero.

The order of operations matters. For a toy source
$m_*\rho(m_*(t-t_0))f(x)$ with smooth compact $\rho$, $\rho(0)=1$,
$\|f\|_2=1$, each translated difference costs at most
$2\|\rho\|_1$ in $L^1_tL^2_x$. Choosing $\tau=t_0-t$ in an
allowed time window of width comparable to $r$ inside the slab
gives cost $\gtrsim m_*r$ with the supremum inside the integral
as $m_*\to\infty$ at fixed $r$. This tests an inference from
translation norms alone.

For $G_b(e_a)=V_{ab}=\mathcal T w_{ab}$ the scalar contractions
of $e_cV_{ab}$ are the averaged scalar sources plus commutators.
Subtract $m^{ca}G_b(\mathbf D_{e_c}e_a)$ and $G_b([e_c,e_a])$
in the trace and curl respectively. Both cost $O(B^2 D_j)$ in
$L^2_x$ by torsion freeness and the frame estimate. This gives
$\sum_b\|\mathcal L G_b\|_{L^1_I L^2_x}\lesssim\mathcal I(I^+)D_j$.

With $S_b=G_b\otimes G_b-\mathbf gH_q(G_b,G_b)/2$ and
$\mathfrak j^\alpha=-\sum_b S_b^\alpha{}_\beta e_0^\beta$,
$n\mathfrak j^0=\sum_b S_b(T,e_0)$. The upper face enters positively.
The density $2\varrho_q\mathfrak j^0$ in $dx$ equals
$|V|^2+O(\delta_p)|V|^2$. Its integral $\mathcal M$ satisfies
eq:ch-mass by eq:cur-comparison since the forms are locally smooth
through the faces and $\sup_I\|G\|_2\lesssim D_j$.
Integrate the regularized square root in either direction before
letting the regularizer go to zero. Comparing each face once
proves the last line of eq:ch-main with coefficient one.
At zero mass the frozen quadratic form expansion in L18-02
after (E18) also holds. For a fixed graph and $j$ the smooth
kernels through two output derivatives are uniformly bounded
with compact displacement support, giving $C^1_tL^2_x$ by
convolution majorants. Then $G(t_*)=0$ and its spatial derivatives
vanish, so the right and left slopes of $\sqrt{\mathcal M}$ are
$\pm\sqrt{\mathcal M_{t_*}[\partial_tG(t_*)]}$ on the available
sides. The quantitative estimate requires no two-sided derivative
at zero.

## Boundary and references

I found no unsupported inference in either main proof. The first
missing comparison beyond the reviewed estimates is, for each
column and $t\in J^\iota$, $\psi_r(z)=r^{-3}\psi(z/r)$,
$\mathcal D f=(\operatorname{div}_x f_{\rm sp},\partial_x f_0)$,
$$
 \left\|\int\zeta(s)\,\psi_r*
   \big(w(t+\iota rs)-e^{\iota rs\mathcal D}w(t)\big)\,ds\right\|_2
 \stackrel{?}{\lesssim}\delta_p D_j(J).
$$
A sufficient next test is the slice residual
$\|\psi_r*(\partial_t-\mathcal D)w\|_2
\lesssim\delta_p r^{-1}D_j(J)$ followed by flat Duhamel.
The two traces at the midpoint still require comparison.
Stationary modes, annular recovery, leakage, the output ball,
$r>|J|$ and final summation are outside this review.
There is no use of the failed differentiated spatial commutator
bound or deduction of integrated mass control from one trace.

The local command `python -B tools/check.py` passed. This checks
links, conventions and arithmetic. The analytic review above
is independent of the automated tests.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L18](L18.md) | L18.1–2 | 9308417FB391 |
| [TeX](../tex/chords.tex) | Full text, lines 1–693 | B8FFB05CA7B9 |
| [Geometry](L18-01-geometry.md) | Sections 1–8 | AEC07125841E |
| [Energy](L18-02-energy.md) | E1–E19 and tests | 683A3D65C1F6 |
| [Frame](../tex/frame.tex) | eq:frame-chart through eq:frame-solved, eq:frame-main, eq:frame-projection, eq:frame-recurrence, eq:frame-normalization, eq:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots, eq:src-form, eq:src-main | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-increment, eq:tr-difference, eq:tr-average | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-first, eq:cur-comparison, eq:cur-one, eq:cur-div | 726E074326D3 |
| [Reconstruction](../tex/reconstruction.tex) | eq:rec-coeff, eq:rec-main, eq:rec-failed | A3C6ECB7473C |
| [L2](L2.md) | A–B, C for next test only | 585378C78709 |
| [L2 synthesis](L2-04-result.md) | (2)–(6) and half-interval mass as claims | D13B131FD99B |
