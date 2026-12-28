# P09 · Recovery in the time square norm · 25 December 2026

**Reviewed.** [§11.3](../tex/propagation.tex) proves the
current (5.3) of [Proposition 5.1](../tex/closing.tex) from
(4.3) and [P08](P08.md). The earlier draft asked for a
pointwise comparison followed by integration. We use the
integrated bound directly. The [two leads](P09.md) document
the original question. The stronger pointwise assertion of
[D70 §30](../../review/D70.pdf#page=225) is outside this proof.

p9_recover independently worked through the spatial rows and
p9_ref tested recovery. p9_readprop checked the written proof
and p8_joint and p11_energy checked the interfaces. The local
mass term in (11.8) is essential to the exact representation.

## Calculation

Write $r=\lambda^{-1}$, $V=\partial_xq$, $V_j=P_jV$,
$Y=\|V_j\|_{L^2(K,L^\infty)}$ and $Z_j=\lambda^{2/3}D_j$.
Always compute $D_j$ on the full $J$. For $|K|<8\eta r$
use Bernstein directly at cost $C\lambda^{1/2}D_j$.
Otherwise (4.3) on either closed half $D$ and (11.2) give
$\|P_jG\|_{L^2(D,L^\infty)}\lesssim_\eta Z_j$.

In fixed displacements the two coefficients in (11.8)
differ from $a_0K_\iota\operatorname{Id}$ and zero by at
most $C_\eta\varepsilon$ in spatial $C^{1/3}$. The second
coefficient comes from $-(\mathcal T1)w(P)$. At a fixed
shift use
$$
 \|S_j V\|_\infty\lesssim\lambda D_j,\qquad
 \|(1-S_j)V\|_2\le D_j .
$$
The $1/3$ moment of the output kernel costs $\lambda^{-1/3}$
in $L^1$ and $\lambda^{2/3}$ in $L^2$. Both commutator pieces
therefore cost at most $C[C]_{1/3}Z_j$, with no truncation of
the input above the output. The solved time equation gives
$$
 \|P_j\partial_tq\|_{L^2(K,L^\infty)}
                       \lesssim Y+\varepsilon Z_j .
$$
Bernstein on $\partial_tV_j=\partial_xP_j\partial_tq$ costs
$\lambda$. Integration over at most $2\eta r$ stays in $K$
and costs $2\eta r$ by translation. The time kernel is
nonnegative of mass one and the spatial inverse on the
projected annulus is independent of $\eta$. Combining the
halves yields
$$
 Y\le C_\eta Z_j+\sqrt{2}(C\eta+C_\eta\varepsilon)Y .
$$
Fix the constants of Proposition 4.2. Take $\delta_0=\delta$,
then fix $\eta$ for both (11.6) and this estimate, then
the two small graph thresholds. Recover the time row after
absorption. In [§5](../tex/closing.tex) the square root of
the count contributes $\lambda^{1/6}$. The total power is
$2/3+1/6-1/3=1/2$, exactly as required by (4.1)–(4.2).
No stronger time norm or uniform-in-time recovery is used.
