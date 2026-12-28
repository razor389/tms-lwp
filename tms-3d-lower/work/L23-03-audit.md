# L23-03 · Independent audit of angular sublevels and observation

25 December 2026 · [Card](L23.md) · [Conventions](../notes/notation.md)
· [Manuscript](../tex/dispersion.tex) · [Cone](L23-01-cone.md)
· [Observation](L23-02-observation.md) · [Degenerate pole](L23-02b-degenerate.md)

**Verdicts.** I get (L23.1)–(L23.3) for $G^2\mathcal V\le C_1'$
with $G=EM^{-\delta}$, $\mathcal V=(\lambda/M)\mathcal J$,
including the original frequency on the grid of
[M0.D-04 (5)](M0.D-04-result.md). The all-width estimate on
the card holds for small $E,D$ alone. The manuscript and L23-01
(1)–(9) pass. Below I give a different calculation along a curve.
For unrestricted forcing my review of L23-02b is conditional on
the graph and jet estimates in L23-01 (S1)–(S11), separately reviewed.

The observation bounds pass for arbitrary angular masks under the
area condition, including atoms and limits of samples. The flat
cap and speed law L23-02 (10), exact annular slope law (15) and
single-interval logarithm (19) pass with the quantifiers there.
Opposite-sign decay fails. The mass inequality on general graphs
remains open here.

**First false line in the original manuscript.** At line 245 of
FDA4BCD5CFEA, $c=0$ in the parallel test fails with a nonzero tilt.
For example $p=(0,e_1)$, $\omega_0=e_1$, $q=0$ give $c=1/\sqrt2$
when the bounds allow this plane. More generally put
$z=x\cdot\omega_0-t$, $V_0=m^{-1}dz$, $\alpha_0=\ell(V_0)$.
For $A=A(z)$, $F=F(z)$, $D_a=1+\alpha_0 A'$, one gets
$$
 \mathbf g_v(V_0,\cdot)=D_a dz,\quad u=z+t_*,\quad
 V=V_0/D_a,\qquad c=\alpha_0/D_a,\qquad
 \widetilde u=z+t_*+h\alpha_0/D_a .                              \tag{R1}
$$
The same formula with $F'$ gives $H_q(dz,dz)=0$, hence the
minimal graph equation and zero corrected defect. The correction
to the value need not vanish. Revision 9554F773417C fixes this.
This is a local identity on a region with the given profiles
and anchoring rays. A nonconstant profile on all of space would
lack transverse integrability.

## Scope

Before opening the L23 proofs I derived the angular bound by
cancelling a term along an auxiliary curve, the kernel and
observation estimates and flat cap tests. The second cancellation
below and checks of the additional claims followed the reading.
I use elementary analysis and the reviewed modules in the table.
The L5 and M0 notes give comparisons and questions only.

Keep $y=C_pX=(t,x)$ on the original slices,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$,
$\phi=c_0+p\cdot X+F(C_p X)$. Use a smooth exact
$q=dF\in C(J,H^\infty)$, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E=\sup_J\|q\|_{H^{1+\gamma}}$.
On closed $I\subseteq J$, $0<d=|I|\le|J|\le1$, take
$$
 \begin{gathered}
 \lambda=2^j\ge\max(2,M),\quad M=2^k\ge1,\quad P_M=1+Md,\quad
 MP_M\le C_0\lambda,\qquad A=\mathsf S_k F,\quad v=dA,\quad h=F-A,\\
 \Lambda=\sum_{l\ge0}\min(M,2^l)\|P_l q\|_\infty,\quad
 \mathcal J(U)=\int_U\Lambda^2/M\,dt,\quad \mathcal J=\mathcal J(I),
 \quad D^2=Md\mathcal J,\\
 d\Lambda(t_*)^2\le2M\mathcal J,\qquad
 K=\Lambda(t_*)+M\mathcal J,\quad R=\Lambda+K,\quad m_h=M\sup_{I,x}|h|.
 \end{gathered}
$$
Use small $\sigma_0=E+D$, one interior $t_*$ for both signs and
the original anchor and budgets on restrictions. The packet
aperture $\min(1,(\lambda d)^{-1/2})$ gives transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$.
Use positive component norms, $dx,dt$, spherical area and unitary
Fourier convention $d\xi=\rho^2d\rho\,d\omega$. Constants allow
plane bounds, $C_0$, fixed cutoffs, annuli, profiles, stated exponents
and $C_1'$ where imposed. They are independent of higher norms,
scales, signs, time faces, masks and measures.

Here $\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$a_v=Q(p+C_p^T v)^{-1/2}$. Both $Q$ values at $v,q$ are
at least $Q_p/2$ by smallness. Use the homogeneous future eikonal
$\mathcal U(t_*,x,\eta)=x\cdot\eta$ on $\mathbf g_v$. At
$\eta=\omega$ write $u=\mathcal U$,
$V=L'_v=H_vdu=b_v^{-1}(T_v+N_v)$, $b_v^{-1}=-T_vu$,
$W=V/V^0=n_v L_v=(1,w)$, $c=\mathcal C=(\ell+v)(V)$.
Here $T_v=n_v^{-1}(\partial_t-\beta_v)$,
$n_v,b_v=1+O(\sigma_0)$, $\beta_v=O(E)$. The volume
$dV_{\mathbf g_v}=(a_0/a_v)\,dt\,dx$ is separate from the
operator measures. No characteristic flux is used.

## A curve for estimating the label gradient

Let $Z=\partial_\eta\mathcal U$, $\mathcal Z=\partial_x Z$,
$B=U_v^{\rm sp}-w U_v^0$ in this calculation,
$Z_c=\partial_\eta(\mathcal U+h\mathcal C)$. Since $WZ=0$,
$$
 Z_c=Z+h\mathcal Z B,\qquad
 W\mathcal Z=-\mathcal Z\,\partial_xw,\qquad
 |\mathcal Z-I_3|+M^{-1}|\partial_x\mathcal Z|\lesssim D.          \tag{R2}
$$
Indeed $\partial_\eta\mathcal C=U_v^\alpha\partial_\alpha Z$.
L20 gives $M^2|h|+M|dh|\lesssim\Lambda$, $R/M\lesssim G$,
$(P_M K+\Lambda)/M\lesssim\sigma_0$,
$\|w-\omega\|_{C^1_\omega}\lesssim\sigma_0$,
$\|B\|_{C^1_\omega}\lesssim1$. We have
$$
 |dw|+|dB|\lesssim R,\qquad
 \|dw\|_{C^1_\omega}+\|dB\|_{C^1_\omega}
       +\|dc\|_{C^1_\omega}\lesssim\Lambda+P_M K.                  \tag{R3}
$$
In fact for $S=(\mathbf D^v)^2u$,
$\partial_\alpha V=H_v S_{\alpha\cdot}-U_v\partial^2 A(\partial_\alpha,V)$
and $\partial_\alpha c=S_{\alpha U_v}+a_v^2\partial^2 A(\partial_\alpha,V)$.
The first label derivative on $S$ costs $P_M K$, on $V$ only a
constant. Charging $P_M$ on the instantaneous $\Lambda$ would
require an unavailable supremum of $d\Lambda(t)$ for this argument.
The numerical pulse in L23-01 after (1) has this supremum of
order $\sqrt M$ at fixed small amplitude.

For $s\le t$, $\tau=t-s$, $R_0=|x-y|$, $S_0=\tau+R_0>0$,
write $\Delta$ for final minus initial values. On the straight
segment (R3) gives
$$
 |\Delta h|+\|\Delta(hc)\|_{C^1_\omega}\lesssim S_0 e_{st},\qquad
 e_{st}=\min\left(G,\sqrt{\mathcal J([s,t])/(M\tau)}\right).      \tag{R4}
$$
Use $\|d(hc)\|_{C^1_\omega}\lesssim\Lambda/M$ and average
$\Lambda/M$ along time. At equal times use $G$ alone. This works
with any number of bursts. The value alone cannot give the result.
For the flat difference $\tau(\cos\theta-1)$ a smooth truncation
to zero inside $\sqrt e$, unchanged outside $2\sqrt e$, costs
$O(\tau e)$ in value and gives area $\gtrsim e$ at width $\tau e^2$.
This tests the inference from a value bound alone.

For the cone region $\tau/2\le R_0<2\tau$ fix a trial direction
$\omega_*$, with star denoting evaluation in that direction at
the moving point. Define $\mathcal H=WB-(\partial_x w)B$ and
choose $\iota=0$ or $1$. On the original slices start $z(s)=y$
and solve
$$
 \dot z=w_*+\delta w,\qquad
 (I_3+B_*\otimes\partial_x h+\iota h\partial_x B_*)\delta w
       =-B_* W_*h-\iota h\mathcal H_* .                           \tag{R5}
$$
The matrix perturbation is $O(G)$, $|\delta w|\lesssim\Lambda/M$.
At fixed graph all fields are smooth, with bounded speed. Existence
and smooth dependence through the faces require no uniform bound
on the derivative of $\delta w$. The comparison curve need not be causal.
In particular $z(t)=y+\tau\omega_*+O(\sigma_0\tau)$.

Set $\delta w_\omega=\dot z-w$ at the same point but with arbitrary
label $\omega$. Differentiating (R2) along this curve gives exactly
$$
 \frac{dZ_c}{dl}
 =\mathcal Z\left[\delta w_\omega+B\frac{dh}{dl}
                 +h\big(\mathcal H+(\partial_x B)\delta w_\omega\big)\right]
       +h((\delta w_\omega\cdot\partial_x)\mathcal Z)B .                  \tag{R6}
$$
Here $l$ is graph time on the curve. The bracket with $\iota$ on
the $h$ term vanishes at $\omega_*$. At angular distance $\theta$
its difference from $\omega_*-\omega$ is $O(\sigma_0\theta)$
by (R3), $|dh/dl|\lesssim\Lambda/M$ and
$\delta w_\omega-\delta w=w_*-w$. For $\iota=0$ the omitted bracket term costs
$C|h|R\lesssim G\Lambda/M$. The last term in (R6) always costs
$C Dm_h(\theta+\Lambda/M)$. Consequently
$$
 \left|\frac{dZ_c}{dl}-(\omega_*-\omega)\right|
   \lesssim \sigma_0\theta+\kappa\Lambda/M,\qquad
 \kappa=G\ \ (\iota=0),\qquad \kappa=Dm_h\ \ (\iota=1).           \tag{R7}
$$

Choose $\omega_*$ parallel to $x-z(t)+\tau\omega_*$ with
positive factor $r_*\simeq S_0$. For completeness, the normalized
map of trial directions is smooth and $O(\sigma_0)$ from the
constant $(x-y)/R_0$. Use orthogonal coordinates on the nearby
hemisphere, on a disk $|a|\le1/2$ centered at this constant.
The map $F_*$ in these coordinates takes values in $|a|<1/4$.
If $a-F_*(a)$ never vanished its boundary loop would have winding
zero by contraction across the disk, and winding one by the boundary
homotopy $a-rF_*(a)$, $0\le r\le1$. Indeed the integral of
$(X\,dY-Y\,dX)/(X^2+Y^2)$ for a loop $(X,Y)$ avoiding zero is
constant through either deformation, by differentiation and
integration of a periodic derivative. This proves existence without
differentiating the endpoint map for an estimate.

Now $\partial_x Z_c=I_3+O(\sigma_0)$ by (R2). Integrate (R7)
and close the spatial chord $z(t)$ to $x$, of length $|r_*-\tau|$.
With $Q_*=r_*\omega_*-\tau\omega$, this gives
$$
 |\Delta Z_c-Q_*|
 \lesssim \sigma_0(|Q_*|+S_0\theta)+\kappa S_0 e_{st}.            \tag{R8}
$$
We used $|r_*-\tau|\le|Q_*|$. For every meridian at fixed events,
$f=\Delta\widetilde u=\omega\cdot\Delta Z_c$ by homogeneity and
$f'=\omega'\cdot\Delta Z_c$ by differentiating the original phase.
No variation of the auxiliary curve enters.

For small $\nu/S_0$, the value excludes $\theta\ge2\pi/3$.
On $|f|\le\nu$, $|\omega\cdot Q_*|\le\nu+|\Delta Z_c-Q_*|$,
and the perpendicular part has size $r_*\sin\theta$. Absorb in
(R8) to get $|Q_*|\lesssim\nu+S_0(\theta+\kappa e_{st})$.
Hence $-f'\gtrsim S_0\sin\theta$ there outside
$\theta<C(\nu/S_0+\kappa e_{st})$. The deleted area is
$O((\nu/S_0)^2+\kappa^2 e_{st}^2)$. Integrate the negative
derivative of $f$ clipped to $[-\nu,\nu]$ on the remaining
meridian to get at most $2\nu$. The strict derivative sign
makes the boundary levels negligible there. This handles both
signs of $r_*-\tau$.

Outside the cone, (R2)–(R4) give
$\Delta Z_c=x-y-\tau\omega+O(\sigma_0 S_0)$ by integration
of $dZ=\mathcal Z(dx-w\,dt)$. Thus $R_0<\tau/2$ gives the
empty narrow strip. For $R_0\ge2\tau$, including $t=s$, the
strip lies in $|\omega\cdot(x-y)/R_0|<3/4$ with derivative
at least $R_0/2$ in that cosine at fixed azimuth. Larger widths
use full area. Exchanging the two events covers reverse time.
This proves
$$
 |\{|f|\le\nu\}|\lesssim
 \min\left(1,\frac{\nu}{S_0}
      +\mathbf1_{\{\tau/2\le R_0<2\tau\}}\kappa^2 e_{st}^2\right).
                                                                    \tag{R9}
$$
For $\nu\ge\lambda^{-1}$ the loss factor is at most
$C(1+\kappa^2\mathcal V)$, and $\lambda S_0\le1$ uses only area.

## Checks of the proposed pole arguments and grid

For the manuscript's backward ray $X_t=x$ the terminal-zero
variation solves $\dot J=(\partial_xw)J+\partial_e w$. Since
$\int_I R\lesssim D$, one gets $J_s=-\tau e+O(\sigma_0\tau)$.
Let $\overline{\mathcal Z}$ be the initial spatial chord average,
$Q_0=X_s-y$. Then $\Delta Z=\overline{\mathcal Z}Q_0$.
For $C_1=\mathcal Z B$, (R2) gives
$WC_1=\mathcal Z\mathcal H=O(R)$ and
$|\partial_x C_1|\lesssim MD+R$. Thus replacing $Q_0$ by
$Q_c=Q_0+\Delta h B_s$ leaves the exact remainder
$$
 \Delta h(\mathcal Z_s-\overline{\mathcal Z})B_s+h(t,x)\Delta C_1 .
$$
Its bound is $C\sigma_0|Q_c|+CG S_0(e_{st}+K/M)$ using
$|\Delta C_1|\lesssim \tau(M e_{st}+K)+(MD+R(s))|Q_0|$.
This verifies eq:disp-move and eq:disp-model. Taking the better
choice with (R4) is independent of angle. The normalized pole map
now has chord Lipschitz constant $O(\sigma_0)$ using arc length
$\le\pi/2$ times chord distance. The meridian argument above
applies with $a_{st}$ in place of $\kappa e_{st}$.
The inequality $dK^2\lesssim M\mathcal J$ justifies the final
forcing bound. Keep the existing anchor on $[s,t]$.

L23-01 uses the forward ray and goes further in (6)–(8).
For $Md\ge1$, averaging on length $1/M$ gives a point with
$\Lambda/M\le\sqrt{\mathcal J}$. Integrate $|\partial_t h|$
from there within that cell to obtain $m_h\lesssim\sqrt{\mathcal J}$.
Hence $P_Mm_h^2\lesssim D^2+E^2$, using $m_h\lesssim G$ for
short intervals. For the Taylor remainder in (7), the integrand
up to sign is $(1-r)\partial_x\mathcal Z(t,x+rza)[za,za]$,
$a=B$, with $|Mz|\le m_h$. Each spatial derivative costs $M$.
For the time derivative use
$\partial_t\mathcal Z=-w\cdot\partial_x\mathcal Z-\mathcal Z\partial_x w$.
After $j=1,2$ spatial derivatives the cost is
$C M^{j+1}\sigma_0$, also with one $P_M^{-1}\partial_\omega$.
An angular variation at the displaced point costs one extra
spatial derivative times $O(|z|)$. This proves all three bounds
in (7), using the first-order difference of $\mathcal Z$ for
$\partial_z$. The displaced ray increment gains at most
$C\tau m_h\sup R/M$ from the initial variation. Along the
moving chord the label displacement is $O(\tau+m_h/M)$, so
the scaled derivative of its average is $O(D)$.

After inversion of that average the two remainder differences
cost $C P_M S_0 m_h^2\sigma_0$ and $C P_M Dm_h|\Delta h|$ in
ordinary angular $C^1$. The first is small relative to $S_0$.
When $MS_0\ge1$, the second is also small by $|\Delta h|\le2m_h/M$.
Otherwise use just its supremum, removing $P_M$. This gives the
stated stronger replacement in (R9),
$$
 \kappa e_{st}\quad\longrightarrow\quad
 C\mathbf1_{\{MS_0<1\}} Dm_h|\Delta h|/S_0 .                     \tag{R10}
$$
No forcing restriction enters when $MS_0\ge1$.

For (R1), a unit label tangent $e\perp\omega_0$ gives
$\mathcal U_e=x\cdot e$ by transport. Raising $(0,e)$ gives
$(0,e)-\ell(0,e)A'V_0/D_a$, so
$V\mathcal U_{ee}=-1$ and $\mathcal U_{ee}=-(t-t_*)D_a$
for homogeneous derivatives. Applying $U_v$ and taking the
difference over $\tau V_0$ leaves
$-\tau(D_a+h\alpha_0^2 A''/D_a)$ for the corrected spherical
second derivative, since $U_vz=\alpha_0/D_a$ and the radial
value difference is zero. This verifies L23-02 (9).

**D3 check.** Write $\nu_0=\lambda^{1/3}$ and $m_0=1+j$.
For $|J|,\mathcal I(J)\le1$ divide $(1+B(t)^2)dt$ into masses
$c_0m_0/\nu_0$ with a possible last smaller mass, now using
$B(t)^2=\sum_l2^l\|P_l q(t)\|_\infty^2$. There are at most
$1+2\nu_0/(c_0m_0)$ pieces. Choose dyadic
$\nu_0^2/(2m_0^2)<M\le\nu_0^2/m_0^2$ at large $j$.
Cauchy–Schwarz gives $\mathcal J(I)\le3\mathcal I(I)$ since
$\sum_{l\ge0}2^{-|k-l|}\le3$. Thus on each piece
$$
 \frac{MP_M}{\lambda}\le\frac1{\nu_0m_0^2}+\frac{c_0}{m_0^3},
 \quad D\le\sqrt3\,c_0,\quad \mathcal V\le6c_0 m_0^3,\quad
 G^2\mathcal V\lesssim E^2 c_0 m_0^{11/3}\nu_0^{-2/3}=o(1).
                                                                    \tag{R11}
$$
This uses $\delta\ge1/6$. With small $E,c_0$ and a good
anchor on each original piece, no auxiliary frequency is needed
for dispersion. The L22 forcing cost remains $C(D+\mathcal V)$.

## Radial integration and observation

Let $\xi=\epsilon\lambda r\omega$. For the scalar
$T_\epsilon[\vartheta]$ or one row of
$\lambda^{-1}\partial_{t,x}T_\epsilon[\vartheta]$, the factor
beside the real smooth annular plateau $\vartheta(r)$ is
$1$ or $\mathrm i\epsilon r\,\partial_\beta\widetilde u$.
Use fixed angular multipliers of modulus at most one on area
$\le4\pi\alpha^2$, $0<\alpha\le1$. In the same-sign product
against $dy$, the second row is conjugated, the phase is
$\epsilon\lambda r f$, and the density includes
$(2\pi)^{-3}\lambda^3 r^2$. Each radial amplitude is a bounded
angular coefficient times $r^{2+i+i'}\vartheta(r)^2$,
$i,i'\in\{0,1\}$. Two integrations by parts above
$\lambda |f|=1$ give
$$
 |K|\lesssim\lambda^3\sum_{l\ge0}2^{-2l}
      \min\left(\alpha^2,\frac{2^l}{\lambda S_0}
        +\mathbf1_{\{\tau/2\le R_0<2\tau\}}\kappa^2 e_{st}^2\right).
                                                                    \tag{R12}
$$
At coincidence or $\lambda S_0\le1$ use volume. Summing yields
(L23.2) for bounded $\kappa^2\mathcal V$. An angular partition
with squares summing to one recombines inside this integral, and
disjoint input sectors have zero paired kernel. No output projection
is needed, even at the ball. On a plane at $R_0=\tau$, integration
in cosine gives L23-02 (8), including $1/(4\pi^2\mathrm i\epsilon)$.
For each pair of rows a cap about $(1,1,1)/\sqrt3$ of small constant
times $\min(\alpha,(\lambda\tau)^{-1/2})$ keeps the integrand in
one sector and attains the power. Use $\alpha$ at coincidence.
Opposite signs on a plane at $t+s=2t_*$, $x=y$ give the full
scalar integral of $\vartheta^2$, of order $\lambda^3$.

For nonzero finite positive $\sigma$ on $I$, put
$U=\lambda^3\alpha^2$, $r_\alpha=1/(\lambda\alpha^2)$,
$m_\alpha=\sup_a\sigma(I\cap[a,a+r_\alpha])$, $m_T=\sigma(I)$.
Write $k=(1+|s-t|/r_\alpha)^{-1}$. For bounded
$\kappa^2\mathcal V$, (R12) costs $C U k$.
For any measurable $F'$ and $0<z<1$ the mass on $F'$ with
$k>z$ is at most $\min(\sigma(F'),3m_\alpha/z)$ by a cell cover.
Layering gives row integrals $C m_\alpha\log(1+m_T/m_\alpha)$
for $k$ on $I$ and $C_\beta m_\alpha^\beta\sigma(F')^{1-\beta}$
for $k^\beta$ on $F'$, $0<\beta<1$. At any measurable spatial
sample the squared adjoint norm is the kernel form on a time test
by Fubini. Apply the first integral bound symmetrically, then
take the least maximizers on increasing finite sets with dense
union. Fourier domination gives spatial continuity, so monotone
convergence gives the first line of (L23.3).

For $2<p_t<\infty$, $1/p_t+1/p_x=1/2$, $\beta=2/p_t$, use
$H(t)=\|\mathcal T g(t)\|_{p_x}$. Write $m(a)=\sigma\{H>a\}$.
The convention $2\int_0^\infty a\,m(a)^\beta da$ for the square
of the Lorentz quasi-norm is comparable to
$\sum_l 2^{2l} m(2^l)^\beta$ by layering, including at atoms.
L22 gives the fixed-time $L^2$ bound before any output restriction,
placing the rough angular multiplier first on the input.
Interpolating it with (R12) gives the product bound
$C(Uk)^\beta$ from $L^{p_x'}$ to $L^{p_x}$. The analytic powers
$p_x'(1+z)/2$ in the bilinear simple-test proof evaluate to one
at $z=\beta$.

For an independent time test, take a bounded nonnegative simple
weight $A$ and norm each spatial slice by
$H^{1-p_x}|\mathcal T g|^{p_x-2}\mathcal T g$, zero at $H=0$.
Joint measurability and exhaustion give measurable tests in
$L^{p_x'}$. The adjoint form extends by the fixed-time estimates
to $L^1(d\sigma)L^{p_x'}$. With $F(a)=\sigma\{A>a\}$ this gives
$$
 \left|\int A H\,d\sigma\right|^2
 \lesssim_{p_t} (U m_\alpha)^\beta\|g\|_2^2
 \iint \min(F(a),F(b))\max(F(a),F(b))^{1-\beta}\,da\,db .
$$
Ignore pairs of zero mass. Put $A_l=\{a:2^l<F(a)\le2^{l+1}\}$.
After extracting $2^{l/p_t'}|A_l|$ from each index the numerical
kernel is $O(2^{-|l-l'|/p_t})$, summable. Equivalently one may
test directly with the manuscript's finite sum of
$2^l m(2^l)^{\beta-1}\mathbf1_{\{H>2^l\}}$ over positive masses.
The pairing dominates $S'=\sum_l 2^{2l}m(2^l)^\beta$.
In its squared adjoint norm the double sum costs at most
$2\sum_i 2^i m(2^i)^\beta\sum_{l\le i}2^l=4S'$ by the
$k^\beta$ estimate. Exhaustion gives (L23.3). The continuous
test of L23-02 (5) makes the same cancellation by integrating
the lower level over $[0,a]$.

At $d\sigma=\mathbf1_{I'}dt$, $m_\alpha\le\min(d',r_\alpha)$,
$d'=|I'|$, giving (6), including zero cost for null sets.
At $p_t=3$ and full aperture the costs are
$\lambda\sqrt{\log(1+\lambda d')}$ and
$\lambda^{2/3}\min(1,(\lambda d')^{1/3})$. The dyadic quasi-norm
can jump at a threshold, so one uses a finite union of level sets
for both signs and five rows as in DB6E57711D97. For one sample
per closed grid cell of length $r_\alpha$, $m_\alpha\le3$ even
with shared endpoints. Near maximizers preserve the same bound
for cell suprema before taking the sequence norm.

**Additive forcing cost.** In (R12) for $\tau>r_\alpha$ the
extra kernel is at most a constant times
$$
 U\int_I
 \frac{\kappa^2\lambda\Lambda(z)^2/M^2}
 {1+|s-z|/r_\alpha+|t-z|/r_\alpha}\,dz .
$$
This uses $z\in[s,t]$ before enlarging the integral. For smaller
$\tau$ use volume. With $a_s=1+|s-z|/r_\alpha$, test each positive
kernel at fixed $z$ on weight $a_s^{-1/2}$. The weighted row
sum costs $C m_\alpha\sum_{l\ge0}2^{l/2}/(a_t+2^l)
\lesssim m_\alpha a_t^{-1/2}$. Symmetry and integration give
$$
 \|\mathcal T g\|_{L^2(d\sigma)L^\infty_x}^2
 \lesssim U m_\alpha
    [\log(1+m_T/m_\alpha)+\kappa^2\mathcal V]\|g\|_2^2.           \tag{R13}
$$
This includes L23-02 (7). In (5) one may instead use the maximal
mass of a cell of length $(1+\kappa^2\mathcal V)r_\alpha$ by (R12).

## Sharpness, speed and exact slopes

**Flat lower tests.** A cap of aperture $c\alpha$ with fixed
radial thickness in the plateau and a unit input constant there,
phased at a cell of mass at least $m_\alpha/2$, yields size
$\gtrsim\lambda^{3/2}\alpha$ on a box of volume
$\simeq\lambda^{-3}\alpha^{-2}$ moving at speed one throughout
the cell. Indeed the angular phase change is
$O(\lambda r_\alpha c^2\alpha^2)$ and one takes small fixed
multiples of the reciprocal frequency widths. This attains the
second line of (L23.3) for each measure and the short-time first
line. The center can keep all row factors away from zero.
In the manuscript's unit-scale Gaussian walk test put
$a=|s-s'|\ge C\alpha^{-2}$, $n=|\lfloor s\rfloor-\lfloor s'\rfloor|$.
On the fixed radial box the lost cosine contribution is bounded by
$C a\int_{\mathbb R^2}|\zeta'|^2e^{-(b')^2n|\zeta'|^2/2}d\zeta'
=O(a/((b')^2 n)^2)$. The Gaussian mass retained is at least
$c/((b')^2 n)$. Choose $b'$ large. The complementary range of
separations costs $O(1)$ after normalization of the constant
time test by $L_0^{-1/2}$, $L_0=\lambda d'$. Pairing gives
$c\log(L_0\alpha^2)-C$ for the expected squared adjoint norm.
All integrals are over finite time with bounded compact frequency
amplitude. One realization suffices.

**L23-02 (10)–(13).** For a flat cap of radius $\alpha$ and
$\operatorname{Lip}X\le1+\upsilon$, $0\le\upsilon\le1$, put
$w_0=\min(\upsilon,\alpha^2)$ and let $\mathscr K_{w_0}$ have kernel
$w_0/(1+\lambda w_0|t-s|)$ on $L^2(d\sigma)$. The sharp squared
cost for the scalar row, maximizing over paths and unit data, is
$$
 \asymp\lambda^3(\alpha^2m_\alpha+\|\mathscr K_{w_0}\|).           \tag{R14}
$$
The unrestricted cost takes $\upsilon=1$. The speed refinement uses
cap containment. A general mask is allowed in (L23.3).

Here is a check of the signed upper bound. Write
$a=\lambda|t-s|$, $R'=\lambda|X(t)-X(s)|$. Absorb the row factor
into the input on the annulus, extend to $e^{-r/2}$ and a smooth
angular cutoff on twice the cap. Let $B_1(z)$ be its squared
angular factor integrated in azimuth at displacement cosine $z$.
Away from $\sqrt{1-z^2}<\alpha/4$, its twice differentiated
integrand costs $C\alpha^{-4}$ on area $O(\alpha^2)$. At the
poles the circular mean in $y=\sqrt{1-z^2}$ is even with derivatives
through four of order $\alpha^{-j}$. In its second derivative
in $y^2$ the numerator $y B_{1,yy}-B_{1,y}$ vanishes to order
three, costing $C|y|^3\alpha^{-4}$. Thus
$|B_1'(\pm1)|+\int|B_1''|\lesssim\alpha^{-2}$ in $z$.
Two cosine integrations for $a>\alpha^{-2}$, $R'\ge a/2$ give
the boundary terms of (11) with
$H(z)=2z/(1+z^2)^2$, and error $C\alpha^{-2}(R')^{-2}$
in units of $\lambda^3$. Since $R'-a\le\upsilon a$,
the positive part costs
$C(\alpha^2(1+a\alpha^2)^{-2}+\upsilon/(1+\upsilon a))$.
For $R'<a/2$ use the radial transform $2(1-\mathrm i z)^{-3}$,
and for smaller $a$ use volume. On nonnegative tests the imaginary
part cancels and the negative real part may be discarded. Split
a complex test into four nonnegative components and sum the
adjoint images. This proves the upper bound when $\upsilon<\alpha^2$.
For the rest use (L23.2) directly. At full aperture with Lebesgue
time this also verifies eq:disp-speed.

For the lower bound the finite four-phase path of L23-02 has
$|Y'|\lesssim\eta\sqrt{w_0}$ and
$|\Delta Y|\lesssim\eta\min(a\sqrt{w_0},\sqrt a)$ by the geometric
sums on either side of $2^k=w_0a$. If $w_0a\ge1$ the single index
$1\le2^{-k}w_0a<2$ gives $\mathbb E|\Delta Y|^2\gtrsim\eta^2a$
since the mixed terms average to zero. With
$R'-a=|\Delta Y|^2/(R'+a)$ the positive sine transform at this
argument has expectation $\gtrsim\eta^2$ for small fixed $\eta$,
using a nonzero radial subprofile. For $a\ge\alpha^{-2}$, deleting
the complement of the cap costs
$C a^{-1}(1+a\alpha^2)^{-2}$ by three radial integrations since
$R'-a\lesssim\eta^2w_0a$. The opposite pole term costs $O(a^{-2})$.
For $a<\alpha^{-2}$ use the cap volume. Thus (12) follows, with
each negative kernel having either integral $\lesssim\alpha^2m_\alpha$.
Test on a nonnegative near-maximizer for $\mathscr K_{w_0}$,
take a single realization and use also the coherent cell lower
bound. This works even when $w_0=0$ by the cell test alone.
For Lebesgue time the additional norm is comparable to
$\lambda^{-1}\log(1+\lambda w_0d)$. On $N$ consecutive sampled
cells the unrestricted additional norm has order
$\alpha^2\log(1+N)$ by the constant test and row sums. Widely
spaced atoms can instead have bounded row sums at fixed $\alpha$,
so the simpler logarithmic upper bound is worst-case.

**Realization.** Since $\pi(\zeta)=\chi(\zeta)-\chi(2\zeta)$ is
one on $|\zeta|=1$, it is bounded below on a full subannulus.
Use that auxiliary plateau for the linear time slope, dividing
the selected input by $\pi(\xi/\lambda)$ there. The height
multiplier $\mathrm i/|\xi|$ gives the positive-sign gradient
column $(1,-\xi/|\xi|)$. Reality reflection exchanges the two
orthogonal columns. Either real component has $1/\sqrt2$ of the
complex initial gradient norm, and one retains at least half the
squared observed norm. For the TeX construction at fixed
$L_0=\lambda^{2/3}$, L13 eq:frame-series has support radius $nR_1$
and growth $2^{1-n}n^{-2}e^{nR_1 L_0}$ at degree $n$ up to the
initial factor. Scaling by $(a/a_1)^n$ gives a convergent majorant
at every fixed order for $a e^{R_1 L_0}<a_1/2$. The tail costs
$O_{L_0}(a^2)$ in $C H^{1+\gamma}$. Decrease $a$ at each fixed
$\lambda$ to make its unit-scale $L^2_sL^\infty_y$ error $O(a)$
and $a(1+L_0)\le1$. Rescaling height by $\lambda^{-1}$ at
$(\lambda t,\lambda x)$ gives $E\simeq a\lambda^\delta$ by the
initial annulus and the upper estimate. Thus eq:disp-real follows,
including the causal upper bound by speed $\le1+Ca$.
The revised prefactor $M\lesssim c'_0\lambda^{2/3}$ allows any
fixed $C_0>0$ at large $\lambda$.

**Stronger exact family in L23-02 (14)–(19).** Here
$\gamma=2/3$, $A_\lambda=\|q(0)\|_2=a_\lambda\lambda^{-5/3}$,
with arbitrary real compatible data in $[\lambda/2,2\lambda]$
and either face as initial time. Assume $0<a_\lambda\le a_*$,
$d_J=|J|$, $L_J^2=\log(1+\lambda d_J)$ and both $a_*$ and
$$
 \varepsilon_J=
 |p|a_\lambda\lambda^{1/3}\sqrt{d_J}\,L_J
       +a_\lambda^2\lambda^{-1/3}L_J^2
$$
small. The following verification uses only flat propagation
in the construction.

In the projected system $\partial_t z=\mathscr D z+\Pi_R\mathcal N(z)$,
the sharp ball projection $R\ge2\lambda$ can be dropped inside
the energy pairing, since $\mathcal N$ has only a time component
and the time entry of the symmetrizer is one with zero mixed entries.
The spatial block $-H_z^{ij}/H_z^{00}$ matches the off-diagonal
rows of L13 eq:frame-solved. With $Y=\|z\|_{H^8_\lambda}$,
$Z_1=\sum_{|\beta|\le4}\lambda^{-|\beta|}\|\partial_x^\beta z\|_\infty$,
$G_1=\lambda(|p|Z_1+Z_1^2)$, the $H_\lambda^7$ source norm costs
$C G_1Y$. Indeed $\langle D_x/\lambda\rangle$ is the scaled
inhomogeneous weight, and all commutator products through order
eight have total derivative count $\le9$ with a highest factor
of order at most eight and the rest at most four. The first
differential of a coefficient costs $O(|p|+|z|)$, higher ones
leave two additional factors. One extra spatial derivative costs
$\lambda$. Also $\|\Pi_R\mathcal N\|_\infty\lesssim\lambda^{3/2}G_1Y$
by Fourier Cauchy–Schwarz, enough for the differentiated symmetrizer
when $\lambda^{3/2}Y\ll1$. Thus the absolute energy rate is
$\lesssim G_1$ times the energy.

The linear data and every time-row source have just the two
acoustic modes off frequency zero. Fix the source time first,
then restrict the observation to the retarded times and use
Minkowski. The flat dyadic costs are
$\mu_l\sqrt{\log(1+\mu_l d_J)}(1+\mu_l/\lambda)^{-7}$ per unit
of the input quantity in L23-02 (17), including the ball by volume.
Above $\lambda$, $\log(1+\mu_l d_J)\le(\mu_l/\lambda)L_J^2$
leaves exponents $-3/2$ and $-5$ in the two sums in (17).
Below it, $1$ and $3/2$ suffice. The bootstrap
$\sup Y\le C_* A_\lambda$, $\|Z_1\|_{L^2_J}\le C_*\lambda L_J A_\lambda$
then gives $\int G_1\lesssim_{C_*}\varepsilon_J$ and
$\lambda^{3/2}Y\lesssim C_*a_\lambda\lambda^{-1/6}$.
Choose $C_*$ large before the thresholds. Energy and the retarded
estimate both improve strictly on every initial segment. This
closes the band ODE. For fixed $\lambda$ the discarded source in
$L^2$ tends to zero with $(1+R/\lambda)^{-7}$. The subtracted
equation has bounded coefficient difference cost on the $L^2$
difference by the other slope's first derivative. Higher energies
follow inductively since $\lfloor(m+1)/2\rfloor\le m-3$ at
$m\ge9$. Interpolation gives convergence at every finite order,
and the mixed rows recover $q=dF$ by time integration.

Thus $b_l(J)\lesssim\lambda A_\lambda(1+\mu_l/\lambda)^{-7}$
even for separate suprema. At every time the starting annulus
retains $L^2$ norm at least $A_\lambda/2$ by error
$C A_\lambda\varepsilon_J$ and unitary flat propagation.
Reconstruction by its neighbors yields $H_{2/3}(K')\simeq
c_j(K')\simeq a_\lambda$ for every positive-length subinterval.
Here $c_j=\lambda^{2/3}D_j$ with L19 eq:pr-blocks. The two
weighted sequence decays are $2^{-(j-l)/3}$ and $2^{-2(l-j)/3}$.

Apply (R14) to the projected source at fixed time before
restricting to later observations, also for atoms. The error
in the norm in (15) is at most
$C\lambda^2 A_\lambda\varepsilon_J
(m_1+\|\mathscr K_\upsilon\|)^{1/2}$. For a future causal
path on $\mathbf g_q$, set $\Delta_1=|p|Z_1+Z_1^2$ for $q$.
Then $|\dot X|\le1+C\Delta_1$ and $\lambda\int_J\Delta_1
\lesssim\varepsilon_J$. Project the velocity onto the unit ball
to get $X_0$ with $\lambda\sup|X-X_0|\lesssim\varepsilon_J$.
On $|\xi|\le2\lambda$ the sum of the norm factors from expanding
$e^{\mathrm i(X-X_0)\cdot\xi}$ is $\le e^{6\lambda\sup|X-X_0|}$,
uniformly for the restricted observations. This gives the
zero-allowance upper estimate. The coherent ray with speed
$1-C\Delta_1$ is causal by the metric estimate and
$\mathbf g_q(T,(1,\dot X))=-n$. It stays within phase error
$O(\varepsilon_J)$, preserving the cell lower bound. This proves
both suprema in (15), allowing different data.

For (19), $J=[0,1]$, $I=[0,\lambda^{-1/3}]$,
$a_\lambda=a_*\lambda^{-1/2}$ on any plane or fixed small
$a_\lambda$ at $p=0$ meet (14). The first absolute sum in (17)
gives $\mathcal J\lesssim M\lambda^2 L_J^2 A_\lambda^2$.
Hence $D^2+\mathcal V\lesssim a_\lambda^2(1+j)\lambda^{-1/3}$
at the stated cutoff. The unrestricted sample size after
$\lambda^{1/2}$ is $\asymp a_\lambda\lambda^{-1/6}\sqrt{1+j}$
on the maximizing examples, against $O(a_\lambda\lambda^{-1/6})$
for causal samples. This defeats the one-piece log-free bound
while $\mathcal I(J)/H_{2/3}(J)^2\lesssim(1+j)\lambda^{-1/3}$
tends to zero.

## Unrestricted forcing and the full row

**L23-02b (1)–(4) pass conditional on L23-01 (S1)–(S11).**
The family must include the indicated spatial tilt. At fixed
small $A_*>0$, replacing $2$ by $\theta\in[1/2,2]$ in (S2)
keeps $B_*$ in a compact positive interval. The lower bound
for $D$ follows from the first term of (S6), and the leading
anchor coefficient in (S5) depends on $A_*$ only. The majorants
through (S11) can therefore be taken uniformly after fixing
$A_*$ and taking $M$ large. At fixed $M$, the subtracted $L^2$
energy estimate and interpolation with higher bounds give
continuity in the data, hence in $\theta$. Time integration for
the height, the contraction (S4) and the coarse ray ODE with
its spatial inverse preserve continuity of finite jets.

At $(0,0,\mathbf e_1)$ freeze the velocity
$\widetilde w_0=w-\mathsf T^{-1}\mathsf Y$ of (S10).
The homogeneous label gradient of
$f_\circ=(\partial_t+\widetilde w_0\cdot\partial_x)\widetilde u$
vanishes there. Its value is zero by homogeneity. The tangent
Hessian is $-(\mathcal Z\mathsf T\partial_\eta\widetilde w)_{\rm tan}$
by differentiating the identity with variable velocity. By (S11)
this is $\operatorname{diag}(\theta-1,-1)+o(1)$, so the continuous
determinant changes sign and the other diagonal entry stays nonzero.
Choose that zero once, then fix all graph parameters including $M$
before sending $\lambda$ to infinity. We have $D>0$ and
$\mathcal V=\lambda D^2/M^2\to\infty$ since $d=1$.

Write $b_2$ along the kernel and $b_1$ in the other tangent direction.
Taylor bounds $|f_\circ|\lesssim_M b_1^2+|b_2|^3$. Put
$T_0=\lambda^{-3/4}$, $L_0=\lambda T_0$. At
$|b_1|\le c L_0^{-1/2}$, $|b_2|\le c L_0^{-1/3}$, the time
Taylor remainder costs $O_M(\lambda T_0^2)=o(1)$ in phase along
the center path. The area is $\asymp_M L_0^{-5/6}$, contradicting
(L23.1) at width $\lambda^{-1}$ for sufficiently small fixed $c$.
The three spatial covectors $p_i$ in the proposed box form a
basis by $(\partial_x Z_c)=\mathcal Z\mathsf T$ with the radial
label derivative supplied by Euler. For the spatial displacement
$X$ the linear angular terms cost $O(c^2)$ in phase, the angular
remainder at most
$C_M\lambda |X||b|^2\lesssim_M c^3 L_0^{-1/6}$.
Also $|X|\lesssim_M T_0$. Thus the lower bound holds throughout
the prescribed box of volume $\asymp_M\lambda^{-3}L_0^{5/6}$.

Restrict only the datum to that sector and a plateau subannulus
and remove the initial phase. Its normalized amplitude after
integration is $\gtrsim_M\lambda^{3/2}L_0^{-5/12}$.
Multiplying by $T_0^{1/p_t}$ and the $1/p_x$ power of the box
volume gives
$$
 \lambda^{2/p_t} L_0^{1/(6p_t)},\qquad
 \lambda L_0^{1/12}\quad\text{at }(p_t,p_x)=(2,\infty).          \tag{R15}
$$
A single time level suffices for the Lorentz lower bound.
With $d\sigma=\mathbf1_{[0,T_0]}dt$, $\alpha=1$ one has
$m_1=\lambda^{-1}$. This contradicts both bounds in (L23.3).
If the full kernel obeyed (L23.2), either integral on the center
path would cost $C\lambda^2\log(1+L_0)$, contradicting the
square of (R15). This proves failure for the full row without
any assumption on cancellation outside the sector.

**Further test with the same graph.** One can even take
$T_0=\lambda^{-1/4}$ in (R15) by following a moving center.
Near the event $\partial_x Z_c$ stays invertible. Solve
$\dot z=-(\partial_x Z_c)^{-1}\partial_t Z_c$ at
$(t,z(t),\mathbf e_1)$ from $z(0)=0$. Smoothness at fixed graph
gives this curve for all sufficiently small positive times. Along
it the value and first label derivative of the instantaneous
directional derivative of $\widetilde u$ at the pole vanish
identically. Its angular Hessian differs from the initial
rank-one matrix by $O_M(t)$. Thus the phase on the same angular
rectangle along this center costs
$$
 C_M L_0(b_1^2+|b_2|^3+T_0|b|^2)\lesssim_M c^2+c^3
$$
since $T_0 L_0^{1/3}=1$. At each time take the box in the
current spatial covector basis. The spatial Taylor remainder
is $O_M(\lambda |X|^2)=O_M(T_0)$ and the same angular estimate
on its linear part applies. The proof then gives the first
norm at least $c_M\lambda^{1+1/16}$. This is a test of the
corrected family restricted from its original anchor.

## First remaining implication

L22 eq:err-leak and eq:err-energy retain complementary energy
including low returns and the full comparison cost
$e^{C\mathcal I(I)}(D+\mathcal V)$ for the wave error, up to the
fixed lift constant. The signed principal identity uses
$H_q(du+c\,dh)=V-(Vh)U_q$ and $dc(V)=a_v^2\partial^2 A(V,V)$.
Neither (R11) nor (R13) reduces that operator forcing cost.
One-form transfer to the actual annular size $D_j$ is still needed
in the manuscript. In particular the sufficient endpoint formula
of L23-02 (20) on a general such graph at $\gamma=2/3$,
$\mathcal I(J)\le\eta$, remains
$$
 \sum_{I_i\in\mathcal P_j}\lambda
      \|P_j q\|_{L^2_{I_i}L^\infty_x}^2
 \ \stackrel{?}{\lesssim}\ c_j(J)^2 .
$$
The partition has disjoint interiors. Repeating independent
maximizers lacks a common Cauchy evolution. Conversely the
annular constructions give no general comparison through
many input scales. The discriminating test on (R11) is a
projected one-form estimate with its actual integrated forcing
and leakage on that grid. No claim on unrestricted endpoint
existence or uniqueness follows.

## Versions and locators

All hashes below are SHA-256 of file bytes from Get-FileHash.
I checked the parallel repair in
9554F773417CB5C0BA9B617E2EE7C3CC9E7764A63A7D5DDEDA37144C7C260E25
after the initial
FDA4BCD5CFEAD9DAB4DC7DF189A560B582D45A1CD5C3C8F611271064E4BCD1FB.
The final manuscript also handles finite Lorentz summation,
the slope test plateau and the cutoff prefactor explicitly.

| File | Locator | SHA-256 |
|---|---|---|
| [Card](L23.md) | (L23.1)–(L23.3) | D386656A3A2747B8631E50FF2455458596B83015554E427E18BB90224AF9B6E0 |
| [Conventions](../notes/notation.md) | Chart, signs and blocks | F19C3033D2F362B9DD81B9489F5E5B77D0E8E64FA827549015217BC0791E2A04 |
| [Manuscript](../tex/dispersion.tex) | Sections 1–3, both lemmas and tests | DB6E57711D97276F50FF4C98B9EA47C0125F8C8EE0EBEB9C845F0EA594E9F160 |
| [Cone](L23-01-cone.md) | (1)–(9), conditional use of (S1)–(S11) | E2A8E866EAA1601A5AD4E0E36C0B93314CD333FCDCFBEECB2F6E5CE8AEC13B11 |
| [Observation](L23-02-observation.md) | (1)–(19), open (20) | E8B7CED835BF18315B9C9DABAEE56A7967695D038658B473EC26ACA41EF8D722 |
| [Degenerate pole](L23-02b-degenerate.md) | (1)–(4) | 7EC9B5B3696594540C2394E75C9EF53E2723D8C77313827FBFB9FDEF332CAC7D |
| [L13](../tex/frame.tex) | eq:frame-solved, eq:frame-series | B24472725A0881AA1C5BD0E25167A0400D5E9CDD2A6EB4E1A7C5E852E38261B2 |
| [L19](../tex/propagation.tex) | eq:pr-blocks, eq:pr-sizes | 38C7D1A39BB5B5971AB2C8E8244C14A35410972E10B18C5E775C3041725C6CE3 |
| [L20](../tex/rays.tex) | eq:ray-coarse, eq:ray-integrals, eq:ray-label, eq:ray-mixed, eq:ray-c, eq:ray-lapse | 652A7846F05580817AA269D89D25210296B60042FC06CAA0D409F1F53003BD8B |
| [L21](../tex/fixedtime.tex) | eq:ft-jets, eq:ft-contraction, eq:ft-bounds | D1B68587F49DD3AEC027E6EE8476AD9C6C8780ADC6ED49E91015EC21BB69E88A |
| [L22](../tex/error.tex) | eq:err-phase through eq:err-leak, eq:err-wave, eq:err-energy | 8433DCA10741787CECD66EF1E2F485F2B4304E9AC38F384642802F1BB7B0D92B |
| [D3 grid](M0.D-04-result.md) | (5), grid recomputed in (R11) | 2986E4120AC776B34D6729B8DE0A9D3C29D99C26AA5A4946EF41D89C61368BEC |
| [Angular comparison](L5-04-result.md) | (1)–(5) | 4EC3D07D5F48ADDF0F710C78F711C70038A1075F0C848F88ED91D58C8862733D |
| [Endpoint question](M0.md) | B | BABAB7C2EDEA618521EAE644DB6D46A93ABD04D650B5F0E3CB2A8946C0C78368 |
| [Speed comparison](M0-03-result.md) | (1)–(9) | 10908E1049C2FFA4B6C1C4C31383948387CED3B97E0C810A44106DF319805256 |
