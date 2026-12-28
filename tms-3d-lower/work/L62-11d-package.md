# L62-11d · Independent reader package audit

28 December 2026

**Verdict.** The [draft archive](../review/2026-12-28-endpoint-draft.zip) supplies the two identified articles, their complete local source trees and working relative navigation. I found no stale section, missing local dependency or inconsistent equation number. A claim of literal HTML identity with the earlier specialist archive would fail at its footer. The difference is exactly the source link required by the two directory layouts. The checks below concern reader access and fidelity. The analytical proof, native typesetting and external assessment require separate review.

The full SHA256 of the draft is

~~~
ED2254CECDA3CE34029EC9682DECC3C14E6BFD36B44F03C24FC44CB90532390A
~~~

## Files tested

These are the first twelve uppercase hexadecimal digits of SHA256 on raw bytes. Rows for members without separate files link to the containing archive. Line numbers refer to the indicated copies.

| File | Raw prefix | Locator |
|---|---|---|
| [Reader package](../review/2026-12-28-endpoint-draft.zip) | ED2254CECDA3 | 40 members, 517932 bytes compressed archive |
| [Packaged guide](../review/2026-12-28-endpoint-draft.zip) | D27C26607C10 | README.md, lines 5–19 |
| [Packaged manifest](../review/2026-12-28-endpoint-draft.zip) | 4B0FA77413D3 | SHA256SUMS, lines 1–39 |
| [Local guide](../review/2026-12-28-endpoint-guide.md) | 45AC4FA9A034 | Lines 5–19, paths relative to review/ |
| [Shared style](../../tex/krs.sty) | 96D39B73944D | Lines 1–3, 28–31 |
| [Endpoint master](../review/2026-12-28-endpoint-03-final/main.tex) | 41EF62AA0385 | Lines 3–12, 39–50 |
| [Endpoint bibliography](../review/2026-12-28-endpoint-03-final/references.tex) | 27645618B067 | Lines 3–20, companion edition 18 at 3–5 |
| [Endpoint HTML](../review/2026-12-28-endpoint-03.html) | 0F4A5B01CD82 | Theorem 1, (3.1), (6.9), (7.2), footer line 2206 |
| [Strict master](../publication/main.tex) | 49AAF1492E3A | Lines 3–12, 41–63 |
| [Strict bibliography](../publication/references.tex) | 8A60E3F5EC12 | Lines 3–39 |
| [Strict HTML](../review/2026-12-27-publication-18.html) | F2B72932F2A1 | §§1–19, footer line 6325 |
| [Earlier specialist archive](../review/2026-12-27-specialist-final.zip) | 9F0F30C027E5 | 27 members |
| [Earlier packaged strict HTML](../review/2026-12-27-specialist-final.zip) | B86CA9A1A038 | 2026-12-27-publication-18.html, line 6325 |

I read each ZIP member in memory independently of the package builder. Both CRC tests passed. The names are unique even after case folding, with only ordinary files and no absolute or parent paths. For each archive I compared the multiset of checksum lines with the SHA256 and name of every member except the manifest itself. All 39 and 26 entries matched, respectively. A self-contained manifest checks consistency. The full digest above pins this particular archive.

The 12 endpoint TeX files and 23 strict TeX files agree byte for byte with their working directories and the [03](../review/2026-12-28-endpoint-03-final/main.tex) and [18](../review/2026-12-27-publication-18-final/main.tex) snapshots. Both HTML copies and the style agree with the repository. The strict source tree in the previous archive under `source/paper/` and its style also match byte for byte. Replacing the single previous HTML footer target `source/paper/main.tex` by `../publication/main.tex` gives exact equality of the two strict HTML byte strings. No change to the frozen archive is needed.

Both masters resolve `../../tex/krs.sty` from their own directories. Their inputs consume exactly the 10 and 21 section files in the listed order plus the respective bibliography. The strict 21 files produce 19 sections. Each bibliography uses local `\bibitem` entries. For the two expanded hashes I substituted the entire UTF-8 text of each input at its command, retaining terminal newlines, and used LF. This reproduces **A36768CF0620** and **CBE73A55E8C0** in the guide and footers.

## Navigation and equations

Removing the prefix `tms-3d-lower/review/` in the 20 packaged guide links recovers the local guide byte for byte. All 20 resolve, including 18 specific anchors. The endpoint footer connects to the strict reader copy. Both source links resolve. No script, external asset or MathML error element appeared. The three and seven external bibliography URLs agree with their TeX targets. I did not retrieve external documents or verify their claims.

| Independent count | Endpoint | Strict |
|---|---:|---:|
| Numbered equations | 73 | 297 |
| Numbered theorem, proposition and lemma environments | 10 | 50 |
| TeX labels excluding bibliography | 120 | 434 |
| Distinct HTML identifiers | 124 | 441 |
| Local fragment links | 255 | 873 |
| Formula annotations | 1606 | 4103 |

I reconstructed section and subsection numbers, reset equation numbers per section and advanced a single theorem counter across sections. All printed numbers matched their labels. Fragment targets and displayed references agree with the table of contents, references and citations, including the multiline citation in optics. All four and seven bibliography keys are used. The 39 citations to the companion point to its first bibliography entry. Their named results and numbered locations exist in edition 18. In particular the guide's displaced-ray display is [(6.9)](../review/2026-12-28-endpoint-03.html#op:move), [optics line 219](../review/2026-12-28-endpoint-03-final/sections/optics.tex).

In source order I took inline math, unnumbered displays and equation bodies, removed label commands and trimmed exterior whitespace. Each string matched the corresponding HTML-decoded TeX annotation exactly. This checks formula transport. Browser layout and the mathematical interpretation of each rendered glyph remain unchecked. No native TeX run was available.

## Suggested guide edits

1. At line 11, “the input on the upper band” can suggest frequency localization of the input. [Grid lines 11–24](../review/2026-12-28-endpoint-03-final/sections/grid.tex) put it on the output. A precise replacement is “On the given smooth graph, take any smooth one-form $W$ through both faces of $S$ with $\mathcal E_S(W)<\infty$. Only $P_jW$ on the left of (3.1) is projected.” This preserves all six curl components in [inputs lines 95–99](../review/2026-12-28-endpoint-03-final/sections/inputs.tex). For example adding a smooth low-frequency form supported strictly below the output annulus leaves $P_jW$ unchanged but can change the energy. The actual graph slope remains essential in [(5.1)](../review/2026-12-28-endpoint-03.html#eq:witness).
2. Tell the reader to extract the whole tree, open the HTML in a MathML-capable browser and invoke LaTeX from each master directory, keeping the shared style path intact. Give (6.9) its own anchor and mention the companion link at the foot of the article. The numbered citation links themselves lead to the bibliography. These are guide improvements. No article edit is needed for these findings.
