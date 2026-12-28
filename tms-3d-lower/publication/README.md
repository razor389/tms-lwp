# Reading and building the unified paper

[Master source](main.tex) · [Offline draft](../review/2026-12-27-publication-18.html) · [Scope and progress](../notes/publication.md) · [Provenance](../notes/publication-provenance.md)

All 19 sections are integrated for internal mathematical review. The [global audit](../work/L59-06-result.md) is recorded. The [skeptical reading, verification of seven sources and editorial pass](../work/L60-10-result.md) are complete. Native typesetting remains outstanding. Only the TeX inputs named by the master belong to the article. The master resolves the shared [notation package](../../tex/krs.sty) on its input path. No standalone proof module is imported. The reference list is in [references.tex](references.tex). The author field is intentionally empty pending author information.

## Local specialist copy

[Reading guide](../review/2026-12-27-specialist-guide.md) · [Final archive](../review/2026-12-27-specialist-final.zip) · [Review record](../work/L61-03-result.md)

The archive contains the reviewed sources, a byte copy of the shared style, a MathML article with the source link relative to the package, the guide and a SHA-256 manifest. Check it from the subproject root with `python -B tools/specialist.py`. After extracting the entire archive, the build directory is `source/paper/`. The local source directory here also uses the same relative style path. Do not distribute the package without separate authorization.

## Native build

When a native TeX installation is available, run the following from this directory and repeat until references and contents settle.

~~~powershell
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
Select-String -Path main.log -Pattern 'Warning|Undefined|Overfull|Underfull|Rerun|Missing character'
~~~

No native TeX engine was found on 27 December 2026. No PDF or layout check is recorded. Inspect the log and all pages for title metadata, equation numbering, hyperlink and reference resolution, long alignments and tags, fonts, line and page breaks, widows, orphan headings, margins, table of contents and bibliography. Record the engine and edition digest when checking a build. No software installation or external upload is needed for the offline path.

### Building an archived edition

The source archives are one directory deeper than the live manuscript. In an archive the master's relative search path `../../tex/` reaches the subproject's module directory. The shared `krs.sty` is in `../../../tex/`. The local checker compares all live TeX inputs with the current final archive and verifies the shared style. For edition 18 use the live build above while these checks match.

To reproduce an older copy without touching the archive, copy its TeX inputs and `sections/` into a new, empty directory directly under `tms-3d-lower/`. Run the same commands from that copy with the reviewed style version in the shared location. This restores the relative path used by the live master. Check the style digest against the review record first. The native build remains untested here.

## Local offline review

Run from tms-3d-lower. The first command locates the existing KaTeX module. If it moves, pass the absolute path of another existing local KaTeX ESM build.

~~~powershell
$f=Get-Item -Path "$env:LOCALAPPDATA/Programs/Microsoft VS Code/*/resources/app/extensions/mermaid-markdown-features/webview-out/katex-*.js"
node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON tools/preview_publication.mjs $f.FullName 2026-12-27-publication-18
python -B tools/check.py
~~~

For a new edition give the renderer a new date and sequence number and advance the review path in the check and current guides. Retain prior reviewed copies and pin the bytes used for review. The preview renders the supported subset of the source as self-contained HTML with MathML. The checker compares the TeX annotation of every formula to the source in order. The preview has no TeX pagination and cannot certify typography or proof correctness.
