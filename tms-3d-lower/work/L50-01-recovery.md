# L50-01 · Recovery at one spatial scale

27 December 2026 · [Card](L50.md) · [Article 08](../review/2026-12-26-publication-08-final/main.tex)

The local inequality in L50 holds on the smooth exact graph under
(2.10) alone. The localized column bound follows by the same conservative
calculation with a low frame value subtracted. It uses the whole
connection. The observed slope estimate is conditional here on the
separate one-form transfer on the optical interval.

I derived the local calculation from §§2–6, then compared it with
[the transfer module](../tex/transfer.tex) and [L24-04](L24-04-result.md).
The argument below uses a low value from the reconstruction in §4.
The comparison at the end also checks subtraction of the low function
used in the module. This is a derivation with internal tests, pending
independent review of the integrated section.

## Data and costs

Use the chart (2.2), $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF$,
$q\in C(J,H^\infty)$, $0<|J|\le1$, $E=\sup_J\|q\|_{H^r}$ small,
$5/3\le r=1+\gamma\le7/4$. Thus $Q(p+C_p^T q)\ge3Q_p/4$.
Set $L_p=|p|+E$, $\delta=r-3/2$. Write $\ell=\lambda^{-1}$ for
the length below, reserving $C_p^{-T}p$ for the plane covector
in (2.3). All norms use positive components and $dt,dx$. The graph
measure is $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$, $\varrho_q=a_0/a_q$.
Use $D_x=-\mathrm i\partial_x$, $\lambda=\mu_j=2^j\ge2$ and a
smooth **output** $\Pi=\pi(D_x/\lambda)$ on $1/2\le|\xi|/\lambda\le2$.
Inputs may have every frequency.

Take closed $K\subseteq J$, $|K|\ge\ell$. Use both closed halves
$K^\iota$, with $\iota=+1$ earlier, $\iota=-1$ later. Use length
$\ell$ grid cells $C_b$ meeting $K$. Take
$$
 W_b=(C_b+[-4\ell,4\ell])\cap K,\qquad
 t_b\in\operatorname*{arg\,min}_{W_b}\Lambda_j,\qquad
 \omega_{jb}=\ell\Lambda_j(t_b).
$$
Continuity follows from smoothness and uniform block decay.
Here and below $b$ used on a cell is unrelated to a frame index.
Use $\Lambda_j=\sum_l\min(\lambda,\mu_l)d_l$,
$d_l=\|q_l\|_\infty$, $B^2=\sum_l\mu_l d_l^2$ and
$\mathcal I(q,K)=\int_K B^2\,dt$. Write
$$
 \begin{aligned}
 b_l(K)&=\mu_l\sup_K\|q_l\|_2+
              \sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2,\\
 D_j(K)&=\mathfrak D_j(K)=\sum_l\min(1,\mu_l/\lambda)b_l(K).
 \end{aligned}
$$
This is §6, eq:propagation-norms. In particular $\partial_t q_l$
is the projection of $A^i(q)\partial_iq$ on the **exact** graph.
There is no substitution of a minimal graph equation at $s_l=\mathsf S_l q$.

For scale $a$ let $\Gamma_{x,a}(y)=a^{-3}(1+|x-y|/a)^{-12}$,
$[f]_{x,a}=\int\Gamma_{x,a}|f|\,dy$,
$\mathcal A_a f(x)=[|f|^2]_{x,a}^{1/2}$. Omit $a$ on the
bracket at $a=\ell$. Translations by $O(a)$ and Schwartz convolution
at scale $a$ are bounded on both weighted norms by the weight
quotient bound $(1+|z|/a)^{12}$. For $2\le z\le\infty$,
$\theta_z=3(1/2-1/z)$, Young on the square gives
$$
 \|\mathcal A_\ell f\|_z\lesssim
       \min(\lambda^{\theta_z}\|f\|_2,\|f\|_z).                 \tag{1}
$$

## Transport of the local mean

For fixed $x$, freeze $v=s_j(t_b,x)$ and $A=e^{(j)}(t_b,x)$.
For $s\in W_b$ we have
$$
 \begin{aligned}
 \mathcal A_\ell(q(s)-v)(x)+\mathcal A_\ell(s_j(s)-v)(x)
    &\lesssim \omega_{jb},\\
 \mathcal A_\ell(e(s)-A)(x)+\mathcal A_\ell(e^{(j)}(s)-A)(x)
    &\lesssim L_p\omega_{jb}.
 \end{aligned}                                                  \tag{2}
$$
To see this simultaneously for the slope cutoff $l\le j$, take
$a=1/\mu_l$, $v_l=s_l(t_b,x)$. The tail and the gradient of the
low sum at $t_b$ give
$\mathcal A_a(q(t_b)-v_l)(x)\lesssim a\Lambda_l(t_b)$.
For $z=q-v_l$ set
$$
 R=\varrho_q-\varrho_{v_l}-d\varrho_{v_l}[z],\qquad
 \mathfrak h^\alpha=\delta^\alpha_0 R-z_0\partial_{q_\alpha}R.
$$
As in §3, eq:area-density, $\partial_\alpha\mathfrak h^\alpha=0$
by $dq=0$ and $\partial_\alpha(\partial_{q_\alpha}\varrho_q)=0$.
Since $d^2\varrho_0=Q_p^{-1}m^{-1}$,
$\mathfrak h^0=|z|^2/(2Q_p)+O(E|z|^2)$ and
$|\mathfrak h^{\rm sp}|\lesssim |z|^2$. No extra volume factor
enters. Integrate against $\Gamma_{x,a}$ and use
$|\partial_y\Gamma_{x,a}|\le12a^{-1}\Gamma_{x,a}$ a.e.
Exhaustion is justified by bounded $z$ and integrability of the
weight. Gronwall in either order on $|W_b|\le9\ell\le9a$ gives
$$
 \mathcal A_a(q(s)-v_l)(x)\lesssim a\Lambda_l(t_b).                \tag{3}
$$
Convolution preserving constants gives the first line of (2).

Here is a way to derive the frame part using the existing §5
increments. For the kernel $k_a$ of $\mathsf S_l$,
$$
 \|\Gamma_{x,a}^{-1/2}\partial_x k_a(x-\cdot)\|_2+
 \|\Gamma_{x,a}^{-1/2} k_a(x-\cdot)\|_6\lesssim a^{-1}.
$$
For the time row integrate $k_a A^i(q)\partial_i(q-v_l)$
by parts in space. Use these two estimates, (3) and
$\|\partial_x A^i(q)\|_3\lesssim E$ from §2. This and the
spatial convolution give
$\|\partial_{t,x}s_l(s)\|_\infty\lesssim\Lambda_l(t_b)$ for every
$l\le j$. The supremum follows because the freezing point in
(3) was arbitrary. In §2, eq:transport, for each coordinate
derivative the two terms on the right are bounded by
$C d_l(s)\Lambda_j(t_b)$. Iteration with bounded ordered products
and $\sum_l d_l(s)\lesssim E$ gives
$\|\mathbf D^{s_j} e^{(j)}(s)\|_\infty\lesssim E\Lambda_j(t_b)$,
using the linear normalization formula there. Adding back
$U_{s_j}\otimes\partial s_j$ gives
$\|\partial_{t,x}e^{(j)}(s)\|_\infty\lesssim L_p\Lambda_j(t_b)$.
Integrate in time and then in space in the weighted norm.

For $l>j$, write $e^{(l)}-e^{(l-1)}=M_l q_l$ by §5,
eq:coefficient-increments. The defining segment differential
there converges to the differential at $(q,Y)$ in direction
$(h,-(U_q\otimes h)Y)$, where $Y=\lim_lY_l$. Call it $M_\infty h$.
It has norm $O(L_p)$. Smooth dependence and the ordered product
tail give $\|M_l-M_\infty\|_\infty\lesssim\sum_{i\ge l}d_i
\lesssim E\mu_l^{-\delta}$. Thus
$$
 e-e^{(j)}=M_\infty(q-s_j)+\sum_{l>j}(M_l-M_\infty)q_l .
$$
For each $l>j$, $P_l(q-v)=q_l$ at scales at most $\ell$,
so $\mathcal A_\ell q_l(x)\lesssim\omega_{jb}$. The remainder
sums geometrically, proving (2). All columns and the time
component of each column enter. Bounding the main tail by the
sum of its separate local means would lose summability.

## Chord and density

Use §6, eq:chord, eq:graph-average and eq:average-majorants,
with $K$ as the slab. Put $P=(t,y)$, $h=(\tau,z)$,
$t\in C_b\cap K^\iota$. On the union of the supports of the
moving and frozen kernels,
$|h|<\ell/3$, $\ell/64<\iota\tau<\ell/8$.
The second time lies strictly inside $K$, also at either choice
at the midpoint. Along the straight segment,
$$
 F(P+h)-F(P)-s_j(P)(h)=
  \int_0^1(q(P+\sigma h)-s_j(P))(h)\,d\sigma .
$$
At fixed $h$ this has local square mean in $y$ at most
$C\ell\omega_{jb}$ by (2), bounded translation and convexity
of $W_b$. With the chord variable $\theta_j$, (2) gives
$$
 \mathcal A_\ell(\theta_j-A^{-1}h/\ell)(x)+
 \mathcal A_\ell(\varrho_q(P+h)-\varrho_v)(x)
 \lesssim L_p\omega_{jb}.
$$
In fact $|U_{s_j}|+|d\varrho|\lesssim L_p$ here. Define
$$
 L_A(h)=\ell^{-4}\varrho_v K^\iota(A^{-1}h/\ell).
$$
Since $\det A=\varrho_v^{-1}$, the frozen profiles $K^\iota$ and
$K_*^\iota$ integrate with this prefactor to zero and one.
Integrate the two unnormalized kernel differences in $h$ by
Minkowski. Their local square means after integration are
$O(L_p\omega_{jb})$. The denominator in §6 is at least $1/2$,
so $\mathcal A_\ell \alpha(x)\lesssim L_p\omega_{jb}$ for the
quotient. Hence the scalar kernel in $dh$ differs from $L_A$
by at most $C\ell^{-4}L_p\omega_{jb}$ in local square mean at
each allowed $h$. The same holds with the factor
$e(P)^{-T}e(P+h)^T$ inserted and $L_A I_4$ as reference,
by (2) and uniform boundedness. The quotient cannot just be
dropped in the moving kernel.

## Conservative evolution and inversion

Let $G$ be a locally $C^1$ complex one-form through both faces,
$\mathcal E_K(G)=\sup_K\|G\|_2+\|\mathfrak L G\|_{L^1_K L^2_x}<\infty$,
$\mathfrak L G=(f,\Omega)=(\mathbf D^\alpha G_\alpha,dG)$.
Define $G_*^\iota=e^{-T}\mathcal T_j^\iota(e^T G)$ on $K^\iota$.
In the original graph coordinates,
$$
 \begin{aligned}
 D^0(q)G&=(-\varrho_q H_q^{0\beta}G_\beta,G_i),\\
 D^l(q)G&=(-\varrho_q H_q^{l\beta}G_\beta,-\delta_i^l G_0),\\
 \partial_\alpha(D^\alpha(q)G)&=\mathcal H=(-\varrho_q f,\Omega_{0i}).
 \end{aligned}                                                   \tag{4}
$$
Only mixed curls enter (4). Spatial curls enter the launch estimate.
At each fixed evaluation point $x$, write $D^\alpha=D^\alpha(v)$,
$U=\Pi G$, $R^\alpha=\Pi((D^\alpha(q)-D^\alpha)G)$ and
$Y=(D^0)^{-1}R^0$. The coefficient derivative in the slope
costs $O(L_p)$, so
$$
 [R^\alpha(s)]_x+[Y(s)]_x\lesssim
 L_p\omega_{jb}\mathcal A_\ell G(s)(x).
$$
The differentiated commutator includes
$\partial_t\Pi((D^0(q)-D^0)G)$ with no spatial gain.
Instead, set $\mathcal L_*=-(D^0)^{-1}D^l\partial_l$,
$\mathcal U(\tau)=\exp(\tau\mathcal L_*)$. Then
$$
 \begin{aligned}
 (\partial_t-\mathcal L_*)(U+Y)
   &=(D^0)^{-1}\{\Pi\mathcal H+
                       \partial_l(D^lY-R^l)\},\\
 U(t+\tau)-\mathcal U(\tau)U(t)
   &=\mathcal U(\tau)Y(t)-Y(t+\tau)\\
   &\quad+\int_t^{t+\tau}\mathcal U(t+\tau-s)(D^0)^{-1}
        \{\Pi\mathcal H+\partial_l(D^lY-R^l)\}(s)\,ds .
 \end{aligned}                                                   \tag{5}
$$
The integral is oriented. Both time faces survive. By §3,
eq:energy, $G\in C(K,L^2)$, hence $U,Y$ are continuous in
$L^2$. Testing (4) against Schwartz functions by exhaustion
and using compact spatial frequency support gives absolute
continuity of $U+Y$ in $L^2$. This proves (5) without a bound
on $\partial_t R^0$. For $|\tau|\le\ell$, the group with a
smooth enlarged annulus, with or without $\ell\partial_l$,
has a uniform Schwartz kernel at scale $\ell$ by integration
by parts in $\eta=\ell\xi$. The multiplier is
$\exp(-\mathrm i(\tau/\ell)(D^0)^{-1}D^l\eta_l)$ there.

By the kernel comparison, Cauchy–Schwarz in $y$ first and
projection with $A$ held fixed,
$$
 \left[\Pi G_*^\iota(t)-
  \int L_A(h)U(t+\tau,\cdot+z)\,dh\right]_x
 \lesssim L_p\omega_{jb}\ell^{-1}
           \int_{W_b}\mathcal A_\ell G(s)(x)\,ds .
$$
Insert (5). The starting term costs $[Y(t)]_x$, the terminal
one costs $C\ell^{-1}\int_{W_b}[Y(s)]_x\,ds$, and the spatial
derivative costs $C\ell^{-1}\int_{W_b}([Y(s)]_x+[R^l(s)]_x)\,ds$.
The source costs $C\int_{W_b}\mathcal A_\ell(\Pi\mathcal H(s))(x)\,ds$.
The same proof allows $W_b$ in the integrals to be intersected
with $[t-\ell,t+\ell]$.

The remaining frozen operator on $U(t)$ has symbol
$$
 \mathcal M(\eta)=\int L_A(h)
    e^{\mathrm i z\cdot\eta/\ell}
    e^{-\mathrm i(\tau/\ell)(D^0)^{-1}D^l\eta_l}\,dh .
$$
For (4), $-(D^0)^{-1}D^l\eta_l$ has eigenvalues
$\rho_\pm=\beta_v\cdot\eta\pm n_v|\eta|_{g_v}$
and $\rho_0=0$ of multiplicity two. Here
$\beta_v^i=n_v^2H_v^{0i}$, $n_v=(-H_v^{00})^{-1/2}$ and
$|\eta|_{g_v}^2=g_v^{ij}\eta_i\eta_j$. Indeed the wave vectors
$(\rho_\pm,\eta)$ solve $H_v((\rho,\eta),(\rho,\eta))=0$ and
the two stationary vectors are $(0,V)$ with $H_v^{ij}\eta_i V_j=0$.
On each eigenspace, writing $\kappa=A^T(\rho,\eta)$, the
eigenvalue of $\mathcal M$ is
$$
 p_*(\kappa_{\rm sp})Z_*(\iota\kappa_0),                         \tag{6}
$$
with the nonunitary profile integrals of §6, eq:flat-symbol.
This follows by $h=\ell A\theta$ and evenness of $g_*$.
On $1/4\le|\eta|\le3$, small $E$ gives
$1/8\le|\kappa_{\rm sp}|\le4$, $|\kappa_0|\le4$.
The lower bounds are $|\kappa_{\rm sp}|^2\cos(1)$ and
$\operatorname{Re} Z_*\ge\cos(1/4)$ for both signs.
The spectral projections are uniformly smooth by polynomial
interpolation at the three separated roots. Equivalently use
the flat lower bounds in §6, eq:flat-symbol, on this enlarged
annulus and perturb the matrix integral. The latter also works
for the scalar frame system below.

Take $\mathcal B_x$ to be the spatial multiplier by the inverse
of $\mathcal M(\ell\xi)$ with smooth annular cutoff one on
$\operatorname{supp}\pi$. This is left evaluation at $x$, with
all coefficients frozen through every convolution. Its kernel
obeys $C_N\ell^{-3}(1+|\cdot|/\ell)^{-N}$ for every fixed $N$,
so evaluation at $x$ costs $C[\cdot]_x$ and the resulting
variable operator is bounded on all $L^z_x$, $1\le z\le\infty$.
Consequently
$$
 \begin{aligned}
 |\Pi G(t,x)-(\mathcal B_x\Pi G_*^\iota(t))(x)|
 &\lesssim L_p\omega_{jb}
  \left(\mathcal A_\ell G(t)(x)+
       \ell^{-1}\int_{W_b}\mathcal A_\ell G(s)(x)\,ds\right)\\
 &\quad+\int_{W_b}\mathcal A_\ell(\Pi\mathcal H(s))(x)\,ds .
 \end{aligned}                                                   \tag{7}
$$
In particular the differentiated error in (5) has just one
output frequency factor and one compensating time length.

## Frequency sums and the full connection

Since $\ell\le |W_b|\le9\ell$ and the enlarged cells have bounded
overlap, even on independent grids at different frequencies on
the same $K$,
$$
 \begin{aligned}
 \sum_{j:\,\ell\le|K|}\sum_b\omega_{jb}^2
 &\lesssim\int_K\sum_j
   \bigg(\sum_l 2^{-|j-l|/2}\sqrt{\mu_l}\,d_l\bigg)^2\,dt
 \lesssim\mathcal I(q,K),\\
 \left(\sum_{j:\,\ell\le|K|}\sum_b
       \left(\int_{W_b}\|\Pi\mathcal H(s)\|_2\,ds\right)^2\right)^{1/2}
 &\lesssim\int_K\left(\sum_j\|\pi(D_x/\mu_j)\mathcal H(s)\|_2^2
                   \right)^{1/2}ds
 \lesssim \|\mathfrak L G\|_{L^1_K L^2_x}.
 \end{aligned}                                                   \tag{8}
$$
Use convolution on $\ell^2$ for the first sum. The second uses
bounded overlap in $b$, Minkowski and Plancherel for **outputs**
with common $G,K,\pi$. By (1), (8) controls the square sum of the
$\lambda^{-\theta_z}$ times cell suprema in $L^z_x$ of (7), even
when taking either half. One scale suffices for §11.

For completeness write $g_a=G(e_a)$,
$V=\mathcal T g$, $\widetilde G=e^{-T}V$. The scalar equations are
$$
 m^{ca}e_c g_a=f+m^{ca}G(\mathbf D_{e_c}e_a),\qquad
 e_cg_a-e_ag_c=\Omega(e_c,e_a)+G([e_c,e_a]).
$$
Moving $e_c$ past $\mathcal T$ adds the kernel
$(e_c^P+e_c^{P'})\mathcal K+
(\operatorname{div}_{\mathbf g} e_c)(P')\mathcal K$
in graph volume by §6, eq:average-commutator. This includes
the derivative of the normalization quotient. Its bound there
is $C\ell^{-4}$ times
$$
 B(t)^2+B(t+\tau)^2+
       \ell^{-1}\mathcal I(q,[t,t+\iota\ell/8]_*) .
$$
At fixed displacement its time integral on the half costs
$C\ell^{-4}\mathcal I(q,K)$, by translation and Fubini. The
$h$ support volume is $O(\ell^4)$. The average of the input
equations has the same argument with kernel $C\ell^{-4}$.
Restoring the covector subtracts
$m^{ca}\widetilde G(\mathbf D_{e_c}e_a)$ and
$\widetilde G([e_c,e_a])$ by §6, eq:average-coframe. Therefore
$$
 \sup_{K^\iota}\|G_*^\iota\|_2\lesssim\sup_K\|G\|_2,\qquad
 \|\mathfrak L G_*^\iota\|_{L^1_{K^\iota} L^2_x}
 \lesssim\|\mathfrak L G\|_{L^1_K L^2_x}
               +\mathcal I(q,K)\sup_K\|G\|_2 .                  \tag{9}
$$
The support margins give local $C^1$ up to both faces.
The multiplier deformation controls the symmetric stress
contraction in §3, eq:divergence. It misses the bracket needed
above. For example a spatial rotation field on the flat chart
has zero deformation and nonzero antisymmetric derivative.
Use the full §2, eq:frame-control, including the time derivative,
with $\sum_l d_l\Lambda_l\lesssim B^2$ by the same convolution
as in (8).

## Subtraction before taking the divergence

Fix one column $w_{\cdot a'}$ and suppress $a'$. Write
$D_j=D_j(K)$. The scalar frame trace and curl are the array
$\mathcal S$ of §4, eq:scalar-system. In each derivative
$e_c w_{aa'}$ the two remaining terms after cancellation of
the trace or curl of $\mathbf D\Theta$ are
$$
 \Theta(\mathbf D_{e_c}e_a,e_{a'})
       +\Theta(e_a,\mathbf D_{e_c}e_{a'}).
$$
Use the densitized increments of §4, eq:increments, followed
by eq:increment-output for $\Pi$. For any $l$ use the value
when $l\ge j$ and one inverted spatial derivative when $l<j$.
Thus
$$
 \|\Pi w(s)\|_2\lesssim D_j,\qquad
 \|\Pi(\varrho_q\mathcal S)(s)\|_2\lesssim B(s)^2D_j .            \tag{10}
$$
These increments have no frequency support assumption. For the
time differences of $w$, use the full bracket in eq:increments.
The time row of the reconstructed $\Theta^{[l]}$ is algebraic,
$a_{s_l}A^i(s_l)\partial_i s_l$, while $\mathbf D^{s_l}e^{(l)}$
uses the actual $\partial_t s_l$ also inside the source.
The $L^2$ bracket for a single block uses $\partial_t q_l$.
The double time derivative in the connection is handled on
the cutoff by §4, eq:acceleration-bounds and eq:connection-bracket.

At $(t,x)$ use the fixed value $w^0=w^{[j]}(t,x)$ from §4,
eq:algebraic-row. Define $g(s,y)=w(s,y)-w^0$, with $x$ a
parameter. For $s\in W_b$ the function
$R_{s,t}(x)=\mathcal A_\ell(g(s,\cdot))(x)$ satisfies
$$
 \|R_{s,t}\|_{L^z_x}\lesssim \lambda^{\theta_z}D_j,\qquad
 \|w^{[j]}(t)\|_\infty\lesssim \lambda\omega_{jb}.                 \tag{11}
$$
For the $L^2$ bound, integrate the squared $L^2_x$ norm of
$w(s,x+y)-w^{[j]}(t,x)$ in $y$ with weight $\Gamma_{0,\ell}(y)$.
The tail above $j$ costs $C\sum_{l>j}b_l(K)$. The translation
of $w$ costs $C(1+|y|/\ell)D_j$ by §4, eq:displacements,
subdividing the segment into $O(1+|y|/\ell)$ pieces since
$|s-t|\le9\ell$. This gives the claimed bound by integrability
of the squared weight factor. For $L^\infty$, the same tail
in the local square mean costs $C\lambda^{3/2}D_j$ by (1).
For the low values at either time use
$$
 \|w^{[j]}\|_\infty\lesssim\|\partial_xs_j\|_\infty
 \lesssim\sum_{l\le j}\mu_l^{3/2} b_l(K)
 \le \lambda^{3/2}D_j .
$$
Interpolate. For the second estimate of (11) use
$\partial_x s_j(t,x)=\partial_x\mathsf S_j(q(t)-v)(x)$ with
$v$ held fixed under the derivative, then (2) and the kernel
moment used in (3).

For frame components $Z$ define
$$
 C^\alpha(q,e)Z=
 \varrho_q(-m^{ca}e_c^\alpha Z_a,\ e_0^\alpha Z_i-e_i^\alpha Z_0).
$$
Then with $\mathcal S'$ equal to the negative scalar trace and
the $0i$ frame curls,
$$
 \partial_\alpha(C^\alpha g)=
      \varrho_q\mathcal S'+(\partial_\alpha C^\alpha)g,\qquad
 |\partial_\alpha C^\alpha|\lesssim B^2.                        \tag{12}
$$
The last bound uses
$\partial_\alpha(\varrho_q e_c^\alpha)=
\varrho_q\operatorname{div}_{\mathbf g}e_c$. Both derivatives of
$w^0$ in $(s,y)$ vanish. This is a change from the coordinate
one-form equation (4) to the scalar equations in a frame on the
same graph. The coefficient variation from $C^\alpha(v,A)$
costs $C L_p\omega_{jb}$ by (2).

Apply (5)–(7) to (12) with the scalar chord kernel. The argument
applies to $g$ despite the constant at spatial infinity. In the
projected density, subtract $C^\alpha(0,I_4)w^0$ before projecting
the term $C^\alpha(q,e)w^0$. The rest is continuous in $L^2$
by §5, eq:coefficient-regularity and smooth convergence of the
frame increments. Indeed their $L^2$ norms are summably bounded
uniformly on the fixed smooth graph. The differentiated coefficients
in (12) are in $L^2$ on each smooth graph by the same frame
recursion and $\sum_l\|\partial_{t,x}q_l\|_2<\infty$ uniformly on
that graph. Alternatively test the projected equation directly
in tempered distributions with fixed $w^0$. Only the weighted
means and (10)–(11) enter the bounds.

At the plane the frozen matrices in (12) are exactly those of (4).
For the precise modes let $\kappa=A^T(\rho,\eta)$. The symbol
equations are $\kappa_0 Z_0-\kappa_i Z_i=0$ and
$\kappa_0 Z_i-\kappa_i Z_0=0$. The wave roots are unchanged
since $A m^{-1} A^T=H_v$. The other two modes satisfy
$\kappa_0=0$, $Z_0=0$, $\kappa_{\rm sp}\cdot Z_{\rm sp}=0$,
thus $\rho=-A^i_0\eta_i/A^0_0$. This double root can move in
coordinates. The roots stay separated by a fixed multiple of
$|\eta|$ between distinct groups, and (6) still applies.

Since $\Pi g(t)=\Pi w(t)$ and $\mathcal T g=\mathcal T w$
exactly, (7) has these observations for (12). Its projected
source has local square mean bounded by
$$
 \mathcal A_\ell(\Pi(\varrho_q\mathcal S'))(x)
          +C B(s)^2R_{s,t}(x)
$$
by boundedness of the spatial convolution in the local square
mean, still at fixed parameter $x$. Use (1), (10) and (11) to obtain
$$
 \|\Pi w(t)\|_z\lesssim \|\Pi\mathcal T w(t)\|_z+
       \lambda^{\theta_z}(L_p\omega_{jb}+\mathcal I(q,W_b))D_j .
                                                                    \tag{13}
$$
Estimating the terms separately before subtracting the low
value would require control of an extra
$\Pi((\partial_\alpha C^\alpha)w^0)$ by $B^2D_j$. The bare
full connection estimate alone gives $B^2\|w^0\|_2$ for a
low function, which lacks the factor $\mu_l/\lambda$.

## Conversion of the averaged and original fields

Restore all columns. For $G_{a',*}^\iota=e^{-T}\mathcal T w_{\cdot a'}$,
§6, eq:average-current with the entire half and its extension
contained in $K$, gives
$$
 \sum_{a'}\mathcal E_{K^\iota}(G_{a',*}^\iota)
      \lesssim (1+\mathcal I(q,K))D_j.                              \tag{14}
$$
In particular the supremum norm in $L^2_x$ costs $C D_j$
without the mass. In $\Pi(e^T G_{a',*}^\iota)(x)$ freeze $e$ at
$A$. The error is pointwise at most
$C L_p\omega_{jb}\mathcal A_\ell G_{a',*}^\iota(x)$ by (2).
Thus the first term on the right of (13) can be replaced by
the sum of the projected averaged covector norms at the same cost.

For the original fields use any of
$C(q,e)w=e^{-T}w,\ e^{-T}we^{-1},\,
a_q^{-1}e^{-T}we^{-1}$, corresponding to the columns, $\Theta$
and all of $\partial_{t,x}q$, by §5, eq:reconstruction-maps.
With $C_*=C(v,A)$, the worst outside-coefficient error splits
exactly at $x$ into
$$
 \Pi(Cw)(t,x)-C_*\Pi w(t,x)
 =\Pi\big((C-C_*)(w-w^0)\big)(t,x)
          +(\Pi C)(t,x)\, w^{[j]}(t,x).                             \tag{15}
$$
The first term costs $C L_p\omega_{jb} R_{t,t}(x)$, by (2).
For the second, §5, eq:coefficient-increments gives
$$
 \begin{aligned}
 \|\Pi C(t)\|_2
 &\lesssim L_p\sum_l \min(1,(\mu_l/\lambda)^2)\|q_l(t)\|_2\\
 &\lesssim L_p\lambda^{-1}
 \left(\sum_{l\le j}(\mu_l/\lambda)b_l(K)
                   +\sum_{l>j}(\lambda/\mu_l)b_l(K)\right)
 \lesssim L_p\lambda^{-1}D_j .
 \end{aligned}                                                     \tag{16}
$$
This uses two spatial derivatives below the output and allows
all returns above it. The affine coefficient vanishes after
projection. Bernstein on $\Pi C$ and the second estimate of
(11) give the desired cost $C L_p\omega_{jb}\lambda^{\theta_z}D_j$.
To recover $\lambda\Pi q$ from $\Pi\partial_i q$, apply the row
$-\mathrm i\eta_i/|\eta|^2$ with $\eta=\xi/\lambda$ and a smooth
annular enlargement. Its kernel costs $O(1)$ in $L^1$ even for
$z=\infty$. Hence for $V_j=((G^{(a')})_{a'},w,\Theta,\partial q,\lambda q)$,
$$
 \|\Pi V_j(t)\|_z\lesssim
  \sum_{a'}\|\Pi G_{a',*}^\iota(t)\|_z+
  \lambda^{\theta_z}(L_p\omega_{jb}+\mathcal I(q,W_b))D_j .          \tag{17}
$$

On intervals of **any** length, $\|\Pi V_j(t)\|_2\lesssim D_j$.
Indeed in (15), replace $C_*$ by $C(0,I_4)$, use the $L^2$
bound on $R_{t,t}$ proved directly by displacements on one
slice, and use $\|w^{[j]}\|_\infty\lesssim \lambda E$ in (16).
Apply (10) and the spatial inversion. This proof uses no cell
when $|K|<\ell$.

## Ordinary time and the remaining input

For $2\le p_t<\infty$, $1/p_t+1/p_x=1/2$ we have
$\theta_{p_x}=3/p_t$. Let $S'\subseteq K$ be measurable,
$d'=|S'|$. The basic cell factor is
$$
 \lambda^{3/p_t}\min(d',\ell)^{1/p_t}\lesssim W_{p_t}(d'),
 \qquad
 W_{p_t}(d')=
 \begin{cases}
 \lambda\sqrt{\log(1+\lambda d')},&p_t=2,\\
 \lambda^{2/p_t}\min(1,(\lambda d')^{1/p_t}),&p_t>2 .
 \end{cases}
$$
Sum the $p_t$ powers over the cells on the two halves using
$\ell^2\subseteq\ell^{p_t}$ and (8). The mass integrals even
sum in $\ell^1$ by bounded overlap at fixed $j$. Consequently
the error cost in (7) in $L^{p_t}_{S'}L^{p_x}_x$ is at most
$$
 C W_{p_t}(d')
 \left(L_p\sqrt{\mathcal I(q,K)}\sup_K\|G\|_2+
        \|\mathfrak L G\|_{L^1_K L^2_x}\right).
$$
For (17) the corresponding cost is
$C W_{p_t}(d')(L_p\sqrt{\mathcal I(q,K)}+\mathcal I(q,K))D_j$.
If $|K|<\ell$ use Bernstein on $\Pi$ and the slice bounds.
If $d'=0$ all ordinary time observations vanish. For the unit
ball $P_0$ use $C(d')^{1/p_t}$ times $\sup_K\|G\|_2$ or
$D_0(K)=\sum_l b_l(K)$ by the solved row and absolute summation,
including the value of $q$. The annular inversion does not
extend through frequency zero.

The first input outside this calculation is the separate estimate
$$
 \|\Pi G\|_{L^{p_t}_{S'} L^{p_x}_x}
   \lesssim W_{p_t}(d')\mathcal E_K(G)                            \tag{18}
$$
for unrestricted one-forms on every restriction, under (8.1)
and small $E,D,\mathcal V,\mathcal I(q,I)$ for one common family.
Given (18), apply it on $K^\iota$ to (14) with $S'\cap K^\iota$,
using monotonicity of $W_{p_t}$. Then (17) yields
$$
 \|\Pi V_j\|_{L^{p_t}_{S'} L^{p_x}_x}
       \lesssim W_{p_t}(d') D_j(K),\qquad
 \lambda\|P_j q\|_{L^2_K L^\infty_x}^2
       \lesssim \lambda\log(1+\lambda |K|)D_j(K)^2 .               \tag{19}
$$
In the last step use $\lambda q$ as the observed entry with
$\Pi=P_j$ and divide the squared estimate by $\lambda$.
For $a=1/p_t\in\{1/3,7/28,8/28,9/28,11/28,12/28,13/28\}$
the cost is $\lambda^{2a}\min(1,(\lambda d')^a)$, with
$p_x=(1/2-a)^{-1}$. These include the choices in
[higher.tex](../tex/higher.tex), eq:hi-observe and
[jacobi.tex](../tex/jacobi.tex), eq:jac-shift. Take the minimum
threshold over this finite set and $p_t=2$.

The constants for (1)–(17) depend only on the admissible plane
bounds, profiles and indicated exponents. They are uniform in
higher smooth norms, the grid, signs and frequencies, hence in
smooth **exact** approximants satisfying the same hypotheses.
They require no optical budget. In (18)–(19) include the optical
scale constant and fixed band choices. For §12 the next count
is $N_j\lesssim 1+\lambda^{1/3}R_j$ with
$\|R\|_{\ell^{3/2}}\lesssim |K|^{1/3}\mathcal I(q,K)^{2/3}$.
The common-interval square sum (8) alone does not give this count.

## Comparison and checks

* [L24, §2](../tex/transfer.tex), eq:trf-telescope uses summation
  by parts on the difference of two products. Its coefficient of
  $\Delta s_l-\Delta s_{l-1}$ has total variation
  $O(\sum_l(d_l^{(1)}+d_l^{(2)}))$. For $l<j$,
  $\mathsf S_l\mathsf S_j=\mathsf S_l$. For $l>j$ use bounded
  local convolution. This also proves (2). The alternative above
  uses the existing §2 and §5 formulas and gives the time bound
  on every truncated derivative explicitly.
* In eq:trf-w the module takes the **function**
  $w^0(y)=\mathsf S_{j-4} w(t,y)$ for $j\ge4$, zero otherwise.
  Freezing only its time adds $-C^l\partial_l w^0$ to (12).
  The low cutoff and the increments in §4 give
  $\|w(s)-w^0\|_2+\ell\|\partial_x w^0\|_2\lesssim D_j$
  for $|s-t|\le\ell$. The projection kills the frozen derivative
  term by support. Moving coefficients then cost
  $C L_p\omega_{jb}\ell\mathcal A_\ell(\partial_x w^0)$ after
  integrating. Both kernels have mean zero, so their difference
  acts on $w^0(y+z)-w^0(y)$ at this same cost. The frozen
  convolution vanishes after projection. For $j\ge4$ the
  low-low product has support at most $\lambda/4$ and the high
  coefficient obeys (16) with $1-\mathsf S_{j-4}$ in place
  of $\Pi$ up to a fixed factor. Use Bernstein on the final
  projection of the product. The low function bound
  $\|w^0\|_\infty\lesssim\lambda\omega_{jb}$ follows by integrating
  $\mathsf S_{j-4}(\mathsf F\partial_x(q-v))$ by parts with the
  same weighted kernel costs as in (3) and
  $\|\partial_x\mathsf F\|_3\lesssim1$ by §2 and §5.
  For $j<4$ every input weight is at least $1/8$. This checks
  the module's version through eq:trf-gain and eq:trf-low.
  Using $w^{[j]}(t,x)$ removes these support cases and both
  derivative and average errors at the cost of the local estimate (11).
* On the normalized plane $q=0$, even with physical tilt,
  $e=I_4$, $\varrho=1$. The two characteristic vectors are
  $(\pm|\eta|,\eta)$, with both independent transverse vectors
  stationary. Equation (6) gives the flat test in §6 exactly.
  If $G=(0,\lambda^{3/2}g(\lambda x))$ is constant in time with
  $g$ divergence free and Schwartz in a patch observed by $\pi$,
  then $\mathcal H=0$ and (7) is exact. Its observation on
  $[0,1]$ costs order $\lambda^{3/2}$ at two. Omitting spatial
  curls in (18) would only allow $O(\lambda\sqrt{\log(1+\lambda)})$.
  This tests the distinction between recovery and transfer.
* On one low index $l\ll j$ the crude Bernstein cost
  $\mu_l^{3/p_t} b_l$ compared to
  $\lambda^{3/p_t}(\mu_l/\lambda)b_l$ loses
  $(\lambda/\mu_l)^{1-3/p_t}$ for $p_t>3$. The subtraction and
  (16) retain the missing low power. On $l\gg j$ absolute
  summation in (10) and the factor $\lambda/\mu_l$ in (16)
  account for opposite high inputs returning to low output.
  These tests do not assert any counterexample to (19).
