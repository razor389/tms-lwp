# L42-03d · Fresh review of attributions and bibliography

26 December 2026 · Publication review · Independent source check

## Verdict

The seven entries identify the cited works correctly. All 13 citation
commands in the assigned introduction resolve. **Change the Szeftel
citation to the 2016 journal edition.** Its added slice estimate is
essential. The present comparison is historical, so this is a source
correction and has no effect on the arguments supplied so far. The
paper's own future operator estimates still require proof. Retain the
cautious description of Ettinger. I found no basis for a priority
claim about the exponent or the first use of the geometric ingredients.

I read the submitted text against the primary editions below. No previous
review or project calculation serves as evidence. SHA-256 of the files
under publication/ at first reading follows.

| File | SHA-256 |
|---|---|
| sections/introduction.tex | 2491B439C684152A8D64E67C8747021D629C7A6D806DFBC49248B3B2E227B19E |
| references.tex | DF412BFB446BA7C5CFA02F1030B6B2C1324064D2FF5DBC033A889D7DC0E64296 |
| sections/theorem.tex | 7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF |
| main.tex | 45A8A82259D9F63C4CEA72776D266257487824DF6DFB0A4B765A0CA39A762F73 |

The subsequent introduction CA4B4BE2E385EC3A9075386D72E809AB37D195A8564377F5091D57BE6FD18380
has the same history and citations in lines 1–69. The line numbers
below refer to the assigned version. This review covers attribution
and scope. It does not certify the announced Cauchy theorem.

## Consequential edition change · lines 65–69 and references 36–39

Jérémie Szeftel's [arXiv:1301.0112v1](https://arxiv.org/abs/1301.0112v1)
has the title and date given. The cited [pp. 5–9](https://arxiv.org/pdf/1301.0112#page=5)
do contain Theorem 2.7 and Proposition 3.1. The latter assumes only
bounded amplitude in (3.2) in addition to the standing phase and metric
assumptions. The first use takes amplitude one to obtain Theorem 2.7
on p. 9. The last paragraph on [p. 12](https://arxiv.org/pdf/1301.0112#page=12)
passes from the dispersive kernel estimate (3.12) to (3.10) by interpolation.
The missing input is a uniform spatial $L^2$ operator estimate.
The [typeset formulas in the preprint](https://arxiv.org/html/1301.0112#S3)
agree on the hypotheses.

**Counterexample to the general preprint proposition.** Fix $j$ and
$\rho_0>0$ inside a region where $\psi(2^{-j}\rho)$ is bounded away
from zero. On the flat graph set $u=x\cdot\omega-t$ and
$a(t,x,\omega)=\cos(\rho_0 u)$. For $0<\eta\ll1$, choose radial data
with
$$
 \psi(2^{-j}\rho) f_\eta(\rho\omega)
 =\eta^{-1/2}\zeta((\rho-\rho_0)/\eta),
 \qquad 0\le\zeta\in C_c^\infty((-1,1)),\qquad \int\zeta>0 .
$$
The input $L^2(\rho^2\,d\rho\,d\omega)$ norm is comparable to one.
Multiplication by $a$ gives two exponentials with frequencies
$\rho-\rho_0$ and $\rho+\rho_0$. For $0\le t\le1$ and
$c/\eta\le|x|\le 2c/\eta$ with fixed small $c>0$, the first has
real part at least $1/2$. The second integrates in $\omega$ to
$4\pi e^{-i(\rho+\rho_0)t}\sin((\rho+\rho_0)|x|)/((\rho+\rho_0)|x|)$,
of size $O_{\rho_0,c}(\eta)$. Thus $|T_jf_\eta|\gtrsim\eta^{1/2}$
throughout the shell. Its $L^4_t L^4_x$ norm is at least a constant
times $\eta^{-1/4}$, contradicting (3.3) at the admissible pair
$(4,4)$ with fixed $j$. This example also violates the missing
slice bound. It says nothing adverse about amplitude one or the
published result.

The [journal edition](https://numdam.org/articles/10.24033/asens.2309/)
is *Ann. Sci. Éc. Norm. Supér.* (4) **49** (2016), no. 6, 1279–1309.
[Theorem 2.8, p. 1286](https://www.numdam.org/item/10.24033/asens.2309.pdf#page=10)
assumes (2.19). [Proposition 3.1, p. 1287](https://www.numdam.org/item/10.24033/asens.2309.pdf#page=11)
requires both (3.2) and
$$
 \|T_j f\|_{L^\infty_{[0,1]}L^2(\Sigma_t)}
 \lesssim\|\psi(2^{-j}\rho)f\|_{L^2(\mathbb R^3)}. \tag{3.3}
$$
Amplitude one gives the theorem just below it.
[Remark 3.3 and Proposition 3.5, p. 1291](https://www.numdam.org/item/10.24033/asens.2309.pdf#page=15)
supply the two bounds (3.13) and (3.15) used in interpolation. In the
paper's convention $L^0=L'=\mathbf g^{-1}du$ and $L=bL'=T+N$.
The setup includes lapse control, exact eikonal, (2.15)–(2.17) on
$b,N$ and global $(u,\partial_\omega u)$ slice coordinates with (2.18).
The cutoff is on input. The range has $p,q\ge2$, $1/p+1/q\le1/2$,
$q<\infty$. These results do not supply an output projection estimate,
the $L^2_tL^\infty_x$ observation, a retarded estimate or a bound for
the corrected phase of the present manuscript.

**Proposed edit.** Keep the title, key sz and author. Replace the final
line in its bibliography item with

```tex
\href{https://doi.org/10.24033/asens.2309}{Ann. Sci. \'Ec. Norm. Sup\'er. (4) 49 (2016), 1279--1309}.
```

Suggested prose for lines 65–68 follows.

```tex
Compare Szeftel \cite[Theorem~2.8 and Propositions~3.1 and~3.5]{sz}
for the localized Strichartz argument with exact optical functions,
a separate $L^\infty_t L^2_x$ bound and finite spatial exponent.
```

## Regularity and uniqueness · lines 3–27

**Smith and Tataru, supported.** Hart F. Smith and Daniel Tataru,
[Ann. of Math. (2) 162 (2005), no. 1, 291–366](https://annals.math.princeton.edu/2005/162-1/p05).
Title and DOI match. [Pages 291–293](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p05.pdf#page=1),
(1.1), Definition 1.1 and Theorem 1.2 concern a metric depending on
the unknown, normalized $g^{00}=-1$, with smooth bounded coefficients,
inverse and derivatives. For $n=3$ the order is $>2$. Uniqueness in
(WP1) includes the $L^2_tL^\infty_x$ derivative condition. In the
[proof, p. 303](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p05.pdf#page=13)
the authors pass to the limit in that topology and apply Lemma 2.4.
For a smooth graph write $H=\mathbf g^{-1}$ and $P=d_X\phi$. Differentiation gives
$$
 H^{\alpha\beta}(P)\partial_{\alpha\beta}P_\gamma
 =-(\partial_{P_\delta}H^{\alpha\beta})(P)
      \partial_\gamma P_\delta\,\partial_\alpha P_\beta .
$$
Thus the slope order is $s-1$ and the comparison gives $s>3$.
This is a threshold comparison. A literal application would require
coefficient extension, normalization and compatibility of the differentiated
data. The principal symbol depends on the slope even though its first
variation vanishes at $P=0$. An optional clarification is to start with
“In graph coordinates the principal symbol depends on the slope.”

**Ettinger, supported as a statement.** The [Berkeley dissertation](https://escholarship.org/content/qt8ft305r7/qt8ft305r7.pdf)
identifies Boris Ettinger, 2013, and the title and permalink listed.
[Theorem 3.1.1, printed p. 38](https://escholarship.org/content/qt8ft305r7/qt8ft305r7.pdf#page=45)
has orders $((n+3)/2,(n+1)/2)=(3,2)$ for $n=3$, bounded homogeneous
norms, bounded initial spatial gradient and
$\sup(\phi_1^2-|\partial_z\phi_0|^2)\le\theta<1$. It asserts local
existence and uniqueness. [Definition 3.2.1 and Lemma 3.2.3, pp. 42–43](https://escholarship.org/content/qt8ft305r7/qt8ft305r7.pdf#page=49)
give a separate formulation and difference argument. Page 44 reduces
the existence assertion to Proposition 3.2.4.

Keep “states.” The identity in the proof of Lemma 3.2.3 replacing the
difference source by a null form involving a second derivative of the
first solution fails as written. Set the first solution to zero and
take the second to be the local stationary graph
$v=\log(\cos x_2/\cos x_1)$. Its two nonzero gradient components
are $\tan x_1,-\tan x_2$ and the diagonal Hessian entries are
$\sec^2 x_1,-\sec^2 x_2$. Direct substitution gives
$H^{\alpha\beta}(dv)\partial_{\alpha\beta}v=0$ but
$\square_m v=\sec^2 x_1-\sec^2 x_2$, while the displayed null form
vanishes. These jets can equally be prescribed by compactly supported
smooth data in a small ball. This tests the proof line alone. No
uniqueness or continuity claim in the current paper should rely on it.

**Ai, Ifrim and Tataru, supported.** Albert Ai, Mihaela Ifrim and
Daniel Tataru, [Invent. Math. 235 (2024), 745–891](https://link.springer.com/article/10.1007/s00222-023-01231-3).
Keep 2024 for the volume. The [publisher PDF](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf)
records online publication on 7 December 2023. Title and DOI match.

* [Pages 747–752](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=3),
  (1.4)–(1.12), use their $u,g_{\alpha\beta},g$ for $\phi,\mathbf g_{\alpha\beta},Q$.
  Theorem 1.1 and footnote 1 on p. 750 give the generic comparison
  $s>5/2+1/2$. The actual slope reduction appears before (10.2) on
  [p. 874](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=130).
  Theorem 1.3, (1.20), gives $s>5/2+1/4$ with the timelike constraint
  (1.12), without a size restriction. The text after Remark 1.4
  specifies uniqueness by smooth limits. See also §11.9, pp. 888–889,
  ending at (11.43). The stronger derivative control (1.23) in
  Theorem 1.5 already gives finiteness of $\mathcal I$ in that range
  by the summable squared dyadic factor $2^{-2j\delta_0}$.
* [Section 5.1, pp. 780–781](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=36),
  (5.2)–(5.4), and [Theorem 8.1, p. 853](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=109)
  give the balanced growth bound (8.2) for order at least one under
  $\mathcal A^\sharp\ll1$, $\mathcal B\in L^2_t$. In three dimensions
  the former measures $\sup_t\sum_k2^{k/2}\|P_kd\phi\|_6$.
  Their $\int\mathcal B^2dt$ has exactly the summation pattern of
  $\mathcal I$, up to cutoff conventions. The proof uses (11.26)
  on p. 885 to apply the energy theorem. The journal defines
  $\mathcal B$ in (5.3), while [arXiv v2](https://arxiv.org/html/2110.15296#S5)
  uses (5.2).
* [Section 7.2, pp. 810–822](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=66).
  The quadratic symbol (7.12) and Lemma 7.4, (7.28), p. 813, concern
  a forward timelike paracontrolled multiplier $Y$ (their $X$).
  To check (7.29), use $\partial^\delta\phi=H^{\delta\gamma}P_\gamma$.
  Then $\partial^\delta\phi\,\partial_\beta P_\delta=\partial_\beta\log\sqrt Q$.
  The unsymmetrized expression from the proof equals
  $$
   \partial_\beta Y^\alpha+Y^\delta\partial^\alpha\phi\,\partial_\beta P_\delta+
   Y^\alpha\partial^\delta\phi\,\partial_\beta P_\delta
   = Q^{-1/2}\mathbf D_\beta(\sqrt Q\,Y)^\alpha .
  $$
  Contracting the raised expression with $\xi_\gamma\xi_\alpha$ loses
  its skew part. The proof pursues component estimates in (7.35)–(7.37)
  and part III, pp. 816–817. The flux bound is invoked after (7.47)
  on p. 822. The manuscript correctly credits the motivation without
  treating the symbol as a full orthonormal frame estimate.
* [Section 11.1, p. 880](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf#page=136),
  (11.1)–(11.2), uses affine data and a slice-preserving ambient
  transformation. This supports the precedent without identifying the
  two charts.

## Gauge and curvature · lines 29–64

**Moschidis and Rodnianski, supported.** Georgios Moschidis and Igor
Rodnianski, [arXiv:2504.01244v1](https://arxiv.org/abs/2504.01244v1),
1 April 2025. Title, version and date match. [Definitions 2.2–2.3,
p. 13](https://arxiv.org/pdf/2504.01244v1#page=13) distinguish the
unit timelike normal to the initial spacelike immersion from the
spacelike normal of the resulting timelike graph. In our physical
graph notation the former is the ambient lift of $T$, the latter
is $Q^{-1/2}(-m^{-1}P,1)$. Their second form $k$ has scalar coefficient
$\Theta$ for this normal. Their normal bundle frame serves a different
purpose from the tangent frame of the present manuscript.

[Definition 3.1 and Theorems 3.2–3.3, pp. 17–18](https://arxiv.org/pdf/2504.01244v1#page=17)
require $s>5/2+1/6=8/3$. Theorem 3.2 concerns small perturbations
(3.1) in $H^s\times H^{s-1}$ on $\mathbb T^3$, arbitrary positive
codimension, and a development on $[0,1]\times\mathbb T^3$. The
sentence following (3.5) specifies the balanced gauge. [Section 5,
p. 29](https://arxiv.org/pdf/2504.01244v1#page=29) describes weak
subsequence passage for rough data. Theorem 3.3 assumes finite (3.6),
agreement of initial normal frames and the small bounds (3.7)–(3.10)
on both developments in their respective gauges. Its local $C^1$
identification is (3.11). [Section 10, p. 88](https://arxiv.org/pdf/2504.01244v1#page=88)
uses those bounds to apply Proposition 8.2 and reduce to Proposition 10.1.
Remark 1 on p. 18 discusses extensions by finite propagation and
removal of smallness in the uniqueness bounds, without stating the full
extensions. Avoid any suggestion that localization itself is new.

[Section 2.4, Remark 2, p. 14](https://arxiv.org/pdf/2504.01244v1#page=14)
supports the mixed norm warning. On a box containing $(-h,h)^4$
and for $0<\delta<1$, take $x_1=-t/\delta$ when $|t|<h\delta$.
Continuity gives essential supremum at least one for the tilted bump
and a lower bound $(2h\delta)^{1/2}$ for its mixed norm. The untilted
norm is at most $\sqrt\epsilon\|\psi\|_2$. This scalar example rules
out a general norm comparison. It leaves open what extra structure
might permit for solutions. For transparency one can append
“and a locally uniform timelike margin” at line 54. The theorem itself
already gives this condition. The precise distinction is continuous
dependence on the original slices, including $X_\sigma$ and
$\mathcal I^{1/2}$, and comparison with locally $L^\infty_\tau H^{5/3}_z$
slopes satisfying that margin. These are targets of the present paper.

**Klainerman and Rodnianski, supported.** Sergiu Klainerman and Igor
Rodnianski, [arXiv:math/0308123v2](https://arxiv.org/abs/math/0308123v2),
29 September 2003. [Definition 2.33 and (91), p. 19](https://arxiv.org/pdf/math/0308123#page=19),
and [Theorem 3.6, p. 28](https://arxiv.org/pdf/math/0308123#page=28)
use an outgoing affinely foliated vacuum null hypersurface from a
compact sphere, $r(0)\ge1$, small initial geometry (117) and small
total $L^2$ curvature flux. This is an integrated sheet norm of
$\alpha,\beta,\rho,\sigma,\underline\beta$, with affine parameter
and section area. In the estimates leading to (256)–(257) on p. 65
they control shear transport by flux and then invoke a trace estimate.
In graph coordinates the affine field is $L'$ and the normalized
generator is $L=bL'$. The graph equation retains
$\mathbf{Ric}_{LL}=-\mathbf g^{-1}(\Theta(L,\cdot),\Theta(L,\cdot))$
in Raychaudhuri. No vacuum theorem is used here.

**Klainerman, Rodnianski and Szeftel, supported.**
[arXiv:1204.1767v3](https://arxiv.org/abs/1204.1767v3),
10 October 2014. [Definition 5.3 and (5.4), pp. 36–37](https://arxiv.org/pdf/1204.1767v3#page=36)
use $\mathbf g(L,T)=-1$ and every curvature component with at least
one $L$ slot on weakly regular sheets. [Theorem 10.3 and Remark 10.4,
pp. 67–68](https://arxiv.org/pdf/1204.1767v3#page=67) credit Szeftel's
parametrix II and IV for the data and error estimates.
[Section 11.1, (11.2)–(11.4), Remark 11.1, pp. 73–74](https://arxiv.org/pdf/1204.1767v3#page=73)
uses $\nabla u=b^{-1}N$, radial Plancherel and angular Cauchy–Schwarz
to reduce oscillatory estimates to sheet contractions. The blanket
citation to §§10–11 is accurate. The intended influence can be made
more precise by citing Theorem 10.3 and §11.1.

For both KR and KRS the cited arXiv years are version years.
If adding journal metadata, retain the preprint locators. The print
references are [Invent. Math. 159 (2005), 437–529](https://doi.org/10.1007/s00222-004-0365-4)
and [Invent. Math. 202 (2015), 91–216](https://doi.org/10.1007/s00222-014-0567-3).
I checked the cited preprints for the mathematics. I did not verify
the corresponding print numbering.

## Priority limit

On 26 December 2026 I checked the arXiv version histories, the cited
theorem and proof passages, AIT's references to Smith–Tataru and
Ettinger, and MR's discussion of AIT. I searched web and arXiv full
text by title, identifiers, names and variants including timelike
minimal graphs, extremal hypersurfaces, membrane, Born–Infeld, low
regularity, nonlinear null condition and $8/3$. The later citation in
[Zhang–Zhou, arXiv:2612.32821v1, p. 5 and reference 38](https://arxiv.org/pdf/2612.32821v1#page=5)
concerns skew mean curvature flow. [Wang–Zhou, arXiv:2212.08828v2,
p. 1](https://arxiv.org/pdf/2212.08828v2#page=1) treats radial data
on $\mathbb R^2$ despite the ambient dimension in its title.

I found no matching statement for the complete collection of physical
graph norms and the competitor class in theorem.tex. This bounded
search does not establish priority. Describe the direct proof and
its specified output. Avoid claims of being first, of optimality,
of impossibility of a gauge transfer, or of settling general
$H^{8/3}\times H^{5/3}$ data. The final sentence of the counting
outline correctly limits the endpoint observation to this argument.
