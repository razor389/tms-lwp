# D15b · A spatial block from the disk formula

22 December 2026 · [Scalar estimate](D15-chord.md) · [Disk formula](D09-disk.md) · [Original proof](D03-scalar.md)

## 1. The frozen test and the jump

Use D15a (1), (3) and the notation of D15a §2. We prove
D15a (4) on both halves when $r\le c_*|I|$. Choose a
nonnegative even spatial bump $\eta$ of mass one on a
sufficiently small ball. Put
$$
 \psi=-\Delta\eta,\qquad
 P_r^\psi z(P)=\int\psi(Y)z(t,x+rY)\,dY .
$$
Choose the support so that $|Y\cdot\zeta|\le1/2$ there
for all $\zeta$ on a slightly enlarged output annulus.
Then the symbol
$m_\psi(\zeta)=|\zeta|^2\int\eta(Y)\cos(Y\cdot\zeta)\,dY$
is strictly positive on that annulus. Hence
$$
 Q_\lambda=R_\lambda P_r^\psi,\qquad
 R_{\rm out}=Q_{\rm out}/m_\psi \tag{1}
$$
with a smooth annular quotient, extended by zero.

Freeze $M=e^{(j)}(P)$ and
$\Lambda=M m^{-1}M^T=H_v$. In the variables
$(\sigma,Y)=h/r$ use
$$
 a_*=\Lambda^{00},\qquad b_*^i=\Lambda^{0i}/a_*,
 \qquad C_*=\big(b_*b_*^T-(\Lambda^{ij}/a_*)_{ij}\big)^{1/2}.
$$
Here $a_*<0$ and the positive spatial square root is smooth
near $I_2$. For $\eta_*=\psi$ or $\eta$, let
$$
\begin{aligned}
 V_M^{\eta_*}(\sigma,Y)
 &=\frac{\sigma}{2\pi a_*}
 \int_{|\omega|<1}
 \frac{\eta_*(Y-\sigma b_*+\sigma C_*\omega)}
      {\sqrt{1-|\omega|^2}}\,d\omega,\\
 W_M^{\eta_*}&=\iota\mathbf1_{\iota\sigma>0}\chi_0 V_M^{\eta_*},\\
 \Psi_M^{\eta_*}&=-\iota\mathbf1_{\iota\sigma>0}a_*
 \big(2\chi_0'(\partial_\sigma+b_*\cdot\nabla_Y)V_M^{\eta_*}
                                      +\chi_0'' V_M^{\eta_*}\big).
\end{aligned} \tag{2}
$$
The smooth cutoff $\chi_0$ equals one on $[-1,1]$ and
vanishes outside $(-2,2)$. D09a §2 applies to both profiles.
Indeed the normalized disk average comes from the two
hemispheres of the spherical mean in three variables. The
mean identity there needs no spatial cancellation. It gives
$\Lambda^{\alpha\beta}\partial_{\alpha\beta}V_M^{\eta_*}=0$
with zero value and derivative $\eta_*/a_*$ at $\sigma=0$.

Consequently $W$ is continuous with zero spatial derivative
trace at $\sigma=0$. The active-side time derivative is
$\iota\eta_*/a_*$ there. The right trace minus the left
is $\eta_*/a_*$ for either sign, so
$$
 \Lambda^{\alpha\beta}\partial_{\alpha\beta} W_M^{\eta_*}
 =\delta_0(\sigma)\eta_*-\Psi_M^{\eta_*}. \tag{3}
$$
The smooth $\Psi$ has support in $1\le\iota\sigma\le2$
with bounded spatial support. Choose $C_0$ large enough
for all tests below and $c_*$ small enough as in D15a.

## 2. The scalar identity at a face

Set $W_r(h)=r^{-1}W_M^\psi(h/r)$,
$\Psi_r(h)=r^{-3}\Psi_M^\psi(h/r)$. Throughout this
calculation $M$ is fixed at $P$. For $t\in I^\iota$,
Green's identity on the side $\iota\tau>0$ gives
$$
\begin{aligned}
 \frac{P_r^\psi(\varrho H^{00}z)(P)}{a_*}
 &=\int \Psi_r z\,dV_{\mathbf g}+\int W_r f\,dV_{\mathbf g}\\
 &\quad-\int (H^{\alpha\beta}(R)-\Lambda^{\alpha\beta})
      (\partial_{\alpha\beta}^{\rm reg}W_r)z\,dV_{\mathbf g}.
\end{aligned} \tag{4}
$$
Indeed the integral of $W_r\square_{\mathbf g}z-
z\square_{\mathbf g}W_r$ on the open side has boundary
flux with coordinate conormal $-\iota\,dt'$. At $\tau=0$
only the derivative $\partial_{t'} W_r=\iota r^{-2}\psi(y/r)/a_*$
contributes. Its coefficient in that flux is
$\iota\varrho(R)z(R)H^{00}(R)$, giving the entire left
side. At the far end the test vanishes. The interior uses
the ordinary one-sided Hessian and
$\square_{\mathbf g}=H^{\alpha\beta}\partial_{\alpha\beta}$
on scalars. This proves (4) even when $t$ is an outer
face. No extension or global derivative norm of $z$ enters.

We now show
$$
\begin{aligned}
 \varrho(P)P_r^\psi z(P)
 &=\int r^{-3}\Psi_M^\psi(M\vartheta)z(R)\,dV_{\mathbf g}(R)
                                      +\mathcal R(P),\\
 \|\mathcal R(t)\|_2&\lesssim E r^{1/3}Z_I+\mathcal F_r(I_t).
\end{aligned} \tag{5}
$$
Here $I_t$ is the window of D15a (14). By D08a §5 and
D08b (5), throughout the box
$$
 |H(R)-\Lambda|+|\varrho(R)-\varrho(P)|
            +|M\vartheta-h/r|\lesssim E r^{1/3}.
$$
The same bound holds for
$|\varrho(R)H^{00}(R)/a_*-\varrho(P)|$ at the jump.
Use the $L^1$ norm of the rescaled spatial bump there.
For the regular Hessian use $C r^{-3}$ on the box.
The argument of $\Psi_M^\psi$ may be changed from $h/r$
to $M\vartheta$ with the stated error by a bounded first
derivative. Both supports lie in the box by D15a (5).
These estimates use spatial $L^2$ translation at fixed $h$.

In the second integral of (4) integrate $\partial_\alpha
J^\alpha$ against $W_r$ in $dR$. At the testing slice
$W_r=0$, so no trace of $J^0$ is charged. On the active
side $|W_r|\lesssim r^{-1}$ and $|d_R W_r|\lesssim r^{-2}$.
The spatial Young factor in D15a §3 is $C r^{3-2/\kappa}$.
Integrating the resulting bounds over $I_t$ gives exactly
$\mathcal F_r(I_t)$. This proves (5). By the $L^2$ kernel
bound, D15a (13)–(14) give
$$
 \mathcal N_{I^\iota}\big(R_\lambda(\varrho^{-1}\mathcal R)\big)
 \lesssim_Q E r^{1/6}Z_I+\mathcal F_r(I). \tag{6}
$$

## 3. Fixed profiles before projection

In (2) now take $M$ to be a free matrix in a sufficiently
small cube about $I_3$, always using $\Lambda=M m^{-1}M^T$.
Spatial derivatives commute with (2). With the derivative
$\partial_i$ taken in $Y$ set
$$
 K^a_M(\vartheta)=
 -\sum_{i=1}^2(M^{-1})^a{}_i(\partial_i\Psi_M^\eta)(M\vartheta).
$$
By the chain rule,
$$
 \sum_{a=0}^2\partial_{\vartheta^a}K^a_M
   =(-\Delta_Y\Psi_M^\eta)(M\vartheta)
   =\Psi_M^\psi(M\vartheta). \tag{7}
$$
All these profiles have a common box of D15a §2 since
$M$ is close to identity. All parameter and profile
derivatives are bounded to each fixed order by (2),
using the integrable disk weight. The derivatives of
$\chi_0$ stay away from the jump.

Multiply by a smooth parameter cutoff equal to one near
the actual partial frames and supported inside this cube.
Periodize the nine entries about $I_3$ and expand
$$
 K^a_M=\sum_{\nu\in\mathbb Z^9} z_\nu(M)K^a_\nu,\qquad
 z_\nu(M)=\exp(ic\nu\cdot(M-I_3)).
$$
Here $c$ is fixed by the period. Twelve integrations by
parts in a largest parameter frequency give
$\|K^a_\nu\|_{C^2}\lesssim\langle\nu\rangle^{-12}$,
so even the sum with weight $\langle\nu\rangle$ converges.
Each $K^a_\nu$ is a scalar profile independent of $P$.

Return to $M=e^{(j)}(P)$. After division by $\varrho(P)$
the first term on the right of (5) becomes
$$
 \sum_{a,\nu,\alpha} A^\alpha_{a,\nu}(P)
       (G^{K^a_\nu})_\alpha(P),\qquad
 A^\alpha_{a,\nu}=\varrho^{-1} z_\nu(M)e_a^\alpha . \tag{8}
$$
The vector $e_a$ is from the full frame. The series converges
absolutely in the uniform slice $L^2$ norm by D15a (8).
This step precedes estimating the divergence and curl of
the individual forms. No derivative in time falls on
$z_\nu(M)$.

Apply $R_\lambda$ to (8). D08a §5 gives
$\|A^\alpha_{a,\nu}\|_\infty\lesssim1$ and spatial
$C^{1/3}$ seminorm $O(E\langle\nu\rangle)$. With the
coefficient outside, use D15a (11) on each coordinate
form. The commutator costs at most
$C_Q E r^{1/6}\langle\nu\rangle\|K^a_\nu\|_{C^1} Z_I$
in $\mathcal N_{I^\iota}$ by D15a (8), (12)–(13).
Absolute summation, (6) and (1) give
$$
 \mathcal N_I(Q_\lambda z)\lesssim_Q Z_I+\mathcal F_r(I).
$$
This proves D15a (4) and in particular the estimate in
D03a (1). The proof applies on every closed subinterval
of positive length with its own two halves.
