# D08 · Review of the frame and the differentiated chord average

22 December 2026 · [Question](D08.md) · [Review copy](../review/D08.pdf) · [Next calculation](D09.md)

## Scope

We recovered [D01b (2)–(9)](D01-forms.md) at $\gamma=1/3$
on a given smooth exact graph under [D06a (1)](D06-graph.md).
The [frame](D08-frame.md) uses the solved graph equation for
time derivatives of spatial blocks. Only its second derivative
estimate calls on D06a (2) with $B+\varepsilon$.
The [chord calculation](D08-chord.md) uses the first derivatives
with $B$ alone. The [current and commutator](D08-current.md)
require neither an optical estimate nor the one-form bound
they are intended to prove. Constants are uniform in the
compact plane family, frequency, trace time, higher norms and
intervals with the stated budgets. Fix the profile box and
unit bump before choosing the smallness thresholds.

The frame bound controls the whole matrix
$\|\mathbf D e(t)\|_\infty\lesssim B(t)^2$.
The stress current uses only a symmetric contraction. The curl
in the commuted system requires the full connection.
Orthonormalizing at the end of each partial product preserves
the derivative estimate because only the tangent derivative
enters the differentiated Gram matrix.

## Where the two powers come from

Set $r=\lambda^{-1}$ and $D=\mathcal A_r B(t)$ as in D08b.
Each differentiated chord endpoint has leading part
$\mp\mathbf u_b$ in the frozen frame. The moving projection
pairs a large normal derivative with the height remainder
$\epsilon_F$. At the endpoints, the linear part of each upper
frame increment is a multiple of the new normal. Projection
at the center gains a second slope difference. Estimating
the increment before projection would leave
$r^{-1}\sum_{k>j}\|q_k\|_\infty\lesssim r^{-1/2}B$ in the
relative kernel derivative. That bound does not provide (7).

The original path in D01b §3 works for its stated estimate.
On the time leg Cauchy–Schwarz bounds the partial slope
variation by $C\sqrt r\,(\mathcal A_r(B^2)(t))^{1/2}$.
On the final spatial leg the cost is $C\sqrt r\,B(t')$.
Integrate the projected partial derivative and use the
quadratic endpoint sum of D08b §4. The resulting simultaneous
derivative of $r\theta$ costs
$Cr(B(t)^2+B(t')^2+\mathcal A_r(B^2)(t))$.
A direct change of variables in the time coordinate of the
straight segment would cost $r/|t'-t|$ for general endpoints.
The one-sided support removes that loss for a fixed kernel.

In D08b we instead take the spatial leg at a time $\sigma$
with $B(\sigma)\lesssim D$. The selected path, the uniform
bound on $B_{\le j}$ and the mixed tail estimate
$\mathcal R_j(l)^2\lesssim rD B(l)$ work throughout the box,
including equal times. For a fixed smooth profile this gives
$$
 |(e_b^P+e_b^R)k_{K_1}|
 \lesssim \|K_1\|_{C^1}\mathcal B_r(h)
 \min(\varepsilon^2r^{-1/3},D(D+B(t)+B(t'))).
$$
This implies [the requested inequality](D08.md).
The exact density formula D08b (8) also improves the original
first-order estimate to a quadratic bound. The sign of the
correction depends on $H_v(q(R)-v,q(R)-v)$, and a null
increment gives zero correction.

The mass derivative in D08c (5) uses a fixed profile and
$\int\partial_b K_1=0$. After integration by parts the full
commutator still contains $B(t')^2$ from the divergence.
It kills constants. The connection at the center contributes
$B(t)^2$ in the derivative list. At a fixed displacement the
sum of both weights and the time average integrates to at
most $(2+2C_0)\mathcal I(J)$. This proves the required
$L^1_{J'} L^2_x$ estimate without moving a spatial norm
through a variable translation.

## Tests and independent review

Three independent AI derivations treated the frame, the
endpoint geometry and the one-form estimates. Three fresh AI
referees checked the written arguments. None identified a
blocking inference under the stated hypotheses.

1. The frame and current referee recovered the projection
recursion by differentiating $U_v$ in coordinates. The review
included both time derivatives, the unit ball, a nonzero
skew connection and the shifted slice mass. A flat test
$G_{\rm t}=0$, $G_{\rm sp}=a(t)W(x)$ with $W$ compactly
supported and divergence free gives the curl contribution
$aa'|W|^2$, the correct sign of the energy derivative.
2. The chord referee checked the separate endpoint bounds,
both time halves, the signed determinant, the quotient rule
and the order of integration. The second proof of the tail
estimate in D08b §2 uses the referee's summable kernel
$2^{(k-m)/2}$ for $k\le m$. D08b §§6–7 record the concentration
test and an exact plane-wave identity. Only the localized
graphs in [D08d](D08-tests.md) are used for sharpness.
3. The sharpness referee checked the rescaling, the local
construction at high regularity in [D02 §9](D02-01.md)
through the limit of (16), the two initial derivatives,
the mass quotient and the loop argument. The initial
annulus gives $B(rs)\simeq\alpha r^{-1/2}$ for small $s$.
An independent check by Gauss yields
$r^2\mathbf R_{1212}=\alpha^2s^2(\det D^2 f+O_f(s+\alpha^2))$.
Raising the first index and subtracting the quadratic
connection term costs $O_f(\alpha^4)$ in the scaled variables.
This gives the same leading disk integral as D08d §4.

For a plane family containing $p=0$, D08d attains the uniform
powers of $r$ in the density, separate endpoint, simultaneous
kernel and differentiated mass estimates. On these same
solutions the integrated full frame derivative is bounded
below by a constant times $\mathcal I(I)$ for **every** frame
with the given uniform bounds on the matrix and its inverse.
This last implication follows by integrating D08d (6) on
the indicated time band. The example does not distinguish
the necessity of each individual time weight. Neither a
sharp one-form operator norm nor a threshold for the nonlinear
Cauchy problem follows from these tests.

[Local checks](../tools/check.py) cover the projection
derivative, Gram decrement, signed determinant and current
on 75 rational jets, the plane-wave signs and the scale powers.
These finite checks do not certify an analytic inequality.
The PDF is printed from the offline reader. A native LaTeX
build remains untested.

The first estimate still to reproduce is [D01b (10)](D01-forms.md)
in [D09](D09.md). The parameter-dependent recovery formula,
the finite supremum, propagation and the general-data
construction remain under review. Human verification is pending.
