# L21.02 · Smooth comparison and the two annular edges

25 December 2026 · [Card](L21.md) · [Conventions](../notes/notation.md)
· [Ray lemma](../tex/rays.tex) · [Exact data](../tex/frame.tex)

The smooth comparison in (L21.2) holds. One proof uses a Fourier
series in the chord parameter and a spatial estimate in just one
endpoint of the kernel. It needs no high order Taylor expansion.
The Taylor proof also works. Its orders 13 and 19 come from two
different absolute estimates. The scalar shortcut at order 18
fails on smooth exact graphs. An annular jump gives a genuine
operator obstruction, even on the horizontal plane.

## Hypotheses and first bounds

Use the original graph slices in the chart $(t,x)=C_p X$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$. Take a given
smooth exact graph $q=dF\in C(J,H^\infty)$, $0<|J|\le1$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}$. For a closed $I\subseteq J$,
$d=|I|>0$, dyadic $1\le M=2^k\le\lambda$, $\lambda\ge2$, set
$$
 \begin{aligned}
 A&=\mathsf S_k F,\quad v=d_{t,x} A,\quad h=F-A,\quad
 \Lambda=\sum_l\min(M,2^l)\|P_l q\|_\infty,\\
 \mathcal J&=\int_I\Lambda^2/M\,dt,\quad D=\sqrt{Md\mathcal J},
 \quad P_M=1+Md,\quad m_*=\lambda/P_M .
 \end{aligned}
$$
Assume small $E,D$ and $M P_M\le C_0\lambda$. Both examples
below also have small $(\lambda/M)\mathcal J$, which is unused
in the fixed-time bound. Use a common interior anchor
$d\Lambda(t_*)^2\le2M\mathcal J$, including for restrictions.
The packet aperture is $\min(1,(\lambda d)^{-1/2})$ and the
transverse radius is $\max(\lambda^{-1},\sqrt{d/\lambda})
\lesssim_{C_0}M^{-1}$. Keep one time in $I$, either face allowed.
All bounds are uniform in these parameters, the sign, higher
graph norms and cutoff indices. Constants may depend on the plane
bounds, $C_0$, fixed cutoffs, annuli and indicated orders.

With $u=\mathcal U|_{\mathbb S^2}$ from the future optical family
of $\mathbf g_v$, $V=H_vdu=L'_v$, $b_v^{-1}=-T_v u$,
$L_v=b_v V=T_v+N_v$, write $c=(\ell+v)(V)$. Suppress the sign
in $(\Psi,C)=\epsilon|\xi|(u,c)(t,x,\epsilon\xi/|\xi|)$ and
$\Phi=\Psi+hC$. The phase in the paired kernel is
$\Phi(x,\xi)-\Phi(y,\xi)$ for the **same** sign. No cross-sign
bound is used. Use unitary Fourier transform, $dx,dt$ and
$d\xi=\rho^2d\rho\,d\omega$. The column in (L21.1) is
$T[\sigma]f=(2\pi)^{-3/2}\int e^{\mathrm i\Phi(x,\xi)}
 \sigma(x,z_x,\xi)f(\xi)\,d\xi$.
By the tail support $|\zeta|\ge M$,
$$
 M\|h\|_\infty,\ \|\partial_x h\|_\infty
 \le\tau=(2\pi)^{-3/2}\|(M+|\zeta|)\widehat h\|_1
 \lesssim E\left(\int_M^\infty r^{-2\gamma}\,dr\right)^{1/2}
 \lesssim E M^{-\delta}.                                      \tag{1}
$$
Indeed $|\zeta||\widehat h|\lesssim|\widehat q_{\rm sp}|$ there.
This includes $M=1$ and removes any constant in $F$. Write
$z_x=Mh(x)/\tau$, zero if $\tau=0$.

First try Hölder on one cap of aperture $\theta\le1$ and a fixed
annulus in $\xi/\lambda$. Its volume is at most
$C\lambda^3\theta^2$ by the polar density. The column thus maps
$L^2_\xi$ to $L^\infty_x$ with cost
$C\lambda^{3/2}\theta\|\sigma\|_\infty$. This power is attained
at a point for the flat phase by canceling the exponential on a
subcap. The paired kernel has absolute bound
$C\lambda^3\theta^2\|B\|_\infty$. Summing $O(\theta^{-2})$
caps of bounded overlap, with Cauchy–Schwarz for the column,
recovers the full volume powers $\lambda^{3/2}$ and $\lambda^3$.
The latter costs $(\lambda/M)^3$ even in the absolute Schur
estimate on a cube of side $M^{-1}$. There is no time norm
or available time gain in this comparison. Neither representation
requires a characteristic flux. Only the common-time phase and a
spatial $L^2$ bound enter.

## Chord and paired bound

Write $\langle f\rangle=\int_0^1 f(y+s(x-y))\,ds$,
$J_h=\langle\partial_x h\rangle$. With $|w|\le2$ and small
independent vector $j$ put
$$
 p_c=\langle\partial_x\Psi-\xi\rangle+
       \tau w\langle M^{-1}\partial_x C\rangle+j C(x,\xi),
 \qquad \Xi=\xi+p_c.                                            \tag{2}
$$
Subscript $h$ on $\Xi$ means $w=z_y,j=J_h$. Splitting through
$h(y)C(x,\xi)$ gives $\Phi(x,\xi)-\Phi(y,\xi)=(x-y)\cdot\Xi_h$.
The chord average admits the exact factorization
$$
 J_h=(2\pi)^{-3/2}\int_0^1\!\int
 \mathrm i\zeta\widehat h(\zeta)
 e^{\mathrm i s x\cdot\zeta} e^{\mathrm i(1-s)y\cdot\zeta}
 \,d\zeta\,ds .                                                \tag{3}
$$
Multiplying any bounded kernel operator on $L^2(dx)$ by this
function of its two endpoints costs at most $\tau$ per component
by the two isometries. The same applies to products with independent
copies of this integral. All outputs, including the ball, enter.

Let $[\,\cdot\,]_l$ count total order in $M^{-1}\partial_{x,y}$,
$M\partial_\xi,\partial_z,\partial_w$ before substituting $z_x,z_y$,
with $|z|,|w|\le2$. A star replaces $M\partial_\xi$ by
$m_*\partial_\xi$. On any fixed annulus the ray lemma gives
$$
 [\partial_\xi\partial_x\Psi-I_3]_{15,*}\lesssim D,\qquad
 [\partial_\xi C]_{16,*}\lesssim1,\qquad
 [\partial_\xi p_c]_{15,*}+[p_c/\lambda]_{15,*}
       \lesssim D+\tau+|j| .                                   \tag{4}
$$
The first frequency derivative at $\eta=\epsilon\xi/\lambda$
has sign $\epsilon^2=1$ and uses the unscaled label bound.
Further scaled ones use $\epsilon P_M^{-1}\partial_\eta$.
Homogeneity extends the label annulus with fixed constants.
Segment derivatives have factors $s,1-s$ and the middle term of
(2) needs the extra spatial derivative of $\partial_\xi C$.
Use $p_c=(\partial_\xi p_c)\xi$ for the normalized displacement.
The first $j$ derivatives cost $O(1)$ and higher ones vanish
on these symbols. The ordinary seminorms follow since
$M/m_*\le C_0$. By homogeneity the first matrix bound on
$\partial_\xi p_c$ at order zero holds off zero everywhere.
Choose the parameter ball and thresholds so its operator norm is
below $1/4$. The displacement extends by zero at zero and the same
Lipschitz bound holds on segments crossing zero by splitting them.
Contraction in $\xi=\eta-p_c(\xi)$ gives a global inverse and the
straight homotopy gives positive determinant off zero.

For completeness the paired estimate used below follows as follows.
On each cube $Q_i$ of side $M^{-1}$ take $S_i$ to be the column
with amplitude $\sqrt W$, $W=(1+|\xi|^2/\lambda^2)^{-2}$,
restricted in output to the cube. Its squared Hilbert–Schmidt
norm is $(\lambda/M)^3/(8\pi)$ by
$4\pi\int_0^\infty r^2(1+r^2)^{-2}dr=\pi^2$.
An integral of products $f(x)g(y)m(\xi)$ has cost the integral
of their three suprema multiplied together against total variation.
Such costs add and multiply as upper bounds. Against $W$ on
$Q_i^2$ the operator norm costs at most this quantity times
$\|S_i\|^2$, by factoring through $S_i m S_i^*$.

Each entry of $\partial_\xi p_c$ at the actual parameters has
cost $O(D+\tau)$ on this cube for all $\xi\ne0$. Expand each
coarse factor on the enlarged scaled cube after a smooth cutoff.
Four integrations in a largest Fourier coordinate give uniform
coefficient bounds $C(1+|l|)^{-4}$ times the four-derivative bound
in scaled space, summable in $\mathbb Z^3$. At a segment point
the modes split at $x,y$ as in (3). Use the exterior factors
$Mh(y)$ and (3) separately. Euler's formula gives the same cost
for $p_c/|\xi|$. Hence the costs of
$$
 d_0=\det(I_3+\partial_\xi p_c)-1,\qquad
 s_0=(2\xi\cdot p_c+|p_c|^2)/(\lambda^2+|\xi|^2)
$$
at these parameters are at most $1/10$ each after shrinking
thresholds. In the flat $W$ kernel change frequency to $\Xi_h$.
The difference of the paired and flat amplitudes divided by $W$
is $1-(1+d_0)(1+s_0)^{-2}$. Its series has cost at most
$(11/10)(9/10)^{-2}-1<1/2$ by cancellation of constants.
Plancherel now gives $\|S_i\|^2\le1+\|S_i\|^2/2$ with a finite
starting norm. On a fixed enlarged annulus the factor
$\mathbf1_{\rm ann}/\sqrt W$ is bounded, so the local column
there is bounded as well.

For two cubes with centers $x_i,x_l$ write $a=M|x_i-x_l|=|i-l|$.
For large $a$ differentiate the phase
$$
 \Psi(x,\xi)-\Psi(y,\xi)+(\tau/M)(zC(x,\xi)-wC(y,\xi))
$$
with $D_e=M e\cdot\partial_\xi$, $e=(x_i-x_l)/|x_i-x_l|$.
After division by $a$ the derivative $v_e$ equals
$1+O(D+(1+\tau)/a)\ge1/2$ on enlarged boxes. By integrating the
coarse mixed derivative along the chord, the factor $M|x-y|/a$
is bounded, including when differentiating the displacement.
The correction carries $\tau/a$. Thus (4) bounds $v_e$ with five
$D_e$ and ten derivatives in the eight variables
$(M(x-x_i),M(y-x_l),z,w)$. Integrate five times using
$B\mapsto-D_e(B/(\mathrm i a v_e))$, or zero times on close
cubes. Cut off and expand this amplitude alone in the eight
variables. Ten integrations in a largest mode coordinate bound
the coefficient suprema by
$$
 C[B]_{15}(1+|i-l|)^{-5}(1+|n|)^{-10},\qquad n\in\mathbb Z^8.
$$
After substitution the factors on either side are unimodular.
Use the two local annular columns with the second adjointed.
Sum first in $\mathbb Z^8$, then in $\mathbb Z^3$ by discrete
Schur on the disjoint cube norms. Exhausting space for compact
input and extending by density yields
$$
 \|\mathcal K[B]\|_{2\to2}\lesssim[B]_{15}.                     \tag{5}
$$
The kernel here is $(2\pi)^{-3}\int e^{\mathrm i(\Phi(x,\xi)-
\Phi(y,\xi))} B(x,y,z_x,z_y,\xi)\,d\xi$. The column bound follows
by taking its product with its adjoint first on finite output
unions, using (5) with $\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$
and exhausting space. No derivative in these steps hits a
substituted tail.

## A comparison without a high order expansion

For $G$ smooth supported in a fixed compact annulus set
$$
 F_G(j)=G(\xi/\lambda)-G(\Xi/\lambda)\det(I_3+\partial_\xi p_c).
$$
The flat kernel change of variables gives exactly
$$
 \mathcal K[G(\xi/\lambda)]-G(D_x/\lambda)=\mathcal K[F_G(J_h)]
 \quad\text{at }w=z_y.                                        \tag{6}
$$
The determinant is the forward one. All symbols stay in a
common enlarged annulus since $|\Xi|\simeq|\xi|$. The mean value
formula at $j=0$, (4) and the determinant polynomial give
$$
 [F_G(0)]_{15}\lesssim \|G\|_{C^{16}}(D+\tau),\qquad
 [\partial_j^\alpha F_G(j)]_{15}
 \lesssim_\alpha\|G\|_{C^{15+|\alpha|}}\quad (|\alpha|\ge1).
                                                                    \tag{7}
$$
Choose a cutoff in $j$ supported in its small ball and equal to
one for $|j|\le\tau$ for all allowed $\tau$. Expand the cutoff
times $F_G(j)$ periodically on a fixed larger box. The coefficients
$m_n(x,y,w,\xi)$ satisfy
$[m_n]_{15}\lesssim\|G\|_{C^{21}}(1+|n|)^{-6}$, $n\in\mathbb Z^3$,
by six integrations in a largest coordinate. The difference
$F_G(J_h)-F_G(0)$ has terms $m_n(e^{\mathrm i a_n\cdot J_h}-1)$
with $|a_n|\lesssim|n|$.

Here is the required multiplier estimate. For any bounded
$L^2$ operator $K_0$ with locally bounded integral kernel and any
$a\in\mathbb R^3$, multiplication of its kernel by
$e^{\mathrm i a\cdot J_h}-1$ costs at most
$$
 C\big(|a|\tau+|a|^2\tau E M^{-\delta}\big)\|K_0\|_{2\to2}.
                                                                    \tag{8}
$$
The linear part is (3). For the remainder fix $y$, use the
scaled variable $X=Mx$ and truncate the segment to $s\ge\eta_0>0$.
Write
$$
 U(X,y)=a\cdot\int_{\eta_0}^1
      \partial_x h(sX/M+(1-s)y)\,ds,\qquad R=e^{\mathrm iU}-1-\mathrm iU.
$$
These temporary functions use no optical equation.
For $\sigma=1,5/3$, $\|\partial_x h\|_{\dot H^\sigma}
\lesssim E M^{\sigma-1-\gamma}$ by the tail support. Scaling gives
$$
 \|U\|_\infty\le |a|\tau,\qquad
 \sup_y\|U(\cdot,y)\|_{\dot H^\sigma_X}
 \lesssim |a| E M^{-\delta}\int_0^1s^{\sigma-3/2}ds .
$$
For fixed $\eta_0>0$ the functions are also in $L^2_X$.
The first derivative of $R$ costs $\|U\|_\infty\|\partial_X U\|_2$.
For $\Delta_z f(X)=f(X+z)-f(X)$ the Taylor formula at the
middle of the three points and Hölder give
$$
 \|\Delta_z^2 R\|_2
 \lesssim\|U\|_\infty\|\Delta_z^2 U\|_2+\|\Delta_z U\|_4^2
 \lesssim\|U\|_\infty\|\Delta_z^2 U\|_2 .                       \tag{9}
$$
Indeed $U$ is real and
$\int(\Delta_z U)^4=\int U\Delta_{-z}((\Delta_z U)^3)$.
Expand the cubed difference and use $L^2,L^4,L^4$ to bound the
right side by $3\|U\|_\infty\|\Delta_z^2 U\|_2\|\Delta_z U\|_4^2$.
Square (9), integrate with $|z|^{-3-10/3}dz$ and apply
Plancherel. The multiplier integral is a positive constant times
$|\eta|^{10/3}$ by scaling, finite since
$|e^{\mathrm i z\cdot\eta}-1|^4\lesssim\min(1,|z|^4|\eta|^4)$.
Thus, for $W_1(\eta)=(|\eta|^2+|\eta|^{10/3})^{1/2}$,
$$
 \sup_y\|W_1\widehat R(\cdot,y)\|_{L^2_\eta}
       \lesssim |a|^2\tau E M^{-\delta},\qquad W_1^{-1}\in L^2_\eta .
$$
Fourier inversion in $X$ multiplies the output by
$e^{\mathrm i Mx\cdot\eta}$ and the input by $\widehat R(\eta,y)$.
For input $f$ the cost, apart from a fixed constant and $\|K_0\|$,
is at most
$$
 \int\|\widehat R(\eta,\cdot) f\|_{L^2_y}d\eta
 \le\|W_1^{-1}\|_2\sup_y\|W_1\widehat R(\cdot,y)\|_2\|f\|_2 .
$$
All identities follow first on compact tests by the same bound
and local boundedness of the kernel. Let $\eta_0\downarrow0$
there by dominated convergence, then use density. This proves (8).

Apply (8) to $\mathcal K[m_n]$, using (5) for its norm.
The sum $\sum_{\mathbb Z^3}(1+|n|)^{-6}(1+|n|)^2$ converges.
The term at $j=0$ uses (7). Hence
$$
 \boxed{\displaystyle
 \|\mathcal K[G(\xi/\lambda)]-G(D_x/\lambda)\|_{2\to2}
      \lesssim \|G\|_{C^{21}}(D+\tau).}                         \tag{10}
$$
The proof only differentiates smooth symbols in (5).
The separate spatial estimate (8) uses exactly the available
tail regularity. Applying the same parameter expansion to
$\partial_j^r F_G(sJ_h)$, $0\le s\le1$, gives a uniform bound
using the identity plus (8). Extracting $r$ factors by (3)
therefore bounds the actual Taylor remainder by $C_{G,r}\tau^r$
for any fixed $r\ge1$, using at most $r+21$ profile derivatives.

## What the absolute Taylor estimates give

Here is a second calculation using only (1)–(7), changing
frequency **back** for the remainder. Taylor expand through degree
$r-1$, $r\ge2$. The degree $l\ge1$ term costs $C_G\tau^l$
by (3), (5) and (7). The constant term costs $C_G(D+\tau)$.
The remainder at $w=z_y$ is
$$
 E_r(\xi)=\int_0^1\frac{(1-s)^{r-1}}{(r-1)!}
       D_j^rF_G(sJ_h)[J_h,\ldots,J_h]\,ds .
$$
For $\eta=\Xi_h(\xi)$ let $\xi=\Upsilon(\eta)$ denote its
inverse and put $B_r(\eta)=E_r(\Upsilon(\eta))\det\partial_\eta
\Upsilon(\eta)$. The integral for the kernel now has linear
phase $(x-y)\cdot\eta$. Write $\mathcal R_\eta=\eta\cdot\partial_\eta$.
Uniformly on a fixed enlarged annulus,
$$
 |(m_*\partial_\eta)^\alpha\mathcal R_\eta^a B_r|
       \lesssim_r \|G\|_{C^{r+7}}\tau^r,\qquad
 |\alpha|\le5,\quad 0\le a\le2 .                               \tag{11}
$$
Indeed $\partial_\eta\Upsilon=
[(I+\partial_\xi p_c)^{-1}]\circ\Upsilon$ at the actual
parameters. Successive scaled derivatives of the right side
use scaled derivatives from (4) and already bounded derivatives
of $\partial_\eta\Upsilon$, starting with the uniform inverse
matrix bound. Both maps are degree one and the Jacobians are
degree zero. Thus $\mathcal R_\eta$ passes through the inverse
to $\mathcal R_\xi$ and replaces $G$ by its Euler derivative
in $E_r$. Parameters and $J_h$ are independent of frequency.
The chain rule with (4) proves (11).

Put $R_0=|x-y|>0$ and $e=(x-y)/R_0$. Five integrations in
$D_*=m_*e\cdot\partial_\eta$ for $m_*R_0\ge1$, zero otherwise,
leave an amplitude bounded by $C_G\tau^r(1+m_*R_0)^{-5}$
with two Euler derivatives, since
$\mathcal R_\eta D_*^5=D_*^5(\mathcal R_\eta-5)$.
Absolute volume gives
$$
 |\mathcal K[E_r](x,y)|\lesssim_G
  \tau^r\lambda^3(1+m_*R_0)^{-5}
 \quad\Longrightarrow\quad
 \|\mathcal K[E_r]\|_{2\to2}\lesssim_G\tau^r P_M^3 .             \tag{12}
$$
Here and below constants in the Taylor test may depend on $r$.
The two Schur integrals use $\lambda^3m_*^{-3}=P_M^3$.

For radial decay put $\eta=\lambda\rho\omega$,
$d\eta=\lambda^3\rho^2d\rho\,d\omega$. The phase is
$\lambda R_0\rho s$ for $s=e\cdot\omega$. After the preceding
integrations, (11) still controls two radial derivatives on
the fixed $\rho$ interval, including the density. Integrate twice
when $\lambda R_0|s|\ge1$ and take absolute values otherwise.
There is no angular derivative of a cap partition. The angular
sum after radial integration is exactly bounded by the integral
$$
 \int_{\mathbb S^2}(1+\lambda R_0|s|)^{-2}\,d\omega
   =2\pi\int_{-1}^1(1+\lambda R_0|s|)^{-2}ds
   =\frac{4\pi}{1+\lambda R_0}.
$$
This uses the actual solid angle in three dimensions. The
coupled estimate is therefore
$$
 |\mathcal K[E_r](x,y)|\lesssim_G
 \frac{\tau^r\lambda^3}{(1+m_*R_0)^5(1+\lambda R_0)}
 \quad\Longrightarrow\quad
 \|\mathcal K[E_r]\|_{2\to2}\lesssim_G\tau^r P_M^2 .             \tag{13}
$$
Use volume at $R_0=0$ and integrate
$\lambda^2 R_0(1+m_*R_0)^{-5}$ in either variable.

Radial decay by itself gives a nonintegrable absolute bound.
Taking the better of the two **separate** kernel bounds gives
Schur cost comparable, for that majorant, to
$$
 \tau^r P_M^3\int_0^\infty t^2
       \min\{(1+t)^{-5},(1+P_Mt)^{-1}\}\,dt
 \simeq \tau^r P_M^{5/2}.                                     \tag{14}
$$
For $P_M\gg1$ split at $t=P_M^{1/4}$ and use the interval
from that point to twice it for the lower bound. Bounded $P_M$
is immediate. The extra half power in (13) comes from retaining
radial derivatives after the directional integrations.

In each bound $\tau^r P_M^a$ the scalar estimates give
$C E^r M^{a-r\delta}$, or $C\tau E^{r-1} M^{a-(r-1)\delta}$
after retaining the slice factor. At $\delta=1/6$ the first
sufficient integer orders for these majorants are

| Absolute estimate | $a$ | Uniform $O(E^r)$ | Uniform $O(\tau E^{r-1})$ |
|---|---:|---:|---:|
| Directional only (12) | $3$ | $18$ | $19$ |
| Better separate bound (14) | $5/2$ | $15$ | $16$ |
| Coupled integrations (13) | $2$ | $12$ | $13$ |

For example $r=18$ in (12) leaves $E^{17}M^{1/6}$ after
division by $\tau$. In (13) the same division leaves at most
$C E^{17}M^{-5/6}$. Including the polynomial terms takes
$\max(16,15+r-1,r+7)=r+14$ derivatives of $G$, hence
$27,32,33$ for $r=13,18,19$. For $M=1$ use $P_M\le2$.
For $\tau=0$ the positive degrees and remainder vanish.

## Exact graph test of the scalar powers

The first invalid implication in the directional argument at
order 18 is
$$
                 \tau^{18}P_M^3\ \lesssim\ D+\tau .             \tag{15}
$$
We verify its failure under the graph hypotheses. The short
existence interval from the frame series alone would give
$P_M=O(1)$ at support radius $O(M)$, so the following longer
realization is needed.

Fix an admissible plane, $\gamma=2/3$, $I=J=[0,1]$,
$M\to\infty$ dyadic and $\lambda=c_*M^2$ for fixed dyadic
$c_*\ge\max(1,2/C_0)$. Let $\chi_1$ be a real nonzero smooth
bump supported within $1/8$ of $4\mathbf e_1$. Set
$R_M=e^{16M}$, $f_M(\zeta)=\chi_1(\zeta)e^{\mathrm i R_M\zeta_1^2}$
and take real data
$$
 \widehat F(0,\xi)=\alpha M^{-7/2-\gamma}
       \big(f_M(\xi/M)+\overline{f_M(-\xi/M)}\big),
       \qquad \partial_t F(0)=0
$$
for small fixed $\alpha>0$. Supports are disjoint and killed
by $\mathsf S_k$. By rescaling the Fourier integrals,
$$
 \|q(0)\|_{H^{1+\gamma}}\simeq\alpha,\qquad
 \|q(0)\|_2\simeq\alpha M^{-1-\gamma},\qquad
 \tau(0)\simeq\alpha M^{-1/6}.
$$
Yet $\|q(0)\|_\infty\lesssim\alpha M^{-1/6}R_M^{-1/2}$.
For each fixed pair of transverse frequencies the first variable
has a quadratic plus linear phase. A neighborhood of radius
$R_M^{-1/2}$ around its stationary point costs this length.
One integration by parts on the two complements costs the same
by the boundary reciprocal, its integrated derivative and the
uniform $L^1$ bound for the differentiated profile.

To extend the graph, use the solved slope system from
[the frame module](../tex/frame.tex), eq:frame-solved and
sec:frame-series. Its symmetric linear group $S_0(t)$ is unitary
in $L^2$. On Fourier support of radius $5Mn$ its $L^\infty$
cost is $C(1+Mn|t|)^4$. Indeed insert a smooth cutoff on twice
that ball and rescale. Each derivative of the matrix exponential
costs at most $C Mn|t|$ per order by differentiating its evolution
and using unitarity. Four integrations in a largest coordinate
give the stated $L^1$ kernel bound. The analytic nonlinear terms
have one spatial derivative and total absolute coefficients at
degree $l\ge2$ bounded by $C^l$ from the rational matrices.

Take $r_\infty=e^{-5M}$ and $r_2=C\alpha M^{-1-\gamma}$.
Define $v_1=S_0(t)q(0)$ and integrate each higher degree $n$
with $S_0$ and zero initial value as in the frame series.
For large fixed $C_*$ we claim on $[0,1]$
$$
 \operatorname{supp}\widehat v_n\subseteq\{|\xi|\le5Mn\},
 \qquad \|v_n(t)\|_p\le r_p n^{-2}
            (C_*r_\infty e^{Mt})^{n-1},\qquad p=2,\infty .      \tag{16}
$$
The linear bounds just proved give the first degree for large $M$.
Supports add in each product. For degrees $n_1+\cdots+n_l=n$
use Bernstein at cost $CMn$ on the differentiated factor, and
all suprema or one $L^2$ norm. After division by $r_p$ the
product contributes
$r_\infty^{l-1}(C_*r_\infty)^{n-l}e^{M(n-l)s}\prod_i n_i^{-2}$
besides constants and the derivative. In both norms
$$
 Mn\int_0^t(1+Mn(t-s))^4 e^{M(n-l)s}ds
     \le C e^{M(n-1)t}
$$
by replacing $n-l$ by $n-1$ and using $(n-1)/n\ge1/2$.
The sum of $\prod_i n_i^{-2}$ over such compositions is at most
$C_1^{l-1} n^{-2}$ by splitting a two-factor convolution at
$n/2$ and iterating. Hence the induction closes for
$\sum_{l\ge2} C_2^l C_*^{1-l}\le1$.

Since $C_*r_\infty e^M\to0$, support and (16) give convergence
in every spatial Sobolev order, with $E\lesssim\alpha$ uniformly.
Absolute convergence recovers the solved equation. Its spatial
rows and integration of the time component recover $q=dF$,
smooth in time by the system, and $Q(p+C_p^Tq)\ge Q_p/2$.
For each term of (16) the $\Lambda$ sum costs at most
$CM(1+\log n)\|v_n\|_\infty$ by the uniform $L^1$ kernels,
geometric summation below $M$ and support above $M$. Thus
$$
 D\lesssim M r_\infty,\qquad
 (\lambda/M)\mathcal J\lesssim c_* M^2 r_\infty^2,\qquad
 \frac{\tau(0)^r P_M^a}{D+\tau(0)}
       \simeq \alpha^{r-1} M^{a-(r-1)/6}.                      \tag{17}
$$
Use a good interior anchor by averaging and the allowed trace
at zero. This disproves (15) and all corresponding scalar
improvements below the last column of the table. The same test
of the first power column uses $\tau(0)^r P_M^a\simeq
\alpha^r M^{a-r/6}$. In (15) one may even take
$\alpha=1/\log(2+M)$ for sufficiently large $M$. These examples
test the absolute majorants. The operator remainder obeys the
stronger bound following (10).

## A discontinuous profile on exact graphs

Take a pure spatial plane $p=(0,P,0,0)$, $0\le P\le A_1$,
$1+P^2\ge q_1$. A nonempty family allows $P=A_1$. The argument
includes $P=0$ whenever admitted. Put $l=P/\sqrt{1+P^2}$,
$e=\mathbf e_1$, $M=1$, $\lambda\to\infty$ dyadic,
$\alpha=\lambda^{-1/6}$. Choose a real even Schwartz function
$\varphi$ with Fourier radius $1/8$ and value one at zero.
Prescribe
$$
 H_c(x)=2\sin(x^1/2)\varphi(x),\qquad
 H(x)=\tfrac16\sin(6x^1)\varphi(x),\qquad
 F(0)=\alpha(H_c+H),\qquad \partial_t F(0)=0 .
$$
Both profiles vanish at zero with gradient $e$ there. The cutoff
passes $H_c$ and kills $H$. The compatible slopes have Fourier
radius at most eight and $H^{1+\gamma}$ norm comparable to
$\alpha$. Apply [the frame series](../tex/frame.tex),
sec:frame-series, at that fixed radius. Its proof only uses
the plane bounds for the rational coefficients and symmetry at
zero. This gives smooth exact graphs on a fixed small symmetric
interval with $E\lesssim\alpha$, $Q(p+C_p^Tq)\ge Q_p/2$.
Restrict to $I=J$ symmetric about zero, $0<d\le\lambda^{-1}$,
shortening by continuity so
$\Lambda(t)\ge(3/4)\Lambda(0)$ and
$\Lambda(t)\le(5/4)\Lambda(0)$. Here $\Lambda(0)\simeq\alpha$
by the fixed finite support and reconstruction. Thus zero is
a good anchor and
$$
 D\lesssim d\alpha,\qquad \lambda\mathcal J\lesssim\alpha^2,
 \qquad P_M\le2,\qquad \tau(0)\simeq\alpha.
$$
This also disproves replacing $P_M^3$ by $(\lambda/M)^3$ in
an attempted small bound at order eight, since
$\tau(0)^8(\lambda/M)^3\simeq\lambda^{5/3}$.

At the anchor $\ell_0=v_{\rm t}=0$ and
$v_{\rm sp}=\alpha\partial_xH_c$. The mixed metric row vanishes
there, so both signs have
$$
 C(x,\xi)=B_0(x)\cdot\xi,\qquad
 B_0=g_v^{-1}(le+v_{\rm sp}),\qquad
 \Phi(x,\xi)=\kappa(x)\cdot\xi,\qquad
 \kappa(x)=x+\alpha H(x) B_0(x).
$$
The slice block at zero is $I_3+(2l\alpha+\alpha^2)e\otimes e$.
Consequently
$$
 \kappa(0)=0,\quad D\kappa(0)=I_3+\beta e\otimes e,\quad
 \beta=\frac{\alpha(l+\alpha)}{1+2l\alpha+\alpha^2}
       \gtrsim\lambda^{-1/3},\qquad
 \|D\kappa-I_3\|_{C^1}\lesssim\beta .
$$
The last bound follows from $\|B_0\|_{C^2}\lesssim l+\alpha$.
Contraction gives a global diffeomorphism and
$P_\kappa w=w\circ\kappa$ has norm $1+O(\beta)$, with
$P_\kappa^*w=(w\circ\kappa^{-1})\det D\kappa^{-1}$.

Let $G=\mathbf1_{\{\rho_0\le|\zeta|\le\rho_1\}}$,
$0<\rho_0<\rho_1$, and $\Pi=G(D_x/\lambda)$.
The paired operator is exactly $P_\kappa\Pi P_\kappa^*$ by
Fourier inversion. At either edge $\rho_*=\rho_0,\rho_1$, choose
$\zeta_o=\rho_*(1+\beta/2)e$ and $\zeta_i=\zeta_o/(1+\beta)$.
For a smooth compactly supported unit $L^2$ bump $W_0$ take
$$
 w_\lambda(x)=\lambda^{3/4}W_0(\sqrt\lambda x)
                 e^{\mathrm i\lambda x\cdot\zeta_o}.
$$
The direct derivative test gives
$$
 \|(\lambda^{-1}D_x-\zeta_o)w_\lambda\|_2+
 \|(\lambda^{-1}D_x-\zeta_i)P_\kappa^* w_\lambda\|_2
      \lesssim \lambda^{-1/2}.                                \tag{18}
$$
Indeed the transformed support is within $O(\lambda^{-1/2})$
of zero. There $(D\kappa^{-1})^T\zeta_o=\zeta_i+
O(\beta\lambda^{-1/2})$. The bump derivative costs
$O(\lambda^{-1/2})$ after scaling and the Jacobian derivative
costs $O(\beta/\lambda)$. Both centers have distance at least
$c\beta$ from the jump. Plancherel in (18) bounds the wrong
side by $C/(\sqrt\lambda\beta)=o(1)$.

At $\rho_1$ the flat projection on $w_\lambda$ tends to zero
and $\|\Pi P_\kappa^* w_\lambda\|_2\to1$. At $\rho_0$ the flat
projected norm tends to one and the transformed projected norm
tends to zero. Testing the quadratic form in both cases gives
$$
 \liminf_{\lambda\to\infty}
 \|\mathcal K[G(\xi/\lambda)]-\Pi\|_{2\to2}\ge1,
 \qquad D+\tau(0)\to0.
$$
At the inner edge also $\|\Pi P_\kappa^*\Pi w_\lambda\|_2=o(1)$.
The two sharp input columns in the first row of a projected
trace thus have joint adjoint norm
$\sqrt2\|\Pi P_\kappa^*\Pi w_\lambda\|_2$ on the test
$(\Pi w_\lambda,0)$ of norm tending to one. A uniformly bounded
right inverse would bound this below. A sharp restriction on
the input of a column already estimated with a smooth larger
plateau preserves its upper norm bound. For a sharp
projection on **data**, compressing (10) with a smooth $G=1$
on that band costs $O_G(D+\tau)$ relative to its identity.

## Boundary and versions

For $q=0$ the paired phase is $(x-y)\cdot\xi$ on either branch
and (10) is exact. For the parallel local test $F=f(z)$,
$A=f_c(z)$, $z=x\cdot\omega-t$, one has
$\mathbf g_v(m^{-1}dz,\cdot)=(1+\ell(m^{-1}dz)f_c')dz$.
Thus $u=z+t_*$ in this direction and $u+hc$ depends only on
$z$, giving vanishing phase defects. The profile lacks finite
global transverse volume. The tests above use global compatible
traces instead.

The next unsupported formula **in this calculation** is the
arbitrary trace product for the full rows. With smooth real
plateau $\vartheta$, $\psi=\lambda^{-1}\sum_\epsilon
T_\epsilon[\vartheta(\xi/\lambda)]f_\epsilon$,
$\mathcal A_t f=(\lambda\psi,\mathrm i\partial_t\psi)$ and
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi)$, test
$$
 \sup_{t\in I}\|\mathcal B_t\mathcal A_t^*
                  -\mathcal M(D_x/\lambda)\|_{2\to2}
 \stackrel{?}{\lesssim}_\vartheta E+D,\qquad
 \mathcal M(\zeta)=2\vartheta(\zeta)^2
       \begin{pmatrix}1&0\\0&|\zeta|^2\\\mathrm i\zeta&0\end{pmatrix}.
$$
This requires derivative columns in addition to the paired
smooth comparison. No wave forcing, dispersion, accumulation
over intervals or mass closure is inferred. Submitted for
independent review.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L21](L21.md) | Scope and (L21.1)–(L21.2) | 27D82ECD0C68 |
| [Conventions](../notes/notation.md) | Slopes, signs, spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-solved, sec:frame-series | B24472725A08 |
| [Rays](../tex/rays.tex) | eq:ray-graph, eq:ray-small, eq:ray-mixed, eq:ray-sign and lem:ray-family | 652A7846F055 |
| [Internal derivation](L4-01-fixed.md) | (F4)–(F15), rechecked as leads | 31792F0B0479 |
| [Internal audit](L4-03-audit.md) | (R3)–(R9), exact realization and edge tests | 4F01751EE2A4 |
| [Internal result](L4-04-result.md) | (1)–(8), comparison and next trace product | 490EEDC2A1A4 |
