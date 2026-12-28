# L5-01 · Angular area for the corrected phase

24 December 2026 · [Card A](L5.md) · [Conventions](../notes/notation.md)
· [Coarse rays](L3-04-result.md) · [Fixed-time result](L4-04-result.md)

**Result.** Under the card hypotheses (L5.1) holds. The argument
through (A7) uses only the first unscaled label estimates and
transport. For the actual correction, (A11) below gives the same
area bound at **every** positive width if $M(|t-s|+|x-y|)\ge1$. This
additional calculation is independent of the proof at the required
widths.

## One interval and one sign at a time

Use the slice-preserving chart $C_p$ of the original graph,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$, renaming the
coordinates $(t,x)$. Take a given smooth exact graph, $q=dF\in
C(J,H^\infty)$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$. For closed $I\subset J$,
$0<d_I=|I|\le |J|\le1$, dyadic $\lambda\ge2$, $1\le M=2^k\le\lambda$,
set $a=\mathsf S_kF$, $v=da$, $h=F-a$ and
$$
\begin{aligned}
 A&=\sum_{l\ge0}\min(M,\mu_l)\|P_lq(t)\|_\infty,\qquad
 \mathcal J(U)=\int_U A^2/M\,dt,\quad \mathcal J=\mathcal J(I),\\
 P_M&=1+Md_I,\quad MP_M\le C_0\lambda,\qquad
 D=\sqrt{Md_I\mathcal J}\le\eta_0,\quad
 (\lambda/M)\mathcal J\le\eta_0,\quad \Delta=D+D^2 .
\end{aligned}                                                     \tag{A1}
$$
The aperture is $\min(1,(\lambda d_I)^{-1/2})$ and the transverse
radius is $\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim_{C_0}M^{-1}$.
Use positive component norms, $dt,dx$ and Euclidean area $d\omega$.
Constants and smallness thresholds depend only on $A_1,q_1,C_0$
and fixed cutoffs and label annuli, with profile dependence in the
kernel. They are uniform in the displayed ranges, endpoints, signs,
observation sets, truncations and higher graph norms.

Use sufficiently small $\varepsilon,\eta_0$ and the common $t_*\in\operatorname{int}I$ with
$d_I A(t_*)^2\le2M\mathcal J$ from averaging. For the homogeneous
phase $\mathcal U(t_*,x,\eta)=x\cdot\eta$ on $\mathbf g_v$ write
$V=H_vd\mathcal U$, $\mathcal C=(\ell+v)(V)$,
$W=V/V^0=(1,w)$. On $|\eta|=1$ write $u,c$ for the restrictions,
$V=L'_v$, $b_v^{-1}=-T_v(u)$, $L_v=b_vV=T_v+N_v$,
$W=n_v L_v$. This is the future branch, with flat value
$x\cdot\omega-(t-t_*)$. The coarse ambient null vector is
$(C_p^{-1}V,c)$. Pairing with a tangent of the exact graph gives
$du+c\,dh$. The corrected $\widetilde u=u+hc$ has the extra term
$h\,dc$ in its differential. No generator for $\widetilde u$ is
assumed null on $\mathbf g_q$.

For $t,s\in I$ write $[f]=f(t,x)-f(s,y)$, $\tau=|t-s|$,
$R=|x-y|$, $S_0=\tau+R$. Exchange the pairs if necessary so $t\ge s$.
We will estimate $f_0=[\widetilde u]$ on the sphere. In the actual
phase $\Phi_\epsilon=\epsilon|\xi|\widetilde u(t,x,\epsilon\xi/|\xi|)$,
the same-sign difference is $\epsilon|\xi|f_0$ after the
area-preserving relabelling $\omega=\epsilon\xi/|\xi|$.

## The segment and the rays

Put $\mu=E+\Delta$, $K=A(t_*)+M\mathcal J$. The choice $i=0$
in [L3-04, (1), (4)–(7)](L3-04-result.md) gives
$$
\begin{aligned}
 &M^2|h|+M|dh|\lesssim A\lesssim E M^{1-\delta},\qquad
 d_I K\le\sqrt2 D+D^2,\quad
 (A+P_M K)/M\lesssim E M^{-\delta}+\mathcal J+\Delta,\\
 &\|w-\omega\|_{C^1_\omega}\lesssim\mu,\qquad
 |\partial_x w|\lesssim A+K,\qquad
 \int_I(A+K)\,dt\lesssim\Delta .
\end{aligned}                                                     \tag{A2}
$$
All bounds here hold uniformly in space. In particular $|v|+|q|
\lesssim E$ gives $Q(p+C_p^T v),Q(p+C_p^T q)\ge q_1/2$ for small
$\varepsilon$. Use $S=(\mathbf D^v)^2\mathcal U$,
$U_v=H_v(\ell+v)$ and $a_v=Q(p+C_p^T v)^{-1/2}$. In
$d\mathcal C=S(U_v,\cdot)+a_v^2\partial^2a(V,\cdot)$ only $S,V$
depend on the label. Their first label derivatives cost respectively
$C P_M K$ and $C$. Thus $|d\mathcal C|+|\partial_\eta d\mathcal C|
\lesssim A+P_M K$ there. Also $\|c\|_{C^1_\omega}\lesssim1$.
It follows that
$$
 \|d(hc)\|_{C^1_\omega}
 \lesssim A/M+(A/M^2)(A+P_M K)\lesssim A/M .
$$
Using $P_M(A+K)$ throughout would require a bound on $d_I A(t)$
in the second term. For example, the scalar budgets permit a smooth
pulse of height $\alpha\sqrt M$ and width $1/M$ in $d_I=1$ for
$\lambda=L_0 M^2$ with $L_0$ a fixed sufficiently large dyadic
number. Then $D\lesssim\alpha$ and $(\lambda/M)\mathcal J\lesssim
L_0\alpha^2$ for small fixed $\alpha$.

For $\tau>0$ put
$$
 \alpha_{s,t}=\min\left(E M^{-\delta},
                \sqrt{\frac{\mathcal J([s,t])}{M\tau}}\right),
 \qquad \alpha_{s,s}=E M^{-\delta}.
$$
On the straight spacetime segment the spatial speed is $R/\tau$.
Integrate and use Cauchy–Schwarz on $[s,t]$, or use just the
spatial segment if $\tau=0$. This gives
$$
 |[h]|+\|[hc]\|_{C^1_\omega}\lesssim S_0 \alpha_{s,t},\qquad
 \|[hc]\|_{C^1_\omega}\lesssim \sqrt{\tau\mathcal J([s,t])/M}
                 \quad (R\le2\tau,\ \tau>0).                    \tag{A3}
$$

Let $Z=\partial_\eta\mathcal U$, $\mathcal Z=\partial_x Z$
with the label index first. Differentiating the Hamilton–Jacobi
equation at fixed spacetime point gives $WZ=0$. By L3-04 (6),
$\|\mathcal Z-I_3\|\lesssim\Delta$. Follow the forward coarse ray
$X_s=y$, $\dot X_l=w(l,X_l,\omega)$ from $s$ to $t$, with the
**same** phase launched at $t_*$. For a unit label tangent $e$,
$J_l=\partial_e X_l$ solves
$\dot J_l=(\partial_x w)J_l+\partial_e w$, $J_s=0$.
Integration using (A2) first yields $|J_l|\lesssim l-s$ and then
$|J_t-\tau e|\lesssim\mu\tau$. Integrating the velocity itself gives
$$
 X_t=y+\tau\omega+r(\omega),\quad \|r\|_{C^1_\omega}\lesssim\mu\tau,
 \qquad [Z]=B_0(x-X_t),\quad
 B_0=\int_0^1\mathcal Z(t,X_t+l(x-X_t),\omega)\,dl .              \tag{A4}
$$
The last identity uses transport and a spatial chord at $t$.
For each unit-speed meridian $\omega(\theta)$,
$[u]=\omega\cdot[Z]$ by homogeneity and
$\partial_\theta[u]=\omega'\cdot[Z]$ by differentiating at the
two fixed endpoints. No derivative of $B_0$ enters these identities.

## Angular calculation

Here is a formulation that also applies to the refinement below.
Put $G=[\partial_\eta(\mathcal U+h\mathcal C)]$ on the sphere.
Suppose
$$
 G=B_0\big(x-y-\tau\omega+\mathfrak r_0(\omega)\big)+\mathfrak r_1(\omega),\qquad
 \|B_0-I_3\|_\infty\le\sigma,\quad
 \|\mathfrak r_0\|_{C^1_\omega}\le\sigma S_0,\quad
 \|\mathfrak r_1\|_\infty\le a_0 S_0                           \tag{A5}
$$
for sufficiently small $\sigma,a_0$. Equations (A3)–(A4) give
this with $\mathfrak r_0=-r$, $\sigma=C\mu$ and $a_0=C\alpha_{s,t}$ since the
gradient of the degree-one extension on the sphere consists of
the spherical gradient and the value times $\omega$. We have
$f_0=\omega\cdot G$, $\partial_\theta f_0=\omega'\cdot G$.

Assume $S_0>0$, $0<\nu<c_0 S_0$ for an absolute small $c_0$.
For $R<\tau/2$, $f_0\le R-\tau+C(\sigma+a_0)S_0<-\nu$.
For $R\ge2\tau$ use polar coordinates about $(x-y)/R$, writing
$z=\omega\cdot(x-y)/R$. We have $f_0=Rz-\tau+O((\sigma+a_0)S_0)$.
The strip lies in $|z|<3/4$, where $|\partial_z\omega|\le2$
at fixed azimuth and $\partial_z f_0\ge R/2$ by (A5).
Thus its area is $O(\nu/S_0)$ using $d\omega=dz\,d\varphi$.
This includes equal times and reproduces the middle strip in
[L4-04, (3), (7)](L4-04-result.md).

For $\tau/2\le R<2\tau$ the map sending $\omega$ to the unit
direction of $x-y+\mathfrak r_0(\omega)$ has Lipschitz constant $C\sigma$
in chord distance. Indeed the denominator is at least $R/2$,
and angular distance is at most $\pi/2$ times chord distance.
Iteration converges to a unique fixed point $\omega_0$ by geometric
decay of successive distances. Write $x-y+\mathfrak r_0(\omega_0)=r_0\omega_0$
with $r_0\simeq S_0$, and $d_0=r_0-\tau$ of either sign.
Take $\omega(\theta)=\omega_0\cos\theta+e\sin\theta$ for any unit
$e\perp\omega_0$. Before multiplying by $B_0$, the vector in (A5)
is $r_0\omega_0-\tau\omega+O(\sigma S_0\theta)$ with norm
$O(|d_0|+S_0\theta)$. The two pairings therefore yield
$$
\begin{aligned}
 f_0&=r_0\cos\theta-\tau+O(\mathcal E),&
 \partial_\theta f_0&=-r_0\sin\theta+O(\mathcal E),\\
 \mathcal E&=\sigma(|d_0|+S_0\theta)+a_0 S_0 .
\end{aligned}                                                     \tag{A6}
$$
The strip avoids $\theta\ge2\pi/3$. On the strip
$|d_0|\lesssim\nu+S_0(\theta^2+\sigma\theta+a_0)$ by absorbing
the $C\sigma|d_0|$ term. Thus the derivative error on it is at most
$C S_0(\sigma\theta+\sigma\nu/S_0+a_0)$.
Remove the cap $\theta<C_*(\nu/S_0+a_0)$, costing area
$O((\nu/S_0)^2+a_0^2)$. Choose $C_*$ large and then
$c_0,\sigma,a_0$ sufficiently small. On the remaining strip
$\partial_\theta f_0\le-c S_0\sin\theta$ since $\sin\theta$
is comparable to $\theta$ up to $2\pi/3$.

In $z=1-\cos\theta$ the derivative is at most $-c S_0$ on the
retained strip. To see that its length per azimuth is at most
$2\nu/(c S_0)$, clamp $f_0$ to $[-\nu,\nu]$ on the retained
meridian up to $2\pi/3$. This absolutely continuous function has
derivative zero off the strip and at most $-c S_0$ in its interior.
The two boundary levels have measure zero since their derivatives
are strictly negative. Integrate the derivative, then integrate in
azimuth with $d\omega=dz\,d\varphi$. Allowing $\nu\ge c_0 S_0$
by the full area $4\pi$ proves
$$
 \left|\{|f_0|\le\nu\}\right|
 \lesssim\min\left(1,\frac{\nu}{S_0}
      +\mathbf1_{\tau/2\le R<2\tau}a_0^2\right).                \tag{A7}
$$
With $a_0=C\alpha_{s,t}$ on the indicated range,
$a_0^2\lesssim \mathcal J([s,t])/(M\tau)
\lesssim\eta_0/(\lambda S_0)$. This proves (L5.1), even for
$\nu\ge\mathcal J([s,t])/M$ with $\nu>0$. If $\lambda S_0\le1$
the requested estimate is immediate from $4\pi$. On the diagonal
$f_0=0$ and the area is exactly $4\pi$.

## Refinement using the actual vertical pairing

The following argument removes more of the excluded area. Set
$m_h=M\sup_{I,x}|h|$. From (A2),
$$
 m_h\lesssim E M^{-\delta},\qquad
 P_M m_h^2\lesssim E^2+\mathcal J+D^2 .                         \tag{A8}
$$
Indeed if $Md_I\ge1$, about any time take a subinterval of $I$
of length $1/M$ containing that time. Somewhere on it
$A\le M\sqrt{\mathcal J}$, and integration of $|\partial_t h|
\lesssim A/M$ over it gives $m_h\lesssim\sqrt{\mathcal J}$.
Then $P_M\mathcal J=\mathcal J+D^2$. Otherwise $P_M<2$.

At each endpoint write $U_v=(U_v^0,U_v^{\rm sp})$ and
$a_\omega=U_v^{\rm sp}-wU_v^0$. Because
$\mathcal C=U_v\cdot d\mathcal U$ and $\partial_t Z=-\mathcal Z w$,
$$
 \partial_\eta\mathcal C=\mathcal Z a_\omega,\qquad
 \|a_\omega\|_{C^1_\omega}\lesssim1,\qquad
 \|d a_\omega\|_{C^1_\omega}\lesssim A+P_M K\lesssim M(\mu+\mathcal J).
                                                                    \tag{A9}
$$
For the last bound differentiate $V$ using
$\partial_\alpha V=H_v S_{\alpha\cdot}-U_v\partial^2a(\partial_\alpha,V)$
from [L3-02, (R6)](L3-02-rays.md). A label derivative differentiates
only $S,V$ on the right. Divide by $V^0\simeq1$ for $w$, using
$|d U_v|\lesssim A$. These identities use only (1), (4)–(7) of
L3-04 with $i=0$.

Freeze a scalar $z$ with $|Mz|\le m_h$ and take the spatial
displacement $\zeta_z=z a_\omega$.
Define the vector remainder
$$
 \mathcal R(t,x,z,\omega)=Z(t,x,\omega)+\mathcal Z(t,x,\omega)\zeta_z
                          -Z(t,x+\zeta_z,\omega).
$$
This is the negative integral of
$(1-l)\partial_x^2 Z(t,x+l\zeta_z,\omega)[\zeta_z,\zeta_z]$ over $0\le l\le1$.
For vector functions write $\|f\|_*=\sup|f|+P_M^{-1}\sup|D_\omega f|$.
At fixed $z$,
$$
 \|\mathcal R\|_*\lesssim\Delta M z^2,\quad
 \|\partial_z\mathcal R\|_*\lesssim\Delta M|z|,\quad
 \|d_{t,x}\mathcal R\|_*\lesssim M^2z^2(\mu+\mathcal J).          \tag{A10}
$$
Here L3-04 (6) gives
$\|\partial_x^j\mathcal Z\|_*\lesssim_j M^j\Delta$ for $1\le j\le3$.
From $\partial_t\mathcal Z=-w\cdot\partial_x\mathcal Z-
\mathcal Z\partial_x w$ we get
$\|\partial_t\partial_x^j\mathcal Z\|_*\lesssim_j
M^{j+1}(\mu+\mathcal J)$ for $j=1,2$ using (A2) and (6).
These estimates include the extra spatial derivative when the
angular derivative hits the displaced point, at cost
$M|D_\omega\zeta_z|\lesssim m_h$. A derivative of $\zeta_z$ at fixed
$z$ costs $C|z|M(\mu+\mathcal J)$ by (A9).
For $\partial_z\mathcal R$ use the difference of the two
$\mathcal Z$ matrices applied to $a_\omega$. This proves (A10).

Use (A4) now at $x'=x+h(t,x)a_\omega(t,x)$ and
$y'=y+h(s,y)a_\omega(s,y)$, for each label separately. Write
$B'$ for its chord matrix and $r'$ for the ray error.
Then $\|B'-I_3\|_\infty\lesssim\Delta$,
$\|D_\omega B'\|_\infty\lesssim P_M\Delta$ and
$\|r'\|_{C^1_\omega}\lesssim(\mu+\mathcal J)\tau$.
In fact the ray variation starts at $D_\omega y'=O(m_h/M)$,
so its size is $O(m_h/M+\tau)$ by (A2). After subtracting this
initial derivative and the flat increment, the extra error is
at most $C(m_h/M)\tau\sup_I(A+K)\lesssim\mu\tau+C\mathcal J\tau$.
On the chord the argument derivative costs $O(m_h/M+\tau)$ as
well, and $M\tau\le P_M$, giving the matrix bound by (6).
Also $\|[h a_\omega]\|_{C^1_\omega}\lesssim(\mu+\mathcal J)S_0$
by (A3), (A8)–(A9).

For $h_t=h(t,x)$, $h_s=h(s,y)$ decompose the vector difference
of remainders into
$$
 F_1=\mathcal R(t,x,h_t)-\mathcal R(t,x,h_s),\qquad
 F_2=\mathcal R(t,x,h_s)-\mathcal R(s,y,h_s).
$$
The angle is suppressed. By (A10),
$\|F_1\|_*\lesssim\Delta m_h|[h]|$,
$\|F_2\|_*\lesssim S_0 m_h^2(\mu+\mathcal J)$.
Equation (A9) gives (A5) exactly with $B_0=B'$,
$\mathfrak r_0=[h a_\omega]-r'+(B')^{-1}F_2$ and $\mathfrak r_1=F_1$.
Indeed $\|(B')^{-1}\|_*\lesssim1$, and by (A8) the ordinary
$C^1_\omega$ norm of $(B')^{-1}F_2$ is
$O(S_0 P_M m_h^2(\mu+\mathcal J))$. This is small enough.
If $MS_0\ge1$ absorb $F_1$ too since
$P_M\|F_1\|_*\lesssim\Delta P_M m_h^2/M\ll S_0$.
The pairings with $G$ always use the original endpoints. This
argument only rewrites the vector after differentiation.
Consequently for $S_0>0$, $\nu>0$, (A7) improves to
$$
 |\{|f_0|\le\nu\}|
 \lesssim\min\left(1,\frac{\nu}{S_0}
 +\mathbf1_{\{\tau/2\le R<2\tau,\ MS_0<1\}}
    \Delta^2 m_h^2\frac{|[h]|^2}{S_0^2}\right).                 \tag{A11}
$$
Thus on the remaining pairs the width
$\nu\ge\Delta^2m_h^2\mathcal J([s,t])/M$ suffices by (A3).
The first unsupported step towards an unrestricted all-width proof
this way would be $P_M\Delta m_h |[h]|\ll S_0$ for $MS_0<1$.
Bound (A8) controls $P_M m_h^2$ but (A3) allows a different
size for the difference quotient.

## Tests, operator consequence and boundary

On a normalized affine graph, $h=0$ and $\mathcal C=\ell(|\eta|,\eta)$.
For $x-y=\tau\omega_0$, $\tau>0$, $f_0=-\tau(1-\omega\cdot\omega_0)$,
so the area equals $2\pi\nu/\tau$ up to $\nu=2\tau$.
For a local parallel profile $F=f(z)$, $z=x\cdot\omega_0-t$,
write $V_*=m^{-1}dz$, $\alpha=\ell(V_*)$. Multiplication gives
$\mathbf g_v(V_*,\cdot)=(1+\alpha a')dz$ and likewise with $f'$
on the exact graph. Hence $u=z+t_*$ at that label,
$V=V_* /(1+\alpha a')$, $c=\alpha/(1+\alpha a')$.
On the same pair $z$ agrees, $w=\omega_0$, $\mathcal Z=I_3$
there since this velocity is spatially constant at that label.
Both $[Z]$ and $[h\mathcal Z a_\omega]$ vanish. This checks
the tangency locally. Nonconstant profiles have infinite transverse
volume.

For an explicit **value-only** failure take $I=[0,1]$, $M=1$,
$A=\alpha\lambda^{-1/2}$ constant, with $\alpha>0$ fixed small.
These scalar budgets satisfy (A1) for large $\lambda$.
With $z=1-\omega\cdot\omega_0$ add $H=t z\chi_0(z/A)$ to the
flat phase, where $\chi_0$ is smooth, one on $[0,1]$ and zero
on $[2,\infty)$. This artificial homogeneous extension has
$|dH|\lesssim A$ and satisfies the segment value bound. Yet
$|D_\omega\partial_t H|\simeq\sqrt A$ at $z=A/2$, and for
$t=1,s=0,x-y=\omega_0$ the phase difference vanishes on area
$2\pi A\gg1/\lambda$. This tests a weakened implication only.
It is outside the graph correction class.

For the smooth radial input $\vartheta(\xi/\lambda)$ of L5.B,
write $\xi=\epsilon\lambda r\omega$, $d\xi=\lambda^3r^2\,dr\,d\omega$.
The rows of $(T_\epsilon,\lambda^{-1}\partial_{t,x}T_\epsilon)$
have amplitudes $\vartheta(r)(1,\mathrm i\epsilon r\,d\widetilde u)$
with $d\widetilde u$ uniformly bounded by (A2)–(A3) and L3-04 (10).
For any two rows take the first amplitude times the conjugate
second, times $r^2$. Its first two radial derivatives and value
are uniformly integrable on the fixed annulus. Integrating twice
in $r$ against $\exp(\mathrm i\epsilon\lambda r f_0)$ where
$\lambda|f_0|\ge1$ gives the bound $C_\vartheta(1+\lambda|f_0|)^{-2}$
including the complementary region by absolute values. Thus the
same-sign kernel relative to $dy$ is bounded by
$$
 C_\vartheta\lambda^3\sum_{j\ge0}2^{-2j}
       \min(1,2^j/(\lambda S_0))
 \lesssim_\vartheta\lambda^3/(1+\lambda S_0)                     \tag{A12}
$$
using (A7) on doubling widths and the full sphere on the diagonal.
The normalization $(2\pi)^{-3}$ is included in the constant.
A square partition of unity in input directions recombines under
this integral. All spatial outputs are present. Opposite signs at
$x=y$, $t+s=2t_*$ on a plane have zero paired phase and scalar
kernel $(2\pi)^{-3}\lambda^3\int|\vartheta(\zeta)|^2d\zeta$.

Only one interval is used. For
$\lambda\psi_f=\sum_\epsilon T_\epsilon f_\epsilon$ and
$\mathcal A_s f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(s)$,
[L4-04, (8)–(10)](L4-04-result.md) gives the inverse at any
trace time $s\in I$. With $\Pi_2$ the sharp two-row spatial data
band projection inside the plateau of the smooth input profile and
$d=(\lambda w_0,\mathrm i w_1)=\Pi_2 d$, it is
$$
 f=\mathcal A_s^*\Pi_2
       (\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2)^{-1}d,\qquad
 \Pi_2\mathcal A_s f=d,\qquad
 \bigg(\sum_\epsilon\|f_\epsilon\|_{L^2_\xi}^2\bigg)^{1/2}
       \lesssim_\vartheta\|d\|_{L^2_x}.
$$
Invert on $\operatorname{ran}\Pi_2$. The full energy leakage is
$O_\vartheta(E+\Delta)$ per unit of band data, including the ball.
The integrated $L^1_I L^2_x$ forcing cost is
$O_\vartheta(\Delta+\mathcal J+(\lambda/M)\mathcal J)$ per unit
of input. The same phase works on all observation subsets.
There are zero restarts and no products of inverse norms in (A12).
Neither a time sum for an actual slope nor the positive mass
improvement follows from this kernel calculation alone.

## Read-only inputs and comparisons

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L5.md) | Inputs, A–B | AF32E02D13A1 |
| [Notation](../notes/notation.md) | Plane chart, frames and spatial blocks | F19C3033D2F3 |
| [Rays](L3-02-rays.md) | (R3)–(R6), (R11) | FE54294C0B8B |
| [Phase](L3-04-result.md) | (1), (4)–(10), choice $i=0$ | 47582C77F0D3 |
| [Fixed time](L4-04-result.md) | (3), (7)–(10) | 490EEDC2A1A4 |
| [Parent optics](../../tex/optics.tex) | opt:sublevel, opt:segment, opt:rayincrement, opt:pairings, opt:meridian, opt:dispersive | E42C6EC3A7F5 |
| [Plane tests](../../work/A1-01-tests.md) | Exact plane, parallel and value-only checks | 21068FEAA507 |
