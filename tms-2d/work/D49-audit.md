# D49 · Audit of higher covariant energies

24 December 2026 · [Question](D49.md) · [PDF §33](../review/D49.pdf#page=286) · [TeX](../tex/higher.tex) · [Reader](../review/D49.html#sec:higher) · [Next calculation](D50.md)

## Result and dependencies

[Theorem 33.1](../review/D49.pdf#page=286) proves
[(32.34)](../review/D49.pdf#page=285) with one threshold
for all integers $m\ge1$. In the normalized chart
$|p|\le A_1$, $Q_p\ge q_1>0$, take a smooth exact graph on a
compact interval $J$ of positive length satisfying
[(11.1)](../review/D49.pdf#page=34) with small
$E=\sup_J\|q(t)\|_{H^{4/3}}$. With $V_m=\mathbf D^{m-1}\Theta$,
$$
 \mathcal E_m^\circ\simeq_m\|V_m\|_2^2\simeq_m\|q\|_{\dot H^m}^2,\qquad
 \mathcal E_m\simeq_m\|q\|_{H^m}^2,\qquad
 |\partial_t\mathcal E|\lesssim_m B^2\mathcal E
$$
for each energy, including one-sided derivatives at both faces.
The constants allow the plane family, fixed cutoffs and $m$.
They are independent of interval length and higher smooth norms.

Inputs are the [Gauss and Codazzi identities](../review/D49.pdf#page=6),
[(2.5)](../review/D49.pdf#page=7), [(5.4)](../review/D49.pdf#page=16),
the [full frame](../review/D49.pdf#page=34) and the [one-form
current](../review/D49.pdf#page=39). There is no dispersive
hypothesis in this energy theorem. Theorems 31.1 and 32.1 enter
for persistence from data and realization of the slice tests.
No new external estimate is used. [D14c](D14-covariant.md) and
[D14d](D14-tests.md) were checked as earlier calculations.

## Commutation and products

1. The curvature operator in [(33.2)](../review/D49.pdf#page=287)
   acts with a minus sign on each covariant position, including
   every ordered derivative slot. At $r=1$ the matrix cubes
   cancel, leaving $-(\Theta_{\rho\sigma}\Theta^{\rho\sigma})
   \Theta_{\alpha\beta}$. The [direct coordinate check](../review/D49.pdf#page=289)
   gives $-6c^3$ at the diagonal jet $(2c,c,c)$ in component
   $11$ and $+2c^3$ for the mixed jet $h_{01}=h_{10}=c$
   in component $10$. Both detect the Lorentzian sign.
2. Contract [after commutation](../review/D49.pdf#page=290).
   Each derivative of a contracting vector costs $C B^2$ by
   Proposition 11.1. The skew and time entries matter. The
   deformation tensor alone is sufficient only for the metric
   term in the stress divergence. Differentiating the contracted
   columns first would introduce uncontrolled higher derivatives
   of the frame.
3. Solving the time rows gives products of positively
   differentiated slopes with total order $m+1$ in the curvature
   terms and $m$ in the recovery error. The new [slice bound](../review/D49.pdf#page=292)
   uses $M_d=\sup_{j\in\mathbb Z}2^{dj}\|\dot P_j q\|_\infty$.
   For $s\ge2$ integer orders $a_i\ge1$, $0\le d<1$, put
   $t_*=\sum_i a_i-(s-1)d$. The split at $R$ costs
   $M_d R^{a_i-d}+Z(x)R^{a_i-t_*}$ with $\|Z\|_2\lesssim\|q\|_{\dot H^{t_*}}$.
   Choose $R^{t_*-d}=Z/M_d$ before multiplying. The exponents
   of $Z$ sum to one. Absolute input sums stay inside the
   spatial norm. There is no output orthogonality assumption.
4. For $s\ge3$ take $d=1/(s-1)$ in the curvature term, yielding
   $M_{1/2}^2\|q\|_\infty^{s-3}\|q\|_{\dot H^m}$.
   The full current still uses $B^2$.
   For recovery take $d=1/(3(s-1))$. Quadratic coefficients
   are $O_m(|p|+|q|)$, so [(33.12)](../review/D49.pdf#page=293)
   gains the full third of a derivative. Interpolating with
   $\|q\|_2$ gives [(33.13)](../review/D49.pdf#page=294)
   without shrinking the threshold with $m$.

## Recovering the homogeneous norm

The preceding interpolation leaves a lower norm. Direct
absorption at top order would require $C_m\|q\|_\infty$ small.
For [(33.14)](../review/D49.pdf#page=294) we use a separate
argument, requiring only a fixed coefficient ball and a fixed
upper bound on $\|\partial_x q\|_2$ in the smooth Sobolev class.

For $m\ge2$ normalize the top derivative to one by spatial
rescaling and suppose $\|V_m\|_2\to0$. The scaling preserves
$\|\partial_x q\|_2$, hence a uniform $L^2$ bound for the
connection. Lower arrays are bounded in $L^2\cap L^4$.
In particular the argument uses no bound on the rescaled
inhomogeneous norm of $q$.

On each [translated annulus](../review/D49.pdf#page=296)
discard directions whose radial $L^2(s\,ds)$ norm of the
connection between $1$ and $2R$ exceeds $\Lambda$. Their
contribution costs $O_m(\Lambda^{-1/2})$ by Hölder. Along the
other rays the connection integral costs $\Lambda\sqrt{\log(2R)}$.
A planar $L^2$ norm cannot bound a fixed ray integral. A smooth
function equal to one on a radial segment with angular support
of width $\eta$ has planar norm $O(\sqrt\eta)$. We take angular
$L^2$ after the radial estimate. For
$h_k=\sup_z\|V_k\|_{L^2(B_{1/4}(z))}$ and $D_R=\sqrt{\log(2R)}$
this gives [(33.18)](../review/D49.pdf#page=297),
$$
 h_k\lesssim_m\Lambda^{-1/2}
    +e^{C_m\Lambda D_R}\big(R^{-1}+R D_R h_{k+1}\big).
$$
Take the sequence limit first, then $R\to\infty$ and finally
$\Lambda\to\infty$. This gives $h_1\to0$. At fixed cutoff,
convolution on a translated grid gives local-to-global
$L^\infty$ control of each derivative by $C_l h_1$.
The [high tail](../review/D49.pdf#page=295) costs
$C_{m,p'}2^{-2l/p'}$ in $L^{p'}$, $2<p'<\infty$.
Thus every product of $s\ge2$ factors in the spatial rows
vanishes in $L^2$ by taking $p'=2s$. Since $a_q$ is bounded
below, all ordered top derivatives vanish in $L^2$, contradicting
normalization. The case $m=1$ is immediate from $\Theta=a_q\partial q$.

## Current, persistence and scope

The [top energy](../review/D49.pdf#page=299) sums the stresses of
the contracted forms. The other energy adds the exact form $q$.
The positive density is $\sqrt{\det g}\,S[G] (T,e_0)$ in $dx$.
For $\mathfrak j=S[G] (T,e_0)T+V$ the spatial flux is
$\varrho V^i-\beta^i h[G]$. The [integrated identity](../review/D49.pdf#page=300)
uses $\varrho\,dt\,dx=n\,dt\,d\mu_g$. Exhaustion costs
$O_m(R^{-1}|J|\sup_J\|q\|_{H^m}^2)$ at radius $R$.
The solved time rows and uniform convergence of the
[frame with its first derivatives](../review/D49.pdf#page=36)
give continuity of the integrated source up to both faces.

By the [one-face estimate](../review/D49.pdf#page=247)
and [smooth existence](../review/D49.pdf#page=261), on each
half $\mathcal I(J)\lesssim |J|^{2/3} E_{1/3,0}^2$. Then
[(33.24)](../review/D49.pdf#page=301) gives uniform persistence
from the data in $H^m$ and $\dot H^m$, and the restart in
[(32.18)](../review/D49.pdf#page=271) may use
$M_*=C_3\|q^{\rm in}\|_{H^3}$. The supremum is outside each
Sobolev norm. No $X_m$ conclusion is used here. At finite
cutoff [(32.11)](../review/D49.pdf#page=267) prevents a direct
application. This calculation does not bound the cutoff threshold
in Proposition 32.2 using only the lowest initial norm.

## Exact tests and review

For each fixed $m\ge2$ the [polynomial velocity](../review/D49.pdf#page=302)
has vanishing linear jet for $V_m$ on a disk. The commuted
trace there has center coefficient
$\sum_{l=1}^{m-1}(l+1)3^{m-1-l}$. The factor $l+1$
counts the two form slots and every derivative slot.
The frame error costs one extra amplitude on the disk.
Thus [(33.28)](../review/D49.pdf#page=304) attains the size
of the source even after contraction. The pointwise estimate
by $C_m B^2|V_m|$ alone fails. In the [spatial recovery test](../review/D49.pdf#page=305)
the exact last time component reduces to
$a(v)^{-1}\partial_1^{m-1}(a(v)^2\partial_1v)$.
With a nonzero time tilt or a compact constant region of
initial velocity at $p=0$, [(33.30)](../review/D49.pdf#page=306)
forces the gain of $1/3$ and the stated amplitude powers.
Neither test establishes sharpness of the signed energy
variation or of the threshold for local well-posedness.

Three independent derivations covered the geometry, energy
and product bounds. Three fresh AI referee passes reviewed the
commutation and current, the homogeneous lower argument and
the two exact tests. The ray review identified the need to
keep the radial source norm inside the angular integral.
The coordinator recomputed the formulas and wrote the section.
Human verification of the proof and its dependencies remains open.

[Local checks](../tools/check.py) include 243 coordinate fourth
jets, the product exponents and fifteen ordered curvature traces.
The 307-page linked PDF was printed from the offline reader.
Native LaTeX compilation remains untested. [D50](D50.md) begins
[(33.32)](../review/D49.pdf#page=307). Scalar recovery,
stability, the rough flow and general-data localization
remain separate.
