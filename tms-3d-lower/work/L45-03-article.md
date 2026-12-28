# Independent review of §6, Propagation from one time slice

26 December 2026

**Verdict.** I find the estimates in §6 supported under their stated
smooth graph hypotheses. I found no unsupported mathematical inference in
the section. The range of the averaging scale is important at lines 315–317.
I give a precise test and a minor wording suggestion below. There is no
estimate of the spacetime mass by the data in this verdict.

I read the statements first, derived the differentiated projection,
normalization, localized energy and flat comparison independently, then
checked the printed proofs. Mathematical inputs were the article at the
digests below, the shared macros and elementary analysis. Line references
without a filename are in propagation.tex. There is no
external theorem used in this review.

## Hypotheses and dependencies

Fix $|p|\le A_1$, $Q_p\ge q_1>0$ and the constant chart preserving the
graph slices in geometry.tex 34–78. Take a smooth exact graph on any
closed $J$ with $0<|J|\le1$, $q=dF\in C(J,H^\infty)$ and
$E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le\varepsilon$,
$2/3\le\gamma\le3/4$. Write $\delta_p=(|p|+E)E$,
$B^2=\sum_l\mu_l\|q_l(t)\|_\infty^2$ and
$\mathcal I(q,I)=\int_I B^2dt$. All norms of arrays use positive
component lengths and $dx$, with the geometric measures displayed
separately. Either face $t_*$ is allowed. All spatial frequencies include
the ball. For the weighted conclusions take $0<\omega_j\le1$ with
$\omega_j/\omega_l\le2^{\nu_+(j-l)_++\nu_-(l-j)_+}$ and
$\kappa=\min(1-\gamma-\nu_+,\gamma-\nu_-)>0$, $\nu_\pm\ge0$.
The smallness needed to absorb the error depends on $\kappa$. The
constants otherwise use $A_1,q_1$ and fixed profiles. The order change
allows dependence on the new order.

The block convention is theorem.tex 28–47. The actual inputs beyond
the equation are as follows.

* geometry.tex 80–115, 154–217, 248–354 give the normal decomposition,
  the solved time row and the full connection bounds, including the
  true time derivative at a spatial cutoff.
* energy.tex 12–44, 48–79, 100–119, 122–165 give the energy increment
  with coefficient one, Codazzi sources and the distinction between
  frame entries and one-forms.
* sources.tex 68–78, 121–189, 292–359 and 364–424 give the cutoff
  sums, scalar system, increment estimates, displacement bounds and
  the weighted convolution. In particular the translated source uses
  the time integral at fixed displacement.
* reconstruction.tex 11–44, 48–58, 162–215 and 219–246 give the
  comparisons on intervals and single slices with constants uniform
  up to the closed weight range. These use spatial coefficient estimates
  on one slice. They do not require propagation.

## Claim-by-claim disposition

| Lines | Claim | Verdict |
|---|---|---|
| 47–175 | Projected chord and simultaneous derivative | Supported for every $j\ge0$, including $a>\lvert J\rvert$. |
| 177–304 | Kernel support, graph volume normalization and frame commutator | Supported for $j\ge1$, $a\le\lvert J\rvert$. |
| 306–379 | Local averaged column equation and energy | Supported in the same range, with the enlarged interval $I'$. |
| 381–481 | Flat comparison | Supported for either stated spatial operator, all $j$, either time order. |
| 483–543 | Flat tests, annulus and midpoint | Supported on the averaging scales, including the two transverse modes. |
| 31–37, 545–587 | Bound before partition | Supported with no smallness of the mass and no gap loss on the data. |
| 38–45, 589–618 | Propagation | Supported for sufficiently small $\varepsilon$ depending also on $\kappa$. |
| 620–647 | Centered envelope and change of order | Supported for the centered weights and every fixed $0<\sigma<1$. |

## Projected chord

For $v=s_j(y)$ use the ambient tangent columns
$\mathcal B_l=\mathcal E_{s_l}e^{(l)}$ and
$\mathcal B=\mathcal E_q e$. With $\Delta\mathcal X$ the actual
immersion chord, pair with a single tangent column. For fixed $d$
and no sum on $d$,
$$
 a\theta_j^d=m^{dd}\bar m(\mathcal B_{j,d}(y),\Delta\mathcal X).
$$
Indeed $\Delta\mathcal X=\mathcal E_v h+Z\epsilon_F$, and the two
components of $Z$ are $\mathcal E_v U_v$ and $a_v\nu_v$.
Consequently $|a\theta_j-h|\lesssim\delta_p|h|$ by the proximity
of the frame to the identity and $|\epsilon_F|\lesssim E|h|$.
Differentiation at both endpoints gives two scalar products, with
$(\partial_{e_c(y)}\mathcal B_{j,d},\Delta\mathcal X)$ and
$(\mathcal B_{j,d},\mathcal B_c(y')-\mathcal B_c(y))$. In particular
the tangent vectors in the second pair use the full slopes.

Put $a=\mu_j^{-1}$, $m_I=\mathcal I(q,[t,t']_*)$ and
$S=\sqrt a(B(t)+B(t'))+\sqrt{m_I}$. For $|h|\le C_0 a$, move
spatially at $t$ and then vertically in coordinate time at $x'$.
On the first part the total variation of $s_j$ is at most
$C\sqrt a B(t)$ by $\|\partial s_j\|_\infty\lesssim a^{-1/2}B$.
On the second it is bounded by $C\sqrt{|\tau|/a}\sqrt{m_I}$.
The path integral of $B^2$ costs $C S^2$. The tail obeys
$\sum_{l>j}d_l\le\sqrt a B$ by Cauchy–Schwarz, so its path integral
costs $C(a^{3/2}B(t)+\sqrt{a|\tau|m_I})$. These estimates yield
$|\epsilon_F|\lesssim a S$ even when $|\tau|\ll a$ or $\tau=0$.

The tangential component of $\partial\mathcal B_{j,d}$ costs $CB^2$.
Its normal component is $a_v\nu_v(\partial s_j)(e_d^{(j)})$,
which pairs with the normal height $a_v\epsilon_F$. The first
scalar product therefore costs $C(a B(t)^2+\sqrt a B(t)S)$.
For the second, first use $\mathcal B_j$ at both endpoints.
The fixed test column pairs with the varying normal at cost
$C|s_j-v|\le CS$. Integrating gives $C S^2$.

For the discarded tails let $V_l=\mathcal E_{s_l}Y_l$,
$\eta_l=q_l^T Y_{l-1}$. The projection formula gives
$V_l-V_{l-1}=a_{s_l}\nu_{s_l}\eta_l$. The spacelike square removed
from the Gram matrix is $a_{s_l}^2\eta_l^T\eta_l$, so the change
of the normalizing matrix costs $C d_l^2$. At either endpoint the
test column pairs with $\nu_{s_l}$ at cost
$C(S+\sum_{k>j}d_k)\lesssim S$. Hence the sum costs
$C\sum_{l>j}(S d_l+d_l^2)\lesssim S^2$ there. Dividing by $a$
gives exactly lines 63–67. No antisymmetric connection term was
dropped and no smoothed graph was assumed minimal.

## Kernel, density and local energy

The profiles leave fixed margins between $|\theta|\le\sqrt{17}/16$
and $1/3$, and between $1/32\le\iota\theta^0\le1/16$ and the two
boundary values $1/64,1/8$. For small $\varepsilon$ these margins
survive the chord perturbation. Given $\theta$ in a profile support,
the inverse equation $h=ae_*\theta-U_v\epsilon_F(y,y+h)$ is a
contraction with derivative norm $O(\delta_p)$ on the corresponding
closed displacement region. This region is inside the slab in its
input time variable, even at the midpoint with $a=|J|$. The same
Lipschitz bound gives injectivity for any two points of the slab.

Write $\xi=q(y')-v$, $D_*=I+U_v\otimes\xi$ and
$d=1+\xi(U_v)$. Then $\det D_*=d>1/2$ and
$\det e_*^{-1}=\varrho_v$. Thus the pullback of
$dV_{\mathbf g}=n\,dt'\,d\mu_g=\varrho(y')dt'\,dx'$ has density
$a^4\varrho(y')/(\varrho_v d)$ in $\theta$. An independent
calculation of the ratio follows by expanding $Q$ in physical
coordinates. Write $P=P(v)$ and $r'=C_p^T\xi$. Then
$$
 \frac{Q(P+r')}{Q(P)}
 =1+2\xi(U_v)+a_v^2m^{-1}(r',r')
 =d^2+a_v^2 H_v(\xi,\xi).
$$
Here $U_v=C_p m^{-1}P/Q(P)$ by the physical inverse formula.
This verifies the signed square in lines 257–271, including
negative $H_v(\xi,\xi)$. The positive Jacobian differs from $1$
after removal of $a^4$ by $O(|\xi|^2)$. Use $|\xi|\lesssim E$
or $|\xi|^2\lesssim a(B(t)^2+B(t')^2+A_a(t))$. The $B(t')^2$
term integrated against $a^{-4}dt'dx'$ costs $C A_a(t)$ before
its factor $a$. This proves both normalization bounds and
$\mathcal N_0\ge1/2$.

For scalar inputs integration by parts at $y'$ gives the kernel
$(e_c^y+e_c^{y'})\mathcal K+(\operatorname{div}_{\mathbf g} e_c)(y')\mathcal K$.
The sign is positive since the differentiating input is subtracted.
The divergence is the trace of the full $\mathbf D e_c$ and costs
$C B(t')^2$. Integrate the same expression for $Z_i$ to differentiate
$\mathcal N_i$. The $y'$ terms together integrate to zero, with
support strictly away from both time faces. This gives
$|e_c\alpha|\lesssim B(t)^2+A_a(t)$. The term
$-(e_c\alpha)Z_0$ has the required size. Both commutator and
normalized kernel kill constants in graph volume. The difference
$\varrho(y')\mathcal K-a^{-4}K^\iota(h/a)$ kills constants in
coordinate volume and is $O(\delta_p a^{-4})$ by the chord bound.

For a closed $I\subseteq J^\iota$ of positive length, $I'=I+\iota[0,a/8]$, use
$D=\mathfrak D_j(I')$. At fixed $h$ on the support,
$I\subseteq I'\cap(I'-\tau)$. Also
$$
 \int_I A_a(t)\,dt
 = a^{-1}\int_0^{a/8}\!\int_I B(t+\iota s)^2\,dt\,ds
 \le \tfrac18\mathcal I(q,I').
$$
The two endpoint squares each cost at most $\mathcal I(q,I')$.
Subtract the value at $y$ in each zero-mean integral. Apply the
uniform field difference $C D$ to both kernels and the commutator.
For the scalar source use $\int_I\|\delta_h\mathcal S(t)\|_2dt
\lesssim\mathcal I(q,I')D$, taking $\rho_*=1$ in sources.tex
138–141. Minkowski in $h$ costs $O(a^4)$ against $a^{-4}$
after these bounds. This accounts for the mixed norm at lines
353–357 without a moving displacement inside the source integral.

For instance the scalar divergence of the averaged entries is
$$
 m^{cd}e_c V_{db}
 =\mathcal T(m^{cd}e_c w_{db})+m^{cd}[e_c,\mathcal T]w_{db}.
$$
The curl has the two commutators with opposite signs. Restoring
the coframe subtracts $m^{cd}\widetilde G_b(\mathbf D_{e_c}e_d)$
and $\widetilde G_b([e_c,e_d])$, respectively. Both cost
$C B(t)^2D$ in $L^2_x$, including mixed time slots. The resulting
array satisfies the local smoothness, finite trace and source
hypotheses of energy.tex 27–44. The face density there is
$2S(T,e_0)d\mu_g$, whose difference from $|V|^2dx$ costs
$O(\delta_p)|\widetilde G|^2dx$. Apply the norm increment in
both directions to this single array. This gives the difference
of norms in lines 324–326 with coefficient one.

**Scope clarification.** At lines 315–317 one could repeat “For
$j\ge1$ and $a\le |J|$ as above”. The existing definition at
179–184 already restricts these operators. Without that restriction,
even the plane $q=0$ on $J=[0,a/100]$ has $\mathcal N_0=0$ at the
left face and $J^++[0,a/8]\nsubseteq J$. Lines 550–555 correctly
use the short comparison on those scales.

## Residual and the two time directions

An independent way to check the size in lines 408–415 is to use
the scalar trace with a minus sign and the three $(0,i)$ curl
rows. At a flat frame their left side is $(\partial_t-\mathsf D)w$.
The time matrix for a nearby frame is $I+O(\delta_p)$, so solving
for $\partial_t w$ gives
$$
 (\partial_t-\mathsf D)w=\sum_i R_i\partial_i w+R_0 w,\qquad
 \sum_i(\|R_i\|_\infty+\|\partial_xR_i\|_3)+\|R_0\|_3
 \lesssim\delta_p .
$$
Indeed $R_i$ are smooth functions of $e$ vanishing at the identity.
The scalar source coefficients are bounded by $C|\mathbf D e|$,
whose $L^3$ norm is bounded by
$C(\|\partial e\|_3+(|p|+E)\|\partial q\|_3)$.
Take $U_l=\Delta_l w$ from sources.tex 163–188. Its $L^2$ norm
and $\mu_l^{-1}\|\partial_x U_l\|_2$ cost $C b_l(J)$. For
$l\le j$ apply $H^1\subset L^6$ to the term with $R_0$.
For $l>j$ use $\partial_i(R_i U_l)-(\partial_iR_i)U_l$,
the $L^1$ norm $O(\mu_j)$ of the differentiated kernel and
the $L^{3/2}$ norm $O(\mu_j)$ of the kernel acting on $L^{6/5}$.
This yields $C\delta_p\min(\mu_j,\mu_l)b_l(J)$ in either case.
The argument works for $P_0$ and for the nonannular $\psi_a$.

The printed argument is independently consistent. With
$W^0_{00}=\operatorname{div}_x q_{\rm sp}$, its mixed entries
are $\partial_iq_{\rm t}$ and its spatial block is
$\partial_iq_k^{\rm sp}$. Applying $\partial_t-\mathsf D$ kills
the diagonal blocks by closedness. The upper mixed entries are
$\partial_k\partial_t q_{\rm t}-\Delta_x q_k^{\rm sp}$ and the
lower are $\partial_i(\partial_t q_{\rm t}-\operatorname{div}_x q_{\rm sp})$.
Spatial closedness identifies these as the two copies of the
gradient in lines 425–431. The constant multiplier is $a_0$.
Both coefficient differences have first derivative cost
$C\delta_p$ in $L^3$ since $dH_q$ and $da_q$ cost $C(|p|+E)$
and $\|\partial e\|_3\lesssim\delta_p$. For high inputs the
identity at lines 466–469 puts a spatial derivative on the output
even when $\alpha=0$ and uses only one time derivative of $q_l$.
The sum is $\delta_p\mu_j\mathfrak D_j(J)$ up to a uniform constant.
Unitarity then gives the factor $|t-s|$ in either order.

Evenness of $\psi$ and the positive Jacobian $a\,ds$ in both
time substitutions give the tests at lines 485–500. The real
symmetric matrix $A(\xi)$ has eigenvalues $|\xi|,-|\xi|,0,0$.
On these spaces the scalar factors of the test are
$p_*(a\xi)$ times $Z_*(\iota a|\xi|),Z_*(-\iota a|\xi|),1,1$.
The Fourier convolution factor with the unitary transform is
the unnormalized integral used for $p_*$. Reversing $\iota$
preserves every modulus. For $1/2\le a|\xi|\le2$ the spatial
phase has size at most $1/2$ and the time phase at most $1/8$,
giving the two stated cosine lower bounds. This tests every
component on the annulus, without assuming curl-free data.
At the midpoint the common flat norm joins the two energy
increments. Equality of the two graph averages is unnecessary.
For the ball or $a>|J|$, $\mu_j|J|\le1$ and the direct unitary
comparison gives lines 556–559, including $j=0$ when $|J|=1$.

## Summation and endpoint tests

Flat data can enter from every block. For $l\le j$ the two
vanishing powers of $p_*$ give $2^{-2(j-l)}$, including the
input ball. For $l>j$ integration by parts gives $2^{-2(l-j)}$.
The weighted exponents become $1+\eta_+$ and $2+\eta_-$,
respectively, where $\eta_+=1-\gamma-\nu_+$ and
$\eta_-=\gamma-\nu_-$. The initial sum is uniformly bounded
by $C W_{\gamma,\omega}(\{t_*\})\lesssim E_{\gamma,\omega}(t_*)$
by the single-slice reconstruction. The error
matrix has exponents $\eta_+,\eta_-$, so its convolution costs
$C/\kappa$. Both sums follow the individual frequency suprema.

Reconstruction controls the missing ball of $q$ by its starting
trace and $W_{\gamma,\omega}$. On each piece of mass at most
$\kappa/(4C_0)$ the error in lines 593–595 has coefficient at
most $1/2$ once $(A_1+\varepsilon)\varepsilon\le\kappa/(4C_0)$.
The common partition can start at either end. With
$N\le1+4C_0\mathcal I(q,J)/\kappa$, iteration costs at most
$\sum_{d=1}^N(2C_0)^d$ times the initial norm. This dominates
the sum of piece norms and is bounded by
$C\exp(C\mathcal I(q,J)/\kappa)$. Zero mass uses one piece.
The comparison on each piece defines its own averages there.

For the center $j$ choose $\nu_\pm=1/8$ as in sources.tex
377–379. The initial norm is exactly $C_j$ from introduction.tex
97–104. The center has weight one, and the same convolution
controls its displacement term. For $\sigma\le\gamma$ the new
power is obtained directly. For $\sigma>\gamma$ the rescaled
weights in lines 642–644 increase to $2^{(\sigma-\gamma)l}$
for every $l$. In both cases the gap is at least
$\min(\sigma,1-\sigma,1/4)$ independently of the truncation.
Monotone convergence of the squared sequences yields the
claimed order change, preserving the time supremum at every
index.

I used the following additional tests to look for failures.

* The affine background $q=0$ allows a nonzero physical shift.
  In the chart $\theta_j=h/a$, $\mathcal N_0=1$ and the frame
  commutators vanish on the stated averaging scales.
* For a local algebra test take $u=x^1-t$ and
  $q=f'(u)du$. The formula for $Q$ above at
  $v=0$ gives $Q(P(q))=Q_p(1+q(U_0))^2>0$ for small amplitude.
  The metric formula at lines 267–270 gives
  $H_q(du,du)=0$, hence the exact graph equation.
  Every cutoff is collinear with $du$ and
  $H_v(\xi,\xi)=0$, so the volume correction vanishes even on a
  tilt. Taking $f'(u)=\epsilon\cos(\mu_j u)$, $y=0$,
  $h=(0,a,0,0)$ gives $\partial s_j(y)=0$. Only block $j$
  contributes, so the projection formula and its quadratic
  normalizer give the frame change
  $-\epsilon(\cos 1-1)\ell^\sharp\otimes du+O(\epsilon^2)$.
  Omitting $U_v\epsilon_F$ from the chord would leave a term of
  size $\epsilon/a$ for a fixed nonzero tilt in the time column.
  The projected chord cancels it. This planar wave has infinite
  spatial $L^2$ norm and serves only to test the algebra.
* A pulse $\epsilon^{-1}\chi(t/\epsilon)g(x)$ of fixed $L^1_tL^2_x$
  mass has uniformly bounded integrated differences at every
  fixed shift. Placing the supremum over time shifts inside
  the integral can cost order $a/\epsilon$ for $\epsilon\ll a$,
  taking $\chi(0)=1$ and the pulse in the interior. Distinct
  blocks peaking on disjoint intervals likewise give a factor
  $\sqrt N$ between the separate suprema and the largest slice
  for $N$ unit weighted entries. Neither exchange occurs here.
* For $\eta_-=0$ take $\omega_j=2^{-\gamma j}$ and one unit
  input at $l=L$. The weighted displacement output is one
  for all $0\le j\le L$. For $\eta_+=0$ take
  $\omega_j=2^{(1-\gamma)(\min(j,L)-L)}$ and
  $v_0=2^{(1-\gamma)L}$ alone. Again all $L+1$ weighted outputs
  are one for unit input norm. These are obstructions to extending
  the convolution to closed gaps. They give no counterexample
  to the stated positive-gap result.

The first separate obligation for a data-only bound is to
control $\mathcal I(q,J)$ itself. The introduction at lines
212–215 explicitly leaves that task and the flow construction
for later sections.

## Reviewed snapshot

Paths are relative to the subproject. Digests are SHA-256 of file bytes.

| File | SHA-256 |
|---|---|
| publication/main.tex | 77B357645C928F1B53F3C8146BBC5C81A7DE2846386ED2196494E953232CF4D7 |
| publication/references.tex | 8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0 |
| publication/sections/energy.tex | 64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A |
| publication/sections/geometry.tex | 13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596 |
| publication/sections/introduction.tex | 00D9F5FACD0826FD7E64C1E8131AB3CD77E0CCCAF8A78C51B5FDF8ED9E99269B |
| publication/sections/propagation.tex | BD7FA9EEAB30A5E31D5A6319B3A873A166FD4D5ADB7F04B163D496FD7A13D508 |
| publication/sections/reconstruction.tex | 49DC7541BDA3ABCC341A08F514CEA27F4C600031BEBF4C3BF44216A98D775C29 |
| publication/sections/sources.tex | F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8 |
| publication/sections/theorem.tex | 7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF |
| publication/sections/traces.tex | 651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6 |
| ../tex/krs.sty | 96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0 |
