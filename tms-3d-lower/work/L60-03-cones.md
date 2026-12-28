# L60.03 · Identification on physical cones

27 December 2026 · Independent focused review of edition 17

**Disposition.** Supported under the stated inputs. I found no unsupported
inference from the end of §16 through (17.16) and the identification in
§18. I grant Lemma 3, the smooth speed-one agreement in §15, the interior
smoothing estimate and the smooth short evolution, comparison and restart
in §16. The audit concerns an arbitrary competitor of Theorem 1 against
the reference of order $5/3<r\le7/4$. It gives no comparison between two
arbitrary competitors both known only at order $5/3$ without a reference.

The assembled UTF-8 source has SHA-256 prefix `3C3A05C8C0E3` after
expanding the master inputs with normalized newlines. The table gives
raw file hashes. Line numbers below refer to the individual files.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Master](../review/2026-12-27-publication-17-final/main.tex) | 21–39, 42–64 | 3E142EB18A4E |
| [Theorem](../review/2026-12-27-publication-17-final/sections/theorem.tex) | 10–18, 28–47, 49–83, 94–99 | 7BA10FD03844 |
| [Plane chart](../review/2026-12-27-publication-17-final/sections/geometry.tex) | 21–64, 76–78 | 13622645D624 |
| [Traces](../review/2026-12-27-publication-17-final/sections/traces.tex) | 7–19 | 651A0D6CA847 |
| [Smooth traces and system](../review/2026-12-27-publication-17-final/sections/smooth.tex) | 10–17, 272–305 | 98B7E6FD008C |
| [Negative norm](../review/2026-12-27-publication-17-final/sections/comparison.tex) | 10–13, 327–334, 506–522 | 19407752ACB0 |
| [Smooth cones](../review/2026-12-27-publication-17-final/sections/completion.tex) | 41–93 | 61C5D5860187 |
| [Short evolution](../review/2026-12-27-publication-17-final/sections/short.tex) | 15–45, 114–187, 204–211, 327–345 | E49073CD95F2 |
| [Physical cones](../review/2026-12-27-publication-17-final/sections/cones.tex) | 1–416, (17.1)–(17.16) | 000FA001E00B |
| [Assembly](../review/2026-12-27-publication-17-final/sections/assembly.tex) | 9–30, 157–176 | 93D1647589AA |
| [Restart](../review/2026-12-27-publication-17-final/sections/flow.tex) | 187–209 | A80940747C9A |

## Physical time and the local norm

Fix either $\epsilon$, $0\le d<R_0$, and two distributional solutions
near (17.1) with the indicated one-sided faces, margins and local
$L^\infty_\tau H^{r_i}_z$ bounds, $r_0=r$, $r_1=5/3$. Assume equality
of slopes on the base. Use $s=(\tau-\tau_c)/R$ and $y=(z-z_c)/R$,
dividing the height by $R$. The velocity remains $P_{\rm t}$.
Evaluating at $s=\epsilon a$ inserts $\epsilon$ in the derivative
of the path. In the plane chart from a launch face the time increment
is $n_p\Delta s$, $0<n_p\le1$, and the shear adds a translation.
The fixed linear spatial change gives equivalent $|\xi|^{-1}$ weights
down to zero and bounded block overlap including the ball. This
validates the durations and signs at short lines 327–343 even for
a tilted plane with $|p_0|>1$. All cone distances use physical slices.

For $V=(f,\partial_y h)$, the primitive of the spatial row of
$V(\rho\,\cdot)$ is $h(\rho\,\cdot)/\rho$. A unit gradient test becomes
$\rho^{1/2}\psi(\rho\,\cdot)$ on $B_1$. Both terms therefore give
$\mathcal N_\rho(V)=\rho^{5/2}\mathcal N_1(V(\rho\,\cdot))$ with
Lebesgue measure. Centering minimizes the first term and zero extension
of a test preserves its gradient norm. These facts give monotonicity,
the restriction bounds (17.3) and continuity by $L^2$ dilation. For
the global gradient bound one recovers an $L^2$ primitive by the
multiplier $-\mathrm i\xi\cdot/|\xi|^2$ on that row. Its local
constant disappears. No global negative norm of the competing slopes
is assumed.

## Reflection and the two uses of the extension

At cones lines 82–130 the coefficients give
$\sum c_i=1$, $\sum i c_i=-1$, $\sum i^2c_i=1$ and
$\sum c_i/i=-1$. The reflected radii stay above or equal to $3/8$.
The first three moments match the scalar jets through order two,
so piecewise third derivatives are the weak third derivatives.
Centering and Poincaré give the scalar $H^3$ estimate for the height
from $H^2$ of its gradient. The correction in a collar of thickness
$\delta$ has $k$th derivative cost $O_F(\delta^{3-k+1/2})$ in $L^2$
for $k\le3$. The gradient correction converges in $H^2$, and both
rows converge in $\dot H^{-1}$ by bounded support. Each corrected
extension agrees with the given smooth row on an outer collar.

For velocity the change $s=it$ contributes
$(c_i/i)(\rho+s/i)^2/(\rho-s)^2$ in the interior test. Thus its
total boundary trace is $(1+\sum c_i/i)\psi=0$. The derivative of
the test costs $C\|\partial_y\psi\|_2$ by the uniform collar maps
and $\|\psi\|_{L^2(B_2)}\lesssim\|\partial_y\psi\|_2$. Cutting off a
smooth linearly vanishing test loses $O_\psi(\sqrt\delta)$ in $H^1$.
This proves the velocity bound in (17.4).

**Boundary test.** Set $\rho=1$, take a nonzero nonnegative smooth
$\kappa_0$ supported compactly in $(0,1)$, and take the compatible
row $(f_\lambda,0)$ with $f_\lambda=\lambda^{-1}
\kappa_0((1-|y|)/\lambda)$, $0<\lambda<1/8$. Radial integration from
the boundary bounds a unit gradient test in the layer by $C\lambda$
in $L^2$. Hence $\mathcal N_1\lesssim\sqrt\lambda$, while the zero
extension pairs to at least a fixed positive constant with a fixed
test equal to one near the sphere. Multiplying by $\lambda^3$ preserves
the ratio and makes $H^2$ small even on the zero plane. This defeats
zero extension as a uniform estimate. The extra moment above cancels
precisely this boundary trace.

For (17.6) the cost on compatible input $P_kV$ to output $P_l$ in
$L^2$ is bounded by $C\min(1,2^{2(k-l)})$ using (17.4).
Multiplication by $2^{5(l-k)/3}$ gives the displayed kernel, summable
even with the weight ratio $\sqrt{1+|l-k|}\,2^{|l-k|/32}$. The ball
uses the same bound. Also $R_j\lesssim\|\cdot\|_{H^2}$ uniformly.

1. In (17.7), $c_L=c_{\rm ph}/(2+4C_E)$ gives
   $R_j(V^0+\mathsf E_\rho(V^1-V^0))\le(1+2C_E)c_L=c_{\rm ph}/2$.
   Smooth replacements are admissible. Smooth cone agreement fixes
   the left side before taking the limit on the right. Only the
   replacement increment needs a finite global negative norm. With
   $C_-$ the first constant in (17.4), one can take
   $C_L=\max(1,\sqrt{2}\,C_{\rm ph} C_-)$ since (17.3) costs at
   most $\sqrt{2}$ on the two rows together.
2. At lines 300–335, on the closed segment $D\le2^{-\theta j}$,
   the reflected difference has $H^{5/3}$ and
   $2^{-j/32}H^{5/3+1/32}$ sizes $O(\delta_0)$ by smoothing and
   (17.6). For $l\le\sigma_1j$ the middle weight costs at most
   $C\sqrt{1+j}\,2^{(8\sigma_1/3-\theta)j}=o(1)$ by (17.4).
   Above this range its exponential decay dominates the square root.
   For the reference, $\sup_l\sqrt{1+l}\,2^{-(r-5/3)l}<\infty$.
   Thus $c_L/(4C_{\rm ph})$ before correction and $c_L/(2C_{\rm ph})$
   after correction are attainable. The competitor only needs this
   smallness for the chosen launch.

Indeed (17.9)–(17.10) give the needed $\delta_0$ first. The low
frequency estimate uses $\int_0^1 t^{4-2r_i}dt<\infty$ after
subtracting the central value. High frequencies embed into continuous
functions. The centered height has bounded $H^2$ on the cutoff
support by its gradient and integration from the center. Dilation
then gains at least $R^{1/6}$. Lemma 3 gives uniform continuity and
uniform slice bounds on a finite cylinder cover, including the faces.
Choose $\delta_0$ small at fixed $r$, then $R$ small for both paths,
then $j$ large. The uniqueness radius can depend on both solutions.

## Contact and the exit bound

On $B_{3/2}$ the compact smoothing only sees $B_2$.
At $a=0$ it preserves equality on $B_{1-\eta}$.
Take $\delta_0\le1$ within the smoothing hypothesis and let
$C_f=C_{\rm sm}(A_1+1)$ with $C_{\rm sm}$ the negative norm
constant of short lines 37–45. Then (17.12) gives
$\mathcal N_{\rho'}(f_j^i)\le\|f_j^i\|_{\dot H^{-1}}
\le C_f2^{-11j/6}$ for every relevant $\rho'$, since only the
velocity row survives.

At lines 337–369, fix one launch at $a$. At $\epsilon(a+h)$ its
propagated perturbation has $R_j\le c_L/2$ and the fresh launch
has $R_j\le c_L/(2C_{\rm ph})$. Both exist to $\epsilon a_+$,
with remaining duration $\rho(a+h)-\rho(a_+)\le h_j$. Smooth
agreement identifies the restart and makes the target independent
of exterior choices. On the fixed launch's agreement collar and ball,
the spatially smoothed path and the exact smooth solution satisfy

$$
A(a+h)-U^a(\epsilon(a+h))
=\epsilon h f_j(a)+o_{a,j}(|h|)\quad\text{in }L^2 .
$$

Here the derivative of $U^a$ uses the exact equation with the same
initial spatial jet. For $h<0$ the radius increases by $-h$ and is
still inside that fixed collar for small $|h|$. The remainder is a
compatible row because the derivative term has zero spatial part.
Apply (17.3) to the remainder and the velocity estimate to the main
term. Thus $C=C_L C_f$ suffices in (17.14). No constant in this
leading bound depends on a collar width, higher norm, $j$ or sign.

The signed increment gives continuity in the fixed target norm.
Subtracting $(C2^{-11j/6}+\delta)(a-a_-)$ from the distance to
$Y(a_-)$ gives strictly negative upper right derivative before the
end. A positive final value forces a minimum before the end, a
contradiction even if the minimum is at $a_-$. This costs $C$ per
path times the duration. The comparison between the two initial
launches costs $C_L$ once. Hence one can use
$C_4=\max(2,C_L,2C_L C_f)$ in (17.15).

Choose $0<a_*\le1/4$ with $\nu=11/6-\theta-a_*\log_2 C_4>0$.
Through first contact $m=\lceil(1+j)a\rceil$ steps suffice. Each
length in the recurrence is multiplied by at most $C_4^m$, so

$$
2^{\theta j}D(a)\le a_* C_4^{1+a_*}2^{-\nu j}.
$$

This contradicts first contact for large $j$, with no uniformity
needed in the little-oh remainder of (17.14). Fix $a$, restrict
to $1/2<\rho<1-a$ and take the strong local $L^2$ smoothing limit.
The norm separates slopes. Continuity recovers the closed ball.
With $R<R_0-d$, the centers of radius $R_0-t-R$ and balls of
radius $R-h$ cover the slice of radius $R_0-t-h$. A finite number
of steps works in either direction. The $C^1$ representatives give
one constant height difference.

At assembly lines 157–176, every target on the common slab admits
a base ball of radius strictly larger than the elapsed time.
The initial height fixes the constant. This also applies to states
at a translated face in flow lines 187–209. The argument needs
neither global bounds on the competitor nor strong time continuity
at its highest order.

**Exposition.** At cones lines 347–351 one could display the two
restart sizes above, and at lines 382–385 give the choice of $C_4$.
These are optional clarifications. No repair is required within
the granted inputs.
