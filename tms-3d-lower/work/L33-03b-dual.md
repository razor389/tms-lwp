# L33-03b · Independent review of agreement on a cone

26 December 2026 · [Question](L33.md) · [Derivation](L33-02b-localdual.md)
· [Manuscript](../tex/local.tex)

**Finding.** The stated hypotheses support Lemmas 5–7 and
L33-02b (5), (7)–(11). On a neighborhood of a compact physical
cone of elapsed length $d<L$, including relative neighborhoods
at either time face, suppose both distributional solutions have
$P^i=d_X\phi^i$, $Q(P^i)\ge q_*>0$ and locally essentially
bounded $H^{5/3}$ slopes. On the reference alone impose
$$
 \operatorname*{ess\,sup}_\tau\sup_{l\ge0}
   \sqrt{1+l}\,2^{5l/3}\|P_l(\zeta P^0)(\tau)\|_2<\infty
$$
for every compact interior spatial cutoff. Equality of full
slopes on the base $B_L$ then propagates in either time
direction. The height difference is constant. The local $Z$
assumption implies the displayed one. For any positive gap
$\Delta$ use $\sup_l\sqrt{1+l}\,2^{-\Delta l}<\infty$.
The argument concerns two given solutions. See §6 below for
the first obstruction when the reference weight is removed.

I derived the local norm, the seam conditions and the separated
frequency estimate before reading L33-02b and the manuscript.
I used the reviewed short **smooth** flow of L32 Lemma 3 and
smooth cone agreement of L30 Lemma 1. Neither application needs
a rough Cauchy theorem on a patch.

## 1. Time row, scale and fixed plane

Use $X=(\tau,z)$, $P=(v,w)$, $\mathbf g=m+P\otimes P$,
$H=\mathbf g^{-1}$, $Q=1+|w|^2-v^2$, $D=1+|w|^2$ and positive
component norms with $d\tau,dz$. The signed time flux
$\pi=-v/\sqrt Q$ satisfies
$$
 \partial_\tau(\pi,w)=(-\operatorname{div}_z(w/\sqrt Q),\partial_z v),
 \qquad v=-\pi\sqrt D/\sqrt{1+\pi^2}.
$$
The spatial chain rule on the bounded state range with margin
gives local $L^\infty_\tau L^2_z$ on the right. The bounded
inverse derivative gives Lipschitz $L^2$ traces up to the faces.
Truncating the Sobolev integral and block lists retains both
bounds at every time. Interpolation at $3/2<r'<5/3$ now gives
joint continuity. The right side is continuous in local $L^2$.
Taking the difference quotient of the inverse uses the uniform
convergence of its differential on nearby states. Thus
$P\in C^1_\tau L^2_{\rm loc}$ with
$$
 D\partial_\tau v=2v w_i\partial_i v+
                     (Q\delta_{ij}-w_iw_j)\partial_i w_j .
$$
This verifies the signs in eq:loc-solved, including both mixed
terms. L33-02 (3) uses the opposite sign for the scalar named
$\pi$ and the same time flux. Integrating the continuous slope
recovers the height through the faces.

Rescale $y=(z-z_*)/R$, $s=(\tau-\tau_0)/R=\epsilon a$,
$\epsilon=\pm1$, $0\le a\le1/4$, dividing the height by $R$.
Take $R\le1/2$, a working cutoff one on $B_{4R}$, and a
common bound $M$ there. Write $d_l=d_l^{5/3}$ and
$K=\lfloor\log_2(1/R)\rfloor$. For an input block $l<K$
the centered cutoff costs at most $CR2^{5l/6}d_l$ in $H^2_y$.
For $l\ge K$ its constant costs $C2^{-l/6}d_l$ there and
the uncentered part costs $CR^{1/6}2^{-5(l-K)/3}d_l$ in
$L^2_y$ with an additional $C2^{2(l-K)}$ in $H^2_y$.
For the height times the derivative of the cutoff use its
zero central value and the centered spatial slope. The high
gradient blocks after one more derivative cost
$CR^{1/6}2^{-2(l-K)/3}d_l$ in local $L^2_y$.
This gives the kernel $2^{-|l-K-i|/6}$ of eq:loc-block at
output $i$, also on the ball. The weight ratio costs at most
$\sqrt{1+|l-K-i|}$. Young's inequality applies in $\ell^2$
and separately in $\ell^\infty$ on each slice.

Undoing the rescaling gives oscillation $O_M(R^{1/6})$ and
$\|\partial_zP\|_{L^2(B_R)}\lesssim_M R^{2/3}$. The solved
matrix gives the latter for $\partial_\tau P$ as well, with
the fixed state bounds. The mean changes by at most
$C R^{-3/2}R R^{2/3}$. Returning to the center at each end
justifies the single plane $p=P^0(\tau_0,z_*)=P^1(\tau_0,z_*)$
in eq:loc-small with cost $C(M,q_*)R^{1/6}$, using a cutoff
constant velocity and cutoff affine spatial primitive for
each plane difference. There is no derivative of a moving
plane. This does not presuppose later agreement.

Two details in §§3 and 5 of the manuscript also check out.
For $g_l$ at $l\ge K$ the specified extension is exactly the
rescaled packet. An arbitrary extension agrees with that packet
after the interior cutoff. This order of cutoff and projection
justifies the individual block lower bound. The list of order
$K$ separated packets of amplitude $(1+K)^{-2/3}$ has weighted
input cost $O(K^{1/6+1/2-2/3})$ and rescaled Sobolev cost
comparable to $R^{1/6} K^{1/2-2/3}$ for large $K$.
The reduced $c_{30}$ in eq:loc-size covers the residual and
margin. Dividing by $C_0$ covers the actual smooth restart,
and dividing $c_{31}$ by $C_1$ covers the fixed chart limit.
For the topology upgrade use eq:loc-path for a single graph
to identify that limit, then L31 eq:lim-regularity and
eq:lim-height. L33-02b §7 transfers that upgrade on interior
regions of agreement in the weighted class.

## 2. Independent negative residual estimate

Let $S=\kappa_\eta*$ have nonnegative unit mass and support
radius $\eta=2^{-j}$, $j\ge2$. For an extension $V$ as above
set $e=\|V\|_{H^{5/3}}$, $z'=p+SV$, $\delta=V(\cdot-y')-SV$.
The global expression $S\mathcal F(p+V)-\mathcal F(z')$ in
eq:loc-error has just a time row. Taylor expansion and
$\langle\delta\rangle=0$ give eq:loc-covariance, for brackets
averaging over $y'$. On the ball this expression times
$\epsilon$ is the defect of the smoothed local path.
The coefficient differential multiplying the covariance
costs $C(|p|+e)$ on $\dot H^{-1}$ by the product rule on
$\dot H^1$, since its gradient costs $Ce$ in $L^3$. This uses
the state matrix above and the slice inequality of L28.

Write $m_k=\min(1,2^{k-j})$, $\delta_k=P_k\delta$.
Translation and Bernstein give
$$
 \|\delta_k\|_q\lesssim
    m_k 2^{-(1/6+3/q)k}d_k(V)\quad (2\le q\le\infty),
 \qquad
 \|\partial_y\delta_k\|_2\lesssim m_k2^{-2k/3}d_k(V).
$$
In particular $\sum_k\|\delta_k\|_4\lesssim\eta^{11/12}e$.
Two such sums and $\|\partial_y V\|_3\lesssim e$ cost
$C\eta^{11/6}e^3$ in $L^{6/5}$ for the Taylor error.
Here is a separate check on the covariance, with derivative
on input $l$ and undifferentiated input $k$.

* If $k\ge l-3$, use $L^3,L^2$ and then $L^{6/5}\subset
  \dot H^{-1}$. For $k\ge l$ the cost divided by $Ce^2$ is
  $m_km_l2^{-7k/6-2l/3}$. For $k\le j$ this equals
  $2^{-11j/6}2^{-(j-k)/6-(k-l)/3}$. For $k>j$ it is at most
  $2^{-11j/6}2^{-7(k-j)/6-|l-j|/3}$. The bounded additional
  offsets cost only a constant. This includes opposite signs
  returning all the way to zero.
* If $k<l-3$, the product has output radius comparable to
  $2^l$ before multiplication by the coefficient. Pay $C2^{-l}$
  on $L^2$ and use $L^\infty,L^2$. The factor is
  $m_km_l2^{-k/6-5l/3}$. For $l\le j$ its ratio to
  $2^{-11j/6}$ is $2^{-(j-l)/6-5(l-k)/6}$. For $l>j$ the
  ratio is at most $2^{-|k-j|/6-5(l-j)/3}$.

All sums converge absolutely, including $k=0$. Average and
then take the time supremum. The manuscript's alternative
product rule moves the high derivative onto the lower factor
plus a total derivative costing the square of the $L^4$ sum.
It gives the same bound. Neither proof requires a constant
Fourier multiplier on a neighborhood of zero.

For a check of the power take $p=(0,p')$ with $p'\ne0$,
zero height perturbation and velocity $A\psi(y/\eta)$ for a
nonzero smooth compact bump away from the origin and
$A=c\eta^{1/6}$. The solved matrix gives the residual
$$
 \frac{A^2}{\eta(1+|p'|^2)}
 \left[p'\cdot\partial_y
       \big(\kappa*\psi^2-(\kappa*\psi)^2\big)\right](y/\eta).
$$
The variance is nonzero and compactly supported, hence its
directional derivative is nonzero. Testing by
$\eta^{-1/2}g(y/\eta)$ for a fixed compact test with nonzero
pairing costs constant gradient norm and gives size
$c^2\eta^{11/6}$. These are smooth timelike traces for small
$c$ and large $j$. This checks sharpness on unweighted slices,
without any common lifespan assertion.

## 3. Restriction and extension on the moving ball

Use $b$ for the numerical radius of eq:loc-distance,
$1/2\le b\le1$. For a compatible row $U=(f,\partial_y h)$,
take the sum $N_b$ of the $L^2$ distance of $h$ from
constants and the dual gradient norm of $f$ against interior
tests. Both terms decrease under restriction. Under dilation
to the unit ball they have factors $b^{3/2},b^{5/2}$ on
$h(b\,\cdot), f(b\,\cdot)$, respectively. Equivalently the
row $U(b\,\cdot)$ has the single factor $b^{5/2}$. By
Poincaré and density this proves joint continuity for moving
radii and $L^2(B_1)$ rows. In the global estimate one may
take $C_{\rm res}=\sqrt2$ with Euclidean component norms.
Indeed the spatial primitive after Fourier inversion has
$L^2$ norm $\|U_{\rm sp}\|_{\dot H^{-1}}$, while velocity
tests extend by zero. No global negative norm is imposed on
either individual datum.

For a radial reconstruction $\sum c_i F((b-it)\omega)$
outside the sphere, matching the two jets for the primitive
requires $\sum c_i(-i)^k=1$ for $k=0,1,2$. Pulling back
the exterior velocity pairing adds the adjoint factor
$c_i(b+s/i)^2/[i(b-s)^2]$ at inward depth $s=it$,
with the cutoff evaluated at $s/i$. Its boundary trace cancels
the interior test precisely for $\sum c_i/i=-1$.
The proposed four coefficients give sums
$$
 -10+40-45+16=1,\quad
 10-80+135-64=1,\quad -10+160-405+256=1,\quad
 -10+20-15+4=-1 .
$$
The smallest radius in the reflection is $3/8$. All changes
of variables and their inverses have bounded derivatives
through order three and Jacobians bounded away from zero.
The combined test vanishes linearly at the sphere. Its
gradient costs $C(\|\partial_y\psi\|_2+\|\psi\|_{L^2(B_2)})$
and the last term is controlled by Sobolev. Removing a collar
of width $\lambda$ costs $O_\psi(\sqrt\lambda)$ in gradient.
The dual velocity bound follows. For the other row subtract
the height mean before reflection. Use the global $L^2$ bound
on its extension for the negative estimate and Poincaré for
the $H^1,H^3$ estimates on the primitive. Matching through
order two removes all interface distributions through order
three. Blending back the actual values in an exterior collar
costs $O_F(\sqrt\lambda)$ in $H^3$ for fixed smooth scalar
data by Taylor expansion through order two. Compact support
controls the velocity correction in $\dot H^{-1}$.

A velocity $\lambda^{-1}\psi((b-|y|)/\lambda)$
with nonnegative bump supported in $(1,2)$ has interior
dual norm $O(\sqrt\lambda)$ by the radial fundamental theorem
from the boundary. Its zero extension has a fixed lower bound
by testing with a cutoff one on $B_1$. Scaling the amplitude
to fit any prescribed positive Sobolev threshold leaves the
ratio unbounded. Thus the negative moment addresses a real
failure of the simpler extension.

Applying the integer estimates to compatible input block $k$
gives the factors $2^{5(l-k)/3}$ at $l\le k$ and
$2^{-(l-k)/3}$ at $l>k$ in eq:loc-rwindow. The weight ratio
is bounded by $\sqrt{1+|l-k|}\,2^{|l-k|/32}$, still summable
against this kernel. The $H^2$ approximation controls $R_j$
uniformly since $\sup_{j,l}2^{-l/3}\omega_{jl}<\infty$.

## 4. Constants and short launches

Fix the exponents of eq:loc-gap. Let $C_{\rm ch}\ge1$ bound
both slice changes for $R_j$ and $\dot H^{-1}$, and let
$c_*,C_*$ be the constants of L32 Lemma 3. In eq:loc-chart
$dx=(\det D_p)dy$, $\xi_y=D_p^T\xi_x$, and the velocity is
$n_p^{-1}(V_0-\beta_p\cdot V_{\rm sp})$. The bounded family
gives bounded block overlap including zero and comparable
radii in the homogeneous integral. Since $0<n_p\le1$, a
duration $h_j$ in rescaled physical time fits on either
normalized half. One may take
$$
 c_2=c_*/C_{\rm ch},\qquad
 C_3=\max(1,C_*C_{\rm ch}^2),\qquad
 c_b=c_2/(2+4C_2),
$$
where $C_2$ is the cost in eq:loc-rwindow. For inputs of
size $c_b$ the first trace plus the reflected difference
costs $(1+2C_2)c_b=c_2/2$ before collar approximation.
This leaves room to launch it smoothly. L30 Lemma 1 on the
physical cone identifies its slope with the second on
$B_{b-d_*}$. Comparing the added trace globally to the
first, then sending the collar width to zero, gives
eq:loc-short with $C_b=C_{\rm res}C_3C_D$ where $C_D$ is
the negative extension constant. This uses no limit of
solutions and no exterior estimate of the original difference.
The smooth agreement uses the physical side covector
$d\tau+\epsilon\,d|z-z_*|$ with the nonnegative flux of
L30 eq:ball-side for either sign.

For $b(a)=1-2^{-j}-a$, $a\le1/4$, smooth the extended data
and consider their distance $D(a)$ on $B_{b(a)}$. It is
continuous, lies initially at zero by kernel support and
uses only radii in $[1/2,1]$. If $D(a)\le2^{-\theta j}$,
the reflected difference has negative norm $\le C_D D(a)$.
For $l\le a_1 j$ this bounds its weighted block by
$C\sqrt{1+j}\,2^{(8a_1/3-\theta)j}$, including $l=0$.
At larger indices the middle weight is bounded by the
exponential taper. The other two controls for each reflected
input are $H^{5/3}$ and $2^{-j/32}H^{5/3+1/32}$ by kernel
decay before reflection and the two-sided summable kernel
afterwards. Only the first graph needs the weighted supremum.
Thus take $\delta_0$ small, then $j$ large for a bound
$c_b/(2C_3)$, then smooth the collars to obtain $c_b/C_3$.
Every true smooth restart now meets $c_b$.

## 5. Signs, target and exit

On $[a_-,a_+]$ of length at most $h_j$ use the notation
of eq:loc-dualstep. From face $\epsilon(a+h)$ the remaining
duration is $a_+-a-h$ and
$$
 b(a+h)-(a_+-a-h)=b(a_+).
$$
The original smooth graph from $\epsilon a$ and its restart
agree by L30 on their common interval. For fixed $a,j$ a
positive exterior collar identifies that launch with the
smoothed path there. It covers $B_{b(a+h)}$ for all sufficiently
small negative $h$ too. On this fixed neighborhood the
difference at $\epsilon(a+h)$ equals $h\epsilon f_j+o(|h|)$
in $L^2$, using the global expression of §2 at $a$ and
increasing-time velocity for both signs. Restrict the pure
time residual in the negative norm and the remainder in $L^2$.
No regularity of the choice of collars is needed.

Let $C_f$ bound $2^{11j/6}\|f_j\|_{\dot H^{-1}}$ uniformly
on both paths. Then the upper right derivative of the distance
to the fixed-target launch from $a_-$ is at most
$C_b C_{\rm res} C_f 2^{-11j/6}$. Continuity follows from
both signed increments. Subtract this slope times $a-a_-$
and an additional $\delta(a-a_-)$, $\delta>0$. A positive
terminal value forces a minimum before the terminal time,
contradicting the negative upper right derivative. Let
$\delta\downarrow0$. Use the result on each path and
eq:loc-short once between the initial launches. In
eq:loc-dualiter one may take
$$
 C_4=\max(2,C_b,2C_b C_{\rm res} C_f).
$$
Up to a first threshold contact there are at most
$1+(1+j)b_*$ steps. The sum of their lengths is at most
$b_*$. Thus from zero distance
$$
 D(a)\le b_* C_4^{1+(1+j)b_*}2^{-11j/6}
          =o(2^{-\theta j})
 \quad\text{if}\quad b_*\log_2 C_4<11/6-\theta.
$$
This excludes contact for large $j$. On each fixed smaller
ball use monotonicity and strong spatial convolution in $L^2$,
then exhaust the cone. There is no estimate of a discarded
tail across a moving boundary. A finite compact cover permits
one $R<L-d$ and $b_*>0$ throughout. At elapsed time $t$,
centers within distance $L-t-R$ of $z_*$ cover the next
$B_{L-t-h}$ by their $B_{R-h}$, $0<h\le b_*R$. Iteration
and continuity give the closed cone, with one height constant.

## 6. First failure without the weight

For two unweighted paths, even with agreement, admission
would require a replacement for the reference estimate
$$
 \sup_{j\gg1}\sup_{l\le a_1j}
   \sqrt{1+l}\,d_l(W_j^0(0))\ \lesssim\ \delta_0 .
 \tag{D1}
$$
As a consequence of the unweighted hypotheses this is false.
Take both paths equal to the §9 null wave
$\phi=f(z_1+\tau)$ with
$$
 f'(x)=\sum_{n\ge1} l_n^{-1/4}2^{-5l_n/3}\cos(2^{l_n}x),
 \qquad l_n=2^n .
$$
It is $C^2$, $Q=1$, and the flux equation reduces to the
flat wave equation. For any nonzero compact smooth cutoff,
the $i$th localized block of a single term costs
$C l_n^{-1/4}2^{-|i-l_n|}$ in $d_i$, by $L^2$ and four
derivatives. The sequence of amplitudes is square summable.
At $i=l_n$ the multiplier tends to one at both translates
of the cutoff transform, since $\chi(\pm e_1)=1$ and
$\chi(\pm2 e_1)=0$. Their overlap tends to zero uniformly in
the phases. The remaining terms cost $o(l_n^{-1/4})$ by
separation. Thus the selected weighted blocks diverge on
every interior cutoff.

Indeed (D1) at any fixed small $R$ would give a contradiction.
The reflected $W_j^0(0)$ are bounded in $H^{5/3}$ by the
unweighted estimates. A weak subsequential limit has every
weighted block bounded by lower semicontinuity since each
fixed $l$ is eventually tested. On $B_1$ the limit is the
rescaled initial slope minus $p$ by interior convolution.
Interior cutoff, fixed dilation and addition of the smooth
localized plane preserve the weighted supremum by the
kernel of §1 and bounded index overlap. This contradicts
the exact wave. This test concerns admission by (D1) alone.

Under the one-sided weight but **unequal** data the open
quantitative question remains
$$
 \|P^1(\tau_1)-P^0(\tau_1)\|_{L^2(B_{R-|\tau_1-\tau_0|})}
 \stackrel{?}{\lesssim}
 \|P^1(\tau_0)-P^0(\tau_0)\|_{L^2(B_R)} .
$$
Even if the launches were admitted, iteration retains
$C_4^{1+(1+j)b_*}D(0)$. The argument above supplies no
uniform comparison of this kind or unweighted construction.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L33.md) | After (L33.2) | BEB53F0AE701 |
| [Conventions](../notes/notation.md) | Slopes and spatial blocks | F19C3033D2F3 |
| [Physical traces](L33-02-target.md) | (3)–(9), §6 | 11F2E23D0273 |
| [Dual derivation](L33-02b-localdual.md) | §§1–7, (1)–(11) | A55B711461D8 |
| [Manuscript](../tex/local.tex) | §§6–9, lines 521–894, dependencies §§1–5 including lines 269–285 and 404–423 | 3336B178A42D |
| [Jacobi](../tex/jacobi.tex) | §2 Lemma 1 proof, slice inequality | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | §3 duality and eq:cmp-mult | 55FF8359763C |
| [Physical balls](../tex/balls.tex) | Lemmas 1, 3, eq:ball-mean, eq:ball-chart, eq:ball-room | 349BA2C1F077 |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-regularity, eq:lim-height | 7E3A111AEA50 |
| [Short smooth flow](../tex/uniqueness.tex) | §5 Lemma 3, eq:path-gap, eq:path-window, eq:path-flow | 6963A4D21C4D |
