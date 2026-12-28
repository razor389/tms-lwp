# L57-01 · Compatible traces on the physical lattice

27 December 2026 · [L57](L57.md) · Independent derivation

The square sum in the card holds. The sampled values cost three
halves of a derivative, including in the output ball. A single
cell gains $R^{r-3/2}$ in its perturbation by centering. These are
separate estimates.

## Inputs

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Data and blocks](../review/2026-12-27-publication-15-final/sections/theorem.tex) | §1.1, (1.2)–(1.5) | 7BA10FD03844 |
| [Plane chart](../review/2026-12-27-publication-15-final/sections/geometry.tex) | §2.1, (2.2)–(2.3) | 13622645D624 |
| [One plane](../review/2026-12-27-publication-15-final/sections/completion.tex) | §15.2, Proposition 41, (15.5)–(15.6) | 61C5D5860187 |
| [Physical cones](../review/2026-12-27-publication-15-final/sections/cones.tex) | Proposition 44, (17.1), §17.3, (17.8)–(17.9) | 000FA001E00B |

## Physical data and result

Use (1.4), $a=s-1>5/3$, $r=\min(a,7/4)$, $\Delta=r-5/3$,
$R=2^{-k}\le1$, $k\ge0$. Use positive component norms and Lebesgue
measure. At $\tau=0$ put $f(y)=G(Ry)$, $h(y)=R^{-1}\phi_0(Ry)$,
so $\partial_y h=f'$ for the spatial row. Take a fixed nonnegative
$\chi_*\in C_c^\infty(B_3)$ equal to one on $B_2$. For $i\in\mathbb Z^3$
the traces of (17.8) are
$$
\begin{aligned}
 p_i&=f(i),\qquad H_i(y)=h(i+y)-h(i)-p_i'\cdot y,\qquad U_i=\chi_* H_i,\\
 E_i&=\big(\chi_*(f_{\rm t}(i+\cdot)-p_{i,0}),\partial_y U_i\big)\\
    &=\chi_*(f(i+\cdot)-p_i)+(0,H_i\partial_y\chi_*).
\end{aligned}
$$
In particular $p_i+E_i=f(i+\cdot)$ on $B_2$. I claim for $b=r,a$
$$
 R^{3-2b}\sum_i \left(|p_i|^2+\|E_i\|_{H^b}^2+
                       \|U_i\|_{H^{b+1}}^2\right)
 \lesssim_b \|G\|_{\dot H^b}^2+R^{-2b}\|G\|_2^2. \tag{1}
$$
The estimate works at all real $b>3/2$ with the corresponding data.
Constants are uniform for $5/3\le b\le7/4$. The argument uses
only spatial projections on this face. No characteristic flux,
choice of wave sign or evolution estimate enters (1).

## Sampling and angular summation

Mixed Hölder and finite overlap first give
$\|(\chi_* w(i+\cdot))_i\|_{\ell^2_i L^2_y}\lesssim\|w\|_2$.
The bound $|w(i)|\le\|w\|_\infty$ would give an infinite counting
factor. For a band limited $w$, Fourier series on $[-\pi,\pi]^3$
with the unitary spatial transform give, for each $y$,
$$
 \sum_i|w(i+y)|^2
 =\int_{[-\pi,\pi]^3}
 \left|\sum_{m\in\mathbb Z^3}
      e^{\mathrm i y\cdot(\xi+2\pi m)}\widehat w(\xi+2\pi m)
 \right|^2 d\xi . \tag{2}
$$
Indeed the Fourier coefficients with factor $(2\pi)^{-3/2}$
are the indicated evaluations up to reversal of $i$. For support
in $|\xi|\le2$ the result is exactly $\|w\|_2^2$. For support in
$|\xi|\le2\lambda$, $\lambda\ge1$, at most $C\lambda^3$ terms
occur at each $\xi$. Cauchy–Schwarz gives
$\sup_y\|(w(i+y))_i\|_{\ell^2}\lesssim\lambda^{3/2}\|w\|_2$.

For comparison a cap of aperture $\theta\le1$ in this band has
volume $O(\lambda^3\theta^2)$ by $d\xi=\rho^2d\rho\,d\omega$,
hence pointwise cost $C\lambda^{3/2}\theta$ from $L^2$.
In (2) its translated lattice count is
$O((1+\lambda)(1+\lambda\theta)^2)$ by packing disjoint unit
balls in an enlarged box along its axis. Take a square root for
the sample cost. Summing $O(\theta^{-2})$ bounded overlap caps
by Cauchy–Schwarz costs $\theta^{-1}$ against the square sum of
the input norms. This recovers $C\lambda^{3/2}$ for
$\theta\ge\lambda^{-1}$. At smaller aperture use (2) on the whole
band before splitting, avoiding the spurious factor
$(\lambda\theta)^{-1}$.

## Centering, arbitrary high orders and low returns

First use finite smooth frequency sums. Apply (1.2) in $y$ and
write $f_l=P_l f$, $h_l=P_l h$, $\mu_l=2^l$. Thus $f_0$ is
$(\mathsf S_k G)(R\cdot)$ and $f_l=(P_{k+l}G)(R\cdot)$ for $l\ge1$.
Use a superscript $[l]$ for cell quantities from this input.
Let $m>b$ be an integer, taking $m=2$ at the lower order.

For the ball,
$$
 \|(p_i^{[0]})_i\|_{\ell^2}=\|f_0\|_2,\qquad
 \|(E_i^{[0]})_i\|_{\ell^2 H^m}
       \lesssim_m\|\partial_y f_0\|_2, \tag{3}
$$
by (2) and centering. Indeed
$f_0(i+y)-f_0(i)=\int_0^1 y\cdot\partial_y f_0(i+t y)\,dt$.
Its $\ell^2_i$ norm on $B_3$ is bounded by (2), as are all its
derivatives through order $m$ using the frequency support.
The centered primitive is the integral of this spatial difference
on the segment against $y$. Its gradient is the spatial difference.
Apply the product rule and integrate on $B_3$. This uses no
undifferentiated low height. In physical units the squared cost
of the centered ball in (1) is at most
$C_m R^{2-2b}\|\partial_z\mathsf S_k G\|_2^2$.

For $l\ge1$ the input primitive satisfies
$\|h_l\|_2\lesssim\mu_l^{-1}\|f_l\|_2$ by its gradient.
Split $E_i^{[l]}=A_{i,l}+B_{i,l}$ with
$$
\begin{aligned}
 A_{i,l}&=\chi_* f_l(i+\cdot)+(0,h_l(i+\cdot)\partial_y\chi_*),\\
 B_{i,l}&=-\chi_* f_l(i)
          -(0,(h_l(i)+f_l'(i)\cdot y)\partial_y\chi_*).
\end{aligned}
$$
For $d=0,m$ finite overlap after the product rule gives
$\|A_{\cdot,l}\|_{\ell^2 H^d}\lesssim_m\mu_l^d\|f_l\|_2$.
Each sampled term multiplies a fixed smooth profile, so (2) gives
$$
 \|p_{\cdot}^{[l]}\|_{\ell^2}+\|B_{\cdot,l}\|_{\ell^2 H^m}
 \lesssim_m\mu_l^{3/2}\|f_l\|_2 .
$$
Set $c_l=\mu_l^b\|f_l\|_2$. For output $j\ge0$ this yields
$$
\begin{aligned}
 \mu_j^b\|P_j E_{\cdot}^{[l]}\|_{\ell^2_i L^2_y}
 &\lesssim_m
 \left(2^{-(m-b)(j-l)_+-b(l-j)_+}
       +2^{-(m-b)j-(b-3/2)l}\right)c_l,\qquad l\ge1,\\
 \mu_j^b\|P_j E_{\cdot}^{[0]}\|_{\ell^2_i L^2_y}
 &\lesssim_m 2^{-(m-b)j}\|\partial_y f_0\|_2 .
\end{aligned}\tag{4}
$$
For $A$ use $d=m$ above the input and $d=0$ otherwise.
Use $H^m$ on all fixed profiles, with the ordinary $L^2$ bound
at $j=0$. The first kernel sums by convolution on $\ell^2$.
The second sums by Cauchy–Schwarz in $l$ followed by square
summation in $j$. The same input weight $2^{-(b-3/2)l}$ pays
for the planes. In particular the sample terms returning to the
ball have the slower decay $2^{-(b-3/2)l}$.

Plancherel, finite overlap and $\sum P_j=1$ give the Sobolev
square norm. The compact support of $U_i$ gives
$\|U_i\|_2\lesssim\|\partial_y U_i\|_2$ by integration along
one coordinate. Its higher frequencies use gradient inversion.
Thus the sum in (1) before the factor $R^{3-2b}$ is bounded by
$$
 C_b\|f\|_{H^b}^2\lesssim_b
 R^{-3}\|G\|_2^2+R^{2b-3}\|G\|_{\dot H^b}^2 .
$$
The bounds on differences give convergence of the sums.
Fourier Cauchy–Schwarz at $b>3/2$ gives uniform convergence of
the slope truncations. The primitives after subtracting constants
converge locally by their segment formulas. This identifies the
limits and proves (1).

## Uniform smallness and the chart

By (17.9) at $p_i=G(Ri)$,
$$
 \sup_i\|E_i\|_{H^r}\lesssim R^{r-3/2}\|G\|_{\dot H^r}. \tag{5}
$$
Directly, for $f_0$ the local centered difference and its first
two derivatives on $B_3$ are controlled by
$C\int_{|\xi|\le2}|\xi|\,|\widehat f(\xi)|d\xi
\lesssim\|f\|_{\dot H^r}$ since $r<5/2$.
The high part has $H^r$ and supremum controlled by the same
norm since $r>3/2$. Multiplication by $\chi_*$ preserves $H^r$
by weighted Fourier convolution. The centered primitive has
local $H^2$ bounded by its gradient in $H^1$ and its supremum
from the segment formula. This verifies (5) independently of
the number of cells.

Use $A_1=C(M+1)$ by the uniform lower Sobolev embedding,
$q_1=q_0$ by continuity. In the scaled physical variables
$(\sigma,y)=(\tau/R,z/R-i)$ the height divided by $R$ has
constant $R^{-1}\phi_0(Ri)$ and affine row $p_i$. At $p=p_i$
the normalized perturbation data are
$$
 F_{0,i}=U_i\circ D_p^{-1},\quad
 v_i=C_p^{-T}E_i\circ D_p^{-1}
 =\big(n_p^{-1}((E_i)_{\rm t}-\beta_p\cdot E_i'),
                      D_p^{-T}E_i'\big)\circ D_p^{-1}.
$$
In particular $v_i'=\partial_x F_{0,i}$. The integral for the
squared $H^b$ norm after composition has factor $\det D_p$
and weight $\langle D_p^{-T}\xi\rangle^{2b}$. Thus (1) bounds
the corresponding normalized sum, with constants also depending
on $A_1,q_1$. This includes $P_0F_{0,i}$.

Choose dyadic $R$ by $C_{A_1,q_1}(M+1)R^{r-3/2}\le c\Delta^{3/4}$
with the fixed profiles understood. Then $e_i=\|v_i\|_{H^r}$
is at most $c\Delta^{3/4}\le c\sqrt\Delta$ uniformly, with $c$
as small as required by Proposition 41. For $0<d\le2$,
$\Delta^{-3}d^{1+6\Delta} e_i^6\lesssim c^4d^{2r-3}e_i^2$.
The chart has $n_p\le1$ and covers both halves $|\tau|\le R/2$.
Its full slope $p_i+C_{p_i}^Tq_i$ satisfies $Q\ge3Q_{p_i}/4$
throughout its domain by Proposition 41.

For the spatial partition translate a smooth function positive
on $\overline B_1$, supported in $B_{5/4}$, and divide by the
sum of translates. The covering radius is $\sqrt3/2$. For a
point in two closed supports take the physical cone centered
at its spatial coordinate with base radius $5R/8$ and duration
$|\tau|\le R/2$. Both base balls of agreement contain that base
since $5/4+5/8<2$. Proposition 44 applies in either direction.
The two heights agree there because the initial constants restore
the original height on both bases. The strict radius inequalities
leave an open overlap margin.

## Continuity and tails of the traces

At fixed $R$ the map $G\mapsto(p_i,E_i,U_i)_i$ is bounded linear
on compatible $H^b$ rows by (1), since the centered primitive
uses only the spatial row. For a convergent sequence in $H^b$,
the sums in (1) over any subset outside $|i|\le N$ tend to zero
uniformly as $N\to\infty$. Compare with the limit and handle
the finitely many earlier members separately. The same argument
gives uniform frequency tails in the block square norms.
The normalized trace map is continuous on a fixed plane family
by these tails and strong continuity of linear substitution on
each remaining cell, first on Schwartz functions and then by
density and the uniform bounds. Its dependence on the planes
is nonlinear. For absolute height constants apply the same
sampling estimate to $\phi_0(R\cdot)$, using
$\|\phi_0\|_{H^{a+1}}\lesssim_a\|P_0\phi_0\|_2+\|G\|_{H^a}$
by the gradient off the unit ball. This gives uniform tails
of those constants at fixed $R$ under the full data topology.

## Failure tests

* Dropping the low term in (1) fails even for $G=(\varepsilon\psi,0)$
  with $\psi$ smooth compactly supported and one near zero.
  The planes alone cost at least $c\varepsilon^2 R^{-2b}$.
  Taking $\psi=z_1$ on a ball makes the centered perturbations
  alone cost at least $c\varepsilon^2 R^{2-2b}$, by using the
  cells strictly inside that ball.
* The sampled return in (4) is sharp. Take a real Schwartz
  $\psi$ with nonnegative even Fourier transform supported in
  $1<|\xi|<3/2$ and $\psi(0)=1$. At $R=1$ put
  $G_N=(\varepsilon_N N^{-1}\sum_{l=1}^N\psi(2^l z),0)$.
  The squared $H^{3/2}$ norm is $O(\varepsilon_N^2/N)$ by
  disjointness. At the origin the plane has length $\varepsilon_N$,
  and the velocity perturbation has output ball of norm at least
  $c\varepsilon_N$ for large $N$, since $\|P_0\chi_*\|_2>0$
  and the uncentered cutoff costs $O(\varepsilon_N/N)$ in
  $L^2$. Thus $b=3/2$ fails. Taking
  $\varepsilon_N=\varepsilon 2^{-N(r-3/2)}$ keeps even $H^r$
  bounded and $Q\ge1-\varepsilon^2$ for $0<\varepsilon<1$.
* With the same $\psi$, a single velocity
  $\varepsilon R^{r-3/2}\psi(z/R)$ has uniformly bounded
  $H^r$ and attains the power in (5) at the origin. Extending
  (5) to $b>5/2$ would fail already for the linear profile on
  a ball above, whose centered size is of order $R$. At $b=5/2$
  use the velocity
  $\varepsilon N^{-1/2}\sum_{l=1}^N 2^{-l}\Psi(2^l z)$
  with $\Psi=z_1\psi$. Its $H^{5/2}$ norm is $O(\varepsilon)$
  by the same disjointness and its supremum is $O(\varepsilon)$.
  At $R=2^{-N-C}$ with fixed large $C$, all
  $\psi(2^l Ry)\ge1/2$ on $B_1$. The centered velocity there
  has $L^2$ norm at least $c\varepsilon R\sqrt N$.

These tests concern trace inequalities only. The first remaining
step for (1.5) is the bound on the spatially synthesized evolved
fields after projection, with a separate time supremum at each
output. Continuity of the one-plane solution under varying planes
does not follow just from continuity of the trace map.
