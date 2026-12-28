# L60-04 · Immersions, graph time and recent literature

27 December 2026 · [L60](L60.md) · Independent source review of edition 17

**Verdict.** The [comparison in §1](../review/2026-12-27-publication-17-final/sections/introduction.tex)
is supported as a report of the cited statements. I independently
recovered the distinctions in [L60-01](L60-01-immersion.md). Keep
the acknowledgment of the strict exponent and the qualification about
localization. I recommend expressly attributing existence and geometric
uniqueness to the statements of Theorems 3.2 and 3.3. Two steps in
the source proof need care if anyone later imports them. Neither step
enters the graph argument. The bounded search below found no matching
general scalar graph theorem at or below this threshold. It gives no
priority conclusion.

| Input | Locator | Raw SHA-256 prefix |
|---|---|---|
| [Introduction](../review/2026-12-27-publication-17-final/sections/introduction.tex) | lines 29–54 | 702644CE278D |
| [Theorem 1](../review/2026-12-27-publication-17-final/sections/theorem.tex) | lines 10–23, 37–99 | 7BA10FD03844 |
| [References](../review/2026-12-27-publication-17-final/references.tex) | lines 26–29 | 8A60E3F5EC12 |
| [Initial source check](L60-01-immersion.md) | whole note | 0ACFCA44781D |

## Edition and scope

The authors, title, year and link agree with Georgios Moschidis and
Igor Rodnianski, [On well-posedness for the timelike minimal surface
equation, arXiv:2504.01244v1](https://arxiv.org/abs/2504.01244v1),
1 April 2025 (MR). The [version history](https://arxiv.org/abs/2504.01244)
lists v1 alone. The current PDF also identifies itself as v1, 112 pages.
No replacement journal reference was verified. I used the PDF text,
including the proof, with the [reading guide](../../sources/reading.md)
and [bibliography](../../sources/refs.bib) for identification. The web
viewer supplied no usable page images. The comparisons below require
no reading of ambiguous tensor indices from extraction.

* [MR pp. 10–13](https://arxiv.org/pdf/2504.01244v1#page=10),
  §§2.1–2.3, Definitions 2.1–2.3 and (2.22)–(2.24). In ambient
  $\mathbb R\times\mathbb T^3\times\mathbb R^{n-3}$, $n\ge4$ in
  MR's dimension notation, the spacelike initial immersion $\bar Y$
  has an orthogonal unit timelike vector $\bar n$. A development
  solves the vanishing trace equation, has that initial image with
  its parametrization, and has the initial slice Cauchy. Its initial
  time derivative belongs to the span of $\bar n$ and the spatial
  tangent space and pairs negatively with $\bar n$.
* [MR p. 17](https://arxiv.org/pdf/2504.01244v1#page=17),
  Definition 3.1, Theorem 3.2 and following paragraph. For each
  $s>5/2+1/6=8/3$ the smallness condition is
  $D=\|\bar Y-\bar Y_0\|_{H^s}+\|\bar n-\bar n_0\|_{H^{s-1}}<\epsilon(s)$
  relative to the flat pair. Existence is on $[0,1]\times\mathbb T^3$
  with a normal frame and bounds (3.2)–(3.5) of size $C(s)D$.
  The authors specify the balanced construction immediately after
  the theorem. See [Definition 4.2, pp. 19–20](https://arxiv.org/pdf/2504.01244v1#page=19),
  (4.7)–(4.9) for lapse, spatial coordinates with shift and normal
  connection.
* [MR p. 18](https://arxiv.org/pdf/2504.01244v1#page=18),
  Theorem 3.3. The same strict inequality applies. Condition (3.6)
  asks for $D<\infty$. The initial normal frames agree pointwise and
  **each** development satisfies all four small bounds (3.7)–(3.10)
  in its own gauge. The conclusion (3.11) is local identification
  $Y=Y'\circ x'$ by a $C^1$ diffeomorphism near the initial face.
  Remark 1 indicates finite-speed extensions, including small
  asymptotically flat data on $\mathbb R^3$, and removal of the
  smallness in (3.7)–(3.10). It does not state the full extensions
  with proofs or dispense with the regularity conditions. Use the
  precise theorems in place of the informal [Theorem 1.1, p. 5](https://arxiv.org/pdf/2504.01244v1#page=5).

For a quantitative check of (3.7)–(3.10), write $d=s-8/3$,
$0<\delta_0<\min(d/10,1/100)$, $s_0=d-\delta_0$, $s_1=d-2\delta_0$.
Define for this table
$$
 B_l=L^\infty H^{s-1-l}\cap L^2H^{2-l+1/6+s_1}
       \cap L^{7/4}W^{2-l+s_1,7/3}.
$$
Each row uses a sum of component norms below $\epsilon(s)$.
Time is the outer variable in the chosen coordinates, and $\partial$
includes time. Here $K$ denotes MR's normal-valued second fundamental
form, $e$ the normal frame and $\omega$ its connection.

| MR | Quantities controlled |
|---|---|
| (3.7) | $\partial^l(Y-Y_0)$ in $L^\infty H^{s-l}$ for $0\le l\le2$, and $\partial^2Y$ in $L^4W^{1/12,4}\cap L^{7/2}L^{14/3}$ |
| (3.8) | $\partial^l K$ in $L^\infty H^{s-2-l}\cap L^2W^{-l-1/2+s_0,\infty}$ for $0\le l\le2$ |
| (3.9) | $\partial\mathbf g$ in $L^1W^{\delta_0/4,\infty}$ and $\partial^l\mathbf g$ in $B_l$ for $l=1,2$ |
| (3.10) | $\omega$ in $L^1W^{\delta_0/4,\infty}$ and $(\partial^{l-1}\omega,\partial^le)$ in $B_l$ for $l=1,2$ |

## Graph comparison

For the physical graph $Y=(\tau,z,\phi)$ put $v=\phi_1$,
$w=\partial_z\phi_0$, $A=1+|w|^2$ on the initial slice. Then
$Q=A-v^2$, $n=\sqrt{Q/A}$ and $\beta_{\rm sh}=vw/A$. Directly,
$$
 \bar n=Y_*T=n^{-1}(1,-vw/A,v/A),\qquad
 \nu=Q^{-1/2}(v,-w,1).
$$
The first vector is unit timelike, tangent to the spacetime graph,
orthogonal to all $Y_i$ and satisfies $\bar m(Y_\tau,\bar n)=-n$.
The second is the upward unit spacelike normal. With that frame,
MR's (2.8) gives $K=\Theta\nu$ and
$\Theta_{\alpha\beta}=Q^{-1/2}\partial_{\alpha\beta}\phi$.
Their slice form (2.13) has the sign of $k$, since
$\mathbf g(T,\mathbf D_i\partial_j)=-\mathbf g(\mathbf D_iT,\partial_j)$.
Their lapse symbol $N$ corresponds to $n$ on their slices. The
section normal $N$ of the graph plays no role. The source uses the
initial identification in [(6.7)–(6.13), pp. 31–32](https://arxiv.org/pdf/2504.01244v1#page=31)
to recover the metric, slice form and lapse, then assumes the balanced
gauge and (6.1) in [Proposition 7.1, p. 37](https://arxiv.org/pdf/2504.01244v1#page=37).

In a local graph representation set $\Pi=(Y^0,Y^1,Y^2,Y^3)$.
Where $\Pi$ is invertible, $P=(dY^4(d\Pi)^{-1})\circ\Pi^{-1}$.
If both immersions are already graphs in the same coordinates,
(3.11) forces $x'$ to be the identity by projection. The hypotheses
are the issue. For example a reduction from (3.2)–(3.5) would still
need an estimate on a physical cylinder, with spatial cutoff $\zeta$,
of the form
$$
 \left(\sum_{j\ge0}2^j\|P_j(\zeta P)\|_{L^2_\tau L^\infty_z}^2\right)^{1/2}
 \lesssim_\zeta D
$$
in the small-data setting, and separate bounds for the blockwise
time suprema. Nor does MR supply (3.7)–(3.10) for each distributional
competitor in Theorem 1, which assumes just local $L^\infty_\tau H^{5/3}_z$
slope control and a local timelike margin.

[MR §2.4, Remark 2, p. 14](https://arxiv.org/pdf/2504.01244v1#page=14)
distinguishes a change of components from a change of foliation. On
$(-a,a)^4$, $0<\delta<1$, the unsheared bump has mixed norm at most
$\sqrt{\epsilon}\|\psi\|_2$. For $|t|<\delta a/2$ the sheared bump
attains one at $x_1=-t/\delta$, an interior point. Continuity thus
gives an essential supremum at least one, hence norm at least
$\sqrt{\delta a}$. This rules out a generic bounded pullback and
leaves open estimates exploiting the equation.

## Two qualifications about the source proof

1. [MR §5, Step 2, p. 29](https://arxiv.org/pdf/2504.01244v1#page=29)
   quantifies over smooth developments. For the flat data $D=0$
   take $Y(x^0,x)=(c x^0,x,0)$ with $c>0$, $c\ne1$. Definition 2.3
   holds. By (5.4)–(5.5) the reparametrization has identity
   differential initially. The initial lapse therefore stays $c$,
   whereas (4.7) requires flat spatial average one. The universal
   normalization in that step needs adjustment. Existence asks only
   for a suitable representative, and the flat data have one with
   $c=1$.
2. [MR §10, p. 88](https://arxiv.org/pdf/2504.01244v1#page=88)
   invokes [Lemma 8.1 and Proposition 8.2, pp. 78–79](https://arxiv.org/pdf/2504.01244v1#page=78)
   before reducing to Proposition 10.1. The claim that (3.10)
   already supplies (8.2) for the given frames fails literally.
   Take both developments flat with the identical constant normal
   frame $-\delta_4$ in codimension one. All four left sides vanish,
   yet $\|-\delta_4-\delta_4\|_{H^{s-1}}>0=CD$. This example needs
   only a common sign change to restore (8.2). The general reduction
   would require justifying normalized compatible frames and the
   needed bounds after changing gauge. Proposition 10.1 asserts
   equality in a common balanced formulation. Its hypotheses include
   the balanced conditions and small norms.

These examples test individual statements in the proof. They give
no counterexample to existence or geometric uniqueness. No part of
the present comparison requires an independent proof of MR.

## Bounded search through 27 December 2026

I searched the public web and arXiv full text with both spellings
of timelike, minimal graph and surface, Lorentzian, relativistic
membrane, hyperbolic vanishing mean curvature, extremal hypersurface,
scalar Born–Infeld, rough and critical Sobolev data, local
well-posedness, $8/3$, $5/2+1/6$, the authors and 2504.01244.
I checked the [MR bibliography, pp. 110–112](https://arxiv.org/pdf/2504.01244v1#page=110),
updated arXiv records and direct citation matches. The citation
services linked by arXiv (SciX, Google Scholar and Semantic Scholar)
were inaccessible in this viewer. Coverage of papers outside the
indexed material and newly posted revisions is incomplete.

* The graph benchmark in MR [2] remains [Ai, Ifrim and Tataru,
  arXiv:2110.15296v2, Theorem 1.3 (1.20), p. 6](https://arxiv.org/pdf/2110.15296v2#page=6).
  In dimension three the height inequality is $s>5/2+1/4=11/4$.
  [§11, p. 111](https://arxiv.org/pdf/2110.15296v2#page=111)
  constructs limits using smooth data. This is a search benchmark
  only. The separate audit covers the journal citation.
* [Mu Gao, Jun Li and Huicheng Yin, arXiv:2604.17683v1](https://arxiv.org/abs/2604.17683),
  20 April 2026. [Equation (1.13), p. 5](https://arxiv.org/pdf/2604.17683v1#page=5)
  is the same scalar graph equation after multiplying by $-1$.
  [Corollary 1.3, p. 7](https://arxiv.org/pdf/2604.17683v1#page=7)
  uses [Theorems 1.1–1.2, p. 3](https://arxiv.org/pdf/2604.17683v1#page=3).
  Almost global existence uses small $H^{m+1}\times H^m$ data
  with integer $m\ge4$, as in the [§5 bootstrap, p. 45](https://arxiv.org/pdf/2604.17683v1#page=45).
  The global version adds a weighted condition and
  $m\ge\lceil4+2\mu\rceil$, $0<\mu<1$.
* [Zexian Zhang and Yi Zhou, arXiv:2612.32821v1](https://arxiv.org/abs/2612.32821),
  20 December 2026, cite MR as [38] on
  [pp. 5](https://arxiv.org/pdf/2612.32821v1#page=5) and
  [68](https://arxiv.org/pdf/2612.32821v1#page=68) for curvature
  structure. [Theorem 1.1, pp. 7–8](https://arxiv.org/pdf/2612.32821v1#page=7)
  treats smooth small immersions $\mathbb R^2\to\mathbb R^4$
  evolving by skew mean curvature flow.
* [Sheng Wang and Yi Zhou, arXiv:2212.08828v2](https://arxiv.org/abs/2212.08828),
  17 September 2023. Their $1+3$ is **ambient**. [Definition 1.2
  and Theorems 1.4–1.5, pp. 3–4](https://arxiv.org/pdf/2212.08828v2#page=3)
  concern radial data on $\mathbb R^2$, with the special norm
  (1.10) and $\phi_t|_{r=0}=0$. See also [§9, p. 33](https://arxiv.org/pdf/2212.08828v2#page=33).
* [Weiping Yan and Weijia Li, arXiv:2111.08877v3](https://arxiv.org/abs/2111.08877),
  25 January 2022. [Theorem 1.1 and Remark 1.1, pp. 3–4](https://arxiv.org/pdf/2111.08877v3#page=4)
  state stability for smooth unit-ball perturbations of a nonconstant
  stationary plane, small in $H^{\sigma+1}\times H^\sigma$ for
  $\sigma\ge1$. The stated solution control concerns order
  $\sigma$ of the perturbation. [Proposition 4.1,
  pp. 31–33](https://arxiv.org/pdf/2111.08877v3#page=31) does not
  furnish the rough-data flow in the height order $\sigma+1$. I used
  no stability assertion from this preprint.
* [Lv Cai and Jianli Liu, arXiv:2508.07895v1](https://arxiv.org/abs/2508.07895),
  11 August 2025. [Theorem 3.1, p. 6](https://arxiv.org/pdf/2508.07895v1#page=6)
  concerns blow-up for special radial data on an annulus satisfying
  (3.2). In [(3.44), p. 15](https://arxiv.org/pdf/2508.07895v1#page=15)
  their $\Delta$ is $Q$. Loss of timelikeness is already allowed
  by the graph continuation criterion.

No change to the seven-entry list is indicated by this search.
