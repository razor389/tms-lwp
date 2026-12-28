# D50 · Audit of scalar waves at order zero

24 December 2026 · [Question](D50.md) · [PDF §34](../review/D50.pdf#page=308) · [TeX](../tex/scalarwaves.tex) · [Reader](../review/D50.html#sec:scalarwaves) · [Next calculation](D51.md)

## Result and scope

[Theorem 34.1](../review/D50.pdf#page=308) proves
[(33.31)](../review/D50.pdf#page=307) and
[Proposition 34.2](../review/D50.pdf#page=310) proves
[(33.32)](../review/D50.pdf#page=307). Take a given exact smooth
graph in the normalized harmonic chart with $|p|\le A_1$,
$Q_p\ge q_1>0$. The theorem assumes [(2.6)](../review/D50.pdf#page=7)
with $\lambda=2^j\ge2$, $r=\lambda^{-1}$. It allows
$z\in L^\infty_I L^2_x$ with
$\varrho\square_{\mathbf g} z=f_\circ+\partial_\alpha J^\alpha$
in the interior in distributions, $1\le\kappa\le2$. For
$\mathcal Y=Z_I+\mathcal F_r(I)$ with the $dt$ integrals in
[(34.2)](../review/D50.pdf#page=308), it gives
$$
 \mathcal N_{I,2}(Q_\lambda z)\lesssim_Q\mathcal Y,\qquad
 \|Q_\lambda z\|_{L^{4,2}(\mu)L^\infty_x}
    \lesssim_Q\lambda m_r(\mu)^{1/4}\mathcal Y .
$$
Here the output alone is annular. The input may have arbitrary
frequencies and there is no global $dz$ hypothesis. The measure
is any finite positive Borel measure on the closed time interval.
For $\mu=\mathbf 1_D\,dt$ the factor becomes at most
$\lambda^{3/4}\min(1,(\lambda|D|)^{1/4})$.

Inputs are the [harmonic graph identities](../review/D50.pdf#page=7),
the [full frame](../review/D50.pdf#page=34) and [partial frames](../review/D50.pdf#page=37),
the [one-form energy](../review/D50.pdf#page=39), the
[two endpoint derivatives](../review/D50.pdf#page=44) and
[Theorem 19.1](../review/D50.pdf#page=75) including its
[Lorentz grid argument](../review/D50.pdf#page=76). No new external
estimate is imported. In particular the scalar result uses neither
a theory of rough backgrounds nor stability for a pair of graphs.

## Geometric calculation

For the proposition only [(11.1)](../review/D50.pdf#page=34)
and the geometric size and support conditions of
[(34.5)](../review/D50.pdf#page=310) are needed.
Use $Y=\pi_P(X(R)-X(P))$, $D_b{}^a=e_b^P Y^a+\delta_b^a$,
$C=\partial_R Y$ and $\eta=\pi_P\nu_{q(R)}$.
The center derivative at fixed $R$ has principal Hessian
$-r^{-4}K_{ab}$ inside the integral. Antisymmetrization
kills this term. Differentiating the dual coframe contributes
$-\mathsf A_b{}^d{}_a g_d$ before either contraction.

Holding $P$ fixed yields the different identity
$CH_q(R)C^T=m^{-1}-\eta\eta^T$. The sign comes from ambient
completeness with spacelike normal. Thus
$|\eta|^2\lesssim |Ce(R)-I_3|$ in positive norms.
Replacing $\eta\eta^T$ by a multiple of its Lorentzian trace
would miss $-2\rho^2$ in the [null example](../review/D50.pdf#page=312).
The harmonic immersion moves the entire leading signed Hessian
to the scalar equation. The resulting last two integrals in
[(34.12)](../review/D50.pdf#page=313) have signs $-,+$ and
measure $dR$. The dyad retains the minus sign.

The integration times for centers in $S$ lie in
$S_r=S+\iota[c_0r/2,C_0r]$, strictly between the faces.
At fixed input time the centers have length at most
$Cr\min(1,|S|/r)$. Together with spatial Young at
$1/b=3/2-1/\kappa$ this gives the shifted source in
[(34.6)](../review/D50.pdf#page=310).
Using just $\mathcal F_{r,K}(S)$ fails. For a nonzero profile on
the flat graph take an interior center $P_0$ and
$z=r^{-1}\overline{\square_m K}((R-P_0)/r)$. The divergence
there is $-r^{-2}\|\square_m K\|_2^2$. On a sufficiently short
interval of centers about $P_0$ the source vanishes and the
divergence has positive $L^1_t L^2_x$ norm. This works with
$f_\circ=\square_m z$ or $J=m^{-1}dz$.

## Spatial comparison and the time test

For $r>c_*|I|$ the grid has bounded size.
Otherwise take a single nonnegative product profile per closed
half. Project at fixed displacement first. For a coefficient
with $C^{1/3}_x$ norm $O(\varepsilon)$ the error after
commutation costs at most
$C_Q\varepsilon r^{1/3}(2+|I|/r)^{1/4} Z_I\lesssim_Q
\varepsilon r^{1/6}Z_I$. The principal product retains
$\varepsilon\mathcal X$ for $\mathcal X=\mathcal N_{I,2}(Q_\lambda z)$.
An unprojected estimate of the error would cost
$\varepsilon(2+|I|/r)^{1/4} Z_I$, losing uniformity.

The [spatial and time components](../review/D50.pdf#page=319)
give $\mathcal A_k w$ and $\mathcal A_{k'}w$ with $w=Q_\lambda z$.
Require both profile transforms bounded away from zero on a larger
annulus. Two opposite translates of an even spatial bump could give
a cosine zero. The small supports in [(34.19)](../review/D50.pdf#page=317)
exclude that case. With $C+iS$ the time moment, the equation
$(\alpha-i\tau\beta)(C+iS)=1$ and its conjugate cancel both tails
of the [sine convolution](../review/D50.pdf#page=321).

Harmonicity puts $\mathsf a=\varrho H_q$ inside two derivatives.
Integrating the equation in $H^{-3}_x$ gives the unique
[weakly continuous representative](../review/D50.pdf#page=309).
Changing the zero solution at a single time defeats any estimate for
atoms with an arbitrary representative. Put $U=Q_\lambda(\mathsf a^{00}z)$.
For either direction the derivative of
$\mathsf H(\partial_s\widetilde U-\iota r\widetilde h_1)
 -\mathsf H_s\widetilde U$ integrates to $U(t)$ with no trace
of $J^0$ or $\partial_t z$. This gives [(34.30)](../review/D50.pdf#page=322)
including the $-\iota r$ coefficient of the last integral.
The signs apply also at the midpoint and the outer faces.

The two scaled spatial derivatives cost bounded multipliers.
The source terms cost $r^{-1}\mathcal F_r$ on the enlarged cell
before the grid normalization. Sum in $\ell^1$ using bounded overlap.
With the cover by two halves, [(34.31)](../review/D50.pdf#page=323)
absorbs $\sqrt2 C_Q\varepsilon\mathcal X$ after fixing the profiles
and decreasing $\varepsilon$. Finiteness follows in advance by
spatial convolution. Neither a derivative bootstrap nor smooth
approximation of distributional data is needed.

## Tests and review

The [flat packet](../review/D50.pdf#page=325) gives the full window
factor. Spatially separated pulses rule out $\kappa>2$ in the
local one-form bound. At separated times with
$M=\lfloor\log(1/r)\rfloor$, the normalized observed output
is at least $c M^{1/4}$ with $Z_I$ bounded. Multiplying either
source cost by $r^\gamma$ for $\gamma>0$ would leave the right
side bounded. The [coefficient example](../review/D50.pdf#page=327)
concerns general $C^{1/3}_x$ coefficients. None of these tests
gives a lower regularity obstruction for the graph Cauchy problem.

Independent geometry and analysis derivations checked the chord,
source powers and flat tests. A separate derivation checked the
two-component recovery. Fresh reviews examined the form and recovery
separately, then a further referee read the assembled section.
The shifted window, nonvanishing of both transforms and the canonical
representative are included explicitly. A final clarification concerns
pointwise time suprema and the modulated frequency ball.
The calculation agrees with [D15a](D15-chord.md).
The recovery uses both time moments in place of the [disk calculation](D15-disk.md)
or the [affine time test](D15-average.md). Neither is assumed.

The [local checks](../tools/check.py) include rational null shears
at unequal slopes, source and grid powers, 16 numerical time tests
with both directions and a differentiated forcing term, and counts
for closed windows. These checks and agent reviews leave mathematical
verification by the authors open. The next question is
[(34.36)](../review/D50.pdf#page=328).
