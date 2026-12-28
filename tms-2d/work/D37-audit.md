# D37 · The time face and reconstruction

23 December 2026 · [Question](D37.md) · [§21](../review/D37.pdf#page=83) · [TeX](../tex/reconstruction.tex) · [Next calculation](D38.md)

## Scope and dependencies

[Proposition 21.1](../review/D37.pdf#page=83) starts from
one time face of a given smooth exact graph in the chart
(2.3). Use the compact plane bounds, (11.1) on
$0<|J|\le1$, $E=\sup_J\|q\|_{H^{4/3}}$ small and
$\mathcal I(J)\le1$. All intervals and both faces use
$dt,dx$. The inequalities use positive component norms
and $1/3\le\sigma\le7/8$. No assumption on higher norm
size or smallness relative to a frequency is used.

| Pages | Claim | Inputs checked |
|---|---|---|
| [83–84](../review/D37.pdf#page=83) | Maps and their increments | (2.4)–(2.5), (5.4), (11.5), (11.9), spatial part of (11.11) |
| [85](../review/D37.pdf#page=85) | Lemma 21.2 and spatial translations | §2.3, (21.4)–(21.5) |
| [86](../review/D37.pdf#page=86) | Time face, both masses and reconstruction | (11.2), (12.2)–(12.4), (12.7), Lemma 21.2 |
| [87–88](../review/D37.pdf#page=87) | Realization and free input | (5.4), degree expansion, spatial blocks |
| [89–91](../review/D37.pdf#page=89) | Proposition 21.3 for the actual columns | (2.4), (11.5), (11.9), (21.6), (21.9) |

The relevant earlier calculations are [D11a](D11-energy.md)
and [D11d §§1–2](D11-tests.md). The new proof does not
use the proposed lifespan or a parametrix estimate.

## First failed lines and repairs

1. **Frequency support.** The implication
   $\operatorname{supp}\widehat s_l\subset\{|\xi|\le 2\mu_l\}
   \Rightarrow P_j(A_l-A_*)=0$ for $j\gg l$ fails.
   With temporal tilt and only a low velocity, even
   $A_0-A_*=\sqrt{Q_p}(\sqrt{1-2\kappa V-V^2}-1)$ has
   nonzero blocks at arbitrarily large frequencies by
   the same-sign convolution powers on page 88. Apply
   two spatial derivatives to each coefficient increment
   before inverting on the output. In (21.4) the relative
   weights are $2^{-2(j-l)/3}$ below $j$ and
   $2^{-4(l-j)/3}$ above $j$.

2. **Dependence on the plane.** For the three maps in
   (21.3), the first slope derivatives of the metric, inverse
   and normal coefficient cost $O(|p|+E)$. At the horizontal
   plane $D^2\mathbf g_0[h,h]=2h\otimes h$. Thus the same
   assertion for all slope derivatives would be false.
   Each positive spatial derivative of the increment
   multiplier contains a differentiated argument. The
   small factor then comes from the slope or projection
   matrix. The undifferentiated $Y$ derivative is paired
   with $U_{s_l}$. The resulting coefficient in the
   commutator is $E(|p|+E)$, or $E$ for a general smooth
   matrix of $q,e$.

3. **Order of the norms.** The inequality
   $\|q\|_{X_{4/3}}\lesssim\sup_t\|q(t)\|_{H^{4/3}}$
   fails for smooth exact differentials on disjoint
   time windows. Page 86 gives a factor $\sqrt M$ for
   $M$ windows. This example concerns the norm comparison
   alone. For the graph, estimate every input block on
   each slice before taking the separate suprema.
   When $|j-k|\ge4$, coefficient frequencies lie in
   $[3/8,17/8]\mu_{\max(j,k)}$. Bernstein on the lower
   input gives $2^{-(1-\sigma)(j-k)}$ for $k<j$.
   The $L^1$ product and output kernel give
   $2^{-(4/3+\sigma)(k-j)}$ for $k>j$, including $j=0$.
   The kernel moment of order $1/3$ suffices for nearby
   indices. This proves (21.6) with the prescribed order.

On the face the forward map uses the solved row of
$\partial q$ and the single-slice version of (21.6).
For propagation of the two unprojected masses, the
density $\varrho\mathfrak j^0\,dx=S(T,e_0)d\mu_g$ includes
the shift through $T=n^{-1}(\partial_t-\beta^i\partial_i)$.
Integrate with $\varrho\,dt\,dx=n\,dt\,d\mu_g$. The column
source in (12.7) uses the full derivative of the frame.
Both masses have absolute derivative bounded by $CB^2$
times the corresponding mass. The inverse maps recover
$\partial q,\Theta$ in $X_\sigma$ from $W_\sigma$.
The mass of $q$ supplies the undifferentiated ball.

## The actual graph test

A proposed inference from (21.11) to the spatial columns
would fail because the data $F(0)=0$ make every spatial
$w_{ik}(0)$ vanish in that example. On pages 89–91
the height and velocity are chosen together. With
$\eta=\alpha\mu^{-1/3}$ and $r=|p|+\alpha$,
the low slope $q^L=\rho\,dt$ fixes the spatial frame
vectors and makes $|c_\omega(0)|\gtrsim r$ in a suitable
direction. This includes the plane $p=0$.

The high slope has time and $\omega$ entries both equal
to $V$, with Fourier support strictly below $\mu/2$.
The single factors are killed by $P_j$ and a doubled
bump lies where its symbol is bounded below. The spatial
column changes by $-U_L V$ to first order. The Gram
increments are quadratic in the new blocks. With
$a=a_L(0)$, $c=c_\omega(0)$, the coefficients of
$\eta^2\mu\mathcal B(\mu x)$ are

| Quantity at zero time | Coefficient |
|---|---|
| $P_j\Theta_{\omega\omega}$ | $-ac$ |
| Forward commutator | $-3ac$ |
| Inverse commutator for $\partial q$ | $3c$ |
| Inverse commutator for $\Theta$ | $2ac$ |

The first line is the graph normalization. The second
adds the two differentiated frame slots in the variation
of the map. In the inverse maps (21.6) with $\sigma=1/3$
bounds **all** entries of $P_j w$ by $C r\eta^2$ in $L^2$.
The errors from the Taylor expansions, low velocity
derivative, freezing and inverse contractions obey
$$
 \eta^3+r\alpha\eta/\mu+\alpha\eta^2/\mu+r^2\eta^3
       \lesssim r\eta^2\mu^{-1/3}.
$$
All three lower bounds hold on the same graph.

The series (21.10) has support radius $N\mu$ at degree
$N$. The linear symbol is skew-Hermitian. The Duhamel
integral cancels the derivative cost $N\mu$ for either
time sign. The remaining $2^{-N/2}$ on
$|t|\le(\log 2)/(2\mu)$ absorbs every fixed polynomial
in $N$. Integration from zero in each block gives the
ordered norms of (21.9). For a gain $\delta$ the single
weighted output divided by $E(|p|+E)\|v\|_{X_\sigma}$
is at least $c_1\mu^{\delta-1/3}$. Thus the reconstruction
gain and its plane dependence are sharp. The calculation
does not exclude cancellations in propagation or imply
a sharp regularity threshold for local well-posedness.

## Review and remaining estimate

Two independent derivations checked the energy and
frequency bounds and the tilted tests. Two fresh referee
passes checked the upper estimates through realization
and the examples from realization through the three
lower bounds, respectively. Neither found a blocking
gap under the cited inputs. The text specifies first
slope derivatives, a fixed domain of smoothness and
the direction $Z_\omega$ separately from the ambient
vertical. [Arithmetic checks](../tools/check.py) test
the tail exponents, degree convolution and the three
first variations for temporal, spatial, mixed and zero
tilts. Human verification remains open.

The first unresolved estimate in the draft is
[(21.16)](../review/D37.pdf#page=91) for the source with
both frame slots. The approximants retain the actual
$\partial_t s_l$ in the connection. [D38](D38.md) tests
the return of two high inputs there. Propagation of
$W_\sigma$, (1.7) and the nonlinear theorem remain pending.
