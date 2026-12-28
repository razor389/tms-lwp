# L5-04 · Dispersion and observation on one interval

24 December 2026 · [Card](L5.md) · [Conventions](../notes/notation.md)
· [Angular calculation](L5-01-angular.md) · [Operator calculation](L5-02-observation.md)
· [Fresh audit](L5-03-audit.md)

## Scope

The estimates (L5.1)–(L5.3) hold, including at $\gamma=2/3$.
There is also a bound for a restricted set of directions and an
arbitrary finite positive observation measure, given in (7) below.

Keep the physical foliation, with $y=C_pX$ renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$ and $\ell=C_p^{-T}p$. On a given
smooth exact minimal graph let $q=dF\in C(J,H^\infty)$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$. Take closed $I\subseteq J$ of length
$0<d_I\le |J|\le1$, dyadic $\lambda\ge2$, $1\le M=\mu_k\le\lambda$,
$a=\mathsf S_k F$, $v=da$, $h=F-a$. Assume
$$
 \begin{gathered}
 A(t)=\sum_{l\ge0}\min(M,\mu_l)\|P_lq(t)\|_\infty,\quad
 \mathcal J(K)=\int_K A^2/M\,dt,\quad \mathcal J=\mathcal J(I),
 \quad P_M=1+Md_I,\\
 MP_M\le C_0\lambda,\qquad
 D=\sqrt{Md_I\mathcal J}\le\eta_0,\qquad
 (\lambda/M)\mathcal J\le\eta_0 .
 \end{gathered}                                                   \tag{1}
$$
Use small $\varepsilon,\eta_0$ and one interior $t_*$ with
$d_I A(t_*)^2\le2M\mathcal J$ for all signs and times. The packet
aperture $\min(1,(\lambda d_I)^{-1/2})$ has transverse radius
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim M^{-1}$.
Use $dt,dx$, unitary Fourier transform and positive norms. Constants
and thresholds can depend on $A_1,q_1,C_0$, the fixed cutoffs and
annuli. Norm constants also allow the specified exponents. They are
uniform on (1), including unbounded $\lambda/M$, both time faces,
signs, higher graph norms, truncations and observation sets.

Use the homogeneous $\mathcal U$ of [L3-04](L3-04-result.md) on
$\mathbf g_v$ with initial value $x\cdot\eta$ at $t_*$. On the
unit sphere set
$$
 u=\mathcal U(t,x,\omega),\quad
 V=L'_v=H_vdu,\quad b_v^{-1}=-T_v(u),\quad
 b_vV=L_v=T_v+N_v,\quad c=(\ell+v)(V),\quad
 \widetilde u=u+hc .
$$
Here $T_v=n_v^{-1}(\partial_t-\beta_v)$, $n_v=1+O(E)$,
$\beta_v=O(E)$, $b_v^{-1}=1+O(E+D)$. Use $W=V/V^0=(1,w)$ in
graph time. The corrected phase in the Fourier integral is
$\epsilon|\xi|\widetilde u(t,x,\epsilon\xi/|\xi|)$.
The ray estimates below use only the coarse null field.

## Correction and ray separation

Write $\Delta_0=D+D^2$, $\sigma_0=E+\Delta_0$,
$K_*=A(t_*)+M\mathcal J$. By L3-04, (1), (4), (6)–(7),
$$
 \begin{aligned}
 M\|dh\|_\infty+M^2\|h\|_\infty&\lesssim A\lesssim EM^{1-\delta},
 & P_M K_*/M&\lesssim EM^{-\delta}+\mathcal J+\Delta_0,\\
 \|w-\omega\|_{L^\infty_x C^1_\omega}&\lesssim\sigma_0,
 &\int_I\|\partial_x w\|_\infty dt&\lesssim\Delta_0,\\
 Z&=\partial_\eta\mathcal U|_{\eta=\omega},\qquad
 (\partial_t+w\cdot\partial_x)Z=0,
 &\|\partial_x Z-I_3\|_\infty&\lesssim\Delta_0 .
 \end{aligned}                                                    \tag{2}
$$
In fact $P_M K_*/M=K_*/M+d_I K_*$ and $d_I K_*\le\sqrt2D+D^2$.
The first unscaled angular derivative of $dc$ costs
$O(P_M K_*+A)$, since the term with $\partial^2a$ differentiates
only $V$ in the label and the coarse Hessian costs $K_*$ before
angular differentiation. With $\|c\|_{L^\infty_x C^1_\omega}\lesssim1$
this gives
$$
 \|d(hc)\|_{L^\infty_x C^1_\omega}
   \lesssim A/M+(A/M^2)(P_M K_*+A)\lesssim A/M .
$$
Replacing $A$ by $P_M A$ in the last parenthesis would introduce
$d_I A(t)$ without a uniform bound in (1).

By symmetry take $s\le t$, $\tau=t-s$, $R=|x-y|$, $S_0=\tau+R>0$.
Write $\Delta$ for the difference from $(s,y)$ to $(t,x)$.
Integrate along the straight segment with parameter in $[0,1]$.
Cauchy–Schwarz in graph time gives
$$
 \|\Delta(hc)\|_{C^1_\omega}\lesssim S_0 e_{st},\qquad
 e_{st}=\min\left(EM^{-\delta},
          \sqrt{\mathcal J([s,t])/(M\tau)}\right) .               \tag{3}
$$
Omit the second entry at equal times. In particular if $R\simeq\tau>0$
this is $O(\sqrt{\tau\mathcal J([s,t])/M})$.

Let $X_l(\omega)$ solve $\dot X_l=w(l,X_l,\omega)$, $X_t=x$.
For any unit tangent $e$ to the label sphere the derivative
$J_l=\partial_e X_l$ satisfies
$\dot J_l=\partial_xw J_l+\partial_e w$, $J_t=0$.
Thus $|J_l|\lesssim t-l$ by Gronwall. Inserting this into the
integral for $J_s+\tau e$, (2) gives a bound $C\sigma_0\tau$.
The value estimate uses just $w-\omega$. Hence
$$
 \begin{aligned}
 X_s&=x-\tau\omega+r(\omega),\qquad
 \|r\|_{C^1_\omega}\lesssim\sigma_0\tau,\\
 \Delta Z&=(I_3+B)(X_s-y),\qquad \|B\|\lesssim\Delta_0,\\
 \Delta u&=\omega\cdot\Delta Z,\qquad
 \partial_\theta\Delta u=\omega'(\theta)\cdot\Delta Z .          \tag{4}
 \end{aligned}
$$
Use transport and average $\partial_x Z$ on the spatial segment
from $y$ to $X_s$ at time $s$. The value pairing is Euler's identity.
The derivative pairing differentiates $\mathcal U$ at the two
fixed events along a unit-speed meridian. It avoids any angular
derivative of the average matrix.

## Angular sublevels

Put $f=\Delta\widetilde u$. We claim the stronger estimate for
every $\nu>0$,
$$
 |\{|f|\le\nu\}|\lesssim
 \min\left(1,\frac{\nu}{S_0}+
        \mathbf1_{\{\tau/2\le R<2\tau\}} e_{st}^2\right),        \tag{5}
$$
using surface area on $\mathbb S^2$. Take $\nu/S_0$ small since the
sphere has finite area. Equations (3)–(4) give
$f=(x-y)\cdot\omega-\tau+O(\sigma_0 S_0)$. This excludes $R<\tau/2$.

For $R\ge\tau/2$ set $P(\omega)=x-y+r(\omega)$.
Its length is comparable to $R\simeq S_0$. Normalizing $P$ gives a
contraction of the sphere in chord distance since the Lipschitz
constant is $O(\sigma_0\tau/R)$, using the bound of geodesic distance
by $\pi/2$ times chord distance. Let $e$ be the fixed pole and
$P(e)=r_0e$, $r_0=R+O(\sigma_0\tau)$. On each meridian from $e$ write
$\omega=\cos\theta\,e+\sin\theta\,e_\perp$, $0\le\theta\le\pi$.
Then
$$
 Q_*=X_s-y=r_0e-\tau\omega+O(\sigma_0\tau\theta).
$$
The value $f=r_0\cos\theta-\tau+O(\sigma_0 S_0)$ excludes
$\theta\ge2\pi/3$ on the strip. If $R\ge2\tau$ it also excludes
$\theta\le\pi/6$, including when $s=t$. There
$\partial_\theta f=-r_0\sin\theta+O(\sigma_0 S_0)$ is strictly
negative on the strip for small $\sigma_0$.

If $\tau/2\le R<2\tau$, use the normal and tangential parts of
$Q_*$ relative to $\omega$. On the strip,
$$
 |\omega\cdot Q_*|\le\nu+C S_0 e_{st}+C\Delta_0 |Q_*|,\qquad
 |Q_*-(\omega\cdot Q_*)\omega|\lesssim S_0\theta .
$$
Absorb to get $|Q_*|\lesssim\nu+S_0(e_{st}+\theta)$.
Thus on this same strip
$$
 |\partial_\theta f+r_0\sin\theta|
 \lesssim S_0(\sigma_0\theta+\Delta_0\nu/S_0+e_{st}).
$$
No sign of $r_0-\tau$ was used. Remove the cap
$\theta<C_*(\nu/S_0+e_{st})$ for a sufficiently large fixed $C_*$.
Its area is $O((\nu/S_0)^2+e_{st}^2)$.
Since $\sin\theta\gtrsim\theta$ up to $2\pi/3$, on the retained
strip in both cases $-\partial_\theta f\gtrsim S_0\sin\theta$.

To integrate, clip $f$ to $[-\nu,\nu]$ on each remaining meridian
interval. Its negative derivative almost everywhere is
$-\mathbf1_{\{|f|<\nu\}}\partial_\theta f$. The two level sets
have zero length there by the strict derivative inequality away
from poles. Thus integrating the strip with weight $\sin\theta$
costs at most $C\nu/S_0$ by the endpoint difference of the clipped
function, without a global monotonicity assumption. Integrate over
azimuth and add the removed cap to obtain (5). Near the cone
$e_{st}^2\lesssim\eta_0/(\lambda S_0)$ by (1). This proves (L5.1)
at every required width, including $\nu=1/\lambda$. For $S_0=0$
the difference vanishes and one uses the whole sphere.

## Kernel and observation measures

Let $T_\epsilon$ and $\psi_f$ be as in [L5.B](L5.md), using the smooth
real radial input $\vartheta$. Write $R_\epsilon=(T_\epsilon,
\lambda^{-1}\partial_{t,x}T_\epsilon)$. For $0<\alpha\le1$ restrict
the input to a measurable angular set of area at most $4\pi\alpha^2$,
with an indicator or an angular multiplier of modulus at most one.
The full input corresponds to $\alpha=1$. Write $\mathcal T$ for
any one row so restricted. For two such rows of the **same** sign,
possibly different, the kernel relative to $dy$ satisfies
$$
 |K_{\mathcal T(t)\mathcal T'(s)^*}(x,y)|
 \lesssim_\vartheta
  \lambda^3\min(\alpha^2,(1+\lambda S_0)^{-1}).                  \tag{6}
$$
Indeed put $\xi=\epsilon\lambda\rho\omega$ so the measure is
$\lambda^3\rho^2d\rho\,d\omega$. After differentiation the row
factors are $1,\mathrm i\epsilon\rho\,d\widetilde u$ with common
$\vartheta(\rho)$. Take their product with the second conjugated.
The two radial derivatives including the density are bounded on a
fixed compact subinterval of $(0,\infty)$ by (2) and the bound on
$d(hc)$. The angular masks are independent of radius. Integrate
against $e^{\mathrm i\epsilon\lambda\rho f}$ twice by parts for
$\lambda|f|>1$, otherwise bound by volume. Besides the angular area,
the resulting angular integral is bounded by
$\sum_{n\ge0}C2^{-2n}\min(1,2^n/(\lambda S_0))$ by (L5.1) at
successive doublings. This gives (6) also at $\lambda S_0\le1$
by volume. Time reversal exchanges rows and conjugates the kernel.
A partition with angular squares summing to one sums inside the
integral before taking absolute values. No spatial output is cut off.

For a finite nonzero positive Borel measure $\sigma$ on $I$ put
$r_\alpha=(\lambda\alpha^2)^{-1}$,
$m_\alpha=\sup_a\sigma(I\cap[a,a+r_\alpha])$, $m_T=\sigma(I)$.
Then for $2<p_t<\infty$, $1/p_t+1/p_x=1/2$, and a single input $g$,
$$
 \begin{aligned}
 \|\mathcal T g\|_{L^2(d\sigma)L^\infty_x}
 &\lesssim_\vartheta \lambda^{3/2}
   \big(\alpha^2m_\alpha\log(1+m_T/m_\alpha)\big)^{1/2}\|g\|_2,\\
 \|\mathcal T g\|_{L^{p_t,2}(d\sigma)L^{p_x}_x}
 &\lesssim_{\vartheta,p_t}
   (\lambda^3\alpha^2 m_\alpha)^{1/p_t}\|g\|_2 .
 \end{aligned}                                                    \tag{7}
$$
Use the Lorentz norm of the spatial norm in time, with squared
dyadic expression $\sum_j 2^{2j}\sigma\{H>2^j\}^{2/p_t}$ for
a scalar observable $H\ge0$. This controls ordinary $L^{p_t}$
by dyadic layering and $\ell^2\subset\ell^{p_t}$. The measure
$\sigma$ affects observation only, never the graph budgets.

Put $k(h)=(1+|h|/r_\alpha)^{-1}$. The right side of (6) is bounded by
$C\lambda^3\alpha^2 k(t-s)$. For any Borel $E'\subset I$ the level
set $k(t-s)>u$, $0<u<1$, meets $E'$ in mass at most
$\min(\sigma(E'),C m_\alpha/u)$ by a cover with intervals of
length $r_\alpha$. Integrating the distribution gives
$$
 \begin{aligned}
 \int_I k(t-s)\,d\sigma(s)&\lesssim m_\alpha\log(1+m_T/m_\alpha),\\
 \int_{E'} k(t-s)^\beta d\sigma(s)&\lesssim_\beta
      m_\alpha^\beta\sigma(E')^{1-\beta},\qquad 0<\beta<1 .
 \end{aligned}                                                    \tag{8}
$$
For the latter split at $m_\alpha/\sigma(E')$ if below one.
To prove the first estimate in (7), sample $\mathcal T g$ along
any finite-valued measurable path. The squared adjoint norm on a
time test is the quadratic form with kernel (6) evaluated there,
by Fubini using finite measure and compact frequency support.
Schur and (8) bound it. At each time select the first maximizing
point in an increasing sequence of finite sets whose union is
dense. Spatial continuity by Fourier domination and monotone
convergence give the full supremum.

For the second line take $\beta=2/p_t$. At fixed times the operator
$\mathcal T(t)\mathcal T(s)^*$ on $L^2_x$ has norm $O(1)$ by
[L4-04, (2), (8)](L4-04-result.md) and angular input restriction.
Its $L^1_x\to L^\infty_x$ norm is bounded by (6). Thus its
$L^{p_x'}\to L^{p_x}$ norm is at most
$C(\lambda^3\alpha^2 k(t-s))^\beta$. To see this directly, pair
on two simple, compactly supported tests of unit $L^{p_x'}$ norm.
Use bilinear pairing and replace each $a$ by
$(a/|a|)|a|^{p_x'(1+z)/2}$ off its zeros. Divide the resulting
analytic scalar by $M_2^{1-z}M_1^z$ for positive endpoint bounds.
The norms on $\operatorname{Re}z=0,1$ are one in $L^2,L^1$
respectively. Apply the maximum principle in the strip with factor
$e^{\kappa(z^2-1)}$, $\kappa\downarrow0$, then set $z=\beta$.

Put $H(t)=\|\mathcal T(t)g\|_{p_x}$. It is bounded and measurable
by the pointwise annular bound, L4 and restriction to spatial balls.
Choose norming tests in $L^{p_x'}$ of norm at most one with real
pairing at least $H(t)/2$, by measurable selection from a countable
dense set of compact simple tests. Put $E_j=\{H>2^j\}$,
$m_j=\sigma(E_j)$ and for a finite collection of positive masses set
$$
 S=\sum_j 2^{2j}m_j^\beta,\qquad
 G(t)=\sum_j 2^j m_j^{\beta-1}\mathbf1_{E_j}(t).
$$
Multiply the norming tests by $G$. Their pairing with $\mathcal T g$
integrates to at least $S/2$. Estimate by the adjoint squared, first
for simple space-time tests, then by density in $L^1(d\sigma)L^{p_x'}$
using the fixed-time $L^2_\xi\to L^{p_x}_x$ bounds. By symmetry,
interpolation and (8) applied to $E_l$,
$$
 S^2\lesssim_\beta \|g\|_2^2(\lambda^3\alpha^2 m_\alpha)^\beta
       \sum_{j\ge l}2^{j+l}m_j^{\beta-1}m_l^{\beta-1}
                             m_j m_l^{1-\beta}
 \lesssim \|g\|_2^2(\lambda^3\alpha^2 m_\alpha)^\beta S .
$$
This proves (7) by exhaustion, including measures with atoms.

## Consequences and tests

For $d\sigma=\mathbf1_{I'}dt$, $d=|I'|>0$, take
$m_\alpha\le\min(d,r_\alpha)$ in (7), using monotonicity of
$m\log(1+d/m)$. Equivalently one may bound it by
$r_\alpha\log(1+d/r_\alpha)$. Thus the two costs per input norm are
$$
 C_\vartheta\lambda\sqrt{\log(1+\lambda\alpha^2 d)},\qquad
 C_{\vartheta,p_t}\lambda^{2/p_t}
                    \min(1,(\lambda\alpha^2 d)^{1/p_t}).         \tag{9}
$$
Zero measure gives zero. Taking $\alpha=1$, $p_t=3$ in the second,
then summing the five rows and the two signs by the triangle
inequality and $\sum_\epsilon\|f_\epsilon\|_2\le\sqrt2\|f\|_2$
proves (L5.3). In particular no covering of $I'$ by consecutive
subintervals of total comparable diameter is needed.
For sampling, choose one point per closed time cell of length
$\lambda^{-1}$ on a uniform grid meeting $I$. Counting multiplicity,
$m_1\le3$ for the sum of unit masses. The second estimate of (7)
bounds the $\ell^{p_t}$ sum of the cell suprema of the spatial
$L^{p_x}$ norms by $C\lambda^{3/p_t}\|g\|_2$. Choose points
approaching their suprema for the row under test.

On a plane the phase is $x\cdot\xi-\epsilon(t-t_*)|\xi|$.
For the scalar row at $R=\tau>0$, angular integration gives kernel
$$
 \frac{\lambda^2}{4\pi^2\mathrm i\epsilon\tau}
 \int_0^\infty \rho\vartheta(\rho)^2
        (1-e^{-2\mathrm i\epsilon\lambda\tau\rho})\,d\rho
$$
when $t>s$. Its order for $\lambda\tau$ large is sharp by radial
integration by parts. Opposite signs at $t+s=2t_*$ and $x=y$
give the nonoscillatory integral of $\vartheta^2$ times
$(2\pi)^{-3}\lambda^3$ in rescaled Cartesian variables. Thus a
cross-sign time decay estimate fails, even with $M=1$ and fixed
$d_I$ as $\lambda\to\infty$.

For a full time interval of length $d$ on the plane, a normalized
constant input on a subannulus of the plateau and a cap of angular
radius $c\min(\alpha,(\lambda d)^{-1/2})=:\theta$ gives the
second power in (9). Modulate to start at the left face. Within
longitudinal distance $c'/\lambda$ and transverse distance
$c'/(\lambda\theta)$ of the center ray the phase varies by at most
$C(\lambda d\theta^2+c')$. Hence the modulus is bounded below by
$c''\lambda^{3/2}\theta$ on volume comparable to
$\lambda^{-3}\theta^{-2}$ at each time. The $L^{p_t}L^{p_x}$ size
is at least a constant times $(d\lambda^3\theta^2)^{1/p_t}$.
For the first power, [M0-02, (R2)](M0-02-audit.md) with unrestricted
sampling supplies the matching lower bound inside a cap of aperture
$\alpha$. Use a fixed dilation to place its radial interval in the
plateau. At angular aperture one a single fixed cap suffices.
The comparison-wave result is a worst-case observation estimate.
The real slope examples in [M0-01, (B2)](M0-01-slope.md) and the
causal tests in M0-02, (R8), have additional data conditions.

For a local parallel profile $F=f_0(z)$, $z=x\cdot\omega_0-t$,
$a=a_0(z)$, $V_0=m^{-1}dz$, the direction $\omega_0$ gives
$u=z+t_*$ and $V=V_0/(1+\ell(V_0)a_0')$. Thus $u+hc$ depends
only on $z$ and has zero signed defects. This direction alone
gives no angular measure estimate. A nonconstant profile of this
form has infinite transverse volume.

## First remaining implication

The comparison wave uses a scalar input. To control the positive
mass one still needs an annular estimate for the actual Codazzi
columns, including input localization, low output and errors of
the transfer. Neither (7) nor the gradient comparison of L4-02
(B10) provides this by itself. There is no summation across a
changing family of phases in the proof above.

## Inputs and comparisons

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L5.md) | A–C | AF32E02D13A1 |
| [Notation](../notes/notation.md) | Chart, signs and spatial blocks | F19C3033D2F3 |
| [Coarse rays](L3-04-result.md) | (1), (4)–(10), parallel limit | 47582C77F0D3 |
| [Fixed-time operator](L4-04-result.md) | (1)–(2), (8)–(10) | 490EEDC2A1A4 |
| [Data and forcing](L4-02-error.md) | (B4)–(B10) | 340891FE77CE |
| [Exact observation test](M0-01-slope.md) | (B2)–(B8) | B243BBADBE83 |
| [Cap and speed tests](M0-02-audit.md) | (R2)–(R4), (R8) | 3EA64DD3DFEB |
| [Parent optics](../../tex/optics.tex) | opt:segment, opt:rayincrement, opt:pairings, opt:meridian, opt:dispersive, opt:interpolation | E42C6EC3A7F5 |
| [Two-dimensional dispersion](../../tms-2d/tex/dispersion.tex) | eq:observation, eq:timelevel, eq:selection, eq:sampling | A19DC47DA15D |
