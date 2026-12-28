# D20 · Audit of distributional uniqueness

23 December 2026 · [Question](D20.md) · [PDF](../review/D20.pdf) · [Reader](../review/D20.html) · [TeX](../review/D20.tex)

## Result and hypotheses

[D20a–c](D20-uniqueness.md) recover [D03c §§4–5](D03-flow.md)
from D14, D18 and D19 with their earlier dependencies. Work in one
[normalized harmonic chart](../notes/notation.md) on $I=[-1,1]$
with fixed $|p|\le A_1$, $Q_p\ge q_1>0$. Set
$\mathcal H^s=H^s_x\times H^{s-1}_x$. For data
$D\in\mathcal H^s$, $s\ge7/3$, assume only
$$
              E_0=\|(D_1,\partial_xD_0)\|_{H^{4/3}}<c .
$$
The [D19 construction](D19-construction.md) is unique on each
closed $J\subset I$ containing zero among timelike distributional
graphs with ordinary pair $G[\,\cdot\,]\in C(J,\mathcal H^{7/3})$
and data $D$. This closes local well-posedness in this fixed
chart, conditional on the preceding estimates. The threshold
depends on the compact plane family and the cutoffs. Neither
the initial $L^2$ height nor higher norms enter it. The argument
uses no D03 or D04 conclusion. Physical localization to general
data and human verification remain open.

## Short proof

Read [pages 1–4](../review/D20.pdf#page=1) and
[page 26](../review/D20.pdf#page=26). With $\Pi$ the
constructed D19 flow, [D20g (1)](D20-direct.md) obtains
$\Pi_\tau\Pi_h X=\Pi_{h+\tau} X$ at admissible starts
by passing smooth uniqueness through two strong limits.
For the competitor, the slope difference from a restart
at $t$ is $O(|h|)$ in $H^{1/3}$ and $o(1)$ in $H^{4/3}$
uniformly in $t$ by compactness of this one trace path.
Interpolation and [D20a (7)](D20-uniqueness.md) give
$$
 \|G[t+h]-\Pi_hG[t]\|_{\mathcal H^{1/2}}=o(|h|^{11/6}).
$$
Transport each difference to $t_*$ by D19f (1) and sum.
Even a uniform half-order Hölder estimate of exponent
$6/11$ would send these errors to $o(|h|)$ per step,
assuming the same construction and top-order continuity.
No uniform continuity in the top norm on a ball enters.

## Proof by smooth restarts

1. [D20a (2)–(6)](D20-uniqueness.md) inverts the momentum
and spatial gradient, with the shift in the physical velocity.
Use the constant-subtracted current in spatial Sobolev spaces.
The inverse time chain rule at order $1/3$ gives the solved
system up to both time faces. The multiplier used here also
acts at the negative orders in the comparison.
2. [D20b (2)](D20-defect.md) gives the sufficient bound
$E2^{-5j/6}$ in $H^{-1/2}$ for the acceleration defect
$R_j=S_j B(q)-B(S_j q)$, where $E$ bounds the slope in
$H^{4/3}$ on the segment. The projection alone does not
give an exact solution.
3. [D20c (1)–(2)](D20-comparison.md) compares smooth
restarts from $S_j G[t]$ at a single terminal time.
For either sign the sum of the one-step errors is bounded
by the integral of the defect plus $CE|t_*|\delta^{5/6}$
for mesh $\delta$. D18a costs one stability constant.
Send $\delta$ to zero before $j$ tends to infinity. D19d
identifies the limit. Equality improves the temporary
slope bound from $d_0$ to less than $d_0/2$, so the
continuous competitor cannot reach the threshold.

## The comparison with a source

[D20d (1)–(3)](D20-residual.md) permits just bounded
$\mathcal H^{7/3}$ pairs with small essential supremum of
the slope **on the whole segment**. For the normalized
divergence density $\mathfrak f=\partial_\alpha\mathcal J^\alpha(dG)$
and any exact D19 solution $F$ from $D$, one obtains
$$
 \|G-F\|_{\mathcal W^b(J)}
   \lesssim_b\|G[0]-D\|_{\mathcal H^b}
                 +\|\mathfrak f\|_{L^1_J H^{b-1}},
                    \qquad 1/6<b<5/6 .
$$
The adjusted acceleration uses the negative multiplier
$(\varrho_q a_q^2 H_q^{00})^{-1}$. For bounded pairs
the momentum primitive gives a canonical weakly continuous
top trace and strong continuity below it. In the sum of
propagated differences restrict the two entries of each
trace to the appropriate subinterval. Differentiating
a time indicator would introduce a spurious measure.
The interval supremum is inside the spatial square sum.
The comparison gives no existence assertion for a forced
equation.

**Test of the first-contact argument.** A referee supplied
the following example for the weaker traces. At $p=0$ choose
$0\ne g\in C_c^\infty(\mathbb R^2)$, $\chi\in C_c^\infty((-1,1))$
equal to one near zero, and $\lambda_n=2^{2n+4}$. For small
$a>0$ put
$$
 G(t,x)=a\sum_{n\ge1}\lambda_n^{-7/3}
        \chi(\lambda_n(t-2^{-n}))g(x)\cos(\lambda_n x^1).
$$
The time supports are disjoint. On each pulse the slope
has $H^{4/3}$ norm $O(a)$ and $L^\infty$ norm
$O(a\lambda_n^{-4/3})$, so the graph stays timelike.
By frequency translation the top traces tend weakly to
zero at time zero. Their lower norms tend strongly to zero.
At each center the slope norm is comparable to $a$.
The second derivatives cost $O(a\lambda_n^{-1/3})$ in
spatial $L^2$, hence the divergence residual costs at most
$Ca\sum_n\lambda_n^{-4/3}$ in $L^1_tL^2_x$. There is no
jump at zero since the slope tends strongly to zero in
$L^2$. Thus even for an integrable residual, weak top
continuity alone does not put the slope below an arbitrarily
small threshold near the initial time. This example has a
source. Unforced nonuniqueness does not follow.

## What is sharp

[D20b (3)](D20-defect.md) sums the weighted errors at a
fixed time. [D20e (1)–(2)](D20-orders.md) separates the
two components of $\ell=C^{-T}p$. For example, in the
half-order comparison
$$
 \sup_{\|q[D]\|_{H^{4/3}}\le\epsilon}\|R_j(q[D])\|_{H^{-1/2}}
             \simeq (|p|+\epsilon)\epsilon^2\,2^{-7j/6}.
$$
The [lower tests](D20-sharpness.md) are smooth data of
actual solutions, allowed to depend on $j$. At $b=0$
the factor $\sqrt{1+j}$ can occur in $H^{-1}$ for the
temporal quadratic and higher terms. The spatial tilt
quadratic is an output derivative. At $p=0$ imposing
$S_jq[D]=0$ changes the sharp half-order rate to
$\epsilon^3 2^{-3j/2}$.

These tests concern the acceleration on a slice. After
identification, [D20f (8)](D20-sharpness.md) bounds the
terminal trace error by $CE_0 2^{-11j/6}$ using D19f and
the high frequency tails. Using that argument to obtain
identification would assume the result. Sharpness of the
propagated error and of the regularity for local
well-posedness remains open.

## Review record

Three independent AI derivations examined the chain rule
and restarts, the commutator estimate and the lower tests.
Four fresh AI reviews checked the main proof, the version
with a residual, the uniform upper bounds and the examples.
The last review also checked the subsequent terminal trace
estimate. Two further passes gave an independent derivation
and review of the short proof, including the conditional
Hölder observation. The revisions clarify the subtraction of the
constant current, admission of both restarted data to the
D19 domain and the distinction between small first
derivatives and bounded second derivatives of the
coefficients. At $p=0$, $z=0$, $P=(1-v^2)I_2$ has
$\partial_v^2P=-2I_2$.

The [checks](../tools/check.py) include 117 signed
inversions, 116 transported steps in a model flow and
108 coefficient entries. The offline PDF has 28 pages
and the reader has 695 formulas. The page starts, outline,
formula widths, TeX braces and environments were checked.
Native LaTeX compilation remains untested. These checks
and the AI reviews leave mathematical verification by
the authors open.

[D21](D21.md) next tests exact speed one on physical
cones. The first new comparison uses rough initial
traces in each restart.
