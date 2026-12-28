# D62 · Physical traces at contact

24 December 2026 · [Question](D62.md) · [Theorem](../review/D62.pdf#page=562) · [Reader](../review/D62.html#sec:physicaltraces) · [TeX](../tex/physicaltraces.tex)

## Hypotheses and conclusion

[Theorem 46.1](../review/D62.pdf#page=562) answers
[(45.47)](../review/D62.pdf#page=561) in physical harmonic
graph coordinates with $dt\,dx$. Use a closed interval of
positive length, any open spatial patch and nested interior
spatial cutoffs. Let $0<\gamma<1/2$, $P=(v,z)=d\phi$,
$A=1+|z|^2$, $Q=A-v^2$. Assume
$$
 \phi[\,\cdot\,]\in L^\infty_t\mathcal H^{2+\gamma}_{\rm loc},
 \quad Q>0\ \text{almost everywhere},\quad
 (M,j)=P/\sqrt Q\in L^1_{\rm loc},\quad
 \partial_t M=\partial_i j_i .
$$
The pair bound includes the time faces. The current assumption
and the distributional equations are interior. No positive
lower bound on $Q$, continuity of the current or approximation
by smooth solutions is used. The result applies to the trace
class of [Theorem 1.1](../review/D62.pdf#page=4) with $\gamma=1/3$.
It does not use well-posedness near a plane.

The ordinary pair has canonical weakly continuous top traces
and strongly continuous lower traces. The slope is locally
$C^\gamma$ in spacetime, Lipschitz in time into $H^\gamma$,
and solves [(46.3)](../review/D62.pdf#page=562) through contact.
The argument provides no new rough existence result below $7/3$.

## The time derivative at saturation

Write $h=\sqrt A$, $w=v/h$, $Y=z/h$. The constraint
$\partial_t z_i=\partial_i v$ gives continuous $z$ by integration,
weak compactness and interpolation. Test the momentum on one
bump per rational ball. The [tested integrals](../review/D62.pdf#page=563)
have locally absolutely continuous representatives. Two distinct
subsequential spatial limits of $w$ at the same interior time
would separate two such sequences of integrals on a common ball,
since $(s/\sqrt{1-s^2})'\ge1$ on $(-1,1)$. The argument includes
limits at $s=\pm1$.

On strict cylinders spatial differentiation of $j$ followed by
inversion of the momentum gives
$$
 w_t=wY^i\partial_i w+(1-w^2)\partial_iY^i=G,\qquad
 |G|\lesssim|\partial_x P| .
$$
A null contact set alone cannot rule out a singular derivative.
In [(46.8)](../review/D62.pdf#page=564) flatten the identity
map near both endpoints and compose with $w$. The chain rule
holds on strict patches. The composition is constant on a
neighborhood of each contact point. Locality and dominated
convergence give the equality throughout. Multiply by $h$ and
use $h_t=Y^i\partial_i v$ to obtain the two equal contributions
to $2vz_i\partial_i v/A$.

## Dependence of the spatial estimate on the size of the slope

For $U=\psi P$, $0\le\psi\le1$, we have $Q(U)\ge0$.
[Lemma 46.2](../review/D62.pdf#page=565) bounds
$C(U/h(U))\partial_i U$ in $\dot H^\gamma$ linearly in
$\|U\|_{\dot H^{1+\gamma}}$. The comparison of coefficients
uses just the two endpoint slopes. Split differences at
$|y|=h(U)/|\partial_x U|$. The Taylor remainder costs the
seminorm of $\partial_x U$ with the integrable factor
$\int_0^1\theta^{2\gamma}\,d\theta$. The linear term reduces
by slicing to [(46.14)](../review/D62.pdf#page=566).
On each component of $\{f\ne0\}$ the derivative $f'$ has
mean zero. Compare the distance to the boundary with
$2|f/f'|$ in the direction of decrease of $|f|$.
[Hardy absorption](../review/D62.pdf#page=567) uses
$2K^{2\gamma-1}<1$. This argument applies to smooth scalar
approximations after removing the geometric denominator.
No timelikeness of the approximations enters.

[Splitting at inverse elapsed time](../review/D62.pdf#page=568)
then gives the full Hölder exponent, with no face current.
The [endpoint test](../review/D62.pdf#page=569) has ratio
at least $c\sqrt N$ for the acceleration at order $1/2$
relative to the slope at order $3/2$. The
[angle prescription](../review/D62.pdf#page=575) realizes the
data on exact smooth graphs on short intervals. This excludes
the uniform linear estimate over unrestricted slope sizes.
It does not test well-posedness at height order $5/2$.

## Densities and weak measures

For $D=1+\eta(M)$ with $\eta$ a smooth convolution of the
absolute value, $F=\eta'(M)j$, [Proposition 46.3](../review/D62.pdf#page=570)
uses
$$
 \partial_tD-\partial_i F_i=-\eta''(M)j_i\partial_iM,\qquad
 |F|\le |Y|D,\qquad |\eta''(M)j_i\partial_iM|\lesssim|\partial_x P|.
$$
The right side vanishes off a strict region and the law is
linear near contact. The moving test gives a boundary term
with sign $\chi'(cD-\iota F\cdot\omega)\le0$ for either
$\iota=\pm1$ and $c\ge\sup|Y|$. For $R=r+c|t-s|$ the source
cost is $O_\gamma(|t-s|R^{1+\gamma}E)$ with the cutoff bound
of [(46.4)](../review/D62.pdf#page=562). Use
[(46.23)](../review/D62.pdf#page=571) from interior Lebesgue
times near each face. The starting mass is essential, as
$\phi=\sqrt{1-\epsilon^2}\,t$ shows.

Fatou gives a uniform bound for the function on every slice,
including $|C_t|=0$ for $C_t=\{Q(t)=0\}$. The continuous
measure trace of $D$ is $D(t)\,dx+\nu_t$ with $\nu_t\ge0$
supported on $C_t$. The corresponding extra term for $(M,j)$
is $(w,Y)\nu_t$. In [(46.25)](../review/D62.pdf#page=572)
both ends of the cone use measures. The energy density trace
uses its ratio to $D$. Conservation of the energy through
contact has not been deduced. At $\gamma=1/3$ the
[neighborhood estimate](../review/D62.pdf#page=573) gives
area $O(r^{8/15})$ on each compact patch, uniformly in time.
Subtracting a mean affine jet uses the nonnegativity of $Q$
and a central zero to control the linear part.

## Two different failures of trace convergence

[Proposition 46.4](../review/D62.pdf#page=574) uses
$\theta_\pm=\kappa\pm H_0$ with $H_0'=\kappa$ and a
positive-length nowhere dense zero set $K_0$ for $\kappa$.
The monotone map $X(0,\cdot)$ sends this set to one of length
zero. At positive times $M X_\sigma=Z_t$. Substituting this
identity on $K_0$ at the face would replace a vanishing
Jacobian by $\cos H_0>0$. The [omitted measure](../review/D62.pdf#page=579)
is exactly $(\mathcal X_0)_\#(\mathbf1_{K_0}\cos H_0\,d\sigma\,dx^2)$.
Localize [the spatial derivative of the slope](../review/D62.pdf#page=578)
on $a\simeq\delta$, since the slope itself need not be small
there. The summable exponent is $1/2-\gamma-(1+\gamma)/m_0$,
equal to $1/12$ at $\gamma=1/3$, $m_0=16$. Time translates
give strong ordinary approximation by strict solutions.
This is a one-sided example. At an interior time a nonzero
$\nu_t$ is still an open possibility here.

[Proposition 46.5](../review/D62.pdf#page=574) uses equal
angles $|r|^{m_0}$. At contact the exceptional parameter set
is a singleton, hence $\nu_0=0$. The factor $|t|/\rho$ in
[(46.42)](../review/D62.pdf#page=581) is needed for boundedness
at $s_c=5/2-1/(m_0+1)$. Comparing two intervals of length
$t^{m_0+1}$ gives the [matching obstruction](../review/D62.pdf#page=582)
to strong continuity at $s_c$. Orders $m_0=5,7$ give $7/3$
and $19/8$. The odd powers have finite differentiability.

## Review and next step

Independent derivations covered the ordinary pair and current.
Separate referee passes checked concentration at the face,
the Hardy estimate and its upper endpoint, then the entire
section. After derivation compare [D21c](D21-traces.md)
and [D21f](D21-contact.md). D21c used the zero set on
time lines. The present argument uses smooth truncation.
The second example develops D21f. The singular face trace
is a separate construction. No paper estimate is used.
The arithmetic checks include 125 rational slope jets, both
contact signs, the change of variables and the layer powers.
Human review remains pending.

One correction matters for [D63](D63.md). Equality of the
ordinary pair at just one point does not give equality of
the spatial slope. At the origin the second example and
$\phi=t+x^1$ have the same height and velocity but different
margins. Require equality of the full slope at a point or
agreement of ordinary data on a spatial neighborhood.
The next manuscript calculation is the sharp smooth side
flux [(46.45)](../review/D62.pdf#page=583). The physical
rough comparison and gluing are separate steps.
