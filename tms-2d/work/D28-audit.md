# D28 · Full frame and one-form energy audit

23 December 2026 · [Question](D28.md) · [PDF](../review/D28.pdf#page=32) · [Reader](../review/D28.html#sec:frame) · [Expanded TeX](../review/D28.tex) · [Next](D29.md)

## Scope

Sections 11–12 assume (11.1) on a given smooth exact graph.
The plane family and smallness are those of §2.2. The time
coordinate in the normalized chart still indexes the original
slices up to a constant rescaling. The frame change preserves
that foliation. Neither the short optical interval nor any bound
from initial data is needed. Higher norms enter the passage to
a smooth limit only. There is no new import from a paper.

| Conclusion | Proof | Inputs |
|---|---|---|
| Time derivative of a spatial cutoff and square sum | [§11.1](../review/D28.pdf#page=32) | (11.1), (5.4), §2.3 |
| Exact projection recurrence | [§11.2](../review/D28.pdf#page=33) | (2.4)–(2.5), gradient compatibility of the partial slope |
| Full covariant derivative and orientation | [§11.3](../review/D28.pdf#page=34) | (11.3)–(11.8), spacelike normal, analytic matrix series near identity |
| Partial frames, tilt, high inputs at low output | [§11.4](../review/D28.pdf#page=35) | Pointwise proof of (5.2), (5.7), (11.3)–(11.10) |
| One trace in either direction, strong continuity | [§§12.1–2](../review/D28.pdf#page=37) | (11.2), stress divergence, flux through moving circles |
| $H^1$ slope estimate | [§12.3](../review/D28.pdf#page=38) | (2.2), (2.5), (5.4), (11.2), (12.4), (12.7) |

## Where the frame estimate closes

At one time write $w_l=P_l q$, $d_l=\|w_l\|_\infty$ and
$c_l=2^{l/2}d_l$. Do not sum a blockwise estimate
$\|\partial\mathsf S_l q\|_\infty\lesssim2^{l/2}B$. The
resulting $B\sum c_l$ loses a square root of the number of
blocks when the $c_l$ are equal. Even the envelope
$d_l\lesssim\varepsilon 2^{-l/3}$ permits such sequences.
The solution of the slope equation is used **before** projection.
For a block $k>l$ move the spatial derivative outside the
product, paying $2^l d_k$ on the output and
$2^l\|\partial_x G(q)\|_2d_k$ for the derivative of the
coefficient. The latter uses the two-dimensional $L^2$ kernel
norm, including $l=0$. For $k\le l$ differentiate the input.
Thus the exact majorant is
$$
 \Lambda_l=\sum_k\min(2^k,2^l)d_k,\qquad
 2^{-l/2}\Lambda_l=\sum_k2^{-|l-k|/2}c_k.
$$
Pair with $c_l$ at fixed time. This gives $B_{\le j}B$ up
to a constant through level $j$, a useful distinction for
the chord estimate.

Write $v=s_l$, $v_-=s_{l-1}$, $w=w_l$ and $P=I_3-U_v\otimes w$.
The newly projected column differs from the preceding column
by a multiple of the new normal. Differentiating that scalar
multiple could expose $\partial w$. Projection removes the
whole term. The normal at the preceding step projects as
$a_{v_-}E_v H_vw$, which accounts for the other factor of
the upper block. Independently, differentiating $PY_-$
in coordinates and subtracting $P D_{\alpha,-}$ gives
$$
 \big[(U_v-PU_{v_-})\otimes\partial_\alpha v_-
 -(\partial_\alpha U_v+(\partial_\alpha v)(U_v)U_v)\otimes w\big]Y_-.
$$
The identity $\mathbf g_vP=\mathbf g_{v_-}+w\otimes(\ell+v_-)$
makes the first bracket $a_{v_-}^2 H_vw$. Differentiation of
$\mathbf g_v U_v=\ell+v$ makes the second
$a_v^2 H_v\partial_\alpha v$. These verify (11.7) for all
three directions and any constant starting vector. The signs
also give the negative Gram increment in §11.3. The matrix
$m^{-1}\mathsf G_l$ is near identity and self-adjoint for $m$.
Its analytic inverse square root preserves the estimate because
only the tangent part enters $\partial\mathsf G_l$.
The full connection and all its skew entries are bounded.
No step estimates the unsmoothed coordinate derivative by $B^2$.

## Tilt and concentration tests

For the last derivative of $s_l$ put $M=2^l$ and write
$U=m^{-1}\ell$, $z_i=\partial_i q_0$, $W_{ij}=\partial_iq_j$,
$a=\partial_tq_0$. In the remainder (5.7), the first variation
of the coefficient at zero gives
$$
 4U^0(a\,\operatorname{tr}W-|z|^2)+
 U^j(z_j\operatorname{tr}W-z_iW_{ij}).
$$
The second summand is a divergence since $W$ is a Hessian.
The rest is bounded by $C|q||\partial_x q|^2$, so it has an
extra factor $\min(B,\varepsilon)$ in the weighted square
estimate. For the first summand a direct check on the absolute
projection kernel is obtained by splitting the gradient at a
dyadic $N\ge1$. Below $N$ take the supremum and above $N$ take
$L^2$ against the kernel supremum. The cost before multiplication
by $|\ell_0|$ is at most
$$
 C\big(N B^2+M^2\varepsilon^2 N^{-2/3}\big).
$$
Optimizing for $0<B\le M\varepsilon$, or summing the weighted
block norms as in [§11.4](../tex/frame.tex), gives
$(M\varepsilon)^{6/5}B^{4/5}$ up to constants. For $B>M\varepsilon$
use the whole gradient in $L^2$. The pointwise estimate (5.5)
also gives $\varepsilon^2 M^{4/3}$. Take the minimum before
summing through the partial products. This proves the stronger
(11.11), including the $|\ell_0|$ factor. In particular
$$
 |\ell_0|(M\varepsilon)^{6/5}B^{4/5}
 =(M^{3/2}B)^{4/5}(|\ell_0|^5\varepsilon^6)^{1/5}.
$$
Only a pure time derivative needs this term.

The first false simplification is to discard that term uniformly
over planes with $\ell_0\ne0$. At $M=1$ take the pure time tilt
$\ell=(\kappa,0,0)$ of (11.14). For the data there the exact
projected answer is
$$
 \mathsf S_0\partial_t^3F(0,x)=
 2\kappa h^2\mu^{-2/3}f^2+
 \kappa h^2\mu^{-8/3}(|\nabla f|^2-f\Delta f).
$$
It survives because of the opposite high inputs. The derivative
of the Gram factor vanishes to first order in $s_0$ at zero,
and $\partial s_0=0$ there. The time component of the second
time derivative of the partial time column is exactly $\kappa$
times this answer. For fixed nonzero $\kappa$, $h$ a small
fixed multiple of $\varepsilon$ and $\mu$ comparable to
$A h^{-6}$ with $A$ a large fixed number, this component
has size comparable to $\kappa^2 A^{-2/3}h^6$ at the origin,
whereas $B(0)\lesssim A^{-5/6}h^6$. Taking $A$ large first
rules out replacing the additive $\varepsilon^6$ by
$o(\varepsilon^6)$ with a uniform coefficient on $B(0)$.
This is a test of the solved Cauchy jets. See also the
[earlier derivative test](D06-tests.md) for the data construction.
No common time of existence or estimate for rough solutions
is used in the manuscript calculation.

### A spatial loop for arbitrary bounded frames

There is a direct slice version of the test in
[D08d §4](D08-tests.md). On the horizontal base take
$F(0,x)=\alpha r f(x/r)$, $\partial_tF(0,x)=0$,
$r=2^{-j}$ small and $\alpha=c\varepsilon r^{1/3}$.
Take $f$ real radial Schwartz with smooth nonnegative nonzero
Fourier transform supported on $3<|\xi|<4$.
Then $\det D^2 f(0)>0$. These smooth data have
$\|q(0)\|_{H^{4/3}}\lesssim_f c\varepsilon$ and
$B(0)^2\simeq_f \alpha^2/r$ by scaling and the fixed number
of active blocks. The lower bound uses their sum $q(0)$.
The following calculation involves only the spatial derivative
on this slice.

In $z=x/r$ write $\Gamma=U_q\otimes d_z q$ for the pulled
back coordinate connection. We have $\Gamma=O_f(\alpha^2)$,
$q=(0,\alpha\nabla f)$ and $U_q^1=q_1/(1+|\partial_x F|^2)$.
On a fixed small disk where $\det D^2 f$ stays positive,
$$
 d_z\Gamma^1{}_2
 =d_z U_q^1\wedge d_z q_2
 =\big(\alpha^2\det D^2 f+O_f(\alpha^4)\big)\,dz^1\wedge dz^2 .
$$
Hence $\left|\oint\Gamma\right|\gtrsim_f\alpha^2$.
Let $Y(z)$ be any smooth frame on the disk whose matrix and
inverse are bounded by a fixed $M_0$. If
$\|d_zY+\Gamma Y\|_\infty<\alpha^2$, then
$\|d_zY\|_\infty\lesssim_{f,M_0}\alpha^2$. Holding one
boundary value $Y_*$ fixed gives
$$
 \oint(d_zY+\Gamma Y)=\left(\oint\Gamma\right)Y_*+
                  O_{f,M_0}(\alpha^4).
$$
The leading term has norm at least $c_{f,M_0}\alpha^2$.
The left side is at most the circumference times the supremum
of the covariant derivative in $z$. Including the complementary
case and undoing the dilation gives a lower bound of order
$\alpha^2/r$ for the spatial covariant derivative. Thus changing
the bounded frame alone cannot improve the order $B(0)^2$ on
these slices. This says nothing about propagation or the
sharpness of the proposed Sobolev threshold.

## One-form energy, curl and orientation

The [stress calculation](../tex/current.tex) gives
$\mathbf D^\alpha S_{\alpha\beta}=fG_\beta+
G^\alpha\Omega_{\alpha\beta}$, where $\Omega=dG$ and
$f=\mathbf D^\alpha G_\alpha$. For the future multiplier
$Y=e_0$, the current is $-S^\alpha{}_\beta Y^\beta$.
In a frame with time axis $Y$ the two source terms are
$-fG(Y)+\sum_i G(e_i)\Omega(Y,e_i)$. The current is causal by
$2|v||w|\le v^2+|w|^2$. In the slice frame the density is
$h=\sqrt{\det g}\,S(T,Y)$ and the coordinate spatial current
is $j=\varrho V-\beta h$ for $V$ the tangential part.
Completing the square uses
$a-|W|_g=(a+|W|_g)^{-1}$ for $Y=aT+W$. This explicitly
controls all entries of $G$ on a spacelike slice.

The passage to infinity in [D08c §1](D08-current.md) starts
with $\sup_J\|G\|_2$ finite. Without that hypothesis, it would
be circular to discard the cutoff error using the desired
conclusion. In (12.1) a single finite trace suffices. For
$t=s+\sigma\tau$ take shrinking balls and annuli.
On the annulus the inner radius increases, so the outward
normal velocity there is also $-2$. The two fluxes
$2h+\sigma j\cdot\nu_D$ are nonnegative for both signs.
The outer-radius limit gives (12.1) on balls and uniform
tails (12.5) on annuli. Local continuity gives the asserted
strong continuity. Only now is the cutoff error used to
recover the absolute continuity of $\int h\,dx$.

The following checks separate the roles of the multiplier
and the full connection.

* On a tilted affine graph with $q=0$ in the normalized chart,
  take $G=A(t)d(x\cdot\omega-t)$, $|\omega|=1$. The divergence
  and curl terms each contribute $AA'$. In physical coordinates
  the density is $(\det D_p) A(n_p t)^2$ and the spatial current
  divided by that density is $n_pD_p^{-1}\omega-\beta_p$
  where the density is nonzero. This uses the transformed time
  axis, with the sign of the shift in (12.3). It tests a local
  identity on a plane.
* For a nonflat local check take $\phi=F(x^1-t)$, $p=0$,
  $\kappa=d(x^1-t)$, $K=m^{-1}\kappa$. The matrix
  $K\otimes\kappa$ has square zero. The product (11.5) with
  $s_l=\sigma_l\kappa$ has coefficient
  $-(\sigma_l^2+\sum_{k\le l}(\sigma_k-\sigma_{k-1})^2)/2$
  on this matrix. Normalization adds half the sum of squares.
  In the limit $e=I_3-(F')^2 K\otimes\kappa/2$ is parallel
  for the exact connection. With $G=A(t)\kappa$,
  $h=j^1=A^2$ and the two source terms again give $2AA'$.
  This profile lacks transverse integrability. For a spatially
  compact test on the flat chart take $G=i A(t)\chi(x)\,dt$
  with real factors. Then $h=A^2\chi^2/2$, $j=0$ and the
  imaginary part has $f=-A'\chi$, $\Omega_{0i}=-A\partial_i\chi$.
* A spatial rotation through $\varepsilon\sin(Mt)$ on the
  plane leaves the multiplier identically constant. Its
  commutator with the rotated first spatial field has size
  $\varepsilon M$ at zero. The frame bracket in (12.6) is
  invisible to the multiplier. For $\Theta(\cdot,e_b)$,
  Codazzi and the vanishing signed trace remove derivatives
  of $\Theta$ in (12.7). Both remaining frame terms in curl
  require (11.2). Adding the current of the exact gradient
  $q$ controls the inhomogeneous norm in (12.8).

## Review and handoff

Three independent derivations examined the frame, its dyadic
and time bounds, and the one-form estimate. Three fresh
adversarial passes then reviewed the written arguments, including
the tilt calculation, single-trace limit and Codazzi application.
No gap was found through (12.8) under (11.1). These were
internal checks. The [local tests](../tools/check.py) cover 75
projection and stress jets, 3,645 evaluations of the tilt identity
and 500 shifted currents. They test identities and powers only.
The PDF is printed from the local reader. Native TeX compilation
remains unchecked.

The first pending line is [(12.9)](../review/D28.pdf#page=39).
A reviewer flagged the two profiles at the midpoint. Even on the
flat graph take the positive profile nonzero at $(c',0,0)$,
$c<c'<H_*$. For $R=P_{\rm mid}+r(c',0,0)$ the negative profile
vanishes there. Differentiating a kernel obtained by joining the
halves could give a jump. Section 12.4 and [D29](D29.md) use two
closed halves with separate profiles and one-sided derivatives.
The projected one-form spacetime estimate, (1.7), and the
nonlinear theorem remain pending in this manuscript.
