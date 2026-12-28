// Build the offline edition of the lecture notes from the TeX class macros.
const fs = require("node:fs")
const path = require("node:path")
const os = require("node:os")
const figures = require("./figures.cjs")
const { pathToFileURL } = require("node:url")
const assert = require("node:assert/strict")
const home = os.homedir()
const modules = process.argv[2] || path.join(home, "projects/terminal-companion/node_modules")
const chromiumPath = process.argv[3] || path.join(home, "AppData/Local/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-win64/chrome-headless-shell.exe")
const katex = require(path.resolve(modules, "katex"))
const {chromium} = require(path.resolve(modules, "playwright-core"))
const base = __dirname
const read = file => fs.readFileSync(path.resolve(base,file),"utf8").replace(/\r\n/g,"\n")
const master = read("course.tex")
const src = Array.from(master.matchAll(/\\input\{(\w+)\}/g), m => read(m[1]+".tex")).join("\n\n")
const style = read("../../tex/krs.sty")
const macros = Object.fromEntries([...style.matchAll(/\\newcommand\{(\\[a-zA-Z]+)\}\{(.+)\}/g)].map(m=>[m[1],m[2]]))
macros["\\tr"]="\\operatorname{tr}"
const kdir = path.resolve(modules,"katex/dist")
const kcss = read(path.join(kdir,"katex.min.css")).replace(/src:url\((fonts\/[^)]+?\.woff2)\)[^;}]+/g,
  (_,file)=>"src:url(data:font/woff2;base64,"+fs.readFileSync(path.join(kdir,file)).toString("base64")+") format('woff2')")
assert(!kcss.includes("url(fonts"))
const escape = t => t.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")
let formulaCount = 0
function math(s, displayMode=false){
  formulaCount++
  try { return katex.renderToString(s.trim(), {displayMode,macros,throwOnError:true,strict:"error",output:"htmlAndMathml"}) }
  catch(e){console.error("Page",pages.length+1,s);throw e}
}
function inline(t){
  const parts=t.split("$")
  if(parts.length%2===0) throw Error("Unpaired dollar sign in "+t)
  const body=parts.map((p,i)=>i%2?math(p):escape(p).replaceAll("--","–").replaceAll("\\'e","é")
    .replace(/^([,.?!])/, "\u2060$1")).join("")
  return body.replace(/\\href\{(https:\/\/arxiv.org\/pdf\/[\w.]+)\}\{([^{}]+)\}/g,'<a href="$1">$2</a>')
    .replace(/\\emph\{(.*?)\}/g,"<em>$1</em>")
}
// A first-level and a companion paper destination for each teaching page.
const links=[[],
 ["problem","inputs","scale"],["prior","prior","prior","prior"],["chart","operators","normal"],
 ["blocks","columns","count"],["energy","frame","frame"],["waves","wavetrace","wavetrace"],
 ["coarse","ray","transport","labels"],["defect","defect","strip"],["column","weight","wavebound"],
 ["chord","chord","chord"],["observe","recover","matching","absorb"],
 ["reconstruct","translation","translation","translation"],["mass","propagateframe","recovery"],
 ["jacobian","pairing","jinvert","jsum"],["regularize","commute","segment","limit"],
 ["testmomentum","through","speed","identify","localization"]]
const targetPaper=read("../paper/review/endpoint.html")
const pages=[], toc=[]
let lecture=0, sub=0, isExtra=false, title=""
const pagePattern=/^\\(extra|lecture|leaf)\{(.+)\}\n([\s\S]*?)(?=^\\(?:extra|lecture|leaf)\{|(?![\s\S]))/gm
for(const [,type,heading,raw] of src.matchAll(pagePattern)){
  const num=pages.length+2, id="p"+num
  if(type!=="leaf"){
    isExtra=type==="extra"
    if(!isExtra)lecture++
    sub=0
    title=heading
    toc.push({id,num,title:heading,n:isExtra?0:lecture})
  }
  const part = isExtra?"":links[lecture][sub]
  if(!isExtra)assert(part,"Missing entry for "+heading)
  const fragment=part==="scale"?"eq:scale":"sec:"+part
  if(part)assert(targetPaper.includes('id="'+fragment+'"'),fragment)
  const source=part?'<a class="source" href="../paper/review/endpoint.html#'+fragment+'">Open draft ↗</a>':""
  const label=isExtra?(lecture?"Reading &amp; practice":"Orientation"):"Lecture "+String(lecture).padStart(2,"0")+" &nbsp; / &nbsp; "+(sub+1)+" of "+links[lecture].length
  const lines=raw.trim().split(/\n\n+|(?=^\\\[)|(?<=\\\])\n|(?=^\\where\{)/m).map(p=>p.trim()).filter(Boolean)
  let body=""
  for(const line of lines){
    let m
    if(line.startsWith("\\[")){
      assert(line.endsWith("\\]"),line)
      body+='<div class="equation">'+math(line.slice(2,-2),true)+'</div>'
    }else if((m=line.match(/^\\(where|note|subhead|question)\{(.*)\}$/))){
      const v=inline(m[2])
      switch(m[1]){
        case "where":body+='<aside class="reading">'+source+'<strong>Reading</strong> '+v+'</aside>';break
        case "note":body+='<aside class="note">'+v+'</aside>';break
        case "subhead":body+='<h4>'+v+'</h4>';break
        case "question":body+='<aside class="question" id="ex'+lecture+'"><a href="#sol'+lecture+'">Exercise '+lecture+' ↗</a> '+v+'</aside>';break
      }
    }else if((m=line.match(/^\\diagram\{(\w+)\}\{(.*)\}$/))){
      body+=figures.figure(m[1],inline(m[2]))
    }else if((m=line.match(/^\\ans\{(\d+)\}\{(.*)\}$/))){
      body+='<p class="answer" id="sol'+m[1]+'"><a href="#ex'+m[1]+'">'+m[1]+' ↩</a> '+inline(m[2])+'</p>'
    }else{
      assert(!line.startsWith("\\")||line.startsWith("\\emph{"),line)
      body+='<p>'+inline(line.trim())+'</p>'
    }
  }
  const h=type==="leaf"?"h3":"h2"
  pages.push('<section class="sheet" id="'+id+'"><header><a href="#contents">Timelike minimal graphs</a><span>'+label+'</span></header>'+
   '<div class="text"><'+h+'>'+inline(heading)+'</'+h+'>'+body+'</div>'+
   '<footer><a href="#contents">Contents</a><span>'+escape(title).replaceAll("--","–")+'</span><b>'+num+'</b></footer></section>')
  sub++
}
assert.equal(lecture,16)
assert.equal(pages.length,src.match(/^\\(leaf|extra|lecture)\{/gm).length)
function contents(){
  let items=""
  for(const t of toc){
    items+='<a class="'+(t.n?'course':'extra')+'" href="#'+t.id+'"><b>'+(t.n?String(t.n).padStart(2,"0"):"·")+
      '</b><span>'+inline(t.title)+'</span><i>'+t.num+'</i></a>'
  }
  return '<section class="sheet cover" id="contents"><header><span>Graduate lectures &nbsp; / &nbsp; Nonlinear waves</span><span>2 + 1 dimensions</span></header>'+
   '<h1>Timelike minimal graphs<br>in two space dimensions</h1><p class="subtitle">A graduate course on the graph-coordinate argument</p>'+
   '<nav>'+items+'</nav><footer><span>16 lectures &nbsp; / &nbsp; Exercises and solutions</span><span>Research draft companion</span><b>1</b></footer></section>'
}
const html='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+
 '<title>Timelike minimal graphs in two space dimensions | Graduate lectures</title><style>'+kcss+"\n"+read("course.css")+'</style>'+
 '<body><main>'+contents()+pages.join("")+'</main><script>'+figures.script+'</script></body></html>'
const out=path.join(base,"course.html")
fs.writeFileSync(out,html)
console.log("Typeset",formulaCount,"formulas on",pages.length+1,"pages")
console.log(toc.map(t=>(t.n?"L"+t.n:t.title)+" p"+t.num).join(", "))

async function build(){
  const browser=await chromium.launch({headless:true,executablePath:chromiumPath})
  try{
    const page=await browser.newPage({viewport:{width:816,height:1056}})
    const url=pathToFileURL(out).href
    await page.route("**/*",route=>route.request().url()===url?route.continue():route.abort())
    await page.goto(url)
    await page.emulateMedia({media:"print"})
    const report=await page.evaluate(async()=>{
      await document.fonts.ready
      const errors=[],dense=[],scaled=[],sheets=[...document.querySelectorAll(".sheet")]
      const rect=e=>e.getBoundingClientRect()
      const ids=[...document.querySelectorAll("[id]")].map(e=>e.id)
      if(ids.length!==new Set(ids).size)errors.push("Duplicate ID")
      for(const a of document.querySelectorAll('a[href^="#"]')) if(!ids.includes(a.hash.slice(1)))errors.push(a.hash)
      if(document.querySelectorAll(".answer").length!==16||document.querySelectorAll(".question").length!==16)errors.push("Exercises")
      const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT)
      while(walker.nextNode())if(!walker.currentNode.parentElement.closest(".katex") && /\\|\$/.test(walker.currentNode.nodeValue))errors.push(walker.currentNode.nodeValue.slice(0,100))
      for(const [index,s] of sheets.entries()){
        const box=s.querySelector(".text")||s.querySelector("nav"),foot=s.querySelector("footer")
        let gap=rect(foot).top-rect(box).bottom
        const n=index+1
        if(n>1){
          for(let level=0;level<=12;level++){
            // Keep print sizes near 12pt, tightening paragraph gaps before text.
            box.style.setProperty("--lead",String(1.47-0.014*level))
            box.style.setProperty("--gap",(0.78-0.028*level)+"em")
            box.style.fontSize=(17.4-Math.max(0,level-3)*0.26)+"px"
            for(const e of box.querySelectorAll(".equation")){
              e.style.fontSize="100%"
              const k=e.querySelector(".katex-html")
              if(k.scrollWidth>e.clientWidth) e.style.fontSize=Math.max(0.8,(e.clientWidth-4)/k.scrollWidth)*100+"%"
            }
            gap=rect(foot).top-rect(box).bottom
            if(gap>=14)break
          }
          if(parseFloat(box.style.fontSize)<16)dense.push([n,box.style.fontSize])
          for(const e of box.querySelectorAll(".equation")){
            if(parseFloat(e.style.fontSize)<95)scaled.push([n,e.style.fontSize])
            if(parseFloat(e.style.fontSize)<84)errors.push([n,"small math",e.innerText.slice(0,35)])
          }
        }
        if(gap<10)errors.push([n,"gap",Math.round(gap)])
        for(const e of s.querySelectorAll("p,h1,h2,h3,h4,aside,.equation,nav,footer")){
          if(e.scrollWidth-e.clientWidth>3)errors.push([n,"width",e.scrollWidth-e.clientWidth,e.innerText.slice(0,65)])
        }
      }
      const css=sheets.slice(1).map(s=>{
        const box=s.querySelector(".text")
        return "#"+s.id+" .text{"+box.style.cssText+"}"+
          [...box.querySelectorAll(".equation")].filter(e=>e.style.fontSize!=="100%").map(e=>
            "#"+s.id+" .text>:nth-child("+([...box.children].indexOf(e)+1)+"){font-size:"+e.style.fontSize+"}").join("")
      }).join("\n")
      return {errors,dense,scaled,css,math:document.querySelectorAll("math").length}
    })
    const {css,...summary}=report
    console.log(JSON.stringify(summary))
    assert.equal(report.math,formulaCount)
    const finalHTML=html.replace("</style>","@media print{\n"+css+"\n}</style>")
    fs.writeFileSync(out,finalHTML)
    await page.reload()
    await page.evaluate(async()=>document.fonts.ready)
    assert.equal(report.errors.length,0,"Inspect print layout and links")
    const directory=path.join(base,"figures")
    fs.mkdirSync(directory,{recursive:true})
    const vector=await browser.newPage()
    const charts=await page.evaluate(()=>[...document.querySelectorAll("figure")].map(f=>{
      const svg=f.querySelector("svg")
      return {name:f.dataset.chart,svg:svg.outerHTML,height:svg.viewBox.baseVal.height}
    }))
    for(const chart of charts){
      await vector.setContent('<!doctype html><meta charset="utf-8"><style>@page{margin:0;size:684px '+
        (chart.height+2)+'px}body{margin:0}</style>'+chart.svg)
      const fig=await vector.pdf({preferCSSPageSize:true,printBackground:true})
      assert.equal((fig.toString("latin1").match(/\/Type\s*\/Page\b/g)||[]).length,1)
      fs.writeFileSync(path.join(directory,chart.name+".pdf"),fig)
    }
    await vector.close()
    const pdf=await page.pdf({preferCSSPageSize:true,printBackground:true,tagged:true,outline:true})
    const bytes=pdf.toString("latin1")
    const count=(bytes.match(/\/Type\s*\/Page\b/g)||[]).length
    assert.equal(count,pages.length+1,"Check pagination")
    const anchors=Object.fromEntries([...bytes.matchAll(/\/([\w-]+) \[(\d+) 0 R \/XYZ /g)].map(m=>[m[1],m[2]]))
    for(const [,id] of bytes.matchAll(/\/Dest \/([\w-]+)/g)) assert(anchors[id],"Bad PDF link "+id)
    for(const {id} of toc)assert(anchors[id],"Missing PDF page "+id)
    for(let i=1;i<=16;i++)for(const kind of ["ex","sol"])assert(anchors[kind+i],"Missing answer link")
    assert(!bytes.includes("file:///"),"Local path in PDF")
    await page.emulateMedia({media:"screen"})
    await page.setViewportSize({width:390,height:800})
    const sliders=await page.evaluate(()=>[...document.querySelectorAll("figure input")].every(input=>{
      const box=input.closest("figure"),before=box.querySelector("svg").outerHTML
      input.value=input.max
      input.dispatchEvent(new Event("input"))
      return box.querySelector("svg").outerHTML!==before
    }))
    assert(sliders,"Interactive figure failed")
    const mobile=await page.evaluate(()=>document.documentElement.scrollWidth)
    assert(mobile<=390,"Reader too wide on mobile")
    fs.writeFileSync(path.join(base,"course.pdf"),pdf)
    console.log("PASS",count,"PDF pages,",Object.keys(anchors).length,"named destinations, 16 exercise/answer pairs, offline reader")
  }finally{ await browser.close() }
}
build().catch(err=>{console.error(err);process.exitCode=1})
