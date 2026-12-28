# D17 · Audit of the Jacobi estimate

22 December 2026 · [Question](D17.md) · [PDF](../review/D17.pdf) · [Reader](../review/D17.html) · [TeX](../review/D17.tex)

## Result and scope

[D17a (1)](D17-geometry.md) recovers [D03b (9)–(12)](D03-stability.md)
on a given smooth minimal graph independently of D03 and D04.
Use the [normalized harmonic chart](../notes/notation.md)
with $|p|\le A_1$, $Q_p\ge q_1>0$ and $q=dF\in C_J H^\infty$
on a closed interval $0<|J|\le1$. At either face $t_*$ assume
$\varepsilon_{1/3}$ small, where
$\varepsilon_\sigma=\|q(t_*)\|_{H^{1+\sigma}}$.
The plane and the chart stay fixed.

For a closed subinterval $K\subset J$ of length $h>0$,
$s_0\in K$ and the homogeneous vertical solution $v$ with
$v[s_0]=D$, put $w=av$. Take $y$ free for $\square_{\mathbf g}$
with the same normal state as $w$ at $s_0$. Write
$\mathcal H^b=H^b\times H^{b-1}$, $z[t]=(z,z_t)(t)$ and
$$
 \mathcal X_K(z)=\sup_K\|(z,\pi_z)\|_{\mathcal H^{1/2}}
       +h^{-1/20}\|z\|_{L^{20/3}_K L^5_x}
       +h^{-3/56}\|z\|_{L^8_K L^{14/3}_x}.
$$
Then for $1/3\le\sigma\le1/2$,
$$
\begin{aligned}
 \sup_K\|v[t]\|_{\mathcal H^{1/2}}+\mathcal X_K(w)
    &\lesssim\|D\|_{\mathcal H^{1/2}},\\
 \mathcal X_K(w-y)&\lesssim
 h^{2\sigma}\varepsilon_\sigma^2\|D\|_{\mathcal H^{1/2}} .
\end{aligned}
$$
Use $dt,dx$, time outermost. Constants are uniform in higher
graph norms, intervals, cutoffs in the data, time direction
and $\sigma$ for fixed plane bounds and projection symbols.
The error power is $2/3$ at height order $7/3$ and $3/4$
at $19/8$.

## Where the powers enter

- [Pages 1–4](../review/D17.pdf#page=1) compute the density
  Hessian $\varrho a^2 H$ and use the upward normal to give
  $\square_{\mathbf g}a=-a\mathcal V$. Thus
  $P_V v=\varrho a(\square_{\mathbf g}+\mathcal V)(av)$.
  The contraction $\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
  is signed. A null wave on a tilted plane tests a variable
  normal factor even at zero potential.
- [Pages 5–7](../review/D17.pdf#page=5) use the shift and
  $\pi_w=a^{-1}\pi_v^V+v\pi_a$. The two data maps preserve
  the symplectic pairing exactly. [D13a (1)](D13-dispersion.md)
  and [D16d §1](D16-completion.md) give the multiplier
  bounds, including the time derivative of the inverse.
- [Pages 8–10](../review/D17.pdf#page=8) use D13a (1) on
  all components of $\Theta$ and [D16b (2)](D16-blocks.md)
  after interpolation. The critical gain in $L^{10}L^{10/3}$
  is $h^{1/30}$. At $1/3$ the source power adds as
  $1/20+1/2+2/30+1/20=2/3$. For the larger range split
  $\Theta$ at $\mu_j=h^{-1}$. The sum
  $$
    h^{1/2}\|\Theta_l\|_{L^\infty L^4}
      +h^{3/10}\|\Theta_u\|_{L^{10}L^{10/3}}
         \lesssim h^\sigma\varepsilon_\sigma
  $$
  controls multiplication from the solution space to $L^2_{t,x}$
  and again from $L^2_{t,x}$ to the sum of the two density
  source spaces in [D17c (7)](D17-potential.md).
- [Pages 11–13](../review/D17.pdf#page=11) use [D16a (2)](D16-energy.md)
  and integrable forcing. Absorb only at $1/3$ and then estimate
  the error at the desired order. [D16f (2), (7)](D16-trace.md)
  gives uniqueness among distributional heights in
  $L^1_{\rm loc}(K^\circ,L^2_x)$ with the same recovered data.
  This qualitative use of Gronwall may depend on the smooth
  norms of the fixed graph.

## Sharpness and extension

[Pages 14–18](../review/D17.pdf#page=14) use [D14b §4](D14-limit.md)
and [D14c (1)](D14-covariant.md) on two crossing null profiles,
cut off in the data. For $\delta=e h^\sigma$ the unit-scale
potential density has leading term $\pm8a_0^2\delta^2$ in
a fixed box. The pairing against the free wave, with
[D08c (1)](D08-current.md) on the difference, detects this
term in the solution. Both trace components and both weighted
mixed norms attain $e^2 h^{2\sigma}$, in either time direction.

[Pages 19–20](../review/D17.pdf#page=19) use stationary
spatial profiles to test a different question. The four
absolute factors from the block bounds alone require
$\gamma\ge1/3$. The mixed choice of wave spaces costs
$29/84$, and the original pair used twice costs $5/14$.
The profiles need not solve the equations. This gives no
lower bound on the Sobolev index for nonlinear well-posedness.

[Pages 21–25](../review/D17.pdf#page=21) extend the trace
and weighted block estimates to $1/6<b<5/6$. Apply
[D16c §§2–3](D16-retarded.md) to each projected density
source using unequal time and space exponents on the two
wave blocks. The kernel in [D17g (7)](D17-orders.md) is
$2^{-|i-k|/3}$. Both boundary orders leave an unsummable
triangular majorant. Endpoint propagation remains open.

## Audit status

Three independent AI derivations covered the geometry,
stability and exact sharpness. Three fresh AI referee
reviews checked the main proof, the two types of examples
and the extension in D17g.

- The main review identified a restriction to correct in
  D17c (1). The first branch holds for every $p\ge2$,
  including the supremum for the lower outputs. Only the
  interpolated branch requires $1/p\ge\theta/4$.
- The concentration review checked both signs, cutoff
  errors, inhomogeneous rescaling and the two separate
  trace lower bounds.
- The extension review checked the retarded restriction
  even at the spatial extremes, multiplication after
  time restriction, the frequency weights and completion.
  The endpoint sequence test now records the exact norm.

The [checks](../tools/check.py) include 243 signed jets,
72 tests of the trace map, 12 mixed powers and 2523
frequency cases. The PDF was printed from the offline
reader. Page locations, outline, TeX braces and environments
were checked. Native LaTeX compilation remains untested.
Neither the AI audits nor finite checks certify the proof.

[D18](D18.md) next addresses differentiation along smooth data
segments and estimates for actual differences of solutions.
The rough limit and nonlinear uniqueness remain separate.
