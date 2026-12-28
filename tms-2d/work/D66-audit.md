# D66 · Small extensions and local domains of dependence

25 December 2026 · [Question](D66.md) · [Section 50](../review/D66.pdf#page=664) · [Source](../tex/localgraphs.tex) · [Next step](D67.md)

## The extension and the application

[Theorem 50.1](../review/D66.pdf#page=664) gives a stronger bound
than [(49.36)](../review/D66.pdf#page=663). Work in physical
harmonic graph coordinates with $P=d\phi$ and $dt\,dx$.
Assume the local class of [Theorem 46.1](../review/D66.pdf#page=562)
with $\gamma=1/3$, up to either time face. On a compact set
use a finite cover with room and $M_{\rm loc}$ bounding the
localized slopes in $L^\infty_t H^{4/3}_x$. At any center
$(a,y)$ write $p=P(a,y)$. For $\chi\in C_c^\infty(B_5)$
equal to one on $B_4$, set
$$
\begin{aligned}
 G(s,z)&=\chi(z)\left(
  \frac{\phi(a+Rs,y+Rz)-\phi(a,y)}{R}
                      -p_0s-p_{\rm sp}\cdot z\right),\\
 \sup_s\|G[s]\|_{\mathcal H^{7/3}}&\lesssim R^{1/3}M_{\rm loc}.
\end{aligned}
$$
The estimate holds for both signs of $s$ up to $|s|=1$
in the available slab, uniformly as $R$ decreases. It includes
the constant height correction. No strictly positive margin
is needed for the norm estimate. For $|p|\le A_1$ and
$Q(p)\ge q_1>0$ identification with the constructed graph
uses the uniform smallness in [(50.14)](../review/D66.pdf#page=671).

[Theorem 50.2](../review/D66.pdf#page=673) proves the comparison
assertion of [Theorem 1.1](../review/D66.pdf#page=4), conditional
on the earlier sections. This yields uniqueness against any
strict solution in that local class on its domain of dependence.
The manuscript still needs the assembly of a whole-space solution
for arbitrary data and the corresponding continuity and stability
estimates.

## Calculation on one slice

With $W=(v,\partial_z f)$ on $B_6$, use
$$
 D_\gamma(W)^2
 =\|\partial_z W\|_{L^2(B_6)}^2+
   \iint_{B_6^2}
      \frac{|\partial_z W(z)-\partial_z W(w)|^2}{|z-w|^{2+2\gamma}}
             \,dz\,dw .
$$
For $1/3\le\gamma\le3/8$, subtract the mean on $B_{11/2}$.
Poincaré and [(50.7)](../review/D66.pdf#page=666) control the
localized slope difference in $H^{1+\gamma}$. The zero
extension uses a gap to the outer boundary. Embedding allows
$W(0)$ in place of the mean. Integration on radii controls the
height remainder $F=f-f(0)-\partial_z f(0)\cdot z$ in $L^\infty$.
The term $(\partial_z\chi)F$ is controlled even in $H^2$.
The result [(50.6)](../review/D66.pdf#page=665) also allows an
even probability average of $f$ in place of $f(0)$.
Affine heights with constant velocity give zero. For $f=0$,
$v=z^1$, omission of the $L^2$ derivative would make the
right side zero while the velocity extension is nonzero.

For $U_R(z)=U(y+Rz)$ use the exact squared weights in
[(50.8)](../review/D66.pdf#page=667). The global homogeneous
norm scales by $R^\gamma$. The low derivative requires a
separate estimate. On the rescaled frequency ball it costs
$$
 \|\partial_z\Pi_{\le1}U_R\|_\infty
 \lesssim \left(\int_0^1\rho^{1-2\gamma}\,d\rho\right)^{1/2}
                    \|U_R\|_{\dot H^{1+\gamma}} .
$$
Use this on $B_6$ and global Plancherel above one. The split
is on the spatial input at physical radius $R^{-1}$. The
compact annular velocity in [(50.16)](../review/D66.pdf#page=672)
attains $R^{1/3}$ for a bounded family of exact smooth graphs
from [Theorem 48.1](../review/D66.pdf#page=613). The power for
one fixed global slope can improve to little $o$ by density.

## Time dependence and weak traces

Use the cutoffs of [(46.4)](../review/D66.pdf#page=562), both
one on the intermediate cylinder. The actual time oscillation
at the center costs $CM_{\rm loc}R^{1/3}|s|^{1/3}$. Integration
of the central velocity in [(50.10)](../review/D66.pdf#page=668)
costs at most $\tfrac34 CM_{\rm loc}R^{1/3}|s|^{4/3}$ in the
scaled height. This absorbs the actual oscillation. An arbitrary
larger chosen modulus need not satisfy this rate.

There is a direct local version. Let $W_s=P(a+Rs,y+Rz)$,
$D_s=D_{1/3}(W_s)$, and take a fixed smooth spatial
probability average $m(s)$ of $W_s$ on $B_1$. By
[(46.3)](../review/D66.pdf#page=562),
$|\partial_s W_s|\lesssim|\partial_z W_s|$ almost everywhere
with no factor of $1/Q$. Thus $|m'(s)|\lesssim D_s$ and
$|W_s(0)-m(s)|\lesssim D_s$. This proves
[(50.11)](../review/D66.pdf#page=669),
$$
 \|G[s]\|_{\mathcal H^{7/3}}\lesssim
     D_s+D_0+\int_{\min(0,s)}^{\max(0,s)}D_\sigma\,d\sigma .
$$

At fixed $R$ the two [ordinary entries](../review/D66.pdf#page=670)
inherit weak continuity at order $7/3$ and strong continuity
at every lower order. On $B_4$ the full slope is $W_s$.
The physical weak pairing equals $R^2$ times the scaled one.
The cutoff error never enters that region. With the reduced
threshold $K_*d_0<c_0/2$ of
[Theorem 49.1](../review/D66.pdf#page=641) take
$\rho=4$, $b=\tau=1$, $Y=G[0]$. This proves
[(50.2)](../review/D66.pdf#page=664) on $B_{4-|s|}$.
[Recovery](../review/D66.pdf#page=671) gives strong local
$C_t^j H_x^{7/3-j}$, $0\le j\le2$, on the strict set.
The [contact example](../review/D66.pdf#page=580) with
$m_0=5$ prevents removing strictness here.

## Comparison and the closed causal base

On a compact truncated round cone, take the first slope
bounds on the cone and a common $R$ for both graphs. At
each new point $y$ use the previous time slice. The heights
agree on an open ball about $y$, so both full slopes agree
at $y$, giving the second graph a strict center. For a step
$h\le R$ choose $\rho$ by
[(50.18)](../review/D66.pdf#page=673). Both initial restrictions
agree on $B_\rho$. Compare both with the first extension
by Theorem 49.1. The radius $\rho$ can depend on the point.
The step size is independent of the width of prior agreement.
A finite partition reaches the exact terminal slice, and
exhaustion in the initial radius gives the open cone. The
[null wave and slit](../review/D66.pdf#page=674) test speed
one and the need for a common domain along the past.

[Theorem 50.3](../review/D66.pdf#page=675) uses all partial
causal paths of the first graph to a given tip, with compact
union in the common domain and first graph strict on it.
For the last short step to $x$, use the velocity ellipse
[(47.10)](../review/D66.pdf#page=588) at the tip. At
$V=-\iota\beta_*$ the squared lifted speed is $1-n_*^2$.
The earlier base contains a ball of radius $m_*h$ about
$\xi=x+\iota h\beta_*$. Using $x$ itself here would fail
on the [tilted plane](../review/D66.pdf#page=676).
Agreement almost everywhere on the base gives pointwise
agreement of the full jets at $\xi$. Both representations
are available there. For every short causal path, at elapsed
time $u$ from that center,
$$
       |\gamma(l+u)-\xi|\le 2h-u<4R-u.
$$
Thus the short constructed base belongs to the actual earlier
past. Use [Theorem 48.2](../review/D66.pdf#page=622) and
induct. This also yields a path in the
[closure of disagreement](../review/D66.pdf#page=678) from any
tip of disagreement, without a pointwise assertion along the
limit. [Corollary 50.4](../review/D66.pdf#page=679) uses the
[fixed duration displacement](../review/D66.pdf#page=655)
and the strict collar argument of
[Corollary 48.3](../review/D66.pdf#page=628) for moving sides.

## Higher regularity and contact

For each finite $\sigma\ge7/3$ at a strict point the local
$\mathcal H^\sigma$ pair condition on its slice is equivalent
to $C_t^j H_x^{\sigma-j}$ on a neighborhood for $j=0,1,2$.
In [Theorem 50.5](../review/D66.pdf#page=680), if every point
of the earlier short base is regular, choose a cutoff $\eta$
equal to one on an open neighborhood of this compact base.
Replace the lower order extended data $X$ by
$$
      Y_j=\eta X+(1-\eta)\mathsf S_j X .
$$
For fixed cutoff this converges in $\mathcal H^{7/3}$ while
each pair belongs to $\mathcal H^\sigma$. Only the smoothing
index depends on derivatives of $\eta$. The time step stays
fixed. For [nearby tips on the same slice](../review/D66.pdf#page=681)
the first bases remain in the open set by compactness of
lifted paths. Theorem 48.2 and the higher order flow then
give regularity there. At a singular tip choose a singular
predecessor on each short base. Refining the partitions gives
a [causal curve of singular points](../review/D66.pdf#page=682).
This is a statement in space and time about Sobolev regularity,
without a microlocal or null geodesic conclusion.

In [Corollary 50.6](../review/D66.pdf#page=683) construct from
one earlier slice first. When $D_{1/3}$ of the rescaled slope
on that slice is sufficiently small, the resulting strict
reference excludes contact throughout the indicated cone
for any local solution there. The threshold depends on
the center bounds $A_1,q_1$. Contact forces
[(50.31)](../review/D66.pdf#page=684), in particular a lower
bound of order $R^{-1/3}$ on every homogeneous slope extension
norm with these bounds fixed. This does not yield blowup of
that norm as the center margin degenerates.

## Review and remaining dependency

Independent slice and geometric calculations and a separate
referee pass checked the scaling, localization, both signs
and the contact exception. After derivation we compared with
[D21e §§1–3](D21-domain.md). The extensions and round comparison
agree. The direct local average and shifted earlier ball use
the later manuscript estimates. Two fresh reviews of the
written section checked the extension, the causal quantifiers,
regularity propagation and contact test. The final text makes
explicit the induction on moving sets and the open neighborhood
where smoothing is suppressed. No external paper result was
added. The new arithmetic checks include 135 rational cases
for rescaled polynomial jets and shifted feet. These checks
leave the analytic argument for human verification.

[D67](D67.md) starts at [(50.33)](../review/D66.pdf#page=685).
The upper bound at order $7/3$ follows by finite overlap.
All higher real orders, the reverse estimate and the separate
affine terms are the next steps toward reconstruction.
