# Local well-posedness for timelike minimal graphs in two space dimensions

[Read the paper](review/endpoint.pdf) · [Offline HTML](review/endpoint.html) · [TeX](tex/endpoint.tex) · [Dependency map](DEPENDENCIES.md) · [Supplementary notes](supplements/README.md)

[Portable review package](review/endpoint-review.zip) · [Review of the assembled proof](verification/P11.md) · [Source audit](verification/P12.md)

The 49-page verification draft treats the case $s=7/3$ of
[D70, Theorem 1.1](../review/D70.pdf#page=4). It gives a
self-contained argument for the ordinary Cauchy problem in
physical graph coordinates. The theorem includes both time
directions, the quantitative lifespan, a timelike margin,
continuity in the data topology and local comparison allowing
possible contact. The independent derivation and referee
passes are complete for the stated inputs. Expert review is
pending.

## Reading the proof

1. [Statement and strategy, pp. 2–4](review/endpoint.pdf#page=2).
   The two local assertions isolate the reduction for general data.
2. [The slope estimate, pp. 8–12](review/endpoint.pdf#page=8).
   Proposition 5.1 states the energy and integrated recovery bounds
   that suffice. The interval count explains the exponent.
3. [One-forms and scalar waves, pp. 12–29](review/endpoint.pdf#page=12).
   The short interval bound uses no prior control of the dyadic
   energy sequence. [P07](verification/P07.md) and [P10](verification/P10.md)
   record its two parts. [P13](verification/P13.md) gives an independent
   reading of the expanded source.
4. [Codazzi and recovery, pp. 29–36](review/endpoint.pdf#page=29).
   Equations (10.7), (11.2) and (11.9) are useful checkpoints.
   See [P08](verification/P08.md) and [P09](verification/P09-review.md).
5. [Rough data, pp. 36–49](review/endpoint.pdf#page=36).
   Linearized energy and a higher estimate give continuity.
   Traces and restart yield the comparison assertion of §1.

The [state](../STATE.md) governs the next review. The
[supplement](review/supplement.pdf) is independent of the proof.

## Rebuilding

The [paper PDF](review/endpoint.pdf) and [supplementary PDF](review/supplement.pdf)
are print versions of the offline readers.
The source is an amsart document using the shared KRS macros.
A native TeX build from the tex directory would use endpoint.tex.
The expanded TeX snapshots live beside their PDFs. The supplement
is generated from the three Markdown notes under supplements/.

From the repository root, with the local tools used for D70,
the following PowerShell commands rebuild the review files
and check the result.

```powershell
$env:PYTHONUTF8 = '1'
python -B tms-2d/paper/tools/build.py --katex "$HOME\projects\terminal-companion\node_modules\katex"
node tms-2d/paper/tools/print.cjs "$HOME\projects\terminal-companion\node_modules\playwright-core" "$HOME\AppData\Local\ms-playwright\chromium_headless_shell-1243\chrome-headless-shell-win64\chrome-headless-shell.exe"
node tms-2d/paper/tools/print.cjs "$HOME\projects\terminal-companion\node_modules\playwright-core" "$HOME\AppData\Local\ms-playwright\chromium_headless_shell-1243\chrome-headless-shell-win64\chrome-headless-shell.exe" --supplement
python -B tms-2d/paper/tools/build.py --package
python -B tms-2d/paper/tools/build.py
python -B tms-2d/tools/check.py
python -B tools/check.py
```

The paper builder writes only in paper/review. It reads the
shared parser and macros. The research builder and all its
outputs stay separate. Structural checks cover delimiters,
references, formulas and PDF destinations. Mathematical review
is recorded separately.

The portable package puts krs.sty beside the expanded
sources. Extract it into a single directory for a native
amsart build. The supplied PDFs come from the offline readers.
The native TeX output has not been checked. Running the paper
builder without flags verifies the stored files without writing.
