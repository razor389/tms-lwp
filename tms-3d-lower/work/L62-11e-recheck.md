# L62-11e · Specialist guide and archive recheck

28 December 2026

**Verdict.** The guide addresses both points in [the independent draft audit](L62-11d-package.md). The specialist archive preserves both articles. The full SHA256 of the tested archive is

~~~
DB3337C9D5312000ADF57216A9031CB66749E2694E82F13E68B3F8EACB6733EC
~~~

| Whole file | Raw SHA256 prefix | Locator |
|---|---|---|
| [Specialist archive](../review/2026-12-28-endpoint-specialist.zip) | DB3337C9D531 | 518658 bytes, 40 members |
| [Audited draft](../review/2026-12-28-endpoint-draft.zip) | ED2254CECDA3 | 517932 bytes, 40 members |
| [Specialist guide](../review/2026-12-28-endpoint-specialist-guide.md) | BC3E91155A88 | Lines 9–11, 15, 18, 23, 25–33 |
| [Draft guide](../review/2026-12-28-endpoint-guide.md) | 45AC4FA9A034 | Lines 5–19 |
| [Endpoint HTML](../review/2026-12-28-endpoint-03.html) | 0F4A5B01CD82 | (3.1), (5.1), (6.9), (6.11), (6.14), (7.2) |
| [Companion HTML](../review/2026-12-27-publication-18.html) | F2B72932F2A1 | §1.3, (6.17), (8.6), Proposition 26, (12.12), (14.2)–(14.3) |
| [Inputs](../review/2026-12-28-endpoint-03-final/sections/inputs.tex) | 30C246FC7B66 | Lines 51–78, 94–99 |
| [Grid](../review/2026-12-28-endpoint-03-final/sections/grid.tex) | C396C1FA378C | Lines 3–24 |
| [Optics](../review/2026-12-28-endpoint-03-final/sections/optics.tex) | 34679B5201A1 | Lines 18–25, 219, 307–313, 336–352, 480–488, 583–592 |
| [Comparison](../publication/sections/comparison.tex) | 19407752ACB0 | Lines 38–67 |

I compared the two archives in memory. The new ZIP passed the CRC check and all 40 paths are distinct even under case folding. The paths are unchanged. Only README.md and SHA256SUMS differ. Recomputing each of the 39 listed digests gave exact agreement and only the README.md entry changed. All 35 TeX files, the shared style and both HTML copies also match the working tree. Removing the archive directory prefix from the packaged guide links recovers the working guide byte for byte.

All 20 earlier links remain. Each of the 24 fragments among the 26 current links occurs once in its target. The six additions resolve to endpoint [(6.9)](../review/2026-12-28-endpoint-03.html#op:move) and companion [(12.12)](../review/2026-12-27-publication-18.html#eq:count-block), [(6.17)](../review/2026-12-27-publication-18.html#eq:average-current), [(8.6)](../review/2026-12-27-publication-18.html#eq:op-bounds), [Proposition 26](../review/2026-12-27-publication-18.html#prop:transfer) and [(14.2)](../review/2026-12-27-publication-18.html#eq:jac-size). The last gives the size parameter $\kappa$ and envelope bound in the Jacobi argument. The product estimate follows at [(14.3)](../review/2026-12-27-publication-18.html#eq:three). The guide correctly distinguishes [the length $a=\mu_j^{-1}$](../publication/sections/propagation.tex) at line 49 from [the frequency $a=2^l$](../review/2026-12-28-endpoint-03-final/sections/projections.tex) at line 13.

Guide line 15 now agrees with (3.1). On the exact smooth graph under (2.4), take a closed interval $K\subseteq J$ of positive length, either closed half $S$, and $j\ge1$. The smooth one-form extends through both faces with finite $\sup_S\|W(t)\|_2+\|(\mathbf D^\beta W_\beta,dW)\|_{L^1_S L^2_x}$, including all six curl components. Only the output $P_jW$ is projected. The lower test (5.1) uses $q_l$. For a retained cap the supremum at (6.11) is restricted to $B_{30}$ and the enlarged $20\alpha$ cap. The cutoff extension permits the global spatial operator bound (6.14). The launch time is common and $f_{C,\kappa}$ may depend on the retained pair. The two build directories and style path resolve after complete extraction. Native compilation, browser layout and mathematical certification remain outside this check.
