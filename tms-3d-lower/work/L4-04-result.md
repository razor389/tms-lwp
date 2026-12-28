# L4-04 · Fixed-time comparison on a smooth graph

24 December 2026 · [Card](L4.md) · [Conventions](../notes/notation.md)
· [Fixed-time derivation](L4-01-fixed.md) · [Energy derivation](L4-02-error.md)
· [Independent audit](L4-03-audit.md)

## Statement

All three estimates (L4.1)–(L4.3) hold, including at $\gamma=2/3$.
In the comparison with a flat multiplier, the order-18 remainder
works if we retain the radial oscillation. Order 13 already suffices
by this argument. With only the proposed absolute Schur bound, use
order 19. A sharp annular profile fails even for exact graphs on the
launch slice. The sharp projection on **data** remains available.

Use the original graph slices in the normalized coordinates $y=C_pX$,
renamed $(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$.
On a given smooth exact minimal graph with $q=dF\in C(J,H^\infty)$,
$J$ closed, $0<|J|\le1$, take
$$
 2/3\le\gamma\le3/4,\qquad \delta=\gamma-1/2,\qquad
 E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon .
$$
Take $I\subseteq J$ closed of length $d_I>0$, dyadic $\lambda\ge2$,
$1\le M=\mu_k\le\lambda$. Let $a=\mathsf S_kF$, $v=da$, $h=F-a$ and
$$
\begin{aligned}
 A&=\sum_{l\ge0}\min(M,\mu_l)\|P_lq(t)\|_\infty,\qquad
 \mathcal J=\int_I A^2/M\,dt,\qquad D=\sqrt{Md_I\mathcal J},
 \qquad \Delta=D+D^2,\\
 P_M&=1+Md_I,\qquad m_*=\lambda/P_M,\qquad MP_M\le C_0\lambda,
 \qquad D,\ (\lambda/M)\mathcal J\le\eta_0 .
\end{aligned}                                                     \tag{1}
$$
Use small $\varepsilon,\eta_0$ and the same interior $t_*$ with
$d_I A(t_*)^2\le2M\mathcal J$ for both signs on $I$. The aperture
is $\min(1,(\lambda d_I)^{-1/2})$ and the transverse radius is
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim M^{-1}$.
Use $dt,dx$, unitary Fourier transform, $d\xi=\rho^2d\rho\,d\omega$
and positive component norms. Constants and smallness thresholds may
depend on the plane bounds, $C_0$, fixed cutoffs, profiles, annuli and
derivative orders. They are uniform over (1), the regularity range,
trace times including both faces, signs, truncations and higher norms.
In particular there is no upper bound on $\lambda/M$.

On $\mathbf g_v$ take the future branch of [L3-04](L3-04-result.md),
$u(t_*,x,\omega)=x\cdot\omega$, $V=L'_v=H_vdu$,
$b_v^{-1}=-T_v(u)$, $L_v=b_vV=T_v+N_v$,
$c=(\ell+v)(V)$. For sign $\epsilon$ set
$$
 (U,C)=\epsilon|\xi|(u,c)(t,x,\epsilon\xi/|\xi|),\qquad
 \Phi=U+hC .
$$
At fixed time put $\tau=(2\pi)^{-3/2}\|(M+|\zeta|)\widehat h\|_1
\lesssim E M^{-\delta}$ by [L3-01, (J5)](L3-01-jets.md), and
$z_x=M h(x)/\tau$, zero if $\tau=0$. For $T[\sigma]$ and the
paired kernel $\mathcal K[A_0]$ of [L4.A](L4.md) we prove
$$
 \|T[\sigma]\|_{2\to2}\lesssim[\sigma]_{15},\quad
 \|\mathcal K[A_0]\|_{2\to2}\lesssim[A_0]_{15},\quad
 \|\mathcal K[G(\xi/\lambda)]-G(D_x/\lambda)\|_{2\to2}
     \lesssim_G\Delta+\tau .                                    \tag{2}
$$
These are smooth annular amplitudes. The seminorms take all
derivatives through the indicated total order in
$M^{-1}\partial_{x,y},\partial_z,\partial_w,M\partial_\xi$
before substitution of $z_x,z_y$, for $|z|,|w|\le2$.
Omit unused variables. The single column may also depend on $z_x$.

## Chord and local bound

Use brackets $\langle\cdot\rangle$ for the average on the segment
from $y$ to $x$, and put $J_h=\langle\partial_x h\rangle$.
For independent $w$ and small vector $j$ write
$$
 \mathfrak p=\langle\partial_xU-\xi\rangle
    +(\tau w/M)\langle\partial_x C\rangle+j C(x,\xi),\qquad
 \Xi=\xi+\mathfrak p .
$$
The subscript $h$ means $w=z_y,j=J_h$. Inserting $h(y) C(x,\xi)$
gives $\Phi(x,\xi)-\Phi(y,\xi)=(x-y)\cdot\Xi_h$.
With braces denoting the same seminorm as above with $m_*\partial_\xi$
in place of $M\partial_\xi$, on each fixed annulus
$$
 \{\partial_\xi\mathfrak p\}_{15}+\{\mathfrak p/\lambda\}_{15}
       \lesssim\Delta+\tau+|j|.                                 \tag{3}
$$
Indeed the segment derivatives have weights in $[0,1]$.
Use L3-04, (10), through order 15 on
$\partial_x\partial_\xi U-I_3$, through 16 on $\partial_\xi C$,
then Euler's identity and $m_*/\lambda\le1$. Derivatives in $j$
of the two symbols are bounded in the same seminorms, and vanish
after the first. By (1), (3) implies the bounds with square
brackets. Pure spatial estimates on the degree-zero matrix extend
to all $\xi\ne0$ by homogeneity.

Choose the $j$ ball and smallness thresholds so
$\|\partial_\xi\mathfrak p\|<1/4$ in matrix norm and $|J_h|\le\tau$
lies in the ball. Extend $\mathfrak p$ by zero at zero. Integrate
the derivative on segments, splitting at zero. Contraction in
$\xi=\zeta-\mathfrak p(\xi)$ gives the global inverse and the
straight homotopy to identity gives positive determinant off zero.
Changing variables in the flat kernel thus gives, for integrable $g_0$,
$$
 \mathcal K[g_0]-g_0(D_x)
 =\mathcal K\big[g_0(\xi)-g_0(\Xi_h)\det(I_3+\partial_\xi\mathfrak p_h)\big]
                                                                    \tag{4}
$$
as kernels, before any norm claim. Here brackets allow a general
amplitude at its actual values.

On a cube $Q_0$ of side $M^{-1}$ take $T_{Q_0}$ with output
restricted to the cube and amplitude $W^{1/2}$,
$W=(1+|\xi|^2/\lambda^2)^{-2}$. Its squared Hilbert–Schmidt norm
is $(2\pi)^{-3} M^{-3}\pi^2\lambda^3$, since
$\int_0^\infty r^2(1+r^2)^{-2}dr=\pi/4$.
On $Q_0^2$ represent amplitudes by integrals of products
$f_\alpha(x)g_\alpha(y)m_\alpha(\xi)$. Measure their cost by the
integral of the product of the three suprema against total variation.
Costs add for sums and multiply for products as upper bounds.
With weight $W$ the compressed operator norm is bounded by the cost
times $\|T_{Q_0}\|^2$, since each product acts as
$f_\alpha T_{Q_0}m_\alpha T_{Q_0}^*g_\alpha$. Absolute convergence
on bounded test functions follows from $W\in L^1$.

Each entry of $\partial_\xi\mathfrak p_h$ has cost $O(\Delta+\tau)$.
Indeed cut off the coarse functions in a larger cube and periodize
in scaled spatial variables. Integrating four times along the
largest Fourier coordinate bounds the coefficient suprema in
$\xi\ne0$ by $C(1+|n|)^{-4}$ times the scaled spatial bound through
order four. This sums in $\mathbb Z^3$. On the segment each mode
factors at the two endpoints. Apply this to the mixed error of $U$,
to $M^{-1}\partial_x\partial_\xi C$ with exterior factor $M h(y)$,
and to $\partial_\xi C(x,\xi)$. The remaining factor is
$$
 J_h=(2\pi)^{-3/2}\int_0^1\int
       \mathrm i\zeta\widehat h(\zeta)
       e^{\mathrm i s x\cdot\zeta} e^{\mathrm i(1-s)y\cdot\zeta}
       \,d\zeta\,ds,                                             \tag{5}
$$
of cost at most $\tau$. Euler gives the same small bound for
$\mathfrak p_h/|\xi|$ as for its derivative matrix.

Therefore $s_0=(2\xi\cdot\mathfrak p_h+|\mathfrak p_h|^2)/
(\lambda^2+|\xi|^2)$ and $d_0=\det(I_3+\partial_\xi\mathfrak p_h)-1$
have costs at most $1/10$ after decreasing the thresholds.
The ratio $W(\Xi_h)/W(\xi)=(1+s_0)^{-2}$ has its absolutely
convergent series with coefficients $(-1)^l(l+1)$. In (4) with
$g_0=W$ the coefficient after removing $W$ costs at most
$(1+1/10)(1-1/10)^{-2}-1<1/2$, using cancellation of constants.
As $\|W(D_x)\|\le1$, this gives
$$
 \|T_{Q_0}\|^2\le1+\tfrac12\|T_{Q_0}\|^2,\qquad
 \|T_{Q_0}\|^2\le2 .
$$
Finiteness preceded absorption. A sharp restriction to any fixed
enlarged annulus in $\xi/\lambda$ now costs a constant by factoring
out the bounded input multiplier $\mathbf1_{\rm ann} W^{-1/2}$.

## Pairs of cubes

Tile by half-open cubes $Q_i$ centered at $x_i$ and write
$R_0=M|x_i-x_l|=|i-l|$. Keep
$X=(M(x-x_i),M(y-x_l),z,w)$ independent in a fixed enlarged box.
For $R_0$ large take $e=(x_i-x_l)/|x_i-x_l|$,
$D_e=M e\cdot\partial_\xi$ and
$$
 \Psi=U(x,\xi)-U(y,\xi)+(\tau/M)(z C(x,\xi)-w C(y,\xi)),\qquad
 v_e=D_e\Psi/R_0 .
$$
Then $v_e=1+O(\Delta+(1+\tau)/R_0)\ge1/2$, and
$\partial_X^\alpha D_e^l v_e$ is bounded for $|\alpha|\le10$,
$0\le l\le5$. Use the segment for the $U$ difference in
$\partial_\xi$, at cost $M|x-y|/R_0=O(1)$, differentiating also
the linear prefactor when needed. The $C$ terms use $\partial_\xi C$
through order 15. Each frequency integration by parts replaces an
amplitude $a_0$ by $-D_e(a_0/(\mathrm i R_0 v_e))$. Five steps
without boundary terms leave ten box derivatives at cost
$C R_0^{-5}[A_0]_{15}$. On nearby cubes take zero steps.

Cut off in the box and expand just this amplitude. Ten integrations
in a largest Fourier coordinate give coefficient suprema bounded by
$$
 C[A_0]_{15}(1+R_0)^{-5}(1+|n|)^{-10},\qquad n\in\mathbb Z^8 .
$$
Substitute $z_x,z_y$. Each mode acts between the two local annular
operators, the second adjointed, with this multiplier and exterior
modulations. Sum first in $\mathbb Z^8$ and then use discrete Schur
in $\mathbb Z^3$. This proves the paired bound on finite unions
of cubes and hence by exhaustion on all space. On each finite union
the single column times its adjoint is the corresponding compression
with amplitude $\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$.
Taking square roots and exhausting space proves its bound in (2).

## Smooth comparison and the order of the remainder

Set $g_0(\xi)=G(\xi/\lambda)$ in (4), and call its difference
amplitude $F_G(j)$ before substituting $w,j$. All terms have support
in one enlarged annulus by $|\Xi|\simeq|\xi|$. By (3), the chain
rule and the determinant polynomial,
$$
 [F_G(0)]_{15}\lesssim_G\Delta+\tau,\qquad
 [\partial_j^\alpha F_G(j)]_{15}\lesssim_{G,\alpha}1
       \quad (|\alpha|\ge1).
$$
For the first bound use the mean value formula along the displacement
$\mathfrak p/\lambda$ at $j=0$. For an integer $r\ge2$, expand
through degree $r-1$ at zero. Use the paired bound on each coefficient
at $w=z_y$, and (5) independently on each copy of $J_h$. All
modulations are isometries, even if the output enters the ball.
Thus the polynomial costs $O_{G,r}(\Delta+\tau)$.

For the integral remainder $E_r$, substitute $w=z_y$ and use
$\partial_j^r F_G(sJ_h)$ contracted against $r$ copies of $J_h$
with weight $(1-s)^{r-1}/(r-1)!$ on $0\le s\le1$.
Write
$\mathcal R=\xi\cdot\partial_\xi$, $D_*=m_*e\cdot\partial_\xi$
for any fixed unit direction $e$. Uniformly on the annulus,
$$
 |\mathcal R^a D_*^l E_r|\lesssim_{G,r}\tau^r
       \qquad(0\le l\le5,\ 0\le a\le2).                         \tag{6}
$$
Indeed $\mathfrak p/\lambda,\Xi/\lambda$ are homogeneous of degree
one and the matrix $\partial_\xi\mathfrak p$ of degree zero.
Differentiation in $j$ preserves these degrees. Each $D_*$
reduces degree by one. Thus each radial derivative on those factors
costs only a fixed integer after using (3), also on the determinant.
On derivatives of $G$ it introduces a bounded argument factor and
one further profile derivative. The parameters have no frequency
dependence. The polynomial and (6) together use at most $r+14$
derivatives of $G$.

For $R_1=|x-y|>0$ take $e=(x-y)/R_1$. The ratio
$D_*(\Phi(x,\xi)-\Phi(y,\xi))/(m_*R_1)
=e\cdot(I_3+\partial_\xi\mathfrak p_h)e$ is degree zero, at least
$1/2$, with five bounded $D_*$ derivatives by (3).
Integrate by parts five times if $m_*R_1\ge1$, zero times otherwise.
As in the cube calculation, the resulting amplitude costs
$C_{G,r}\tau^r(1+m_*R_1)^{-5}$, also with two radial derivatives
by (6) and homogeneity of the differentiated reciprocal.
Absolute integration gives the proposed kernel bound
$C_{G,r}\tau^r\lambda^3(1+m_*R_1)^{-5}$ and Schur cost
$C_{G,r}\tau^r P_M^3$.

The first unsupported step with just this majorant at $r=18$ would be
$\tau^{17}P_M^3\lesssim1$ from $\tau\lesssim E M^{-\delta}$
and $P_M\le2M$. At $\delta=1/6$ those inequalities allow growth
$E^{17}M^{1/6}$. This tests the majorant alone. Increasing to $r=19$
works directly, including for $M=1$. The old factor
$\tau^8(\lambda/M)^3$ has no such uniform bound here.

For a stronger estimate set $\xi=\lambda\rho\omega$,
$d\xi=\lambda^3\rho^2d\rho\,d\omega$. The remaining phase is
$\lambda\rho R_1 F_e(\omega)$ with $F_e(\omega)=e\cdot\Xi_h(\omega)$.
By (3) and homogeneity this function is $C^1$ close to
$e\cdot\omega$. In polar coordinates about $e$, $s=e\cdot\omega$,
$d\omega=ds\,d\varphi$. On $|s|\le1/2$ the derivative in $s$
is at least $1/2$ since $|\partial_s\omega|\le2$. Elsewhere
$|F_e|\ge1/4$. Two radial integrations when
$\lambda R_1|F_e|\ge1$ and the absolute bound otherwise give
an extra $(1+\lambda R_1|F_e|)^{-2}$. Its angular integral is
$O((1+\lambda R_1)^{-1})$ by changing variables on the middle strip.
Consequently, including the diagonal by absolute values,
$$
 |\mathcal K[E_r]\!(x,y)|\lesssim_{G,r}
 \frac{\tau^r\lambda^3}{(1+m_*R_1)^5(1+\lambda R_1)},\qquad
 \|\mathcal K[E_r]\|_{2\to2}\lesssim_{G,r}\tau^r P_M^2 .         \tag{7}
$$
In both Schur integrals bound $(1+\lambda R_1)^{-1}$ by
$(\lambda R_1)^{-1}$ and integrate $R_1(1+m_*R_1)^{-5}$.
Since $P_M\le2M$ and $12\delta\ge2$, even $r=13$ leaves a bound
$C_G E^{12}\tau$ at equality. This proves (2), including $r=18$
as an alternative. No spatial derivative has fallen on $J_h$.

## Trace, wave error and initialization

Use the real smooth radial $\vartheta$ and band $\mathcal B$ of
[L4.B](L4.md) and its definitions of
$\psi_f=\lambda^{-1}\sum_\epsilon T_\epsilon[\vartheta(\xi/\lambda)]f_\epsilon$,
$\mathcal A_t f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)$ and
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f)$. Set
$K=A(t_*)+M\mathcal J$, $R=A+K$. By L3-04, (1), (4), (7), (10),
the column in the true exponential may be replaced as follows,
in operator norm with error $O_\vartheta(E+\Delta)$,
$$
 (1,-\partial_t\Phi/\lambda,\mathrm i\partial_x\Phi/\lambda)^T
 \longmapsto (1,\epsilon|\zeta|,\mathrm i\zeta)^T,\qquad
 \zeta=\xi/\lambda .
$$
Indeed use (2) on the coarse difference and on $C/\lambda,dC/\lambda$
with output factors $dh,h$. The latter cost
$C(A/M+AR/M^2)\lesssim E$ since $R/M\lesssim E+\mathcal J$.
Thus $\sup_I\|\mathcal B_t\|\lesssim_\vartheta1$. Replace both columns
in the product, keeping the true phases. The direct sum of inputs
leaves only equal signs. Apply (2) to the smooth products and add.
Entries odd in $\epsilon$ vanish, giving
$$
 \sup_I\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|
     \le\eta_*:=C_\vartheta(E+\Delta),\qquad
 \mathcal M(\zeta)=2\vartheta(\zeta)^2
 \begin{pmatrix}1&0\\0&|\zeta|^2\\ \mathrm i\zeta&0\end{pmatrix}.
                                                                    \tag{8}
$$

For the exact metric $\mathbf g=\mathbf g_q$ the coordinate density is
$\varrho_q=Q_p^{-1/2}/a_q$, $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
Harmonicity gives $\square_{\mathbf g}=H_q^{\alpha\beta}
\partial_{\alpha\beta}$ on scalars. Put $\widetilde u=u+hc$,
$S=(\mathbf D^v)^2u$. At $\omega=\epsilon\xi/|\xi|$ the exponential
times $\lambda^{-1}$ contributes the wave coefficient
$$
 \begin{aligned}
 &-\frac{|\xi|^2}{\lambda}
 \big[-a_q^2(Vh)^2+2h H_q(du+c\,dh,dc)+h^2H_q(dc,dc)\big]\\
 &\quad+\frac{\mathrm i\epsilon|\xi|}{\lambda}H_q^{\alpha\beta}
 (S_{\alpha\beta}+2\partial_\alpha c\,\partial_\beta h
                            +h\partial_{\alpha\beta}c).
 \end{aligned}
$$
This is $(-H_q(d\Phi,d\Phi)+\mathrm i\square_{\mathbf g}\Phi)/\lambda$
by L3-04, (8). The amplitude has no spacetime derivatives. In
particular the terms $c\partial^2(a+h)$ disappear only in the
exact trace. Keep $H_q,a_q,h,dh$ as exterior multipliers. L3-04,
(7)–(10), on the coarse factors in (2) then give
$$
 \begin{aligned}
 \|\square_{\mathbf g}\psi_f(t)\|_2
 &\lesssim_\vartheta
 \left(\lambda\frac{A^2+AR}{M^2}
     +K+\frac{AR}{M}+E^2M^{-2\delta}A\right)\|f\|_2,\\
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 &\lesssim_\vartheta(\Delta+\mathcal J+(\lambda/M)\mathcal J)\|f\|_2 .
 \end{aligned}                                                   \tag{9}
$$
Here $\|f\|_2^2=\sum_\epsilon\|f_\epsilon\|_2^2$. The exceptional
$\partial_t^2c$ costs $O(MR+E^2M^{2-2\delta})$ before multiplication
by $h=O(A/M^2)$. Use $\int_I A\le D$, $d_I K\lesssim\Delta$ and
$\int_I AR\lesssim M\mathcal J$ from L3-04, (4).
Local differentiations up to the faces follow from compact frequency
support and smoothness. Exhaustion of bounded spatial boxes gives
strong measurability for (9).

For **any** $s\in I$ let $\Pi_l$ be the orthogonal data band projection
on $l$ components and $d=(\lambda w_0,\mathrm i w_1)\in\operatorname{ran}\Pi_2$.
Write $D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on that space,
$\beta=\min(1,b_0)$. Take $\eta_*\le\beta^2$.
Then $S_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2$ differs from $2D_0^2$
by at most $\eta_*$. It is self-adjoint and bounded below by
$\beta^2 I_2$. Also $\|D_0^{-2}S_s-2I_2\|\le1$, so
$\|S_s^{-1}d\|_2\le\|D_0^{-2}d\|_2$. Set
$$
 \begin{aligned}
 f&=\mathcal A_s^*\Pi_2 S_s^{-1}d,\qquad
 \Pi_2\mathcal A_s f=d,\qquad
 \|f\|_2^2=\langle d,S_s^{-1}d\rangle\le\beta^{-2}\|d\|_2^2,\\
 \|\mathcal B_s f-(d,\partial_x w_0)\|_2
 &\le\eta_*\|S_s^{-1}d\|_2 .
 \end{aligned}                                                   \tag{10}
$$
Indeed $\partial_x$ commutes with the projection so the projected
five rows agree exactly. The full complement follows from (8) and
$(1-\Pi_5)\mathcal M(D_x/\lambda)\Pi_2=0$, even at the ball.
For real data take the real part of the wave. In the affine case
$h=0$, $\Phi=x\cdot\xi-\epsilon(t-t_*)|\xi|$ and the errors vanish.
The parallel profile check of L3-04 after (9) also gives zero
forcing in the parallel direction. Nothing in (10) iterates trace
inverses through changes of phase.

## Sharp profile test on an exact graph

Here even compressing the sharp profile back to its own band fails
to give uniform coercivity. For any nonempty plane family choose
$p=(0,A_1,0,0)$, so $Q_p=1+A_1^2$ and $\ell_0=0$. This includes
the horizontal case. Use $M=1$, and at zero take
$$
 F=\alpha\chi_0(x)\big(\sin(x^1/2)+\sin(8x^1)\big),\qquad
 \partial_t F=0 .
$$
Here $\chi_0$ is real Schwartz with $\chi_0(0)=1$ and smooth Fourier
support in the ball of radius $1/8$, and $\alpha>0$ is arbitrarily
small. The compatible slope data have $H^{1+\gamma}$ size
$O(\alpha)$ and fixed compact frequency support.
[The series construction (E15)](L0-02-energy.md) gives an exact
smooth graph on a fixed neighborhood of zero with $E\lesssim\alpha$
and $Q\ge Q_p/2$. Use $I=J$ centered at zero with $d_I=\lambda^{-2}$
for large dyadic $\lambda$. Continuity of $A$ and $A(0)>0$ make
$t_*=0$ admissible. Both budgets tend to zero and (1) holds.

On this slice $a$ is the first summand, $h$ the second.
The coarse metric has time block $-1$ and no shift. For both signs,
$$
 C(x,\xi)=W_0(x)\cdot\xi,\quad
 W_0=g_v^{-1}(\ell_{\rm sp}+\partial_x a),\qquad
 \Phi(x,\xi)=\kappa(x)\cdot\xi,\quad \kappa=x+h W_0 .
$$
This is a diffeomorphism by $\|D\kappa-I\|_\infty\lesssim\alpha$.
At zero $\kappa(0)=0$, $W_0(0)$ is a positive multiple of the
first coordinate vector, and
$D\kappa(0)=\operatorname{diag}(1+\nu,1,1)$ with
$\nu=8\alpha W_0^1(0)>0$. Write $P=\Pi_1$, $L_0 w=w\circ\kappa$.
For $G=\mathbf1_{\mathcal B}$ the paired operator is $L_0 P L_0^*$.

Fix $\alpha$ first. Choose $\zeta_o$ on the positive first axis with
$b_0<|\zeta_o|<\min(b_1,(1+\nu)b_0)$, and let
$\zeta_i=D\kappa(0)^{-T}\zeta_o$. Thus $|\zeta_i|<b_0$.
For $a_0\in C_c^\infty$ of unit $L^2$ norm put
$w_\lambda=\lambda^{3/4}a_0(\sqrt\lambda x)
 e^{\mathrm i\lambda\zeta_o\cdot x}$. Then
$$
 \|(\lambda^{-1}D_x-\zeta_o)w_\lambda\|_2+
 \|(\lambda^{-1}D_x-\zeta_i)L_0^* w_\lambda\|_2
    \lesssim_\alpha\lambda^{-1/2}.                               \tag{11}
$$
Indeed $L_0^* w=(w\circ\kappa^{-1})\det D\kappa^{-1}$.
The Jacobian has bounded first derivatives, the rescaled bump
costs $O(\sqrt\lambda)$ to differentiate and the transformed phase
gradient differs from $\zeta_i$ by $O_\alpha(\lambda^{-1/2})$
on the support. Plancherel and the two positive distances to the
band edges give
$\|(1-P)w_\lambda\|_2+\|P L_0^*w_\lambda\|_2=o_\alpha(1)$.

Consequently $\|P L_0 P L_0^* P-P\|\ge1-o_\alpha(1)$, whereas
$\Delta+\tau\lesssim\alpha$ for large $\lambda$. Send $\lambda$
to infinity before $\alpha$ to refute the sharp version of (2).
With sharp profile also in the two columns, the adjoint on
$(P w_\lambda,0)$ has norm $\sqrt2\|P L_0^* P w_\lambda\|_2=o_\alpha(1)$.
This excludes a uniformly bounded right inverse for those columns.
The smooth extension around the band in (10) avoids this obstruction.

## Boundary of the result

For distinct times the first missing estimate is the angular measure
of $|\widetilde u(t,x,\omega)-\widetilde u(s,y,\omega)|\le a_0$
for $a_0\ge\lambda^{-1}$. The fixed-time middle strip argument in
(7) is insufficient near a tangency on the wave cone. There is
no spacetime or Cauchy conclusion here.

## Read-only inputs and comparisons

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L4.md) | A–B | 26B8928326BA |
| [Conventions](../notes/notation.md) | Plane chart, frames and spatial blocks | F19C3033D2F3 |
| [Exact realization](L0-02-energy.md) | (E15) with fixed support | 69B891CCC577 |
| [Tail](L3-01-jets.md) | (J5) | 382B28970234 |
| [Phase](L3-04-result.md) | (1), (4)–(10) | 47582C77F0D3 |
| [Fixed time](../../tms-2d/tex/fixedtime.tex) | eq:map, eq:local, eq:sep, eq:far, eq:modes, eq:remainder | B5D37314BFA5 |
| [Wave error](../../tms-2d/tex/error.tex) | eq:signederror, eq:instant, eq:actual | 23BAFCF6E995 |
| [Parent optics](../../tex/optics.tex) | opt:comparison, opt:inverse, opt:opnorm, opt:flatkernel, opt:returnpair, opt:jacobian | E42C6EC3A7F5 |
