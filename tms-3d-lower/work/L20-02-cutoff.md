# L20-02 · The third time derivative after a spatial cutoff

25 December 2026 · [Card](L20.md) · [Conventions](../notes/notation.md)

**Result.** All of (L20.1) holds. Only the pure time derivative
requires a second term. For $\kappa=\ell_0$, $e=E_{>k}(t)$, a sharper
estimate independent of $B$ is
$$
 \|\partial_t^3 A\|_\infty\lesssim
 M\Lambda+
 |\kappa|^{(1+\gamma)/(1-\gamma)}
 e^{2/(1-\gamma)}M^{(3-4\gamma)/(1-\gamma)} .                 \tag{1}
$$
The second term ranges from $|\kappa|^5e^6 M$ at $\gamma=2/3$
to $|\kappa|^7e^8$ at $\gamma=3/4$. Its powers are sharp with
the first term retained and only an upper bound on $e$. Below,
(8) also retains the sharper tails in the estimate with $B$.
Small $D$ and the slope hypothesis suffice for (L20.2).

## Setting and the height

Use a smooth exact graph in the slice-preserving coordinates
$y=C_p X=(t,x)$ of [L13](../tex/frame.tex), with
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ on a closed
$0<|J|\le1$, $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$ and
$E=\sup_J E_t\le\varepsilon$, $E_t=\|q(t)\|_{H^{1+\gamma}}$.
Use component norms in $dx,dt$ and increasing-time derivatives
from within either face. All bounds are uniform in this range,
the planes, cutoff levels, intervals, directions and higher norms,
including on smooth exact approximants. Constants may use
$A_1,q_1$, the fixed cutoff and indicated derivative orders.
No spacetime bound on $B$ is assumed.

Use the unitary spatial Fourier transform, $D_x=-i\partial_x$,
$\mu_l=2^l$, $\mathsf S_l=\chi(D_x/\mu_l)$, $l\ge0$,
$\mathsf S_{-1}=0$, $P_l=\mathsf S_l-\mathsf S_{l-1}$ with
smooth real even $\chi$, one on the unit ball and zero at radius
two and beyond. At a fixed time set
$$
 \begin{gathered}
 q_l=P_l q,\quad d_l=\|q_l\|_\infty,\quad
 f_l=\mu_l^{1+\gamma}\|q_l\|_2,\quad c_l=\sqrt{\mu_l}d_l,\quad
 B^2=\sum_l c_l^2,\\
 \mathcal E(H)=\|(f_l)_{\mu_l>H}\|_{\ell^2},\qquad
 \mathcal B(H)=\|(c_l)_{\mu_l>H}\|_{\ell^2},\\
 M=2^k,\quad k\ge0,\qquad e=E_{>k}=\mathcal E(M),\qquad
 \Lambda=\Lambda_k=\sum_l\min(M,\mu_l)d_l .
 \end{gathered}
$$
For spatial derivatives write
$[G]_{r,M}=\sum_{|\alpha|\le r} M^{-|\alpha|}
\|\partial_x^\alpha G\|_\infty$. Bounded overlap gives
$\|f\|_{\ell^2}\lesssim E_t$. Bernstein in three dimensions gives
$$
 d_l+\|\partial_x q_l\|_3\lesssim\mu_l^{-\delta} f_l,\qquad
 \|\partial_x q_l\|_2\lesssim\mu_l^{-\gamma} f_l .
$$
Indeed the two costs from $L^2$ are $\mu_l^{3/2}$ and
$\mu_l^{1/2}$ before differentiation. Sum geometrically to get
$\sum_l d_l+\|\partial_x q\|_3\lesssim E_t$ and
$$
 \begin{aligned}
 M^{\delta-1}\Lambda
 &\lesssim\sum_{l\le k}2^{-(1-\delta)(k-l)}f_l
      +\sum_{l>k}2^{-\delta(l-k)}f_l\lesssim E_t,\\
 M^{-1/2}\Lambda&=\sum_l 2^{-|k-l|/2}c_l .
 \end{aligned}                                                   \tag{2}
$$
The second kernel is summable. Young on the zero extensions and
the positive diagonal give
$\int_I B^2\,dt\le\sum_{k\ge0}\mathcal J_k\lesssim\int_I B^2\,dt$
for $\mathcal J_k=\int_I\Lambda_k^2/M\,dt$. The sequence comparison
is on each slice before integration. There is no time supremum.

The bounded spatial gradient gives at most linear spatial growth
for a representative of $F$. Its cutoff $A=\mathsf S_k F$ preserves
any additive constant. Put $v=dA=\mathsf S_k q$ and
$h=h_{\rm tail}=F-A$. The commutations in time follow from
$F_t=q_{\rm t}$ and the smooth solved equation below. For $l>k$
invert the spatial gradient on the support of $P_l$ by
$-i\xi\cdot/|\xi|^2$ acting on $(q_l)_{\rm sp}$, with a smooth
enlargement of the annulus. Its kernel has $L^1$ size
$O(\mu_l^{-1})$. Telescoping in distributions identifies
$h=\sum_{l>k}P_l F$ independently of the constant. Hence
$$
 \begin{aligned}
 [v]_{r,M}&\lesssim_r E_t,\qquad
 M\|dh\|_\infty+M^2\|h\|_\infty
 \lesssim M\sum_{l>k}d_l\le\Lambda,\\
 \||\xi|^{2+\gamma}\widehat h\|_2+
 \||\xi|^{1+\gamma}\widehat{h_t}\|_2&\lesssim e,\\
 M^\delta\big(\|(M+|\xi|)\widehat h\|_1+
                \|\widehat{h_t}\|_1\big)
 &\lesssim \sum_{l>k}2^{-\delta(l-k)} f_l .
 \end{aligned}                                                   \tag{3}
$$
The last two lines use bounded overlap in $L^2_\xi$ and
$\mu_l^{3/2}\|q_l\|_2$ per annulus in $L^1_\xi$.
The last majorant has $\ell^2_k$ size $O(E_t)$ whereas
$\sum_k \mathcal E(2^k)^2=\sum_l l f_l^2$. No inversion on the
ball or scaled derivatives of the rough tail are used.

## The exact equation and the low output

In physical coordinates the density in the height divergence
is $Q(d_X\phi)^{-1/2}$ multiplying $m^{-1}d_X\phi$.
In the linear chart put
$\ell=C_p^{-T}p$, $\mathbf g_s=m+\ell\otimes s+s\otimes\ell+s\otimes s$,
$H_s=\mathbf g_s^{-1}$, $U_s=H_s(\ell+s)$,
$a_s=Q(p+C_p^Ts)^{-1/2}$ and $\varrho_s=Q_p^{-1/2}/a_s$.
For $s=q,v$, smallness gives $Q(p+C_p^Ts)\ge Q_p/2$,
$-H_s^{00}\ge1/2$ and $dV_{\mathbf g_s}=\varrho_s\,dt\,dx$.
The exact trace and curl are $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$
and $dq=0$. Thus
$$
 \begin{gathered}
 \partial_t q=\mathsf A^i(q)\partial_i q,\qquad
 \mathsf A^i_{00}=-2H_q^{0i}/H_q^{00},\qquad
 \mathsf A^i_{0j}=-H_q^{ij}/H_q^{00},\\
 \mathsf A^i_{j0}=\delta_{ij},\qquad \mathsf A^i_{jh}=0
 \quad(j,h\text{ spatial}).
 \end{gathered}                                                   \tag{4}
$$
All time differentiations precede the multiplier. Iteration
gives continuous time derivatives in each Sobolev order on the
given smooth graph. In particular $\partial_t v$ is
$\mathsf S_k(\mathsf A^i(q)\partial_i q)$. Solving at $v$ would
change the equation.

For a bounded smooth matrix $G=G(q)$ with bounded first derivatives,
the inputs $l\le k$ in $\mathsf S_k(G\partial_iq)$ cost
$C\sum_{l\le k}\mu_l d_l$. For $l>k$ expand
$$
 [\mathsf S_k,G]\partial_i q_l=
 \partial_i\mathsf S_k(Gq_l)-\mathsf S_k((\partial_iG)q_l)
       -G\partial_i\mathsf S_k q_l .
$$
The kernel $L_M=M^3 L(Mx)$ of $\mathsf S_k$ satisfies
$\|\partial_i L_M\|_1+\|L_M\|_{3/2}\lesssim M$.
The displayed terms cost $CM(1+\|\partial_x q\|_3)d_l$
together. This works at the overlap $l=k+1$ and at arbitrarily
high input with return to the ball. Consequently
$$
 \|\mathsf S_k(G\partial_i q)\|_\infty\lesssim\Lambda,\qquad
 [\partial^2 A]_{r,M}+M^{-1}[\partial_x\partial^2 A]_{r,M}
       \lesssim_r\Lambda .                                      \tag{5}
$$
Use (4) and spatial Bernstein on the output for the last bound.
Every third derivative with a spatial index is included.

Differentiate (4) and move one derivative to the output,
$$
 \begin{aligned}
 \partial_t^2 v&=\partial_i\mathsf S_k
     (\mathsf A^i(q)\mathsf A^j(q)\partial_jq)+\mathsf S_k\mathcal R,\\
 \mathcal R&=d\mathsf A^i(q)[\partial_tq]\partial_iq-
                   d\mathsf A^i(q)[\partial_iq]\partial_tq .
 \end{aligned}                                                   \tag{6}
$$
The divergence costs $CM\Lambda$ by (5) and the spatial rows of
$\mathcal R$ vanish. For the time row write $f=q_{\rm t}$,
$z=\partial_x f$, $W_{ij}=\partial_i(q_{\rm sp})_j$,
$w=\operatorname{tr}W$ just in this calculation. Differentiating
the inverse metric at zero in (4) gives
$d\mathsf A^i_{00}(0)[r]=2\kappa r_i+2\ell_i r_0$ and
$d\mathsf A^i_{0j}(0)[r]=-2\kappa r_0\delta_{ij}-\ell_i r_j-\ell_j r_i$.
Use $\partial_t q=(w,z)+O(|q||\partial_x q|)$.
The $00$ terms give $2\kappa(|z|^2-w^2)$, and the $0j$ terms
give another copy plus $\ell_i(w z_i-W_{ij}z_j)$. Hence
$$
 \mathcal R_{\rm t}=4\kappa(|z|^2-w^2)+
 \ell_i\partial_j\big(f(\delta_{ij}w-W_{ij})\big)
       +O(|q||\partial_xq|^2).                                  \tag{7}
$$
Here $\partial_jW_{ij}=\partial_i w$ because $W$ is a Hessian.
The spatial tilt is paid by (5). The last term consists of products
with two differentiated slopes and smooth coefficients bounded by
$C|q|$. In particular no frequency localization of that coefficient
is available.

## A sharper split of the two differentiated inputs

In any such product take the coefficient in supremum. Per unit of
that norm, inputs both at most $M$ cost $C\Lambda^2$. One above $M$
and the other at most $M$ cost $CM^{3/2}\Lambda M^{-\gamma}e$
using $\|L_M\|_2$. Both are $O(E_t M\Lambda)$. For both above
$M$, the $L^\infty$ kernel and two $L^2$ inputs give immediately
$CM^3(M^{-\gamma}e)^2=Ce^2 M^{2-2\delta}$. This proves the proposed
time bound without any restriction on the coefficient frequencies.

To keep the first term $M\Lambda$ in the optimization, order
$M<\mu_n\le\mu_l$ including the exchanged placement. For $H\ge M$
the pairs with $\mu_n\le H$ cost at most
$$
 C M^{3/2}\sum_{M<\mu_n\le H}\mu_n d_n
           \sum_{l\ge n}\mu_l^{-\gamma} f_l
 \lesssim M^{1/2}\Lambda e H^{1-\gamma}.
$$
Indeed the inner sum costs $C\mu_n^{-\gamma}e$ and
$\sum_{\mu_n>M}d_n\le\Lambda/M$. With both inputs above $H$ use
either $CM^3 H^{-2\gamma}\mathcal E(H)^2$ as above, or
$$
 \begin{aligned}
 C M^{3/2}\sum_{\mu_l>H}\mu_l^{-\delta} f_l
         \sum_{H<\mu_n\le\mu_l}2^{-(l-n)/2}c_n
 \lesssim M^{3/2}H^{-\delta}\mathcal E(H)\mathcal B(H) .
 \end{aligned}
$$
This last sum uses $\|\partial_xq_n\|_\infty\lesssim\sqrt{\mu_n}c_n$,
$\|\partial_xq_l\|_2\lesssim\mu_l^{-\gamma}f_l$ and Cauchy–Schwarz
on every diagonal before geometric summation. These estimates
include all comparable and separated inputs, without any gain
assumed on the two opposite modulations.

Set $\vartheta=(1-2\delta)^{-1}=1/(2(1-\gamma))$.
In the cubic remainder take $H=M^\vartheta$.
The middle sum uses $H^{1-\gamma}=\sqrt M$. For the two upper
inputs use $\|q\|_\infty\le\Lambda$ and $M^3 H^{-2\gamma}\le M$
since $\gamma\vartheta\ge1$, including equality at $2/3$.
Thus the cubic remainder costs $O(E_t^2 M\Lambda)$.

For the first term in (7), if $\kappa e=0$ no high pair remains.
Otherwise take $\varepsilon$ small enough that
$z_*=|\kappa|e M^{-\delta}\le1$ and set
$$
 H_*=\left(\frac{\sqrt M}{|\kappa|e}\right)^{1/(1-\gamma)}
     =M z_*^{-2\vartheta}.
$$
The middle sum with its coefficient now costs $CM\Lambda$.
For the upper pairs the two bounds give
$$
 \begin{aligned}
 [\partial_t^3 A]_{r,M}
 &\lesssim_r M\Lambda+
 |\kappa|\min\big\{
  M^{3/2}H_*^{-\delta}\mathcal E(H_*)\mathcal B(H_*),
  M^3 H_*^{-2\gamma}\mathcal E(H_*)^2\big\}\\
 &\lesssim_r M\Lambda+\min\big\{
  M^{3/2}z_*^\vartheta\mathcal B(M),\,
  |\kappa|e^2 M^{2-2\delta}z_*^{4\gamma\vartheta}\big\}.
 \end{aligned}                                                   \tag{8}
$$
Interpret the added terms as zero if $\kappa e=0$. The first
choice on the second line is L14's mixed estimate. The other is
(1) since $2-2\delta-4\gamma\delta\vartheta=(3-4\gamma)/(1-\gamma)$.
Extra scaled spatial derivatives act on the output kernel and have
the same bounds up to constants. In particular
$\sum_k M^{-3}[\partial_t^3 A]_{r,M}^2\lesssim_r B^2$ by (2),
$\mathcal B(M)\le B$ and the geometric decay in $z_*^\vartheta$.

More precisely the only obstruction modulo $O_r(M\Lambda)$ is
$$
 4\kappa\,\mathsf S_k\left(
  |\partial_x(q^{>})_{\rm t}|^2-
       (\partial_i(q^{>}_{\rm sp})_i)^2\right),\qquad
 q^{>}=\sum_{\mu_l>H_*}q_l.                                    \tag{9}
$$
For $\kappa e=0$ take this expression to be zero. Otherwise the
cut in (9) is a numerical split on the chosen slice. No derivative
of $H_*$ enters. Thus even on a tilted graph a small signed
projection in (9) suffices. A uniform estimate by $M\Lambda$ for
all traces on a given plane holds exactly when $\ell_0=0$ in the
stated range. Indeed $\ell_0=p_0/(\sqrt{Q_p}\sqrt{1+|p_{\rm sp}|^2})$.

## Tilt test and sharpness of the additive term

Fix any admissible $\kappa\ne0$. Choose a real even Schwartz
$\psi$ with Fourier support in $|\xi|<1/4$, $\psi(0)=1$ and
$\Delta_x\psi(0)=0$. For instance replace a real even bump of value
one with that Fourier support by $(4\psi_0(x/2)-\psi_0(x))/3$.
For dyadic $H\ge16M$, $\tau>0$ small and $\sigma=0$ or $1$ take
$$
 \begin{aligned}
 a&=\tau M^{3/2}H^{-1-\gamma},\\
 F(0,x)&=\sigma(a/M)\psi(Mx)\cos(4Mx_1),\\
 q_{\rm t}(0,x)&=a\psi(Mx)\cos(Hx_1).
 \end{aligned}                                                   \tag{10}
$$
These data are compatible with (4). Plancherel on the two pairs
of disjoint balls gives $E_0\simeq e\simeq\tau$. The spatial slope
contributes at most $C\tau(M/H)^{1+\gamma}$. All occupied blocks
are above $k$, with bounded count. Reconstruction at zero of the
velocity and the kernel bounds give $\Lambda(0)\simeq Ma$ and
$B(0)=\mathcal B(M)\simeq\sqrt H a$.

These are exact graphs on a two-sided interval of length comparable
to $H^{-1}$ by the series in L13, §3.1. Its proof works on the
whole plane family here. In (4) the constant matrices are symmetric,
the series for the nonlinear terms have coefficients at degree $b$
bounded in absolute sum by $C^b$ uniformly on this family, and the
product constant of $H^{1+\gamma}$ is uniform. In the iteration
from input radius $2H$, degree $j$ has support in radius $2Hj$
and size at most $E_0 2^{1-j}j^{-2}e^{2Hj|t|}$. The differentiated
factor costs $2Hj$, canceled by integration of the exponential.
The convolution of two copies of $j^{-2}$ costs $Cj^{-2}$ by splitting
at $j/2$, so the degree sum closes for small $\tau$. This gives
smooth convergence for $2H|t|\le(\log 2)/2$, $E\lesssim\tau$ and
$Q\ge Q_p/2$. Either half tests a face. No common lifespan is required.

At $t=0$, $v=0$. For $\sigma=0$ one recovers L14 exactly.
Write $f=q_{\rm t}(0)$, $b'=\ell_{\rm sp}$ and
$d'=1-|b'|^2$. On the slice the shift is $fb'$,
$n^2=1-2\kappa f-d'f^2$ and $\partial_t q_{\rm t}=2f b'\cdot\partial_x f$.
Differentiating the shift
$g^{-1}((\kappa+q_{\rm t})q_{\rm sp}+q_{\rm t}b')$ gives
$(\kappa+d'f)\partial_x f+fb'(b'\cdot\partial_x f)$ there.
Hence (4) gives
$$
 \partial_t^2 q_{\rm t}
  =n^2\Delta f+3 f^2(b'\cdot\partial_x)^2 f+
      2(\kappa+d'f)|\partial_x f|^2+6f(b'\cdot\partial_x f)^2 .
$$
The cutoff kills the odd harmonics and those at $\pm2H$.
At $x=0$ the passed parts of $|\partial_x f|^2$ and $f\Delta f$
are $a^2H^2/2$ and $-a^2H^2/2$. This yields
$$
 \partial_t^3 A(0,0)=2\kappa a^2H^2,\qquad
 \frac{|\partial_t^3 A(0,0)|}{M\Lambda(0)}
 \simeq\frac{|\kappa|\tau H^{1-\gamma}}{\sqrt M}.               \tag{11}
$$
For $\sigma=1$, (6)–(7) give the first equality up to $O(M\Lambda)$
since the velocity part is unchanged and $|w|\lesssim Ma$ there.
In both cases the ratio is unbounded already for $M=1$.

For a prescribed sufficiently small upper bound $e_0$ on $e$,
take $\tau=c e_0$ with $c$ fixed small. Round $H$ up dyadically from
$C_*(\sqrt M/(|\kappa|\tau))^{1/(1-\gamma)}$. For any fixed constant
on $M\Lambda$, choose $C_*$ sufficiently large that subtracting
that bound leaves at least half the main term in (11).
The surviving size is comparable, with constants depending on
$C_*$, to
$$
 |\kappa| e_0^2 M^3
       \left(\frac{\sqrt M}{|\kappa|e_0}\right)^{-2\gamma/(1-\gamma)} .
$$
This is precisely the order in (1). Dividing by $B$ gives
$M^{3/2}(|\kappa|e_0 M^{-\delta})^\vartheta$ up to fixed factors.
This tests the powers at fixed plane, as $M$ increases or $e_0$
decreases, and also in the tilt if arbitrarily small nonzero time
components occur in the family.

## The optical estimates only need $D$

For $I\subseteq J$, $d=|I|>0$, put $P_M=1+Md$,
$\mathcal J=\mathcal J_k$, $D=\sqrt{d\int_I\Lambda^2\,dt}$.
Select a common interior $t_*$ with $d\Lambda(t_*)^2\le2M\mathcal J$
by averaging and let $K=\Lambda(t_*)+M\mathcal J$, $R=\Lambda+K$.
If $\mathcal J=0$, (2) and continuity give $q=0$ on $I$, and
the phases are flat. Otherwise Cauchy–Schwarz gives
$$
 \begin{aligned}
 \int_I\Lambda\,dt&\le D,\qquad
 \mathcal J\le D\sup_I(\Lambda/M)\lesssim E M^{-\delta} D,\\
 dK&\le\sqrt2D+D^2,\qquad
 \sup_I(R/M)\lesssim E M^{-\delta}(1+D),\\
 P_M K/M&\lesssim E M^{-\delta}+D,\qquad
 \int_I R^2\,dt\lesssim M\mathcal J\quad(D\le1).
 \end{aligned}                                                   \tag{12}
$$
In the last bound $\sqrt d\,M\mathcal J=D\sqrt{M\mathcal J}$.
Small $D$ therefore controls the needed unweighted mass at this
cutoff. It does not prescribe the subsequent $(\lambda/M)\mathcal J$
budget for an arbitrarily large output frequency.

For the coarse graph the full coordinate connection and second
form are $\mathbf\Gamma_v=U_v\otimes\partial v$,
$\Theta_v=a_v\partial v$. In particular every component, including
the time row, costs $C_r\Lambda$ in $[\,\cdot\,]_{r,M}$ by (5).
For a vector $Z$ one has
$$
 \varrho_v^{-1}\mathbf D^v_\alpha(\varrho_v Z)
 =\partial_\alpha Z+U_v(\partial_\alpha v)(Z)
                     +(\partial_\alpha v)(U_v)Z
$$
by the determinant derivative. A symmetric multiplier bound alone
would miss the skew components. Here the graph formula supplies all
entries. Projection of the flat ambient curvature with the upward
normal gives
$\mathbf R_{v,\alpha\beta\gamma\delta}
=\Theta_{v,\alpha\gamma}\Theta_{v,\beta\delta}
-\Theta_{v,\alpha\delta}\Theta_{v,\beta\gamma}$, of size
$C_r\Lambda^2$ in the same norms. Its contraction is
$$
 \mathbf{Ric}_v(V,V)=
 (\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)-
 H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot)).
$$
The trace need not vanish.

For completeness use $n_v=(-H_v^{00})^{-1/2}$, $T_v=-n_vH_v dt$,
$\beta_v=\partial_t-n_vT_v$ and $g_v$ the induced spatial metric.
The inverse is $-T_v\otimes T_v+g_v^{-1}$ in this splitting.
For $Y=d\mathcal U$, $Y_{\rm sp}=\zeta$, the future branch gives
$Y_0=-\mathcal H$, $\mathcal H=n_v|\zeta|_{g_v^{-1}}-\beta_v\cdot\zeta$,
$V=H_vY$, $V^0=|\zeta|_{g_v^{-1}}/n_v$, $W=V/V^0=(1,\mathcal H_\zeta)$.
Launch $\dot x=\mathcal H_\zeta$, $\dot\zeta=-\mathcal H_x$ from
$(x_*,\eta)$, $1/2\le|\eta|\le2$. Since
$|\mathcal H_x|\lesssim\Lambda|\zeta|$, (12) gives
$|\zeta-\eta|\lesssim D$ on either side with a uniform annular
margin for small $D$. Speed is bounded. Where inversion holds,
transport $x_*\cdot\eta$ to obtain the phase. The identity
$\frac d{dt}(\zeta\cdot\delta x)=0$ for variation of $x_*$ follows
from degree one homogeneity and proves $Y_{\rm sp}=\zeta$.

For $S=(\mathbf D^v)^2\mathcal U$ we have
$S(V,\cdot)=0$ and $\partial_\alpha Y_\beta
=S_{\alpha\beta}+\mathbf\Gamma^\rho_{v,\alpha\beta}Y_\rho$.
Commuting the derivatives of $Y_\beta$ contributes
$-V^\rho(\mathbf R_v)^\sigma{}_{\beta\rho\alpha}Y_\sigma$.
Differentiating $V$ in $V^\rho\mathbf D^v_\rho Y_\beta=0$ gives
the other term in
$$
 \mathbf D^v_V S=-SH_v S-\mathbf R_v(\cdot,V,\cdot,V).             \tag{13}
$$
Initially $S_{ij}=-(\ell+v)(V)\partial_{ij}A$, and the null
contraction recovers the other slots. In coordinates divide by
$V^0\simeq1$. Along rays
$|S|\le CK+C\int_I(\Lambda|S|+|S|^2)\,dt$ with the integral
restricted to the traversed segment. By (12) a bound $2CK$
improves to $3CK/2$ for small $D$. Thus
$|\partial_x W|\lesssim R$. The position Jacobian differs from
$I_3$ by at most $\exp(C\int_I R\,dt)-1<1/2$. For fixed cutoff
the Hamiltonian has uniformly bounded spatial and momentum
derivatives on the annulus, giving uniform continuity in time of
the position Jacobian. At any putative first loss of inversion the
strict bound still holds. Subtracting the identity leaves a global
contraction for the inverse equation on $\mathbb R^3$, which excludes
such loss. The same argument starts the inverse near launch and
extends through both faces.

Let $[\,\cdot\,]_r$ include the supremum of derivatives through
order $r$ in $M^{-1}\partial_x,P_M^{-1}\partial_\eta$ at fixed
time. Write $\mathcal L=\partial_t+W^i\partial_i$ and
$\mathcal Z_{ij}=\partial_{\eta_i}\partial_{x_j}\mathcal U$.
The label derivative of the phase is transported, so
$\mathcal L\mathcal Z=-\mathcal Z\partial_x W_{\rm sp}$,
$\mathcal Z(t_*)=I_3$. This gives the order zero case of
$$
 [S]_r\lesssim_r K,\qquad
 [\mathcal Z-I_3]_r\lesssim_r D,\qquad
 [\partial_x W]_r\lesssim_r R .                                  \tag{14}
$$
At positive order $r$ use (14) through order $r-1$. A derivative
of $Y_{\rm sp}$ of order $r$ with a label costs $C_r/P_M$ by
removing that derivative and using $\mathcal Z$. A purely spatial
one costs $C_r R/M$ by the coordinate identity for $\partial Y$.
These bounds pass to $Y_0,V,W$ by composition and (12).
For any scaled multi-index $\alpha$ of length $r$,
$$
 [\mathcal D^\alpha,\mathcal L]G
 =\sum_{0<\beta\le\alpha}\binom{\alpha}{\beta}
  M(\mathcal D^\beta W^i)\mathcal D^{\alpha-\beta}
                     (M^{-1}\partial_i G).
$$
The coefficient is bounded by $C_r(R+M/P_M)$ with integral
$O_r(1)$ since $Md/P_M\le1$. The terms with $|\beta|=1$ act
on order $r$ of $G$ and enter this linear rate. In (13) the
connection and quadratic Hessian terms add $C_r R$ to the rate.
The remaining products, including $|\beta|\ge2$ in the commutator,
cost at most $C_r((R+M/P_M)K+\Lambda^2)$ by the product rule.
Initial data cost $C_r\Lambda(t_*)$. Gronwall gives the first
bound, then the formula for $\partial_xY$ gives the third.
For $\mathcal Z-I_3$ use zero initial data and the same linear
rate, with lower order source bounded by
$C_r(R+(R+M/P_M)D)$. This proves (14) with the original smallness
threshold independent of $r$. Only spatial derivatives of
$\partial^2 A$ entered, including $\partial_x\partial_t^2 A$.

Unscaled $\partial_\eta Y_{\rm sp}$ is $\mathcal Z$ up to transpose
and $\partial_\eta Y_0=-\mathcal Z W_{\rm sp}$ with column convention.
Thus $[\partial_\eta(Y,V,W)]_r\lesssim_r1$. On the sphere
$u=\mathcal U|_{\mathbb S^2}$, $L'_v=H_vdu$,
$b_v^{-1}=-T_vu=|\zeta|_{g_v^{-1}}=1+O(E+D)$,
$L_v=b_v L'_v=T_v+N_v$ with $N_v$ the unit spatial gradient.
Here $n_v=1+O(E)$, $\beta_v=O(E)$ and
$dV_{\mathbf g_v}=n_v\,dt\,d\mu_{g_v}=n_v b_v\,dt\,d\mu_\gamma\,du$
on regular sections. For either sign the phase
$\epsilon|\xi|u(t,x,\epsilon\xi/|\xi|)$ starts at $x\cdot\xi$.
The two signs in the mixed derivative multiply to $+1$. For $q=0$
the phases are $x\cdot\xi-\epsilon(t-t_*)|\xi|$. Restricting a
constructed flow keeps its original anchor and constants. A new
choice of anchor constructs another flow.

## Where the exceptional term enters

Put $\mathcal C=(\ell+v)(V)$ and $c=\mathcal C|_{\mathbb S^2}$.
Since $1-(\ell+v)(U_v)=a_v^2$, differentiation gives
$$
 d\mathcal C=S(U_v,\cdot)+a_v^2\partial^2 A(V,\cdot).
$$
By (14), $[d\mathcal C]_r\lesssim_r R$ and
$[\partial_\eta d\mathcal C]_r\lesssim_r P_M K+\Lambda$.
In (13) solve for $\partial_t S$ at cost
$C_r(MK+RK+\Lambda^2)$ using (14) at one higher spatial order.
The derivatives of $V$ cost $C_r R$ by the coordinate formula
for $\partial Y$. Hence (5), (12) and $R^2\lesssim MR$ give
$$
 [\partial_{\alpha\beta}\mathcal C-
    \mathbf1_{\alpha=\beta=0}a_v^2 V^0\partial_t^3 A]_r
       \lesssim_r MR .                                          \tag{15}
$$
On the exact graph, harmonicity, $\partial^2u=S+c\partial^2A$
and $H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$ give
$$
 \square_{\mathbf g}(u+hc)=H_q^{\alpha\beta}
   (S_{\alpha\beta}+2\partial_\alpha h\,\partial_\beta c
                        +h\,\partial_{\alpha\beta}c).
$$
Keep $h,dh,H_q$ outside the scaled derivative norms.
The size of the exceptional product in this last row satisfies
$$
 \|h\|_\infty [\partial_t^3A]_{r,M}
 \lesssim_r \Lambda^2/M+ E^6\Lambda/M .
$$
Indeed (1) costs at most $CM(\Lambda+E^6)$ in the exponent
range. The time integral is $O_r(\mathcal J+E^6 D/M)$.
The full row thus has integrated coefficient cost
$O_r(D+D^2+\mathcal J)$ by (12). No extra term is required in
the ray mass.

There is a pointwise distinction even after multiplication by $h$.
Use (10) with $\sigma=1$, anchor zero and fixed $M$. By continuity
shrink a symmetric interval about zero so $\Lambda$ stays within
factors $4/5$ and $5/4$ of $\Lambda(0)$, $M\mathcal J\le\Lambda(0)$
and $D$ is small. Zero is a good anchor. For any fixed $C_0>0$ a
fixed large dyadic multiple $\lambda$ of $M$ and a further shrinking
give $MP_M\le C_0\lambda$ and small $(\lambda/M)\mathcal J$.
On the entire launch slice $v=0$, $\partial^2 A$ has only a $00$
entry, the curvature vanishes by Gauss and $S=0$. Thus (13)
gives $\partial_t S=0$ there. At the origin
$$
 \partial_t^2 c=2Q_p^{-1}\kappa a^2H^2+O(M\Lambda),\qquad h=a/M .
$$
All other wave terms cost $O(Ma^2)$ there by (15), and
$-H_q^{00}\ge1/2$. Thus $|h\partial_t^2 c|$ and
$|\square_{\mathbf g}(u+hc)|$ at that point exceed any prescribed multiple
of $\Lambda R/M\simeq Ma^2$ as $H\to\infty$, uniformly in direction.
This tests absorption into that product alone. It does not disprove
a larger bound including $K$, or the integrated estimate.

## First remaining implication

These are coefficient bounds on an existing exact graph. Even on
one interval with the two additional frequency budgets the next
operator assertion still needs proof. For example, for smooth
amplitudes supported in $|\xi|\simeq\lambda$ and
$\Phi_\epsilon=\epsilon|\xi|(u+hc)(t,x,\epsilon\xi/|\xi|)$, test
$$
 \left\|(2\pi)^{-3/2}\int e^{i\Phi_\epsilon(t,x,\xi)}
            a(t,x,\xi)f(\xi)\,d\xi\right\|_{L^2_x}
 \stackrel{?}{\lesssim}
 \sum_{|\alpha|+|\beta|\le r}
 \|(M^{-1}\partial_x)^\alpha(M\partial_\xi)^\beta a\|_\infty
 \|f\|_{L^2_\xi}
$$
for some fixed finite $r$. This note provides no projected launch,
dispersion, transfer or strict improvement of the mass in L19.
The derivation and tilt test here await independent review.

## Local versions

Only the graph identities, elementary estimates and reviewed L13–L14
calculations were needed. L3 provided questions to retest.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L20.md) | (L20.1)–(L20.2) | CA1FBC96FBFC |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | eq:frame-chart, eq:frame-metric, eq:frame-vertical, eq:frame-symbols, eq:frame-solved, eq:frame-slope, sec:frame-series | B24472725A08 |
| [L14](../tex/source.tex) | eq:src-residual, eq:src-quadratic, eq:src-middle, eq:src-mixed, eq:src-test, eq:src-obstruction | 002E316EA05A |
| [L19](../tex/propagation.tex) | eq:pr-after, sec:pr-next | 38C7D1A39BB5 |
| [Internal card](L3.md) | A–C | 58AE306DDD2A |
| [Internal cutoff](L3-01-jets.md) | (J1)–(J11) | 382B28970234 |
| [Internal synthesis](L3-04-result.md) | (1), (3)–(9), (11)–(12) | 47582C77F0D3 |
