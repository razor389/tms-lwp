# D68 · Uniform comparison and ordinary stability

25 December 2026 · [Question](D68.md) · [Section 53](../review/D68.pdf#page=712) · [Section 54](../review/D68.pdf#page=722) · [Next](D69.md)

## Conclusions and scope

Under the earlier manuscript estimates, [Theorem 53.1](../review/D68.pdf#page=712)
proves [(52.22)](../review/D67.pdf#page=711) for $0\le b\le1$
and gives [Proposition 1.2](../review/D68.pdf#page=5).
[Theorem 54.1](../review/D68.pdf#page=722) also gives
[(1.6)](../review/D68.pdf#page=5) with the ordinary Sobolev
weights. This goes beyond the requested first reduction at low
velocity. The proof uses both individual initial slope bounds
$R^{1/3}\|P\|_{\dot H^{4/3}}\le1$, automatic at the prescribed
scale. No difference estimate from D23 is assumed.

The physical data have height order $s\ge7/3$ in two space
dimensions, $|P|\le A$ and $Q(P)\ge q_*>0$. The common scale
is $R=c(A,q_*)(1+M)^{-3}$. All further choices of smallness
in the construction use only $A,q_*$ and fixed cutoffs.
The trace order $b$ measures the difference of two solutions.
The sharpness assertions below concern this comparison.
They give no threshold for existence or uniqueness in $s$.
The proposed theorem and its dependencies await human review.

## One patch and the two plane choices

Use $\sigma=t/R$, $y=x/R$, $w=U-\widetilde U$,
$w[0]=(g,v_*)=(\Delta f,\Delta v)$. Take $c_i=\int\eta T_i g$
and use the local cost $q_{i,b}$ of
[(53.3)](../review/D68.pdf#page=713), with the constant
subtracted inside the height cutoff. The mean slope difference
tests $T_i v_*$ against $\eta$ and $T_i g-c_i$ against
$-\partial_z\eta$. These pairings include $H^{-1}$ for
the velocity at $b=0$. Replacing the two mean slopes by
point values costs $2C\epsilon$ with $\epsilon$ bounding
the individual local sizes at order $7/3$.

Choose the separation threshold $\rho$ first and $\epsilon$
second, with $2C\epsilon\le\rho/2$, $\epsilon\le\rho$ and
$C_1\epsilon+C_2\rho<c_0/2$. Use the smaller domain of
[Section 48](../review/D68.pdf#page=617).

- For $|\Delta p_i|\le\rho$ keep the first plane and the two
  separate mean heights. The sign in
  [(53.6)](../review/D68.pdf#page=714) subtracts the difference
  of the planes from the second cutoff pair. Its high norm
  costs $O(\epsilon+\rho)$ including the cutoff derivative.
  The difference of the new pairs equals
  $(\chi(T_i g-c_i),\chi T_i v_*)$. Both full graphs agree
  with the respective originals on $B_3$ up to the faces
  by [Theorem 50.2](../review/D68.pdf#page=673) with initial
  radius four and duration one.
- Apply [(48.3)](../review/D68.pdf#page=613) on the two
  halves separately with $\tau=1$. The entire slab would
  exceed the permitted length. Apply
  [(48.11)](../review/D68.pdf#page=618) from any time in the
  observation interval, using the resulting half-order trace
  bound. This treats closed intervals of length $0<h\le1$,
  including those crossing or missing zero.
  [(48.43)](../review/D68.pdf#page=638) also suffices after
  centering. It improves a velocity input weight for the
  observation and still charges the height.
- For $|\Delta p_i|>\rho$ the average controls both the
  difference of plane slopes and $\epsilon$. The separate
  [flow estimates](../review/D68.pdf#page=704) at $7/3$
  bound both remainders. The affine slope difference adds
  its spatial linear part and its time derivative. The
  mixed costs have spare powers $h^{1/10}$ and $h^{1/14}$.
  In either case restore the constant only through $c_i$.

The [tests on page 720](../review/D68.pdf#page=720) show
why a direct weak bound on a point sample fails, even on
small data, and realize two admissible planes with a
nontimelike midpoint by compact data. The concentrated
mean-zero bump includes $b=0$.

## Summation and ordinary mixed norms

Synthesize both entries at orders $b,b-1$ by
[(51.6)](../review/D68.pdf#page=688) and
[(51.20)](../review/D68.pdf#page=698). The patch estimates
bound the supremum in time before the square sum.
For $(m,r)=(20/3,5),(8,14/3)$ use finite overlap and
the triangle inequality in $L^{m/2}L^{r/2}$. The physical
trace factor is $R^2$ in $W_R^b$. The observation acquires
$R^{1+1/m+2/r}=R^{3/2+\alpha}$ with $\alpha=1/20,3/56$.
The missing powers $R^{9/20},R^{25/56}$ give
[(1.5)](../review/D68.pdf#page=5). The rescaled small
solutions of [(53.16)](../review/D68.pdf#page=721) attain
the interval and dilation powers, in either time direction.

The stronger sum [(53.12)](../review/D68.pdf#page=718)
costs only $E_b^2=\|dw(0)\|_{H^{b-1}}^2$. On the high
input recover the height from its derivative. On the
low input use weighted Poincaré before applying the cutoff.
Synthesize the differentials of the centered differences.
Differentiating their partition sum would introduce a
derivative of the weighted sum of constants. For observations
restore that sum in $L^r$ by $\ell^4$ and the spatial
embedding $\dot H^{1/2}\subset L^4$. This gives
[(53.14)](../review/D68.pdf#page=719) without requiring
the global homogeneous slope bounds.

## The velocity increment

For $a=1-b$, $0\le a\le3/4$, the stronger statement is
$$
 \sup_I\|dw(\sigma)-dw(0)\|_{\dot H^{-a}}
                       \lesssim_b\|dw(0)\|_{H^{-a}} .
$$
A comparison of the two norms at one face loses $R^{-a}$
on an output near frequency zero. The following steps avoid
that loss.

1. For each graph the initial gradient of the slope is
   in $L^{8/3}$ by [(54.3)](../review/D68.pdf#page=723).
   The two terms before optimization are
   $r^{-1}\|W\|_\infty$ and $r^{1/3}$ times the pointwise
   fractional difference density of $\partial_y W$.
   Its $L^2$ norm costs $\|W\|_{\dot H^{4/3}}$.
   Apply [(50.6)](../review/D68.pdf#page=665) on the unit balls.
   The low derivative term is now in $\ell^{8/3}$ and the
   fractional term in $\ell^2$. Summing the local flow bounds
   gives [(54.4)](../review/D68.pdf#page=724), including the
   ordinary acceleration. A global bound on the low slope
   derivative in $L^2$ is unnecessary.
2. Write $V=dU$, $\pi=V_0/\sqrt{Q(V)}=-\mathcal J^0(V)$.
   In [(54.8)](../review/D68.pdf#page=726) the differences
   $Y=\Delta(\pi,V_{\rm sp})$ satisfy
   $\partial_\sigma Y=\partial_j G^j$. Take divided
   differences of the forward maps after smooth extension
   off the strict range. Use the globally smooth inverse in
   momentum variables for $dw=B Y$. The coefficients are
   bounded, with derivatives and time increments in $L^{8/3}$.
   They are $H^{-a}$ multipliers by $H^1\subset L^8$,
   interpolation and duality.
3. For a low test $Z$ put $H=B(\sigma)^T Z$.
   The difference $Y(\sigma)-Y(0)$ pairs with $H$.
   The remaining term tests $Y(0)$ against
   $(B(\sigma)-B(0))^TZ$. Its $H^1$ norm and
   $\|\partial_yH\|_2$ are bounded by $C\|Z\|_{\dot H^a}$
   since $\|Z\|_8$ is controlled through $a=3/4$.
   A full $L^2$ estimate for $H$ with that cost would fail
   on large dilates for $a>0$.
4. Split $H$ **after** multiplication. Pair its high part
   with the two individual traces in $H^{-a}$. Hold its low
   part fixed and use the oriented conservation law
   [(54.15)](../review/D68.pdf#page=728). Only the spatial
   derivative of the low test enters. Duality gives the
   low output increment. The high output follows from
   [(53.2)](../review/D68.pdf#page=712).
5. Insert $(\nu^2+|D_y|^2)^{-a/2}$ between the unit and
   homogeneous weights. The factor $R^{-1-a}$ on the slope
   cancels between the two faces at $\nu=R$. Integrate
   the velocity and use the spatial gradient for the height.
   This gives [(54.2)](../review/D68.pdf#page=722), in
   particular the trace part of (1.6).

## Failure tests and independent review

[Proposition 54.2](../review/D68.pdf#page=730) takes a disk of
radius $\ell$ and frequency $\mu=\ell^{-3/4}$. The solved
acceleration [(46.3)](../review/D68.pdf#page=562) has mean
$2v_0d_*^2\mu/\sqrt{1+d_*^2}$ on the interior periodic profile.
A compact phase family of exact small graphs justifies the
uniform velocity expansion at unit time. Pairing on the disk
gives the factor $\ell^{a-3/4}$ relative to the unit input.
[Page 733](../review/D68.pdf#page=733) checks that the same
pairing gives no obstruction with the weighted input.

[Proposition 54.3](../review/D68.pdf#page=734) uses compact
data with zero mean velocity difference. The integral of
the acceleration difference is
$-4v_0d_*^2\|\partial_j\partial_j\psi\|_2^2+O(d_*^3)$.
The resulting nonzero mean costs $\sqrt{\log(1/R)}$ in the
physical comparison at order zero. This is a lower bound
on the uniform loss, with matching growth for this example.

Independent derivations and an initial referee checked the
patch argument, the momentum identity and concentration tests.
Three fresh referees then read the comparison, the ordinary
trace argument and the two failure examples separately.
The weighted disk calculation was made explicit after review.
The comparison was checked against [D23a](D23-stability.md) and
the momentum calculation against [D23g](D23-momentum.md)
after independent derivation. The present argument uses the
local sum (54.5) in place of the stronger propagation input
of D23g. No new external result is invoked. Arithmetic and
document checks are independent of mathematical verification.

The first remaining comparison is [(54.27)](../review/D68.pdf#page=735)
for $3/4<a<1$. See [D69](D69.md).
