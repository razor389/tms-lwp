# D23 · Audit of physical stability

23 December 2026 · [Question](D23.md) · [PDF](../review/D23.pdf) · [Offline reader](../review/D23.html) · [TeX](../review/D23.tex)

## Main conclusion

[D23a (1)](D23-stability.md) recovers [D04c (3)](D04-data.md)
under D19, D21 and D22a–b with their dependencies. No
D04 conclusion or three-dimensional estimate enters.
For ordinary pairs, physical coordinates and $dt,dx$,
use the common $A,q_*,M$ of D22a at any $s\ge7/3$.
One can fix $R=c(A,q_*)(1+M)^{-3}$ with a single
reduction of $c$. Neither closeness of the data nor
a timelike segment between their slopes is required.

The original estimate has the input and trace norm
$W_R^{1/2}$ and spacetime weights $R^{9/20}$ and
$R^{25/56}$. It holds also with just the smallness
of both local quantities $\mathcal A_R$ of D22a §2
and the two pointwise bounds. On a subinterval $J$
of length $0<hR\le R$ there are gains $h^{1/20}$
and $h^{3/56}$.

Under the global bound $R^{1/3}M\le c^{1/3}$, $R\le1$,
[D23g (10)](../review/D23.pdf#page=33) additionally gives
$$
\begin{aligned}
 &\sup_{I_R}\|\Delta\phi[t]\|_{\mathcal H^{1/2}}
     +|J|^{-1/20}\|\Delta\phi\|_{L^{20/3}_J L^5_x}\\
 &\qquad+|J|^{-3/56}\|\Delta\phi\|_{L^8_J L^{14/3}_x}
                \lesssim_{A,q_*}\|\Delta D\|_{\mathcal H^{1/2}} .
\end{aligned}
$$
This estimate in ordinary norms uses [D22e (1)](D22-bounds.md)
for the low frequencies of the velocity. The mixed terms
alone have the proof in D23g §7 under local smallness.
The trace term extends to $\mathcal H^b$, $1/6<b<5/6$,
with $b$ on both sides and a constant allowed to depend
on $b$. High Sobolev norms and $M$ are absent from the
constants. Top-order continuity remains the separate
assertion of D22b.

## Local comparison and sharp tests

- [Pages 2–4](../review/D23.pdf#page=2) test the velocity
against $\psi\in H^{1-b}$ and the height against
$\psi,-\partial_j\psi$ in $H^{-b}$. D22a (5) controls
the square sum of the localized pairs. Comparing the
slope averages with the samples costs $2\epsilon$.
Dropping that term fails even at $Q\ge1$. The concentration
test in [D23c §4](D23-mixed.md) gives the optimal pointwise
exponent $2/11$ for this sampling estimate at half order.
- If the planes are close, use one plane and the respective
means. The height cutoff is differentiated in the initial
slope and in the shifted velocity of [D21b (2)](D21-chart.md).
[D21a (2)](D21-flux.md) identifies these solutions with the
given pair on the smaller cylinder. If the planes are distant,
the slope test pays for the two perturbations separately.
Synthesis uses the time supremum inside the cell square
sum and bounded overlap before Minkowski for the mixed norms.
- [D23b (1)–(6)](D23-blocks.md) treats the full fourth
norm including ordinary velocity, low output and tails in
both frequency directions. It uses D19d (5), with a fixed
band of indices in the linear chart conversion. The interval
supremum comes first. [D23c §§1–3](../review/D23.pdf#page=9)
gives the mixed norm range and tests both physical powers
and both short gains with actual solutions on constant
interiors. The fixed logarithmic bound requires a corresponding
amplitude reduction in the short test.

## Endpoint summation

The failed line in a direct use of [D19f (3)](D19-dependence.md)
is the unrestricted exchange of the cell square sum and
the endpoint frequency norm. On an identity matrix the two
sizes are $\sqrt n$ and $n^{1/p}$. Reweighting the interior
convolution gives an unbounded triangular operator as well.

[D23d](D23-forms.md) instead bounds all normalized segment
graphs by one sequence from the global rescaled slopes,
subtracting affine terms before estimating the low input.
[D19d (1)](D19-summation.md) propagates this sequence and
[D19e §§3–4](D19-geometry.md) gives both projected factors
of the Jacobi potential. The source matrix from [D18e (1)](D18-frequency.md)
then works for every cell, truncation, path parameter and
observation interval. [D23e §§2–4](D23-endpoints.md) uses
the normal canonical trace, retarded source bound and
ordinary momentum estimates before taking the cell sum
at fixed frequency.

This proves the endpoint estimates with sequence exponents
$1$ at $b=5/6$ and $\infty$ at $b=1/6$. The two Sobolev
endpoints follow with the additional high slope weight
$(1+j)^{1/4}$ in D23e (2), allowing the constant to depend
on its norm. The single large coefficient in D23e §5
tests the positive matrix. The need for the extra weight
on exact solutions remains open.

## Restriction and the low velocity

[D23f](D23-cones.md) produces one extension on a shrinking
ball from any sufficiently regular extension of the input
difference. The dilation and convolution argument reaches
the infimum up to a fixed factor. Subdivision on close
cells keeps the affine constants in the telescoping sum.
Distant planes on small balls require the time cutoff
and both tails of D23f (4), with lowest velocity exponent
$b>0$. The constants in the scaled estimates are independent
of the radius. This proof concerns the scaled restriction
norms.

[D23g §§2–6](D23-momentum.md) first centers the initial
heights. It estimates the slope difference in the unit
inhomogeneous norm without the height means. For the lower
outputs the canonical momentum is used at both time faces.
The coefficient difference in D23g (8) has gradient in
$L^2$ by the single-graph homogeneous bounds. Only the low
coefficient multiplies the differentiated time integral.
This gives uniform Gronwall bounds down to zero frequency,
including a homogeneous slope comparison if its input
is finite. A direct single-slice momentum comparison loses
at least $c\epsilon^2 L^{(1-b)/4}$ in the example on
[page 34](../review/D23.pdf#page=34), where $0<q_*<1$.
This failure concerns a change of variables alone.

## Review record

Independent AI derivations treated the cell estimate,
the spacetime and endpoint sums, the shrinking cone and
the unscaled comparison. Fresh reviews examined D23a–c,f,
D23d–e and D23g respectively, with a further check of
D23g §§7–8. Revisions clarified the endpoint test amplitude,
the triangular matrix witness, the coefficient class
and the margin for the pure velocity example. No blocking
implication was reported under the stated dependencies.
Human verification of the full proof remains open.

The [checks](../tools/check.py) include the two scalings,
the sampling exponent, 3168 source exponents, 2520 cone
weights and the constant Fourier mode in the momentum test.
The 36-page PDF comes from the offline reader. The display
widths, page starts, outline, TeX braces and environments
were checked. Native LaTeX compilation remains untested.
These checks do not validate the analytic arguments.

[D24](D24.md) next concerns the full dependency chain
for the Cauchy problem and a compact proof guide.
