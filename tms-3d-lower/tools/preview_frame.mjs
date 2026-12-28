// Offline review copies. Pass a local KaTeX ESM module and an optional note name.
// Only the environments used in these revisions are supported.
import {readFileSync, writeFileSync} from "node:fs"
import {pathToFileURL} from "node:url"
import {createHash} from "node:crypto"
const file = name => new URL("../" + name, import.meta.url)
const notes = new Map([
  ["frame", {card:"L13", hash:"B24472725A08", formulas:318, equations:18,
    links:[["lem:frame","Lemma 1"],["sec:frame-tests","Exact examples"]]}],
  ["source", {card:"L14", hash:"002E316EA05A", formulas:333, equations:22,
    links:[["lem:src-time","Two derivatives"],["lem:src-increments","Source estimates"],
           ["sec:src-test","Sharp powers"]]}],
  ["translations", {card:"L15", hash:"1738BD775796", formulas:258, equations:19,
    links:[["lem:tr-differences","Displacements"],["lem:tr-weights","Weighted estimates"],
           ["sec:tr-sharp","Sharpness"]]}],
  ["current", {card:"L16", date:"2026-12-25", hash:"726E074326D3", formulas:234, equations:21,
    links:[["lem:cur-trace","One finite trace"],["lem:cur-app","Graph estimates"],
           ["sec:cur-tests","Exact tests"]]}],
  ["reconstruction", {card:"L17", date:"2026-12-25", hash:"A3C6ECB7473C", formulas:436, equations:23,
    links:[["lem:rec","Reconstruction"],["sec:rec-sharp","Sharp gain"],
           ["sec:rec-edge","One fixed weight"],["sec:rec-source","Differentiated source"]]}],
  ["chords", {card:"L18", date:"2026-12-25", hash:"B8FFB05CA7B9", formulas:361, equations:27,
    links:[["lem:ch-chord","Projected chord"],["sec:ch-sharp","Exact test"],
           ["lem:ch-average","Averaged current"],["sec:ch-mean","Mean correction"]]}],
  ["propagation", {card:"L19", date:"2026-12-25", hash:"38C7D1A39BB5", formulas:313, equations:26,
    links:[["lem:pr-residual","Flat residual"],["lem:pr-match","Midpoint"],
           ["lem:pr-prop","Propagation"],["sec:pr-edge","Limiting weights"],
           ["sec:pr-next","Consequences"]]}],
  ["rays", {card:"L20", date:"2026-12-25", hash:"652A7846F055", formulas:326, equations:25,
    links:[["lem:ray-cut","Cutoff bounds"],["sec:ray-tilt","Time tilt"],
           ["lem:ray-family","Optical family"],["eq:ray-riccati","Hessian"],
           ["sec:ray-next","Wave row"]]}],
  ["fixedtime", {card:"L21", date:"2026-12-25", hash:"D1B68587F49D", formulas:347, equations:26,
    links:[["sec:ft-defect","Signed errors"],["lem:ft","Fixed-time bounds"],
           ["eq:ft-piola","Frequency divergence"],["eq:ft-modes","Cube pairs"],
           ["sec:ft-edge","Sharp edge"],["sec:ft-next","Next estimate"]]}],
  ["error", {card:"L22", date:"2026-12-25", hash:"8433DCA10741", formulas:370, equations:22,
    links:[["lem:err-rows","Cauchy rows"],["sec:err-edge","Both edges"],
           ["lem:err-wave","Wave error"],["eq:err-height","Height from the anchor"],
           ["sec:err-tests","Tilted example"],["sec:err-energy","Energy comparison"]]}],
  ["dispersion", {card:"L23", date:"2026-12-25", hash:"DB6E57711D97", formulas:332, equations:16,
    links:[["lem:disp-sub","Angular area"],["eq:disp-move","Choice of pole"],
           ["eq:disp-kernel","Paired kernel"],["lem:disp-obs","Observation measures"],
           ["sec:disp-plane","Plane test"],["eq:disp-real","Exact slopes"]]}],
  ["transfer", {card:"L24", date:"2026-12-25", hash:"CD946C94DD26", formulas:488, equations:30,
    links:[["eq:trf-goal","Two estimates"],["lem:trf-recovery","Recovery"],
           ["eq:trf-conservative","Time density"],["lem:trf-form","One-form transfer"],
           ["lem:trf-fields","Geometric fields"],["sec:trf-next","Tests and slope"]]}],
  ["counting", {card:"L25", date:"2026-12-25", hash:"4B6C648D4DDB", formulas:447, equations:29,
    links:[["lem:cnt-number","Crossings"],["lem:cnt-sum","Observation sum"],
           ["sec:cnt-finite","Time exponents"],["lem:cnt-trace","Either face"],
           ["lem:cnt-chain","Significant chains"],["sec:cnt-test","Sequence test"]]}],
  ["higher", {card:"L26", date:"2026-12-25", hash:"A0BFF4CCCF0C", formulas:428, equations:31,
    links:[["lem:hi-commute","Commutation"],["lem:hi-compare","One threshold"],
           ["lem:hi-current","Slice energy"],["lem:hi-project","Lower field"],
           ["lem:hi-sum","Mixed sources"],["sec:hi-tests","Exact tests"],
           ["sec:hi-next","Continuation"]]}],
  ["construction", {card:"L27", date:"2026-12-25", hash:"CF0679C22C1B", formulas:371, equations:28,
    links:[["lem:sm-flow","Cutoff flow"],["lem:sm-rates","Comparison"],
           ["lem:sm-exact","Smooth graph"],["sec:sm-tests","Tests"],
           ["lem:sm-common","Common interval"],["sec:sm-next","Next comparison"]]}],
  ["jacobi", {card:"L28", date:"2026-12-25", hash:"6EC8BB96984C", formulas:300, equations:19,
    links:[["lem:jac-product","Three factors"],["eq:jac-kernel","Summable kernel"],
           ["lem:jac-vertical","Vertical variations"],["lem:jac-energy","Forced energy"],
           ["sec:jac-tests","Sharpness"],["sec:jac-next","Comparison"]]}],
  ["comparison", {card:"L29", date:"2026-12-25", hash:"55FF8359763C", formulas:289, equations:25,
    links:[["lem:cmp-energy","Finite increments"],["lem:cmp-dual","Dual comparison"],
           ["eq:cmp-pair","Symplectic identity"],["lem:cmp-orders","Real orders"],
           ["sec:cmp-tests","Tests"],["sec:cmp-next","Localization"]]}],
  ["balls", {card:"L30", date:"2026-12-26", hash:"349BA2C1F077", formulas:261, equations:24,
    links:[["lem:ball-cone","Physical cones"],["eq:ball-side","Boundary sign"],
           ["lem:ball-ext","Height extension"],["lem:ball-uniform","Uniform estimate"],
           ["sec:ball-sharp","Sharp speed"],["sec:ball-next","Strong limits"]]}],
  ["completion", {card:"L31", date:"2026-12-26", hash:"7E3A111AEA50", formulas:283, equations:28,
    links:[["lem:lim-flow","Strong completion"],["eq:lim-time","Time derivative"],
           ["eq:lim-tail","Short interval tails"],["sec:lim-limit","Traces and equation"],
           ["lem:lim-compare","Comparison"],["lem:lim-short","Sharp powers"],
           ["sec:lim-next","Rough competitors"]]}],
  ["uniqueness", {card:"L32", date:"2026-12-26", hash:"6963A4D21C4D", formulas:478, equations:40,
    links:[["lem:path-trace","Time flux"],["lem:path-residual","Two cutoff estimates"],
           ["sec:path-sharp","Sharpness"],["lem:path-short","Short flow"],
           ["lem:path-target","Fixed target"],["lem:path-unique","Uniqueness"],
           ["eq:path-close","Strict improvement"],["sec:path-next","Localization"]]}],
  ["local", {card:"L33", date:"2026-12-26", hash:"3336B178A42D", formulas:502, equations:34,
    links:[["eq:loc-target","Physical comparison"],["lem:loc-trace","Time row"],
           ["lem:loc-ext","Extension"],["lem:loc-error","Compact smoothing"],
           ["lem:loc-target","Fixed target"],["lem:loc-reflect","Boundary moments"],
           ["lem:loc-short","Local distance"],["lem:loc-unique","Cone agreement"],
           ["sec:loc-next","Scope"]]}],
  ["assembly", {card:"L34", date:"2026-12-26", hash:"A0A8C1491A0F", formulas:377, equations:31,
    links:[["lem:asm-main","Physical solution"],["lem:asm-cells","Trace estimates"],
           ["sec:asm-tests","Order of summation"],["lem:asm-overlap","Agreement"],
           ["lem:asm-sum","Synthesis"],["eq:asm-envelope","Weighted blocks"],
           ["eq:asm-interval","Observation"],["sec:asm-weight","Short intervals"],
           ["sec:asm-next","Next comparison"]], extraAudit:"L34-03b-patch"}],
  ["flow", {card:"L35", date:"2026-12-26", hash:"7D2DE3FFE08C", formulas:454, equations:35,
    links:[["lem:fl-main","Cauchy theorem"],["lem:fl-planes","Change of plane"],
           ["lem:fl-tail","Interval tails"],["sec:fl-lattice","Physical continuity"],
           ["sec:fl-balls","Shrinking balls"],["sec:fl-tests","Topology tests"],
           ["sec:fl-maximal","Continuation"],["sec:fl-scope","Scope"]],
    extraAudit:"L35-03b-planes"}],
  ["overview", {card:"L37", date:"2026-12-26", hash:"8081BFC7CF03", formulas:335, equations:30,
    links:[["thm:ov-flow","Cauchy theorem"],["sec:ov-route","Proof guide"],
           ["eq:ov-count","Interval count"],["lem:ov-trace","Local trace"],
           ["thm:ov-end","Fixed center"],["eq:ov-enlarge","Exact radius"],
           ["sec:ov-scope","Scope at equality"]], extraAudit:"L37-03b-overview"}],
  ["stability", {card:"L39", date:"2026-12-26", hash:"8EB95FB7CF9D", formulas:762, equations:35,
    links:[["thm:st-main","Physical stability"],["lem:st-plane","One plane"],
           ["eq:st-free","Scalar energy"],["eq:st-cancel","Normal cancellation"],
           ["eq:st-grouped","Grouped input"],["sec:st-physical","Localization"],
           ["eq:st-number","Finite grouping"],["sec:st-sharp","Sharpness"],
           ["eq:st-modulus","Moduli"],["sec:st-scope","Open questions"]],
    extraAudit:"L39-03b-source"}],
])
const name = process.argv[3] ?? "frame"
const note = notes.get(name)
if (!note) throw Error("Expected one of " + Array.from(notes.keys()).join(", "))
const tex = readFileSync(file("tex/"+name+".tex"), "utf8")
const version = createHash("sha256").update(tex).digest("hex").slice(0,12).toUpperCase()
if (version !== note.hash) throw Error("Use a new review filename for the modified manuscript.")
if (!process.argv[2]) throw Error("Pass the path to the local KaTeX module.")
const renderer = await import(pathToFileURL(process.argv[2]))
const katex = renderer.renderToString ? renderer : renderer.default
const title = tex.match(/\\title\{(.*)\}/)[1]
const date = tex.match(/\\date\{(.*)\}/)[1]
const body = tex.split("\\maketitle")[1].split("\\end{document}")[0]
const macros = {"\\bg":"\\mathbf{g}","\\bD":"\\mathbf{D}","\\bR":"\\mathbf{R}"}
// MathML Core readers can ignore non-normal mathvariant values. Preserve
// the spacetime/slice distinction in the glyphs, keeping the TeX annotation.
const variants = {"bold:g":"𝐠", "bold:D":"𝐃", "bold:Γ":"𝚪",
  "bold:R":"𝐑", "bold:i":"𝐢", "bold:c":"𝐜",
  "script:H":"ℋ", "script:J":"𝒥", "script:U":"𝒰", "script:Z":"𝒵",
  "script:S":"𝒮", "script:R":"ℛ", "fraktur:C":"ℭ",
  "double-struck:R":"ℝ", "script:E":"ℰ", "sans-serif:S":"𝖲",
  "script:D":"𝒟", "script:I":"ℐ", "bold:e":"𝐞",
  "script:C":"𝒞", "script:B":"ℬ", "script:V":"𝒱", "script:A":"𝒜", "double-struck:S":"𝕊",
  "sans-serif:F":"𝖥", "sans-serif:T":"𝖳", "sans-serif:G":"𝖦",
  "script:G":"𝒢", "script:X":"𝒳", "script:K":"𝒦", "script:T":"𝒯", "script:N":"𝒩",
  "script:L":"ℒ", "script:M":"ℳ", "fraktur:j":"𝔧", "fraktur:h":"𝔥", "fraktur:n":"𝔫", "script:P":"𝒫",
  "script:F":"ℱ", "sans-serif:P":"𝖯", "script:O":"𝒪", "script:W":"𝒲", "fraktur:S":"𝔖",
  "sans-serif:A":"𝖠", "sans-serif:E":"𝖤",
  "double-struck:Z":"ℤ"}
const escape = s => s.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;")
let section=0, subsection=0, equation=0, formulas=0
const refs = new Map()
const math = (s, displayMode) => {
  formulas++
  return katex.renderToString(s.trim(), {output:"mathml", displayMode, macros,
    throwOnError:true, strict:"error"})
    .replace(/<mi mathvariant="([^"]+)">([^<]+)<\/mi>/g, (whole,v,x) => {
      const glyph = variants[v+":"+x]
      return glyph ? '<mi mathvariant="normal">'+glyph+'</mi>' : whole
    })
}
let theorem = 0
const blocks = []
const add = html => "\n\n@@"+(blocks.push(html)-1)+"@@\n\n"
const tagged = body.replace(/\\(subsection|section)\{(.+?)\}\\label\{(.+?)\}|\\begin\{equation\}\\label\{(.+?)\}([\s\S]*?)\\end\{equation\}|\\\[([\s\S]*?)\\\]/g,
  (_,level,name,id,eq,formula,display) => {
    if (level === "section") { section++; subsection=equation=0 }
    if (level) {
      const h = level === "section" ? "h2" : "h3"
      const num = h === "h2" ? section : section+"."+(++subsection)
      return add('<'+h+' id="'+id+'">'+num+' &ensp;'+escape(name)+'</'+h+'>')
    }
    if (display) return add('<div class="formula">'+math(display,true)+'</div>')
    const num = '('+section+'.'+(++equation)+')'
    refs.set(eq,num)
    return add('<div class="formula" id="'+eq+'">'+math(formula,true)+'<small>'+num+'</small></div>')
  }).replace(/\\(begin|end)\{(abstract|theorem|lemma|proof|remark)\}(?:\\label\{([^}]+)\})?/g,
    (_,flag,env,id) => {
      if(flag === "end") return add('</section>')
      const heading = {abstract:"Abstract", theorem:"Theorem", lemma:"Lemma", proof:"Proof", remark:"Remark"}[env]
        + (env === "theorem" || env === "lemma" || env === "remark" ? " "+(++theorem) : "")
      return add('<section class="'+(env === "theorem" ? "lemma theorem" : env)+'"'+(id?' id="'+id+'"':'')+'><b>'+heading+'</b>')
    })
const content = tagged.trim().split(/\n\s*\n/).filter(Boolean).map(part => {
  const block = part.trim().match(/^@@(\d+)@@$/)
  if (block) return blocks[block[1]]
  const paragraph = part.split(/\$/).map((s,i) => i%2 ? math(s,false) : escape(s)
    .replace(/\\eqref\{(.+?)\}/g, (_,id) => {
      if (!refs.has(id)) throw Error(id)
      return '<a href="#'+id+'">'+refs.get(id)+'</a>'
    }).replace(/\\href\{([^{}]+)\}\{([^{}]+)\}/g,'<a href="$1">$2</a>')
    .replace(/\\textbf\{(.+?)\}/g,'<strong>$1</strong>').replaceAll("--","–")).join("")
  if (/@@|\\[a-z]/i.test(paragraph.replace(/<math\b[\s\S]*?<\/math>/g,""))) throw Error(part)
  return "<p>"+paragraph+"</p>"
}).join("\n").replaceAll('href="frame.tex"', 'href="2026-12-24-frame.html"')
  .replaceAll('href="source.tex"', 'href="2026-12-24-source.html"')
  .replaceAll('href="current.tex"', 'href="2026-12-25-current.html"')
  .replaceAll('href="translations.tex"', 'href="2026-12-24-translations.html"')
  .replaceAll('href="reconstruction.tex"', 'href="2026-12-25-reconstruction.html"')
  .replaceAll('href="chords.tex"', 'href="2026-12-25-chords.html"')
  .replaceAll('href="rays.tex"', 'href="2026-12-25-rays.html"')
  .replaceAll('href="fixedtime.tex"', 'href="2026-12-25-fixedtime.html"')
  .replaceAll('href="error.tex"', 'href="2026-12-25-error.html"')
  .replaceAll('href="dispersion.tex"', 'href="2026-12-25-dispersion.html"')
  .replaceAll('href="propagation.tex"', 'href="2026-12-25-propagation.html"')
  .replaceAll('href="transfer.tex"', 'href="2026-12-25-transfer.html"')
  .replaceAll('href="counting.tex"', 'href="2026-12-25-counting.html"')
  .replaceAll('href="higher.tex"', 'href="2026-12-25-higher.html"')
  .replaceAll('href="construction.tex"', 'href="2026-12-25-construction.html"')
  .replaceAll('href="jacobi.tex"', 'href="2026-12-25-jacobi.html"')
  .replaceAll('href="comparison.tex"', 'href="2026-12-25-comparison.html"')
  .replaceAll('href="balls.tex"', 'href="2026-12-26-balls.html"')
  .replaceAll('href="completion.tex"', 'href="2026-12-26-completion.html"')
  .replaceAll('href="uniqueness.tex"', 'href="2026-12-26-uniqueness.html"')
  .replaceAll('href="local.tex"', 'href="2026-12-26-local.html"')
  .replaceAll('href="assembly.tex"', 'href="2026-12-26-assembly.html"')
  .replaceAll('href="flow.tex"', 'href="2026-12-26-flow.html"')
  .replaceAll('href="overview.tex"', 'href="2026-12-26-overview.html"')
const nav = note.links.map(([id,label])=>'<a href="#'+id+'">'+label+'</a>').join(' · ')
const html = `<!DOCTYPE html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${title}</title>
<style>
body{color:#192632;background:white;max-width:44em;margin:3em auto;padding:0 5%;font:19px/1.58 Georgia,serif}
h1,h2,h3{line-height:1.22;text-wrap:balance;break-after:avoid}h1{font-weight:normal;font-size:2.05em}
h2{border-top:1px solid #c2ccd1;padding-top:1em;margin-top:2em}h3{font-size:1.15em;margin-top:1.8em}
a,b,h3,small{color:#075c66}a{text-underline-offset:3px}p{margin:.8em 0;orphans:3;widows:3}
header,footer,nav{font: .83em/1.55 system-ui,sans-serif; color:#4d5a68}nav{margin:1em 0 2em}
.abstract,.remark{font-size:.95em}.lemma{border-left:.18em solid #075c66;padding:1em 1.2em;background:#f3f8f8}
section{margin:1.6em 0}section>b{font:600 1em/1.25 system-ui,sans-serif}
.formula{display:flex;align-items:center;gap:1em;margin:1em 0;overflow:auto;padding:.4em 0;break-inside:avoid}
.formula>span{margin:auto}small{font: .84em system-ui,sans-serif}
math{font-family:"Cambria Math",math}
:target{background:#fff5cc}footer{margin-top:3em;border-top:1px solid #c2ccd1;padding-top:1em}
@media(max-width:620px){body{font-size:17px;margin:1.6em auto}h1{font-size:1.7em}.lemma{padding:.6em}}
@media print{body{font-size:11pt;margin:0;max-width:none;padding:0}.formula{overflow:visible;font-size:.9em}nav{display:none}}
</style>
<header>Timelike minimal graphs &ensp; / &ensp; ${note.card} &ensp; / &ensp; ${date}</header>
<h1>${title}</h1>
<nav>${nav} · <a href="../tex/${name}.tex">TeX source</a> · <a href="../work/${note.card}-03-audit.md">Audit</a>${note.extraAudit ? ' · <a href="../work/'+note.extraAudit+'.md">Second audit</a>' : ''}</nav>
<main>${content}</main>
<footer>Review copy of ${name}.tex · SHA-256 prefix ${version} · MathML from KaTeX ${katex.version}. The TeX source governs the notation. The unweighted endpoint remains open.</footer></html>
`
if (formulas !== note.formulas || refs.size !== note.equations) throw Error("Incomplete formula conversion")
writeFileSync(file("review/"+(note.date ?? "2026-12-24")+"-"+name+".html"),html)
console.log(version, formulas, "formulas,", refs.size, "numbered equations")
