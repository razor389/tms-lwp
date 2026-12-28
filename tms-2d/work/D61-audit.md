# D61 · Distributional comparison in one chart

24 December 2026 · [Question](D61.md) · [Theorem](../review/D61.pdf#page=538) · [Reader](../review/D61.html#sec:comparison) · [TeX](../tex/comparison.tex)

## Result and dependencies

[Theorem 45.1](../review/D61.pdf#page=538) answers
[(44.34)](../review/D61.pdf#page=537). Fix the normalized harmonic
graph chart of [(2.3)](../review/D61.pdf#page=6) with $|p|\le A_1$,
$Q_p\ge q_1>0$. Let $J\subset[-1,1]$ be a closed interval of
positive length containing zero. Use $dt\,dx$ and write
$\mathcal H^b=H^b\times H^{b-1}$. Let $G[t]=(G,\partial_tG)(t)$
be bounded in $L^\infty_J\mathcal H^{7/3}$ and suppose
$$
 q=dG,\qquad E=\|q\|_{L^\infty_J H^{4/3}}\le d_0,\qquad
 \partial_\alpha\mathsf J^\alpha(q)=f\in L^1_J H^{-1}
$$
in the interior, with $d_0$ uniformly small. The residual is
a divergence density. The ordinary pair has canonical weak top
and strong lower traces up to both faces. For the exact graph
$F_D$ of [Theorem 44.1](../review/D61.pdf#page=521) and
$D_*=G[0]-D$, whenever $0\le b\le1$ and $f\in L^1_J H^{b-1}$,
$$
 \sup_J\|G[t]-F_D[t]\|_{\mathcal H^b}
 \lesssim \|D_*\|_{\mathcal H^b}+\|f\|_{L^1_J H^{b-1}} .
$$
This compares a given graph with the constructed solution.
Existence for a prescribed source is separate.

## Where the extra power comes from

By [(38.4)](../review/D61.pdf#page=401),
$C=D\mathsf J=\varrho a_v^2 H_v$ with $-C^{00}\gtrsim1$
on the small convex slope ball. Write
$\mathsf M(v)=(-\mathsf J^0(v)+\mathsf J^0(0),v_1,v_2)$.
For $Z=\mathsf M(v)-\mathsf M(w)$ average $C$ on the segment
from $w$ to $v$. Then [(45.4)](../review/D61.pdf#page=539) gives
$$
 v_0-w_0=\frac{Z_0+\bar C^{0i}Z_i}{-\bar C^{00}} .
$$
Keep constant matrices separate on the whole space. Spatial
composition uses two derivatives on each dyadic increment.
It is uniform at orders $1\le r\le4/3$, with a further factor
of the pointwise slope bound for vanishing linear part.
For $H_\tau^\alpha$ with symbol
$(\tau^{-2}+|\xi|^2)^{\alpha/2}$, $0<\tau\le1$, the inverse
matrix acts uniformly for $|\alpha|\le1$ by the product rule,
$L^{5/2}\cdot L^{10}\subset L^2$, interpolation and duality.

The primitive of
$\partial_t\mathsf M(q)=(\partial_i\mathsf J^i(q)-f,\partial_x q_0)$
in $H^{-1}$ and the top bound recover continuity of the momentum
in $L^2$. Apply the pointwise inverse difference bound there,
then weak compactness and interpolation. This avoids a chain
rule in time for the rough velocity.

On either oriented step from $t$ to $t+h$, let $K$ be the closed
segment, $H=|h|\le\tau$, $H>0$. Subtract the exact restart
$W(s)=F_{G[t]}(s-t)$. With $X=\sup_K\|\delta M\|_{H_\tau^b}$ and
$R=\|f\|_{L^1_K H_\tau^{b-1}}$, [split the output](../review/D61.pdf#page=544)
at $\lambda=c/H$. The low part costs $C c X+C H^{-1}R$.
Using the inhomogeneous weight in place of the spatial derivative
on the flux would lose absorption at $\tau=H$. The high part costs
$C_c E H^{4/3-b}$ since $\tau^{-1}\le|\xi|/c$, even if $\lambda<1$.
Choose $c$ to absorb $X/2$. Integrating the full momentum
identity at order $b-1$ and the height at order $b$ costs
$C(HX+R)$. Thus [(45.10)](../review/D61.pdf#page=543) yields
$$
 \sup_K\|G[s]-W[s]\|_{\mathcal H_\tau^b}
       \lesssim E H^{7/3-b}+R .
$$
At order zero this gives $H^{7/3}$, improving the requested $H^2$.

By [(44.3)](../review/D61.pdf#page=521) choose $C_0d_0<\varepsilon_0$
so the restarted data stay admissible. Apply
[(44.33)](../review/D61.pdf#page=537) and the comparison
[(41.39)](../review/D61.pdf#page=482) passed to the limit in
[Section 44](../review/D61.pdf#page=536). Transport each jump
once to the same terminal time. The remainder on a segment of
length at most $\tau$ costs $C E |K|\,\mathrm{mesh}^{4/3-b}$.
Iterating the stability constant at every node would fail.
[Corollary 45.3](../review/D61.pdf#page=546) gives local
well-posedness near a plane for every real $s\ge7/3$.
Only initial slope smallness is needed for uniqueness in
$C_J\mathcal H^{7/3}$ by first contact. Weak top continuity
alone does not justify first contact.

## Projection and sharpness tests

[Proposition 45.4](../review/D61.pdf#page=547) uses
[(44.15)](../review/D61.pdf#page=526) on piecewise ordinary
pairs. Never differentiate an interval indicator. With
$J_i(Y)^2=\sum_k 2^{-|i-k|}\|P_kY\|_{\mathcal H^{1/2}}^2$,
$J_i(0,g)\simeq\mu_i^{1/2}\|g\|_{H_{\mu_i^{-1}}^{-1}}$.
At each fixed $i$ take the mesh below $\mu_i^{-1}$ and pass
to zero before summing. Independent interval suprema square
sum for $0<b<1$ by [(41.38)](../review/D61.pdf#page=481).
The majorant gives an output supremum at the endpoints, where
the ordinary comparison already holds. Mixed norms use closed
subintervals of length at most one. The annular pulse in
[(45.24)](../review/D61.pdf#page=550) excludes any lower
source order than $b-1$ by taking amplitude to zero before
frequency tends to infinity.

For two given smooth graphs with common data on $[0,H]$,
let the sum $E_r$ of the two $L^\infty_t H^r$ slope norms
and the sum of pointwise bounds each be at most $a$,
$r=1+\gamma$, $0\le\gamma\le1/3$. The best constant multiplying
the $L^1_tH^{-1}$ divergence difference plus $E_r H^{2+\gamma}$
in [(45.26)](../review/D61.pdf#page=551) is
$$
 C_{\gamma,p}(a,H)\simeq
  1+a(|p|+a)\sqrt{\min\{\log(2/H),1/\gamma\}},
 \qquad 1/0=+\infty .
$$
[The upper bound](../review/D61.pdf#page=552) interpolates
momentum in $H^{-1},H^r$ before converting to velocity. The
nonconstant inverse matrix costs $O(a(|p|+a))$. Split the
$H^1$ test at $H^{-1}$ in frequency or use the Fourier
convolution bound $2\pi/\gamma$ for the squared constant.

[The lower bound](../review/D61.pdf#page=556) prescribes a
mean zero momentum increment at the frozen initial gradient,
at frequency $\min(H^{-1/2},2^{1/\gamma})$. At nonzero tilt
the quadratic mean comes from the time tilt or a signed
initial spatial profile. For $|p|<a$ the odd cubic term
suffices. The actual spatial slope generated by integration
and the velocity of the rescaled exact reference graph of
[Theorem 32.1](../review/D61.pdf#page=261) are retained.
A nonzero mean gives the square root logarithm in $H^{-1}$.
At $p=0$, $\gamma=0$, delay the pulse to the end of a unit
interval to disprove a uniform linear residual bound even
against zero. The pulse has nonzero residual. Sharpness for
the homogeneous Cauchy problem remains open.

## Review and next question

Two independent derivations examined traces and transport.
Separate referee passes covered the trace argument, projected
and mixed norms, the horizontal loss and the tilted construction.
The mixed estimate now specifies a closed subinterval. The
tilt test led to [Proposition 45.6](../review/D61.pdf#page=556).
A comparison with [D20a](D20-uniqueness.md)
and [D20g](D20-direct.md) after derivation identified where
compactness was used. At $b=1/2$ the earlier proof gets
$o(H^{11/6})$ on one continuous unforced path after recovering
acceleration. Here $O(E H^{11/6})$ holds uniformly over the
bounded class for zero source. [D20d](D20-residual.md)
proved projected comparison for $1/6<b<5/6$. Here it holds
throughout $0<b<1$ with ordinary comparison at both endpoints.
The arithmetic
check tests [(45.40)](../review/D61.pdf#page=557) against
108 rational inverse expansions. Human review remains pending.

[D62](D62.md) asks for [(45.47)](../review/D61.pdf#page=561)
in physical coordinates when $Q>0$ only almost everywhere.
The first issue is to exclude a singular time derivative of
the velocity supported on contact. Localization and gluing
remain separate.
