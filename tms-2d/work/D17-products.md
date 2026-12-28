# D17f · The boundary of the absolute product estimate

22 December 2026 · [Potential](D17-potential.md) · [Exact examples](D17-sharpness.md)

## 1. Four independent interpolation weights

This part tests a deduction from norms. We make no
assumption that the dispersive estimates extend below
the proved range. On a unit interval consider two
second forms and two wave heights with block bounds
$$
 \|P_j f\|_{L^\infty L^2}\le\lambda^{-a}c_j,\qquad
 \|P_j f\|_{L^4 L^\infty}\le\lambda^{5/6-a}c_j,
 \qquad \lambda=2^j,\quad \|c\|_{\ell^2}\le1 . \tag{1}
$$
Take $a=\gamma$ for each form and $a=1/2$ for each wave.
There is no relation between the four sequences.
Pairing a potential with a wave and a dual wave leads
to the integral of the product of these four factors.

With weight $\theta_i$ on the second norm of (1),
the spatial reciprocal is $(1-\theta_i)/2$ and the
block power is $5\theta_i/6-a_i$. In a proof that
bounds each factor separately with nonpositive power,
the two wave weights are at most $3/5$ and the two
form weights at most $6\gamma/5$. Thus spatial Hölder
requires
$$
 2=\sum_i\theta_i\le6/5+12\gamma/5 . \tag{2}
$$
Adding spatial Bernstein does not help. Decreasing a
spatial reciprocal by $\eta$ costs $2\eta$ in the
block power, while increasing the interpolation weight
by $2\eta$ costs $5\eta/3$. At equality the four time
reciprocals sum to $1/2$, leaving slack in time. The
first line of D17c (5) realizes this endpoint.

This calculation concerns one specific proof of a product
estimate. We next test even the norm implication itself.

## 2. Concentration at one frequency

Fix a nonzero real Schwartz function $\psi$ with Fourier
support in the unit disk. For large dyadic $\lambda$ set
$$
 f_a(x)=\lambda^{5/6-a}\psi(\lambda^{5/6}x)e^{i\lambda x^1}
$$
constant in time. Only a bounded number of comparable
annuli meet the support. The spatial $L^2$ and $L^\infty$
sizes are comparable to $\lambda^{-a}$ and
$\lambda^{5/6-a}$. Thus (1) holds up to a fixed
normalization. These profiles even obey the corresponding
short fourth norm bound from D13a since $h^{1/4}\le h^{1/12}$.
For the wave the weight $M_j$ of D16b (3) is at least
$h^{1/4}$ on every shorter interval. Both branches in
its fourth power are at least $h$.

Take $A=f_\gamma$, $z=f_{1/2}$. Then
$$
 \int_0^1\!\!\int |A|^2|z|^2\,dx\,dt
       =\lambda^{2/3-2\gamma}\|\psi\|_4^4. \tag{3}
$$
Using conjugate factors cancels the carriers, so even
the integral of the product realizes (3). Real tests
follow by writing each squared modulus as the sum of
the two real squares. This excludes any uniform absolute
four-factor bound from (1) for $\gamma<1/3$.

One can also test the exact thresholds in D17c (5).
Use the same $A$ and $z$, and take $R,O$ as there.
Spatial dilation gives
$$
 \frac{\||A|^2 z\|_{R'}}{\|z\|_O}
   \simeq\lambda^{(5/3)(1/b_R+1/b_O)-2\gamma}. \tag{4}
$$
This includes the time norms because the interval is of
unit length. The exponent becomes positive below the
corresponding entry of the table. At $\gamma=1/3$,
$\|z\|_S\simeq1$, $\|z\|_{S_0}\simeq\lambda^{-1/42}$,
and $\||A|^2 z\|_{S_0'}\simeq\lambda^{1/42}$.
Thus even using the full pair of wave bounds does not
force a uniform $S_0'$ source estimate at this index.

These profiles test (1) alone. No compatibility with
the graph or wave equations has been imposed. The
obstruction applies to these absolute estimates. Whether
the signed equation admits a lower Sobolev threshold
requires additional analysis.
