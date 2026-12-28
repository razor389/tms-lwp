// Offline MathML reader for the integrated manuscript. Run from the project root.
// Support only the LaTeX grammar used by the article. Fail on unrecognized commands.
import {readFileSync, writeFileSync} from "node:fs"
import {pathToFileURL} from "node:url"
import {createHash} from "node:crypto"
const file = name => new URL("../" + name, import.meta.url)
const source = p => readFileSync(file("endpoint/"+p+".tex"), "utf8").replaceAll("\r\n","\n")
const tex = source("main").replace(/\\input\{([\w/-]+)\}/g, (_,p) => source(p))
const version = createHash("sha256").update(tex).digest("hex").slice(0,12).toUpperCase()
const edition = process.argv[3] ?? "2026-12-28-endpoint-03"
if(!/^\d{4}-\d\d-\d\d-endpoint-\d+$/.test(edition)) throw Error("Expected dated endpoint edition")
if (!process.argv[2]) throw Error("Pass the path to the local KaTeX module.")
const renderer = await import(pathToFileURL(process.argv[2]))
const katex = renderer.renderToString ? renderer : renderer.default
const title = tex.match(/\\title\{(.*)\}/)[1]
const date = tex.match(/\\date\{(.*)\}/)[1]
const body = tex.split("\\maketitle")[1].split("\\end{document}")[0]
  .replace(/(\\subsection\{[^{}]+\})(?!\\label)/g,(_,h)=>h+'\\label{auto:'+h.slice(12,-1).replace(/\W+/g,'-')+'}')
const macros = {"\\bg":"\\mathbf{g}", "\\bD":"\\mathbf{D}", "\\bR":"\\mathbf{R}",
  "\\bRic":"\\mathbf{Ric}", "\\wave":"\\square_{\\mathbf{g}}", "\\tr":"\\operatorname{tr}",
  "\\LL":"\\underline L", "\\dVol":"\\,dV_{\\mathbf{g}}", "\\dSlice":"\\,d\\mu_g"}
// MathML Core readers can ignore non-normal mathvariant values. Preserve
// the spacetime/slice distinction in the glyphs, keeping the TeX annotation.
const variants = {"bold:g":"𝐠", "bold:D":"𝐃", "bold:Γ":"𝚪",
  "bold:R":"𝐑", "bold:i":"𝐢", "bold:c":"𝐜",
  "script:H":"ℋ", "script:J":"𝒥", "script:U":"𝒰", "script:Z":"𝒵",
  "script:S":"𝒮", "script:R":"ℛ", "fraktur:C":"ℭ",
  "double-struck:C":"ℂ", "double-struck:R":"ℝ", "script:E":"ℰ", "sans-serif:S":"𝖲",
  "script:D":"𝒟", "script:I":"ℐ", "bold:e":"𝐞",
  "script:C":"𝒞", "script:B":"ℬ", "script:V":"𝒱", "script:A":"𝒜", "double-struck:S":"𝕊",
  "sans-serif:C":"𝖢", "sans-serif:F":"𝖥", "sans-serif:T":"𝖳", "sans-serif:G":"𝖦",
  "script:G":"𝒢", "script:X":"𝒳", "script:K":"𝒦", "script:T":"𝒯", "script:N":"𝒩",
  "script:L":"ℒ", "script:M":"ℳ", "fraktur:j":"𝔧", "fraktur:h":"𝔥", "fraktur:n":"𝔫", "script:P":"𝒫",
  "script:F":"ℱ", "sans-serif:P":"𝖯", "script:O":"𝒪", "script:W":"𝒲", "fraktur:S":"𝔖",
  "sans-serif:A":"𝖠", "sans-serif:E":"𝖤", "sans-serif:M":"𝖬",
  "fraktur:D":"𝔇", "sans-serif:D":"𝖣",
  "sans-serif:X":"𝖷", "sans-serif:w":"𝗐",
  "fraktur:L":"𝔏", "fraktur:d":"𝔡", "script:Q":"𝒬", "script:Y":"𝒴", "double-struck:Z":"ℤ"}
const escape = s => s.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;")
let section=0, subsection=0, equation=0, formulas=0
const refs = new Map()
const register = (id, number) => {
  if (refs.has(id)) throw Error("Duplicate article label " + id)
  refs.set(id, number)
}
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
const toc = [], bib = new Map()
const tagged = body.replace(/\\(subsection|section)\{(.+?)\}\\label\{(.+?)\}|\\begin\{equation\}\\label\{(.+?)\}([\s\S]*?)\\end\{equation\}|\\\[([\s\S]*?)\\\]/g,
  (_,level,name,id,eq,formula,display) => {
    if(level === "section") { section++; subsection=equation=0 }
    if(level) {
      const h = level === "section" ? "h2" : "h3"
      const num = h === "h2" ? section : section+"."+(++subsection)
      register(id, num)
      if (h === "h2") toc.push('<a href="#'+id+'">'+num+'. '+escape(name)+'</a>')
      return add('<'+h+' id="'+id+'">'+num+' &ensp;'+escape(name)+'</'+h+'>')
    }
    if (display) return add('<div class="formula">'+math(display,true)+'</div>')
    const num = '('+section+'.'+(++equation)+')'
    register(eq,num)
    return add('<div class="formula" id="'+eq+'">'+math(formula,true)+'<small>'+num+'</small></div>')
  }).replace(/\\(begin|end)\{(abstract|theorem|proposition|lemma|proof|remark)\}(?:\\label\{([^}]+)\})?/g,
    (_,flag,env,id) => {
      if(flag === "end") return add((env==="proof" ? "<span aria-label=\"end of proof\">□</span>" : "")+'</section>')
      let heading = env[0].toUpperCase()+env.slice(1)
      if(!["abstract","proof"].includes(env)) {
        heading += " "+(++theorem)
        if(id) register(id, theorem)
      }
      return add('<section class="'+(["theorem","proposition"].includes(env) ? "lemma "+env : env)+'"'+(id?' id="'+id+'"':'')+'><b>'+heading+'</b>')
    })
  .replace("\\tableofcontents",add("<nav>"+toc.join("<br>")+"</nav>"))
  .replace(/\\begin\{thebibliography\}\{\d+\}/, add("<h2>References</h2>"))
  .replace("\\end{thebibliography}", "")
  .replace(/\\bibitem\{([\w-]+)\}/g, (_,id) => {
    bib.set(id,bib.size+1)
    return "BIBREF"+id+"!"
  })
const content = tagged.trim().split(/\n\s*\n/).filter(Boolean).map(part => {
  const block = part.trim().match(/^@@(\d+)@@$/)
  if (block) return blocks[block[1]]
  const paragraph = part.replace(/\\cite\[([^\]]+)\]/g,(_,s)=>'\\cite['+s.replace(/\s+/g," ")+']').split(/\$/).map((s,i) => i%2 ? math(s,false) : escape(s)
    .replace(/\\(?:eq)?ref\{(.+?)\}/g, (_,id) => {
      if (!refs.has(id)) throw Error(id)
      return '<a href="#'+id+'">'+refs.get(id)+'</a>'
    }).replace(/\\cite(?:\[([^\]]+)\])?\{([^}]+)\}/g, (_,loc,id) => {
      if (!bib.has(id)) throw Error(id)
      return '<a href="#bib-'+id+'">['+bib.get(id)+(loc?", "+loc:"")+']</a>'
    }).replace(/BIBREF([\w-]+)!/g, (_,id) => '<b id="bib-'+id+'">['+bib.get(id)+']</b>')
    .replace(/\\href\{([^{}]+)\}\{([^{}]+)\}/g,'<a href="$1">$2</a>')
    .replace(/\\paragraph\{(.+?)\}/g,'<strong>$1</strong>')
    .replace(/\\textbf\{(.+?)\}/g,'<strong>$1</strong>').replaceAll("--","–")
    .replaceAll("\\'e","é").replaceAll('\\"o','ö').replaceAll("\\S","§").replaceAll("~","&nbsp;")).join("")
    .replace(/\\emph\{([^{}]+)\}/g,'<em>$1</em>')
  if (/@@|\\/.test(paragraph.replace(/<math\b[\s\S]*?<\/math>/g,""))) throw Error(part)
  return "<p>"+paragraph+"</p>"
}).join("\n")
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
<header>${date}</header>
<h1>${title}</h1>
<main>${content}</main>
<footer><a href="../endpoint/main.tex">Article source</a> · <a href="2026-12-27-publication-18.html">Companion [1]</a> · SHA-256 prefix ${version} · MathML from KaTeX ${katex.version}. The TeX source governs.</footer></html>
`
writeFileSync(file("review/"+edition+".html"),html)
console.log(version, formulas, "formulas,", refs.size, "labels,", bib.size, "references")
