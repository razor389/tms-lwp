# D60 · The limit in a fixed harmonic chart

24 December 2026 · [Question](D60.md) · [Theorem](../review/D60.pdf#page=521) · [Reader](../review/D60.html#sec:extension) · [TeX](../tex/extension.tex)

## Scope

[Theorem 44.1](../review/D60.pdf#page=521) establishes
[(43.33)](../review/D60.pdf#page=520) in the fixed affine
normalization [(2.3)](../review/D60.pdf#page=6), $|p|\le A_1$,
$Q_p\ge q_1>0$, $I=[-1,1]$. For every real $s\ge7/3$ put
$r=s-1$, $\mathcal H^s=H^s\times H^{s-1}$,
$q[D]=(D_1,\partial_xD_0)$,
$E=\|q[D]\|_{H^{4/3}}<\varepsilon_0$.
One threshold suffices for all these orders. It is chosen
for the smooth estimates, data cutoffs, restarts used in
the smooth comparisons and the order zero coefficient ranges.
There is no bound on $\|D_0\|_2$ in its choice.

Every smooth Sobolev approximation converging to $D$ in
$\mathcal H^s$ eventually lies in this open set. It gives the
same $F=F_D$ in $\mathcal W^s$, with $q=dF$ in $\mathcal Z^r$,
$\partial q,\Theta,e^T\Theta e,\mathbf\Gamma,k$ in
$\mathcal Z^{r-1}$ and full $\mathbf D e$ in $L^2_I L^\infty_x$.
All these convergences are strong. The extension is unique
among continuous extensions of the smooth map.
Uniqueness against distributional competitors is still open
in the manuscript. No external estimate has been added.

## The frequency split

Use [(43.15)](../review/D60.pdf#page=511) and
[(44.1)](../review/D60.pdf#page=521) with $M_i^*$,
$dt\,dx$, time outermost. Preserve the independent
suprema inside each output. For smooth data $D,\widetilde D$
let $D_*=D-\widetilde D$, $\mu_i=2^i$ and
$$
 J_i^2=\sum_{k\ge0}2^{-|i-k|}\|P_kD_*\|_{\mathcal H^{1/2}}^2,
 \qquad L_i=\mu_i^{s-1/2}J_i .
$$
By [(41.2)](../review/D60.pdf#page=463),
[(41.44)](../review/D60.pdf#page=486) and Bernstein,
$\mathcal W_{i,s}(\Delta F)\lesssim_s L_i$.
The ordinary velocity power is $s-1/2-4/3=r-5/6$.
For $i\le N$ the squared ratio is controlled by
$2^{-2(s-1)(N-i)}$ since $J_i^2\le2^{N-i}J_N^2$.
Also $\mu_N2^{-|N-k|}\le\mu_k$ gives
$L_N\lesssim_s\mu_N^{s-1}\|D_*\|_{\mathcal H^1}$.
An unrestricted square sum of the order one majorant
would already diverge on one nonzero block.

Use [(43.19)](../review/D60.pdf#page=512) at infinite cutoff
only for smooth graphs. For integer $m\ge2$, $m+1>s$,
[(43.25)](../review/D60.pdf#page=515) gives
$$
 \|\Delta F\|_{\mathcal W^s}
 \lesssim_{m,s} \|q[D_*]\|_{H^r}
       +\inf_{N\ge0}\{T_N(D)+L_N\}.
$$
The [alternative bound](../review/D60.pdf#page=523)
takes the minimum separately at each output using $H_i(D)$
from [(43.17)](../review/D60.pdf#page=512). Both proofs use
square summability of a sequence determined by one datum.
A bound on the full norm cannot give a uniformly vanishing
tail on a ball. See [Corollary 42.2](../review/D60.pdf#page=500).

For a convergent data sequence choose $N$ uniformly first
and then both indices. The uniform ordinary traces identify
the limits of $F,dF$ by integration and spatial differentiation.
At fixed $i$ the cost in [(44.10)](../review/D60.pdf#page=524)
is an extra $\mu_i^{1/6}$ from $h^{1/4}\le M_i(h)$ and
Bernstein. Summing that loss over all outputs would require
extra regularity. Instead pass to the limit on finite sets
in the Cauchy estimate. Interleaving two sequences identifies
their limits. Common truncations give compatibility in $s$.

## Individual, pair and compact weights

[Proposition 44.2](../review/D60.pdf#page=525) first uses
[(43.27)](../review/D60.pdf#page=516) and the individual
truncation estimates including all finite cutoffs. Their
limit inherits the same estimates. On any smooth segment
the squared input blocks are convex, so the mass on the
entire segment is bounded by
$C\max(\Phi_D(h),\Phi_{\widetilde D}(h))$.
The argument of [pages 517–518](../review/D60.pdf#page=517)
reapplies with this maximum. Length, monotonicity, the lower
bound and [(43.29)](../review/D60.pdf#page=518) preserve
the velocity estimate. Pass to rough pairs at fixed $i,K$
before taking the suprema.

On a compact family $\mathcal C$, uniform tails in $\ell^2$
give $\sup_{\mathcal C}\Phi_D(h)=o(h^{2/3})$.
There is no need to sum $\sum_j\sup_{\mathcal C} b_j^2$,
which can diverge. For $s<5/2$ the [annular data](../review/D60.pdf#page=527)
with amplitude $j^{-1/2}\mu_j^{2-s}$ have vanishing
$\mathcal H^s$ norm and $\Phi_{D^{(j)}}(\mu_j^{-1})\mu_j
\gtrsim j^{-1}\mu_j^{5-2s}$. At output $3j$ this precludes
dominating the weights by the one for the zero datum.
It gives no failure of the solution map. For $s\ge5/2$
the weight with zero mass suffices on bounded data sets.

## Composition, acceleration and current

Use the actual successive projections [(11.5)](../review/D60.pdf#page=35)
and Gram normalization [(11.9)](../review/D60.pdf#page=36)
on each slice. For $A=A(q,e)$ extend the spatial increment
calculation [(21.5)](../review/D60.pdf#page=86) to an even
integer $L>r$. In the [scaled spatial derivative norm](../review/D60.pdf#page=529)
at level $j$, the cost of a transition minus the identity
at level $l\le j$ is bounded by $C_L\sup_I\|P_lq\|_\infty$.
The exponential of the sum is finite. No smallness
depending on $L$ is required. Telescoping products also
bounds the difference of the increment multipliers.
The partial frames need no Fourier support. After projection
the fourth norm loses at most $5/6+1/6$ on lower outputs,
leaving decay $r-1>0$. The higher outputs have decay
$L-r$ by annular inversion. This proves the [coefficient
bounds](../review/D60.pdf#page=530) in the full norm.

For multiplication put $\gamma=r-1$. A coefficient below
the differentiated input by at least four levels uses only
the neighboring weight ratios. Group the rest into
$P_j(A-A^0)\mathsf S_{j+3}v$ for $v=\partial_i q$.
Now the full trace cost is affordable. By
[(44.24)](../review/D60.pdf#page=531), for $i\le j+5$,
$$
 \mu_i^{\gamma+1/6}\mu_j^{2/3-r}
       =\mu_j^{-1/6}2^{-(\gamma+1/6)(j-i)} .
$$
In particular at $\gamma=1/3$ the kernel still decays
with exponent $1/2$. The higher coefficient norm multiplies
only $\|v\|_{X_{1/3}}$. This covers both the ball and the
negative fourth norm exponent at the lowest order.

The solved system [(32.3)](../review/D60.pdf#page=262)
has $H_q^{00}\le-1/2$ and positive spatial divergence
in the first row at zero slope. Integration of the limit
in $H^{r-1}$ identifies the [acceleration](../review/D60.pdf#page=532)
including both one-sided derivatives. The timelike margin
passes by uniform convergence. Subtract the constant
$\mathsf J(0)=m^{-1}\ell$ before taking a global $L^2$ norm.
The current derivative [(38.4)](../review/D60.pdf#page=401)
is $\varrho a_q^2 H_q$. The formula with time boundaries
[(44.27)](../review/D60.pdf#page=533) has the upper face
with positive sign. Substitution into [(44.28)](../review/D60.pdf#page=533)
uses $k_{ij}=-n\mathbf\Gamma^0_{ij}$ and keeps every time slot.

## The connection and restarts

[Proposition 44.3](../review/D60.pdf#page=534) gives
$\|\mathbf D e\|_{L^2_K L^\infty_x}\lesssim
\|B[q]\|_{L^4(K)}^2\lesssim h^{-1/2}\Phi_D(h)$.
Indeed at $s=7/3$, $m=2$ the squared kernel
$2^{-4|i-j|/3}$ leaves $2^{-|i-j|}$ after the weight
transfer. Apply the absorption from
[(43.32)](../review/D60.pdf#page=520). The recurrence
[(11.7)](../review/D60.pdf#page=35) with [(11.8)](../review/D60.pdf#page=36)
gives the [tail](../review/D60.pdf#page=535)
$C(E2^{-N/3}B^2+B B_{>N})$ on each slice.
Strong $\mathcal Z^{4/3}$ convergence gives uniformly
vanishing fourth norm tails on the two halves.
The finite differentiated levels take values in
$C_0(\mathbb R^2)$. This proves strong measurability,
and the differentiated Gram matrix preserves strong
convergence. Use the distributional derivative and
$\mathbf\Gamma e$ to identify the result. The pointwise
bound from [(11.2)](../review/D60.pdf#page=34) holds
almost everywhere in time and includes the skew entries.

The [limit comparisons](../review/D60.pdf#page=536) include
[(39.2)](../review/D60.pdf#page=420), [(39.17)](../review/D60.pdf#page=426)
and [(41.39)](../review/D60.pdf#page=482). Fix the scale before
passing to the limit. For [(44.33)](../review/D60.pdf#page=537)
use openness at both starting data and smooth uniqueness
[(32.17)](../review/D60.pdf#page=270) on the overlap.
All starts are admissible after a fixed reduction in the
initial slope bound.

## Comparison and review

Compared after derivation with [D19a](D19-construction.md),
[D19d](D19-summation.md) and [D19e](D19-geometry.md), the
low output cost now uses $s-1$ with order one input in
place of $s-5/6$ with order $s$ input. The product proof
uses the trace on the entire higher coefficient term.
The common weights, strong limit of the full connection
and restart are included here.

Two independent AI derivations covered the comparison and
the equation. Three fresh AI referee passes checked the
extension and family weights, the coefficient and product
estimates, and the frame derivative. They supported the
claims under the preceding smooth results. The [checks](../tools/check.py)
test finite powers and files. Human review is pending.

The [next question](D61.md) is [(44.34)](../review/D60.pdf#page=537)
for a distributional competitor. A continuous extension
alone gives no approximation property for that graph.
