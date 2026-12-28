# The unweighted endpoint paper

[Article source](main.tex) · [Offline reading copy](../review/2026-12-28-endpoint-03.html) · [Reading guide](../review/2026-12-28-endpoint-specialist-guide.md) · [Paired archive](../review/2026-12-28-endpoint-specialist.zip)

28 December 2026 · Research draft A36768CF0620. The [section register and proof dependencies](../notes/endpoint.md) and [internal review record](../work/L62-12-result.md) are kept outside the paper and archive. Author information is left blank. No distribution has been authorized.

## Reading

Read [Theorem 1](../review/2026-12-28-endpoint-03.html#thm:main) and the [outline](../review/2026-12-28-endpoint-03.html#subsec:idea) first. This is a separate companion paper. Its reference [1] is the [27 December strict paper, edition 18](../review/2026-12-27-publication-18.html). The exact sources of both and the shared style are in the archive. The source governs if an offline rendering differs. The strict manuscript, scope and specialist package are unchanged.

## Available checks

From the tms-3d-lower directory run the following.

~~~powershell
python -B tools/check.py
python -B tools/endpoint.py
~~~

The latter checks all three reading versions, the paired ZIP, guide links, the expanded TeX and both papers against the dated trees. To reproduce the offline reading copy with the local KaTeX module used on this machine, run the following from the same directory.

~~~powershell
$module = Get-Item -Path "$env:LOCALAPPDATA/Programs/Microsoft VS Code/*/resources/app/extensions/mermaid-markdown-features/webview-out/katex-*.js"
node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON tools/preview_endpoint.mjs $module.FullName 2026-12-28-endpoint-03
python -B tools/endpoint.py
~~~

Keep new manuscript versions under fresh edition names. Preserve byte copies of the submitted, amended and edited texts. The archive builder refuses to overwrite an existing copy.

## Native build and remaining inspection

No native TeX engine was found on 28 December. In a complete extracted archive the build directories are tms-3d-lower/endpoint and tms-3d-lower/publication, exactly two levels below the directory containing tex/krs.sty. From the endpoint build directory, when available, use the following commands, repeating until references settle.

~~~powershell
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
Select-String -Path main.log -Pattern 'Warning|Undefined|Overfull|Underfull|Rerun|Missing character'
~~~

Check all 176 displays, including the 73 numbered ones. Inspect (4.13), (4.16), (8.5), (2.5), (4.12) and (2.1) first, then the unnumbered projection list in §2, trace and curl in §4, and the generator variation and two cases defining the error in §6. This ordering comes from a rough count of MathML symbols. Check the actual fonts, tags, margins, inline breaks, contents, hyperlinks, page breaks, proof endings, header information and bibliography in the PDF. No PDF or native layout verdict is included.
