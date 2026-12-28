# L37-04 · The physical theorem and a fixed center

26 December 2026 · [Card](L37.md) · [Manuscript](../tex/overview.tex)
· [Read the overview](../review/2026-12-26-overview.html)
· [Next](L38.md)

**Verdict.** Accept (L37.1). In fact one may use the open
ball of radius exactly $d=|\tau_*-\tau|$ in units of $d$.
The point belongs to a nonempty compact set determined by
the solution and the choice of finite maximal end. No point
selection after fixing the approaching sequence is necessary.

Theorem 1 of the overview is L35 Lemma 1, with the proof
route through the 23 modules checked in [L36](L36-05-result.md).
It covers all finite $s>8/3$ and weighted equality. Lemma 2
and Theorem 3 give the new local statement. These are internal
results, with a [trace calculation](L37-01-trace.md), an independent
[localization argument](L37-02-center.md),
a [mathematical audit](L37-03-audit.md) and a
[manuscript audit](L37-03b-overview.md).

## Claim with the exact radius

In physical graph coordinates $X=(\tau,z)$ take the maximal
solution of L35, $P=d_X\phi$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$. Write
$$
 \begin{gathered}
 r=\min(s-1,7/4),\quad \rho=r-3/2,\quad
 \Delta=r-5/3,\quad\epsilon_r=\begin{cases}\sqrt\Delta&\Delta>0,\\1&\Delta=0,\end{cases}\\
 Z(V)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jV\|_2)_{j\ge0}\|_{\ell^6},
 \qquad A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V).
 \end{gathered}
$$
Keep the weight in the data topology at equality. Take positive
component norms and Lebesgue measures. For $G=P(\tau)$ set
$$
 \mathcal N_H(G;y)=
 \inf\{ A_r(V): V(\xi)=G(y+H\xi)-p'\ \text{on }B_1,\quad
                  p'\in\mathbb R^4,\ V\in H^r(\mathbb R^3)\}.
$$
The infimum uses unrestricted ambient rows in unit variables.
Let $\mathcal S_*$ consist of points at which no neighborhood
has both a uniform positive margin and bounded cutoff slope in
$A_r$ on a final one-sided interval, as in eq:ov-regular.

For each finite maximal end $\tau_*$, $\mathcal S_*$ is
nonempty and compact. For every $x_*\in\mathcal S_*$,
$A\ge0$ finite, $q_0>0$, trace time with $0<d<1/8$,
$H\ge d$ and $|y-x_*|\le H-d$, we have
$$
 \begin{aligned}
 |G(y)|\le A,\quad Q(G(y))\ge q_0
   &\ \Longrightarrow\quad \mathcal N_H(G;y)\ge c\epsilon_r,\\
 |G(x_*)|\le A,\quad Q(G(x_*))\ge q_0
   &\ \Longrightarrow\quad \mathcal N_H(G;y)\ge c(H/d)^\rho\epsilon_r .
 \end{aligned}                                                       \tag{1}
$$
Here $c=c(A,q_0,\text{profiles})>0$ may be reduced to cover
both estimates. It is independent of higher norms, the lower
order in its full range, positions, scales and time orientation.
In the second line no pointwise assumption at $y$ is needed.
For global pointwise bounds near the end, the exact-radius
conclusion applies at every such time about every one of the
same fixed points. The claim is conditional on a finite end.
It does not construct a singular evolution.

The original $\mathcal A_R$ equals the quotient on $B_8$ in
units of $R$, comparable to $\mathcal N_{8R}$ by fixed dilation
in both directions. Also $\mathcal A_R\ge\mathcal N_R$ by
restriction. This proves the requested range $2d<R\le4d$.

## Why the launch is possible

The derivatives and weights in [Lemma 2](../tex/overview.tex)
are essential. For $B=B_H(y)$ and $0<u\le H$, define
$$
 D_u^2=u^{-3}\iint_{\substack{z,z'\in B\\|z-z'|\le u}}
               |\partial_z G(z)-\partial_z G(z')|^2\,dz\,dz' .
$$
Then
$$
 \mathcal N_H(G;y)\simeq H^{-1/2}
 \left(\|\partial_zG\|_{L^2(B)}
       +\|(\omega_j2^{(r-1)j}D_{H2^{-j}})_j\|_{\ell^p}\right),        \tag{2}
$$
with $(p,\omega_j)=(2,1)$ for $\Delta>0$ and
$(6,\sqrt{1+j})$ at equality. In the strict case shell
summation replaces the second contribution by the integral in
(L37 step 1) with factor $H^\rho$. The gradient term remains
because differences of a constant gradient vanish.

For a raw ambient extension $V$ from $B_8$, the compatible
cutoff of L36-03 costs $C A_r(V)$. With $W=G(y+R\,\cdot)$
its slope is $\eta(V-V(0))+(0,H_1\partial\eta)$, where
$H_1(0)=0$ and $\partial H_1=(W-W(0))_{\rm sp}$ there.
The last term costs $C\|V\|_{H^r}$ in $H^2$, including
the ball, by embedding and the product rule.

For the full unit ball use three radial reflections
$\Phi_i((1+t)\omega)=(1-it)\omega$ with coefficients
$(6,-8,3)$. Evaluation of polynomials of degree at most
two at $i=-1$ shows that the reflected derivative and
Hessian give the correct jets. Across the boundary the
difference kernel in (2) may enlarge its radius by a
factor eight. This costs a bounded index shift.
Reflect the centered height before taking its gradient.
L37-02 §3 gives a second proof by pulling back an arbitrary
row on each collar and paying the extra differentiated
height cutoff away from the seam. A lower-order extension
suffices, including for $s>11/4$.

## Quantifiers, exterior and the two radii

Use L35 to fix a time near the zero solution **before**
choosing the exterior trace time. At one time closer to the
end than that lifetime, cut off the physical height and
velocity to keep their tails. The new slope tends to zero
in $A_r$ by uniform multiplication, finite-frequency
approximation and the $H^2$ bound on the extra height term.
L33 Lemma 7 compares the resulting graph on the exterior
up to every compact time truncation. The regular set is
open, and the remaining set lies in a compact ball. If that
set were empty, a finite spatial partition and this exterior
estimate would give a uniform global $A_r$ bound and common
positive margin, contradicting L35 eq:fl-restart.

For the first line of (1), a comparison launched on $B_H(y)$
would only give $B_{H-d}(y)$ in the limit. At tangency and
especially at $H=d$ this inference does **not** give an open
neighborhood. The repair is the estimate
$$
 |\mathcal N_{H'}(G;y)-\mathcal N_H(G;y)|
 \le A_r(G(y+H'\,\cdot)-G(y+H\,\cdot)).
$$
At a fixed trace the right side tends to zero as $H'\to H>0$,
also for $Z$, by finite tails and local boundedness of dilation.
A strict failure therefore gives some $H'>H$ with the same
smallness. L37-03 §4 has smooth exterior bumps excluding a
uniform enlargement from the original smallness alone.

With $p=G(y)$ the chart in eq:ov-chart takes the compatible
unit perturbation to $C_p^{-T}E\circ D_p^{-1}$, including
the shift in the time row. The chart and inverse are uniformly
bounded for the tested $A,q_0$. Use L31 at slope order $r$
on its full $[-1,1]$. Since $n_p\le1$ this covers the physical
duration $H'$ in either direction. L33 identifies this
reference on all truncated cones and hence on the fixed
open ball $B_{H'-d}(y)$ through all remaining times. It
contains $x_*$ even in the original tangency case, a
contradiction.

For the second line first launch at $x_*$ with $H=d$.
For nested balls the independent estimates in L37-03 §4 and
L37-03b §4 give
$$
 \mathcal N_d(G;x_*)\lesssim (d/H)^\rho\mathcal N_H(G;y).
$$
Indeed below physical frequency $1/d$, the unit input block
$l$ costs $C(d/H)2^{(1-\rho)l}d_l^r(V)$ after subtraction
of a constant and multiplication by a cutoff. Above it use
the full dilated blocks, whose frequency shift only decreases
the weight up to a uniform factor. The compatible bump in
L37-03b §4 attains this power even at internal tangency.
This is sharpness for a trace estimate.

## Limits and review record

L37-01 (12) and L37-03 §4 give compatible data of size
$O(\delta)$ in $H^{5/3}$ plus the weighted block supremum
but quotient $\gtrsim\delta N^{1/6}$ for $N$ occupied scales.
The supremum hypothesis of L33 alone cannot replace the
sixth power norm in this launch. A fixed unit block also
rules out bounding an arbitrarily shifted output weight by
the same unshifted unit norm. These tests concern traces.
The first missing graph estimate remains
$$
 \mathcal I(q,K)\stackrel{?}{\lesssim}
 |K|^{1/3}\|q(t_*)\|_{H^{5/3}}^2
$$
on unrestricted small smooth normalized graphs under the
temporary bounds. A replacement for the weighted reference
condition in L33 would also be needed.

The [initial overview](../review/2026-12-26-overview-initial.html)
gave a wrong final equation number for L35 and left boundedness
of the multiplier itself implicit. The revised source uses
(1.1)–(1.9), requires boundedness of the multiplier and its
first two derivatives, specifies the trace domain
and time direction, and includes the nested estimate. The
manuscript referee checked the revision. Native TeX layout
is unverified because the compiler is unavailable. The
dated review uses offline MathML.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L37.md) | (L37.1) and tests | 9A25198C5524 |
| [Traces](L37-01-trace.md) | §§1–5 | FF2F8846065D |
| [Centers](L37-02-center.md) | §§1–7 | 1CA474542C66 |
| [Mathematical audit](L37-03-audit.md) | §§1–4 | F5FED769E7AB |
| [Manuscript audit](L37-03b-overview.md) | Review of both versions, §4 | 9EFAA1B8D3EA |
| [Prior composition](L36-05-result.md) | (1)–(5) | 896141FDB35D |
| [Initial text](../review/2026-12-26-overview-initial.tex.txt) | Superseded draft | 64999270E76A |
| [Final overview](../tex/overview.tex) | Theorems 1 and 3, Lemma 2, eq:ov-nested | 8081BFC7CF03 |
