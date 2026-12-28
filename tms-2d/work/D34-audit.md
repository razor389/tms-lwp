# D34 · The averaged trace and the scalar data

23 December 2026 · [Question](D34.md) · [PDF](../review/D34.pdf#page=68) · [Reader](../review/D34.html#sec:scalartrace) · [TeX](../review/D34.tex) · [Supplement](../review/D34-tests.pdf) · [Next](D35.md)

## Claims and dependencies

[Proposition 18.1](../review/D34.pdf#page=68) proves (17.14)
on a smooth exact graph under (11.1). The input on $J$ is
as in Proposition 12.1. The scale, supports and signs are
as in §17. Every $s$ in either closed half is allowed,
including each choice at the midpoint. Use coordinate
components with positive norms in $dx$ and time outermost
in $dt$. The trace needs only the translated window $D_s$
of (18.1). The two projections act on spatial output
frequencies of the averaged form. Neither the input nor
the trace is assumed to have band support.

[Proposition 18.2](../review/D34.pdf#page=71) assumes (2.6)
on all of $I$. It gives the comparison in [D10c (7)](D10-comparison.md)
with exact equality on the band and a bound on the full
error. Neither proposition uses a uniform estimate on
$\mathfrak S$ or on graph norms from initial data.

| Step | Location | Inputs |
|---|---|---|
| Trace statement and support | [p. 68](../review/D34.pdf#page=68) | (11.1), (12.1), (13.11), §13.4, (14.2), §17.1 |
| Partial frame, tail and mass | [p. 69](../review/D34.pdf#page=69) | (11.5), (11.9), (11.12), (13.2), (13.5), (16.15)–(16.16), (17.4) |
| Slice moments, duality and transverse part | [pp. 70–71](../review/D34.pdf#page=70) | (15.12), (18.6)–(18.9) |
| Data, inverse and unprojected error | [pp. 71–72](../review/D34.pdf#page=71) | (4.2)–(4.4), §5.2, §6, (7.5), (7.9), (18.2)–(18.3) |
| Dependence on the lower band edge | [supplement](../review/D34-tests.pdf) | (5.4), §11.2, (13.21), (15.12), (15.15), (18.4), (18.10) |

The estimates here are for the disk test of §15. The
[proof guide](D24-audit.md) also records a route using
thin profiles. That route is independent of this check.

## Direct reproduction of the flat comparison

One check of (17.14) suffices without the refinement in
(18.1). In (18.4) retain the input density $\varrho(R)$
and both endpoint frames. The first line of (17.4)
holds through the frame limit. Thus the full matrix
$\varrho(R)e(P)^{-T} e(R)^T$ differs from $I_3$ by
$O(L_p\varepsilon)$ since $D_v\log\varrho_v=U_v$ and
$\varrho_0=1$. The argument of $K_*$ differs from
$(\sigma,z)$ by $O(L_p\varepsilon)$ on the union of
the kernel supports by (13.11)–(13.12). The mass term
costs $O_\psi(\varepsilon^2 r^{2/3})$ by (13.21), (15.12)
and the common lower bound on $m_{\kappa_0}$. Integrate at
fixed displacements in the common box to get
$$
\begin{aligned}
 Z(s,x)&=\int K_*(\sigma,z)G(s+r\sigma,x+rz)\,d\sigma\,dz,\\
 \|G_*(s)-Z(s)\|_2&\lesssim_\psi L_p\varepsilon E_r(s).
\end{aligned}
$$
The flat multiplier
$k_\sigma(\eta)=\int e^{iz\cdot\eta}K_*(\sigma,z)\,dz$
has no Fourier normalization factor. By (15.12), for
every fixed $N\ge2$,
$$
 |k_\sigma(\eta)|\lesssim_{\psi,N}
 \mathbf1_{\{1\le\iota\sigma\le2\}}
       \min(|\eta|^2,|\eta|^{-N}).
$$
This proves the desired off-band bound for $Z$, with
arbitrary high frequency decay including both signs.
On the original spatial curl the multiplier for the
transverse part is
$-i k_\sigma(r\xi)\xi^\perp/|\xi|^2$,
$\xi^\perp=(-\xi_2,\xi_1)$. With value zero at zero its
norm is bounded by $C_\psi r\,\omega(r|\xi|)$ where
$\omega(y)=\min(y,y^{-3})$ for $y>0$. The factor $r$
cancels against $dl/r$. Using (12.1), and pulling the
exceptional times for the curl back separately at each
$s$, proves (17.14) with the curl restricted to
$r\le\iota(l-s)\le2r$. No spatial derivative of $G$ other
than this curl is required in a global norm.

For the flat curl term even
$$
 \left(\sum_j\left(\sum_k\sup_{s\in C_{j,k}\cap J'}
        \|\mathbb P_\perp Z_{j,{\rm sp}}(s)\|_2\right)^2
       \right)^{1/2}\lesssim_\psi\|(dG)_{12}\|_{L^1_JL^2_x}
$$
holds for fixed $G,J,J'$ and profiles as in (16.18).
Enlarged cells overlap boundedly at each scale, so sum the
integrals in $k$ first. Then use Minkowski in $j$ and
Plancherel with $\sum_j\omega(2^{-j}|\xi|)^2\lesssim1$.
This sums the flat transverse contribution only.

For a concentration check on the flat graph take a nonzero
test. Choose $1<\iota\sigma_0<2$ and $\eta_0\ne0$ with
$k_{\sigma_0}(\eta_0)\ne0$ by (15.11). Let $V$ be a
unit $L^2$ transverse Schwartz field supported in frequency
where $r\xi$ lies close to $\eta_0$. Put
$$
 G(l,x)=\big(0,\rho((l-s-r\sigma_0)/d)V(x)\big)
$$
for a nonnegative smooth nonzero bump $\rho$ supported in
$(-1,1)$ and $0<d\ll r$. A constant phase rotation gives
a positive lower bound for the real part of the multiplier
on this small support. Thus
$\|\mathbb P_\perp Z_{\rm sp}(s)\|_2\simeq d/r
\simeq\|(dG)_{12}\|_{L^1_J L^2_x}$. The mixed curls have
finite $L^1_J L^2_x$ norm. The spatial curl at $s$ itself
vanishes. This excludes a bound by the single input slice
in place of the translated window.

## Two losses avoided in the stronger comparison

The high blocks $w_k$ individually cost $C\mathfrak m_j(s)$
in the local square integral, so summing these bounds
over $k>j$ diverges. The differences of their matrix
coefficients have summable supremum norms. Sum by parts
against $s_k-v$ and keep both ends, as in (18.7).
The quadratic remainder is summable using one undifferentiated
block in $L^\infty_x$. The bound on each square passes to
arbitrary $L^2_x$ input by (16.16), including $h=0$ for the
coframe estimate.

The frozen kernel depends on its output location. A multiplier
calculation at fixed $x$ would miss the change from $L_{y-rz}$
to $L_y$ in the adjoint. The derivative bound in (18.8) pays
for this change. Differentiating in $z$ after freezing costs
only fixed profile constants, and the low-frequency Taylor
remainder costs two powers. For $a_0\le r|\xi|\le A_0$
apply the same adjoint bound to
$(r|D_x|)^{-m}\Pi V_0$, $m=1,2$. In the second case
$\vartheta_j/a_0\le(1+\vartheta_j^2/a_0^2)/2$.
For the transverse part the spatial mass at a fixed time
is generally nonzero. After subtracting the mass, the
longitudinal potential enters only through spatial
increments, well defined in $L^2$ even at the low end.

## Inversion and limits

The two signed columns have flat phases
$x\cdot\xi-\sigma(t-t_*)|\xi|$, $\sigma=\pm1$,
so $i\partial_t$ gives the row $\sigma|\xi|/\lambda$.
Only the data carry the sharp projection. Both signs use
the same optical initial slice, hence (4.3) and (7.5) hold
on $I$ for the same phases. D10c uses the approximate
band inverse. Equation (18.12) uses instead the exact one
at this one trace. The adjoint input $g_s$ costs at most
$2\|(2D_0^2)^{-1}d_s\|_2$ by the small perturbation of the
compressed matrix. Pairing with $d_s$ gives the cost of
$f$ with no further factor of $a_0^{-1}$.
Using (4.3) outside the band controls all remaining rows,
including the low output. The estimate on the integrated
scalar wave error uses the operator bound on the exact
graph, with $M_c=2^{\lfloor 2j/3\rfloor}$ fixed on $I$.
This argument does not compose inverses.

The geometric test, time cutoff and profile box precede
the band and smooth frequency cutoff. The restrictions
$\sup_s\gamma_j(s)\le a_0^2$ and
$C_{\rm band}(\varepsilon+\delta)\le a_0^2$ can then be
imposed uniformly in $j$. The order is significant.

In the [tilted example](D34-tests.md) the spatial mean
of the trace can be nonzero for an input with zero spatial
curl. The second spatial moment of the test gives the
square of the time tilt exactly in the scale limit.
For the initial slope $q=(0,w)$ the one-step frame has
time row $(1,\kappa w^T/D)$ with
$D^2=1+(1+\kappa^2)|w|^2$, and the inverse time row
is $(1,-\kappa w^T)$. Taking the limit at a fixed graph
before reducing its amplitude is essential for (8) in
the supplement. The inverse powers in (18.3) occur when
$a_0=b_1r$ for fixed small graph size.

The new [matching calculation](../review/D34-tests.pdf#page=5)
also treats a continuum of smaller lower edges. For the
specific family on $[0,Lr]$, with graph amplitude $a$
small first and then $r$ sufficiently small depending on
$a$, the least input norm to match both rows at zero is
comparable to
$$
 \frac{a^2}{r}\left(1+\log\frac{b_1r}{a_0}\right)^{1/2},
                  \qquad 0<a_0\le b_1r .
$$
Here $A_0,L$ and the tests are fixed. The nonzero spatial
mean is of order $a^2$. Its lower bound persists on a
fixed small frequency disk by compact support in physical
space. The integral on $a_0/r\le|\xi|\le2b_1$ gives the
lower bound after applying (18) of the supplement. In
the other direction (19) uses the input radius to remove
the small radial denominator. The first row still carries
the output radius. The resulting perturbation is small
on $L^2_\xi$ and also maps to $L^\infty_\xi$ on the band.
Use the latter bound up to $|\xi|=b_1$, then the former
above $b_1$. This proves the joint formula including both
limiting regimes. There is no assertion here about the
wave error for moving cutoffs or the sharpness of Sobolev
well-posedness.

## Review and handoff

Independent derivations checked the trace by flat
convolution, the refinement retaining the time tilt,
the signed data and the example. A fresh referee pass
supported (18.1)–(18.13), including the summation by
parts in the local norm. The displacement range in (18.7)
was made explicit. Two further passes checked the tilted
example and the simultaneous inversion respectively.
The second gave the combined form of the matching cost,
verified above and in §§7–8 of the supplement.
The [arithmetic checks](../tools/check.py) test the two
ends of the frame sum, tilted second moments and finite
exact inversions with leakage outside the band.
Neither the computations nor the reviews certify a proof.

The first pending line is [(18.14)](../review/D34.pdf#page=72).
[D35](D35.md) asks for propagation of the residual and
strict absorption after subdivision by source mass.
The uniform one-form estimate and nonlinear argument
remain pending in the manuscript.
