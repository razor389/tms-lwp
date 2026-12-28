# D27 · Angular length, the observation norm and sharpness

23 December 2026 · [Question](D27.md) · [PDF](../review/D27.pdf#page=23) · [Offline reader](../review/D27.html#sec:angles) · [TeX](../review/D27.tex) · [Next](D28.md)

## Scope and dependencies

The claims in Sections 8–10 are for the signed scalar comparison
wave (4.2) built on one given smooth exact graph under (2.6).
All constants are uniform in the graph within that class, the scale,
the interval, the data and the observations. The immersions,
smallness and label annuli are those of Sections 2 and 4–7.
The smooth higher norms justify differentiation and enter none
of these constants. No new estimate from the literature is used.

| Claim | Proof | Inputs |
|---|---|---|
| Angular strip for $\nu\ge\lambda^{-1}$ | [§§8.1–2](../review/D27.pdf#page=23) | (2.6)–(2.7), (5.1)–(5.2), (5.9), (6.2), (6.8), (7.2) |
| All widths and the quadratic expansion (8.11) | [§§8.3–4](../review/D27.pdf#page=25) | §4.3, the same bounds through order two, §8.2 |
| Signed kernel, arbitrary observations and sampling | [§9](../review/D27.pdf#page=27) | (4.2), §4.3, (7.2), **only** (7.10) for the angular length |
| Packet lower bounds and optimal Lorentz index | [§§10.1–2](../review/D27.pdf#page=29) | (6.3), (7.2), (8.11), (9.2), nonzero radial cutoff |
| Cost for separate inputs | [§10.3](../review/D27.pdf#page=31) | §7.5, (9.1), (10.1) |

## Angular calculation and independent checks

For $T_0=t-s\ge0$, $R=|x-y|$, $\mathfrak d=T_0+R>0$,
the first calculation in [angles.tex](../tex/angles.tex)
uses $d_0=X(s)-y=x-y-T_0\omega+O_{C^1}((\varepsilon+\delta)T_0)$.
Euler and angular differentiation of the fixed-endpoint phase
give the two rows of (8.3) with the **same** averaged matrix.
Eliminate the first column. With $z=\nu/\mathfrak d\le1/64$,
a nonempty strip forces $R\ge31\mathfrak d/64$ and
$\cos\theta\ge-1/4$. Thus $x=y$ is excluded. The transverse
component has derivative at most $-29\mathfrak d/128$ on
$|\theta|\le\pi/3$. On the adjoining arcs its modulus is at
least $(31\sqrt3-2)\mathfrak d/128$. The central exceptional
interval costs $10\sqrt z$. Equation (8.6) bounds the
**diameter** on each of the other arcs by $32\sqrt z$.
This counts gaps only once. Equal times give the transverse
case. No minimum separation is assumed.

The first invalid shortcut would be monotonicity of the original
phase outside a fixed arc of radius $O(\sqrt z)$ at angle zero.
The zero can move by $O((\varepsilon+\delta)T_0/R)$, and the
longitudinal term can have either sign. The calculation uses
the actual transverse displacement and an integrating factor.
No derivative of the averaged matrix enters. The cost for the
additive correction on a straight spacetime segment is bounded
both by $\mathfrak d\varepsilon M_c^{-1/3}$ and, if $T_0>0$,
by $\mathfrak d\sqrt{\mathcal I([s,t])/(M_c T_0)}$.
This tolerates an arbitrary number of concentrations. The
geometric mean of the first bound and the endpoint height
bound gives $\varepsilon\sqrt{\mathfrak d}M_c^{-5/6}$.
The rounding inequality $\lambda\le2M_c^{3/2}$ covers the
lowest dyadic scale too.

Smallness in $C^1$ alone cannot give all widths. As in
[D07b §5](D07-labels.md), add
$(t-t_*)(1-\cos\theta)\chi_0(\theta/\gamma)$ to the flat
phase, with a smooth angular cutoff equal to one near zero.
Its spacetime differential is $O(\gamma)$ in angular $C^1$,
yet the difference on $x-y=T_0(1,0)$ vanishes on a whole
arc. This tests a perturbation estimate without the graph
identity. For the true correction factor out $B^*$ before
differentiating (8.8). The large factor $P_*r_0$ is always
multiplied by another $r_0$, so the cost is bounded by
$C(\varepsilon+\delta)^2 M_c^{-1/6}$. Differentiation of
transport at fixed coordinates gives (8.10), avoiding an
estimate of $\partial_x\widehat w$.

An independent way to check (8.11) uses the very same curve
$x(l)$ at label $\omega_0$ for every test label $\omega$.
At the two events on that curve,
$$
 (\Delta\widetilde u)'=
 \int_s^t\omega'\cdot\widehat B(l,x(l),\omega)
  \big(\widehat w(l,x(l),\omega_0)-\widehat w(l,x(l),\omega)\big)\,dl .
$$
This follows by differentiating the homogeneous phase in the
label, then following the curve with that label held fixed.
The integrand is $\omega'\cdot(\omega_0-\omega)$ up to
$O((\varepsilon+\delta)\angle(\omega,\omega_0))$. Integrate
from $\omega_0$ along the shorter arc. This proves the sign
and quadratic error for either order of the events. On a tilted
plane the null profile test in [D07b §5](D07-labels.md) shifts
the double zero by $-\ell_2\Delta h\,e_2$ in the transverse
direction. That profile has infinite transverse norm and serves
only to test the identities.

A second strip proof uses the exact transported labels. Cover
the circle by finitely many arcs, on each of which a fixed unit
vector $a$ satisfies $a\cdot\omega\ge3/4$. Solve uniquely for
$z_1$ by
$\widetilde u(s,y+z_1 a,\omega)=\widetilde u(t,x,\omega)$,
using $\omega\cdot\widehat B a\simeq1$. Thus
$|z_1|\simeq|\Delta\widetilde u|$. Let $D$ average $\widehat B$
from $y+z_1a$ to $\widehat X(s,\omega)$ at $s$. Euler and
the derivative of this equation give
$$
 D(\widehat X(s,\omega)-y-z_1a)
     =\omega' z_1'(\omega\cdot\widehat B(s,y+z_1a,\omega)a).
$$
Take the determinant with first column $Da$ to obtain
$$
 z_1'=\frac{\det D}{(\omega\cdot Da)
       (\omega\cdot\widehat B(s,y+z_1a,\omega)a)}
             a^\perp\cdot(\widehat X(s,\omega)-y).
$$
Here $a^\perp$ denotes positive rotation by $\pi/2$.
For $T_0\ge\mathfrak d/4$ the last factor has derivative
$\le-c\mathfrak d$ by (8.10), and the prefactor is positive
and comparable to one. Between any two strip points on the
same side of a possible zero this gives
$c\mathfrak d|\theta_2-\theta_1|^2\le|\Delta z_1|\lesssim\nu$
where $\Delta z_1$ here is the angular increment. When
$T_0<\mathfrak d/4$ the strip for $z\le1/64$ lies where
$|\cos\theta|\le1/2$ about the direction $x-y$, and $|f_0'|$
is bounded below by $c\mathfrak d$ with fixed sign on each of
the two arcs. The first proof was retained in the manuscript
to isolate the weaker hypotheses sufficient for (9.3).

## Observation and packet tests

[Dispersion](../tex/dispersion.tex) pairs only equal signs.
The time derivative acts on the phase and leaves the factor
$i\sigma a\partial_t\widetilde u$. The radial measure is
$\lambda^2 a\,da\,d\omega$. The dyadic radial estimate gives a
summable $2^{-3j/2}$ including both signs and every spatial
output. Use the volume bound on the coincident diagonal.
At times selected by a finite spatial maximum, the adjoint
takes values in the input Hilbert space. This bypasses
identification of the dual of $L^\infty_x$.

Let $r=\lambda^{-1}$ and $m_r$ be the supremum of the masses
of closed windows of length $r$. For any finite
positive measure, the time kernel integrates over $E$ to
at most $C\sqrt{m_r\mu(E)}$. Testing at nested superlevels
$E_j$ with weights $2^j\mu(E_j)^{-1/2}$ leaves
$\sum_{j\ge l}2^{j+l}\sqrt{\mu(E_j)}$.
Summation in $l$ gives exactly the square of the dyadic
$L^{4,2}$ norm up to constants. Strict levels commute with
increasing rational maxima even at atoms. The measure is
only for observation. All graph and source integrals use $dt$.

The [sector inputs](../tex/packets.tex) have area
$\lambda^2(a_2^2-a_1^2)\gamma/4$. This produces a lower
bound $\lambda\sqrt\gamma$ up to cutoff constants for each
of the two indicated rows on a single prescribed corrected
curve. A window carrying half the supremal mass proves
the lower bound for arbitrary observations. On intervals
of length $m$, the exact additional cost for $1\le p<2$
is $(1+\log^+(\lambda m))^{1/p-1/2}$. For the upper bound
split amplitudes at $\lambda^{3/4}m^{-1/4}$ and use (9.2)
above that threshold. For the lower bound the sector widths
decrease by four, while the lengths increase by sixteen.
One sign flip gives probability at least a half at each
time. The time windows may overlap, since the **level**
intervals are disjoint. Passing from the expected length to
its power uses $L_j^{p/4}\ge m_j^{p/4-1}L_j$ for
$0\le L_j\le m_j$. Concavity alone gives the wrong direction.

## Adversarial review and changes

The independent derivations covered the direct displacement
argument, exact transport with a determinant calculation, and
the signed kernel with general observation measures. They
were compared with [D07a](D07-angle.md), [D07b](D07-labels.md),
[D07c](D07-spacetime.md), [D07d](D07-determinant.md) and the
grid needed in [D24b §3](D24-waves.md). Three fresh referee
passes separately checked §§8, 9 and 10. The first verified
the constants, the order of matrix factors and the sign at
the double zero. The following issues from the other two
reviews have been corrected.

* In (9.6), a maximum mesh size is insufficient. Arbitrarily
  many tiny cells near a time where the wave is nonzero make
  the sum unbounded even at fixed frequency. For the equal
  cells $[a+kr,a+(k+1)r]$ each closed window of length $r$
  meets at most three cells, counting both shared faces.
* In (10.3) the lower bound along a curve requires a **fixed
  corrected label**. On the flat graph at $x(t)=0$, for a unit
  input, Plancherel in time gives
  $\|\lambda\psi_f(t,0)\|_{L^2(\mathbb R)}\lesssim_\chi\sqrt\lambda$.
  Indeed the radial transform has integrand
  $\rho\chi(\rho/\lambda)\int f_\sigma(\sigma\rho\omega)\,d\omega$
  up to a unit phase and constants. Cauchy–Schwarz on the circle
  and $\rho^2\lesssim_\chi\lambda\rho$ give the square bound.
  Use the global flat wave and restrict to $J$. Its distribution
  is bounded by $C_\chi\lambda/a^2$ up to $C_\chi\lambda$
  and vanishes above that height. Integration gives
  $C_{\chi,p}\lambda^{3/4}$ in $L^{4,p}$, without a logarithm.
  The expectation in §10.2 must also be taken on the specified
  $J$, since a lower bound on $I$ would not localize. Both
  corrections and the matching upper bound were rechecked.

The extra $\lambda^{1/12}$ in (10.4) is attained on flat full
pieces for independent unit inputs. This does not give a loss
for a single propagated solution. The statements for smooth
graphs establish no sharpness threshold for local well-posedness.

## Status and next dependency

The reviews found no remaining gap in these implications
under (2.6) and the cited sections. They are internal checks.
The offline PDF was printed from the local reader. The code
checks include finite tests for observation cells, dyadic levels
and random signs. They do not certify the proof or constitute a
native LaTeX build. The first pending manuscript line is
[(10.5)](../review/D27.pdf#page=31). [D28](D28.md) asks for
the full frame derivative and the energy current at any trace.
Transfer of (9.6) to spatially projected one-forms, the slope
bound (1.7) and the nonlinear theorem remain pending here.
