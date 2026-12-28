# L6-04 · From scalar waves to projected one-forms

24 December 2026 · [Card](L6.md) · [Conventions](../notes/notation.md)
· [Local calculation](L6-01-recovery.md) · [Transfer](L6-02-transfer.md)
· [Independent review](L6-03-audit.md)

## Statement

On the given smooth exact graph, (L6.1)–(L6.3) hold. A stronger
form of recovery in (6) below keeps a local spatial norm of the
input until after estimating the projection errors. It gives the
single-interval estimates with $D_j$ for the actual Codazzi columns,
the coordinate Hessian and the slope.

Use the slice-preserving chart $y=C_p X$, renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$, $q=dF\in C(J,H^\infty)$,
$Q(p+C_p^Tq)\ge Q_p/2$, $2/3\le\gamma\le3/4$,
$E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le\varepsilon$. Write
$L_p=|p|+E$, $\delta_p=L_p E$. Take $I\subseteq J$ closed,
$0<d_I=|I|\le |J|\le1$, dyadic $\lambda=2^j\ge2$, $r=1/\lambda$,
$1\le M=\mu_k\le\lambda$ and
$$
 \begin{gathered}
 \Lambda_l=\sum_{n\ge0}\min(\mu_l,\mu_n)\|q_n\|_\infty,\qquad
 \mathcal J=\int_I\Lambda_k^2/M\,dt,\qquad D^2=Md_I\mathcal J,\qquad
 M(1+Md_I)\le C_0\lambda,\\
 D,\quad(\lambda/M)\mathcal J,\quad\mathcal I(I)\le\eta_0,\qquad
 \mathcal I(W)=\int_W B^2\,dt,\qquad B^2=\sum_l\mu_l\|q_l\|_\infty^2 .
 \end{gathered}
$$
Here and below each listed budget is small. The full mass condition
is additional to [L5-04 (1)](L5-04-result.md). Constants and thresholds
can depend on $A_1,q_1,C_0$, fixed cutoffs, profiles and any fixed
norm exponents. They are uniform in all remaining parameters including
$\lambda/M$, interval lengths, both faces, signs, higher norms,
truncations and observation measures. All component norms are
positive, using $dx$ on slices and $dt$ for sources.

For a closed interval $K\subseteq I$ of positive length and a
locally $C^1$ one-form $G$ up to the faces set
$$
 \mathcal L G=(f,\Omega)=(\mathbf D^\alpha G_\alpha,dG),\quad
 E_G(K)=\sup_{s\in K}\|G(s)\|_2,\quad
 \mathcal F_G(K)=\|\mathcal L G\|_{L^1_K L^2_x},\quad
 \mathcal E_K(G)=E_G(K)+\mathcal F_G(K)<\infty .
$$
Allow complex forms and all input frequencies. Write
$\Pi_\lambda=\pi(D_x/\lambda)$ for any smooth spatial multiplier
supported at $1/2\le|\xi|/\lambda\le2$. Let $\sigma$ be a nonzero
finite positive Borel measure on $K$,
$m_r=\sup_c\sigma([c,c+r])$, $m_T=\sigma(K)$.
For $2<p_t<\infty$, $1/p_t+1/p_x=1/2$, the estimates are
$$
 \begin{aligned}
 \|\Pi_\lambda G\|_{L^2(d\sigma)L^\infty_x}
 &\lesssim \lambda^{3/2}
       \sqrt{m_r\log(1+m_T/m_r)}\,\mathcal E_K(G),\\
 \|\Pi_\lambda G\|_{L^{p_t,2}(d\sigma)L^{p_x}_x}
 &\lesssim_{p_t}(\lambda^3m_r)^{1/p_t}\mathcal E_K(G).
 \end{aligned}                                                    \tag{1}
$$
The second includes ordinary $L^{p_t}$, hence (L6.3) at $p_t=3$.
The time Lorentz norm is on the spatial norm, as in L5-04 (7).

Let $w_{ab}=\Theta(e_a,e_b)$ in the L0 frame, $G^{(b)}=\Theta(\cdot,e_b)$
for the four columns, and
$$
 \begin{aligned}
 V_j&=((G^{(b)})_{b=0}^3,w,\Theta,\partial_{t,x}q,\lambda q),\\
 D_j(K)&=\sum_{l\ge0}\min(1,\mu_l/\lambda)b_l(K),\qquad
 b_l(K)=\mu_l\sup_K\|q_l\|_2+
           \sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2 .
 \end{aligned}
$$
For these fields,
$$
 \begin{aligned}
 \|\Pi_\lambda V_j\|_{L^2(d\sigma)L^\infty_x}
   &\lesssim\lambda^{3/2}\sqrt{m_r\log(1+m_T/m_r)}\, D_j(K),\\
 \|\Pi_\lambda V_j\|_{L^{p_t}(d\sigma)L^{p_x}_x}
   &\lesssim_{p_t} (\lambda^3m_r)^{1/p_t}D_j(K).
 \end{aligned}                                                    \tag{2}
$$
The direct proof gives $L^{p_t,2}$ also in (2) for $2<p_t\le3$.
The low subtraction of L6-01 extends this refinement to $p_t>3$.
One may use $D_j(J)$ throughout. This step uses no propagation
over a partition of $J$.

## A local comparison for the entire frame

Suppose $r\le |K|$. Fix any grid of closed time cells $C_m$ of
length $r$, with disjoint interiors. For each cell meeting $K$,
$W=W_m=K\cap(C_m+[-4r,4r])$ has length between $r$ and $9r$.
Let $\Gamma_x(y)=r^{-3}(1+|y-x|/r)^{-12}$ and write
$[u]_x=\int\Gamma_x|u|$, $|u|_{x,r}=[|u|^2]_x^{1/2}$.
Choose **any** $\bar s\in W$, put $s_l=\mathsf S_l q$,
$v_x=s_j(\bar s,x)$, $A_x=e^{(j)}(\bar s,x)$ and
$\omega_*=r\Lambda_j(\bar s)$. For every $s\in W$ we claim
$$
 \begin{aligned}
 |q(s)-v_x|_{x,r}+|s_j(s)-v_x|_{x,r}&\lesssim\omega_*,\\
 |e(s)-A_x|_{x,r}+|e^{(j)}(s)-A_x|_{x,r}
     &\lesssim L_p\omega_* .
 \end{aligned}                                                    \tag{3}
$$
No time derivatives of high frequency tails are required.

For the first term use the slope current of
[L1-01 (C8)–(C10)](L1-01-current.md), subtracting the tangent
affine function at $v=v_x$. With $z=q-v$, let
$$
 R_v(q)=\varrho_q-\varrho_v-d\varrho_v(z),\qquad
 \mathfrak h^\alpha=\delta^\alpha_0 R_v-z_0\partial_{q_\alpha}R_v.
$$
With $v$ held constant, $\partial_\alpha\mathfrak h^\alpha=0$
by $dq=0$ and $\partial_\alpha(\partial_{q_\alpha}\varrho_q)=0$.
Since $\partial^2_{qq}\varrho(0)=Q_p^{-1}m^{-1}$,
$\mathfrak h^0=(2Q_p)^{-1}|z|^2+O(E|z|^2)$ and
$|\mathfrak h^i|\lesssim |z|^2$. This is a coordinate density in
$dt\,dy$, using $y$ now for the spatial variable of integration.
Multiplication by $\Gamma_x$ and integration give
$|\frac d{ds}\int\Gamma_x\mathfrak h^0|\lesssim
 r^{-1}\int\Gamma_x\mathfrak h^0$.
The weight is integrable with $|\nabla\Gamma_x|\le12r^{-1}\Gamma_x$
almost everywhere. A large compact cutoff passes to the limit by
boundedness of $q,v$. Gronwall costs only a fixed constant in either
direction. At $\bar s$,
$|q(\bar s,y)-v_x|\lesssim\omega_*(1+|x-y|/r)$ by Bernstein below
$j$ and the absolute tail above. This proves the first bound for
$q$. Convolution by $\mathsf S_l$, $l\ge j$, preserves constants
and has bounded norm on $L^2(\Gamma_x\,dy)$ by translation at cost
$(1+|z'|/r)^6$ for shift $z'$. This proves the $s_j$ bound.

Here is a discrete stability calculation for the frame. For two
slope slices from the given class, denote their differences by
$\Delta$. For $X=L^\infty$ or $L^2(\Gamma_x\,dy)$,
$$
 \|\Delta e^{(k')}\|_X
 \lesssim L_p\sup_{0\le l\le k'}\|\Delta s_l\|_X .               \tag{4}
$$
The same calculation for point values compares different spatial
points. Indeed [L0-01 (G6)–(G9)](L0-01-geometry.md) gives
$Y_l=P_l^{\rm tan}Y_{l-1}$ with $Y_{-1}=I_4$,
$P_l^{\rm tan}=I_4-U_{s_l}\otimes q_l$.
The transition products are bounded, $|U_{s_l}|\lesssim L_p$ and
$\sum_l\|q_l\|_\infty\lesssim E$. Expand the difference of products,
with the first slice on the left and the second on the right.
A difference hitting $U$ costs after summation
$CE\sup_l\|\Delta s_l\|_X$. The remaining terms have the form
$-\sum_{l=0}^{k'}\mathcal A_l(\Delta s_l-\Delta s_{l-1})$ where
$$
 \mathcal A_l z'=
 P_{k'}^{{\rm tan},1}\cdots P_{l+1}^{{\rm tan},1}
       (U_{s_l^1}\otimes z') Y_{l-1}^2 .
$$
Superscripts $1,2$ label the slices. Each coefficient is $O(L_p)$
and the sum of the $L^\infty$ norms of its successive differences
is $O(E)$, since the three changes cost respectively
$C L_p^2\|q_{l+1}^1\|_\infty$, $C\|q_{l+1}^1\|_\infty$ and
$C L_p^2\|q_l^2\|_\infty$. Sum by parts using $\Delta s_{-1}=0$.
The normalization $Y\mapsto Y(m^{-1}Y^T\mathbf g_{s_{k'}}Y)^{-1/2}$
is smooth in this neighborhood and the differential of
$\mathbf g_{s_{k'}}$ costs $O(L_p)$. This proves (4), also in the
limit by convergence of the frame. In particular
$|e-I_4|+|e^{(j)}-I_4|\lesssim\delta_p$.

For the slices at $s,\bar s$, the slope estimate gives
$\sup_x|\Delta q|_{x,r}\lesssim\omega_*$. Thus
$\|\Delta s_j\|_\infty\lesssim\omega_*$ by the cutoff kernel
and Cauchy–Schwarz. For $l<j$ use $\mathsf S_l\mathsf S_j=\mathsf S_l$.
For $l>j$ use the preceding weighted convolution bound.
This controls the time difference in (4) in local mean.
At $\bar s$ the spatial variation of $e^{(j)}$ between $x,y$
costs $CL_p\Lambda_j(\bar s)|x-y|$ by (4) and Bernstein. The
remaining increments of the unnormalized frame cost at most
$CL_p\sum_{l>j}\|q_l(\bar s)\|_\infty\le CL_p\omega_*$,
and the Gram factor obeys the same bound. This proves (3).

Choosing a minimizer of $B$ gives (L6.1), since
$\Lambda_j\lesssim\sqrt\lambda B$ and $|W|\ge r$. For recovery
choose a minimizer of $\Lambda_j$ instead. With a common $K$,
even with independently chosen grids at each scale,
$$
 \omega_{jm}=r\min_{W_m}\Lambda_j
 \lesssim\eta_m=\sqrt{\mathcal I(W_m)},\qquad
 \sum_{j\ge1:\,2^{-j}\le|K|}\sum_m\omega_{jm}^2
 \lesssim\sum_j 2^{-j}\int_K\Lambda_j^2\lesssim\mathcal I(K).
                                                                    \tag{5}
$$
Use $r^2\min_W\Lambda_j^2\le r\int_W\Lambda_j^2$, bounded overlap,
and [L0-01 (G5)](L0-01-geometry.md). A large instantaneous $B(t)$
does not have to be charged to every nearby observation.

## Recovery after projection

Use the fixed operators $\mathcal T_j^\iota$ of [L2.B](L2.md)
on $K$, $\iota=+$ on the earlier half and $-$ on the later half,
using both values at the midpoint. Put $G_*^\iota=e^{-T}\mathcal T_j^\iota(e^TG)$.
For $t\in C_m\cap K^\iota$ and the second choice in (5), let
$\mathcal A_r u(x)=|u|_{x,r}$ and $\mathcal H=(-\varrho_q f,\Omega_{0i})$.
For each $x$ there is a matrix Fourier multiplier $\mathcal B_x$
with convolution kernel bounded by $C_N r^{-3}(1+|\cdot|/r)^{-N}$
for every fixed $N$, such that
$$
 \begin{aligned}
 &|\Pi_\lambda G(t,x)-(\mathcal B_x\Pi_\lambda G_*^\iota(t))(x)|\\
 &\quad\lesssim L_p\omega_{jm}\left(\mathcal A_r G(t)(x)
        +r^{-1}\int_{W_m}\mathcal A_r G(s)(x)\,ds\right)
       +\int_{W_m}\mathcal A_r(\Pi_\lambda\mathcal H(s))(x)\,ds .
 \end{aligned}                                                    \tag{6}
$$
The last term may also use $\mathcal A_r\mathcal H$ by the
weighted convolution bound. All coefficients defining the multiplier
are held fixed over its whole input slice.

To prove (6) take $v=v_x$, $A=A_x$ and first use constant
matrices on covectors $Z$,
$$
 D^0(v)Z=(-\varrho_v H_v^{0\beta}Z_\beta,Z_i),\qquad
 D^l(v)Z=(-\varrho_v H_v^{l\beta}Z_\beta,-\delta^l_i Z_0),
 \quad 1\le l\le3 .
$$
In the next formulas $D^\alpha$ denotes these matrices only.
By divergence in graph volume and the coordinate curls,
$\partial_\alpha(D^\alpha(q)G)=\mathcal H$. This sign gives
$\partial_t G_0=\operatorname{div}G_{\rm sp}$ in the flat
homogeneous case. Put $U=\Pi_\lambda G$,
$R^\alpha=\Pi_\lambda((D^\alpha(q)-D^\alpha(v))G)$,
$Z=U+D^0(v)^{-1}R^0$. Then
$$
 D^0(v)\partial_t Z+D^l(v)\partial_l Z
    =\Pi_\lambda\mathcal H+\partial_l\big(D^l(v)(Z-U)-R^l\big).
                                                                    \tag{7}
$$
In particular no time derivative of the coefficient error remains.
These identities hold by testing the conservative equation, also
if the individual derivatives are only locally integrable.
Spatial convolution against Schwartz kernels follows by large
compact cutoffs since the fluxes are bounded in $L^2$ and the
source is integrable there. The projected time density has an
absolutely continuous $L^2$ representative by (7), with the actual
values by weak continuity from local continuity and bounded norms.

For $|\tau|\le r$, the constant group $\mathscr U_v(\tau)$
has symbol $\exp(-\mathrm i\tau D^0(v)^{-1}D^l(v)\xi_l)$.
Insert a smooth enlargement of the output annulus when acting
on the projected fields. The kernels are uniformly Schwartz at
scale $r$ by differentiation in $r\xi$ on the compact support.
This also holds with one $r\partial_x$. They act boundedly in
$[\cdot]_x$, and translations by $O(r)$ are bounded there as
well. The differential of $D^\alpha$ is $O(L_p)$. Therefore
$[R^\alpha(s)]_x\lesssim L_p\omega_{jm}\mathcal A_r G(s)(x)$
by (3) and Cauchy–Schwarz. Integrating (7) from $t$ to
$s=t+\tau\in K$ and converting $Z$ back to $U$ at both ends
bounds
$$
 [U(s)-\mathscr U_v(\tau)U(t)]_x
$$
by the right side of (6) plus
$C L_p\omega_{jm}\mathcal A_r G(s)(x)$.
The derivative on a flux costs $C/r$. The same argument works
for negative $\tau$.

For the chord use $P=(t,y)$, $R=P+h$, $h=(\tau,z)$, $v'=s_j(P)$,
$\widehat e=e^{(j)}(P)$. The dimensionless argument is
$$
 \vartheta=\widehat e^{-1}
   \big(h+U_{v'}(F(P+h)-F(P)-v'(h))\big)/r .
$$
The measures are $dV_{\mathbf g}(R)=\varrho_q(R)\,dh=n\,dt'\,d\mu_g$.
By [L2-04 (4)](L2-04-result.md) the kernels and reference kernels
are supported at $|h|<r/3$, $r/64<\iota\tau<r/8$ inside the
input time faces. This also holds for $A^{-1}h/r$ by smallness.
For each such fixed displacement, integration over the straight
segment, (3) at the intermediate times and boundedness of
translations give
$$
 |F(P+h)-F(P)-v'(h)|_{x,r}\lesssim r\omega_{jm},\qquad
 |\vartheta-A^{-1}h/r|_{x,r}\lesssim L_p\omega_{jm}.
$$
In these local means the variable is $y$. Also
$|\varrho_q(R)-\varrho_v|_{x,r}\lesssim L_p\omega_{jm}$.
The frozen kernel
$L_A(h)=r^{-4}(\det A)^{-1}K^\iota(A^{-1}h/r)$
has zero mass and the frozen reference has mass one, since
$\det A=\varrho_v^{-1}$. Integrating the two kernel differences
using Minkowski and the preceding estimates bounds the actual
numerator of the mass quotient and the difference of its denominator
from one in $|\cdot|_{x,r}$ by $C L_p\omega_{jm}$.
The denominator is pointwise at least $1/2$ by L2. Inserting
the quotient and the factors $e(P)^{-T}, e(R)^T$, whose frozen
product is $I_4$, the matrix kernel of $G_*^\iota$ relative to
$dh$ thus differs from $L_A(h)I_4$ by at most
$C r^{-4}L_p\omega_{jm}$ in the same local mean.

Multiply by $G(t+\tau,y+z)$ and use Cauchy–Schwarz before
integrating $h$. Project in $y$ with $A$ still fixed. The result is
$$
 \left[\Pi_\lambda G_*^\iota(t)-
       \int L_A(\tau,z) U(t+\tau,\cdot+z)\,d\tau\,dz\right]_x
 \lesssim L_p\omega_{jm}r^{-1}\int_{W_m}\mathcal A_rG(s)(x)\,ds .
$$
Replacing $U(t+\tau)$ by its frozen evolution now costs only
the right side of (6), since the extra endpoint term is averaged.
The resulting operator on $U(t)$ has symbol at $\zeta=r\xi$
$$
 \mathfrak m(\zeta)=\int
 \frac{K^\iota(A^{-1}(u,Z'))}{\det A}
 e^{\mathrm i Z'\cdot\zeta}
 \exp\!\big(-\mathrm i u D^0(v)^{-1}D^l(v)\zeta_l\big)\,du\,dZ' .
                                                                    \tag{8}
$$
At $A=I_4,v=0$ the matrix inside the group is real symmetric
before multiplication by $-\mathrm i u$, with eigenvalues
$\pm|\zeta|,0,0$. For $1/4\le|\zeta|\le3$, the spatial factor
of [L2.B](L2.md) is at least $|\zeta|^2\cos(3/4)$ and the
real part of each time factor is at least $\cos(3/16)$, including
the two stationary modes. This uses the normalized nonnegative
bumps in the profiles. Smooth dependence therefore gives a
uniform inverse with all fixed derivatives on that annulus.
Cut it off smoothly there, keeping it unchanged on the support
of $\pi$. This gives $\mathcal B_x$. Its evaluation at $x$ is
bounded by $C[\cdot]_x$ on errors. Inversion gives (6).

The pointwise bound $C\Gamma_x$ for the absolute inverse kernel
makes its variable evaluation bounded on every spatial $L^z$,
$1\le z\le\infty$. For $2\le z\le\infty$,
$$
 \|\mathcal A_r u\|_z\lesssim
 \lambda^{3(1/2-1/z)}\|u\|_2,\qquad
 \|\mathcal A_r u\|_z\lesssim\|u\|_z .                            \tag{9}
$$
Apply convolution to $|u|^2$. This proves (L6.2) by Minkowski
and (5), taking time integrals outside the spatial norm.

There is also a simultaneous error estimate for a common $K,G$.
Divide the difference in (6) in $L^z_x$ by
$\lambda^{3(1/2-1/z)}$, take the supremum on each closed
half-cell intersection, then take $\ell^2$ in cell and scale
over $r\le |K|$ with the same output profile. The cost is at most
$$
 C\big(L_p\sqrt{\mathcal I(K)} E_G(K)+\mathcal F_G(K)\big).
$$
Use (5) on the first term. On the last sum the integrals in $m$
by overlap, then use
$\|(\|\Pi_\lambda\mathcal H\|_{L^1_KL^2_x})_j\|_{\ell^2}
\lesssim\|\mathcal H\|_{L^1_K L^2_x}$
by Minkowski and finite frequency overlap.

## Energy and matching the trace

For locally $C^1$ forms as above, [L1-01 (C1)–(C5)](L1-01-current.md)
apply. Indeed integrate first with a smooth spatial cutoff at radius
$R$. With stress $S=G\otimes G-\frac12\mathbf g H_q(G,G)$ for
real $G$, multiplier $e_0$ and current
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$ the face integral
is $\int S(T,e_0)d\mu_g$ with $T=-n H_qdt$. The shift is retained.
For complex $G$ add both real currents. The spatial boundary error
is $O(R^{-1}|K|E_G(K)^2)$. The divergence costs
$C(B^2|G|^2+|G||\mathcal L G|)$ in absolute value, integrable
in graph volume. Thus the face energy is absolutely continuous
through the actual traces by dominated convergence. Weak continuity
in $L^2_x$ follows by local continuity and the uniform bound.
The positive face matrix relative to $dx$ is uniformly coercive
and continuous in time in $L^\infty_x$ on this smooth graph.
Fixing it at the limiting time gives convergence of norms as well,
hence strong continuity. Integrating the square-root inequality
after adding a positive constant to the energy and sending that
constant to zero gives, from any $s\in K$,
$$
 E_G(K)\lesssim e^{C\mathcal I(K)}
          (\|G(s)\|_2+\mathcal F_G(K)).                         \tag{10}
$$

Now let $P$ denote a subinterval of $K$ of length at least $r$,
and take its averages on $P^\iota$ with the same scale. In this
section $G_*$ denotes either such average. Write $g_a=G(e_a)$.
The scalar trace $m^{ca}e_cg_a$ differs from $f$ by
$m^{ca}G(\mathbf D_{e_c}e_a)$, and
$e_cg_a-e_ag_c=\Omega(e_c,e_a)+G([e_c,e_a])$.
These differences use the full L0 frame bound.
By [L2-04 (4)–(5)](L2-04-result.md) the mass subtraction
is smooth with interior support and the commutator kernel of the
frame derivative costs
$C r^{-4}\mathbf1_{|h|<r/3}(B(t)^2+B(t+\tau)^2+
r^{-1}\int_{P\cap[t-r,t+r]}B^2)$ relative to $dV_{\mathbf g}$.
The divergence of the frame at the input is included there.
Estimate the commutator on $g$ by $E_G(P)$ and integrate in $t$
at fixed $h$. Apply the absolute averaging kernel to the trace
and curl, then reassemble with the coframe at the output. Each
connection term costs at most $C\mathcal I(P)E_G(P)$ after
integration, so
$$
 E_{G_*}(P^\iota)\lesssim E_G(P),\qquad
 \mathcal F_{G_*}(P^\iota)
 \lesssim\mathcal F_G(P)+\mathcal I(P)E_G(P).                    \tag{11}
$$
There is no assumption on $dG$. The kernels give local $C^1$
regularity up to the two faces of each half.

For $0<a_0<1/4$, $b_1>4$ let $\mathsf P$ be the sharp spatial
data projection to $a_0\lambda\le|\xi|\le b_1\lambda$.
By (4) of L2-04 and the frame bounds, the difference of $G_*$
from the flat spacetime convolution with $r^{-4}K^\iota(h/r)$
is $O(\delta_p E_G(P))$ in $L^\infty_tL^2_x$ on the half.
The flat convolution uses the actual $G$ at shifted times.
Its spatial multiplier vanishes quadratically at zero and decays
rapidly, so uniformly in trace time
$$
 \|(1-\mathsf P)G_*\|_2
 \lesssim(a_0^2+b_1^{-2}+\delta_p)E_G(P).                         \tag{12}
$$
This is a bound on all omitted frequencies. It includes the ball
even when it intersects a band edge.

Assume $a_0\lambda |P|\ge1$. Choose a time $s\in P^\iota$
where the spatial curl of the averaged form has $L^2$ norm
at most $4\mathcal F_{G_*}(P^\iota)/|P|$. Let
$w_1=\mathsf P G_{*,0}(s)$ and $\nabla_x w_0$ be the longitudinal
projection of $\mathsf P G_{*,{\rm sp}}(s)$ in the Euclidean
spatial Fourier variables. By
$|\xi|^2|z^\perp|^2=\sum_{i<l}|\xi_i z_l-\xi_l z_i|^2$,
the omitted part in the band costs at most
$4\mathcal F_{G_*}(P^\iota)/(a_0\lambda |P|)$.
The data $(\lambda w_0,\mathrm i w_1)$ cost at most
$C a_0^{-1} E_G(P)$. The first bound after imposing the length
condition is independent of the band. This distinction is needed
in the absorption.

Use [L4-02 (B7)–(B9)](L4-02-error.md) with a smooth radial input
plateau on the band and its two signs. All subintervals use the
same $t_*$ on $I$ with $d_I\Lambda_k(t_*)^2\le2M\mathcal J$.
On the metric for $v_{\rm c}=d\mathsf S_k F$ use the future
$u$ from L3, $u(t_*)=x\cdot\omega$, $L'=H_{v_{\rm c}}du$,
$L=bL'=T_{v_{\rm c}}+N_{v_{\rm c}}$. The corrected function is
$\widetilde u=u+(F-\mathsf S_k F)(\ell+v_{\rm c})(L')$.
The two integrals for $\lambda\psi$ use unitary Fourier normalization,
with phases
$\epsilon|\xi|\widetilde u(t,x,\epsilon\xi/|\xi|)$,
$\epsilon=\pm1$, and $d\xi=\rho^2d\rho\,d\omega$.
The packet aperture is $\min(1,(\lambda d_I)^{-1/2})$ and radius
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim M^{-1}$.

L4 gives comparison inputs of total $L^2_\xi$ size
$C_{\rm band} E_G(P)$, matching $(w_0,w_1)$ after projection
at $s$. The full off-band gradient and time row at $s$, plus
the $L^1_I L^2_x$ wave error, cost at most
$C_{\rm band}(E+D+D^2+(\lambda/M)\mathcal J)E_G(P)$.
The sharp cutoff is on the data only. L4 bounds the full gradient
in $L^\infty_I L^2_x$, and compact frequency support gives
local $C^2$ for $\psi$ including the faces. Therefore
$R=G_*-d\psi$ is admissible with
$\mathcal L R=\mathcal L G_*-(\square_{\mathbf g}\psi,0)$.
By (10)–(12) in both directions from $s$,
$$
 \begin{aligned}
 \mathcal E_{P^\iota}(R)&\le C\mathcal F_G(P)+\beta_* E_G(P),\\
 \beta_*&=C(a_0^2+b_1^{-2}+\delta_p+\mathcal I(I))+
 C_{\rm band}(E+D+D^2+(\lambda/M)\mathcal J).
 \end{aligned}                                                    \tag{13}
$$
Here $C$ is independent of the band and $C_{\rm band}$ also
allows the plateau. Only a bounded exponential from (10) is
used. The spatial curls of $R$ are kept.

## Observation and absorption

Fix $p_t=2,p_x=\infty$ or a pair in (1). For a set $S$
and a field $V$ put
$$
 \mathcal O_S(V)^2=
  2\int_0^\infty u\,\sigma\{t\in S:\|V(t)\|_{p_x}>u\}^{2/p_t}\,du .
$$
For $p_t=2$ this is the squared time norm. Otherwise it is
equivalent to the squared dyadic expression of L5-04 (7),
by splitting into dyadic ranges. For a finite cover of $S$
its square is bounded by the sum of squares on the pieces
by subadditivity. For the sum of two fields take levels $u/2$
on each. Atom masses on closed shared faces are allowed.
Let $W_\sigma$ denote the coefficient on the right of (1)
before the energy. For $\sigma$ restricted to a piece its value
can only decrease, by monotonicity in both masses. Define
$\mathfrak S$ as the supremum of
$\mathcal O_K(\Pi_\lambda G)/(W_\sigma\mathcal E_K(G))$
over all such $K,G,\sigma$ with positive denominator on this
fixed graph and $I,\lambda,\Pi_\lambda$. It is finite by
Bernstein and $m_T/m_r\le1+|I|/r$. In fact on any piece of
length $<r/a_0$ the same argument costs $C_{a_0}$ since the
ratio for its restricted measure is at most $1+1/a_0$.
Zero observation mass gives zero throughout.

On longer pieces (6) and (9) give for each half
$$
 \mathcal O_{P^\iota}(\Pi_\lambda G)\le
 C\,\mathcal O_{P^\iota}(\Pi_\lambda G_*)+
 C W_\sigma(L_p\sqrt{\mathcal I(P)} E_G(P)+\mathcal F_G(P)).
                                                                    \tag{14}
$$
Indeed take the grid with $K$ replaced by $P$. On each cell
a uniform spatial error bound contributes its size times
$m_r^{1/p_t}$. Sum squares by the cover inequality and (5).
The source integrals even sum absolutely by bounded overlap.
For $p_t=2$ use $\log(1+m_T/m_r)\ge\log 2$.

Take $G_*=d\psi+R$ in (14). For $\psi$ use (7) of L5-04
at full aperture followed by the spatial multiplier kernel,
and for $R$ use the definition of $\mathfrak S$. This comparison
does not require matching traces across pieces. By (13), with
constants $C$ independent of the band,
$$
 \mathcal O_{P^\iota}(\Pi_\lambda G)
 \le W_\sigma\big(C_{\rm band}\mathcal E_K(G)+
     C\mathfrak S(\mathcal F_G(P)+\beta_* E_G(K))\big).
$$
Enlarge $C_{\rm band}$ to cover the short case too. Cut $K$
into $N$ equal source integrals by continuity, or into equal
lengths if the source vanishes. With both closed halves, the
square sum gives
$$
 \mathfrak S\le C_{\rm band}\sqrt{2N}+
   C\big(\sqrt{2/N}+\sqrt{2N}\,\beta_*\big)\mathfrak S .        \tag{15}
$$
This count is internal to the estimate at a single scale.
First take $N$ so the first coefficient of $\mathfrak S$ is
below $1/6$. Next choose $a_0$ small and $b_1$ large so the
two band tails together cost less than $1/6$. Fix the plateau,
then decrease $\varepsilon,\eta_0$ for all earlier steps and
make the remaining coefficient below $1/6$. This proves (1).
For a one-trace formulation substitute (10) only after this
estimate.

## The localized fields

For $G^{(b)}$ the recovered average $G_*^\iota$ is exactly
$e^{-T}\mathcal T_j^\iota w_{\cdot b}$, with the original
coordinate coframe evaluated at the output. On $K$ with $r\le|K|$,
[L2-04 (5)–(6) and the reassembly](L2-04-result.md) give
$$
 \mathcal E_{K^\iota}(G_*^\iota)
       \lesssim(1+\mathcal I(K))D_j(K) .                         \tag{16}
$$
This uses zero kernel mass, fixed shifts before integration in
time, and the commutator killing constants. The same comparison
applies at these lengths even if $|K|\lambda^{1-(\gamma-1/2)}\le1$,
since its only length requirement is $r\le|K|$.
The full $E_{G^{(b)}}(K)$ in (L6.2) would still lose the
frequency gain. Return to (6).

Write $G_{\rm col}$ for the matrix of all $G^{(b)}$.
By [L1-01 (C6)](L1-01-current.md) and
[L1-02 (B1)–(B2)](L1-02-reconstruction.md),
$$
 |G_{\rm col}|\lesssim|\partial_x q|,\qquad
 |\mathcal L G_{\rm col}|\lesssim B^2|G_{\rm col}| .
$$
These are pointwise with all entries. For $6\le z\le\infty$
set $\theta_z=3(1/2-1/z)\ge1$. Using (9), split only the slope
input on the same slice. Uniformly on $K$,
$$
 \begin{aligned}
 \|\mathcal A_r G_{\rm col}(s)\|_z
 &\lesssim \sum_{l\le j}\|\partial_x q_l(s)\|_z+
       \lambda^{\theta_z}\sum_{l>j}\|\partial_x q_l(s)\|_2\\
 &\lesssim\sum_{l\le j}\mu_l^{\theta_z} b_l(K)
           +\lambda^{\theta_z}\sum_{l>j}b_l(K)
 \lesssim \lambda^{\theta_z}D_j(K).
 \end{aligned}                                                   \tag{17}
$$
At $z=6$ the low factor is exactly $\mu_l/\lambda$, including
the ball. No separation is imposed between the coefficient and
slope frequencies. In particular the high sum covers all returns
to lower spatial output. The same estimate for the source on a
slice has an extra factor $B(s)^2$.

Apply (6) with the last term using $\mathcal H$ directly.
The spatial error for $t\in C_m\cap K^\iota$ is bounded by
$$
 C\lambda^{\theta_z}D_j(K)
       \big(L_p\omega_{jm}+\mathcal I(W_m)\big).
$$
The bracket has bounded $\ell^2_m$ norm by (5) and overlap.
At $p_x=z$ one has $\theta_z=3/p_t$. Thus (14)'s argument
with (16) and (1) bounds the two halves as desired for
$G_{\rm col}$, including the Lorentz norm when $2<p_t\le3$.

For $w=e^TG_{\rm col}$, $\Theta=G_{\rm col}e^{-1}$ and
$\partial q=a_q^{-1}\Theta$, freeze the outside matrices at
$A_x,v_x$ **inside** the projection. The resulting main terms
are bounded by $C|\Pi_\lambda G_{\rm col}(t,x)|$. The other
terms are bounded by $C L_p\omega_{jm}\mathcal A_r G_{\rm col}(t)(x)$
by (3) and Cauchy–Schwarz against the kernel. Here the slope
derivative of $a_q^{-1}$ is $O(L_p)$.
Use (17) and the same cell sum. Recover $\lambda\Pi_\lambda q$
from the three projected spatial derivatives by contracting
against $-\mathrm i\zeta_i/|\zeta|^2$ at $\zeta=r\xi$ with a
smooth annular enlargement. This also controls the temporal
component of the slope.

For completeness there is a slice bound independent of the
length and the optical assumptions,
$$
 \sup_K\|\Pi_\lambda V_j\|_2\lesssim D_j(K).                     \tag{18}
$$
Each entry other than $\lambda q$ is $C(q,e)\partial_x q$
for a bounded smooth coefficient with
$\|\partial_x C\|_3\lesssim1$. Indeed the projection products
of L0-01 give this derivative bound by
$\sum_l\|\partial_x q_l\|_3\lesssim E$, differentiating one factor
at a time. The series of costs from differentiating $U_{s_l}$
carries the additional summable factor $\|q_l\|_\infty$.
The Gram normalization is smooth. On the low input $s_j$,
$$
 \|\partial_x(C\partial_x s_j)\|_2
 \lesssim\|\partial_x^2s_j\|_2+\|\partial_x C\|_3
               \|\partial_x s_j\|_6
 \lesssim\sum_{l\le j}\mu_l b_l(K)
$$
by Bernstein, giving the result after dividing by $\lambda$ on
the output annulus. Use the absolute $L^2$ tail on higher inputs
and the same spatial inversion for the slope.

If $|K|<r$, Bernstein on (18) proves (2) since $m_r=m_T$.
For $p_t>3$ interpolate the spatial $L^2$ bound in (18) and
the established spatial $L^6$ norm with weight $3/p_t$ on the
latter, then integrate its third power. This proves the ordinary
mixed norm in (2) also for these exponents. In (17) the direct
low-frequency comparison would lose
$(\lambda/\mu_l)^{1-\theta_z}$ for $z<6$.

### Lorentz refinement at the remaining exponents

For $p_t>3$, use the stronger recovery for scalar frame entries
in [L6-01 (C2)–(C7)](L6-01-recovery.md). Here is how the low
subtraction gives the estimate with $D_j(K)$, keeping $K$ in all
block suprema. Fix $t$ and put $w^\circ=\mathsf S_{j-4}w(t)$,
zero for $j<4$. By [L0-02 (E1)](L0-02-energy.md),
on $|s-t|\le r$, $s\in K$,
$$
 \|w(s)-w^\circ\|_2+r\|\partial_xw^\circ\|_2\lesssim D_j(K).
$$
Each increment costs the smaller of twice its size and
its derivative bound times $C r$ in the time difference, and
the same minimum by the spatial cutoff for the remaining terms.
On $w-w^\circ$ use the scalar frame flux in (C3) there. Its
matrix divergence costs $C B^2$ by L0. The derivative of
$w^\circ$ with constant frozen coefficient vanishes under $\Pi_\lambda$.
With the coefficient difference, (3) and the time integration of
length $O(r)$ pay for $r\partial_x w^\circ$. The projected
densitized scalar source costs $C B^2 D_j(K)$ by (E1). Both
chord kernels annihilate constants, so the kernel error on the
subtracted part uses spatial differences of $w^\circ$ at distance
$O(r)$. Thus (C5) gives for every $2\le z\le\infty$
$$
 \|\Pi_\lambda w(t)\|_z\lesssim
 \sum_b\|\Pi_\lambda G_{b,*}^\iota(t)\|_z+
 \lambda^{\theta_z}(L_p\eta_m+\eta_m^2)D_j(K)
$$
with the same averaged columns as in (16).

This bound passes to each $C(q,e)w$ in $V_j$ including
$G_{\rm col}=e^{-T}w$. Use (3) on the residual $w-w^\circ$.
For the product with $w^\circ$, the part with
$\mathsf S_{j-4} C$ has output $|\xi|\le\lambda/4$.
For the rest, [L1-02 (B4)](L1-02-reconstruction.md) gives
$$
 \|(1-\mathsf S_{j-4})C\|_2
 \lesssim L_p\sum_l\min(1,(r\mu_l)^2)\|q_l(t)\|_2
 \lesssim L_p r D_j(K)
$$
using two spatial derivatives on low increments and discarding
the constant part, for $j\ge4$. Each such coefficient has slope
derivative $O(L_p)$ and bounded frame derivative. Moreover
$\|w^\circ\|_\infty\lesssim\eta_m/r$ by integrating by parts in
$\mathsf S_{j-4}(\mathsf F(q,e)\partial_x(q-v_x))$ with $v_x$
fixed for evaluation at $x$. Use (3) at the minimizer of $B$.
For the cutoff kernel $k$ both
$\|\Gamma_x^{-1/2}\partial k(x-\cdot)\|_2$
and $\|\Gamma_x^{-1/2}k(x-\cdot)\|_6$ cost $C/r$.
The latter pairs with $\|\partial_x\mathsf F\|_3\lesssim1$
as above. This proves the claim for that product by output
Bernstein. Invert the spatial derivative for the slope as before.

Now use (16) and (1) on each half. The error sequence
$L_p\eta_m+\eta_m^2$ is in $\ell^2_m$ with bounded norm.
The square-cover argument of (14) proves the Lorentz version of
(2) also for $p_t>3$. The short case follows by (18).

## Checks and boundary

* For ordinary time restricted to any measurable subset of $K$
  of length $d$, $m_r\le\min(d,r)$. The two costs in (1)–(2)
  before the input norms are
  $\lambda\sqrt{\log(1+\lambda d)}$ and
  $\lambda^{2/p_t}\min(1,(\lambda d)^{1/p_t})$.
  One sample per closed $r$-cell gives $m_r\le3$, counting
  multiplicities. For $n_*$ samples this costs at most
  $C\lambda^{3/2}\sqrt{\log(1+n_*)}$ and
  $C_{p_t}\lambda^{3/p_t}$. In particular one may take points
  approaching cell suprema separately for each tested norm.
  For the spatial ball $P_0$ use the fixed-scale Bernstein
  bound on $G$, or on $V_0$ with input $D_0(K)$ by (B1)–(B2)
  and the absolute sum including the undifferentiated ball.
  The cost is $C m_T^{1/p_t}$ since $|J|\le1$. No inverse
  derivative is used at zero.
* On a plane, on $K=[0,1]$ take $G=(0,g_\lambda(x))$ with a
  nonzero divergence-free annular profile rescaled as
  $\lambda^{3/2} g(\lambda x)$, supported where $\pi$ is nonzero
  in scaled frequency. Such a profile is obtained by projecting
  off the radial direction in frequency on a small patch. The
  temporal curls and divergence vanish. Omitting the spatial
  curls would predict $O(\lambda\sqrt{\log(1+\lambda)})$
  for a norm of order $\lambda^{3/2}$. The spatial curls cost
  order $\lambda$.
  Multiplying by a smooth cutoff equal to one on $[0,r/4]$
  and zero past $r/2$ reduces the source integral to $O(1)$
  while retaining a transverse trace of fixed size at the face,
  also after the flat averaging in the earlier half. Thus a
  prescribed face need not give the averaged curl gain. These
  examples use $M=1$ and large $\lambda$. The logarithm even on
  exact gradients is tested in [L6-02](L6-02-transfer.md).
* The comparison in (13) uses $\square_{\mathbf g}$ on a scalar
  and exterior exactness. No Jacobi potential or time derivative
  of a rough density has been treated as an $L^1L^2$ source.
  Real fields follow by restriction, and reversing the traversal
  leaves the estimates unchanged.

For example (2) with $\Pi_\lambda=P_j$, in ordinary time, gives
$$
 \lambda\|q_j\|_{L^2_KL^\infty_x}^2
    \lesssim\lambda\log(1+\lambda |K|)\,D_j(K)^2 .               \tag{19}
$$
A missing step is to count admissible intervals for each $j$
and bound the resulting **positive** sum on the same evolution.
In particular (5) sums recovery errors on a common interval.
It does not count changes of phase or control the main terms in
(19). No strict improvement of $\mathcal I(J)$, construction,
Jacobi stability or lower-regularity Cauchy theorem follows here.

## Local inputs

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L6](L6.md) | Setting and A–C | 8A59FCCD6F83 |
| [Local proof](L6-01-recovery.md) | (B6), (C2)–(C7) | A82A1237A6F9 |
| [Transfer](L6-02-transfer.md) | (C2)–(C12), sharpness tests | 875EDD822692 |
| [Conventions](../notes/notation.md) | Chart, frame, norms | F19C3033D2F3 |
| [Frame](L0-01-geometry.md) | (G1)–(G10) | C4F7A45D3F07 |
| [Increments](L0-02-energy.md) | (E1), (E10)–(E11) | 69B891CCC577 |
| [Current](L1-01-current.md) | (C1)–(C10) | 5E965E162F25 |
| [Reconstruction](L1-02-reconstruction.md) | (B1)–(B4) | 3A8E1E07937E |
| [Chord card](L2.md) | A–B | 585378C78709 |
| [Average](L2-04-result.md) | (2)–(7), reassembly on each half | D13B131FD99B |
| [Comparison](L4-02-error.md) | (B4)–(B9) | 340891FE77CE |
| [Dispersion](L5-04-result.md) | (1), (6)–(9) | 4EC3D07D5F48 |
| [Shared arithmetic](../../tools/scales.py) | Reference values at $s=8/3$, $\sigma=1/2$ only | 3C2D7010F297 |
