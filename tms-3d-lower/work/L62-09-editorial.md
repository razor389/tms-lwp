# L62-09 · Source and editorial review of the endpoint article

28 December 2026

**Verdict.** The title, scope of Theorem 1, three literature comparisons
and numbered companion references are supported at the versions below.
Specify that $K$ is a closed **interval** starting in §2.2. For a literal
closed subset, the first failure is the denominator immediately after
(2.5). Restrict the logarithm claim in the abstract to the particular
estimates being summed. I found no further unsupported source transfer.
This is a source and exposition review with selected derivations.
It does not independently prove every operator inequality.

## Editions and checks

I read the [submitted article](../review/2026-12-28-endpoint-01-submitted/main.tex)
and the cited portions of [the companion](../publication/main.tex).
I expanded the master's inputs in order, normalized CRLF to LF and took
SHA-256 of the UTF-8 text. The prefixes are **958F5E365E06** for the
endpoint paper and **CBE73A55E8C0** for the companion, edition 18.
I compared individual files with the two dated source directories
at review time. They matched byte for byte. The tables give the first
12 uppercase hexadecimal digits for the raw files. I reconstructed
the numbering from the section, equation and shared theorem counters
using the declarations in [krs.sty](../../tex/krs.sty), **96D39B73944D**.
I used no research notes as mathematical inputs.

| Endpoint source | SHA-256 | Locator |
|---|---|---|
| [Master](../review/2026-12-28-endpoint-01-submitted/main.tex) | B018873F35A7 | Title, abstract, input order |
| [Introduction](../review/2026-12-28-endpoint-01-submitted/sections/introduction.tex) | 59F618C7924E | §1, Theorem 1, (1.1)–(1.2) |
| [Inputs](../review/2026-12-28-endpoint-01-submitted/sections/inputs.tex) | 0CCCDFEEE2F2 | §2, Proposition 2 |
| [Grid](../review/2026-12-28-endpoint-01-submitted/sections/grid.tex) | 0B536DF14BE8 | §3, Proposition 3 |
| [Projections](../review/2026-12-28-endpoint-01-submitted/sections/projections.tex) | 74CF2294697C | §4, Lemmas 4–5 |
| [Currents](../review/2026-12-28-endpoint-01-submitted/sections/currents.tex) | AF6957AACB21 | §5, Proposition 6 |
| [Optics](../review/2026-12-28-endpoint-01-submitted/sections/optics.tex) | A51524C4FC83 | §6, Proposition 7 |
| [Observation](../review/2026-12-28-endpoint-01-submitted/sections/observation.tex) | 1032D1E4A57D | §7, proof of Proposition 3 and Proposition 8 |
| [Evolution](../review/2026-12-28-endpoint-01-submitted/sections/evolution.tex) | 75127DA60933 | §8, Proposition 9 |
| [Uniqueness](../review/2026-12-28-endpoint-01-submitted/sections/uniqueness.tex) | FA21E9741C0A | §9, Lemma 10 |
| [Assembly](../review/2026-12-28-endpoint-01-submitted/sections/assembly.tex) | F497B2F21280 | §10, (10.1)–(10.4) |
| [References](../review/2026-12-28-endpoint-01-submitted/references.tex) | AB6B7164A4AC | Four entries |

The [endpoint reader](../review/2026-12-28-endpoint-01.html) has prefix
**168A85FBA4CC** and the [companion reader](../review/2026-12-27-publication-18.html)
**F2B72932F2A1**. Neither supplies native pagination. I found no native
TeX engine here. Native layout and any later revision remain to be checked.
Give entry [I] the additional locator “edition 18” and keep that exact
article with the endpoint manuscript. The key I prints as the first
numbered reference.

## Original sources behind §1

I checked the linked arXiv PDFs in the editions named in the endpoint
bibliography. Their page numbers below start at one. These citations
provide context. The endpoint proof takes no analytic estimate from
these three papers directly.

* **Ai, Ifrim and Tataru**, [2110.15296v2, 4 November 2021, pp. 3–4](https://arxiv.org/pdf/2110.15296v2#page=3),
  (1.4)–(1.12). Their height is $\phi$, the induced metric is
  $\mathbf g=m+d\phi\otimes d\phi$ with negative time sign, and the
  determinant magnitude is $Q$. The data constraint is exactly
  $1+|\partial_z\phi_0|^2-\phi_1^2>0$. Their $\mathcal H^s$ data
  have orders $(s,s-1)$. [Theorem 1.3, (1.20), pp. 6–7](https://arxiv.org/pdf/2110.15296v2#page=6)
  gives $s>s_c+1/4=11/4$ for three spatial dimensions, arbitrary
  size, with uniqueness formulated for limits of smooth solutions.
  The reduction at [§§11.1–11.2, pp. 111–112](https://arxiv.org/pdf/2110.15296v2#page=111)
  uses a compact family of timelike planes then regularized data.
  In [§11.4, p. 113, after (11.15)](https://arxiv.org/pdf/2110.15296v2#page=113)
  the interval exponent $(s_1-s)/(s_1-s_c)<1/2$ is strict.
  At $s=11/4$ and $s_1>3$ it exceeds $1/2$.
  [§11.9, pp. 117–118](https://arxiv.org/pdf/2110.15296v2#page=117)
  takes the regularized path through the frequency envelope argument.
  The draft cites just the graph threshold. Adding “with uniqueness
  formulated for smooth limits” would distinguish the two classes.

* **Moschidis and Rodnianski**, [2504.01244v1, 1 April 2025, pp. 13–14](https://arxiv.org/pdf/2504.01244v1#page=13),
  Definitions 2.2–2.3, (2.24), §2.4 Remark 2. The data are a spacelike
  immersion and a unit timelike normal to that initial surface.
  [Definition 3.1 and Theorems 3.2–3.3, pp. 17–18](https://arxiv.org/pdf/2504.01244v1#page=17)
  use $s>5/2+1/6=8/3$. In (3.1) the pair is small relative to flat
  data in $H^s\times H^{s-1}$ on $\mathbb T^3$. The target is
  $\mathbb R\times\mathbb T^3\times\mathbb R^{n-3}$, allowing higher
  codimension. The construction gives a development on $[0,1]$.
  Uniqueness requires agreeing initial frames and (3.7)–(3.10) for
  **both** developments. The conclusion (3.11) is local agreement up
  to a $C^1$ diffeomorphism. The broader assertions in Remark 1
  are outside the cited statements. [Definition 4.2, pp. 19–20](https://arxiv.org/pdf/2504.01244v1#page=19)
  fixes the balanced gauge, including a lapse condition.
  [§5, Step 2, pp. 29–30](https://arxiv.org/pdf/2504.01244v1#page=29)
  changes coordinates fixing the initial slice, and
  [§10, p. 88, before (10.1)](https://arxiv.org/pdf/2504.01244v1#page=88)
  applies Proposition 8.2 to both developments. Their graph form in
  codimension one corresponds to $\Theta$ with a chosen normal, their
  slice form and lapse to $k,n$ in that foliation. No comparison of
  mixed norms in different times follows. Put “for small perturbations
  of flat data on the three-torus” directly in the existence sentence.

* **Klainerman, Rodnianski and Szeftel**, [1204.1767v3, 10 October 2014, pp. 36–37](https://arxiv.org/pdf/1204.1767v3#page=36),
  Definition 5.3 and (5.1)–(5.4). In their vacuum argument a weakly
  regular null hypersurface has $\mathbf g(L,T)=-1$, $L=T+N$.
  The curvature flux concerns every component with an $L$ slot.
  [§11.1, pp. 73–75, (11.1)–(11.7), Remark 11.1](https://arxiv.org/pdf/1204.1767v3#page=73)
  takes $N$ along $\nabla u$, $\nabla u=b^{-1}N$. Radial Plancherel,
  angular Cauchy–Schwarz and control of $b^{-1}$ reduce the wave
  estimate to contractions on level sets. In the first application
  at (11.7) antisymmetry removes the two normal factors
  $\epsilon^{jm\cdot}N_mN_j$. The analogy with the graph estimate is
  sound. The paired continuity equations in §5.4 of the draft use
  $dt\,dx\,dz$ and their own densities. They require no vacuum
  identity or sheet flux. Keep “motivated by”.

## Companion locators and first uses

| Companion source | SHA-256 | Check against the endpoint use |
|---|---|---|
| [Master](../publication/main.tex) | 49AAF1492E3A | Draft of 27 December 2026. Section and theorem numbers below use this order. |
| [Theorem](../publication/sections/theorem.tex) | A8DBA564D826 | §1.1, Theorem 1 requires $s>8/3$. Its time depends on $r=\min(s-1,7/4)$. |
| [Geometry](../publication/sections/geometry.tex) | 13622645D624 | (2.7), (2.9)–(2.16), Proposition 2. The smooth class includes $r=5/3$. The frame bound includes the time and skew entries. |
| [Energy](../publication/sections/energy.tex) | 64824FCC7B06 | §3.1, Lemma 4, (3.2)–(3.5). A finite trace and integrable divergence and curl give the continuity used before endpoint (4.9). |
| [Sources](../publication/sections/sources.tex) | F56409F9D2C0 | §4.2, Proposition 7, (4.4)–(4.7), (4.11), (4.14). Endpoint (4.14) negates the trace and selects mixed curls. The density is allowed. |
| [Reconstruction](../publication/sections/reconstruction.tex) | 49DC7541BDA3 | §5.1, Lemma 11, (5.3)–(5.6). Two spatial derivatives on coefficient increments justify the high pass before endpoint (4.17). |
| [Propagation](../publication/sections/propagation.tex) | 45392886B548 | §6, Proposition 13, (6.1)–(6.3), Lemmas 14–16, (6.6)–(6.17). Here the companion length $a$ is $1/\mu_l$ in the endpoint paper. |
| [Rays](../publication/sections/rays.tex) | 36363F623BD7 | §7, Lemmas 18 and 20, Proposition 19, (7.2), (7.4)–(7.6), (7.11), (7.17), (7.19)–(7.24). Common launch, both signs, signed correction. |
| [Operators](../publication/sections/operators.tex) | DFD0B9C1B80E | §8, Proposition 21, (8.1), (8.3)–(8.6), (8.16)–(8.17). No smallness of $\mathcal V$ is imposed here. |
| [Waves](../publication/sections/waves.tex) | 5A7BA2934920 | §9.1, Proposition 22, (9.2), (9.6). Use the energy estimate and scaled derivatives, keeping $\partial_t^3 A$ separate. |
| [Dispersion](../publication/sections/dispersion.tex) | 6EC186B24448 | §10.1, (10.1)–(10.2). The extra bound on $\mathcal V$ is unavailable on the long intervals. |
| [Transfer](../publication/sections/transfer.tex) | 81FD964BEF0F | §11, Proposition 26, (11.1)–(11.2). The short-piece estimate is for output localization. (11.7)–(11.11), (11.19)–(11.22) motivate the new signed recovery. |
| [Counting](../publication/sections/counting.tex) | E258BF827390 | §12, (12.3), Lemma 31, (12.8)–(12.10) admit equality under the temporary assumptions. Proposition 29 requires $\Delta>0$. |
| [Smooth construction](../publication/sections/smooth.tex) | 98B7E6FD008C | §§13.1–3, Proposition 33, Lemmas 34–35, (13.3), (13.8)–(13.16). Use local existence and integer propagation on a given graph. Proposition 32 is strict. |
| [Variations](../publication/sections/comparison.tex) | 19407752ACB0 | §§14.1–3, Lemmas 37–38, (14.2)–(14.13). Forced estimates include equality. Endpoint §8.2 repeats the mesh argument independently of Proposition 36. |
| [Balls](../publication/sections/completion.tex) | 61C5D5860187 | §15.1, proof of Proposition 40, (15.2)–(15.3). Only the classical cone identity and smooth trace extension are used. The full proposition assumes a common launch and strict order. |

## Specific changes and checks in reading order

1. In §1 the divergence cancellation is immediate for smooth graphs.
   In the stated rough class first use §9.1, which recovers
   $\partial_\tau P$ in local $L^2$ and the positive margin at every
   face. Then the Sobolev product and chain rules justify
   $\partial_\alpha(\sqrt Q\,\mathbf g^{\alpha\beta})
   =-(m^{-1}P)^\beta\partial_\alpha(Q^{-1/2}(m^{-1}P)^\alpha)$.
   A short forward reference would explain the regularity. State
   that the local slope assumption is tested with compact spatial
   cutoffs and the data topology is $H^{8/3}\times H^{5/3}$.
   The scaling factor $R^{s-5/2}$ and the $1/6$ difference are correct.

2. The abstract sentence about logarithmic loss can be read
   as a lower bound. Replace it by “Summing the available single-wave
   bounds on the usual intervals loses a logarithm at this index.”
   For $h$ of order one, a count of order $\nu$ and a single squared
   cost $\lambda^2\log(1+\lambda/\nu)$ in (3.2) give a bound of order
   $\lambda^2\nu(1+j)$. Returning by (4.11) gives
   $(1+j)\lambda\nu D_j^2=(1+j)c_j^2$. The sequence $c_j=1/j$ for
   $j\ge1$ shows the failure of that summation from $\ell^2$ alone.
   It makes no assertion about realizability on a graph. The count
   $O(h\nu/(1+j))$ in (3.3) pays this cost for the principal terms.
   The proof controls the **sum of squared observations** in (5.2),
   with a separate count of discarded intervals. Replace “controls
   the number of costly observations” by “bounds the total squared
   observation in the separated directions.” In §1.1 qualify “one
   launch” by restricting to the surviving intervals.

3. In §2.2 line 62 and Proposition 8 line 89 write “closed subinterval”
   and keep the same convention through (8.4)–(8.5). On the zero graph
   take $a=4$, $J=[0,1]$ and
   $K=[0,1/(2a)]\cup[2/a,5/(2a)]$. Then $a|K|=1$, but for
   $t=1/(2a)$ the positive orientation samples only the gap since
   $1/(32a)<t'-t<1/(16a)$. The normalizing mass is zero. For an
   interval $K$ the half-interval supplies at least $1/(2a)$ of
   time in the required direction, so the support in [I] (6.12)
   lies inside $K$ and (6.17) applies with $I'=S+\iota[0,1/(8a)]$.
   The weight $2^{-|l-j|/4}$ in (2.6) gives the positive gaps
   $1/12$ and $5/12$ in [I] (4.14).

4. At §2.2 define $D_x=-\mathrm i\partial_x$ before §4.2 and
   identify $\operatorname{Op}(p)$ by its left Fourier formula.
   Keep the positive, unnormalized transform of the chord kernel
   explicit in §4.1. Its sign agrees with the evolution multiplier
   since the eigenvalue is $-\zeta_{\epsilon,0}$. In §4.1 the
   ambient projection and lifted frame reuse $\mathcal P,M$ from
   (2.2), (3.3). Add a local qualifier or change the letters.
   More importantly, $e_*$ in §§5.3–4 is a spatial direction, while
   §3.2 and §6.3 use the frozen frame. Call the direction
   $\widehat{\omega_1-\omega_2}$. Use a dummy variable other than
   $u$ in the multiplier integral to reserve $u$ for the optical
   function.

5. The transition to §6 is justified by a difference in hypotheses.
   On a short piece the two charges of §3.1 have product
   $|D'|\int_{D'}\Lambda_k^2$ and control the deformation. The
   second charge itself is the required small $\mathcal V$. On
   the long grid (6.3) allows $\mathcal V\lesssim m^{14}$ while
   $D^2\lesssim m^{-5}$ and $M(1+Md)/\lambda\lesssim m^{-19}$.
   Thus [I] Proposition 21 applies but [I] Lemma 24 cannot simply
   be invoked. The new meridian argument uses
   $G^2\mathcal V\lesssim E^2\nu^{-2/3}m^{52/3}=o(1)$ in (6.8).
   In (6.11) specify “on the enlarged cap and $B_{30}$” in the
   display. Outside that cap a constant $V_*$ cannot approximate
   all flat directions. In §6.3 identify the solved matrices $A^i$
   at their first use by referring to §8.1 or [I] (2.7).

6. The transition from §7 to §10 respects the quantifiers. In (7.2)
   the absorption uses the same starting trace through (2.6).
   In (8.1) the two running bounds improve before smooth restart.
   In (8.2) the signed contraction is bounded using the positive
   component norm, and [I] (14.6) sums since
   $2^{-(\max-\min)/12}\le 2^{-(|i-j|+|l-j|)/24}$. Different
   launches in (8.6) are essential for §9.2. The derivative
   $o_s(|\delta|)$ is pointwise at each launch time, which suffices
   by scalar testing. Finally (10.3) uses the physical time
   normalization $R^{-1/6}$ in the observation norm and the same
   total power for the differentiated energy. Equation (10.4)
   substantiates the stronger norm discussed in the abstract.
   Consider pointing to it immediately after Theorem 1. The theorem
   itself makes no assertion of sharpness, maximal continuation or
   higher-order estimates.

The remaining checks are the amended wording and identifiers, joint
mathematical review of the amended article, and native typesetting
when available. No primary-source page for the three cited comparisons
remains pending.
