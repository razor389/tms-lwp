# Primary sources for the harmonic graph endpoint

The locators below refer to the linked **arXiv versions**. Equation and theorem numbers can differ in print. Citation keys match [refs.bib](refs.bib). Check the paper again before importing any estimate. The map records selected passages read for this project and lists further reading separately. It does not certify a literature search for priority.

## First pass for the flux problem

1. **[ait](https://arxiv.org/pdf/2110.15296v2#page=56)** · Ai–Ifrim–Tataru, Lemma 7.4, (7.28)–(7.29), (7.36) and part III of its proof. Separate the deformation tensor bound in the lemma from the stronger componentwise estimate suggested by the proof. Check the raised indices, the extra scalar factor in the candidate frame and the time derivative estimates before using that frame in a local current. The weighted argument is a project proposal.
2. **[krs](https://arxiv.org/pdf/1204.1767v3#page=36)** · Klainerman–Rodnianski–Szeftel, Definition 5.3 and (5.3)–(5.4). Pin down the class of null hypersurfaces and the normalization of the generator. The flux assumption involves any component of $\mathbf R$ contracted with $L$ in at least one slot. In the graph problem, Gauss gives a term $\Theta_{LL}\Theta_{\underline L\underline L}$ in the component with two transverse slots. Estimating only $\Theta(L,\cdot)$ leaves that product unresolved.
3. **[krs §11](https://arxiv.org/pdf/1204.1767v3#page=73)** · Replay (11.2)–(11.4) and Remark 11.1 for one packet. Isolate radial Plancherel, the null lapse, the angular integral and the tangential contraction. Then read (11.9)–(11.12) to see where the vacuum Bel–Robinson argument uses special curvature identities. Recompute every angular cost for wavelength-thickened levels.
4. **[kr](https://arxiv.org/pdf/math/0308123v2#page=15)** · Klainerman–Rodnianski, (60) and Theorem 3.6. Compare affine Raychaudhuri with the graph version, keeping $\mathbf{Ric}_{LL}$. Track where a bound in the generator parameter for each ray is needed. The vacuum conclusion depends on initial geometry and null structure in addition to the size of the flux.

## What the existing Cauchy theorems give

- **[ait](https://arxiv.org/pdf/2110.15296v2#page=6)** · Theorems 1.3–1.5 and (1.20), (1.27)–(1.28). The graph theorem in three spatial dimensions assumes $s>11/4$. Uniqueness is phrased using limits of smooth solutions. Theorem 8.1 gives an energy estimate conditional on the control norms. Theorem 9.1 still uses strict regularity and paradifferential Strichartz bounds. In §11.4, the interval length following (11.15) is $2^{-h(s_1-s)/(s_1-s_c)}$. At $s=11/4$, $s_c=5/2$ the exponent approaches $1/2$ as $s_1$ decreases to $3$. This is a limiting calculation.
- **[mr](https://arxiv.org/pdf/2504.01244v1#page=14)** · Moschidis–Rodnianski, §2.4 Remark 2, Theorems 3.2–3.3, §4. The $s>8/3$ existence result uses the balanced gauge. Geometric uniqueness has its own hypotheses. Inspect the change of foliation before transferring a mixed norm. Their (1.15)–(1.17) are useful for comparison of tensor identities.
- **[lindblad](https://arxiv.org/pdf/math/0210056v1#page=4)** · (2.16)–(2.19) provide uniform high energies and pointwise decay for fixed smooth compact profiles with sufficiently small amplitude in three space dimensions. Apply time reversal separately for negative times. The focusing experiment needs a separate geodesic and index-form argument. This paper supplies the background estimates only.

## Where each parametrix input enters

The following passages were checked for scope. Szeftel's series constructs a parametrix for the vacuum setting. Some analytic lemmas take abstract phase hypotheses. Write down which ones survive the graph phase correction.

| Link | Passage | Question to resolve on a short time interval |
|---|---|---|
| [sz1](https://arxiv.org/pdf/1204.1768v1#page=12) | Theorems 2.4–2.6 | How is the initial optical function chosen and how many angular derivatives are available? |
| [sz2](https://arxiv.org/pdf/1204.1769v1#page=11) | Theorems 2.8, 2.10, (2.48)–(2.49) | Can the initial Fourier integral operators be bounded and the two half-wave data recovered uniformly after each restart? |
| [sz3](https://arxiv.org/pdf/1204.1770v1#page=16) | Theorem 2.18, (2.66)–(2.71) | Where does the proof require no caustics and uniform expansion? Compare [krs, Remark 2.12](https://arxiv.org/pdf/1204.1767v3#page=15). |
| [sz4](https://arxiv.org/pdf/1204.1771v1#page=17) | §2.9, Theorem 2.15 | Which assumptions on the error symbol $b^{-1}\operatorname{tr}\chi$ must be replaced? An approximate eikonal adds a second-order frequency factor. |
| [szsharp](https://arxiv.org/pdf/1301.0112v1#page=6) | §§2.3–2.5, (2.15)–(2.17), Theorem 2.7, Proposition 3.1 | Check angular separation and coordinates. The estimate localizes the input and assumes finite spatial exponent. Passing to a graph-coordinate output projection, a forced solution, or an infinite spatial exponent needs another argument. |

## Further reading

These entries were checked for bibliographic identity and topic only.

- [st](https://annals.math.princeton.edu/2005/162-1/p05) · Smith–Tataru on rough quasilinear waves. Compare the hypotheses with AIT §10 before rescaling.
- [krlp](https://arxiv.org/pdf/math/0309463v1) · Geometric Littlewood–Paley theory on two-dimensional sections. Distinguish this from spatial dyadic localization on a three-dimensional slice.
- [krtrace](https://arxiv.org/pdf/math/0309459v1) · Sharp null trace and product estimates with their extra transport structure.
- [krinj](https://arxiv.org/pdf/math/0603010v1) · Point-cone injectivity in vacuum. Separate conjugacy, intersection of generators and regularity of a chosen foliation.
