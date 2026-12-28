# L61-02 · Independent reader of the submitted specialist archive

27 December 2026

**One broken link prevents a clean standalone release.** At line 6325 of the archived HTML the footer's “Article source” uses `../publication/main.tex`. From the archive root this escapes the extracted tree. The only master is `source/paper/main.tex`. Point the packaged footer there and regenerate its entry in `SHA256SUMS`. The guide itself and the paper's internal links pass the checks below.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Submitted archive](../review/2026-12-27-specialist.zip) | Entire ZIP, including `source/paper/`, `tex/krs.sty` and `SHA256SUMS` | 3F2651835AD3 |
| [Guide](../review/2026-12-27-specialist-guide.md) | Identical to archived `README.md`, lines 4–25 | F56C9642524B |
| [HTML](../review/2026-12-27-publication-18.html) | Identical to the archived HTML, including the footer | F2B72932F2A1 |

The submitted ZIP has SHA-256 `3F2651835AD357ED5ED1DA01F71ABAE78F32ED617AA86D4C11F57582F8FA9E0E`. I read it in memory. The local guide and HTML above served only to establish byte identity. All textual and mathematical checks used the archive.

## Contents and navigation

- All 27 members are regular files with unique case-insensitive, relative paths. All CRCs pass. The manifest covers the other 26 members exactly and all SHA-256 digests match. The only contents are the guide, reader, manifest, shared style, master, bibliography and 21 section files. There are no research notes, review reports or build outputs.
- From `source/paper/` the 22 master inputs resolve exactly. The declared `\input@path` reaches `../../tex/krs.sty`. The author is empty. Braces and environments balance. Replacing each master `\input` by the bytes of its corresponding TeX file gives SHA-256 prefix `CBE73A55E8C0`, as printed in the reader.
- Counting in input order gives 19 sections, 68 subsections, 297 equations numbered by section and 50 statements on the common lemma counter. All 434 label numbers agree with the HTML. The 441 HTML IDs are unique. All 873 fragment links resolve, including 19 contents entries, 841 references in TeX order with matching numbers and 13 citations with matching locators to seven bibliography items. The seven outbound destinations agree with the TeX. All 24 guide links resolve, including the outline at §1.3. The unlinked Proposition 5, Lemma 20 and Proposition 25 are correctly numbered too.
- The HTML has inline CSS and MathML, no script or external asset dependency and balanced tags under a static parser. The 4,103 math annotations match the TeX expressions in order after whitespace normalization, including 491 displays. I also compared the prose in order after removing formatting, expanding references and counters, and normalizing whitespace, accents and dashes.

## Scope and six checkpoints

The guide's claim matches Theorem 1 in `sections/theorem.tex`, lines 51–101. For finite $s>8/3$, $a=s-1$, $r=\min(a,7/4)$, the common two-sided time uses $M,q_0,r$ and the fixed cutoff, with $M$ bounding the $H^r$ initial slope. The solution has $Q\ge3q_0/4$. The competing distributional solution needs the local uniform positive margin and local $L^\infty_\tau H^{5/3}_z$ slope up to included faces. The path norms, continuity, persistence and continuation references agree. The plane chart $t=n_p\tau$, $x=D_p(z+\beta_p\tau)$ preserves physical slices with shift.

1. Propositions 2, 5 and 13 use the full $\mathbf D e$ in the column curl and control separate time suprema before summation. In `propagation.tex`, lines 197–225, the integrated kernel is $\mathcal N_1-(\mathcal N_1/\mathcal N_0)\mathcal N_0=0$ in $\varrho\,dt'\,dx'$. The propagated envelope uses one chosen face and includes the ball.
2. The spacelike normal component $-a_qVh$ of an ambient null vector leaves tangent square $-a_q^2(Vh)^2$ in (1.8) and Lemma 20. Equation (8.16) uses $H_*^{1/2}H_*^{1/2}$. In §9 the two signs and smooth profile equal to one on the data band allow a fixed optical anchor and a separate trace time $s$. Equation (9.2) covers the full output. Proposition 25 retains $\lambda\sqrt{\log(1+\lambda d')}$ at two.
3. Proposition 26 projects the output of a general one-form. Equation (11.18) chooses the source count, band and smallness in that order. In §12, $3\gamma/7\le9/28$ permits the stated block interpolation. With $\rho=2r-3$ the excess power is $1/3-\rho=-2\Delta$. The sixth-order error $\Delta^{-3}d^{3\rho}e_{\rm in}^6$ is small for $e_{\rm in}\le c\sqrt\Delta$ and bounded by a constant times $d^\rho e_{\rm in}^2$ for $e_{\rm in}\le c\Delta^{3/4}$, $0<d\le1$. No unweighted existence claim at equality appears.
4. Lemma 35 constructs locally before §13 restarts on the exact graph. The Jacobi potential is the signed $\Theta_{\alpha\beta}\Theta^{\alpha\beta}$. The path errors sum to $O_{\rm pair}(N^{-1})$ over $N$ steps in §14. In `completion.tex`, lines 265–305, returns to $j=0$ have summable factor $2^{-(b-1)l}$, $b>1$, and observation tails use fixed $\Delta>0$.
5. The recovery cost is $2^{(8/3)(2j/3)}$. For $\theta=9/5$ the gaps above $16/9$ and below $11/6$ are $1/45$ and $1/30$. Thus (17.16) uses $a_*\log_2 C_4<1/30$ after fixing $C_4$. In `cones.tex`, lines 328–369, a collar at the fixed launch covers small negative increments. The expansion differentiates no family of extensions.
6. Proposition 47 and Lemma 48 distinguish single-cell smallness from square summation. The height bound retains $\|P_0\phi_0\|_2$. Section 19 fixes the limit planes for continuity and applies Lemma 50 along the original lower-order mesh, lines 245–252.

**Limits.** This checks the guide against the submitted manuscript and selected calculations. It does not certify the proof. I did not contact the bibliography sites, verify the cited literature or test browser rendering. No native TeX engine was on the search path. Compilation, warnings, pagination and overflow remain untested. The archive stayed local and unmodified.
