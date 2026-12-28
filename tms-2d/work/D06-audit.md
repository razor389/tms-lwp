# D06 · Review of the differentiated coarse eikonal

22 December 2026 · [Question](D06.md) · [Review copy](../review/D06.pdf) · [Next question](D07.md)

## Scope of the calculation

The independent calculation recovers [D01a §§2–4](D01-waves.md) at
$\gamma=1/3$. The hypotheses are a **given smooth exact solution**
on a positive length interval, with slope bounded by $\varepsilon$
in $L^\infty_I H^{4/3}_x$ in normalized coordinates, and
$\max(|I|,\mathcal I(I))\le\delta\lambda^{-1/3}$.
Constants are independent of the higher norms, cutoff, sign, trace
time and length. Smallness for the eikonal is fixed at order zero.

- [D06a (2)–(7)](D06-graph.md) give the coarse derivatives, tail and
common interior anchor. The exact equation is used before smoothing.
The entire high product in (3) is controlled by moving a spatial
derivative to the kernel or the coefficient. In the pure time term,
a differentiated high input paired in $L^2$ with a comparable one
estimated by $B$ in $L^\infty$ leaves $\mu^{1/6}$. Splitting both
factors at $M$ gives $\varepsilon^2 M^{4/3}$ instead. The derivative
estimates hold for any dyadic $M$. The optical budgets require
$M\lesssim\lambda^{2/3}$.
- [D06b (1)](D06-flow.md) holds for every fixed finite order in
$M^{-1}\partial_x,P^{-1}\partial_\eta$, $P=1+M|I|$. The covector
commutator and direct differentiation give the same full Gauss term,
with both connection slots and the mean curvature term in the Ricci
trace retained. The global ray derivative improves from distance
$3/4$ to less than $1/2$ from identity. At order $k$, coefficient
derivatives use order $k-1$ of $S,B^*$. Estimate $S$, then
$\partial_xw$, then $B^*-I_2$ at order $k$. The commutator couples
all words of length $k$. Its $M/P$ coefficient has bounded integral
and multiplies no free identity matrix.
- [D06c (3)–(6)](D06-correction.md) give D01a (6)–(8). Direct
label differentiation of $d\mathcal C$ costs $PK+A$. A bound of
$PE_1$ alone would leave the uncontrolled pointwise term $|I|A(t)$
after division by $M$. The independent alternative differentiates
the transported label equation in space and time. The first
frequency derivatives, with only spatial derivatives added, extend
by homogeneity to every nonzero frequency.
- In the [D05 derivative table](D05-audit.md), the weighted proof
requires order ten on both mixed symbols and order ten on the
additional $M^{-1}\partial_x\partial_\xi C_{\rm ph}$. For D05b (7)
the bound on $\partial^2\mathcal C$ through order ten uses up to
order eleven on $S$. These orders and the original seventeen spatial
derivatives are available. The cutoff $\chi$ in D06c is real.
Together with D05 this recovers the first three claims of D01a (1)
on one interval, including the integrated wave error and all spatial
outputs at every trace time.

## Additional pointwise result

[D06d (1)](D06-tests.md) sharpens the third derivative bound separately,
$$
 \|\partial_t^3 a(t)\|_\infty
 \lesssim\min(M^{3/2}B(t)+\varepsilon^6,\varepsilon M^{5/3}).
$$
Both a variable frequency split and an independent split by the smaller
input yield the first branch. On a plane with nonzero temporal slope the
additive power is optimal for the stated form of the bound. Even with
$M=1$, opposite frequencies in smooth localized velocity data give
order $\alpha^6\Lambda_0^{-2/3}$ against a $B$ term of order at most
$\alpha^6\Lambda_0^{-5/6}$. Choose $\Lambda_0$ after the proposed
constant, then let $\alpha\downarrow0$ with $\varepsilon=C_f\alpha$.
The only construction used in this test is the local smooth argument
in [D02 §9](D02-01.md), (16)–(17) through convergence, on intervals
that may shrink with the data. This test is separate from the
parallel wave identities. No sharpness claim about local
well-posedness or an integrated estimate follows. The optical proof
retains $B+\varepsilon$ throughout.

## Independent review and limits

Three derivation agents supplied checks of the graph inputs, geometry
and mixed derivative induction. The geometric calculation included
a coordinate derivation after seeing the beginning of the original
§3. Three fresh AI referees reviewed the written arguments independently.

1. The graph referee checked (2)–(7), derived the second frequency
split for D06d and verified the tilt, time jet, actual local smooth
solution and order of the quantifiers in the lower bound.
2. The flow referee checked the future sign, lapse, coarea, all
initial Hessian slots and the inverse over the full plane. The
mixed commutator preserves the small factor in $B^*-I_2$ on
arbitrarily short intervals in both directions.
3. The correction referee checked the first unscaled label derivative,
two time derivatives, ambient projection, both sign spaces, the
derivative counts in D05 and its integrated error. The two geometric
reviews both identified an ambiguity in the parallel test. In
physical coordinates the coarse covector is $C^T\kappa$ and the
corrected one is $(1+h'c+hc')C^T\kappa$. Both are now displayed.
The opposite wave test distinguishes the correction sign.

No blocking inference was reported in the assigned claims.
[The script](../tools/check.py) checks the powers and 24 rational jets.
Twice differentiating the null equation gives
$V^\rho\partial_{\rho ij}\mathcal U=
(\partial_{ij}\mathbf g_a)(V,V)/2-
\mathbf g_a(\partial_i V,\partial_j V)$ for spacetime indices.
The test uses this identity to check the Riccati equation, including
216 nonzero curvature slots, without imposing minimality on the
coarse jet. It also tests the ambient tangent vector and its squared
norm. These finite tests cannot verify the analytic inequalities.

The PDF was printed from the offline reader. Native LaTeX compilation
is untested. The first remaining step for independent reproduction is
[D01a (10)](D01-waves.md), detailed in [D07](D07.md). The spacetime
bound, one-form reconstruction, propagation and flow still require
their own review. This result concerns one smooth slab and gives no
validation of the full local theory from initial data.
