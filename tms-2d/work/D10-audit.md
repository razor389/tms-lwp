# D10 · Audit of the one-form estimate

22 December 2026 · [Question](D10.md) · [Review PDF](../review/D10.pdf) · [TeX](../review/D10.tex) · [Offline reader](../review/D10.html)

## Conclusion and scope

The calculation reproduces [D01b (1), §§5–7](D01-forms.md)
at $\gamma=1/3$ for every closed **subinterval** $K\subset I$.
Here $I$ lies on a given smooth exact normalized graph with the
small $H^{4/3}$ slope and the two budgets of [D06a (1)](D06-graph.md).
The divergence and exterior derivative are measured in $L^1_KL^2_x$
over the entire interval. The form is locally $C^1$ up to its faces,
of finite $\mathcal E_K$, with no input localization. For every
fixed nonzero smooth annular output and finite positive Borel
measure $\mu$ supported on $K$ we obtain the sharp operator norm
$$
 \sup_{\mathcal E_K(G)>0}
 \frac{\|Q_\lambda G\|_{L^4(d\mu)L^\infty_x}}{\mathcal E_K(G)}
 \simeq_Q
 \lambda\left(\sup_s\mu([s,s+\lambda^{-1}])\right)^{1/4}.
$$
The lower bound holds already for gradients of smooth homogeneous
scalar waves on **each** such graph. For $d\mu=\mathbf1_D\,dt$
this improves $W_\lambda(|D|)$ when $D$ is sufficiently dispersed.
For an interval $D$ it has exactly the original order.

The phrase “closed $K$” on the review card could also mean an
arbitrary closed set. With that interpretation the first false
line is [D10 (1)](D10.md). Sources in the gaps can restart the
solution independently on $N$ components at a cost of zero in
$\mathcal E_K$. The fourth root loss $N^{1/4}$ is attained on
the flat graph. [D10e (1)](D10-sets.md) gives the replacement
for arbitrary compact sets, including a remainder with no
intervals. D01b §1 already requires a subinterval. The original
use of arbitrary measurable observation sets is unaffected.

## Reproduction of the proof

1. [D10a §§1–2](D10-oneforms.md) fixes the best constant on
one graph and frequency, over all closed subintervals. It starts
finite by the spatial kernel bound. Both the Lebesgue and sampled
norms admit a sum of fourth powers over a finite cover.
2. [D10b (9)](D10-profiles.md) gives D01b (15) from [D09b (1)](D09-recovery.md)
and [D08c (9)](D08-current.md). The density and the matrix phases
are coefficients outside the fixed-profile operators. Eleven
parameter derivatives sum the nine-dimensional series with one
mode weight. The spatial commutator uses the full $L^2$ input.
The time costs follow by integrating a window indicator against
the absolute source.
3. [D10c (3)–(6)](D10-comparison.md) gives D01b (16) and checks
the interior selection. A second argument puts the spatial curl
of the original form inside the identity-profile flat convolution.
At every trace the factor $|k_\sigma(r\xi)|/|\xi|\lesssim r$
cancels the cost of the change of time variable. This removes
the lower band edge from the source coefficient, even at a face.
4. [D05b (5)–(6)](D05-trace.md), [D06c §5](D06-correction.md)
and [D07c (1)](D07-spacetime.md) use a common phase anchor on
$I$. The two signs reconstruct the trace $(\lambda w_0,iw_1)$
and its full spatial gradient row. The error current on $J'$
requires no projection. The sum of fourth powers of the source
masses on both halves is at most $2\kappa^3$. Fix $\kappa$,
then the sharp band and smooth cutoff, then the graph thresholds.
[D10c (9)](../review/D10.pdf#page=10) gives a multiplier below
$1/2$ on the same finite supremum.
5. For the sampling estimate [D10a §3](../review/D10.pdf#page=3)
uses the paired scalar kernel D07c (2) and the time inequality
D07c (3). Independently [D10f](D10-sampling.md) uses just the
Lebesgue one-form conclusion, the projected time equation and
the slice estimates. The two paths are logically separate.
6. [D10d](D10-sharpness.md) proves the lower bound by comparing
the exact wave with $(t-s)V_\lambda$ on a short interval and
also checks both signs of the flat packet on longer intervals.
Its regularization argument is qualitative linear existence on
a prescribed smooth background. No rough graph construction is
used.

## Independent checks

Three independent AI derivations examined the profile
expansion, both trace arguments and the source partition.
They also identified the disconnected-set obstruction and
the direct evolution proof of sampling. Three fresh AI
referees then checked the drafts. No blocking inference was
reported within their specified inputs.

- The comparison review tested the commutator on
$b=\nu^{-1/3}e^{-i\nu x_1}$ and $U=e^{i\nu x_1}\lambda H(\lambda x)$
for bandlimited $H$ and $\nu\gg\lambda$. The projected input
vanishes while the product costs $O(\lambda\nu^{-1/3})$.
It checked trace signs and the threshold order. The text now
specifies uniform convergence through the faces and the spatial
$L^2$ hypothesis in the curl identity.
- The sampling review checked point evaluations at common
endpoints and a flat source pulse of width $\eta\ll r$,
$G=\chi((t-t_0)/\eta)\lambda g(\lambda x)\,dt$, with smooth
compact $\chi$, $\chi(0)=1$ and a Schwartz $g$ seen by the
output. Its energy is $O(1+\lambda\eta)$ and the observation
at $a\delta_{t_0}$ has size comparable to $\lambda a^{1/4}$.
The accumulated coefficient error in D10f (3) has fourth power
at most $C\delta\varepsilon^4\lambda^{10/3}\mathcal E_K^4$.
- The sharpness review checked the symmetrizer, the
$O_q(R^{-1})$ regularization residual at fixed data, the unit
gradient normalization and the compact-set cuts. The final
text specifies the nonzero output and chooses disjoint
neighborhoods including all zero-mass pieces.

The [consistency checks](../tools/check.py) include 135 signed
trace calculations and 42 observation grids, along with the
mass and exponent arithmetic. These are finite checks.
The 19-page PDF was printed from the offline reader. Native
LaTeX compilation remains untested.

The weight is optimal locally. It gives no necessity of the
number of short intervals in nonlinear propagation or a
regularity threshold for local well-posedness. The proposed
general-data argument in D01–D04 remains conditional and
requires human review. [D11](D11.md) starts the independent
reproduction of D02 (3)–(7) from a single initial slice and
temporary solution bounds.
