# L30-03 · Independent review of comparison on physical balls

26 December 2026 · [Card](L30.md) · [Manuscript](../tex/balls.tex)
· [Cones](L30-01-cones.md) · [Paths](L30-02-paths.md)

I derived the signed current, the two-plane comparison and the
extension from the statement and permitted modules before reading
these three drafts. I find no unsupported line in (L30.1) or
(L30.2). The pointwise approach to unequal data fails at (A4)
below. The subdivision avoids it.

| Statement | Review |
|---|---|
| Manuscript Lemma 1, Cones (C1)–(C7), Paths (1) | Supported on compact physical cones in either orientation. For unequal data (C7) keeps its graph-dependent exponential. |
| Manuscript Lemma 2, Paths (4), (8)–(10) | Supported. The sharp gradient coefficient in squared energy is three with subtraction of the surface mean. The volume mean suffices for Lemma 2. |
| Manuscript Lemma 3, Paths (2)–(3), (5)–(7) | Supported for both smallness hypotheses with one threshold, including changes of face and arbitrary radii. |
| Manuscript §5.1, Cones §§3–5, Paths §§1, 4, 6 | Supported, including the signed pulses for positive spatial tilt, the sharp speed, the time power and the failure of a fixed mesh for the specified collars. |

## 1. Two metrics and the moving face

Write $X=(\tau,z)$, $m=\operatorname{diag}(-1,1,1,1)$,
$P^{(i)}=d_X\phi^i$, $Q_i=1+m^{-1}(P^{(i)},P^{(i)})>0$,
$U_i=m^{-1}P^{(i)}$, $H_i=m^{-1}-U_i\otimes U_i/Q_i$,
$W=\phi^1-\phi^0$, $G=d_X W$. For the cone calculation take
two $C^2$ solutions through all faces with no hypotheses at infinity.
Directly expanding $\partial_\alpha(Q_i^{-1/2}U_i^\alpha)=0$
gives $H_i^{\alpha\beta}\partial_{\alpha\beta}\phi^i=0$.
For $\mathbf g=H_0^{-1}$, the Christoffel symbols are
$Q_0^{-1}U_0^\mu\partial_{\alpha\beta}\phi^0$ and have zero trace.
With $Y=m^{-1}G$ I obtain
$$
 \begin{aligned}
 \mathcal F=\square_{\mathbf g}W
   &=(H_0-H_1)^{\alpha\beta}\partial_{\alpha\beta}\phi^1,\\
 H_0-H_1
   &=\frac{Y\otimes U_1+U_0\otimes Y}{Q_1}
    -\frac{m^{-1}(P^{(0)}+P^{(1)},G)}{Q_0Q_1}U_0\otimes U_0 .
 \end{aligned}                                                     \tag{A1}
$$
Multiplying by the two metrics gives the inverse difference
in (C3). Thus $|\mathcal F|\lesssim (|P^{(0)}|+|P^{(1)}|)
|\partial^2\phi^1||G|$ with constants using the two slope maxima
and positive minima of $Q_i$ on the cone.

Put $P^{(0)}=(a,\xi)$, $D=\sqrt{1+|\xi|^2}$,
$\rho=\sqrt{Q_0}$, $n=\rho/D$, $\beta_{\rm sh}=a\xi/D^2$,
$T=-nH_0\,d\tau=(\partial_\tau-\beta_{\rm sh})/n$.
The slice metric $g=I+\xi\otimes\xi$ gives $d\mu_g=D\,dz$.
For $S=G\otimes G-\mathbf g H_0(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta T^\beta$,
$A=G(T)$ and $E=(A^2+|\nabla W|_g^2)/2$, the individual rows are
$$
 \begin{aligned}
 e=\rho\mathfrak j^0&=D E\simeq |G|^2,\qquad
 F=\rho\mathfrak j^{\rm sp}=-e\beta_{\rm sh}-\rho A\nabla W,\\
 \partial_\tau e+\partial_i F^i
   &=\rho\mathcal D
    =\rho\left(-A\mathcal F+A g(\nabla W,\nabla\log n)
                         +\sum_{i,j}S(e_i,e_j)k_{ij}\right).
 \end{aligned}                                                     \tag{A2}
$$
Indeed the curl vanishes in the L16 identity. In a spatial
orthonormal frame $S^{Ti}=-A G(e_i)$, $\mathbf D_T T=\nabla\log n$
by $T^\flat=-n\,d\tau$, and
$\mathbf g(\mathbf D_{e_i}T,e_j)=-k_{ij}$. This gives the two
displayed signs in $-S^{\alpha\beta}\mathbf D_\alpha T_\beta$.
The full derivative obeys
$|\mathbf D T|\lesssim |P^{(0)}||\partial^2\phi^0|$
by differentiating $T^\flat$ and retaining $n\mathbf\Gamma^0$.

Take $\epsilon=\pm1$, $\tau_h=\tau_0+\epsilon h$,
$r=|z-z_*|$, $0\le h\le d_*<R$ and $\omega=\partial_z r$
at $r=R-h$. Differentiation gives
$$
 \frac{d}{dh}\int_{B_{R-h}} e\,dz
  =\epsilon\int_{B_{R-h}}\rho\mathcal D\,dz
        -\int_{\partial B_{R-h}}(e+\epsilon\omega\cdot F)\,dS_z .
                                                                    \tag{A3}
$$
Here $dS_z$ is Euclidean. With $\kappa=|\nabla r|_g$,
$\lambda=(1-\epsilon\beta_{\rm sh}\cdot\omega)/n$,
the coordinate test is
$$
 (1-\epsilon\beta_{\rm sh}\cdot\omega)^2-n^2\kappa^2
   = (a-\epsilon\xi\cdot\omega)^2/D^2 .
$$
Since $|\beta_{\rm sh}|<1$ this proves $\lambda\ge\kappa>0$.
With $N=-\epsilon\nabla r/\kappa$, $L=T+N$, $\underline L=T-N$,
the outgoing density is $\rho(\lambda E+\kappa A G(N))$.
Completing squares yields the coefficients
$(\lambda+\kappa)/4,(\lambda-\kappa)/4,\lambda/2$ of (C6)
after dividing by $\rho$. Also $\rho\,dS_z=(n/\kappa)d\mu_\gamma$.
When $P^{(0)}(\partial_\tau-\epsilon\omega\cdot\partial_z)=0$,
the transversal square disappears and the factor on the remaining
squares is $n/2$ against $dh\,d\mu_\gamma$. On an optical region
$dv=-d\tau-\epsilon dr$, $L'=H_0dv$, $b=1/\kappa$, $L=bL'$.
No optical foliation is needed for (A3).

Write $\mathcal A(h)$ for the coefficient defined after (C5).
Then $|\rho\mathcal D|\le\mathcal A(h)e$.
Multiplying (A3) by the decreasing factor $\exp(-\int_0^h\mathcal A)$
gives all of (C7), including its integrated face term. Zero base
energy forces $G=0$ by continuity, and integrating $\partial_\tau W$
keeps the one constant on the connected base. For unequal data a
stronger pointwise step would need, for instance,
$$
 \int_0^{d_*}
  \underset{B_{R-h}\cap\{e>0\}}{\operatorname{ess\,sup}}
   \frac{(\epsilon\rho\mathcal D)_+}{e}(\tau_h,z)\,dh
       \stackrel{?}{\le} C(A_1,q_1) .                              \tag{A4}
$$
The next test disproves even this signed version, allowing fixed
profiles in the constant.

## 2. Exact tests of the current

For $p=B\,dz_1$, $U=1+B^2$ and $\ell_\epsilon=dz_2+\epsilon d\tau$,
the profile $p\cdot X+f(z_2+\epsilon\tau)$ has $Q=U$ and
$H_0\ell_\epsilon=m^{-1}\ell_\epsilon$. At $\omega=\mathbf e_2$
one finds $\lambda=\kappa=n=\sqrt{U/(U+(f')^2)}$. A second such
profile gives $G$ parallel to $\ell_\epsilon$, so the flux vanishes
even for $G(\underline L)\ne0$. Its raised vector annihilates
the phase and $n$, and contraction of $\mathbf\Gamma^0$ with it
vanishes. This checks (A2) with nonzero shift. For the opposite
profile $H_0(\ell_{-\epsilon},\ell_{-\epsilon})=-4(f')^2/U$,
which reproduces the last jet in Cones §3.

For the sharp speed take $B=A_1$, admissible whenever the family
is nonempty. For $0\le v_*<1$ the interval $(1,1+(1-v_*)/2)$ has
positive length. A nonzero smooth bump inside it has an open
subinterval where it and its derivative are both nonzero. Cutting
off both initial perturbation data outside $B_2$ with the cutoff
one on $B_2$ gives compatible compact data, small in either trace
norm after a scalar reduction at fixed $v_*,\gamma$. By L27 and
(A3) the resulting exact solution has the profile on $B_{3/2}$
at $\epsilon/2$. Its value and slope differ from the plane near
$(s-1/2)\mathbf e_2$ for $s$ in the chosen subinterval, inside
$B_{1-v_*/2}$. The initial value and slope differences vanish on
$B_1$. This defeats both smaller losses. Exchanging $z_1,z_2$
gives the manuscript example. At small $d_*$ a nonzero smooth
velocity on the half ball gives a height increment asymptotic
in $L^2$ there to $\epsilon d_*$ times that velocity. For admissible
pure time tilts the two ratios in Paths §4 follow from ball volumes.

**Signed pulses.** For $B=A_1>0$, $c_p=U^{-1/2}$ and
$\ell=dz_1+\epsilon c_p d\tau$ the identity
$Q(p+\zeta\ell)=(\sqrt U+B\zeta/\sqrt U)^2$ and
$H(p+\zeta\ell)(\ell,\ell)=0$ verify the exact wave in Cones §5
for small $|\zeta|$. Write $m_*$ for the number of pulses,
$\sigma=1/(2m_*)$, $s_i=(i-1)\sigma$ and $Z_i=10i\mathbf e_3$
for $1\le i\le m_*$. At $\tau_i=\epsilon s_i$
the cutoff pulse (C8) costs $C_k\delta\sigma^{3/2-k}$ in slope
$\dot H^k$, $k=0,1,2$. For bounds of that form with amplitude
$\Xi$, interpolation gives $C\Xi\sigma^{1/2-\gamma}$ in
$H^{1+\gamma}$. Before the polynomial weight the annular
$5/3$ blocks cost at most
$$
 C\Xi\sigma^{-1/6}\min\{(\mu_j\sigma)^{2/3},
                              (\mu_j\sigma)^{-1/3}\}
$$
from orders one and two. The ball uses order zero. Summing sixth
powers gives $Z\lesssim \Xi\sigma^{-1/6}\sqrt{1+|\log\sigma|}$.

Start each graph separately by L27 and return to zero. The three
integer estimates persist there by eq:sm-common in the fixed plane
chart. Agreement against the plane bounds each support by
$B(Z_i,5\sigma+s_i)$ up to its boundary. The radii are at most
three and the centers are ten apart. Hence one can sum the data
at zero with all three integer costs at $\Xi=\sqrt{m_*}\delta$
by disjointness. For the strict amplitude in (C8) this costs
$O(\eta\sqrt\Delta)$ in $H^{1+\gamma}$. At equality both norms
together cost $O(\eta)$. This justifies a new L27 solution from
the sum with fixed small $\eta$. The other graph's unit scale
velocities cost $O(\sqrt{m_*}a_*)$ in the same norms by the same
integer argument.

On $s_i\le h\le s_i+\sigma$ the point
$z=Z_i-c_p(h-s_i)\mathbf e_1$ lies strictly inside the balls of
radii $4-h$ and $4\sigma-(h-s_i)$ about $Z_i$, and inside the
ball of radius $12m_*-h$ about zero. Thus two applications of
agreement recover the indicated exact pulse and the affine first
graph there. With $a_*>0$ as in Cones, $Q_0=U-a_*^2$,
$G=-\epsilon a_*d\tau$, $\partial^2\phi^1=(\delta/\sigma)\ell^2$
where $\ell^2=\ell\otimes\ell$, and $\mathbf D T=0$. In particular
$$
 \begin{aligned}
 H_0(\ell,\ell)&=1-c_p^2-(B-a_*c_p)^2/Q_0
                   =(2Bc_p a_*-a_*^2)/Q_0,\\
 \frac{\epsilon\rho\mathcal D}{e}
   &=\frac{\epsilon(-G(T))\mathcal F}{E/n}
     =\frac{2n^2\mathcal F}{a_*}
     =\frac{2(2Bc_p-a_*)}{U}\frac{\delta}{\sigma}.
 \end{aligned}                                                      \tag{A5}
$$
The denominator is positive. Continuity suffices for the essential
supremum without a uniform neighborhood size. On the consecutive
pieces (A4) costs at least $c(B)m_*\delta$, diverging as
$m_*^{1-\gamma}$ at fixed positive gap and
$m_*^{1/3}/\sqrt{1+\log m_*}$ at equality, up to fixed factors.
At $B=0$ the Hessian supremum still diverges in time integral,
whereas (A5) loses its positive sign. This test leaves room for
the spatially integrated comparison.

Paths §1 also correctly separates $\mathbf D T$ from the coordinate
connection. Zero initial velocity gives $n=1$, $\beta_{\rm sh}=0$,
$k=0$, $\nabla\log n=0$ on that face. Nevertheless its initial
height perturbation gives
$\mathbf\Gamma^1_{11}(0,0)=b\delta\lambda/(1+b^2)$.
The slope $H^{7/4}$ cost is $O(\delta\lambda^{1/4})$.
Thus the stated family realizes the distinction on exact graphs.

## 3. Extension and its sharp cost

Take $V,w$ smooth through $\overline B_R$, centered at zero by
translation. For $v=V-\bar V_{B_R}$ the double integral formula
for the variance and Cauchy–Schwarz along segments give
$$
 \|v\|_{2,B_R}^2
 \le 2R^2 \int_0^1 \max(t,1-t)^{-3}\,dt\,\|\partial_z V\|_{2,B_R}^2
 =6R^2\|\partial_z V\|_{2,B_R}^2 .                                  \tag{A6}
$$
Indeed use the endpoint with the larger coefficient for the
change of variables, with convexity for its image. The coarser
constants in the drafts suffice. Reflection $r\mapsto 2R-r$
on $R<r<3R/2$ costs at most nine in volume and one in derivative.
The outside cutoff derivative costs $C/R$, canceled by (A6).
On a collar of width $\rho<R/4$ the actual and reflected values
differ by at most $2\rho\sup|\partial_z V|$. Thus blending to the
original and cutting off $w$ costs $O(R\sqrt{\rho})$ times the
local suprema as in Paths (4). Alternatively the squared value
difference is bounded by $2\rho\int_{R-\rho}^{R+\rho}
|\partial_s V|^2 ds$ on each radius. The factors $\rho^{-2}$
and $\rho^2$ then cancel after integrating in $r$ and
$r^2\simeq s^2$. This proves eq:ball-collar and (L30.2) for each
$\eta>0$ with a uniform numerical constant. The extension matches
on an open collar of the seam and preserves the gradient constraint.

**Optimal coefficient.** For the surface mean instead, a degree
$j\ge1$ harmonic trace $Y_j(\omega)$ has harmonic continuations
$(r/R)^jY_j$ inside and $(R/r)^{j+1}Y_j$ outside. Green's
identity gives energies $Rj\|Y_j\|_2^2$ and
$R(j+1)\|Y_j\|_2^2$ respectively, with sphere norms on the unit
sphere. The different degrees are orthogonal by their different
normal eigenvalues. The interior energy is minimal by testing
against zero-trace differences. This proves Paths (8) on sums.
The displayed Laplacian factor $2k(2j+2k+1)$ gives the polynomial
decomposition by induction. Compact smooth extension followed by
Gaussian approximation and Taylor expansion of its kernel on
the product of compact sets gives $C^1$ polynomial approximation,
so (8) applies to the original data.

For the exterior $E=(R/r)v(R^2/r,\omega)$ write $s=R^2/r$.
Then $\partial_r E=-(R/r^2)(v+s\partial_s v)$ and
$ds=-(R^2/r^2)dr$. Subtracting the interior energy leaves exactly
$\int_{\mathbb S^2}\int_0^R \partial_s(sv^2)\,ds\,d\omega$.
By (8) the exterior costs at most twice the interior. The far
cutoff derivative costs $O(RL_0^{-1/2}\|v\|_\infty)$ in $L^2$.
After fixing $L_0$ large, the matching values at $R$ and bounded
first derivatives give the same vanishing collar cost, with an
extra $R^{-1}\|v\|_\infty$ in the local coefficient. This proves
(9). For $V=b\cdot z$ the exterior minimum after any subtraction
is $2|b|^2|B_R|+4\pi R(c')^2$, with $c'$ the residual constant.
The boundary term at infinity against any compact competitor
decays as $O(r^{-1})$. Equality requires the unique minimizing
harmonic exterior, which has unbounded support for $b\ne0$.
Thus the squared coefficients three and one are optimal, the
latter already from retaining $w$ inside. A nonzero constant
without subtraction has the positive cost $4\pi R(c')^2$.

**Shrinking collar.** At $R=1$ the cutoff velocity has $H^1,H^2$
costs $O(|b|\rho^{-1/2})$, $O(|b|\rho^{-3/2})$. Interpolation
and the split at $\mu_j\simeq\rho^{-1}$ give the upper bounds in
(10) with powers $2/3,-1/3$ for the $5/3$ blocks relative to that
split. For the lower bounds take $y=5\rho\mathbf e_1$. On the
specified shell and cap the two translates have radii between
$1+1.5\rho$ and $1+8\rho$, and direction cosine above $0.9$.
The second difference therefore has norm at least
$c|b|\sqrt{\rho}$, also for the reflected $\partial_1 V_*$
whose two translated values divided by $b$ lie in $[-1,-0.62]$.
Its multiplier is bounded by $C\min(1,\rho^2|\xi|^2)$, hence by
$C\rho^s|\xi|^s$ for $s=1+\gamma$. For the weighted lower bound
the same multiplier costs at most
$$
 C Z(w_*)\sum_{j\ge0}\min(1,\rho^2\mu_j^2)
          \mu_j^{-5/3}(1+j)^{-1/2}
 \lesssim Z(w_*)\,\rho^{5/3}(1+\log(1/\rho))^{-1/2}.
$$
The sum decays geometrically with powers $1/3$ below and $5/3$
above the split, including the ball. This verifies (10) and
precludes holding this mesh fixed through the collar limit.

## 4. Changing faces and summing the path

Take compatible smooth perturbation slopes in $H^\infty$ at
zero, $|p^i|\le A_1$, $Q(p^i)\ge q_1>0$, $2/3\le\gamma\le3/4$.
Use $A_\gamma$ and $\varepsilon_\gamma$ of eq:ball-norm,
$\Delta=\gamma-2/3$, $A_\gamma(d_Xf^i(0))\le c\varepsilon_\gamma$
and any $a,\tau\in[-1,1]$. All norms below
use positive components and $dz,d\tau$ physically, $dx,dt$ in
the normalized chart. Fix the enlarged family with $q_1/2$.
In L27's chart centered at physical time $a$,
$$
 t=n_p(\tau-a),\quad x=D_p(z+\beta_p(\tau-a)),\quad
 q_{\rm t}=n_p^{-1}(\partial_\tau f-\beta_p\cdot\partial_z f),
 \quad q_{\rm sp}=D_p^{-T}\partial_z f .
$$
Here $D_p^2=I+p'\otimes p'$, $\beta_p=p_0D_p^{-2}p'$,
$n_p=\sqrt{Q(p)}/\det D_p\in[c_1,1]$. Both physical directions
of length one fit. The slice Jacobian is $\det D_p$, and
$\xi_z=D_p^T\xi_x$. Uniform bounds on the linear maps and their
inverses imply the two block comparisons by Plancherel and
triangle over $|j-l|\le C$, including the ball. The shift is a
spatial translation on each face. This preserves compatibility,
the two norm equivalences and the separate time suprema.

L27 Lemma 4 and L29 Lemma 1 thus give eq:ball-common at one
physical threshold $c_*\varepsilon_\gamma$. On each normalized
half L27 gives mass at most $C(c_*^2+c_*^6)$ after absorbing
chart factors, since $\Delta^{-3}(\sqrt\Delta)^6=1$ in the strict
case. At equality use L25 eq:cnt-prop with $\sigma=1/2$ and
initial face zero. Its $c_j$ dominates
$\mu_j^{5/3}\sup_t\|P_jq(t)\|_2$. Multiplying the squared estimate
by $1+j$ leaves convolution by $(1+|j-l|)2^{-|j-l|/4}$ on
$(1+l)\mu_l^{10/3}\|P_lq(0)\|_2^2$. Taking $\ell^3$ proves
the $Z$ bound. L29 eq:cmp-tail at $5/3$ and $k=2$ also gives
the two exponents $2/3,16/3$. The Sobolev part follows from L27
and the supremum bound from $\langle\xi\rangle^{-5/3}\in L^2$.
Thus eq:ball-room holds with one constant $C_0$.

Set $h_0=\sqrt{2q_1}$ and take $C_0c\le\min(c_*/2,h_0/4)$.
For plane distance $h\ge h_0$ the pointwise full slope distance
lies in $[h/2,3h/2]$, giving the volume ratio in Paths §2. The
two planes $(2,\pm2,0,0)$ have $Q=1$ and midpoint $Q=-3$,
so unconditional interpolation fails. For $h<h_0$ the quadratic
identity in eq:ball-segment gives $Q(p_\theta)\ge q_1-h^2/4$.
The physical interpolated trace relative to $p_\theta$ is the
convex combination of the two perturbations at $a$, with
$A_\gamma\le c_*\varepsilon_\gamma/2$. Every resulting graph
has $Q\ge3q_1/8$. Agreement on arbitrary balls identifies the
two endpoints with the original graphs on common times.

For $d=|\tau-a|\le1$, $R>d$, first fix an extension at $\eta>0$
of $V=W(a)$ modulo its mean and $w=\partial_\tau W(a)$. Put
$G_*=(w_*,\partial_z V_*)$. Take any finite integer
$J\ge\max(1,2A_\gamma(G_*)/(c_*\varepsilon_\gamma))$.
Add the extended data divided by $J$ on the current plane
$p_{i/J}$. The common-plane estimate applies, and the new trace
differs from the next physical trace on $B_R$ by the height
constant $-\bar V/J$ alone. By (A3) this holds on the entire
cone. Therefore the step in full slope on every shrinking ball
costs at most $C_*\|G_*\|_2/J$. The $J$ terms telescope before
$\eta\downarrow0$. Each use of L29 already includes its own
fixed-pair limit. There is no global norm of the difference of
two distinct affine slopes. For $1<d\le2$ use the original
graphs again at the midpoint with radius $R-d/2$, costing at
most two factors. Integrating the physical time derivative on
the fixed final ball proves the second line of (L30.1). This
includes both time orders, with $d=0$ immediate. No choice of
mesh, radius, higher norms, gap or additive constants enters
the final bound beyond the stated data hypotheses.

## 5. Boundary of the comparison

The inequalities pass to fixed-plane, locally $C_\tau L^2_z$
convergent slopes on each fixed ball by restriction and time
integration. This uses no height normalization for the increment.
For the next question in manuscript §5.2 a useful test goes
beyond a uniform bound on each graph. On a normalized half set
$\rho_*=2\gamma-1$, $h=|K|$, $X=\mathcal I(K)$ and use L25's
$c_j,z_j,X_j$ at $\sigma=1/2$. Its count and block bounds give
$$
 h^{-\rho_*}\sum_{j>J}X_j
 \lesssim\sum_{j>J}c_j^2+
           h^{(1-\rho_*)/3}\|\mathbf1_{j>J}z_j\|_{\ell^6}^2 .        \tag{A7}
$$
Indeed $\mu_j^{-\rho_*}\log(1+\mu_j h)\lesssim h^{\rho_*}$
for the constant count. The excess uses
$\|R\|_{3/2}\lesssim h^{1/3}X^{2/3}$ and $X\lesssim h^{\rho_*}$
from L27. Test uniform tails before taking the supremum over $K$.
The weighted kernel in L25 after eq:cnt-prop controls the second
tail from Cauchy traces at fixed $\gamma$, using $Z$ at equality.
For finitely many outputs Bernstein and L29 give the favorable
factor $h^{1-\rho_*}$ in the squared norm. An interval crossing
zero splits into two halves. This is a test for the smooth
approximation step only.

The first comparison left outside this review is Paths' question
for a uniformly timelike distributional competitor $\psi$ of
continuous $H^{1+\gamma}$ perturbation slope with the same limiting
small trace as smooth approximants $\phi_k$,
$$
 \sup_{0\le s\le d}
 \|d_X(\psi-\phi_k)(a+\epsilon s)\|_{L^2(B_{R-s})}
                  \stackrel{?}{\longrightarrow}0 .
$$
The Hessian budget used in (A3) is unavailable in that class.
Neither an arbitrary competitor, physical covering nor the
unweighted endpoint enters the smooth argument.

## Local versions reviewed

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L30.md) | (L30.1)–(L30.2), both tests | 810959CC36C1 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, frames, spatial blocks | F19C3033D2F3 |
| [Manuscript](../tex/balls.tex) | §§1–5, Lemmas 1–3, eq:ball-target through eq:ball-wave | 349BA2C1F077 |
| [Cones](L30-01-cones.md) | §§1–6, (C1)–(C10) | 7981D0076186 |
| [Paths](L30-02-paths.md) | §§1–6, (1)–(10), boundary question | 4DCED9FAABEC |
| [L16](../tex/current.tex) | eq:cur-current, eq:cur-div, eq:cur-speed, eq:cur-moving | 726E074326D3 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-opt, eq:cnt-block, eq:cnt-prop and subsequent weighted convolution | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | eq:sm-graph, eq:sm-chart, eq:sm-data, Lemma 4, eq:sm-small, eq:sm-common | CF0679C22C1B |
| [L29](../tex/comparison.tex) | eq:cmp-chart, eq:cmp-small, eq:cmp-energy, eq:cmp-weight, eq:cmp-tail, §4 physical transfer | 55FF8359763C |
| [L29 orders](L29-02-orders.md) | §3, full-half mass test before §4, comparison for (A7) only | FFE5C92D2806 |
