# D45 · Propagation from either time face

24 December 2026 · [Question](D45.md) · [Section 29](../review/D45.pdf#page=205) · [TeX](../tex/propagation.tex) · [Next calculation](D46.md)

## What is proved

[Theorem 29.1](../review/D45.pdf#page=205) gives the first
estimate in [(28.42)](../review/D45.pdf#page=204) with a
smaller error. Work throughout on a given smooth exact graph
in normalized harmonic coordinates. Let $|p|\le A_1$,
$Q_p\ge q_1>0$, $0<|J|\le1$, $q=dF\in C(J,H^\infty)$,
$E=\sup_J\|q\|_{H^{4/3}}\le e_*$ and $\delta_p=E(|p|+E)$.
For $t_0$ either face write $E_{\sigma,0}=\|q(t_0)\|_{H^{1+\sigma}}$.
Uniformly for $1/3\le\sigma\le7/8$,
$$
\begin{aligned}
 W_\sigma&\lesssim E_{\sigma,0}
              +(\delta_p+\mathcal I(J))H_\sigma
                             &&(\mathcal I(J)\le1),\\
 W_\sigma+H_\sigma+\|\Theta\|_{X_\sigma}
    &\lesssim e^{C\mathcal I(J)}E_{\sigma,0}
                             &&(\mathcal I(J)<\infty).
\end{aligned}
$$
Use the four separate time suprema per block in
[(21.1)](../review/D45.pdf#page=84) and positive norms with
$dx$ on each slice. Constants are independent of higher norms,
scale, number of intervals, auxiliary averaging thickness and
time direction. There is no dependence on a dispersion estimate.

[Proposition 29.2](../review/D45.pdf#page=211) and
[Corollary 29.3](../review/D45.pdf#page=218) give a second
argument with leading constant one. Let $I$ be the closed
interval joining $s,t\in J$. Then
$$
 \|q(t)\|_{H^{1+\sigma}}\le
   e^{C(\delta_p+\mathcal I(I))}\|q(s)\|_{H^{1+\sigma}}.
$$
Here the norm is the Euclidean Bessel norm of the perturbation
slope in the normalized chart. A change of coordinates need
not preserve this precise constant.

## The two half intervals

1. Put $D_j=\mathfrak d(r_j)$, $r_j=2^{-j}$ and $d=\eta r_j$
   for $j\ge1$. Take $\delta_{\rm t}=E(|\ell_0|+E)\le c\eta$,
   $0<\eta<1/16$. If $8d\le|J|$, let
   $a^\iota=\sqrt{\mathcal E_j^\iota}$ on each closed half.
   From the first and last lines of
   [(27.6)](../review/D45.pdf#page=166), the latter with
   [(27.1)](../review/D45.pdf#page=163), the change in
   $a^\iota$ on that half is bounded by
   $C\min(\sqrt{\mathcal I(J)},\eta^{-1/2}\mathcal I(J))D_j$.
   For the first bound use $|\sqrt x-\sqrt y|^2\le|x-y|$.
   Cross the midpoint once using
   [(28.4)](../review/D45.pdf#page=182) at cost $C\eta\delta_pD_j$.

2. The failed shortcut is to infer a variation estimate
   for the square root from the first line alone.
   [The scalar example](../review/D45.pdf#page=206) has mass
   variation one and square-root variation $\sqrt{2l}$
   for arbitrary positive integers $l$. Separately,
   [(27.25)](../review/D45.pdf#page=179) forces the loss in
   the linear estimate for the square-root variation on
   actual graphs as $\eta\to0$.

3. Use [(28.24)](../review/D45.pdf#page=191) and
   [(28.26)](../review/D45.pdf#page=192) at the final and initial
   slices, with the correction of [(28.21)](../review/D45.pdf#page=190).
   There is no bare time shift error. If $8d>|J|$ use
   [(28.5)](../review/D45.pdf#page=182) on the spatial projection.
   Thus [(29.4)](../review/D45.pdf#page=207) applies to all $j\ge1$.
   Neither side of the desired estimate for $P_jw$ in terms
   of $U_j(t_0)=\Psi_{r_j}w(t_0)$ involves the choice of
   thickness. Repeat the split at $\eta_*=1/32$, after taking
   $e_*(A_1/\sqrt{q_1}+e_*)\le c/32$. This gives linear
   dependence on $\mathcal I(J)$ without imposing a separate
   restriction on $\delta_p/\eta$ for the original thin averages.

4. By Plancherel the cost of $U_j$ on input $P_l$ is
   $C2^{-2|j-l|}$, including $l=0$. We allow weights
   [(29.5)](../review/D45.pdf#page=208) on all square sums,
   leaving $D_j,E,\delta_p,\mathcal I$ unchanged. The two
   exponents in [(29.6)](../review/D45.pdf#page=208) are at least
   $1/16$ and $13/48$, respectively. Apply
   [(21.7)](../review/D45.pdf#page=86) with the same weight
   ratios. The ball requires the factor $\varpi_0$ on
   $\sup_J(\|q\|_2+\|w\|_2)$. Use the unprojected current
   and $\varpi_0\le2^{l/16}\varpi_l$. Omitting this factor
   would fail under rescaling of all weights by the same
   small constant.

5. Absorb [(29.8)](../review/D45.pdf#page=209) with
   $C_1C_2(e_*(A_1+e_*)+m_*)\le1/2$. Subdivide by
   the continuous cumulative integral of $B^2$, starting
   at the chosen face. On each of at most $1+\mathcal I(J)/m_*$
   pieces recompute all suprema. The next entering norm is
   at most the preceding $H_\sigma^\varpi$. Sum the pieces
   using the triangle inequality for each supremum separately
   and then in $\ell^2$. For a common propagation factor
   $K\ge2$ the total is bounded by $2K^L$ times the first
   entering norm for $L$ pieces. This proves
   [(29.9)](../review/D45.pdf#page=210), including the weight
   $2^{-|l-j|/16}$ centered at any given output $j$.

## Comparing the original spatial blocks

A principal point of the second argument is to retain
all cross terms before taking the stress. For uniformly
smooth rescaled real even multipliers $L_j$ as in
[Proposition 29.2](../review/D45.pdf#page=211), $j\ge1$,
$\mathcal I(J)\le1$, one has
$$
 \big|\|L_jw(t)\|_2-\|L_jw(s)\|_2\big|
 \lesssim\big(\delta_p\min(1,2^j|I|)+\mathcal I(I)\big)D_j .
$$

- The scalar profile in [(29.11)](../review/D45.pdf#page=212)
  reproduces the spatial convolution on the three modes
  $0,\pm\rho$. The stationary mode matters for general columns.
  For $Y=\chi(v)(1-\cos(v\rho))/\rho^2$ use the boundary
  expression $e^{i\lambda v}(Y''-i\lambda Y'+(\rho^2-\lambda^2)Y)$.
  Its endpoint values are zero and one. The spherical
  integral gives compact support by translations in the
  two spatial coordinates. The convolution symbol in the
  unitary convention is $2\pi\widehat f(-\xi)$.
- At radius $a=2^{-l}\le c_*|I|$ use each signed profile
  with the quotient in [§13](../review/D45.pdf#page=47).
  The difference from the flat kernel has zero mass
  and size $O(\delta_p a^{-3})$ relative to $dt'\,dy$.
  The graph volume $\varrho\,dt'\,dy=n\,dt'\,d\mu_g$ occurs
  once. Use [(23.2)](../review/D45.pdf#page=104) at fixed
  displacement, then Duhamel with [(28.8)](../review/D45.pdf#page=183).
  The field comparison costs $C\delta_p D_l$.
  The scalar commutator annihilates constants. The two
  differentiated slots and [(27.3)](../review/D45.pdf#page=164)
  give the source cost $C\mathcal I(I)D_l$ in
  [(29.13)](../review/D45.pdf#page=214) for any fixed profile
  in the box.
- Decompose the Schwartz kernel into compact mean-zero
  terms at $a_n=2^nr_j$ by [(29.14)](../review/D45.pdf#page=215).
  Rapid decay pays $D_{j-n}\le2^nD_j$. At the first
  $a_{n_0}>c_*|I|$ retain the entire spatial tail.
  The bound for its commutator in [(29.15)](../review/D45.pdf#page=216)
  uses radius $r_j$ even if $a_{n_0}>1$. Test the time
  derivative with the coefficient frozen in the kernel.
  For spatial derivatives move the upper derivative onto
  that kernel. The cost $C2^{-2n_0}\delta_p r_j^{-1}D_j$
  integrates since $|I|/r_j<2^{n_0}/c_*$. This covers the
  empty compact sum.
- Add the columns before forming the stress as in
  [(29.16)](../review/D45.pdf#page=217). Twice the density in
  $dx$ is $|V|^2+O(\delta_p)|V|^2$. Regularize the square
  root through zeros and compare both midpoint values to the
  same spatial test. For $|I|\le r_j$ and for the ball use
  the flat evolution integral directly.

## The slope and the tests

The square partition [(29.18)](../review/D45.pdf#page=218)
recovers the inhomogeneous Bessel weight after adding
$\|q\|_2^2$. The frozen map is $a_0 L(q)$ with
$|\widehat{L(q)}|^2=2|\xi|^2|\widehat q|^2$ by spatial
curl freeness and both mixed entries. The multiplier
estimate [(21.6)](../review/D45.pdf#page=86) bounds the
error in $H^\sigma$ by $C\delta_p\|q\|_{H^{1+\sigma}}$.
For $\|q\|_2$ use its own current with $\mathcal L q=0$.
This yields [(29.19)](../review/D45.pdf#page=220).
On pieces cut at unit mass multiply the factors
$1+C(\delta_p+\mathcal I(I_i))$. Their product is at
most $\exp(C'(\delta_p+\mathcal I(I)))$.

The [slope tests](../review/D45.pdf#page=221) and
[block tests](../review/D45.pdf#page=222) use §21.4
on compatible data localized by the envelope of §28.
The norm changes over fixed small time are of relative
order at least $E(|p|+E)$ on each fixed plane. The two
tilted slope means are $-3\cdot2^{1+\sigma}\tau_0$ and
$-5^{1+\sigma}\tau_1/2$. The horizontal mean is
$3\cdot2^{1+\sigma}/4$ at fourth order. For the spatial
block, $P_1$ takes the values zero and one on the first
and second harmonics of the tilted example. The horizontal
example uses the raw projection at carrier frequency two.
It tests the combined order since $\mathcal I$ and $E^2$
have the same amplitude order there. These calculations
give no sharpness result for the Cauchy threshold.

## Review and remaining estimate

Two independent AI derivations treated propagation and
the stronger comparison. Three fresh AI referee passes
checked the weighted argument and Sobolev consequence,
the direct multiplier proof, and the sharpness examples.
The review supported these implications under the stated
smooth inputs. The proof keeps the entire spatial tail
at the original testing radius and specifies both the
Fourier normalization and the factor two in the stress.
No external estimate was added.

The [finite checks](../tools/check.py) include the weighted
tails, three modes, frozen Hessian, Bessel partition and
periodic means. The [223-page PDF](../review/D45.pdf) was
printed from the [offline reader](../review/D45.html).
All 222 prior section and subsection starts match D44.
All 21 new equation locations were checked. Native LaTeX
compilation is untested. Human mathematical verification
is pending.

[D46](D46.md) starts with [(29.21)](../review/D45.pdf#page=223).
For $V=(w,\Theta,\partial q)$, $r_j=\mu_j^{-1}$ and closed
grid cells $C_k$ of length $r_j$, prove on a short interval
$I\subset J$ with $D_j$ fixed on $J$ that
$$
 \left(\sum_k\sup_{t\in I\cap C_k}
     \|(P_jV,\mu_j q_j)(t)\|_\infty^4\right)^{1/4}
       \lesssim\mu_jD_j .
$$
The estimate [(1.7)](../review/D45.pdf#page=4) from
the data and the nonlinear steps remain open in the manuscript.
