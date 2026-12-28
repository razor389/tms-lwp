# L21-01 · A determinant identity for fixed-time comparison

25 December 2026 · [Card](L21.md) · [Conventions](../notes/notation.md)

**Result submitted for review.** All three estimates (L21.1)–(L21.2)
hold. A frequency divergence along a straight interpolation of the
phase gives the smooth comparison directly. Its coefficients depend
affinely on the rough chord average. This avoids a Taylor remainder
and also proves the positive initial bound on each cube. Below I check
the Taylor powers separately. A discontinuous annular profile can
fail the comparison on smooth exact graphs.

## Hypotheses and phase estimates

Use [the graph chart](../tex/frame.tex) $y=C_p X=(t,x)$ with unchanged
physical slices, $|p|\le A_1$, $Q_p\ge q_1>0$ and $\ell=C_p^{-T}p$.
On a smooth exact minimal graph take $q=dF\in C(J,H^\infty)$ on a
closed interval $0<|J|\le1$. Assume
$$
 2/3\le\gamma\le3/4,\qquad \delta=\gamma-1/2,\qquad
 E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon.
$$
For dyadic $1\le M=2^k\le\lambda=2^j$, $\lambda\ge2$, and closed
$I\subseteq J$ of length $d>0$, put
$$
 \begin{aligned}
 A&=\mathsf S_k F,\quad v=d_{t,x}A,\quad h=F-A,\qquad
 \Lambda=\sum_{l\ge0}\min(M,2^l)\|P_l q(t)\|_\infty,\\
 \mathcal J&=\int_I\Lambda^2/M\,dt,\qquad D=\sqrt{Md\mathcal J},
 \qquad P_M=1+Md,\qquad m_*=\lambda/P_M .
 \end{aligned}
$$
Assume $E,D$ sufficiently small and $MP_M\le C_0\lambda$. The latter
gives $M/m_*\le C_0$. There is no upper bound on $\lambda/M$ and
no smallness condition on $(\lambda/M)\mathcal J$ in this calculation.
The aperture $\min(1,(\lambda d)^{-1/2})$ gives transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$. The fixed-time
estimates use the entire sphere. Constants may depend on the fixed
plane bounds, $C_0$, cutoffs, annuli and indicated derivative orders.
They are uniform in the stated parameters, higher norms and trace times
including both faces.

By [L20, Sections 1–3](../tex/rays.tex) both $q,v$ give timelike
graphs with $Q\ge Q_p/2$. On
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$ use a common
interior time $t_*$ with $d\Lambda(t_*)^2\le2M\mathcal J$.
The future optical function $u$ starts at $x\cdot\omega$,
$V=L'_v=H_vdu$, $H_v=\mathbf g_v^{-1}$,
$b_v^{-1}=-T_vu$, $L_v=b_vV=T_v+N_v$. The time row is
$\partial_t u=\beta_v\cdot\partial_xu-n_v|\nabla u|_{g_v}$.
Here the time lapse $n_v$, shift $\beta_v$ and null lapse $b_v$
are as in L20, with $n_v=1+O(E)$, $\beta_v=O(E)$,
$b_v=1+O(E+D)$. At fixed time and either sign write
$$
 c=(\ell+v)(V),\qquad
 (\Psi,C)=\epsilon|\xi|(u,c)(t,x,\epsilon\xi/|\xi|),\qquad
 \Phi=\Psi+h C,\qquad \epsilon=\pm1 .
$$
Both $\Psi$ launch from $x\cdot\xi$. Keep $h C$ even at the launch.
Only the coarse optical equation enters the proof. In particular
$d\Phi=d\Psi+C\,dh+h\,dC$.

Use the unitary Fourier transform, positive norms with $dx,dt$ and
$d\xi=\rho^2d\rho\,d\omega$. On the slice set
$$
 \tau=(2\pi)^{-3/2}\|(M+|\zeta|)\widehat h\|_1,\qquad
 z_x=Mh(x)/\tau\quad(\text{zero if }\tau=0).
$$
The cutoff removes all $|\zeta|<M$ from $\widehat h$, including
constant ambiguity. On the remaining region
$|\zeta||\widehat h|\lesssim|\widehat q_{\rm sp}|$. Thus
$$
 M\|h\|_\infty+\|\partial_x h\|_\infty\le\tau
 \lesssim E\left(\int_M^\infty r^{-2\gamma}dr\right)^{1/2}
 \lesssim E M^{-\delta}.                                      \tag{1}
$$
This uses only the spatial slope, also for $M=1$.

Write $[\,\cdot\,]_l$ for suprema through total order $l$ in
$M^{-1}\partial_{x,y},\partial_z,\partial_w,M\partial_\xi$ before
substitution, $|z|,|w|\le2$, omitting unused variables. Write
$[\,\cdot\,]_{l,*}$ with $m_*\partial_\xi$ instead. With matrices
acting on column vectors, let $D_\xi$ denote the ordinary Jacobian
in frequency. On every fixed compact annulus in $\xi/\lambda$,
$$
 [D_\xi\partial_x\Psi-I_3]_{l,*}\lesssim_l D,\qquad
 [\partial_\xi C]_{l,*}\lesssim_l1 .                           \tag{2}
$$
Indeed at label $\eta=\epsilon\xi/\lambda$ the first derivative
applies $\epsilon^2\partial_\eta$ to the degree-one fields at
unit scale. For the first matrix this gives the transpose of
L20's $\mathcal Z$. Each further scaled frequency derivative is
$\epsilon P_M^{-1}\partial_\eta$. Use L20's mixed estimates and
one unscaled derivative of $\mathcal C$, extending the reference
annulus by homogeneity. In particular $l$ ordinary rotations on
the sphere cost at most $C_lP_M^l$ times the right sides. With
only spatial derivatives (2) holds on all $\xi\ne0$ by degree zero.

## The chord and an identity along the interpolation

For $0\le s\le1$ interpolate
$\Phi_s=x\cdot\xi+s(\Phi-x\cdot\xi)$ at this fixed time.
No intermediate phase needs to solve an eikonal equation.
Let $T_s[\sigma]$ and $\mathcal K_s[B]$ denote the single and
paired operators with respective kernels
$$
 (2\pi)^{-3/2}e^{\mathrm i\Phi_s(x,\xi)}\sigma(x,z_x,\xi),
 \qquad
 (2\pi)^{-3}\int e^{\mathrm i(\Phi_s(x,\xi)-\Phi_s(y,\xi))}
       B(x,y,z_x,z_y,\xi)\,d\xi .
$$
Brackets on $\mathcal K_s$ also allow an already substituted
amplitude. For $x_a=y+a(x-y)$ write
$\langle f\rangle=\int_0^1 f(x_a)\,da$. First take $w$ and
a small vector $J_0\in\mathbb R^3$ independent, and define
$$
 \begin{aligned}
 P&=\langle\partial_x\Psi-\xi\rangle+
       \tau w\langle M^{-1}\partial_x C\rangle+J_0 C(x,\xi),\\
 \Xi_s&=\xi+sP,\qquad \mathsf A_s=D_\xi\Xi_s=I_3+sD_\xi P,\qquad
 d_s=\det \mathsf A_s,\qquad Z_s=\operatorname{adj}(\mathsf A_s)P .
 \end{aligned}                                                \tag{3}
$$
Here $\mathsf A_s$ is a matrix, distinct from the height $A$. The actual
values are $w=z_y$, $J_0=J_h=\langle\partial_xh\rangle$.
Adding and subtracting $h(y)C(x,\xi)$ gives
$\Phi_s(x,\xi)-\Phi_s(y,\xi)=(x-y)\cdot\Xi_s$ there.
Fourier inversion gives
$$
 J_h=(2\pi)^{-3/2}\int_0^1\int \mathrm i\zeta\widehat h(\zeta)
   e^{\mathrm i a x\cdot\zeta}e^{\mathrm i(1-a)y\cdot\zeta}
   \,d\zeta\,da .                                             \tag{4}
$$
Its coefficient measure has total variation at most $\tau$.

From (2), for each fixed $l$ on the annulus,
$$
 [D_\xi P]_{l,*}+[P/\lambda]_{l,*}
       \lesssim_l D+\tau+|J_0| .                              \tag{5}
$$
The second term in $P$ needs order $l+1$ on $\partial_\xi C$.
Segment differentiation gives only weights $a,1-a$. For the
undifferentiated $P$ use $P=(D_\xi P)\xi$ and $m_*/\lambda\le1$.
One $J_0$ derivative in (5) costs $O_l(1)$, higher ones vanish.
In particular $\|D_\xi P\|\le1/4$ for all $\xi\ne0$, after choosing
the vector ball and then $E,D$ sufficiently small with $\tau$ below
its radius. Extend $P(0)=0$. Euler gives continuity there and
integration on any segment, split at zero if necessary, gives
the same global Lipschitz constant. Solve $\xi=\xi'-sP(\xi)$
by contraction. The inverse is smooth off zero and $d_s>0$
by continuity from the identity. Thus $|\Xi_s|\simeq|\xi|$
and for an integrable frequency profile $g_0$ the change of
variables in the flat kernel gives
$$
 \mathcal K_s[g_0]-g_0(D_x)
   =\mathcal K_s[g_0(\xi)-d_s g_0(\Xi_s)] .                    \tag{6}
$$
This kernel identity uses the forward determinant.

A second identity keeps the multiplier argument fixed. For the
actual parameters and $r=x-y$,
$$
 \partial_s(e^{\mathrm i r\cdot\Xi_s}d_s)
    =\operatorname{div}_\xi(e^{\mathrm i r\cdot\Xi_s}Z_s).
                                                                    \tag{7}
$$
Indeed $\sum_i\partial_{\xi_i}\operatorname{adj}(\mathsf A_s)_{ij}=0$.
Each column here is the cross product of two frequency gradients
in cyclic order, with zero divergence by commuting derivatives.
Consequently $\operatorname{div}_\xi Z_s
=\operatorname{tr}(\operatorname{adj}(\mathsf A_s)D_\xi P)=\partial_s d_s$.
The exponential contributes $\mathrm i r\cdot \mathsf A_s Z_s
=\mathrm i r\cdot P\,d_s$. Integrate (7) against $g_0(\xi)$
from $0$ to $s$ and integrate by parts to obtain
$$
 \boxed{\displaystyle
 \mathcal K_s[g_0]-g_0(D_x)
  =\mathcal K_s[(1-d_s)g_0]
    -\int_0^s\mathcal K_a[\partial_\xi g_0\cdot Z_a]\,da .}
                                                                    \tag{8}
$$
For smooth compact annular $g_0$ this is immediate. For
$W(\xi)=(1+|\xi|^2/\lambda^2)^{-2}$ first work on truncated
annuli. Each boundary term at radius $R$ is $O(R^3 W(R))$
since $|Z_a|\lesssim|\xi|$, and tends to zero at either end.
Both final integrands are dominated by $C W$ for fixed $\lambda$.
Thus (8) holds for $W$ without differentiating any nonintegrable
expression under a whole-space integral.

The determinants in (8) have one useful extra property.
Each component $(Z_s)_i$ is the determinant of $\mathsf A_s$ with column
$i$ replaced by $P$. The dependence of each column on $J_0$ is a
multiple of the same vector $J_0$. Two such columns give zero in
the determinant. Both $d_s$ and $Z_s$ are therefore affine in
$J_0$. This observation applies even when $\tau=0$.

## Positive start on one cube

Fix a cube $Q$ of side $M^{-1}$. Use $S_{s,Q}=\mathbf1_Q
T_s[\sqrt W]$ on all frequency inputs and first set
$H_Q=\sup_{0\le s\le1}\|S_{s,Q}\|^2$. Before any absorption,
$$
 H_Q\le\sup_s\|S_{s,Q}\|_{\rm HS}^2
   =(2\pi)^{-3}M^{-3}\int W\,d\xi=(\lambda/M)^3/(8\pi)<\infty .
$$
Indeed $\int_0^\infty r^2(1+r^2)^{-2}dr=\pi/4$. On $Q^2$ consider
representations
$$
 B_0=\int f_\alpha(x)g_\alpha(y)m_\alpha(\xi)\,d\mu(\alpha),
 \qquad
 \int\|f_\alpha\|_\infty\|g_\alpha\|_\infty\|m_\alpha\|_\infty
               \,d|\mu|(\alpha)\le H .                         \tag{9}
$$
Such bounds add for sums and multiply for products by using
product measures. A compression of $\mathcal K_s[W B_0]$ to $Q$
has norm at most $H H_Q$, since each term acts as
$f_\alpha S_{s,Q}m_\alpha S_{s,Q}^*g_\alpha$. Fubini on compact
bounded tests follows from the displayed integral and $W\in L^1$.

Each entry of the actual $D_\xi P$ has a representation (9) with
$H\lesssim D+\tau$. To see this, cut off a coarse function on a
slightly larger cube and periodize in units of $M^{-1}$. Four
integrations in a largest mode coordinate bound each coefficient
uniformly in $\xi\ne0$ by $C(1+|n|)^{-4}$ times the bound on its
first four scaled spatial derivatives including order zero.
Sum over $n\in\mathbb Z^3$. Evaluation at $x_a$ splits each
modulation into endpoint factors of modulus one. The segment is
inside $Q$ and integration in $a$ preserves the estimate. Apply
this to $D_\xi\partial_x\Psi-I_3$ and $M^{-1}D_\xi\partial_x C$
in (3), using (2) through order five and the factor $Mh(y)$
of size at most $\tau$ on the latter. For $J_h\otimes\partial_\xi C(x)$,
use (4) and the cube expansion at $x$. Euler then gives the same
bound for $P/|\xi|$ entrywise.

Consequently $1-d_s$ and $Z_s/|\xi|$ have cost $O(D+\tau)$ in
(9) by finite products. The second integrand of (8) after removing
$W$ has the same bound since
$$
 \frac{\partial_\xi W}{W}\cdot Z_a
     =-4\frac{\xi\cdot Z_a}{\lambda^2+|\xi|^2}.
$$
The extra factor multiplying $Z_a/|\xi|$ is a bounded multiplier.
Compress (8) to $Q$. Using $\mathcal K_s[W]$ compressed as
$S_{s,Q}S_{s,Q}^*$ and Plancherel on $W(D_x)$ gives
$$
 H_Q\le1+C(D+\tau)H_Q,\qquad H_Q\le2 .                         \tag{10}
$$
We chose $E,D$ to make the coefficient at most $1/2$ uniformly.
The parameter integral is legitimate even just as a pairing on
bounded tests by the uniform bounds. For any fixed enlarged annulus
$\Omega$ in the scaled frequency, the local column
$S_{s,Q}^{\Omega}=\mathbf1_Q T_s[\mathbf1_{\Omega}(\xi/\lambda)]$
is uniformly bounded by factoring the input multiplier
$\mathbf1_\Omega(\xi/\lambda)W^{-1/2}$.

## Separated cubes and the number of derivatives

Use disjoint half-open cubes $Q_i$, $i\in\mathbb Z^3$, with
centers $x_i=M^{-1}i$. Fix $s$ and two cubes $Q_i,Q_l$.
Write $R_0=|i-l|$ and take independent box variables
$X=(M(x-x_i),M(y-x_l),z,w)$ in a fixed enlargement allowing
$|z|,|w|<2$. The phase difference before substitution is
$$
 \Upsilon_s=(1-s)(x-y)\cdot\xi+s(\Psi(x,\xi)-\Psi(y,\xi))
     +s(\tau/M)\big(z C(x,\xi)-w C(y,\xi)\big).
$$
For large $R_0$ let $e=(i-l)/R_0$, $\mathscr D=M e\cdot\partial_\xi$
and $v_e=\mathscr D\Upsilon_s/R_0$. On the box and fixed
annulus,
$$
 v_e=1+O(D+(1+\tau)/R_0)\ge1/2,\qquad
 |\partial_X^\alpha\mathscr D^b v_e|\lesssim1
       \quad (|\alpha|\le10,\quad 0\le b\le5).                  \tag{11}
$$
Integrate $D_\xi\partial_x\Psi$ along the segment in the coarse
difference after the first frequency derivative. The factor
$M(x-y)/R_0$ is $e+O(1/R_0)$, including its linear dependence
on the endpoint variables in the box. Derivatives on the average
give bounded weights. The two corrections use $\partial_\xi C$
at the endpoints with factor $s\tau/R_0$. This proves (11) by
(2) at order $15$, since $M\le C_0 m_*$. No derivative acts on
a substituted height.

Take a smooth amplitude $B$ supported in the annulus. For the
far pairs integrate four times in frequency by the recurrence
$B'\mapsto-\mathscr D(B'/(\mathrm i R_0v_e))$ starting at $B$.
There are no frequency boundary terms. On near pairs use zero
steps. Apply a smooth cutoff in the box equal to one on the
needed ranges and periodize the resulting amplitude alone.
For $0\le b\le10$ its box derivatives through order $b$ are
bounded by
$$
 C_b [B]_{4+b}\langle i-l\rangle^{-4},\qquad
 \langle p'\rangle=(1+|p'|^2)^{1/2}.
$$
Write the Fourier coefficients as $m_{\alpha\beta}(\xi)$,
$\alpha,\beta\in\mathbb Z^4$ for the two endpoints. Nine box
derivatives give the coefficient supremum bound
$C[B]_{13}\langle i-l\rangle^{-4}\langle(\alpha,\beta)\rangle^{-9}$
by integration along a largest mode coordinate. This is absolutely
summable in dimension eight. Upon substituting $z_x,z_y$, the mode
factors have modulus one and the middle operator is
$S_{s,Q_i}^{\Omega}m_{\alpha\beta}(S_{s,Q_l}^{\Omega})^*$.
The sharp annular restriction is inserted only at this stage.
Thus (10) yields pair norm $C[B]_{13}\langle i-l\rangle^{-4}$.
Five frequency integrations and ten box derivatives would give
$C[B]_{15}\langle i-l\rangle^{-5}$ in the same way.

One can reduce the total order to nine. At each $\xi$, Parseval
on the box with $b=5$ gives
$$
 \left(\sum_{\alpha,\beta}\langle(\alpha,\beta)\rangle^{10}
              |m_{\alpha\beta}(\xi)|^2\right)^{1/2}
 \lesssim [B]_9\langle i-l\rangle^{-4}.
$$
For test functions $g$ on $Q_i$, $f$ on $Q_l$ write $U_\alpha$,
$V_\beta$ for the images of the modulated $g,f$ under the respective
local annular adjoints, conjugating the output modulation before
applying the first adjoint. Each has $L^2_\xi$ norm bounded by $C$
times the corresponding test norm. At fixed $\xi$, Cauchy–Schwarz
in the two modes bounds the absolute sum of products
$|m_{\alpha\beta} U_\alpha V_\beta|$ by the last display times
$$
 C\left(\sum_\alpha\langle\alpha\rangle^{-5}|U_\alpha(\xi)|^2\right)^{1/2}
  \left(\sum_\beta\langle\beta\rangle^{-5}|V_\beta(\xi)|^2\right)^{1/2}.
$$
Here $\langle(\alpha,\beta)\rangle^{-10}
\le \langle\alpha\rangle^{-5}\langle\beta\rangle^{-5}$.
Integrate by Cauchy–Schwarz in $\xi$ and sum the weights in
dimension four. The earlier convergent expansion identifies
the pairing for smooth amplitudes, or one may take finite Fejér
means and pass to the limit on each pair of cubes.

The resulting pair norm $C[B]_9\langle i-l\rangle^{-4}$ sums on
each row and column in dimension three. Young's inequality on the
sequence of disjoint cube $L^2$ norms proves a uniform estimate
between finite unions. Exhaust the output first for compact inputs
by monotone convergence of the squared norm, then extend by density.
For $T_s[\sigma]$ restrict output to finitely many cubes. There it
is Hilbert–Schmidt and its product with its adjoint is the compression
with amplitude $\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$ of
seminorm at most $C[\sigma]_9^2$. Take square roots and exhaust.
We have proved for smooth fixed annular amplitudes
$$
 \sup_s\|\mathcal K_s[B]\|_{L^2_y\to L^2_x}\lesssim[B]_9,\qquad
 \sup_s\|T_s[\sigma]\|_{L^2_\xi\to L^2_x}\lesssim[\sigma]_9 .
                                                                    \tag{12}
$$
All spatial outputs enter, including the ball. The second estimate
also permits any subsequent bounded restriction of the input.
One cannot differentiate that restriction in the argument for
the paired estimate.

## Smooth comparison without an expansion

Take $g_0(\xi)=G(\xi/\lambda)$ in (8), $G$ smooth with fixed compact
annular support. Each of
$$
 (1-d_s)G(\xi/\lambda),\qquad
 (\partial G)(\xi/\lambda)\cdot Z_s/\lambda
$$
has the form $B_0(x,y,w,\xi)+\sum_{i=1}^3 (J_0)_i B_i(x,y,w,\xi)$
by the column observation after (8). By (5), finite products and
$M/\lambda\le1$,
$$
 [B_0]_9\lesssim\|G\|_{C^{10}}(D+\tau),\qquad
 [B_i]_9\lesssim\|G\|_{C^{10}}\quad(1\le i\le3).
$$
Indeed the constant terms have at least one factor from $D_\xi P$
or $P/\lambda$ at $J_0=0$. Substitution $w=z_y$ is allowed in (12).
For $J_0=J_h$ use (4) to place one unitary modulation on either
side of each operator, with coefficient mass at most $\tau$.
Fubini holds on bounded compact tests by finite measures and
compact annular support, then (12) gives the norm estimate. Thus
$$
 \sup_{0\le s\le1}
 \|\mathcal K_s[G(\xi/\lambda)]-G(D_x/\lambda)\|_{2\to2}
     \lesssim\|G\|_{C^{10}}(D+\tau).                           \tag{13}
$$
Taking $s=1$ gives the remaining assertion. One may alternatively
use $15$ amplitude and $16$ profile derivatives throughout. The
argument never expands in $\lambda h$. After (2) it uses just
small $D+\tau$ and $M\le C_0m_*$, without needing any positive
power of decay of $\tau$ in $M$.

## Independent check of the Taylor powers

Use (6) for $s=1$ and $g_0=G(\xi/\lambda)$. Before substitution put
$$
 F_G(J_0)=G(\xi/\lambda)-d_1 G(\Xi_1/\lambda).
$$
All these amplitudes and their derivatives are supported on a fixed
enlarged annulus by (3)–(5). At $J_0=0$ the mean value formula in
$P/\lambda$ and the determinant polynomial give
$[F_G(0)]_{15}\lesssim_G D+\tau$. For every $l\ge1$,
$[D_{J_0}^l F_G(J_0)]_{15}\lesssim_{G,l}1$ by (5) and the chain rule,
using $15+l$ profile derivatives. Expand through degree $r-1$ in
$J_0$ about zero, $r\ge2$. Apply (12) using up to 15 derivatives
and use independent copies of (4) in each positive degree $l$ at
cost $O_{G,l}(\tau^l)$. The polynomial costs $O_{G,r}(D+\tau)$.

For the remainder after substitution define
$$
 E_r=\int_0^1\frac{(1-a)^{r-1}}{(r-1)!}
       D_{J_0}^r F_G(aJ_h)[J_h,\ldots,J_h]\,da
       \quad(w=z_y).
$$
Fix $R=|x-y|>0$, $e=(x-y)/R$, $\mathscr D_*=m_*e\cdot\partial_\xi$.
By (5), the first five $\mathscr D_*$ derivatives of $E_r$, including
order zero, cost $O_{G,r}(\tau^r)$. No derivative acts on $J_h$.
For the actual phase
$$
 v_*=\frac{\mathscr D_*(\Phi(x,\xi)-\Phi(y,\xi))}{m_*R}
       =e\cdot \mathsf A_1 e\ge 1/2
$$
with five bounded scaled derivatives by (5). For $m_*R\ge1$ integrate
by parts five times as in (11), using the identity
$\mathscr L f=-\mathscr D_*(f/(\mathrm i v_*))$ for the resulting
amplitude after extracting $(m_*R)^{-1}$ at each step. For $m_*R<1$
use absolute volume. This gives
$$
 |\mathcal K_1[E_r](x,y)|\lesssim_{G,r}
        \tau^r\lambda^3(1+m_*R)^{-5},\qquad
 \|\mathcal K_1[E_r]\|_{2\to2}\lesssim_{G,r}\tau^r P_M^3 .       \tag{14}
$$
The second inequality follows from Schur in dimension three.
Replacing $m_*$ by $M$ in this calculation would give
$(\lambda/M)^3$ in place of $P_M^3$. This loses uniformity already
with $M=1$ and fixed nonzero launch tail on shrinking intervals
as below.

For the stronger radial estimate let $\mathscr R=\xi\cdot\partial_\xi$.
Since $\Xi_1$ has degree one and $d_1$ has degree zero, applying
$\mathscr R$ to $F_G$ amounts to replacing $G$ by
$\zeta\cdot\partial_\zeta G$ at its own profile argument. This
commutes with the Taylor operation. Also $\mathscr R v_*=0$ and
$[\mathscr R,\mathscr D_*]=-\mathscr D_*$, hence
$\mathscr R\mathscr L^5=\mathscr L^5(\mathscr R-5)$. The resulting
amplitude in either regime retains two Euler derivatives of size
$O_{G,r}(\tau^r(1+m_*R)^{-5})$, requiring at most $r+7$ profile
derivatives here and $r+14$ together with the polynomial.

Set $\xi=\lambda\rho_0\omega$ on the enlarged annulus. The phase
difference equals $\lambda\rho_0 R f_e(\omega)$ for
$f_e=e\cdot\Xi_1(\omega)$. Two radial integrations where
$\lambda R|f_e|\ge1$ and volume otherwise gain a factor
$C(1+\lambda R|f_e|)^{-2}$, since $\rho_0^2$ and its derivatives
are bounded and $\rho_0$ is bounded away from zero. Write
$u_0=e\cdot\omega$, $d\omega=du_0\,d\varphi$. At fixed longitude
$|\partial_{u_0}\omega|\le2$ on $|u_0|\le1/2$, whence
$\partial_{u_0} f_e\ge1/2$ there by $\|D_\xi P\|\le1/4$.
Outside the strip $|f_e|\ge1/4$. Changing variables on the strip
and estimating directly off it, the factor integrates to at most
$C(1+\lambda R)^{-1}$. Consequently
$$
 |\mathcal K_1[E_r](x,y)|\lesssim_{G,r}
 \frac{\tau^r\lambda^3}{(1+m_*R)^5(1+\lambda R)},\qquad
 \|\mathcal K_1[E_r]\|_{2\to2}\lesssim_{G,r}\tau^r P_M^2 .       \tag{15}
$$
Indeed each Schur integral after removal of $\tau^r$ is bounded
by $C\lambda^2\int_0^\infty R(1+m_*R)^{-5}dR\lesssim P_M^2$.
Both kernel bounds include $R=0$ by absolute volume.

Since $P_M\le2M$, $\tau^r P_M^a$ costs at most
$C_r E^r M^{a-r\delta}$, or after extracting $\tau$,
$C_r E^{r-1}M^{a-(r-1)\delta}$. At $\delta=1/6$ the two powers
are as follows.

| $r$ | $a=3$ absolute | $a=3$ after $\tau$ | $a=2$ absolute | $a=2$ after $\tau$ |
|---|---|---|---|---|
| 12 | $1$ | $7/6$ | $0$ | $1/6$ |
| 13 | $5/6$ | $1$ | $-1/6$ | $0$ |
| 18 | $0$ | $1/6$ | $-1$ | $-5/6$ |
| 19 | $-1/6$ | $0$ | $-7/6$ | $-1$ |

At order 18 (14) gives $O(E^{18})$, small for small $E$.
To obtain the slice factor this way take order 19. In (15)
order 13 suffices. In the 15-derivative calculation above
orders $13,18,19$ use respectively $27,32,33$ derivatives of $G$.
These are sufficient counts for this argument. The first false
shortcut is $\tau^{18}P_M^3\lesssim D+\tau$ as a scalar bound
in this class. The next example tests the scalar cost alone.
Equation (13) bypasses it.

## Exact graphs testing the positive majorant

Fix any admissible plane, $\gamma=2/3$, $I=J=[0,1]$, dyadic
$M\to\infty$ and $\lambda=c_1 M^2$ with a fixed dyadic
$c_1\ge\max(1,2/C_0)$. For a nonzero smooth bump $\chi_1$
supported on $|\zeta-4\mathbf e_1|<1/8$, set
$$
 H_M(\zeta)=\chi_1(\zeta)e^{\mathrm i e^{16M}\zeta_1^2},\qquad
 \widehat F(0,\xi)=\sigma M^{-7/2-\gamma}
      \big(H_M(\xi/M)+\overline{H_M(-\xi/M)}\big),\qquad
 \partial_t F(0)=0 .
$$
Take $\sigma>0$ fixed and small. The balls are disjoint and miss
the cutoff. Thus $\|q(0)\|_2\simeq\sigma M^{-1-\gamma}$,
$\|q(0)\|_{H^{1+\gamma}}\simeq\sigma$, and
$\tau(0)\simeq\sigma M^{-\delta}$ by scaling. For the spatial
supremum the quadratic oscillation gives an extra $e^{-8M}$.
Indeed for the rescaled first frequency coordinate the phase
is $\pm e^{16M}\zeta_1^2$ plus an arbitrary linear term.
A strip of width $2e^{-8M}$ about its stationary point costs
$O(e^{-8M})$ directly. Integrate once by parts outside. The
reciprocal derivative and its total variation there are
$O(e^{-8M})$, and the rescaled amplitude has bounded first
derivatives on fixed support. This gives
$\|q(0)\|_\infty\lesssim \sigma M^{-\delta}e^{-8M}$.

For this test we need solutions on the whole unit interval.
Here is a verification using the [L13 solved rows](../tex/frame.tex)
$\partial_t q=A^i(q)\partial_i q$ and the degree expansion of
Section 3.1 there. The matrices $A^i(0)$ are symmetric and the
rational corrections expand into products of degree $m\ge2$
with one derivative, with total coefficient cost at most $C^m$.
This follows directly by expanding the scalar denominators near
the plane, uniformly by the plane bounds. The constant group is
unitary in $L^2$ and on Fourier support $|\xi|\le5Mn$ has
$L^\infty$ operator norm at most $C(1+Mn|t|)^4$. For the latter
insert a cutoff, rescale by $Mn$ and differentiate the matrix
exponential of $\mathrm i Mnt A^i(0)\zeta_i$ through order four.
Each derivative inserts a matrix of size $O(Mn|t|)$ between unitary
factors integrated over ordered times in $[0,1]$, by differentiating
the exponential evolution and using variation of constants.
Four integrations in a largest coordinate bound the rescaled
kernel by $C(1+Mn|t|)^4(1+|x|)^{-4}$, integrable in dimension three.

Set $r_\infty=e^{-5M}$, $r_2=C\sigma M^{-1-\gamma}$. For large
$M$ the linear solution obeys both bounds on $[0,1]$. Define $q_n'$
by degree $n$ in the data, with that linear solution at $n=1$
and zero initial values in the successive Duhamel iterates.
These indices label degree only. For $p'\in\{2,\infty\}$,
$$
 \operatorname{supp}\widehat q_n'\subseteq\{|\xi|\le5Mn\},
 \qquad
 \|q_n'(t)\|_{p'}\le r_{p'} n^{-2}
       (C_* r_\infty e^{Mt})^{n-1}.                           \tag{16}
$$
The supports add. For a product of degrees $n_i\ge1$ summing to
$n$ and of length $m\ge2$, put one factor in $L^{p'}$, all others
in supremum. Bernstein costs at most $C Mn$ on the differentiated
input. After division by $r_{p'}$ the product without this derivative
costs at most
$r_\infty^{m-1}(C_*r_\infty)^{n-m} e^{M(n-m)s}\prod_i n_i^{-2}$.
The propagator cost is absorbed since
$$
 Mn\int_0^t (1+Mn(t-s))^4 e^{M(n-m)s}\,ds
   \le C e^{M(n-1)t}
$$
by replacing $n-m$ by $n-1$ and using $(n-1)/n\ge1/2$.
Splitting the two-factor convolution at $n/2$ and iterating
gives $\sum\prod_i n_i^{-2}\le C^{m-1}n^{-2}$ for fixed $m$.
The ratio to (16) is at most $\sum_{m\ge2}C_2^m C_*^{1-m}$
which is below one for fixed sufficiently large $C_*$.
This proves (16) by induction.

Because $C_*r_\infty e^M\to0$, the series converges in every
spatial Sobolev order on $[0,1]$ by support and (16), giving
$E\lesssim\sigma$. Products converge in the solved equation,
which recovers smooth time derivatives. Integrating the time
row of $q$ from the given height recovers $dF=q$ by the mixed
rows. The graph is exact and $Q\ge Q_p/2$. For each degree
the weights of the blocks through $M$ sum to $O(M)$, and
above $M$ at most $C(1+\log n)$ blocks meet the support.
The uniform $L^1$ kernel bounds therefore give
$$
 \Lambda\lesssim M r_\infty,\qquad D\lesssim M r_\infty,\qquad
 (\lambda/M)\mathcal J\lesssim c_1 M^2 r_\infty^2 .
$$
There is a common good anchor by averaging. At the permitted
trace time zero,
$$
 D+\tau(0)\to0,\qquad \tau(0)^{18}P_M^3\simeq\sigma^{18},
 \qquad \tau(0)^{12}P_M^2\simeq\sigma^{12}.
$$
Thus the positive majorants at their absolute thresholds cannot
give the requested rate, even with the additional wave budget.
No lower bound for the oscillatory remainder follows.

## Sharp input at both edges

Assume the plane family is nonempty and take $p=(0,A_1,0,0)$,
so $Q_p=1+A_1^2$ and $\ell=(0,l,0,0)$ with
$l=A_1/\sqrt{1+A_1^2}\ge0$. Set $M=1$ and take a real Schwartz
$\chi_0$ with $\chi_0(0)=1$ and Fourier support in the ball
of radius $1/8$. At zero take
$$
 F=\alpha\chi_0(x)\big(2\sin(x^1/2)+\tfrac14\sin(4x^1)\big),
 \qquad \partial_t F=0 .
$$
The first term is $A$ and the second $h$ on this slice. Both
have gradient $\alpha\mathbf e_1$ at the origin. For small
$\alpha>0$ the compatible slopes have Fourier radius at most
five and $H^{1+\gamma}$ norm comparable to $\alpha$. The short
series construction of L13, Section 3.1, applies on this plane
by the same symmetry and rational coefficient bounds used in
(16). Explicitly its degree $n$ terms have radius $5n$ and
$H^{1+\gamma}$ norm at most
$\|q(0)\|_{H^{1+\gamma}}2^{1-n}n^{-2}e^{5n|t|}$. This gives a
smooth exact graph on a fixed neighborhood of zero, with
$E\lesssim\alpha$ and $Q\ge Q_p/2$.

For large dyadic $\lambda$ take $J=I$ symmetric about zero of
length $0<d\le\lambda^{-2}$, shrinking by continuity until
$\Lambda(t)/\Lambda(0)\in[3/4,5/4]$. Here $\Lambda(0)\simeq\alpha$
by finite support and reconstruction. Thus $t_*=0$ is a good
anchor with
$$
 D\lesssim d\alpha,\qquad (\lambda/M)\mathcal J\lesssim
 \lambda d\alpha^2,\qquad P_M\le2,\qquad \tau(0)\simeq\alpha .
$$
This also tests the failure of the absolute $\tau^r(\lambda/M)^3$
cost at any fixed $\alpha>0$ for increasing $\lambda$.

At launch both the coarse time slope and time tilt vanish, so
the shift is zero on this slice. For both signs
$$
 C(x,\xi)=g_v^{-1}(l\mathbf e_1+\partial_x A)\cdot\xi,\qquad
 \Phi(x,\xi)=\kappa(x)\cdot\xi,\qquad
 \kappa=x+h g_v^{-1}(l\mathbf e_1+\partial_x A).
$$
The map $\kappa$ fixes zero and
$$
 D\kappa(0)=\operatorname{diag}(1+\beta,1,1),\qquad
 \beta=\frac{\alpha(l+\alpha)}{1+2l\alpha+\alpha^2}>0.
$$
Indeed $h(0)=0$ and $g_v(0)$ has first entry
$1+2l\alpha+\alpha^2$. The test therefore works also at $l=0$.
Uniformly $\|\kappa-\mathrm{id}\|_{C^2}\lesssim\alpha$, giving
a global diffeomorphism by contraction, with inverse satisfying
the same estimate by differentiation. Write $U_\kappa f=f\circ\kappa$,
so $U_\kappa^*f=(f\circ\kappa^{-1})\det D\kappa^{-1}$ and the norms
of both maps and their inverses are at most $1+C\alpha$.
For $G=\mathbf1_{\{b_0\le|\zeta|\le b_1\}}$, $0<b_0<b_1$, put
$\Pi=G(D_x/\lambda)$. The paired operator equals
$U_\kappa\Pi U_\kappa^*$ by Fourier inversion.

For either $b'=b_0$ or $b_1$ define
$\zeta_o=b'(1+\beta/2)\mathbf e_1$ and
$\zeta_i=(D\kappa(0))^{-T}\zeta_o=\zeta_o/(1+\beta)$.
Take $\alpha$ small enough that only the chosen edge lies between
these radii. For a unit $L^2$ bump $a_0\in C_c^\infty$, set
$w_\lambda=\lambda^{3/4}a_0(\sqrt\lambda x)
e^{\mathrm i\lambda\zeta_o\cdot x}$. Then
$$
 \|(\lambda^{-1}D_x-\zeta_o)w_\lambda\|_2
 +\|(\lambda^{-1}D_x-\zeta_i)U_\kappa^*w_\lambda\|_2
       \lesssim \lambda^{-1/2}.                               \tag{17}
$$
Indeed differentiating the localized bump or the inverse Jacobian
costs at most $C\sqrt\lambda$ in $L^2$. On the transformed support
$\partial_x(\zeta_o\cdot\kappa^{-1})$ differs from $\zeta_i$ by
$O(\lambda^{-1/2})$ by the second derivative bound. The distances
to the edge are comparable to $\beta$, so Plancherel gives tail
bounds $O(\lambda^{-1/2}/\beta)$ on the wrong sides.

At the inner edge this proves
$\|(1-\Pi)w_\lambda\|_2+\|\Pi U_\kappa^*\Pi w_\lambda\|_2=o(1)$.
Thus even on the compressed band
$\|\Pi U_\kappa\Pi U_\kappa^*\Pi-\Pi\|\ge1-o(1)$.
For sharply restricted inputs the projected two-sign trace adjoint on
$(\Pi w_\lambda,0)$ for rows $(\lambda\psi,\mathrm i\partial_t\psi)$
has norm $\sqrt2\|\Pi U_\kappa^*\Pi w_\lambda\|_2=o(1)$,
where $\psi=\lambda^{-1}\sum_\epsilon T_{1,\epsilon}[G(\xi/\lambda)]
f_\epsilon$. Here $T_{1,\epsilon}$ names the sign at interpolation
parameter one. The trace is bounded for each fixed smooth graph
and frequency. For its differentiated row insert a smooth enlarged
cutoff and use (12) on the coarse amplitudes in
$\partial_t\Phi=\partial_t\Psi+h\,\partial_t C+(\partial_t h)C$,
keeping $h,\partial_t h$ outside, then restrict the input.
A uniformly bounded right inverse would bound the adjoint norm
below on near-unit data by taking adjoints of the inverse identity.
At the outer edge $\|\Pi w_\lambda\|_2=o(1)$ while
$\|\Pi U_\kappa^* w_\lambda\|_2\ge1-C\alpha-o(1)$, giving a
nonvanishing paired difference by its quadratic form.
One can take $\alpha=\lambda^{-1/8}$ throughout, since
$\beta\gtrsim\alpha^2$ makes the tail bounds vanish. Then
$D+\tau\to0$. A smooth plateau around a sharply projected data
band is consistent with (13). Sharp incoming profiles fail this test.

## Initialization, limits and interval accounting

For a fixed sign at one time let $S=T_1[\vartheta(\xi/\lambda)]$
with $\vartheta$ smooth annular, one on the closed data band
of $\Pi$. Then $(\Pi S)(\Pi S)^*$ on $\operatorname{ran}\Pi$
differs from the identity by $O_\vartheta(D+\tau)$ by (13)
with $G=|\vartheta|^2$. Thus it is invertible there by the
geometric series for sufficiently small $E,D$, and
$S^*\Pi(\Pi SS^*\Pi)^{-1}$ is a bounded projected right inverse
for the value alone. Its squared operator norm equals
$\|(\Pi SS^*\Pi)^{-1}\|\le1+C_\vartheta(D+\tau)$ by multiplying
by its adjoint. The off-band value costs $O_\vartheta(D+\tau)$
in $L^2_x$ per unit datum by (13) and
$(1-\Pi)|\vartheta|^2(D_x/\lambda)\Pi=0$. This includes the ball.

On the affine graph $q=0$, $h=0$ and
$\Phi=x\cdot\xi-\epsilon(t-t_*)|\xi|$, so (13) has zero error.
For $\psi=\lambda^{-1}\sum_\epsilon
T_{1,\epsilon}[\vartheta(\xi/\lambda)] f_\epsilon$ the affine
two-row inverse at time $t_0$ for band data
$(g_0,g_1)=(\lambda\psi,\mathrm i\partial_t\psi)(t_0)$ is
$$
 f_\epsilon=\tfrac12 e^{\mathrm i\epsilon(t_0-t_*)|\xi|}
      \big(\widehat g_0+\epsilon\lambda|\xi|^{-1}\widehat g_1\big)
$$
on the band, extended by zero. As a parallel check take
$F=f(z')$, $A=f_c(z')$, $z'=x\cdot\omega_0-t$ and
$V_0=m^{-1}dz'$. Then
$\mathbf g_v(V_0,\cdot)=(1+f_c'\ell(V_0))dz'$, giving
$u=z'+t_*$ and $c=\ell(V_0)/(1+f_c'\ell(V_0))$
in the direction $\omega_0$. Thus the corrected phase depends
only on $z'$ up to a constant. Since $H_q(dz',dz')=0$,
the principal and exact wave defects vanish in this direction.
This local model has infinite transverse volume.

One construction on $I$ uses one anchor and **no projected
restarts**. Restricting it keeps its original $D,P_M,m_*$.
For a count if constructing separate families at fixed $M,\lambda$
on $J$, let $d_{\max}=(C_0\lambda/M-1)/M>0$ and
$\mathcal J_J=\int_J\Lambda^2/M\,dt$. Stop a piece at length
$d_{\max}$ or $D=\eta$ for a fixed small threshold, optionally
also at $(\lambda/M)\mathcal J=\eta'$. The number is at most
$$
 1+\frac{|J|}{d_{\max}}+\frac{\sqrt{M|J|\mathcal J_J}}{\eta}
       +\frac{\lambda\mathcal J_J}{M\eta'}
$$
with the last term omitted without the optional budget. Indeed
$\sum_I D_I\le\sqrt{M|J|\mathcal J_J}$ by Cauchy–Schwarz, and
length and mass are additive. This counts any configuration of
bursts. There is no charge per restriction of an unchanged family.
The count gives no uniform bound on products of projected inverses.
The product of the individual value inverse norm estimates gives
only $\exp(C_\vartheta\sum_I(D_I+\tau_I))$, with $\tau_I$ sampled
at each cut. Transitions also require the trace operators.
The sharp test above also
precludes ignoring loss at the data edges.

The first subsequent estimate left unproved here for general
graphs is the two-row and spatial comparison. For the last
smooth two-sign $\psi$ set
$\mathcal A_t f=(\lambda\psi,\mathrm i\partial_t\psi)$,
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi)$ and take
$\vartheta$ real. The next test is
$$
 \sup_{t\in I}\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
   \stackrel{?}{\lesssim}_\vartheta E+D,\qquad
 \mathcal M(\zeta)=2\vartheta(\zeta)^2
   \begin{pmatrix}1&0\\0&|\zeta|^2\\ \mathrm i\zeta&0\end{pmatrix}.
$$
It requires controlling derivatives of the true phase in the rows.
No spacetime wave error, dispersion, transfer or mass closure is
claimed in this note.

## Local versions

Only L13 and L20 and elementary estimates were used as inputs.
The older calculations below supplied proposed tests and powers,
recomputed here. A fresh independent review remains to be recorded.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L21](L21.md) | Scope and (L21.1)–(L21.2) | 27D82ECD0C68 |
| [Notation](../notes/notation.md) | Graph chart, frames and spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | eq:frame-chart, eq:frame-solved, sec:frame-series | B24472725A08 |
| [L20](../tex/rays.tex) | eq:ray-coarse, eq:ray-integrals, eq:ray-mixed, eq:ray-root, eq:ray-lapse, eq:ray-sign, eq:ray-c | 652A7846F055 |
| [L20 cutoff](L20-02-cutoff.md) | (3) | 91EE1AA85452 |
| [Early fixed-time argument](L4-01-fixed.md) | (F4)–(F15) | 31792F0B0479 |
| [Early tests](L4-03-audit.md) | (R3)–(R9) | 4F01751EE2A4 |
| [Early result](L4-04-result.md) | (2)–(8), (11) | 490EEDC2A1A4 |
