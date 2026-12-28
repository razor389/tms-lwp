# D70 · Conserved second data and ordinary comparison

25 December 2026 · [Question](D70.md) · [Local proof](../tex/densities.tex) · [General comparison](../tex/second.tex) · [Draft](../review/D70.pdf#page=760)

## Conclusion and hypotheses

In graph coordinates let $dU=(v,p)$, $p=\partial_y U$,
$\pi=v/\sqrt{1+|p|^2-v^2}=-\mathcal J^0$ and
$H=\sqrt{(1+\pi^2)(1+|p|^2)}$. For a real smooth germ
$F(0,0)=0$, $F_\pi(0,0)\ne0$, the answer to
[(56.29)](../review/D70.pdf#page=759) is precisely
$$
       F=c\pi+\beta\cdot p+\pi\gamma\cdot p+d(H-1),
       \qquad c\ne0 .
$$
[Theorem 57.1](../review/D70.pdf#page=760) makes this
equivalent to the existence of smooth fluxes depending only
on $(\pi,p)$. It suffices to test against zero with zero
initial integral of $F$. The statement uses smooth compact
ordinary data in a fixed sufficiently small open
$\mathcal H^{7/3}$ ball about zero, without a bound on the
radius of support. For every other germ in this class the
optimal factor is of order $\sqrt{1+\log(1/\nu)}$ as
$\nu\downarrow0$. Lower constants can depend on the ball.
For a function with an arbitrary constant term use the
criterion on $F-F(0,0)$.

[Theorem 58.1](../review/D70.pdf#page=769) gives comparison
from any time in the larger class of Theorem 54.1 when the
two states stay in a compact convex region with
$F_\pi\ne0$. For a germ it suffices to require small
initial slope suprema as well. For comparison on **every**
bounded strict timelike range the uniform list reduces
to $F=c\pi+\beta\cdot p$ by
[Corollary 58.2](../review/D70.pdf#page=777).
The quantifiers in these two classifications differ.

## The missing implication in D70

1. [Theorem 48.1](../review/D70.pdf#page=613) on the
   zero plane controls $dU$ in $L^\infty_I H^{4/3}$ and
   gives the order zero comparison on each half of $I=[-1,1]$.
   The initial threshold is common to all higher orders.
   The graph equation gives
   $\pi_\sigma=\partial_j H_{p_j}$, $p_{i,\sigma}=\partial_i H_\pi$.
   The densities are relative to $dy$, with
   $\sqrt Q\,\mathbf g^{00}=-H$ and
   $\sqrt Q\,\mathbf g^{0i}=\pi p_i$.
   [Page 761](../review/D70.pdf#page=761) gives the fluxes
   with the sign $F_\sigma=\partial_j G^j$.
   The $H-1$ law, with flux $\pi p$ bounded in magnitude by
   $H-1$, gives finite propagation directly in both directions.
2. For smooth compact $h$, the coefficient of $\log(1/\nu)$
   in $\|h\|_{-1,\nu}^2$ is
   $|\mathbb S^1||\widehat h(0)|^2$ by
   [(57.6)](../review/D70.pdf#page=762). Thus the restricted
   comparison against zero forces the integral of $F$ to stay
   zero if initially zero.
3. The input ball does not bound $\int F$. A fixed comparison
   bump with small amplitude need not match an arbitrarily
   large integral. For any compact datum in the open ball,
   write $m=\int F$ and take a disjoint zero-height patch.
   Prescribe its momentum by [(57.8)](../review/D70.pdf#page=763)
   using the inverse of $z\mapsto F(z,0)$ on the profile
   $-m\ell^{-2}\eta((y-y_*)/\ell)$ with $\int\eta=1$.
   The patch cancels the integral exactly and costs
   $O_F(|m|/\ell)$ in ordinary $H^2$ velocity.
   Its own integral derivative vanishes at zero since each
   remaining term is the spatial derivative of a primitive.
   Disjointness gives additivity at zero. We obtain, without
   an initial mean constraint,
   $$
     \mathcal D_F(\pi,f)=\int (F_\pi\partial_j H_{p_j}
                       +F_{p_i}\partial_i H_\pi)\,dy=0 .
   $$
4. Vary the initial $\pi$ freely at fixed $f$. In
   [(57.9)](../review/D70.pdf#page=764) the $\partial_i\pi$
   terms cancel and the mixed terms are skew against
   $\partial_i p_j=\partial_j p_i$. Cutoff polynomial data
   realize the state and every small symmetric Hessian.
   Hence $F_{pp}=\Lambda H_{pp}$ with
   $\Lambda=F_{\pi\pi}/H_{\pi\pi}$. The rank two matrix
   $H_{pp}$ forces $\partial_p\Lambda=0$.
   Substituting [(57.11)](../review/D70.pdf#page=765)
   gives $((1+\pi^2)\Lambda')'=0$ and two affine coefficients.
5. The first variation alone would retain
   $F_*=H\arctan\pi$. Set $\pi=0$ and choose a radial
   height with $q=f'\le0$ supported in $1<s<2$ and nonzero.
   The original derivative becomes
   $|\mathbb S^1|\int(q-\arctan q)\,ds<0$ by
   [(57.13)](../review/D70.pdf#page=766). This removes the
   extra term. The displayed family has the explicit
   flux [(57.5)](../review/D70.pdf#page=761).

## The two upper estimates and sharpness

- In the small ball the inverse of the triangular matrix
  [(57.14)](../review/D70.pdf#page=767) acts on the unit
  $H^{-1}$ space by the $H^1$ product rule.
  The input height bounds its spatial differential in
  that space. Use (48.3) on each half with scale one.
  Above frequency one this suffices, and below one the
  spatial derivative on the flux absorbs the weight.
  For general $F$ subtract its linear part. The remaining
  averaged derivative is in $H^1$ by the global slope
  bound. Testing each face against this coefficient times a
  low exponential gives [(57.16)](../review/D70.pdf#page=768).
  The radial integral costs a single logarithm in the
  squared norm. If the classification fails on every
  neighborhood, the contrapositive gives arbitrarily small
  data with $\mathcal D_F\ne0$. Apply the disjoint correction
  once, independently of $\nu$. The resulting mean gives
  the matching lower bound in either time direction.
- For the larger class assume [Theorem 54.1](../review/D70.pdf#page=722),
  in particular $R^{1/3}\|P\|_{\dot H^{4/3}}\le1$ on each graph.
  A large dilate can make the preceding $H^1$ coefficient
  cost diverge. Instead use [Theorem 55.1](../review/D70.pdf#page=736)
  to restart the **unit** comparison on a fixed short
  scale, then integrate once across the full time difference.
  [Pages 770–772](../review/D70.pdf#page=770) give the
  range test, the interval count and the homogeneous
  $H^{-1}$ increment of $Y=\Delta(\pi,p)$.
  Write $W_F=\Delta(F,p)=CY$. In
  [(58.8)](../review/D70.pdf#page=775) hold the smoothed
  final matrix fixed. Pair the $Y$ increment against the
  gradient of the product test and the initial $W_F$ with
  its full weight. Use (56.12)–(56.13) also for products
  at distinct times. No weighted single-slice inverse is
  assumed. [Page 776](../review/D70.pdf#page=776) gives the
  physical factor $R^{2-b}$ for both entries. The lower
  bound for small balls here uses unit coordinates.
- Globally, if $F_\pi$ vanishes at one state, a plateau
  with momentum changed by $\delta$ gives initial cost
  $O(\delta^2)$ and height separation at least $c|t\delta|$
  on an inner ball by [Theorem 50.2](../review/D70.pdf#page=673).
  This defeats any finite bound even at fixed $A,q_*,M$.
  Otherwise the same classification on all of $\mathbb R^3$
  eliminates $\gamma$ by setting $\pi=0$ and eliminates
  $d$ by allowing arbitrarily large $|p|$. For an excluded
  nondegenerate $F$ choose compact data with nonzero integral
  derivative and zero initial integral. Fix $A,q_*$ first,
  dilate once as in [(58.16)](../review/D70.pdf#page=779),
  then take $R=c(A,q_*)(1+M)^{-3}$, $M\ge1$.
  This gives [(58.17)](../review/D70.pdf#page=780) for all
  $0\le b\le1$ with those same bounds.
- [Proposition 58.3](../review/D70.pdf#page=781) improves the
  factor to $C(1+h^{1/3}\mathcal L_b(\nu))$ for times within
  $h\le1$ in unit variables. Keep the output cutoff at one.
  Move the coefficient cutoff to $\lambda\simeq h^{-1}$.
  The high coefficient costs $\lambda^{-1/3}$ by cancellation.
  For the low part [(58.20)](../review/D70.pdf#page=782)
  costs $\lambda^{2/3}$ on a differentiated matrix.
  It always comes with an integration of length at most $h$.
  No optimality in $h$ is claimed here.

## Review and next calculation

Independent geometric and analytic derivations and an initial
referee agreed on the classification and the sharp loss at
fixed observation length. Fresh readers separately checked
the local argument, the extended comparison, the global tests
and the short time bound. We added the explicit dependency
for removing the global $L^2$ bound and corrected the local
exclusion test for functions with a nonzero constant term.
There is no new external paper estimate. These arguments
depend on the draft inputs specified above. The full
well-posedness argument still awaits human verification.

The next lower bound is [(58.21)](../review/D70.pdf#page=783).
[D71](D71.md) records the question and unreviewed leads for
the ordinary velocity and the extra candidate $F_*$.
