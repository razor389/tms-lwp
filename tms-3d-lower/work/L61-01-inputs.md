# L61 · Reader inputs and verification

27 December 2026 · [Assignment](L61.md) · [Review guide](../review/2026-12-27-specialist-guide.md) · [Build instructions](../publication/README.md)

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Edition 18](L60-10-result.md) | full disposition | B2F7AF2785F9 |
| [Master](../review/2026-12-27-publication-18-final/main.tex) | driver | 49AAF1492E3A |
| [Shared notation](../../tex/krs.sty) | copy into archive only | 96D39B73944D |
| [Guide](../review/2026-12-27-specialist-guide.md) | reading order | F56C9642524B |
| [Offline copy](../review/2026-12-27-publication-18.html) | MathML | F2B72932F2A1 |
| [Builder](../tools/specialist.py) | construction and verification | F0414BB31452 |

## Reader boundaries

The [complete proof](../review/2026-12-27-publication-18-final/main.tex) is the only source of mathematical claims in the local reader package. The [internal map](../notes/publication.md), [provenance](../notes/publication-provenance.md) and [review dispositions](L60-10-result.md) stay separate from the distributable files. The blank author field remains. No external distribution has been made.

The guide directs the reader to six checks. In particular the statement quantified over all local competitors in physical coordinates uses Lemma 3, Lemma 42, Proposition 43, Proposition 44 and only then patching in Proposition 47. Check (17.14) first on a negative increment with the collar, then test (17.16) through equality of the first-exit threshold. The exponent choice in [L60-08](L60-08-integration.md) leaves strict slack. For existence on a common interval the controlling regularity is the lower order in (1.4), including on every restart for persistence. These distinctions are needed to test both the estimate and its stated solution class.

## Byte and layout checks

Reconstruct the article by order of inputs with LF line endings. Compare the digest to the [last amendment audit](L60-09c-final.md) and every raw file to its final snapshot. A second copy of the unmodified shared notation package in the ZIP preserves the two-level lookup from the master. The local checker verifies the master inputs, formula order and MathML annotations, theorem and equation numbers, bibliography coverage, links, section inventory and each version boundary. The package check verifies the 26 payloads and the manifest, including the source link in the packaged HTML.

There is no native TeX engine on PATH or at the checked standard Windows locations for TeX Live, MiKTeX, TinyTeX and Tectonic. The local MathML workflow was available. Of 491 displays, 297 are numbered. For inspection triage only, a rough symbol count on numbered MathML displays adds row entries, takes the maximum row of a table and maximum part of a fraction, omits annotations and discounts scripts by 0.65. The first displays to inspect by this proxy are (17.5), (11.4), (7.10), (14.18), (18.5) and (8.5). Font metrics, spacing, delimiter sizes and tags are absent from that proxy. It gives no overflow verdict. Check unnumbered displays and inline material as well.

**Unverified.** Native compilation, font coverage, log warnings, link boxes, tags, overflow, widows, orphan headings, page and proof breaks, contents, title metadata and bibliography pagination require an engine and page inspection. Static MathML checks cannot determine exact browser appearance. The print proof remains outstanding. Do not modify or overwrite the final archive on a later build.
