# L5-03 · Independent review of angular area and observation

24 December 2026 · [Card](L5.md) · [Conventions](../notes/notation.md)
· [Angular proof](L5-01-angular.md) · [Observation proof](L5-02-observation.md)
· [Result](L5-04-result.md)

## Verdicts and scope

I derived the angular and time estimates from the card before reading
the three L5 drafts. My findings are as follows.

* **(L5.1) supported.** The first unscaled label derivative suffices
  down to positive widths $\nu\ge\mathcal J([s,t])/M$. The additional
  (A11) is supported, including every $\nu>0$ when $MS_0\ge1$.
  The proposed scalar step immediately after (A11) for $MS_0<1$
  is **false on smooth exact graphs**, by (R5) below. The area at
  unrestricted smaller widths in this last case remains unresolved.
* **(L5.2) supported** for every pair of rows of one sign, including
  (A12), (O4)–(O5) and the angular restrictions in L5-04 (6).
  Cross-sign decay is **false** even on a plane.
* **(L5.3) supported** for every measurable observation set. The
  positive measure, cap and sampling variants (O6)–(O9), L5-04
  (7)–(9), including the Lorentz bound, are supported. The plane
  lower bounds are worst cases over inputs and intervals. The
  parallel calculation (O12) and the actual slope tests (O13)
  have the narrower scopes explained below.

Use the original graph slices in $y=C_pX$, renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$. Fix a smooth exact
graph with $q=dF\in C(J,H^\infty)$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$. For closed $I\subseteq J$,
$0<d_I=|I|\le|J|\le1$, dyadic $\lambda\ge2$, $1\le M=\mu_k\le\lambda$,
take
$$
 A=\sum_l\min(M,\mu_l)\|P_l q(t)\|_\infty,\quad
 \mathcal J(K')=\int_{K'} A^2/M\,dt,\quad \mathcal J=\mathcal J(I),
 \quad D=\sqrt{Md_I\mathcal J},\quad P_M=1+Md_I .
$$
Assume $MP_M\le C_0\lambda$, $D,(\lambda/M)\mathcal J\le\eta_0$.
One common interior $t_*$ satisfies $d_I A(t_*)^2\le2M\mathcal J$.
Use $dt,dx$, unitary Fourier transform and positive component norms.
Only observation may use a different time measure. Constants and
smallness thresholds allow the plane bounds, $C_0$, fixed cutoffs,
annuli and displayed exponents. All upper estimates are uniform in
the remaining parameters, higher norms, truncations, both signs and
both faces. In particular no lower bound on $\lambda d_I$ is used.

## Area from the transported labels

Write $a=\mathsf S_kF$, $v=da$, $h=F-a$ and take the L3-04
choice $i=0$. Both $Q(p+C_p^T q)$ and $Q(p+C_p^T v)$ are at least
$Q_p/2$ since $|q|+|v|\lesssim E$. For the phase launched from
$x\cdot\eta$ on $\mathbf g_v$, let $Z=\partial_\eta\mathcal U$,
$B=\partial_x Z$ with label index first. On the unit sphere,
$u=\mathcal U$, $V=L'_v=H_vdu$, $b_v^{-1}=-T_v(u)$,
$L_v=b_vV=T_v+N_v$, $W=V/V^0=n_vL_v=(1,w)$.
Indeed $V^0=b_v^{-1}/n_v$ on the future branch with shift retained.
Use $c=(\ell+v)(V)$ and $\widetilde u=u+hc$. The coarse tangent
$(C_p^{-1}V,c)$ pairs with the exact tangent over $Y$ to give
$du(Y)+c\,dh(Y)$. The extra $h\,dc$ in $d\widetilde u$ prevents
using that pairing as the full differential.

Set $\Delta=D+D^2$, $\sigma_*=E+\Delta$, $K=A(t_*)+M\mathcal J$.
L3-04 (1), (4)–(7), (10) give $WZ=0$, $|B-I_3|\lesssim\Delta$,
$\|w-\omega\|_{C^1_\omega}\lesssim\sigma_*$,
$|\partial_xw|\lesssim A+K$ and $\int_I(A+K)\lesssim\Delta$.
For the degree-one extension $\mathcal C$, with
$S=(\mathbf D^v)^2\mathcal U$, one has
$d\mathcal C=S(U_v,\cdot)+a_v^2\partial^2a(V,\cdot)$.
The first label derivative costs $P_MK$ on $S$ and $O(1)$ on $V$.
Thus
$$
 \|d(hc)\|_{C^1_\omega}
 \lesssim A/M+(A/M^2)(P_MK+A)\lesssim A/M ,
 \qquad P_MK/M=K/M+d_IK\lesssim EM^{-\delta}+\mathcal J+\Delta .
$$
Using $P_M A$ here would require extra control of $d_I A(t)$.
The scalar pulse in L5-01 after (A2) has $D^2\lesssim\alpha^2$,
$(\lambda/M)\mathcal J\lesssim L_0\alpha^2$ but peak
$\alpha\sqrt M$ on the unit interval.

Exchange events so $t\ge s$, $\tau=t-s$, $R=|x-y|$, $S_0=R+\tau$,
$[f]=f(t,x)-f(s,y)$. Integrate on the straight segment. Its spatial
speed $R/\tau$ gives
$$
 |[h]|+\|[hc]\|_{C^1_\omega}\lesssim S_0 e_{st},\qquad
 e_{st}=\min\left(EM^{-\delta},
                  \sqrt{\mathcal J([s,t])/(M\tau)}\right).       \tag{R1}
$$
Use only the first entry for a spatial segment. For $\tau>0$ the
second follows from $\int_s^t A/M\le\sqrt{\tau\mathcal J([s,t])/M}$.
In particular the correction difference near $R=\tau$ has this last
size, even if the segment intersects several peaks.

Launch the ray at $(s,y)$ using the original $W$. For a unit
label tangent $e$, $\dot J_l=\partial_xw J_l+\partial_e w$,
$J_s=0$ gives $|J_l|\lesssim l-s$ then
$|J_t-\tau e|\lesssim\sigma_*\tau$. Thus
$X_t=y+\tau\omega+r(\omega)$ with
$\|r\|_{C^1_\omega}\lesssim\sigma_*\tau$.
Transport gives $[Z]=\bar B(x-X_t)$ for the chord average at $t$.
Launching backwards from $x$ gives the L5-04 (4) sign instead.
For $f=[\widetilde u]$, $G=[\partial_\eta(\mathcal U+h\mathcal C)]$,
Euler and the label derivative at the fixed events give
$f=\omega\cdot G$, $f'=\omega'\cdot G$ along any meridian. More
generally the following argument applies whenever
$$
 G=B_0(x-y-\tau\omega+r_0)+r_1,\qquad
 |B_0-I_3|+\|r_0\|_{C^1_\omega}/S_0\le b_*,
 \qquad |r_1|\le a_* S_0                                     \tag{R2}
$$
with $a_*,b_*$ small and $S_0>0$. The choices above are
$B_0=\bar B$, $r_0=-r$, $b_*=C\sigma_*$, $a_*=Ce_{st}$ since the
Euclidean homogeneous gradient is the sum of the angular gradient
and the radial value times $\omega$.

Assume $\nu/S_0$ small. For $R<\tau/2$ the strip is empty by
$f=(x-y)\cdot\omega-\tau+O((a_*+b_*)S_0)$. For $R\ge2\tau$ it
lies in $|z|<3/4$, $z=\omega\cdot(x-y)/R$. At fixed azimuth
$\partial_z f\ge R/2$ since $|\partial_z\omega|\le2$ and
$\partial_z\omega\cdot\omega=0$. This includes equal times.

For $\tau/2\le R<2\tau$ take the pole $\omega_0$ in the direction
of $x-y+r_0(\omega_0)=r_*\omega_0$. Normalization costs $C/R$
in chord distance and the sphere arc is at most $\pi/2$ times
its chord, giving a contraction. We have $r_*\simeq S_0$.
At distance $\theta$ from this pole the vector before $B_0$ is
$r_*\omega_0-\tau\omega+O(b_*S_0\theta)$. Therefore, for
$d_*=r_*-\tau$ of either sign,
$$
 |f-r_*\cos\theta+\tau|+|f'+r_*\sin\theta|
 \lesssim b_*(|d_*|+S_0\theta)+a_* S_0 .
$$
The strip excludes $\theta\ge2\pi/3$. On it the value bound gives
$|d_*|\lesssim\nu+S_0(\theta^2+b_*\theta+a_*)$ by absorption.
Thus $-f'\gtrsim S_0\sin\theta$ there outside
$\theta<C_*(\nu/S_0+a_*)$, for $C_*$ large and then small
$b_*,a_*,\nu/S_0$. Integrate the negative derivative of $f$
clipped to $[-\nu,\nu]$ on the remaining meridian. It vanishes
off the strip almost everywhere and the boundary levels are null
by strict derivative away from the poles. Its integral is at most
$2\nu$. Using $d\omega=\sin\theta\,d\theta\,d\varphi$ and adding
the cap gives
$$
 |\{|f|\le\nu\}|\lesssim\min\left(1,\nu/S_0+
   \mathbf1_{\{\tau/2\le R<2\tau\}}a_*^2\right).              \tag{R3}
$$
The full area covers large widths and is exact on the diagonal.
With (R1), $a_*^2\lesssim\mathcal J([s,t])/(M S_0)$ near the cone,
which suffices for (L5.1). For $\lambda S_0\le1$ the area alone
suffices there. This verifies (A3)–(A7) and L5-04 (2)–(5).

A value-only inference fails. In L5-01's flat artificial phase
with $M=1$, $A=\alpha\lambda^{-1/2}$, $z=1-\omega\cdot\omega_0$,
adding $t z\chi_0(z/A)$ cancels the entire phase difference on
$z\le A$ at displacement $(1,\omega_0)$. The area is $2\pi A$
while $\mathcal J=\alpha^2/\lambda$. The first angular derivative
of the time row has size $\simeq\sqrt A$ at $z=A/2$. This tests
the weakened input only.

## Vertical displacement in (A8)–(A11)

Let $m_h=M\sup_{I,x}|h|$. When $Md_I\ge1$, in every subinterval
of length $1/M$ there is a point with $A\le M\sqrt{\mathcal J}$.
Integrating the time derivative of $h$ from it gives
$m_h\lesssim\sqrt{\mathcal J}$. On shorter intervals $P_M<2$.
Thus $P_Mm_h^2\lesssim E^2+\mathcal J+D^2$.

Put $a_\omega=U_v^{\rm sp}-w U_v^0$. Direct differentiation gives
$\partial_\eta\mathcal C=B a_\omega$ by $WZ=0$.
The coordinate identity
$\partial_\alpha V=H_v S_{\alpha\cdot}-U_v\partial^2a(\partial_\alpha,V)$
from L3-02 (R6) yields
$\|d a_\omega\|_{C^1_\omega}\lesssim A+P_M K$ by division by
$V^0\simeq1$ and $|dU_v|\lesssim A$. This identity requires no
third time derivative estimate. Write $b'=\sigma_*+\mathcal J$
and use $\|\cdot\|_*=\sup|\cdot|+P_M^{-1}\sup|D_\omega\cdot|$.
For fixed $z$, $|Mz|\le m_h$, set
$$
 \mathcal R(z)=Z+B z a_\omega-Z(t,x+z a_\omega,\omega).
$$
Its integral Taylor remainder involves $\partial_x B$ at the
displaced points. L3-04 (6) gives
$\|\partial_x^j B\|_*\lesssim M^j\Delta$ for $1\le j\le3$.
From $WB=-B\partial_x w$ one has
$\|\partial_t\partial_x^j B\|_*\lesssim M^{j+1}b'$ for $j=1,2$.
Indeed the transport part costs $M^{j+1}\Delta$, and product
terms cost $C M^j(A+K)$. A scaled label derivative on a displaced
point inserts at most $C|z|/P_M$ times an extra spatial derivative.
Consequently
$$
 \|\mathcal R(z)\|_*\lesssim M\Delta z^2,\quad
 \|\partial_z\mathcal R(z)\|_*\lesssim M\Delta|z|,\quad
 \|d_{t,x}\mathcal R(z)\|_*\lesssim M^2 z^2 b' .
$$
For the middle bound subtract the two $B$ matrices and apply
to $a_\omega$. In the last bound the derivatives keep $z$ fixed.

Use the chord and forward ray now at endpoints shifted by
$h a_\omega$. Their extra initial ray variation is $O(m_h/M)$.
After subtraction of the initial variation, the extra error in
the ray increment is bounded by
$C(m_h/M)\tau\sup_I(A+K)\lesssim b'\tau$.
The new chord average $B'$ has $|B'-I_3|\lesssim\Delta$ and
$\|D_\omega B'\|_\infty\lesssim P_M\Delta$ since
$M(\tau+m_h/M)\lesssim P_M$. Also
$\|[h a_\omega]\|_{C^1_\omega}\lesssim b'S_0$.
These give the first two terms of (R2) after displacement. For
the remainder difference, change $z$ at $(t,x)$ from $h(s,y)$ to
$h(t,x)$, and change the event at fixed $z=h(s,y)$. The two costs
in $\|\cdot\|_*$ are $C\Delta m_h|[h]|$ and $C S_0 m_h^2 b'$.
Multiplication by $(B')^{-1}$ costs $O(1)$ in this norm, so the
second term goes inside $r_0$ at ordinary $C^1_\omega$ cost
$C P_M S_0 m_h^2 b'\ll S_0$. The first can also go inside if
$MS_0\ge1$, using $|[h]|\le2m_h/M$. Otherwise use it as $r_1$.
Thus (R3) gives (A11) and the sufficient width
$\nu\ge\Delta^2m_h^2\mathcal J([s,t])/M$ for $\nu>0$.

## A failed scalar bound on exact graphs

For $MS_0<1$ the first unsupported inference after (A11) is uniform
smallness of $P_M\Delta m_h|[h]|/S_0$. Here is an exact test of
that product. Take a plane family containing $p=0$, use this plane,
$\gamma=2/3$, $I=J=[0,1]$, and let
$$
 M=2^{5j},\quad \lambda_*=M^{6/5},\quad
 \lambda=C_* M^2,\quad \mathcal L=(1+\log M)^{1/2},
 \quad j\longrightarrow\infty .
$$
Fix a dyadic $C_*\ge\max(1,2/C_0)$. Take real even Schwartz
$f_1,f_2$ with Fourier support $3\le|\xi|\le4$ and $f_i(0)=1$.
For fixed small $\alpha_*>0$ prescribe
$$
 F(0,x)=\frac{\alpha_*}{\mathcal L}M^{-3/2} f_1(Mx),\qquad
 \partial_t F(0,x)=\frac{\alpha_*}{\mathcal L}M^{-2/5} f_2(\lambda_*x).
                                                                    \tag{R4}
$$
Their spatial and temporal slope sizes in $L^2_x$ are respectively
$O(\alpha_*M^{-2}/\mathcal L)$ and
$O(\alpha_*M^{-11/5}/\mathcal L)$. The annular conclusion of
M0-01 (B2) does not apply directly to two bands. The following
argument uses the projected energy inequality (B7) and the **flat**
estimate (B3), separately on the two initial terms.

Project as in M0-01 at radius $R'\ge4\lambda_*$, writing $w_0$
for the evolving projected slope here. Its equation is
$\partial_t w_0=\mathcal D w_0+\Pi_{R'}\mathcal N(w_0)$ with
$\mathcal D$ the constant acoustic system and
$\mathcal N=(A^i(w_0)-A^i(0))\partial_i w_0$ only in the temporal
row. Put
$$
 Y=\|w_0\|_{H^8_{\lambda_*}},\qquad
 Z_*=\sum_{|\beta|\le4}\lambda_*^{-|\beta|}
         \|\partial_x^\beta w_0\|_\infty,\qquad
 \mathcal X(K')=\sum_l(1+\mu_l/\lambda_*)^4
           \|P_lw_0\|_{L^2_{K'}L^\infty_x},
$$
where $\|w\|_{H^m_{\lambda_*}}=\|\langle D_x/\lambda_*\rangle^m w\|_2$.
For $K'=[0,t]$ bootstrap
$\sup_{K'}Y\le C_b\alpha_* M^{-2}/\mathcal L$ and
$\mathcal X(K')\le C_b\alpha_*/M$.
Then $\lambda_*^{3/2}Y\lesssim C_b\alpha_*M^{-1/5}/\mathcal L$
and $\|Z_*\|_{L^2(K')}\lesssim\mathcal X(K')$ by Bernstein.
These are the small-slope conditions in the proof of (B7).
The projection drops from the energy testing because the
symmetrizer has temporal row $(1,0,0,0)$ and the test lies in
the band. At $p=0$ the coefficient difference is quadratic, so
the rate is $G_*=\lambda_* Z_*^2$, with
$$
 \int_{K'}G_*\lesssim_{C_b}\alpha_*^2 M^{-4/5},\qquad
 \|\mathcal N(w_0)\|_{L^1_{K'}H^7_{\lambda_*}}
 \lesssim \sup_{K'}Y\int_{K'}G_*
 \lesssim_{C_b}\alpha_*^3 M^{-14/5}/\mathcal L .
$$
Energy integration gives $\sup_{K'}Y\lesssim Y(0)e^{C\int_{K'}G_*}$.
The two free evolutions contribute at most
$C\alpha_* (M M^{-2}+\lambda_* M^{-11/5})$ to $\mathcal X$
by (B3) and finite overlap. Both are longitudinal. The temporal
source is also a sum of the two propagating signs off $\xi=0$.
For each fixed source time apply (B3) to the remaining interval
before integrating the source. The ball uses volume, and the
weighted sum costs at most
$$
 C\sum_{l\ge0}\mu_l\sqrt{1+l}(1+\mu_l/\lambda_*)^{-3}
 \lesssim\lambda_*\mathcal L
$$
times the last $L^1H^7_{\lambda_*}$ bound, since the sharp
projection contracts $L^2$. This contributes
$O_{C_b}(\alpha_*^3 M^{-8/5})$ to $\mathcal X$. Both bootstrap
bounds improve strictly for $C_b$ large first and then $M$ large.

At fixed $M$ the band ODE continues on $J$ by these bounds.
The convergence argument following (B8) applies with the same
initial data for every $R'$. Indeed the unprojected residual
is $O_M((1+R'/\lambda_*)^{-7})$ in $L^\infty_J L^2_x$ by (B7).
Symmetric difference energy gives Cauchy convergence in $C_JL^2$.
For higher energy order $m\ge9$ all but a most differentiated
factor have order $\le\lfloor(m+1)/2\rfloor\le m-3$, bounded in
$L^\infty_x$ by the previous $H^{m-1}$ bound. Induction and
interpolation give convergence at every finite order, then the
equation gives time regularity. The spatial rows give compatibility
after integrating the temporal row. This yields $q=dF$ on a smooth
exact graph with $Q\ge1/2$, and the $\mathcal X$ bound passes by
finite partial sums. No spatial localization is required.

Thus $E\lesssim\lambda_*^{5/3}\sup Y\lesssim\alpha_*/\mathcal L$,
$D=\|A\|_{L^2(J)}\le M\mathcal X(J)\lesssim\alpha_*$, and
$(\lambda/M)\mathcal J=C_*D^2$. The budgets hold for sufficiently
small fixed $\alpha_*$ and an anchor exists by averaging.
At time zero the cutoff removes both inputs from $a$ and $da$.
Hence $m_h\ge\alpha_* M^{-1/2}/\mathcal L$ and by (A8)'s
length-$1/M$ argument $D\gtrsim\sqrt M m_h$.
Take $s=0,y=0,t=\tau=M^{-3/2}$ and $x=\tau\omega_0$ for any
unit $\omega_0$. The directional derivative of $h$ at zero is
$\alpha_* M^{-2/5}/\mathcal L$ by evenness. Also
$\|\partial^2 h\|_\infty\lesssim\lambda_*^{5/2}\sup Y
\lesssim\alpha_*M/\mathcal L$ by Fourier Cauchy–Schwarz,
the solved time equation and the bounded spatial cutoff.
The derivative changes by at most $C\alpha_* M^{-1/2}/\mathcal L$
on this segment. Consequently
$$
 MS_0\longrightarrow0,\qquad \lambda S_0\longrightarrow\infty,\qquad
 P_M\Delta m_h\frac{|[h]|}{S_0}
 \gtrsim \frac{\alpha_*^3 M^{1/10}}{\mathcal L^3}
 \longrightarrow\infty .                                      \tag{R5}
$$
This also gives $A(0)\gtrsim\alpha_*M^{3/5}/\mathcal L$.
The example concerns an upper majorant. To extend (A11), one
could test directly whether
$\|(B')^{-1}F_1\|_{C^1_\omega}\le c S_0$ for sufficiently small
$c$ using $F_1$ of L5-01 before replacing the matrix difference
by $C P_M\Delta m_h$. Equation (R5) leaves this test open.

## Same-sign kernel and observation norms

With the real smooth radial $\vartheta$ of L4.B take
$\xi=\epsilon\lambda r\omega$, $d\xi=\lambda^3r^2dr\,d\omega$.
The five rows have factors $B_\epsilon=(1,\mathrm i\epsilon r\,
d\widetilde u)$ multiplying $\vartheta(r)$. Here $|d\widetilde u|$
is uniformly bounded by L3-04 (10) and the correction estimate.
The time row differs from the L4 trace by $-\mathrm i$. Thus the
fixed-time $L^2_\xi\to L^2_x$ bound of L4-02 (B4)–(B5) holds
for each row and sign by setting the other sign to zero. Any fixed
angular input multiplier of modulus at most one is allowed.

For a pair of rows the phase in the kernel is
$\epsilon\lambda r f$ and the radial amplitude, including density,
is a bounded coefficient times
$r^{2+\mathbf1_{i>0}+\mathbf1_{k>0}}\vartheta(r)^2$.
The first two radial derivatives are uniformly integrable.
Two integrations by parts outside $\lambda|f|\le1$ give
$C(1+\lambda|f|)^{-2}$ combined with the volume bound. Restrict
angles to area $\le4\pi\alpha^2$, $0<\alpha\le1$. Doubling the
width from $1/\lambda$ gives the bound relative to $dy$
$$
 C_\vartheta\lambda^3 \sum_{l\ge0}2^{-2l}
           \min(\alpha^2,2^l/(\lambda S_0))
 \lesssim_\vartheta\lambda^3\min(\alpha^2,(1+\lambda S_0)^{-1}).
                                                                   \tag{R6}
$$
Use volume at $S_0=0$. One radial integration would leave
$\sum_{2^l\le\lambda S_0}1/(\lambda S_0)$ for the full sphere.
Compact spatial tests justify Fubini. Angular products use the
intersection of the supports. Disjoint inputs pair to zero and
squared partitions of unity recombine inside this integral. The
input is a direct sum in sign. Taking a triangle inequality over
$O(\alpha^{-2})$ caps before pairing can lose $\alpha^{-1}$ by
Cauchy–Schwarz. Taking all inputs with aligned phases on a plane
at one event already shows why mere input orthogonality cannot
give a spatial supremum square function estimate.

Let $\sigma$ be any finite positive Borel measure on $I$, of
mass $m_T>0$. Set $r_\alpha=(\lambda\alpha^2)^{-1}$,
$m_\alpha=\sup_a\sigma(I\cap[a,a+r_\alpha])$,
$k(t,s)=(1+|t-s|/r_\alpha)^{-1}$.
Then (R6) is at most $C\lambda^3\alpha^2 k$ and
$\sigma\{s\in E':k(t,s)>z\}\le
\min(\sigma(E'),3m_\alpha/z)$ for $0<z<1$ by covering.
Layer integration gives
$$
 \int_I k\,d\sigma\lesssim m_\alpha\log(1+m_T/m_\alpha),\qquad
 \int_{E'} k^\beta\,d\sigma\lesssim_\beta
      m_\alpha^\beta\sigma(E')^{1-\beta}\quad(0<\beta<1).
                                                                   \tag{R7}
$$
The split for the second integral is at $m_\alpha/\sigma(E')$
if below one. These estimates include atoms.

For one row $\mathcal T$, sample at any measurable finite-valued
$x(t)$. The adjoint norm squared on an $L^2(\sigma)$ test is
bounded by the quadratic form with (R6) against its absolute
value, since compact frequency support and finite observation
mass justify Fubini. By symmetry and $2ab\le a^2+b^2$, (R7)
gives squared operator cost
$C\lambda^3\alpha^2 m_\alpha\log(1+m_T/m_\alpha)$.
Select the first maximizing point from increasing finite sets
with dense union. Continuity from compact frequency domination
and monotone convergence give $L^2(d\sigma)L^\infty_x$. This
selection permits arbitrarily fast changes of position.

For $2<p_t<\infty$, $1/p_x=1/2-1/p_t$, put $\beta=2/p_t$,
$p'=p_x'=2/(1+\beta)$, $H(t)=\|\mathcal T(t)g\|_{p_x}$.
Here is a real-variable verification of the interpolation step
in L5-04 (7). At fixed times pair $\mathcal T(t)\mathcal T(s)^*$
with two simple unit $L^{p'}$ tests. For levels $2^j,2^l$ let
$a_j,b_l$ be their respective level volumes times $2^{jp'},2^{lp'}$,
so each sequence sums to at most one. With $n=j+l$ and
$U=\lambda^3\alpha^2 k(t,s)$ the pair costs at most
$$
 C\min\{U 2^{(1-p')n}a_j b_l,\ 
           2^{(1-p'/2)n}\sqrt{a_j b_l}\}
$$
by (R6) and the fixed-time $L^2$ bound. Both convolutions at
fixed $n$ cost at most one. Split at $2^{np'/2}=U$ and sum
geometrically to obtain $C_\beta U^\beta$. At $\beta=2/3$
the exponents are $-1/5,2/5$, agreeing with (O8).

For a finite collection of $E_j=\{H>2^j\}$ with $m_j=\sigma(E_j)>0$
set $S_*=\sum_j 2^{2j}m_j^\beta$. Norm the spatial output within
a factor two by measurable selection among a countable dense
subset of the $L^{p'}$ unit ball. Multiply these tests by
$\sum_j2^jm_j^{\beta-1}\mathbf1_{E_j}$. They pair to at least
$S_*/2$ in real part. The pointwise cap bound
$C\lambda^{3/2}\alpha$ and fixed-time $L^2$ bound give finite
uniform norm into $L^{p_x}$, hence approximation by simple tests
in $L^1(d\sigma)L^{p'}$ is valid. By the adjoint bound and (R7),
$$
 \begin{aligned}
 S_*^2&\lesssim_\beta\|g\|_2^2(\lambda^3\alpha^2m_\alpha)^\beta
  \sum_{j\ge l}2^{j+l}m_j^{\beta-1}m_l^{\beta-1}m_jm_l^{1-\beta}\\
 &\lesssim_\beta\|g\|_2^2(\lambda^3\alpha^2m_\alpha)^\beta S_* .
 \end{aligned}
$$
Divide if positive and exhaust levels. The resulting $L^{p_t,2}$
time bound dominates $L^{p_t}$ by dyadic layering. This proves
L5-04 (7). For (O6) put $m_\lambda=m_1$ in this notation.
Covering gives $m_\alpha\le\min(m_T,2m_\lambda/\alpha^2)$.
Monotonicity of $m\log(1+m_T/m)$ gives both (O6) costs, using
$p_t=3$ for the second. The direct (O7) time sum at this exponent
has factor $2^{-(j-l)/2}$ for $j\ge l$, which is summable.

For $\sigma=\mathbf1_{I'}dt$ use $m_\alpha\le\min(d,r_\alpha)$,
$d=|I'|$. This gives L5-04 (9) and (O9). At $\alpha=1$,
$p_t=3$, summing the five rows and both signs costs only a fixed
factor since $\sum_\epsilon\|f_\epsilon\|_2\le\sqrt2\|f\|_2$.
For $\lambda d\le1$ the two costs are comparable to
$\lambda^{3/2}\sqrt d$ and $\lambda d^{1/3}$ as in (O3).
Null observations give zero. Closed cells of length $1/\lambda$
admit at most $2+\lambda d_I$ samples with $m_1\le3$, counting
shared faces twice. Taking near-maximizers per cell verifies
both sampling claims. All outputs, including the ball, are
retained. A further smooth $P_l$ uses just its uniform $L^1$
kernel bound.

## Sharpness and the boundary of the calculation

On any admissible affine graph $F=0$, the phase is
$x\cdot\xi-\epsilon(t-t_*)|\xi|$. At $x-y=\tau e$, $t-s=\tau>0$,
the area is $2\pi\nu/\tau$ through $\nu=2\tau$. Integration of
$e^{\mathrm i\epsilon\lambda\tau r(z-1)}$ against $2\pi dz$ on
$[-1,1]$ gives (O10) with coefficient
$\lambda^2/(4\pi^2\mathrm i\epsilon\tau)$. For other row pairs
the circle average is a polynomial of degree at most two since
the covariance of the transverse components is
$(1-z^2)(I_3-e\otimes e)/2$. Integrating twice leaves the
endpoint values and error $O(\lambda^3(\lambda\tau)^{-2})$.
The leading term is nonzero for $e=(1,1,1)/\sqrt3$ by positivity
of the radial moment. But at $t+s=2t_*$, $x=y$, the cross-sign
scalar phase vanishes for every input frequency. The kernel is
$(2\pi)^{-3}\lambda^3\int\vartheta(\zeta)^2\,d\zeta$.
Opposite faces with $M=1$ disprove cross-sign time decay.

On an interval of length $d$ a normalized cap indicator on the
plateau with aperture $\theta=c\min(\alpha,(\lambda d)^{-1/2})$
and launch modulation $e^{\mathrm i\epsilon(t_0-t_*)|\xi|}$
has amplitude $\gtrsim\lambda^{3/2}\theta$ on volume
$\simeq\lambda^{-3}\theta^{-2}$ about the ray from either face
$t_0$. The phase is $O(\lambda d\theta^2+c')$ for longitudinal
and transverse radii $c'/\lambda,c'/(\lambda\theta)$. Rotating
each derivative row separately preserves the lower bound for
small $c,c'$ at the preceding direction. This gives (O11) and
$(\lambda^3\theta^2 d)^{1/p_t}$ for finite $p_x$. For the
logarithm M0-02 (R2) gives the matching unrestricted cost in
a cap with speed allowance $v=1$. The support in that test
is about $\epsilon e$ in frequency. Dilate by a fixed interior
plateau radius $r_0$, reducing the tested time to
$\min(1,r_0)d$ before dilation. The unitary change on input
gains $r_0^{3/2}$ in amplitude and $r_0^{-1/2}$ in the time
norm. On aperture $\alpha/8$ the derivative multipliers are
bounded away from zero, so division transfers the test to each
row. Conjugation reflects frequency and exchanges signs, hence
one physical real or imaginary part retains at least half the
complex norm. The two trace columns on the plane have determinant
of modulus $2|\xi|/\lambda$ on the band and recover these inputs.

For the parallel identity take $F=f_0(z)$, $z=x\cdot\omega_0-t$,
$V_0=m^{-1}dz$, $\alpha_0=\ell(V_0)$, $d_a=1+\alpha_0 a'(z)$.
Then $\mathbf g_v V_0=d_a dz$ and the corresponding exact
identity makes $dz$ null. Thus $u=z+t_*$,
$V=V_0/d_a$, $c=\alpha_0/d_a$ at this label. Both signed
defects vanish. For unit $e'\perp\omega_0$ and $E'=(0,e')$,
transport gives $\mathcal U_{e'}=x\cdot e'$ and raising
$(0,e')$ gives $V_{e'}=E'-(a'/d_a)\ell(E')V_0$.
Hence $W_{e'}=d_a E'$, $\mathcal C_{e'}=\ell(E')/d_a$ and
$\mathcal U_{e'e'}=-(t-t_*)d_a$ by differentiated transport.
For events separated by $\tau V_0$, applying $U_v$ to the last
formula cancels the time coefficient in the difference and gives
$[\mathcal C_{e'e'}]=-\tau\alpha_0^2a''/d_a$.
The radial contribution to the spherical Hessian vanishes at
$[\widetilde u]=0$. This proves (O12) and local quadratic
tangency for small $|a'|+|ha''|$. Nonconstant profiles have
infinite transverse volume, so this is a local check.

For (O13), M0-01 (B2), (B6)–(B8) use $J=[0,1]$,
$I=[0,\lambda^{-1/3}]$, $\gamma=2/3$. The smallness terms are
$|p|a_\lambda\lambda^{1/3}\sqrt{1+j}$ and
$a_\lambda^2\lambda^{-1/3}(1+j)$, both tending to zero for
$a_\lambda=a_*\lambda^{-1/2}$ or for fixed small $a_*$ on $p=0$.
With $M\simeq\lambda^{2/3}$ and a small fixed prefactor,
the absolute block sum from (B8) costs
$C\lambda\sqrt{1+j}\,a_\lambda\lambda^{-5/3}$. Hence
$\mathcal J\lesssim M\lambda^{-4/3}(1+j)a_\lambda^2$ and
$D^2+(\lambda/M)\mathcal J\lesssim a_\lambda^2(1+j)\lambda^{-1/3}$.
The separate block suprema stay inside $H_{2/3}$.
The smaller M0-03 (1) class requires $a_0(1+\lambda d)\le c_*$,
which need not hold at fixed horizontal size. M0-02 (R8)–(R9)
permit the larger class for the causal test. These are suprema
over data and paths. Restricted causal samples do not control
the unrestricted positive spatial supremum.

For band data at any trace time the L4-02 (B8)–(B9) bound
$\|f_s\|_2\le\|D_0^{-1}d_0\|_2$ follows by inverting
$I\le D_0^{-1}G_sD_0^{-1}\le3I$ on that band. The projection
acts on data, and the smooth extension controls full leakage
$O(E+\Delta)$ and forcing $O(\Delta+\mathcal J+(\lambda/M)\mathcal J)$
per unit of data with fixed band constants. The existing-wave
comparison (B10) retains $e^{C\mathcal I(I)}$ in energy.
There is no transfer from these bounds alone to the annular
Codazzi columns. For independent comparison inputs the time
integrals add in powers two and three as in L5-02. On the old
grid $\lambda^{1/3}$ fresh copies of (O13) could cost $1+j$
after squaring relative to $H_{2/3}^2$. A falsifiable sufficient
joint estimate for a single evolution is M0-02 (R10),
$$
 \sum_{I_i\in\mathcal P_j}\lambda
   \|P_jq\|_{L^2_{I_i}L^\infty_x}^2
 \stackrel{?}{\lesssim} c_j(J)^2 .
$$
It remains open here. In (O13) the full ratio
$\mathcal I(J)/H_{2/3}(J)^2$ tends to zero. No signed Hessian
estimate, graph bootstrap improvement or Cauchy theorem is an
input to this review.

## Versions checked

The last four entries are read-only comparisons. The three-dimensional
area, time integration and cap powers were recalculated above.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L5.md) | Inputs, A–C | AF32E02D13A1 |
| [Conventions](../notes/notation.md) | Plane chart, frames and blocks | F19C3033D2F3 |
| [Angular calculation](L5-01-angular.md) | (A1)–(A12), tests and inverse | BD52410CC847 |
| [Observation](L5-02-observation.md) | (O1)–(O13), sampling and accumulation | E24CEA4FAC86 |
| [Result](L5-04-result.md) | (1)–(9), tests and transfer boundary | 4EC3D07D5F48 |
| [Block definitions](L0.md) | B | 134432C285CE |
| [Rays](L3-02-rays.md) | (R3)–(R6), (R11) identities | FE54294C0B8B |
| [Phase](L3-04-result.md) | (1), (4)–(10), choice $i=0$ | 47582C77F0D3 |
| [Profile](L4.md) | B | 26B8928326BA |
| [Fixed time](L4-04-result.md) | (1)–(3), (7)–(10) | 490EEDC2A1A4 |
| [Trace](L4-02-error.md) | (B4)–(B10) | 340891FE77CE |
| [Fixed-time review](L4-03-audit.md) | (R4), (R8)–(R11) | 4F01751EE2A4 |
| [M0](M0.md) | Setting, conditional count and B | BABAB7C2EDEA |
| [Slope test](M0-01-slope.md) | (B1)–(B8), projected energy and convergence | B243BBADBE83 |
| [Cap and causal tests](M0-02-audit.md) | (R2)–(R4), (R7)–(R10) | 3EA64DD3DFEB |
| [Speed test](M0-03-result.md) | (1)–(5), (8)–(9) | 10908E1049C2 |
| [Parent optics](../../tex/optics.tex) | opt:sublevel, opt:segment, opt:rayincrement, opt:pairings, opt:meridian, opt:dispersive, opt:tt, opt:interpolation, opt:mixednorm | E42C6EC3A7F5 |
| [Plane checks](../../work/A1-01-tests.md) | (T1)–(T2), parallel and value-only tests | 21068FEAA507 |
| [Two-dimensional comparison](../../tms-2d/tex/dispersion.tex) | eq:observation, eq:kernel, eq:timelevel, eq:selection, eq:sampling | A19DC47DA15D |
| [Arithmetic comparison](../../tools/scales.py) | verify, cap and interpolation lines 415–425 | 3C2D7010F297 |

