# Stability and other trace orders

For construction near a fixed plane the endpoint proof uses
smooth difference control in $H^1\times L^2$, followed by
continuity at the data order. A uniform quantitative bound
for differences in a weaker topology over **all** data with
shared $A,q_*,M$ is another problem. In particular, finite
localization with a data-dependent number of patches gives
no such constant by triangle inequality.

## The additional estimates

[D70, Proposition 1.2](../../review/D70.pdf#page=4) uses
the pair norm
$$
 W_R(f,v)=\|\langle RD_x\rangle^{1/2}f\|_2+
                    R\|\langle RD_x\rangle^{-1/2}v\|_2
$$
and the difference of the heights in
$L^{20/3}_tL^5_x$ and $L^8_tL^{14/3}_x$. Both are time
outermost on a subinterval of length $hR$, $0<h\le1$.
For the scaled bound their weights are respectively
$R^{9/20}h^{-1/20}$ and $R^{25/56}h^{-3/56}$.
The separate scalar, canonical trace, retarded and half-order
arguments begin at [§34](../../review/D70.pdf#page=308)
and continue through [§40](../../review/D70.pdf#page=436).
The frequency bounds at the two ordinary energy orders
and their limitations appear in [§§41–42](../../review/D70.pdf#page=463).
Persistence beyond the endpoint uses higher estimates in
[§33](../../review/D70.pdf#page=286) and
[§§43–44](../../review/D70.pdf#page=503).

## Uniformity over scales

For uniform general data comparison the full square
summation of [§51](../../review/D70.pdf#page=686) and the
estimates of [§§53–55](../../review/D70.pdf#page=712) control
the accumulation of contributions from many regions. The
low-frequency velocity is particularly sensitive to the
choice of trace. For ordinary order $b$ near zero the factor
in [§56](../../review/D70.pdf#page=741) is
$$
 \mathcal L_b(R)=
 \left(1+\int_R^1 r^{2b-1}\,dr\right)^{1/2}.
$$
For fixed $b>0$ the integral is bounded by $1/(2b)$. At
$b=0$ it is $\log(1/R)$. This low-frequency effect in a
difference estimate has no immediate implication for the
height regularity required to construct a single graph.
The [second datum note](data.md) explains the role of momentum.
