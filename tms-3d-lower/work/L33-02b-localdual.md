# L33-02b · Agreement with an unweighted competitor on a physical cone

26 December 2026 · [Card](L33.md) · [Physical traces](L33-02-target.md)
· [Smooth agreement](../tex/balls.tex) · [Short flow](../tex/uniqueness.tex)

## 1. Separate claim for equal traces

Let $P^i=d_X\phi^i$ be two distributional timelike graph slopes
in the original coordinates $X=(\tau,z)$, solving
$$
 \partial_\alpha(Q(P^i)^{-1/2}m^{\alpha\beta}P^i_\beta)=0,
 \qquad Q(P)=1+m^{-1}(P,P),\qquad m=\operatorname{diag}(-1,1,1,1).
$$
On every compact subcylinder up to included faces assume a
uniform positive margin and, for compact smooth spatial
cutoffs $\zeta$, a local bound
$$
 \operatorname*{ess\,sup}_\tau\left(
 \sum_{i=0}^1\|\zeta P^i\|_{H^{5/3}}
   +\sup_{l\ge0}\sqrt{1+l}\,d_l(\zeta P^0)\right)\le M,\qquad
 d_l(V)=2^{5l/3}\|P_l V\|_2 .                                      \tag{1}
$$
Use the spatial projections $P_l$ of the
[conventions](../notes/notation.md), including $l=0$, in the
indicated spatial coordinates. Use positive component norms
and Lebesgue measures on physical slices and time.
The reference bound follows from the local weighted hypothesis
of (L33.1), or from a strict local bound at any fixed positive
gap. The competitor needs only the first term in (1).

**Claim.** Equality of full slopes on a base ball propagates
through any common unit speed physical cone in either direction.
The heights differ there by one constant. The comparison below
does not establish a uniform $L^2$ Lipschitz estimate for unequal
data under (1). The radii and comparison factors are uniform for
approximants with common local bounds and margins. There is no
construction of a reference from arbitrary unweighted data here.

## 2. Physical short flow on a common plane

Use L33-02 §2, whose proof needs only the unweighted bounds.
In particular the signed time flux $-P_0/\sqrt Q$ gives (4)
there through both faces, with matrix $\mathsf B^m$. We have
$C^1_\tau L^2_{\rm loc}$ and a joint $1/6$-Hölder modulus on
smaller fixed cylinders. The reference bound holds everywhere
by continuity of finite lists. Fix a small cone with base
$(\tau_0,B_R(z_*))$, $R\le1/2$, with the larger cylinder over
$B_{4R}$ available. Use $\sigma=(\tau-\tau_0)/R$,
$y=(z-z_*)/R$, height divided by $R$ and the same symbols for
slopes. The solved matrix is unchanged. Keep the admissible
plane $p=P^0(0,0)=P^1(0,0)$ fixed throughout this cone.

Write $\sigma=\epsilon s$, $\epsilon=\pm1$, $0\le s\le1/4$
as available. Each $P^i(\epsilon s)-p$ on $B_2(0)$ admits a
compatible compactly supported extension $E^i_s$ with
$$
 \|E^0_s\|_{H^{5/3}}+\|E^1_s\|_{H^{5/3}}
       +\sup_l\sqrt{1+l}\,d_l(E_s^0)
   \le C(M,q_*,\zeta)R^{1/6}\le\delta_* .                         \tag{2}
$$
Use L33-02 (5) on each slice. The same kernel preserves the
weighted supremum by Young in $\ell^\infty$ in place of
$\ell^6$. Add the cutoff velocity $c_0\chi_*$ and gradient of
$\chi_* c'\cdot y$ with $c=P^i(\epsilon s,0)-p$. These cost
$O(|c|)=O(R^{1/6})$ by the time modulus. The constant $\delta_*$
will be chosen independently of $s,j$. Below, balls in rescaled
variables are centered at zero.

Use L32 §5 with fixed parameters, renaming the exponents
$a,a',b$ there to $\alpha,\alpha',\beta_*$,
$$
 \frac{16}9<\theta<\frac{11}6,\qquad
 \frac23<\alpha<\alpha'<\frac{3\theta}8,\qquad
 1<\beta_*<\frac{3\alpha}2,\qquad h_j=(1+j)^{-1}.
$$
In physical $y$ coordinates set
$$
 \begin{aligned}
 \omega_{jl}
  &=\max(1,\sqrt{1+l}\,2^{-(l-\alpha j)_+/32},2^{(l-j)_+/32}),\\
 R_j(V)&=\|V\|_{H^{5/3}}+\sup_{l\ge0}\omega_{jl}d_l(V).
 \end{aligned}                                                     \tag{3}
$$
In the L30 eq:ball-chart change of variables at face $\sigma_*$,
$t=n_p(\sigma-\sigma_*)$,
$x=D_p(y+\beta_p(\sigma-\sigma_*))$. A perturbation slope $V$
becomes $(n_p^{-1}(V_0-\beta_p\cdot V'),D_p^{-T}V')$ at the
corresponding point. The singular values of the maps are
uniformly bounded above and below, $n_p\le1$ and
$dx=\det D_p\,dy$. The weights satisfy
$$
 \omega_{jl}/\omega_{jk}\le\sqrt{1+|l-k|}\,2^{|l-k|/32}.
$$
Finite overlap under $\xi_y=D_p^T\xi_x$ and slice translation
therefore compare $R_j$ uniformly, including the ball.
Plancherel gives the same comparison for
$\|V\|_{\dot H^{-1}}=\||\xi|^{-1}\widehat V\|_2$, using the
unitary spatial transform. Let $C_{\rm ch}\ge1$ bound both
changes in both directions. With $c_*,C_*$ from L32 Lemma 3
put $c_s=c_*/C_{\rm ch}$,
$C_s=\max(1,C_* C_{\rm ch}^2)$. Compatible smooth physical
traces $p+V$ with $R_j(V)\le c_s$ launch on
$|\sigma-\sigma_*|\le h_j$, propagate $R_j$ up to $C_s$ and
compare globally with factor $C_s$ in $\dot H^{-1}$ on
differences of finite initial norm. Smooth means perturbation
slope in every nonnegative integer Sobolev space. These graphs
have a uniform timelike margin by the same lemma.

## 3. The ball norm and an extension controlling both orders

For $1/2\le A\le1$ and a compatible difference $U=(v,\partial_y F)$
on $B_A$ define
$$
 \mathcal D_A(U)=\|F-\overline F_{B_A}\|_{L^2(B_A)}
  +\sup_{f\in C_c^\infty(B_A),\ \|\partial_y f\|_2\le1}
    \left|\int_{B_A} v f\,dy\right| .                             \tag{4}
$$
This is a norm on slopes. It is bounded by $C\|U\|_{L^2(B_A)}$
using L30 eq:ball-mean and the slice Sobolev inequality in L28
Lemma 1. For global compatible $U$ it is also bounded by
$C\|U\|_{\dot H^{-1}}$. Indeed a global $L^2$ primitive of its
spatial rows is obtained by Fourier inversion of the gradient,
with norm $\|U'\|_{\dot H^{-1}}$. Subtracting the mean minimizes
the local $L^2$ norm. Extend each velocity test by zero.
The norm (4) is continuous for smooth data on varying balls,
also for data continuous in local $L^2$ on a fixed larger ball.
In the unit ball the two terms for $F(A\cdot)$ and $v(A\cdot)$
carry factors $A^{3/2}$ and $A^{5/2}$ respectively. Dilation
is continuous there by smooth approximation.

We construct an extension $T_A U$ equaling $U$ on $B_A$ such that
$$
 \|T_A U\|_{\dot H^{-1}}\le C_D\mathcal D_A(U),\qquad
 R_j(T_A U)\le C_T R_j(U)                                        \tag{5}
$$
where the second bound uses any global smooth compatible input.
The operator depends only on the interior data. For a scalar $G$
write $S_A G=G$ on the ball. Fix $\delta=1/32$ and a smooth cutoff
$\chi_0$ equal to one near zero and zero at and above one. For
$r_0=A+t>A$, $0<t<\delta$, set
$$
 S_A G((A+t)\omega)
  =\chi_0(t/\delta)\sum_{m'=1}^4 c_{m'}G((A-m't)\omega),
 \qquad (c_1,c_2,c_3,c_4)=(-10,40,-45,16) .
$$
Use zero farther out and put
$T_A U=(S_A v,\partial_y S_A(F-\overline F_{B_A}))$.
The moments $\sum_{m'}c_{m'}(-m')^k=1$ hold for
$k=-1,0,1,2$. Orders zero through two match the jets up to
order two, including angular derivatives. The collar radii
stay at least $3/8$. Changes of variables on the collars have
uniformly bounded derivatives through order three, bounded
Jacobians and bounded inverse Jacobians. Thus $S_A$ maps the
interior integer norms to the global norms through $H^3$ with
uniform bounds. In distributional differentiation through order
three all interface terms cancel by the matching jets.

The negative moment is essential for the velocity. For a global
smooth compactly supported test $f$, change variables
$s'=A-m't$ in the outer collar. In $\int S_A v\,f$ the test
on $B_A$ becomes
$$
 G_f(s'\omega)= f(s'\omega)+\sum_{m'=1}^4
 \frac{c_{m'}}{m'}\left(\frac{r_{m'}}{s'}\right)^2
 \chi_0\left(\frac{A-s'}{m'\delta}\right) f(r_{m'}\omega),
 \qquad r_{m'}=A+(A-s')/m' .
$$
Take the summands only where their cutoffs are supported.
Its boundary value is zero since $1+\sum c_{m'}/m'=0$.
Moreover
$$
 \|\partial_y G_f\|_{L^2(B_A)}
 \lesssim\|\partial_y f\|_2+\|f\|_{L^2(B_2)}
 \lesssim\|\partial_y f\|_2 .
$$
The last inequality follows from the same slice Sobolev bound.
Smooth zero-boundary tests belong to the closure of
$C_c^\infty(B_A)$ in the gradient norm by cutting off a collar
of thickness $\lambda\downarrow0$, using $G_f=O_f(\lambda)$
there. Hence (4) controls this pairing. The corresponding
global test supremum is $\dot H^{-1}$ by Fourier duality and
density as in L29 §3. For the spatial rows use
$\|\partial_y S_A(F-\overline F)\|_{\dot H^{-1}}
=\|S_A(F-\overline F)\|_2\lesssim\|F-\overline F\|_{L^2(B_A)}$.
This proves the first bound in (5).

For the positive order, Poincaré after mean subtraction gives
$\|T_A U\|_{H^m}\lesssim\|U\|_{H^m(B_A)}$ at $m=0,2$ using up
to three derivatives of the primitive. Apply these bounds to
each compatible global input block. For output $l$ this gives
$$
 d_l(T_A U)\lesssim
 \sum_{k\ge0} 2^{-(l-k)_+/3-5(k-l)_+/3}d_k(U).                   \tag{6}
$$
For $l\le k$ use the $L^2$ bound, including $l=0$. For $l>k$
invert two derivatives on the output annulus. Sum in $\ell^2$
and use the weight ratio in §2 for the supremum. This proves
(5), also separately for each of the weights $\sqrt{1+l}$ and
$2^{(l-j)_+/32}$.

**Smooth collar.** For data smooth on a neighborhood of the
closed ball, blend each reflected scalar with its actual
continuation on $0<t<\lambda$ by adding
$\chi_0(t/\lambda)(G-S_A G)$ there, using the same subtraction
of the interior mean for height. Denote the new slope operator
by $T_A^\lambda$. The difference $G-S_A G$ with derivatives of
orders $k\le3$ is $O_G(t^{3-k})$ in this collar. Thus the
change tends to zero in $H^3$ for the height and $H^2$ for the
velocity, with cost $O_G(\sqrt\lambda)$ for fixed data. It
tends to zero in $\dot H^{-1}$ on slopes by bounded support
and the slice inequality. It also tends to zero in $R_j$ since
$\sup_{j,l}\omega_{jl}2^{-l/3}<\infty$. The smooth extension
still agrees throughout $B_A$ and on an exterior collar. No
lower bound on the blending width is required.

**Failure of zero extension.** Take $v=\lambda^{-1}
\psi((A-|y|)/\lambda)$ with $\psi\ge0$ smooth, supported in
$(1,2)$, of positive integral. Pairing its zero extension with
a fixed global test one on $B_1$ costs at least a fixed positive
constant. In (4) the cost is $O(\sqrt\lambda)$ by integrating
the test radially from the boundary, giving test $L^2$ norm at
most $C\lambda$ on the layer. Thus a uniform negative-norm
extension cannot simply discard the exterior.

## 4. Local short comparison of smooth traces

For compatible smooth physical perturbations $V^0,V^1$ at the
same plane and same face assume
$R_j(V^i)\le c_b=c_s/[2(1+2C_T)]$. Let $U^i(\sigma)$ be their
full smooth solution slopes. For $e=|\sigma-\sigma_*|\le h_j$,
$1/2\le A-e\le A\le1$, we claim
$$
 \mathcal D_{A-e}(U^1(\sigma)-U^0(\sigma))
       \le C_b\mathcal D_A(V^1-V^0).                               \tag{7}
$$
Use the third trace $V^0+T_A^\lambda(V^1-V^0)$. For a sufficiently
small collar it has $R_j\le c_s$ by (5). Its full slope agrees
on the base with $p+V^1$, so L30 Lemma 1 gives agreement on the
target ball, in either direction. Compare globally to $p+V^0$
using §2 and then restrict by (4). Send $\lambda\downarrow0$
and use (5). This proves (7) without a bound on the global
negative norm of $V^1-V^0$. The uniform $R_j$ extension bound
allows one additional launch. Equivalently one can divide the
added extension by an integer, launch at successive interpolated
traces as in L30 §4.2 and sum the equal mesh costs. All constants
in (7) are independent of $j$ and of higher norms.

## 5. Negative error of compact spatial smoothing

Let $K_\eta$ be the unit mass nonnegative smooth compact
convolution in L33-02 §4, $\eta=2^{-j}$, $j\ge2$. At fixed
$s$ use $E=E_s^i$ from (2), $z=K_\eta E$,
$A^m(V)=\mathsf B^m(p+V)$, $e_0=\|E\|_{H^{5/3}}$. On $B_1$
the error of $Z^i_j(s)=K_\eta P^i(\epsilon s)$ in
$\partial_s Z=\epsilon\mathsf B^m(Z)\partial_m Z$ is the
restriction of
$$
 f^i_j=\epsilon\left(K_\eta(A^m(E)\partial_m E)
                         -A^m(z)\partial_m z\right).
$$
The spatial rows vanish. We claim for this global expression
$$
 \|f^i_j\|_{\dot H^{-1}}
       \lesssim (|p|+e_0)e_0^2\,2^{-11j/6}.                       \tag{8}
$$
This needs a different low output check from the flat Fourier
cutoff of L32. With $\delta_h=E(\cdot-h)-z$ and brackets denoting
the convolution average, use the same exact covariance as in
L33-02 (7)–(8). The leading term up to orientation is
$dA^m_z[\langle\delta_h\otimes\partial_m\delta_h\rangle]$.
The Taylor error is bounded by
$C\langle|\delta_h|^2|\partial_y E(\cdot-h)|\rangle$.
Multiplication by $dA^m_z$ on $\dot H^{-1}$ costs
$C(|p|+e_0)$ by testing on $\dot H^1$ using the product rule,
the slice $L^6$ inequality, and
$\|\partial_y E\|_3+\|\partial_y z\|_3\lesssim e_0$.

Write $\delta_k=P_k\delta_h$, $M_k=\min(1,2^{k-j})$ and
$d_k=d_k(E)$. For $|h|\le\eta$ Bernstein and translation give
$$
 \begin{aligned}
 \|\delta_k\|_4&\lesssim M_k 2^{-11k/12}d_k,&
 \|\delta_k\|_3&\lesssim M_k 2^{-7k/6}d_k,&
 \|\partial_y\delta_k\|_2&\lesssim M_k 2^{-2k/3}d_k .
 \end{aligned}
$$
The first sum costs $C2^{-11j/12}e_0$, so the Taylor error
costs $C2^{-11j/6}e_0^3$ in $L^{6/5}\subset\dot H^{-1}$
by $4,4,3$. For the covariance use the product rule in each
pair of blocks to place the derivative on the lower index.
The resulting total derivatives have $\dot H^{-1}$ cost at
most $C(\sum_k\|\delta_k\|_4)^2$. The remaining pair, ordered
$k\le l$, costs in $L^{6/5}$
$$
 C M_k M_l 2^{-2k/3-7l/6}d_kd_l .
$$
For $l\le j$ the weight equals
$2^{-11j/6}2^{-(j-l)/6-(l-k)/3}$. For $l\ge j$ it is at most
$2^{-11j/6}2^{-|j-k|/3-7(l-j)/6}$. Both sums converge absolutely
with cost $C2^{-11j/6}e_0^2$. This includes the ball, opposite
signs, and arbitrarily small outputs. Take the average, then
the time supremum. This proves (8). The tilted velocity profile
of L33-02 §6 at $r=5/3$ with amplitude $c\eta^{1/6}$ attains the
power for the unweighted slice inequality. Test its nonzero
velocity residual by a compactly supported rescaled test
$\eta^{-1/2}g(y/\eta)$ with nonzero profile pairing. The gradient
norm is fixed and the pairing has size comparable to
$\eta^{1/3}\eta^{-1}\eta^{-1/2}\eta^3=\eta^{11/6}$. This is an
initial slice test and requires no common time of existence.

## 6. Admitting the moving launch and closing the comparison

Work with the smoothed difference itself and write
$$
 A_j(s)=1-2^{-j}-s,\qquad
 D_j(s)=\mathcal D_{A_j(s)}(Z^1_j(s)-Z^0_j(s)).
$$
These radii lie in $[1/2,1]$. For fixed $j$ the local paths
are $C^1_s L^2(B_1)$ by the signed time equation, and $D_j$
is continuous by §3. Base equality on $B_1$ implies $D_j(0)=0$
by the support of the kernel. There is no discarded tail in
this distance.

Suppose $D_j(s)\le2^{-\theta j}$. On $B_{A_j(s)}$ the smoothed
perturbations are restrictions of $V^i=K_\eta E^i_s$. The
$H^{5/3}$ and high weights $2^{(l-j)_+/32}d_l$ of both are
$O(\delta_*)$ by (2) and rapid Fourier decay of the kernel.
The reference also has $\sqrt{1+l}\,d_l\lesssim\delta_*$.
These bounds pass to $T_{A_j(s)}V^i$ by (6). In addition (5)
and Plancherel give, for $l\le\alpha'j$ including the ball,
$$
 \sqrt{1+l}\,d_l(T_{A_j(s)}(V^1-V^0))
   \lesssim \sqrt{1+j}\,2^{8l/3}D_j(s)
   \lesssim \sqrt{1+j}\,2^{(8\alpha'/3-\theta)j}=o(1).            \tag{9}
$$
For $l>\alpha'j$ the middle weight in (3) is bounded uniformly
by its exponential taper. Thus both reflected perturbations
have $R_j\le C\delta_*+o(1)$. Choose $\delta_*$ small, then
$j$ large, and finally a smooth collar at each such $s$, to
obtain smooth launches agreeing on $B_{A_j(s)}$ and satisfying
$R_j\le c_b/C_s$. No time regularity of the exterior choices
is needed. By §2 each actual smooth restart within $h_j$ has
$R_j\le c_b$ on the same plane.

Fix $s_0\le t$ with $t-s_0\le h_j$ and the temporary bound
throughout. Here $t$ is an elapsed physical target in rescaled
units. For one graph let $U^s$ be the full smooth slope
from its launch at $\epsilon s$ and
$Y(s)=U^s(\epsilon t)|_{B_{A_j(t)}}$. Compare $Y(s+h)$ to
$Y(s)$ by (7) at face $\epsilon(s+h)$ for either sign of $h$
with $s+h\in[s_0,t]$. The base radius is $A_j(s+h)$ and the
remaining duration $t-s-h$, leaving exactly $A_j(t)$. By
smooth agreement the actual restart gives the original solution
on the common interval. With $Z_j$ denoting this graph's path,
$$
 \begin{aligned}
 \mathcal D_{A_j(t)}(Y(s+h)-Y(s))
 &\le C_b\mathcal D_{A_j(s+h)}(Z_j(s+h)-U^s(\epsilon(s+h)))\\
 &\le C|h|2^{-11j/6}+o_{s,j}(|h|).                              \tag{10}
 \end{aligned}
$$
For the last line the two traces agree at $s$ on $B_{A_j(s)}$.
For negative $h$ the new base extends a thickness $|h|$
beyond that ball. At each fixed $s,j$ the collar construction
in §3 agrees with the actual smooth data on a neighborhood of
the closed ball, including an **exterior collar**. For all
sufficiently small $|h|$ it therefore covers the new base too.
Differentiate the path and that one smooth graph on this fixed
neighborhood, shrinking it inside $B_1$ if needed. The first
order term is the restriction of the pure time row (8). Use
(4) for its negative norm and bound the $L^2$ remainder using
the uniform ball inequality following (4). This proves (10)
also at the one-sided endpoints. No derivative of the actual
choice of collars as $s$ varies occurs.

Continuity and the upper right derivative argument of
L33-02 §5 applied to
$\mathcal D_{A_j(t)}(Y(s)-Y(s_0))$ now bound the endpoint error
by $C(t-s_0)2^{-11j/6}$. Apply this to both paths and compare
the two launches at $s_0$ by (7). For fixed $C_0\ge2$,
$$
 D_j(t)\le C_0 D_j(s_0)+ C_0(t-s_0)\,2^{-11j/6}.                \tag{11}
$$
Choose $0<\tau_*\le1/4$ so that
$\tau_*\log_2 C_0<11/6-\theta$. As long as the temporary
bound holds, at most $1+(1+j)\tau_*$ steps reach any point
up to $\tau_*$. From $D_j(0)=0$ this gives
$$
 D_j(s)\le C_0^{1+(1+j)\tau_*}\tau_* 2^{-11j/6}
              =o(2^{-\theta j}).
$$
For every sufficiently large $j$ the bound strictly improves
by at least a factor two. Continuity rules out a first exit.
On any fixed ball strictly inside $B_{1-s}$ pass to the limit
by strong spatial convolution on that slice. Restriction
decreases (4) since constants can be reoptimized and tests
extended by zero. Therefore (4) vanishes there for the original
difference. This proves slope agreement throughout the open
cone for duration at most $\tau_*$.

## 7. Larger cones, topology and limits

Restore physical variables. The uniform time step is now at
most $\tau_* R$ on sufficiently small balls with the enlarged
cylinder available. Inside a common cone with base $B_L$ and
elapsed duration $d<L$, choose $d<L'<L$ and a common radius
$R<L'-d$ for the compact cone $B_{L'-s}$ as in L33-02 §6.
Use finitely many steps of length $e\le\tau_*R$. The radius
$R$ subballs contained in $B_{L'-s}$ shrink to balls of
radius $R-e$ whose union is $B_{L'-s-e}$. At each new launch
there is a common plane at the center by the previous agreement.
Take $L'\uparrow L$ and use continuity on any included sides or
vertex. The signed velocity integrates at fixed physical position,
so matching heights on the base fix the remaining constant.

If the reference satisfies the local $Z$ hypothesis, the
competitor inherits its $C H^{5/3}\cap C^1 H^{2/3}$ slope
regularity and $C Z$ after spatial cutoffs strictly inside
the agreement region, with the corresponding local height
regularity from L33-02 §6. Under (1) alone the reference
supremum need not be an $\ell^6$ bound. The argument gives
agreement without that upgrade. The initial competitor can
in particular have only $C H^{5/3}_{\rm loc}$ slopes with
pointwise timelikeness, since compact sets give the margin.

The first missing step for **two** arbitrary unweighted
competitors in this approach is admission of a reference,
for example
$$
 \sup_{j\gg1,\ 0\le s\le\tau_*}
 \sup_{l\le\alpha'j}\sqrt{1+l}\,
 d_l(T_{A_j(s)}K_{2^{-j}}E_s^0)
 \stackrel{?}{\lesssim}\delta_* .
$$
The positive kernel (6) and an $H^{5/3}$ bound alone cannot
imply it. A velocity pulse of $H^{5/3}$ size $(1+l)^{-1/4}$
supported near the center, away from the collar, has a growing
weighted block even after much finer smoothing. The reflection
then vanishes outside the ball. This tests a norm implication
only. For unequal traces (11) also retains
$C_0^{1+(1+j)\tau_*}D_j(0)$. No uniform $L^2$ comparison for
those data or unweighted existence follows.

## Versions

Separate derivation for review. All non-elementary evolution
inputs are from the reviewed local modules. The new arguments
in §§3–6 require fresh independent review.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L33.md) | Competitor question after (L33.2) | BEB53F0AE701 |
| [Conventions](../notes/notation.md) | Plane chart and spatial blocks | F19C3033D2F3 |
| [Physical trace calculation](L33-02-target.md) | §§2–5, (3)–(9), §6 tests | 11F2E23D0273 |
| [Jacobi](../tex/jacobi.tex) | Lemma 1, slice inequality | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | §3, eq:cmp-dual, eq:cmp-mult | 55FF8359763C |
| [Balls](../tex/balls.tex) | Lemma 1, eq:ball-mean, eq:ball-chart, §4.2 | 349BA2C1F077 |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-regularity | 7E3A111AEA50 |
| [Time equation and short flow](../tex/uniqueness.tex) | §§2–3, Lemma 3, eq:path-gap, eq:path-window, §§6–7 | 6963A4D21C4D |
