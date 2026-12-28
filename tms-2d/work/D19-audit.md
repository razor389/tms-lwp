# D19 · Audit of the small-data construction

23 December 2026 · [Question](D19.md) · [PDF](../review/D19.pdf) · [Reader](../review/D19.html) · [TeX](../review/D19.tex)

## Conclusion and scope

[D19a (1)–(3)](D19-construction.md) recovers [D03c §3](D03-flow.md)
for every real $s\ge7/3$ under D14 and D18 with their earlier
dependencies. Use one fixed [normalized harmonic chart](../notes/notation.md)
at $|p|\le A_1$, $Q_p\ge q_1>0$. With
$D=(D_0,D_1)\in\mathcal H^s=H^s\times H^{s-1}$, take
$\|(D_1,\partial_xD_0)\|_{H^{4/3}}<c$ for a single
sufficiently small $c$. On $I=[-1,1]$ the smooth solutions
extend continuously to this open set, with
$$
 F\in C_I H^s\cap C_I^1H^{s-1}\cap C_I^2 H^{s-2},\qquad
 \partial_\alpha(\varrho U_q^\alpha)=0,\qquad
 Q(p+C^Tq)\ge Q_p/2,\qquad q=dF .
$$
Every strongly convergent smooth approximation gives this
limit. The solution is selected by the approximation.
No uniqueness among arbitrary distributional graphs is used.
No D03 or D04 conclusion or three-dimensional estimate
is an input.

The convergence also holds in $\mathcal Z^s$ for height,
$\mathcal Z^{s-1}$ for slope and $\mathcal Z^{s-2}$
for $\partial q,\Theta,w,\mathbf\Gamma,k_{ij}$. Here
$\mathcal Z^r$ combines the spatial $H^r$ trace and the
weighted $L^4_KL^\infty_x$ estimate at order $r-5/6$.
At each output take the time supremum and the normalized
fourth norm supremum over all closed $K\subset I$ with
$0<|K|\le1$ before square summation. See D19a §2 for the
precise weight. All bounds for the differentiated quantities
are linear in the corresponding initial slope norm.

## The two frequency estimates

[Page 3](../review/D19.pdf#page=3) checks the proposed
time difference directly below $s_+=23/8$. D14a (2)–(3)
controls $f_{tt}$ and D18f (4) controls the height of
the increment. Balancing the two errors gives a low
velocity gain $s-73/48$. At $s=s_+$ the geometric
high frequency sum from this choice no longer converges.

[Pages 4–7](../review/D19.pdf#page=4) use the actual
difference of the currents. D17a (2) gives the sign
$\partial_t(f_t-E^0)=\partial_i(\partial_i f+E^i)$
in [D19b (2)](D19-momentum.md). Take the time difference
over half a wavelength. To estimate the current error,
absorb the terms near the output by the small coefficient.
For separated frequencies use two $L^2_x$ factors and
output Bernstein. The exponents are $7/6-b$ upwards
and $b+1/3$ downwards, including the return to the ball.
At $b=1/2$ both exceed the envelope exponent $1/3$.
For the sequence endpoints, (7) uses an interval enlargement
independent of the translated block for $h\mu_k>1$.
Shorter observations use the trace directly. This preserves
the order of the suprema.

[Pages 8–11](../review/D19.pdf#page=8) provide the higher
bound. Apply [D10a (2)](D10-oneforms.md) to the full
columns of $\mathbf D^{m-1}\Theta$ in [D14c](D14-covariant.md).
The input energy uses (2), (5), (8)–(10) there. The
[D13c §1](D13-count.md) count gives the same weight as
for a single form at every $m$. Both the frame commutator
and the pure lower-derivative products in
[D19c (5)–(7)](D19-orders.md) cost at most
$C_m E_{1/3}\mu_k^{2/3}\|q[D]\|_{H^m}$ on a slice.
The output symbol is fixed before choosing $m$.
This yields the estimate at one output. Summation at a
real order below that bound requires the next step.

## Construction, geometry and continuity

[Pages 12–15](../review/D19.pdf#page=12) combine the two
estimates. With $m+1>s$, the high gain is $m+1-s$ and
the low gain is $s-1/6$. The ball is treated separately
to remove the undifferentiated height from the slope
bound. [D19d (3)](D19-summation.md) controls truncation
errors and output tails by a common sequence tending
to zero for each datum. The continuity estimate (6)
uses only the tail at the base datum. No uniform rate
on an entire top norm ball enters the proof.

[Pages 16–19](../review/D19.pdf#page=16) control the frame
by differentiating the finite products in [D08a (4)](D08-frame.md)
at spatial orders only. [D19e (4)](D19-geometry.md) takes
the higher coefficient norm for outputs above the input
and the small $H^{4/3}$ bound in the reverse direction.
At $s=7/3$ the fourth norm exponent for the second form
is $-1/2$. The high inputs returning to the ball still
gain $2^{-2j/3}$. The solved system identifies the ordinary
acceleration as a continuous trace up to both faces.

[Pages 20–25](../review/D19.pdf#page=20) transfer the
lower-order Lipschitz estimates and refine the description
of continuity. In particular at a base datum in
$\mathcal H^{s+\rho}$, $\rho>0$, [D19f (6)](D19-dependence.md)
gives a pointwise Hölder exponent $\rho/(\rho+s-5/6)$
for the top norm. Over $p=0$ the translated smooth data
in [D18g §§6–7](D18-limits.md) work for all $s\ge7/3$.
For each prescribed modulus a residual set violates it
at the height observation at $1/2$. The set may depend
on the modulus. Countably many powers suffice to rule
out all positive Hölder exponents on one residual set.
For a loss of less than one derivative D19f §6 gives
bounds on the possible exponent. Optimality is open.

## Review record

Three independent AI derivations examined the momentum,
the high-order estimates and convergence. Four fresh AI
reviews covered the two velocity arguments, the commuted
columns and summation, the rough frame and acceleration,
and the continuity assertions. The last review also
checked the estimate with a derivative loss. The revisions
clarify that $m$ may increase with $c$ fixed, recover the
current directly in harmonic coordinates, and distinguish
$L^\infty_I L^2$ product identification from convergence
in the stronger square sum.

The [checks](../tools/check.py) include 120 oriented
polynomial shifts, 924 current weights and 924 geometric
products. The offline PDF has 27 pages. Page starts,
outline, formula widths, TeX braces and environments
were checked. Native LaTeX compilation remains untested.
These checks and the independent reviews leave human
mathematical verification open.

[D20](D20.md) next addresses uniqueness for arbitrary
distributional solutions in the fixed chart. Passage to
large data in physical coordinates remains a further step.
