# D69 · Sharp ordinary comparison at low frequency

25 December 2026 · [Question](D69.md) · [Draft](../review/D69.pdf#page=736) · [TeX](../tex/weighted.tex)

## What the estimate gives

[Theorem 56.1](../review/D69.pdf#page=741) answers
[(54.27)](../review/D68.pdf#page=735). Work in graph coordinates
in two space dimensions. Both data sets satisfy
[Theorem 53.1](../review/D69.pdf#page=712) with common
$A,q_*,R$, height order $s\ge7/3$ and sufficiently small
local sizes $e_R$. For the difference estimate also assume
$R^{1/3}\|P\|_{\dot H^{4/3}}\le1$ on each graph, as in
[Theorem 54.1](../review/D69.pdf#page=722). The choice
$R=c(A,q_*)(1+M)^{-3}$ already gives these conditions.
Neither the scale constant nor the regularity of construction changes.

Let $\phi(t,x)=R U(t/R,x/R)$, $\sigma=t/R$, $y=x/R$,
$I=[-1,1]$, $w=U-\widetilde U$, $X=dw$ and $X_0=X(0)$.
For $0\le b\le1/4$, $a=1-b$, $0<\nu\le1$,
$$
 \sup_I\|X\|_{-a,\nu}\lesssim_{A,q_*}
       \mathcal L_b(\nu)\|X_0\|_{-a,\nu},\qquad
 \mathcal L_b(\nu)^2=1+\int_\nu^1r^{2b-1}\,dr ,
 \qquad
 \|F\|_{d,\nu}=\|(\nu^2+|D_y|^2)^{d/2}F\|_2 .
$$
At $\nu=R\le1$ both entries in the physical
$H^b\times H^{b-1}$ comparison acquire $R^{2-b}$.
The loss has optimal order jointly in $b$ and $\nu$.
It is bounded for each fixed $b>0$ and grows as
$\sqrt{1+\log(1/\nu)}$ at $b=0$. For $b>0$ the homogeneous
limit costs order $b^{-1/2}$ as $b\downarrow0$.
At $\nu=1$ there is no loss even at order zero.
These are assertions about differences of solutions constructed
at the stated $s$. The earlier proof of construction awaits human review.

## Homogeneous derivative bound on one graph

[Theorem 55.1](../review/D69.pdf#page=736) only needs
[Theorem 52.1](../review/D69.pdf#page=700). It bounds
$\partial d\phi$ in $L^\infty_t\dot H^{1/3}_x$ by
$\|P\|_{\dot H^{4/3}}$, including the acceleration.
The fixed lattice in [(52.14)](../review/D69.pdf#page=705)
also charges $\|\partial_y W\|_2$, $W=dU(0)$. Under dilation
to a large disk the latter is constant and the homogeneous
slope norm decreases.

1. Use [(54.3)](../review/D69.pdf#page=723) for the total
   integral of the density in [(55.3)](../review/D69.pdf#page=737).
   Its fractional part counts all partners of each point.
   Choose the radius by (55.4) and clip it from below at one.
   On a larger ball both terms in (50.6) are small, since
   $r^{1/2}(\delta r^{-2/3})^{3/4}=\delta^{3/4}$.
2. The radius is $1/6$ Lipschitz. Disjoint eighth radii
   give a cover by half radii. The sixfold balls can be
   nested across scales. [Page 738](../review/D69.pdf#page=738)
   selects disjoint sixfold balls in increasing dyadic classes.
   A retained ball in class $j$ pays for at most $194^2$
   centers in each class $k\ge j$ by area comparison.
   Summing $2^{-2k/3}$ gives [(55.6)](../review/D69.pdf#page=738).
3. For radius one use (52.9) and (52.11). Otherwise
   [(50.8)](../review/D69.pdf#page=667) gives a small extension
   on the selected scale. Apply [Theorem 48.1](../review/D69.pdf#page=613)
   and [Theorem 50.2](../review/D69.pdf#page=673) to identify
   the local solution for $|\tau|\le1/r$.
   The rescaled second derivative is $r\,\partial dU$.
   Its squared difference integral gains $r^{2/3}$.
4. Near partners lie in a ball of twice the selected radius.
   For far partners $|z-y|>r(y)$ implies $|z-y|>6r(z)/7$.
   Integration of the kernel gives $3\pi d^{-2/3}$ beyond
   distance $d$. Use [(55.8)](../review/D69.pdf#page=740)
   at either endpoint. This proves the bound on the common
   time interval without interchanging a time supremum and a dyadic sum.

## The weighted argument

[Pages 742–743](../review/D69.pdf#page=742) give uniform
unit comparison for all $0\le b\le1$. The intermediate
datum splices the two Fourier inputs in the same plane chart.
It remains admissible by the sum of their norms. Apply (48.3)
at the endpoints on each time half. Integration of the squared
cutoff functional gives the same factor
$1/(2b)+1/(2-2b)$ on both sides. No linearity of the flow
is used. For $\pi=-\mathcal J^0$, the pair
$Y=\Delta(\pi,\partial_y U)$ satisfies
$\partial_\sigma Y=\partial_jG^j$. A derivative cancels
the low weight. This gives [(56.7)](../review/D69.pdf#page=743)
for the height and momentum without a loss including $b=0$.

For the velocity the following distinctions matter.

1. Using (54.1) at $a=3/4$ would require $H^{-3/4}$ control
   at high input. Instead use (54.13) at $3/4$ on the low
   test and the Fourier splitting (54.14) at one **after**
   multiplication. The source is controlled in $H^{-1}$.
   For arbitrary $H\in H^1$ this gives
   [(56.8)](../review/D69.pdf#page=744),
   $$
     |\langle X(\sigma)-X_0,H\rangle|
     \lesssim \|X_0\|_{H^{-1}}
                   (\|H\|_{\dot H^{3/4}}+\|\partial_y H\|_2).
   $$
2. Write $X=BY$, $Y=A_0X$, $G^j=A_jX$ on the actual
   differences. Theorem 55.1 and $1/8+3/8=1/2$ control
   $\delta_z\partial C$ in $L^2$ by $C|z|^{1/3}$ for each
   coefficient. Split $B$ at frequency one. The high part
   has bounded $H^1$ norm by cancellation. The low factors
   after subtraction or differentiation give the products
   [(56.11)](../review/D69.pdf#page=746). Their $L^2$ norms
   need not be bounded uniformly. Use their spatial differences.
3. If $Z$ has Fourier support in the ball of radius two,
   $C_*^T Z$ for either product has all three norms in
   [(56.13)](../review/D69.pdf#page=747) bounded by
   $C(\|Z\|_{a,\nu}+\|Z\|_\infty)$. The radial powers for
   the squared difference integral at order $3/4$ are
   $-1/2$ near zero and at most $-11/6$ at infinity.
   Pair the initial slope in the weighted norm and the
   increment by (56.8). This leaves no intermediate weighted norm.
4. In [(56.15)](../review/D69.pdf#page=748) subtract at
   the two time faces before integrating conservation.
   Hold $B_<(\sigma)$ fixed. Both terms in (56.16)
   have a minus sign, on the oriented interval from zero to
   $\sigma$. The term with $\partial_j Z$ costs only the
   weighted test norm. For the other term use step 3.
   The only loss comes from $\|Z\|_\infty$ in
   [(56.17)](../review/D69.pdf#page=749).
   The polar measure $r\,dr\,d\omega$ gives $\mathcal L_b$.
   Above frequency one use (56.4). The height increment
   is already bounded by (53.2).

## Sharpness and scope

- The fixed compact example [on page 734](../review/D69.pdf#page=734)
  starts with finite homogeneous input. Its mean velocity
  difference becomes nonzero. The scalar integral in
  [(56.20)](../review/D69.pdf#page=751) gives the matching lower
  bound, also after physical dilation. At zero the homogeneous
  bound fails. For fixed nonzero annular dilates the supremum
  in [(56.22)](../review/D69.pdf#page=752) cannot be replaced
  by a finite sequence exponent. The decomposition (56.23)
  is per time and weight.
- The full [oscillating disk calculation](../review/D69.pdf#page=754)
  averages the acceleration including the cutoff region.
  For $\mu=\ell^{-3/4}$, $\nu\ell\le1$ the ratio of the
  velocity increment to the weighted slope input has order
  $\ell^{(a-3)/4}\mathcal L_b(\nu\ell)$. The single test
  on page 733 misses the radial factor. See
  [(56.26)](../review/D69.pdf#page=756) for all three ranges.
- At one time slice converting velocity to momentum or back
  can cost $\nu^{-a/4}$ by [Proposition 56.3](../review/D69.pdf#page=757).
  The two harmonics produce the cubic means with coefficients
  $\pm3/8$. These examples have small homogeneous slope and
  bounded supremum. Their global inhomogeneous norms can grow.

## Comparison with prior calculations and review

After independent derivation we checked [D22d](D22-scales.md)
and [D22e](D22-bounds.md). They use smallness on every ball
of radius $12R$ and pursue a stronger time supremum inside
a homogeneous dyadic sum, with more geometric fields.
Section 55 uses the existing charts at the clipped radius
and needs only the supremum of the full norm at the construction
order. [D23g](D23-momentum.md) uses D22e with a smaller scale
constant and treats $1/6<b<5/6$. Its time subtraction already
identifies the problem with a single conversion. Section 56
uses the unit endpoints and (56.8) to avoid a weighted
integral inequality. It proves the sharp joint dependence
and tests both conversions. No additional paper estimate is imported.

Independent derivations and an initial referee checked the
homogeneous estimate, weighted comparison and failure tests.
Three fresh readers then checked the cover and unit bounds,
the weighted products and subtraction, and the lower bounds
and single time conversions. We clarified the reference for
the lower radial integral on page 756. The reverse of the
Fourier test inequality itself would be false. These reviews
assume the cited prior sections. Arithmetic and rendering
checks do not verify them.

The next question is [(56.29)](../review/D69.pdf#page=759).
See [D70](D70.md) for the proposed classification and its
first implication to verify.
