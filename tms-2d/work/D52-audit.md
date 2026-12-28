# D52 · Free propagation and canonical traces

24 December 2026 · [Question](D52.md) · [Manuscript](../review/D52.pdf#page=360) · [Reader](../review/D52.html#sec:canonical) · [TeX](../tex/canonical.tex)

## Scope and conclusions

The calculation supports [(35.48) and (35.49)](../review/D52.pdf#page=359)
on a given smooth timelike minimal graph in the normalized
[chart](../review/D52.pdf#page=6), $|p|\le A_1$, $Q_p\ge q_1>0$.
Assume [(11.1)](../review/D52.pdf#page=34) with sufficiently small
$\varepsilon$, $0<|J|\le1$ and $\mathcal I(J)\le1$.
The trace time $s$ may lie anywhere in $J$. We interpret $K$
in the interval bounds as a closed subinterval of length $h>0$,
as in [§1](../review/D52.pdf#page=4) and [D16a](D16-energy.md).
See [(36.28)](../review/D52.pdf#page=373) for disconnected observation.
All constants in the main estimates are independent of higher
smooth norms. There is no passage to a rough graph in this step.

- [Theorem 36.1](../review/D52.pdf#page=360) gives strongly continuous,
  invertible propagation on $\mathcal H^\theta$ for $0\le\theta\le1$,
  also with the low frequency weight $\tau^{-1}$ on intervals of
  length at most $\tau$.
- [Theorem 36.2](../review/D52.pdf#page=367) identifies any distributional
  free wave on the interior from the integrability of the height on
  just one subinterval. No time trace is needed for this result.
- [Theorem 36.3](../review/D52.pdf#page=370) gives the two sharp
  half-order gains $h^{1/20}$ and $h^{3/56}$ on each such graph,
  and a range of intermediate mixed norms.
- [Proposition 36.4](../review/D52.pdf#page=371) keeps both energy
  orders at a single output. [Fixed-set duality](../review/D52.pdf#page=382)
  gives the two-frequency bound [(36.42)](../review/D52.pdf#page=383).

## The state, measure and time orientation

Write $\mathsf a=\varrho H_q$, $\varrho=n\sqrt{\det g}=Q_p^{-1/2}/a_q$,
$Z_z=(z,\pi_z)$ with $\pi_z=-\mathsf a^{0\beta}\partial_\beta z$.
The momentum density relative to $dx$ is $\sqrt{\det g}\,Tz$.
Expanding $\mathsf a^{i\beta}\partial_\beta z$ gives
$\varrho g^{ij}\partial_j z+\beta^i\pi_z$. Thus
$f_\circ=\varrho\square_{\mathbf g} z$ enters the second row of
[(36.5)](../review/D52.pdf#page=361) with a minus sign.
For $\Omega(Z_z,Z_y)=\int(z\pi_y-\pi_z y)\,dx$, its derivative is
$\int(f_\circ y-zg_\circ)\,dx$. Both shifts cancel by spatial
integration by parts. The reverse propagation identity
[(36.8)](../review/D52.pdf#page=363) holds for arbitrary terminal pairs.

[§20.1](../review/D52.pdf#page=80) supplies smooth propagation for
the ordinary initial velocity $n^2\pi_z/\varrho+\beta^i\partial_i z$.
The commutator there can cost $\|\partial_x S\|_\infty$ for the
symmetrizer $S$. Uniform order one uses [(12.1)](../review/D52.pdf#page=39)
on $dz$ with both source entries zero and the height primitive.
Here the current sees only the symmetric deformation of $e_0$.
The time scale pays for $\tau^{-1}\|z(t)-z(s)\|_2$.
The two reciprocal weights in [(36.9)](../review/D52.pdf#page=363)
give order zero. The quadratic infimum in
[(36.10)](../review/D52.pdf#page=364) has the same Mellin integral
on both sides, so its endpoint divergences do not enter the constant.
For conversion of momentum and velocity, the product rule needs
$3/8+1/8=1/2$. Spatial Bernstein leaves $1/12$ and $1/4$ of a
derivative in the two sums. This proves [(36.11)](../review/D52.pdf#page=365)
after interpolation and duality. [Completion](../review/D52.pdf#page=366)
preserves the system, composition, inverses and joint strong continuity.
The plane cosine example excludes operator norm continuity at equal order.

## An intrinsic trace estimate on one interval

For $\Lambda_h=(h^{-2}+|D_x|^2)^{1/2}$ use
$\|v\|_{H_h^\theta}=\|\Lambda_h^\theta v\|_2$.
If $z\in L^1(K^\circ,H^\theta)$ solves the homogeneous equation
on $J^\circ$ in distributions, [(36.14)](../review/D52.pdf#page=367)
gives
$$
 \sup_K\|Z_z(t)\|_{\mathcal H_h^\theta}
    \lesssim h^{-1}\int_K\|z(t)\|_{H_h^\theta}\,dt .
$$
For a compact smooth free test $y$, its support stays in a
fixed spatial ball by [§12.2](../review/D52.pdf#page=40).
The current is a constant distribution in time.
Harmonicity gives $\pi_z=-\partial_\beta(\mathsf a^{0\beta}z)$.
Testing with an interior bump of mass one gives
[(36.15)](../review/D52.pdf#page=368) with the term
$-\eta'\mathsf a^{00}y$. It costs $O(h^{-1})$ since
$\|y\|_{H_h^{-\theta}}\le h\|y\|_{H_h^{1-\theta}}$.
No time derivative of a coefficient is charged.
Duality now gives a candidate state at an interior time.

To identify the height globally, subtract the free wave from
these data. The difference pairs to zero against every free test.
For each compact smooth spacetime test $\psi$ use
[(36.17)](../review/D52.pdf#page=369) with zero past and
$\psi/\mathsf a^{00}$ in the ordinary velocity row. The current
vanishes before and after the source. Its derivative integrates to
minus the pairing of the difference with $\psi$. This identifies
the distribution on all of $J^\circ$, with no growth assumption
away from $K$. The canonical state is then continuous up to both
faces. This extends the homogeneous trace argument of
[D16f](D16-trace.md) to all the stated orders. An inhomogeneous
divergence source would require a separate time component.

## Frequency analysis and the first failed shortcuts

At $\lambda=2^j\ge2$ cut by $(1+B^2)dt$ at mass
$\delta\lambda^{-1/3}$. On each piece use
[Theorem 34.1](../review/D52.pdf#page=308) on $z$ at order zero
and [Theorem 19.1](../review/D52.pdf#page=75) on $dz$ at order one.
Both signs and all input frequencies are included.
The spatial inversion in [(36.26)](../review/D52.pdf#page=372)
is on the annular output only. Adding ordinary fourth powers
costs at most
$$
 C\min\big(\lambda h,1+\lambda^{1/3}(h+\mathcal I(K))\big).
$$
Factoring out $\lambda^{1/3}$ gives $M_j^4$ in
[(36.22)](../review/D52.pdf#page=371). The ball uses Bernstein and
$M_0=h^{1/4}$.

For $E\subset K$, replacing $h+\mathcal I(K)$ in the count by
$|E|+\mathcal I(E)$ fails already on the plane. Put order
$\lambda^{1/3}$ windows of size $\lambda^{-1}$ at separation
$2\lambda^{-1/3}$ in a unit interval. A slab meets at most one,
while $1+\lambda^{1/3}|E|$ stays bounded. The failed line is
the count, leaving open a stronger estimate on arbitrary sets
on variable graphs. [Flat dilation](../review/D52.pdf#page=381)
does yield the mixed upper bounds using just $|E|$ there.

For input $P_kD$ the two energy orders give the better of
$(2^j/2^k)^{1/2}$ and its reciprocal, including both balls.
The resulting convolution in [(36.30)](../review/D52.pdf#page=374)
permits the time supremum inside the output square sum.
For $m,b$ in [(36.20)](../review/D52.pdf#page=370) set
$a=4/m$ and $\sigma=1/2-2/b$. The mixed cost is
$\lambda^{\sigma-a/6}M_j^a$. From [(31.1)](../review/D52.pdf#page=247)
applied at either time face, $\mathcal I(K)\lesssim h^{2/3}\varepsilon^2$.
This gives [(36.34)](../review/D52.pdf#page=376). The two high
powers for $S,S_0$ are $0,-1/84$. Summing the first bound
absolutely on $N$ comparable high entries could lose $\sqrt N$.
The [spatial square sum](../review/D52.pdf#page=377) and Minkowski
in $L^{m/2}$ avoid this loss. There is no such full spatial
summation asserted at $b=\infty$.

## Sharpness and review

[Data at a face](../review/D52.pdf#page=379) with height
$\lambda^{1/2}V(\lambda x)$ and zero momentum have bounded
half-order size at every possible trace time. Order one bounds
the projected velocity in $L^b$ by $C_b\lambda^{1+\sigma}$.
Thus the height retains order $\lambda^\sigma$ for a time
comparable to $\min(h,\lambda^{-1})$. Taking $1\le\lambda h<2$
forces the two time powers on each graph. At individual
frequencies [(36.39)](../review/D52.pdf#page=380) matches for
$\lambda\le h^{-2}$ and on planes at every frequency.
Necessity of the additional count at higher frequencies on
general graphs remains open. These tests concern linear waves.
They do not establish sharpness of $7/3$ for nonlinear data.

Independent energy and spacetime derivations were compared with
[D16a](D16-energy.md) and [D16b](D16-blocks.md). Separate referees
tested concentration and disconnected times, then distributional
traces. A fresh referee read the assembled section. The source
integral now specifies its initial $\mathcal H^0$ interpretation
and the moving integral first uses compact smooth sources.
All analytic inputs are internal to the draft. The
[checks](../tools/check.py) exercise the shifted flux, signed
current, two reciprocal weights, quadratic infimum, frequency
transitions and matching ranges. They do not certify the proof.
Human review of this argument and its dependencies remains open.

The first outstanding estimate is the fourth norm in
[(36.43)](../review/D52.pdf#page=383). The fixed-set dual bound
uses the projected density and order $1-d$ on the test, then
order $d$ on the output. Varying the time set pointwise gives
the energy term. Putting this varying set inside the fourth
norm still needs a summation argument. See [D53](D53.md).
