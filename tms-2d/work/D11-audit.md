# D11 · Audit of the face estimates and Codazzi translations

22 December 2026 · [Question](D11.md) · [Review PDF](../review/D11.pdf) · [TeX](../review/D11.tex) · [Offline reader](../review/D11.html)

## What was established

On a **given smooth exact graph** with $E=\sup_J\|q(t)\|_{H^{4/3}}$
small and $\mathcal I(J)=\int_J B^2\,dt\le1$ we reproduce
[D02 (3)–(7)](D02-01.md), uniformly for $1/3\le\sigma\le7/8$.
This requires no scale-dependent shortness of $J$.
The estimates use normalized harmonic graph coordinates,
$dt,dx$, positive component norms and a separate time supremum
on each block. The $H^{1+\sigma}$ norm of the initial slope
may be large for $\sigma>1/3$.

1. [D11a (2), (6)](D11-energy.md) gives energy from either time
face and $H_\sigma+\|\Theta\|_{X_\sigma}\lesssim E_{\sigma,0}+W_\sigma$.
Multiplication by each smooth reconstruction coefficient $A(q,e)$
is bounded in $X_\sigma$. The full commutator gains $1/3$ in the
square sum. The separated cases in (7) sum with exponents
$1-\sigma$ and $4/3+\sigma$, including all returns into the ball.
2. [D11b (4)](D11-increments.md) reproduces the scaled original
increments with the smaller cost
$b_l(B^2+\mu_l^{-1}BE^6)$, $b_l=\mu_l^{-\sigma}h_l$.
An alternative bound charges both returning inputs to the tail
$\mathcal T_l=\sum_{m>l}\mu_m^2\|q_m(t)\|_2^2$.
3. [D11c (1)](D11-translations.md) gives the field estimate,
the spatial source estimate and, with either
$F_{\rm src}=\mathcal S$ or $F_{\rm src}=\varrho\mathcal S$,
$$
 \int_{I\cap(I-\tau)}\|\delta_h F_{\rm src}(t)\|_2\,dt
       \lesssim r_j^\sigma\Omega_j(\theta)\int_I B^2\,dt .
$$
Here $I\subset J$ is any interval and $h=(\tau,z)$ is fixed
before integration with $|h|\le C_0\theta r_j$, $0<\theta\le1$.
The sequence is independent of $I$ and its $\ell^2$ norm is
bounded by $C\theta^\sigma H_\sigma$. The same sequence works
through both faces.

## Dependencies and the failed stronger estimate

[D06a §§2–3](D06-graph.md) and [D08a §§2–5](D08-frame.md)
are used at the level of individual slices. D11a §2 checks
the absence of a short-interval premise in those calculations.
The current of [D08c §1](D08-current.md) costs at most
$\exp(C\mathcal I(J))$. The scalar comparison of D10 is
unnecessary here. The spatial calculation in
[D09d §3](D09-increments.md) extends directly to the solved
second form. Differentiating the connection in time also
requires the actual $\partial_t^2 S_kq$.

The first false strengthening is [D11d (3)](D11-tests.md).
For the original approximants one cannot demand
$[\Delta_l F]_{l,2}\lesssim b_l B^2$ even at $l=0$.
The example adds a small spatial slope to the high velocity
in [D06d §3](D06-tests.md). The interaction of opposite
frequencies in the time row survives the Lorentz skew
projection. At the unit ball its two mixed entries have
the same sign and the two frame slots contribute a nonzero
divergence. The example rules out a uniform $o(E^6)$
replacement in that particular estimate. It requires a
family allowing a nonzero temporal tilt. D11d §2 also tests
the $1/3$ commutator gain with arbitrary inputs on such a
graph. Both tests use smooth solutions constructed in §1
on data-dependent intervals.

Two proofs avoid the failed inference. [D11c §2](../review/D11.pdf#page=9)
sums the upper tail against increasing translation weights.
[D11c §§3–5](../review/D11.pdf#page=10) instead evaluates the
explicit time rows of the source approximants using a common
final cutoff. Changing that cutoff alters all the earlier
rows. Their full contribution is bounded in (6) and the
display following it. This gives the $b_lB^2$ estimate for
the modified increments themselves. The frame and the true
graph equation have stayed fixed.

## Checks and limits

Three independent AI derivations covered the energy,
differentiated connection and alternative ordering of the
time inputs. Three fresh AI referee passes found no blocking
inference under the stated inputs.

- The first review recovered the signs in the differentiated
transition and checked that the omitted contribution to
$\partial_tD_l$ and $\partial_t D_{l-1}$ costs at most
$C L_l\mathcal T_l$ in $L^2$. Multiplication by the solved
second form and division by $\mu_l$ give $CB^2\mathcal T_l$.
- The second checked the two separated commutator tails,
the two energy currents and the changed time rows. The text
now displays the convergence estimate and the complete
sum over earlier levels.
- The third checked the smooth series, the low Fourier
projection, Gram derivative and both frame slots. It verified
that the large carrier parameter is chosen before the amplitude
tends to zero.

The [local checks](../tools/check.py) include 24 translation
weights, recurrence tests and 243 Lorentz sign and contraction
calculations. These are finite checks. The 18-page PDF is
printed from the offline reader. Native LaTeX compilation
remains untested.

The remaining estimate is $W_\sigma\lesssim E_{\sigma,0}$
under temporary bounds. [D12](D12.md) tests the thin averages
at the two faces and the midpoint before absorption. Establishing
the temporary bounds from initial data and validating the
general-data flow remain separate. The operator tests above
give no regularity threshold for nonlinear well-posedness.
