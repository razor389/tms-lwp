# L27-02 · Comparing two cutoffs and continuing the smooth limit

25 December 2026 · [Card](L27.md) · [Conventions](../notes/notation.md)
· Independent derivation for review

Assume the fixed-cutoff construction and (L27.1) on the closed
local interval. For every real $m\ge1$ the residual costs
$R^{1-m}M_m$ and the two solutions with the same data differ by
at most $C_m\min(R,R')^{-m}M_m$ in $C_tL^2_x$. Both powers are
sharp. The comparison uses a common low output. An estimate using
just the initial tail above the smaller cutoff fails, even on
compatible smooth data strictly below both cutoffs. L25 and L26
then give the common interval for the exact smooth limit.

## 1. Domain and first Hölder test

Fix $|p|\le A_1$, $Q_p=1-p_0^2+|p'|^2\ge q_1>0$,
$p'=p_{\rm sp}$. Use $X=(\tau,z)$ and the original slices
$(t,x)=C_p X=(n_p\tau,D_p(z+\beta_p\tau))$ of L13 §1.
With $\ell=C_p^{-T}p$ and $m_{\rm flat}=\operatorname{diag}(-1,1,1,1)$,
put
$$
 \mathbf g_v=m_{\rm flat}+\ell\otimes v+v\otimes\ell+v\otimes v,
 \qquad H_v=\mathbf g_v^{-1},\qquad P(v)=p+C_p^T v .
$$
Write $A^i=\mathsf A^i$ as in (L27.1),
$\mathsf S=\operatorname{diag}(-H^{00},(H^{lj}))$. In particular
$$
 \mathsf B^i(v)=\mathsf S(v)A^i(v)
   =\begin{pmatrix}2H_v^{0i}&H_v^{ij}\\ H_v^{li}&0\end{pmatrix}.
$$
Use the normalized ball $|v|\le r$ with $Q(P(v))\ge Q_p/2$,
$I_4/2\le\mathsf S\le2I_4$ and bounded coefficient derivatives.
These choices are uniform by $H_0=m_{\rm flat}^{-1}$ and
compactness. The spatial block here is the spacetime inverse
block $g^{-1}-n^{-2}\beta_{\rm sh}\otimes\beta_{\rm sh}$.
Before normalization on an affine graph its eigenvalue in the
nonzero spatial tilt direction is $(1-p_0^2)/Q_p$ and can be
negative. All pairings below use positive component norms and
$dx,dt$. Constants may depend on plane bounds, fixed profiles
and indicated orders.

Take smooth real data $q_*=(F_1,\partial_x F_0)\in H^\infty$,
$\|q_*\|_\infty\le r/2$, $M_a=\|q_*\|_{H^a}$.
Take $D_x=-\mathrm i\partial_x$, $J_R=\chi(D_x/R)$ with
$\chi$ smooth, real and even, one on the unit ball and zero
outside the ball of radius two. Use
$$
 \partial_t v_R=J_R(A^i(v_R)\partial_i J_R v_R),\qquad
 v_R(0)=J_R q_*,\quad I_*=[-T_*,T_*],\quad T_*=\frac{c_*}{1+M_3}.
$$
Assume the differential estimate of (L27.1) in the coefficient
ball and its closed interval conclusion with $|v_R|\le3r/4$
for $R\ge1$ sufficiently large in terms of $M_3$. Write
$U(v)=\|\partial_x v(t)\|_\infty$ for the spatial Lipschitz norm.
The two bounded convolution kernels give
$\|\partial_t v_R\|_\infty\lesssim U(v_R)$, and
$U(v_R)\lesssim\|v_R\|_{H^3}$ by Fourier Cauchy–Schwarz.
Thus (L27.1) and energy equivalence give, for every integer $k\ge0$,
$$
 \int_{I_*} U(v_R)\,dt\lesssim 1,\qquad
 \|v_R\|_{C(I_*,H^k)}\lesssim_k M_k .                         \tag{1}
$$
No higher norm enters the length or the cutoff threshold.

For two approximants $v=v_R$, $z=v_{R'}$, first use mixed
Hölder on the difference of coefficients. For example
$$
 \|(A^i(v)-A^i(z))\partial_i J_{R'}z\|_{L^1_{I_*}L^2_x}
 \lesssim\|v-z\|_{C(I_*,L^2)}
                 \int_{I_*}U(z)\,dt .                         \tag{2}
$$
The same bound holds with $J_{R'}$ omitted. This suffices for
the lower order product. If $\partial_t w=A^i(v)\partial_i w+G$, the
real pairing $E_w=\langle w,\mathsf S(v)w\rangle$ satisfies
$$
 E_w'=\langle w,(\partial_t\mathsf S(v)-\partial_i\mathsf B^i(v))w\rangle
                   +2\langle\mathsf S(v)w,G\rangle .            \tag{3}
$$
The boundary error at spatial radius $L_0$ is bounded by
$C L_0^{-1}\|w\|_2^2$. The coefficient costs $CU(v)$ by the
actual cutoff time equation. The same statements hold for an
exact solution in the ball, taking $J_\infty=I$. In either
time direction apply (3) to $\sqrt{E_w+\delta^2}$, integrate
with the exponential factor and send $\delta\downarrow0$.
These are slice estimates. No wave representation or
characteristic flux is used.

## 2. Mixed defect and residual

At every cutoff $\partial_t(v_R)_{\rm sp}=\partial_x J_R^2(v_R)_{\rm t}$,
so the spatial curl is preserved and zero. The mixed defect is
$\partial_x(J_R^2-I)(v_R)_{\rm t}$. With $v=v_R$, the full residual is
$$
 \mathcal R_R(v)=(J_R-I)(A^i(v)\partial_i J_R v)
                   +A^i(v)\partial_i(J_R-I)v
              =\partial_t v-A^i(v)\partial_i v .
$$
For integers $k\ge1$,
$$
 \|\mathcal R_R(v_R)\|_{C(I_*,L^2)}\lesssim_k R^{1-k}M_k .       \tag{4}
$$
Indeed $1-\chi(\xi/R)$ vanishes on $|\xi|\le R$, giving
the claimed factor against $k$ derivatives for the second term
and $k-1$ derivatives of the **whole product** for the first.
For the latter the chain rule leaves bounded coefficients and
positive derivative orders $a_i$ on $v$ or $J_Rv$ with
$\sum_i a_i=k$. Use exponents $2k/a_i$ and
$$
 \|\partial_x^a h\|_{2k/a}
 \lesssim_k \|h\|_\infty^{1-a/k}\|\partial_x^k h\|_2^{a/k}.
$$
For completeness, at interior $a$ integrate one derivative by
parts in the power $2k/a$ of the norm. Hölder bounds the square
of that norm by $C_k$ times the product of its two neighbors
at $a-1,a+1$, with norm $\|h\|_\infty$ at zero. Comparing
logarithms after subtracting $a(k-a)\log C_k/2$ with the endpoint
chord gives the formula. Approximation in high Sobolev norms
reduces to compact smooth arrays. Both suprema are bounded and
(1) supplies the one high norm. This covers the transition
annulus and proves (L27.2) at $k=3$.

Subtracting the residual equations directly, (2)–(3) give on
any common coefficient-ball interval $I$ from any $s_0\in I$
$$
 \|v-z\|_{C(I,L^2)}
 \lesssim e^{C\int_I(U(v)+U(z))dt}
 \big(\|(v-z)(s_0)\|_2+
         \|\mathcal R_R(v)-\mathcal R_{R'}(z)\|_{L^1_I L^2_x}\big).
                                                                    \tag{5}
$$
For common data at zero and $D=\min(R,R')$ the initial difference
is at most $CD^{-3}M_3$ by support. The term from (4) at $k=3$
costs $CT_*D^{-2}M_3$, losing one power on fixed length intervals.

## 3. The common output and the stronger rate

Fix a real even smooth $0\le\psi\le1$, one on the quarter ball
and supported in the half ball. Put $\Pi_D=\psi(D_x/D)$,
$f=J_Rv-J_{R'}z$, $d=v-z$, $w=\Pi_D d=\Pi_D f$.
Here $\Pi_D J_R=\Pi_D J_{R'}=\Pi_D$ and $w(0)=0$.
Using (1) on the two inputs above $D/4$ gives
$$
 \|d-w\|_2+\|f-w\|_2\lesssim_k D^{-k}M_k .                   \tag{6}
$$
The full low-output equation is
$$
 \partial_t w=A^i(v)\partial_i w+[\Pi_D,A^i(v)]\partial_i f+
       \Pi_D\big((A^i(v)-A^i(z))\partial_i J_{R'} z\big).       \tag{7}
$$
For kernel $K_D(h)=D^3K(Dh)$, integrate by parts on
$\partial_i f(x-h)=-\partial_{h_i}f(x-h)$. This gives
$$
 \|[\Pi_D,a]\partial_i f\|_2
 \le(\||h|\partial_i K_D\|_1+\|K_D\|_1)\|\partial_x a\|_\infty\|f\|_2 .
$$
Both kernel norms are uniform. No support condition on the
coefficient or on the differentiated input was used. Opposite
high frequencies returning to the ball are included.
By (2), (6) and this commutator bound, the two source terms in
(7) cost at each time
$C(U(v)+U(z))(\|w\|_2+C_kD^{-k}M_k)$.
Using (3), (1), then (6), yields
$$
 \|v_R-v_{R'}\|_{C(I_*,L^2)}\lesssim_k D^{-k}M_k .              \tag{8}
$$
There is no factor of the larger cutoff. Smooth cutoff
idempotence was never assumed.

**Real orders in (4) and (8).** To keep exactly $M_m$ for
$m\ge1$, let $k=\lceil m\rceil$ and use auxiliary data
$q_*^D=\Pi_D q_*$ with the same compatible traces truncated.
Then $\|q_*^D\|_{H^3}\le M_3$,
$\|q_*^D\|_{H^k}\lesssim D^{k-m}M_m$ and
$\|q_*^D-q_*\|_2\lesssim_m D^{-m}M_m$. At either cutoff
$J_R q_*^D=q_*^D$. By Fourier Cauchy–Schwarz above $D/4$,
$\|q_*^D-q_*\|_\infty\lesssim D^{-3/2}M_3$. Enlarge the common
cutoff threshold to make this at most $r/8$. To justify (1)
for these data starting at $5r/8$, bootstrap
$\|v\|_{H^3}\le A M_3$, $|v|\le7r/8$. The differential estimate
in (L27.1) on the ball gives $\|v\|_{H^3}\le CM_3 e^{CA c_*}$
and the kernel bound gives $|v|\le5r/8+CA c_*$. Choose $A>4C$
and decrease $c_*$ once so these improve to $A M_3/2,3r/4$.
Use the fixed-cutoff continuation from the interior. Zero data
are immediate. Thus both auxiliary flows share (1) with their
own data norms and the same interval.

At the **same** cutoff $R$ let $v,y$ solve from the two inputs
and put $a=v-y$. Now the principal term is
$J_R(A^i(v)\partial_i J_R a)$. In the energy, moving the outer
$J_R$ across gives the spatial term in (3) with $J_Ra$
in both slots, plus
$$
 2\langle[J_R,\mathsf S(v)]a,A^i(v)\partial_i J_Ra\rangle .
$$
The first kernel moment costs $C R^{-1}U(v)\|a\|_2$, the
derivative costs $C R\|a\|_2$. The source is controlled by
(2) and the bounded outer multiplier. Consequently
$\|a\|_{C(I_*,L^2)}\lesssim\|q_*-q_*^D\|_2$.
Apply this at each cutoff and (8) at integer $k$ to the two
auxiliary flows. The triangle inequality proves (8) with $m$
in place of $k$. For (4) take $D=R$ in this auxiliary argument.
The same-cutoff flows are band limited to $2R$, so
$\|\partial_x a\|_2\lesssim R\|a\|_2$ and
$U(y)\lesssim R\|y\|_\infty$ by a smooth larger cutoff.
Subtracting the two formulas for $\mathcal R_R$ costs at most
$CR\|a\|_2$. Combining with (4) for $y$ proves the real-order
version. This argument only estimates $C_tL^2_x$ differences
and residuals.

## 4. Transition and nonlinear tests

Use unitary spatial Fourier transform, $d\xi=\rho^2d\rho\,d\omega$.
For a block $g_\kappa$ on $R<\rho<2R$ in a cap of aperture
$\theta\le1$, Fourier Cauchy–Schwarz costs
$(\int_R^{2R}\rho^2d\rho\,|\kappa|)^{1/2}\lesssim R^{3/2}\theta$
times $\|g_\kappa\|_2$ in $L^\infty$. Summing a bounded-overlap
partition by the triangle inequality then Cauchy–Schwarz costs
$\theta(\#\{\kappa\})^{1/2}\lesssim1$ times $R^{3/2}\|g\|_2$ by
Plancherel, since each cap has area comparable to $\theta^2$.
The tests use two reflected spatial patches and
both time directions. There is no angular gain in (2).

Take real Schwartz $h$ with $\|h\|_2=1$ supported in Fourier
space on two fixed reflected patches where $1<|\xi|<2$,
$1/4<\chi<3/4$. Set $h_R=R^{3/2}h(Rx)$,
$F_0=0$, $F_1=\eta R^{-3} h_R$ with fixed small $\eta>0$.
Then $M_m\simeq_m\eta R^{m-3}$, the supremum tends to zero
and at $t=0$
$$
 \|\partial_x(J_R^2-I)J_RF_1\|_2\simeq\eta R^{-2},\qquad
 \|(J_R-J_{2R})F_1\|_2\simeq\eta R^{-3}.                       \tag{9}
$$
This attains both powers for every fixed order with bounded
$M_3$, for any plane. In particular the cutoff slope need
not be closed in spacetime.

**Why the comparison constant can depend on order.**
Fix any such plane and a unit vector $\omega\perp\ell_{\rm sp}$.
For $v=(0,b_0\omega)$, invert the metric with the $\omega$
row singled out. The complementary block is flat, hence
$$
 H^{\omega\omega}=\frac1{1+(1+\ell_0^2-|\ell_{\rm sp}|^2)b_0^2},
 \quad H^{00}=-1+\ell_0^2 b_0^2 H^{\omega\omega},\quad
 -\frac{H^{\omega\omega}}{H^{00}}
 =\frac1{1+(1-|\ell_{\rm sp}|^2)b_0^2}.
$$
Here $1-|\ell_{\rm sp}|^2=(1+|p'|^2)^{-1}>0$.
By continuity choose $\xi_0$ along $\omega$ with
$1<|3\xi_0/R|<2$ and $1/4<\chi(3\xi_0/R)<3/4$.
At fixed large $R$ take $F_1=0$, $F_0=a h$
where $\widehat h$ is smooth, nonnegative and even on tiny
patches about $\pm\xi_0$, positive at the centers and zero off
the patches. The initial slopes are supported in $|\xi|\le cR$
for some $c<1$ and both cutoffs $R,2R$ act identically there.
Their initial time derivatives in the top row differ by
$$
 (J_R-J_{2R})\left(
      -\frac{H_{q_*}^{ij}}{H_{q_*}^{00}}\,a\partial_{ij}h\right).
$$
Near $3\xi_0$ the linear and quadratic terms vanish by support.
The collinear cubic in the parentheses is
$-a^3(1-|\ell_{\rm sp}|^2)(\partial_\omega h)^2\partial_{\omega\omega}h$.
Its Fourier symbol on three copies of $\xi_0$ is strictly negative
after removing $a^3$. By continuity the trilinear symbol keeps
that sign on the three small positive patches, the only triples
contributing near $3\xi_0$. Thus the cubic convolution is nonzero
there and the multiplier difference is bounded away from zero.
The remainder is $O_{R,h}(a^4)$ in $L^2$ by Taylor's formula.
Choose $R$ large for $M_3\le1$ and $c^2+R^{-2}<1$, then fix
$a>0$ sufficiently small. The solutions differ for small nonzero
times, although the initial tail above $R$ vanishes and
$R^{-m}M_m\le(c^2+R^{-2})^{m/2}M_0\to0$. This rules out both a
tail-only right side and a constant in (8) uniform over $m$.

## 5. Strong limit, traces and uniqueness

From (8) and completeness obtain a single $C(I_*,L^2)$ limit $q$.
For any fixed $j\ge0$ interpolate the difference between $L^2$
and $H^k$ at an integer $k>j$ by Fourier Hölder. Equations
(1), (8) give a $C(I_*,H^j)$ difference bounded by
$C_k D^{j-k}M_k$. Thus the limit is strong at every fixed order.
For fixed smooth data the product rule gives convergence of
$J_R(A^i(v_R)\partial_i J_R v_R)$ to $A^i(q)\partial_i q$
in each such space. For integer $j$ put the differentiated
field in $L^2$ and the coefficient derivatives in $L^\infty$
using higher orders. The cutoff error from $H^{j+1}$ to $H^j$
costs $C/R$. Passing in the integrated rows yields
$q(0)=q_*$ and $\partial_t q=A^i(q)\partial_i q$.
Repeating after time differentiation, with
$J_R$ time independent, proves convergence of each fixed mixed
derivative up to the faces. Higher norms here belong to the
fixed datum. The supremum bound $3r/4$ and (1) pass to $q$.

Distinguish the component $q_{\rm t}$ from the derivative
$\partial_t q$. The lower rows give
$$
 F=F_0+\int_0^t q_{\rm t}(s)\,ds,\qquad dF=q,\qquad
 H_q^{\alpha\beta}\partial_{\alpha\beta}F=0 .                   \tag{10}
$$
The last identity uses the first row including $2H^{0i}$.
The traces are $F_0,F_1$. The cutoff height
$F_R=J_R F_0+\int_0^t J_R^2(v_R)_{\rm t}(s)\,ds$ has gradient
$(v_R)_{\rm sp}$ and initial velocity $J_R^3 F_1$.
The bounded initial gradient allows at most linear growth.
On $|\xi|\ge R$ invert that gradient to obtain
$\|(I-J_R)F_0\|_{H^j}\lesssim R^{-1}\|\partial_xF_0\|_{H^j}$.
Hence $F_R-F\to0$ in every $C(I_*,H^j)$ even when the heights
are separately outside $L^2$. An additive constant is preserved.
With $\|P_0 F_0\|_2<\infty$ one has on any branch from zero
$$
 \|P_0 F(t)\|_2\le\|P_0F_0\|_2+C|t|\sup\|q_{\rm t}\|_2,\qquad
 \mu_l\|P_lF(t)\|_2\lesssim\|P_l q_{\rm sp}(t)\|_2\quad(l\ge1).
$$
This yields the ordinary $C H^{j+1}$ estimate from the ball
and the corresponding $C H^j$ slope estimate. A constant height
alone precludes controlling the ball by the slope.

For two exact solutions (5) holds with both residuals zero.
This proves uniqueness on the common connected interval among
timelike $C^2$ heights with perturbation slope in $C_tH^3_x$
on compact time intervals of the full spatial slab, for the
same plane and traces. Indeed a competitor starts strictly
inside the ball by continuity, and there the solved rows give
$\partial_t q\in C_t L^2_x$ and the required uniform coefficient
derivatives. Equality up to a first exit contradicts that exit
since the constructed slope stays at most $3r/4$. Integrate
the common time component to fix the height. The same argument
works from a matching interior slice. This proof uses global
spatial Sobolev control of the competitor.

## 6. A common smooth interval

For $s>8/3$ put $\gamma=\min(s-2,3/4)$, $\Delta=\gamma-2/3$
and $e=M_{1+\gamma}$. Require $e\le c\sqrt{\Delta}$. Separately
at $\gamma=2/3$ require
$$
 e+Z\le c,\qquad
 Z=\|(\sqrt{1+l}\,\mu_l^{5/3}\|P_lq_*\|_2)_{l\ge0}\|_{\ell^6}.
$$
Use L25 (cnt-sizes) at $\sigma=1/2$, in particular
$B^2=\sum_{l\ge0}\mu_l\|P_l q(t)\|_\infty^2$ and
$\mathcal I(K)=\int_K B^2\,dt$. The embedding
$H^{1+\gamma}\subset L^\infty$ is uniform since
$\langle\xi\rangle^{-5/3}\in L^2(\mathbb R^3)$.
Start the local solution. On each **existing** closed interval
$J$ from zero with $0<|J|\le1$, L25 Lemma 3 gives
$Q(P(q))\ge3Q_p/4$ and
$$
 \begin{aligned}
 E+H_\gamma(J)+W_\gamma(J)&\lesssim e,\qquad
 E=\sup_J\|q(t)\|_{H^{1+\gamma}},\\
 \mathcal I(K)&\lesssim h^{2\gamma-1}e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta} e^6,&\Delta>0,\\
 h Z^6,&\Delta=0,
 \end{cases}
 \qquad 0<h=|K|,\quad K\subseteq J .
 \end{aligned}                                                    \tag{11}
$$
Here $H_\gamma,W_\gamma$ retain the separate block suprema
of L25. In the strict case the second term is at most $c^6$
and a uniform quadratic bound follows if $e\le c\Delta^{3/4}$.
Choose $c$ once for L25, $\sup_J|q|\le r/4$, the lower threshold
of L26 and $\mathcal I(J)\le1/2$. L26 (hi-goal) then gives
simultaneously for all integers $k\ge0$
$$
 \sup_J\|q\|_{\dot H^k}\lesssim_k\|q_*\|_{\dot H^k},\qquad
 \sup_J\|q\|_{H^k}\lesssim_k M_k,\qquad \dot H^0=L^2 .           \tag{12}
$$
In particular $\sup_J\|q\|_{H^3}\le C_3 M_3$.

Restart with the actual height and velocity at an existing
face. Its local radius is at least $c_*/(1+C_3M_3)$ with strict
margin for the initial supremum. Uniqueness identifies the
overlap. Advancing by at most half this radius covers each
closed half of $[-1,1]$ in at most
$\lceil2(1+C_3M_3)/c_*\rceil$ steps by taking full steps up
to the last one. Apply (11)–(12) each time from the **original**
face, with no new weighted trace assumption. Equivalently, at
an open end (12) and the solved rows bound $\partial_t q$ in
each fixed $H^j$, giving a common strong limiting slope. Its
height follows from (10), and the local construction applies
there with matching jets by the rows. This supplies the smooth
restart in L26 §7. All estimates on a half have constants
independent of the number of restarts.

## 7. Physical traces and scope

Write $D_p=(I+p'p'^T)^{1/2}$, $\beta_p=p_0 D_p^{-2}p'$,
$n_p=\sqrt{Q_p}/\det D_p$. Return to
$\phi=c_0+p\cdot X+f$ with $f=F\circ C_p$. For
$f_0=f(0,\cdot)$, $f_1=\partial_\tau f(0,\cdot)$,
$$
 \begin{aligned}
 F_0&=f_0\circ D_p^{-1},\\
 q_*&=\big(n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0),
                   D_p^{-T}\partial_z f_0\big)\circ D_p^{-1},\\
 d_X f&=C_p^T q\circ C_p,\qquad
 \partial_\tau f=n_p q_{\rm t}\circ C_p+\beta_p\cdot\partial_z f .
 \end{aligned}
$$
By L13 §1 the physical divergence of
$Q(P)^{-1/2}m_{\rm flat}^{-1}P$, $P=d_X\phi$, is
$Q(P)^{-1/2}H_q^{\alpha\beta}\partial_{\alpha\beta}F$ evaluated
at $C_pX$. It vanishes by (10). For the physical lapse and
shift use $n_X^2=Q(P)/(1+|P_{\rm sp}|^2)$ and
$\beta_X=P_\tau P_{\rm sp}/(1+|P_{\rm sp}|^2)$.
The coordinate change gives
$$
 \begin{aligned}
 T&=-nH_q\,dt,\qquad \partial_t=nT+\beta_{\rm sh},\qquad
 n=n_X/n_p,\qquad \beta_{\rm sh}=D_p(\beta_X-\beta_p)/n_p,\\
 d\mu_g&=\sqrt{1+|P_{\rm sp}|^2}\,dz
       =\frac{\sqrt{1+|P_{\rm sp}|^2}}{\det D_p}\,dx,\\
 dV_{\mathbf g}&=n\,dt\,d\mu_g
       =\sqrt{Q(P)/Q_p}\,dt\,dx=\sqrt{Q(P)}\,d\tau\,dz .
 \end{aligned}
$$
Thus the lapse and its inverse, shift and slice density are
uniformly bounded on the ball. The physical half lengths are
$T_*/n_p$ locally and $1/n_p$ for the common interval, with
$0<c(A_1,q_1)\le n_p\le1$. At a new initial time use
$\tau-\tau_0$ and translate the normalized spatial argument by
$D_p\beta_p\tau_0$. The Fourier variables obey
$\xi_z=D_p^T\xi_x$. The bounded matrices and Jacobians give
equivalent fixed-order slope norms. For the weighted trace,
each block meets only $|j-l|\le C$ including the ball, with
comparable weights. Applying Plancherel at each output then
finite-overlap summation in $\ell^6$ proves equivalence in
both directions. The smooth block kernels also have bounded
$L^1$ norms, giving the corresponding mass comparison at
$h=n_p|K_{\rm phys}|$ for the perturbation slope.

**First unsupported comparison in this argument.** On the two
common halves the exact version of (5) can cost
$C\exp(C(M_3+\widetilde M_3))$ by (12). The desired estimate
for different data at a fixed plane under the trace hypotheses
of §6 alone is
$$
 \sup_{|t|\le1}\|q(t)-\widetilde q(t)\|_2
       \stackrel{?}{\lesssim}\|q_*-\widetilde q_*\|_2 .         \tag{13}
$$
Replacing $U$ by $CB^2$ on all short intervals fails already
on the exact solutions constructed here. Use the patches from
(9) with $F_1=a_R h(Rx)$, $F_0=0$, $R$ dyadic,
$a_R=\eta R^{1/2-\gamma}$ in the strict case, divided also by
$\sqrt{1+\log R}$ at equality. The required traces are
$O(\eta)$ by scaling and finite overlap. At zero
$U\simeq R a_R$, $B^2\lesssim R a_R^2$ and
$M_3\simeq R^{3/2}a_R\to\infty$. Continuity at zero rules
out that substitution uniformly over short intervals. This
leaves (13) for a different comparison argument. Jacobi
stability, general real $X_a$ estimates, rough limits,
localization and the unweighted endpoint are outside this proof.

## Local versions

The construction input is explicitly conditional in §1.
Only elementary analysis and the following reviewed modules
enter beyond it. The older L9 notes were checked as leads after
derivation. This calculation awaits fresh review.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L27.md) | (L27.1)–(L27.2), limit and common time | 8A076E171F34 |
| [Conventions](../notes/notation.md) | Plane chart and spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | §1, frame-chart, frame-metric, frame-solved | B24472725A08 |
| [L25](../tex/counting.tex) | §1, cnt-sizes, cnt-data, Lemma 3, cnt-trace and cnt-gap | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | §1, hi-goal and §7 | A0BFF4CCCF0C |
| [Earlier construction](L9-01-construction.md) | (C7)–(C11) and physical traces | 97745D9A1C3D |
| [Earlier audit](L9-03-audit.md) | (R3)–(R4) | 27CBEF976556 |
| [Earlier scope](L9-04-result.md) | (1)–(3) | D3BEFDE71535 |
