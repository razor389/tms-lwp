"""Make a local typeset copy of a working note. Inputs are never modified."""
from pathlib import Path
import argparse
import html
import re
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "tools"))
from check_manuscript import embedded_css, render_formulas

NOTES = {
    "D01": (
    "Short-time estimates for timelike minimal graphs in two space dimensions",
    "Short-time estimates",
    ["notes/notation.md", "work/D01-waves.md", "work/D01-forms.md", "work/D01-graph.md"],
    "For a smooth graph in harmonic coordinates we derive a short-time estimate for "
    "one-forms. We apply it to the second fundamental form to estimate the slope in "
    "a spacetime norm. The argument assumes a small Sobolev bound for the slope on "
    "the whole interval. Propagation from initial data and local well-posedness remain "
    "open. Equation numbers are local to each part."
    ),
    "D02": (
    "Propagation of regularity for smooth timelike minimal graphs in two space dimensions",
    "Propagation of regularity",
    ["work/D02-01.md", "notes/notation.md"],
    "We derive a priori bounds from the data on either time face, assuming the "
    "short-interval estimates in D01. Keeping the individual frequency sizes in "
    "the energy argument gives a square sum at height order 7/3. We then obtain "
    "a common lifespan for smooth data small in the slope norm. Stability and "
    "well-posedness for rough data remain open. The conventions are collected at the end."
    ),
    "D03": (
    "Stability and the Cauchy problem near an affine timelike graph in two space dimensions",
    "Stability near an affine graph",
    ["work/D03-scalar.md", "work/D03-stability.md", "work/D03-flow.md", "notes/notation.md"],
    "Assuming the short interval estimates of D01 and the propagation result of D02, "
    "we derive stability at half a derivative. We construct the flow for perturbations "
    "of a fixed plane with small slope of Sobolev order 4/3. Part D03c gives the "
    "conditional statement at height orders from 7/3 through 19/8 and the uniqueness "
    "argument for distributional solutions in the stated class. General data remain "
    "open. Equation numbers are local to each part."
    ),
    "D04": (
    "The Cauchy problem for timelike minimal graphs in two space dimensions",
    "Local comparison and general data",
    ["work/D04-data.md", "work/D04-chart.md", "work/D04-cone.md",
     "work/D04-pairs.md", "notes/notation.md"],
    "We give the conditional general-data result first, in D04c. Its proof uses "
    "the small perturbation estimates of D01 through D03. The local comparison "
    "needed to join the graphs is proved in D04a and D04b. D04d gives stability "
    "at half a derivative for arbitrary pairs in a bounded family. The earlier "
    "estimates remain subject to verification. Equation numbers are local to each part."
    ),
    "D01-D04": (
    "Timelike minimal graphs in two space dimensions",
    "Timelike minimal graphs",
    ["work/D04-data.md", "notes/notation.md",
     "work/D01-waves.md", "work/D01-forms.md", "work/D01-graph.md",
     "work/D02-01.md", "work/D03-scalar.md", "work/D03-stability.md",
     "work/D03-flow.md", "work/D04-chart.md", "work/D04-cone.md", "work/D04-pairs.md"],
    "These working notes present a proposed local theory at height orders 7/3 "
    "through 19/8. The conditional theorem in D04c comes first. After the conventions, "
    "the estimates appear in order of dependence. D02 replaces the divergent sum "
    "at the end of D01c. D04a and D04b supply the local comparison used in D04c. "
    "D04d proves the estimate for differences. The argument awaits independent "
    "mathematical verification. Equation numbers are local to each part."
    ),
    "D05": (
    "Fixed-time estimates for the corrected phase in two space dimensions",
    "Fixed-time estimates",
    ["work/D05-weight.md", "work/D05-trace.md", "work/D05-pairs.md", "notes/notation.md"],
    "We revisit the fixed-time operator estimate D01a (9) at slope order 4/3. "
    "A positive frequency weight gives a local bound by comparison with a flat "
    "multiplier. We then recover the two signed columns at any trace time. "
    "Two calculations with separated frequencies provide independent checks. "
    "The estimates are conditional on the coarse phase bounds in D01a. "
    "Equation numbers are local to each part."
    ),
    "D06": (
    "The coarse eikonal for timelike graphs",
    "The differentiated eikonal",
    ["work/D06-graph.md", "work/D06-flow.md", "work/D06-correction.md",
     "work/D06-tests.md", "notes/notation.md"],
    "In two space dimensions we derive the phase bounds needed in D05 from a "
    "slope bound of Sobolev order 4/3 and two short interval bounds on a "
    "smooth solution. The full "
    "Hessian equation controls spatial and label derivatives at every fixed "
    "order. We check the sign of the correction and prove a sharp pointwise "
    "estimate for three time derivatives of the smoothed height. The angular "
    "and spacetime estimates remain separate. Equation numbers are local to each part."
    ),
    "D07": (
    "Angular length and the spacetime estimate",
    "Angular length and dispersion",
    ["work/D07-angle.md", "work/D07-labels.md", "work/D07-spacetime.md",
     "work/D07-determinant.md", "notes/notation.md"],
    "We prove the angular sublevel estimate for the corrected phase of a timelike "
    "graph in two space dimensions. Parts D07a and D07c give the spacetime bound "
    "on one short interval and a sharp flat packet test. Transport of the corrected "
    "labels in D07b extends the angular estimate to every positive width. D07d gives "
    "an independent argument on the coarse rays. Equation numbers are local to each part."
    ),
    "D08": (
    "Frames and chord averages on a timelike graph",
    "Frames and chord averages",
    ["work/D08-frame.md", "work/D08-chord.md", "work/D08-current.md",
     "work/D08-tests.md", "notes/notation.md"],
    "On a smooth timelike minimal graph in two space dimensions we bound the "
    "full covariant derivative of a frame built by successive tangent projections. "
    "We differentiate the projected chord in each endpoint and estimate the "
    "divergence and curl of the resulting averages. Localized solutions test the "
    "powers in the kernel and density bounds. Equation numbers are local to each part."
    ),
    "D09": (
    "Spatial recovery from a chord average on a timelike graph",
    "Spatial recovery",
    ["work/D09-disk.md", "work/D09-recovery.md", "work/D09-tilt.md",
     "work/D09-increments.md", "work/D09-tests.md", "work/D09-column.md", "work/D09-annulus.md",
     "notes/notation.md"],
    "We recover a spatial convolution of a one-form from a spacetime average "
    "on a smooth graph in two space dimensions. The frozen disk formula gives "
    "the exact matrix on the testing slice. We bound the error in terms of the "
    "tilt and apply the formula to increments of the second fundamental form. "
    "Homogeneous waves and columns of the second fundamental form on tilted "
    "graphs attain the leading error. Equation "
    "numbers are local to each part."
    ),
    "D10": (
    "One-form estimates and the distribution of observation times",
    "One-form estimates",
    ["work/D10-oneforms.md", "work/D10-profiles.md", "work/D10-comparison.md",
     "work/D10-sharpness.md", "work/D10-sets.md", "work/D10-sampling.md",
     "notes/notation.md"],
    "We prove a spatially projected estimate for divergence and curl on a given "
    "smooth timelike minimal graph in two space dimensions. We compare the form "
    "with a scalar wave at any trace on either half of a short interval. "
    "For a source measured throughout the interval, the optimal time weight "
    "depends on the largest observation mass in one wavelength. We distinguish "
    "observation on a disconnected set from charging the source only on that "
    "set. Equation numbers are local to each part."
    ),
    "D11": (
    "Energy at a time face and translations of the Codazzi source",
    "Energy and the Codazzi source",
    ["work/D11-energy.md", "work/D11-increments.md", "work/D11-translations.md",
     "work/D11-tests.md", "notes/notation.md"],
    "On a given smooth timelike minimal graph in two space dimensions, we "
    "estimate the energy of the columns of the second fundamental form and "
    "prove a commutator estimate in the frame. We give two proofs of the "
    "spacetime translation bound for their source. A tilted graph shows why "
    "the bound after summation can be stronger than the one at each cutoff. "
    "The estimates are conditional on a small slope norm throughout the interval. "
    "Equation numbers are local to each part."
    ),
    "D12": (
    "Thin averages and propagation of the second fundamental form",
    "Thin averages and propagation",
    ["work/D12-chord.md", "work/D12-averages.md", "work/D12-propagation.md",
     "work/D12-transfer.md", "work/D12-source.md", "work/D12-tests.md",
     "notes/notation.md"],
    "We propagate the square sum of the separate frequency energies from either "
    "time face of a given smooth timelike minimal graph in two space dimensions. "
    "We assume temporary control of the slope and an integrated norm. "
    "The first three parts give the proof. The remaining parts refine the "
    "dependence on the time thickness and test the estimates on smooth graphs. "
    "Equation numbers are local to each part."
    ),
    "D13": (
    "Dispersion from initial data on a timelike minimal graph",
    "Dispersion from initial data",
    ["work/D13-dispersion.md", "work/D13-recovery.md", "work/D13-count.md",
     "work/D13-profile.md", "work/D13-comparison.md", "work/D13-packets.md",
     "work/D13-measures.md", "notes/notation.md"],
    "On a given smooth graph in two space dimensions we bound the energy and "
    "the spacetime square sums by the initial slope norm. We obtain a sharp "
    "power of the time length on subintervals. A second proof uses a single "
    "averaging profile for each time direction. Smooth wave packets test the "
    "estimates, and a counting argument identifies the remaining question on "
    "longer intervals. Equation numbers are local to each part."
    ),
    "D14": (
    "A common lifespan and covariant energies for smooth timelike minimal graphs",
    "Smooth solutions and covariant energies",
    ["work/D14-energy.md", "work/D14-limit.md", "work/D14-covariant.md",
     "work/D14-tests.md", "notes/notation.md"],
    "In two space dimensions we construct smooth solutions near a plane on a "
    "common interval, assuming D13. Parts D14a–b use the coordinate energy. "
    "Commuting Codazzi in D14c gives a second proof with linear bounds at "
    "all higher integer orders. Equation numbers are local to each part."
    ),
    "D15": (
    "Scalar waves at order zero on a timelike minimal graph",
    "Scalar waves at order zero",
    ["work/D15-chord.md", "work/D15-disk.md", "work/D15-average.md",
     "work/D15-sharpness.md", "notes/notation.md"],
    "On a given smooth graph in two space dimensions we use D10 to prove an "
    "order zero estimate with optimal dependence on forcing and observation "
    "times. Equation numbers are local to each part."
    ),
    "D16": (
    "Scalar waves at half a derivative on a timelike minimal graph",
    "Scalar waves at half a derivative",
    ["work/D16-energy.md", "work/D16-blocks.md", "work/D16-retarded.md",
     "work/D16-completion.md", "work/D16-tests.md", "work/D16-trace.md",
     "notes/notation.md"],
    "On a given smooth graph in two space dimensions we prove free and forced "
    "bounds with sharp powers of the time length. We also recover the canonical "
    "trace from the height. Equation numbers are local to each part."
    ),
    "D17": (
    "The Jacobi equation on a timelike minimal graph",
    "The Jacobi equation",
    ["work/D17-geometry.md", "work/D17-traces.md", "work/D17-potential.md",
     "work/D17-solution.md", "work/D17-sharpness.md", "work/D17-products.md",
     "work/D17-orders.md", "notes/notation.md"],
    "We compare a normal variation with the free scalar wave on the same smooth "
    "graph in two space dimensions. Crossing null directions give sharp powers "
    "of the interval length. Equation numbers are local to each part."
    ),
    "D18": (
    "Stability of two smooth timelike minimal graphs",
    "Stability of two smooth graphs",
    ["work/D18-segment.md", "work/D18-derivative.md", "work/D18-vertical.md",
     "work/D18-sharpness.md", "work/D18-frequency.md", "work/D18-endpoints.md",
     "work/D18-limits.md", "notes/notation.md"],
    "We prove stability estimates with sharp powers of the interval length "
    "in a fixed harmonic chart. At the regularity of the graph we exhibit "
    "a failure of uniform continuity and differentiability. Equation numbers "
    "are local to each part."
    ),
    "D19": (
    "Convergence and continuous dependence for timelike minimal graphs",
    "Convergence and continuous dependence",
    ["work/D19-construction.md", "work/D19-momentum.md", "work/D19-orders.md",
     "work/D19-summation.md", "work/D19-geometry.md", "work/D19-dependence.md",
     "notes/notation.md"],
    "In two space dimensions we construct the limit of smooth solutions "
    "in a fixed harmonic chart. We estimate the velocity from the momentum "
    "and describe continuity at smooth and rough data. Equation numbers "
    "are local to each part."
    ),
    "D20": (
    "Uniqueness of distributional timelike minimal graphs",
    "Uniqueness in a fixed chart",
    ["work/D20-uniqueness.md", "work/D20-defect.md", "work/D20-comparison.md",
     "work/D20-residual.md", "work/D20-orders.md", "work/D20-sharpness.md",
     "work/D20-direct.md", "notes/notation.md"],
    "We compare a distributional solution in two space dimensions with "
    "smooth solutions restarted from its spatial truncations. We also "
    "give a stability estimate with a source and sharp bounds for the "
    "truncation error. Equation numbers are local to each part."
    ),
    "D21": (
    "The domain of dependence of a timelike minimal graph",
    "The domain of dependence",
    ["work/D21-flux.md", "work/D21-chart.md", "work/D21-traces.md",
     "work/D21-restart.md", "work/D21-domain.md", "work/D21-contact.md",
     "notes/notation.md"],
    "We compare two distributional graphs in two space dimensions "
    "along the causal curves of the first graph. The second graph may "
    "lose strict timelikeness. An explicit example reaches the null "
    "condition at bounded Sobolev norm. Equation numbers are local to each part."
    ),
    "D34-tests": (
    "The lower band edge in the scalar comparison",
    "Low frequencies on a tilted graph",
    ["work/D34-tests.md"],
    "Supplement to Section 18 of the two-dimensional manuscript. "
    "A smooth graph over a tilted plane produces a nonzero spatial mean "
    "in the averaged trace, even for data with zero spatial curl. "
    "We test the size of the transverse part, the two powers in the "
    "band inverse and the cost of matching both scalar data exactly.",
    ),
    "D33-tests": (
    "The choice of density in a projected chord average",
    "The density at the center",
    ["work/D33-tests.md"],
    "Supplement to Section 17 of the two-dimensional manuscript. "
    "On smooth graphs near a tilted plane we test the error made by "
    "freezing the full volume density at the center of a spatial "
    "projection. The square sum fails even on one cell at one scale.",
    ),
    "D30-tests": (
    "Pointwise bounds for the commutator of a chord average",
    "The two ends of a chord average",
    ["work/D30-tests.md"],
    "Supplement to Section 14 of the two-dimensional manuscript. "
    "Smooth exact graphs on tilted planes separate the input and output "
    "connection terms in divergence and curl. The examples test pointwise "
    "kernel estimates. Sharpness after integration remains open.",
    ),
    "D25-orders": (
    "The sharp derivative count for a paired oscillatory integral in two dimensions",
    "Derivatives of paired amplitudes",
    ["work/D25-orders.md"],
    "Supplement to the fixed-time lemma in the two-dimensional manuscript. "
    "Five derivatives of a general paired amplitude give a uniform estimate. "
    "Four give a logarithmic loss, already necessary on the flat plane.",
    ),
    "D24": (
    "Local well-posedness for timelike minimal graphs in two space dimensions",
    "A guide to the endpoint argument",
    ["work/D24-theorem.md", "work/D24-waves.md", "work/D24-bootstrap.md",
     "work/D24-variation.md", "work/D24-limit.md", "work/D24-physical.md",
     "notes/notation.md"],
    "A proof guide for the proposed result at height order 7/3. "
    "We trace the constants from smooth graphs through the limit, "
    "comparison with distributional solutions and stability for general data. "
    "References by part point to the detailed calculations in D05–D23. "
    "Equation numbers are local to each part.",
    ),
    "D23": (
    "Stability of timelike minimal graphs for general data in two space dimensions",
    "Stability for general data",
    ["work/D23-stability.md", "work/D23-blocks.md", "work/D23-mixed.md",
     "work/D23-forms.md", "work/D23-endpoints.md", "work/D23-cones.md",
     "work/D23-momentum.md", "notes/notation.md"],
    "Under the preceding fixed-plane estimates we compare arbitrary "
    "physical data, including on shrinking balls. We give sharp powers "
    "for the two mixed norms and use the momentum equation to remove "
    "the scale from the trace bound. Equation numbers are local to each part."
    ),
    "D22": (
    "The Cauchy problem for timelike minimal graphs in two space dimensions",
    "The physical Cauchy problem",
    ["work/D22-data.md", "work/D22-assembly.md", "work/D22-lifespan.md",
     "work/D22-scales.md", "work/D22-bounds.md", "work/D22-increments.md",
     "work/D22-reference.md", "notes/notation.md"],
    "Assuming the estimates near one plane, we construct the solution "
    "for general timelike data. We determine the uniform lifespan power "
    "for a range of slope bounds and estimate the change of the slope "
    "in physical coordinates. Equation numbers are local to each part."
    ),
}

STYLE = """
*{box-sizing:border-box}body{margin:0;background:#f5f4ef;color:#181915}
main{max-width:53rem;margin:auto;padding:3rem 3.3rem 5rem;background:white}
body{font:18px/1.54 'Times New Roman',serif}header{text-align:center;margin:1rem auto 2rem}
h1{font-size:1.48em;line-height:1.22;text-align:center;margin:1.5em 0 .9em}
h2{font-size:1.13em;margin:1.4em 0 .55em}p{margin:.46em 0;text-align:justify;orphans:3;widows:3}
header p{font-size:.95em;max-width:35em;margin:1em auto}header h1{font-size:1.62em}
small,nav{font-size:.83em;color:#34483e;letter-spacing:.045em}
nav a{display:block;margin:.35em;color:#124242}hr{width:24%;margin:2em auto;border:0;border-top:1px solid #777}
.katex{font-size:1.03em}.katex-display{margin:0}.eq{margin:.82em 0;break-inside:avoid;overflow-x:auto;overflow-y:hidden;padding:.24em 0}
h1,h2{break-after:avoid}pre{white-space:pre-wrap;font-size:11px}details{margin-top:3rem}
@media(max-width:700px){main{padding:.8em}body{font-size:16px}p{text-align:left}}
@page{size:letter;margin:0.85in 0.86in 0.83in}
@media print{main{padding:0;max-width:none}body{background:#fff;font-size:11.5pt;line-height:1.35}
nav,details,hr{display:none}.eq{margin:.53em 0;overflow:visible}h1{margin-top:.5em}section+section{break-before:page}
header{margin:0 auto 2em}header p{font-size:.95em}}
"""
FIT = """
function fit(){
  for (const d of document.querySelectorAll(".eq")){
    d.style.fontSize="100%";
    let pct=100;
    while(d.scrollWidth > d.clientWidth+1 && pct>65){pct--; d.style.fontSize=pct+"%";}
  }
}
document.fonts.ready.then(fit);window.addEventListener('resize',fit);
"""
TEX = r"""
\documentclass[11pt,letterpaper,reqno]{amsart}
\usepackage[T1]{fontenc}
\usepackage[margin=1in]{geometry}
\usepackage{../../tex/krs}
\usepackage{graphicx}
\usepackage[hidelinks]{hyperref}
\newsavebox{\mathbox}
\newcommand{\fitmath}[2]{\sbox{\mathbox}{$\displaystyle #1$}%
  \par\medskip\noindent\makebox[\linewidth][c]{%
  \ifdim\wd\mathbox>.91\linewidth\resizebox{.91\linewidth}{!}{\usebox{\mathbox}}%
  \else\usebox{\mathbox}\fi}\llap{#2}\par\medskip}
\emergencystretch=2em
\begin{document}
"""
def textext(s):
    s = re.sub(r"([#&%_{}])", r"\\\1", s)
    return s.replace("§", r"\S{}").replace("·", r"$\cdot$").replace("–","--").replace("’","'")

def build(katex, note):
    title_full, running, parts, abstract = NOTES[note]
    out = ROOT / "review"
    date = "23 December 2026" if note in ("D18", "D19", "D20", "D21", "D22", "D23", "D24", "D25-orders", "D30-tests", "D33-tests", "D34-tests") else "22 December 2026"
    out.mkdir(exist_ok=True)
    items, pages, links = [], [], []
    tex = [TEX, r"\title["+running+"]{"+title_full+"}",
           r"\date{"+date+". Research note "+note+".}",
           r"\begin{abstract}"+abstract+r"\end{abstract}", r"\maketitle"]

    def math(s, display):
        items.append((s.strip(), display))
        return f"@@F{len(items)-1}@@"

    def paragraph(s):
        fields = re.split(r"(\$[^$]*\$)", s)
        hs, ts = [], []
        for f in fields:
            if f.startswith("$"):
                hs.append(math(f[1:-1], False))
                ts.append(f)
            else:
                hs.append(re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(f)))
                ts.append(re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", textext(f)))
        if len(fields)%2 == 0 or s.count("$") % 2:
            raise ValueError(s)
        line = re.sub(r"(@@F\d+@@)([,.)])", r"\1&#8288;\2", "".join(hs))
        pages.append("<p>"+line+"</p>")
        tex.append("".join(ts)+"\n")

    for idx, name in enumerate(parts):
        src = (ROOT / name).read_text(encoding="utf8")
        title, body = src.split("\n",1)
        title = title.removeprefix("# ")
        body = re.sub(r"^2[23] December 2026 .*?$", "", body, flags=re.M)
        body = re.sub(r"\[([^\]]+)\]\([^)]*\.md\)", r"\1", body)
        body = body.replace("the parent optics calculation","the three-dimensional optics calculation")
        links.append(f'<a href="#p{idx}">{html.escape(title)}</a>')
        pages.append(f'<section id="p{idx}"><h1>{html.escape(title)}</h1>')
        if idx:
            tex.append(r"\clearpage")
        tex.append(r"\section*{"+textext(title)+"}")
        for i, block in enumerate(body.split("$$")):
            if i%2:
                pages.append('<div class="eq">'+math(block,True)+'</div>')
                match = re.search(r"\\tag\{(\d+)\}",block)
                tag = "("+match[1]+")" if match else ""
                code = re.sub(r"\\tag\{\d+\}","",block).strip()
                tex.append(r"\fitmath{"+code+"}{"+tag+"}")
            else:
                for p in re.split(r"\n\s*\n", block.strip()):
                    if not p:
                        continue
                    p = " ".join(p.splitlines())
                    if p.startswith("## "):
                        pages.append("<h2>"+html.escape(p[3:])+"</h2>")
                        tex.append(r"\subsection*{"+textext(p[3:])+"}")
                    else:
                        paragraph(p)
        pages.append("</section>")
    tex.append(r"\end{document}")
    rendered = render_formulas(katex, items)
    content = re.sub(r"@@F(\d+)@@", lambda m: rendered[int(m[1])], "\n".join(pages))
    if note == "D34-tests":
        content = re.sub(r"<h2>(?=[2-8]\. )",
                         '<h2 style="break-before:page">', content)
    if note == "D33-tests":
        for heading in ("4. A fixed input and the value at the origin",
                        "5. What the example separates"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D30-tests":
        heading = "Exact check at the horizontal plane"
        content = content.replace(f"<h2>{heading}</h2>",
                                  f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D10":
        # Keep the absorption, packet test and list of norms on their own pages.
        for heading in ("5. The order of choices", "3. A flat packet in the two time regimes", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D11":
        for heading in ("4. The current and the low frequencies", "2. Two estimates at each cutoff",
                        "4. The retained rows", "5. Changing the final level", "2. The commutator gain",
                        "5. The surviving Lorentz boost", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D12":
        for heading in ("3. Differentiation in the full frame", "4. Coverage of a thin profile",
                        "2. The masses and the spatial comparison",
                        "3. Comparison with the flat first order system",
                        "4. Transfer at the midpoint by equality of norms",
                        "2. The window factor and the pointwise kernel loss",
                        "3. The size of the midpoint error", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D13":
        for heading in ("3. Spatial products at the output scale",
                        "2. Variation of the projected input",
                        "2. The trace for the fixed time profile",
                        "2. Existence for the packet",
                        "3. Returning to physical frequencies",
                        "2. Optimality for the numerical inequalities",
                        "3. Repeated concentrations", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D14":
        for heading in ("2. The solved system", "4. Reconstruction and restart",
                        "2. A slice estimate for the cubic terms", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D15":
        for heading in ("3. The fixed one-form", "4. Output estimates used in both proofs",
                        "2. The scalar identity at a face", "3. Fixed profiles before projection",
                        "2. Comparing two averages at the spatial output",
                        "3. Eliminating the time derivative",
                        "4. Separated pulses and the source powers",
                        "5. The two time regimes on the plane", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D16":
        for heading in ("2. The momentum and the shift",
                        "3. Smooth propagation with fixed coefficients", "4. Two uniform orders",
                        "2. One output and both energy orders",
                        "3. Input blocks and exact exponents",
                        "2. An oriented time integral", "3. Summation and time powers",
                        "2. Zero traces and a source", "2. A pairing before there is a trace",
                        "3. Identification with the original height",
                        "4. Consequences and limitations", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note == "D17":
        for heading in ("2. The density in the linearization", "3. The signed potential",
                        "4. Sign checks", "2. Uniform multipliers",
                        "3. Pairing, including the time orientation", "2. Two spacetime pairs",
                        "3. A bound up to slope order three halves",
                        "2. Smooth solutions and absorption", "3. Completion and the uniqueness class",
                        "2. The leading signed term", "3. The actual difference from free evolution",
                        "4. Scaling back to the short interval",
                        "5. Consequences for the source estimates",
                        "2. Concentration at one frequency", "2. One projected source",
                        "3. Time restriction and the two frequency ranges",
                        "4. The potential between two blocks",
                        "5. Summation, trace maps and completion", "Norms"):
            content = content.replace(f"<h2>{heading}</h2>",
                                      f'<h2 style="break-before:page">{heading}</h2>')
    if note in ("D18", "D19", "D20", "D21", "D22", "D23", "D24"):
        content = re.sub(r"<h2>(?=[2-9]\. |Norms</h2>)",
                         '<h2 style="break-before:page">', content)
    extra_style = "header h1{text-wrap:balance}" if note in ("D12", "D13", "D14", "D15", "D16", "D17", "D18", "D19", "D20", "D21", "D22", "D23", "D24") else ""
    license_text = html.escape((katex/"LICENSE").read_text(encoding="utf8"))
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title_full}</title><style>{embedded_css(katex)}{STYLE}{extra_style}</style></head>
<body><main><header><small>RESEARCH NOTE {note} &nbsp; · &nbsp; {date.upper()}</small>
<h1>{title_full}</h1><p>{abstract}</p><nav>{''.join(links)}</nav></header><hr>
{content}<details><summary>KaTeX license</summary><pre>{license_text}</pre></details></main>
<script>{FIT}</script></body></html>"""
    (out/f"{note}.html").write_text(doc,encoding="utf8")
    (out/f"{note}.tex").write_text("\n".join(tex),encoding="utf8")
    print(f"Rendered {len(items)} formulas from {len(parts)} files in {out}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("katex",type=Path)
    parser.add_argument("--note", choices=NOTES, default="D01")
    args = parser.parse_args()
    build(args.katex.resolve(), args.note)
