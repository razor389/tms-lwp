// node build.cjs [path-to-katex] [path-to-playwright] [path-to-chromium] [path-to-mermaid]
// Read the TeX source and the existing draft for cross-links.
// All produced files are in the directory containing this script.
const path=require('node:path'),fs=require('node:fs')
const {pathToFileURL}=require('node:url')
const {figures,margins,mx,my}=require('./diagrams.cjs')
const {geometry,tiltModel}=require('./geometry.cjs')
Object.assign(figures,geometry)
const inDir=name=>path.join(__dirname,name)
const read=name=>fs.readFileSync(inDir(name),'utf8').replace(/\r/g,'')
const write=(name,data)=>fs.writeFileSync(inDir(name),data)
const katexDir=process.argv[2]?path.resolve(process.argv[2]):path.dirname(require.resolve('katex/package.json'))
const katex=require(katexDir)
const sibling=path.resolve(katexDir,'../mermaid')
const mermaidDir=process.argv[5]||(fs.existsSync(path.join(sibling,'dist','mermaid.min.js'))?sibling:undefined)
const {chromium}=require(process.argv[3]?path.resolve(process.argv[3]):'playwright')
const assert=(ok,message)=>{if(!ok)throw new Error(message)}
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')
const license=fs.readFileSync(path.join(katexDir,'LICENSE'),'utf8')
const dist=path.join(katexDir,'dist')
const styles=fs.readFileSync(path.join(dist,'katex.min.css'),'utf8').replace(/src:url\(fonts\/([-\w]+\.woff2)\)[^}]+/g,
   (_,font)=>'src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(dist,'fonts',font)).toString('base64')+') format("woff2")')
assert(!styles.includes('url(fonts/'),'Unembedded math font')
const source=read('seminar.tex'),draft=read('../tex/endpoint.html')
const locators=new Map()
for(const m of draft.matchAll(/<div class="eq" id="([^"]+)"><div class="expr">[\s\S]*?<\/div><span class="tag">(\(\d+\.\d+\))<\/span>/g))locators.set(m[2],m[1])
for(const m of draft.matchAll(/<div class="stmt \w+" id="([^"]+)"><p><strong>((?:Theorem|Lemma|Proposition) \d+\.\d+)/g))locators.set(m[2],m[1])
for(const m of draft.matchAll(/id="section-([\d.]+)"/g))locators.set('§'+m[1],'section-'+m[1])
for(const m of draft.matchAll(/<h2 id="([^"]+)">(\d+)\. /g))locators.set('§'+m[2],m[1])
const macros={}
for(const m of read('../tex/krs.sty').matchAll(/\\newcommand\{(\\\w+)\}\{(.+)\}/g))macros[m[1]]=m[2]
Object.assign(macros,{'\\bg':'\\mathbf{g}','\\bD':'\\mathbf{D}','\\bR':'\\mathbf{R}',
    '\\bRic':'\\mathbf{Ric}','\\wave':'\\square_{\\mathbf{g}}','\\cH':'\\mathcal{H}',
    '\\tr':'\\operatorname{tr}','\\Div':'\\operatorname{div}'})
let mathCount=0,refCount=0,figCount=0
const used=new Set()
function math(s,displayMode=false) {
  mathCount++
  return katex.renderToString(s.trim(),{displayMode,macros,strict:'error',throwOnError:true,trust:false})
}
function inline(input){
  const s=input.trim().replace(/\n\s*/g,' ')
  return s.split(/(\$[^$]*\$)/g).map((t,i,parts)=>{
    if(t.startsWith('$')){
      // Keep punctuation on the same line as the final math atom.
      const suffix=parts[i+1]?.match(/^[.,?!]/)?.[0]||''
      if(suffix)parts[i+1]=parts[i+1].slice(1)
      return math(t.slice(1,-1)+suffix)
    }
    const html=esc(t).replace(/--/g,'–').replace(/\\textbf\{([^{}]+)\}/g,'<strong>$1</strong>')
      .replace(/\\emph\{([^{}]+)\}/g,'<em>$1</em>')
      .replace(/\\paper\{([^{}]+)\}/g,(_,ref)=>{
        const anchor=locators.get(ref)
        assert(anchor&&draft.includes('id="'+anchor+'"'),'Unresolved reference '+ref)
        refCount++
        used.add(ref)
        return '<a class="paperlink" target="_blank" rel="noopener" href="../tex/endpoint.html#'+anchor+'">'+ref+'</a>'
      })
    assert(!/[\\{}$]/.test(html),'Unrendered TeX '+html.slice(0,200))
    return html
  }).join('')
}
const controls='<div class="explore"><label for="sigma">Vary the exponent σ &nbsp; <output id="sigmavalue" for="sigma"></output></label>'+
   '<div class="controls"><input type="range" min="0.56" max="0.66" step="0.0001" value="0.6111" id="sigma">'+
   ['4/7','3/5','11/18'].map(v=>'<button data-set="'+v+'">'+v+'</button>').join('')+
   '</div><output id="readout" aria-live="polite"></output></div>'
const tiltControls='<div class="explore"><label for="speed">Vary the time slope v &nbsp; <output id="vlabel" for="speed"></output></label>'+
   '<div class="controls"><input type="range" min="0" max="1.35" step="0.01" value="1.2" id="speed">'+
   ['0','1','1.2'].map(v=>'<button data-tilt="'+v+'">'+v+'</button>').join('')+
   '</div><output id="tiltreadout" aria-live="polite"></output></div>'
const files=[...source.matchAll(/\\input\{([\w-]+)\}/g)].map(m=>read(m[1]+'.tex'))
const lectures=files.map(f=>f.match(/^\\(?:lecture|overview)\{(.+)\}/)[1])
assert(lectures.length===7,'Expected an overview and six lectures')
const toc='<nav aria-label="Contents" class="toc">'+lectures.map((title,i)=>
   '<a href="#lecture-'+i+'"><span>'+(i?'0'+i:'—')+'</span>'+inline(title)+'<small></small></a>').join('')+'</nav>'
const aside='<aside aria-label="Lectures"><a href="#contents">Lecture notes</a><a href="#lecture-0">First reading</a>'+
   '<a href="#fig-route">Map of the proof</a>'+
   ['Height and curvature','One-form energy','Scalar waves','Spatial outputs','Time intervals','The Cauchy problem'].map((s,i)=>
       '<a href="#lecture-'+(i+1)+'">'+(i+1)+' &nbsp; '+s+'</a>').join('')+
       '<details><summary>Diagrams by topic</summary>'+
       Object.entries({gauss:'Gauss and Codazzi',tilt:'Tilt the plane',optics:'Scalar construction',
          transfer:'Spatial estimate',powers:'Vary the exponent',energy:'Two absorptions',cauchy:'Construction and uniqueness'})
       .map(([key,name])=>'<a href="#fig-'+key+'">'+name+'</a>').join('')+'</details>'+
       '<a href="../tex/endpoint.html#thm:main" target="_blank" rel="noopener">Open the draft ↗</a></aside>'
function blocks(src,n) {
  let part=0
  return src.split(/\n\s*\n/).flatMap(b=>b.split(/(\\\[[\s\S]*?\\\])/g))
    .map(b=>b.trim()).filter(Boolean).map(b=>{
       let m
       if(b==='\\tableofcontents')return toc
       if((m=b.match(/^\\overview\{(.+)\}$/)))return '<header><div class="kicker">First reading</div><h2>'+inline(m[1])+'</h2></header>'
       if((m=b.match(/^\\lecture\{(.+)\}$/)))return '<header><div class="kicker">Lecture 0'+n+'</div><h2>'+inline(m[1])+'</h2></header>'
       if((m=b.match(/^\\subsection\{(.+)\}$/)))return '<h3 id="topic-'+n+'-'+(++part)+'">'+inline(m[1])+'</h3>'
       if(b.startsWith('\\['))return '<div class="formula">'+math(b.slice(2,-2),true)+'</div>'
       if((m=b.match(/^\\problem\{(.+)\}\s+([\s\S]+)/)))return '<p class="problem"><span>Exercise '+n+'</span>'+inline(m[1])+'</p><p>'+inline(m[2])+'</p>'
       if(b.startsWith('\\solution'))return '<p><span class="solution">Solution</span> '+inline(b.slice(9))+'</p>'
       if((m=b.match(/^\\diagram\{(\w+)\}\{(.+)\}$/))) {
         const {svg,nodes}=figures[m[1]]
         const bar=m[1]==='powers'?controls:m[1]==='tilt'?tiltControls:''
         return '<figure id="fig-'+m[1]+'"><div class="drawing">'+svg+'</div><figcaption><b>Figure '+(++figCount)+'</b>'+
           inline(m[2])+'</figcaption><div class="actions"><button type="button" aria-pressed="false">Enlarge</button>'+
           (nodes?' Follow a box to its section.':'')+'</div>'+bar+'</figure>'
       }
       return '<p>'+inline(b)+'</p>'
    }).join('\n')
}
const preface=source.split('% preface')[1].split('% end preface')[0]
const title=source.match(/\\LARGE (.+?)\}\\\\/)[1], subtitle=source.match(/\\large (.+?)\}\n/)[1]
function writeReader(){
const articles='<article id="contents"><header><div class="kicker">Graduate lecture notes</div><h1>'+
  inline(title)+'</h1><div class="sub">'+inline(subtitle)+'</div></header>'+
  blocks(preface,0).replace('<p>','<p class="intro">').replace('Figure 1.','<a href="#fig-route">Figure 1</a>.')+
  '<p class="notice"><a href="#fig-route">Explore the proof map</a> and follow any box into the notes. Linked equation and section numbers open the corresponding passages in the local paper.</p></article>'+
  files.map((s,i)=>'<article id="lecture-'+i+'">'+blocks(s,i)+
     '<div class="return"><a href="#contents">Return to contents ↑</a></div></article>').join('\n')
const js=[margins.toString(),tiltModel.toString(),'const mx='+mx.toString(),'const my='+my.toString(),read('reader.js')].join('\n')
const output='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'+
   '<title>Timelike minimal graphs in 3+1 dimensions | Lecture notes</title>'+
   '<!-- KaTeX '+katex.version+'\n'+license+'--><style>'+styles+'\n'+read('reader.css')+
   '</style></head><body>'+aside+'<main>'+articles+'</main><script>'+js+'</script></body></html>'
assert(figCount===Object.keys(figures).length,'Unused or repeated diagram')
write('seminar.html',output)
console.log('TeX to HTML',{mathCount,refCount,distinctReferences:used.size,figCount})
}
const sourceUrl=pathToFileURL(inDir('seminar.html')).href

async function render() {
  const browser=await chromium.launch({headless:true,executablePath:process.argv[4]?path.resolve(process.argv[4]):undefined})
  try{
    const page=await browser.newPage({viewport:{width:1400,height:940}})
    const errors=[]
    page.on('pageerror',e=>errors.push(String(e)))
    await page.route('**/*',r=>r.request().url()===sourceUrl?r.continue():r.abort())
    Object.assign(figures,await require('./flowcharts.cjs')(page,mermaidDir,files))
    writeReader()
    fs.mkdirSync(inDir('figures'),{recursive:true})
    for(const [name,fig] of Object.entries(figures)) {
      await page.setContent('<!doctype html><html><head><meta charset="utf-8"><style>@page{size:900px '+fig.h+'px;margin:0}body{margin:0}svg{display:block}</style></head><body>'+fig.svg+'</body></html>')
      const data=await page.pdf({printBackground:true,preferCSSPageSize:true})
      assert((data.toString('latin1').match(/\/Type \/Page\b/g)||[]).length===1,'Figure size '+name)
      write('figures/'+name+'.pdf',data)
    }
    await page.goto(sourceUrl)
    await page.evaluate(async()=>{await document.fonts.ready;fit()})
    for(const width of [1400,375,768]) {
      await page.setViewportSize({width,height:950})
      const check=await page.evaluate(()=>{
        fit()
        const overflow=[...document.querySelectorAll('article p, h1, h2,h3, figure,.toc')].filter(el=>el.scrollWidth>el.clientWidth+2)
        return {overflow:overflow.map(el=>el.innerText.slice(0,50)),width:document.documentElement.scrollWidth,
          broken:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.getAttribute('href').slice(1))).length,
          math:document.querySelectorAll('math').length}
      })
      console.log('Reader',width,check)
      assert(!check.broken&&check.math===mathCount,'Missing content or link')
      assert(check.width<=width+1&&!check.overflow.length,'Reader overflow')
    }
    const cases=await page.evaluate(()=>['4/7','3/5','11/18'].map(key=>{
      document.querySelector('[data-set="'+key+'"]').click()
      return document.getElementById('readout').textContent
    }))
    console.log(cases)
    assert(cases[0].includes('grows')&&cases[1].includes('zero')&&cases[2].includes('Both'),'Graph presets')
    const checks=await page.evaluate(()=>{
      const cones=['0','1','1.2'].map(v=>{
        document.querySelector('[data-tilt="'+v+'"]').click()
        return document.getElementById('tiltreadout').textContent
      })
      const maps=[...document.querySelectorAll('g[data-topic]')]
      const broken=maps.filter(g=>!document.getElementById(g.dataset.topic)?.matches('h3')||
        g.parentNode.getAttribute('href')!=='#'+g.dataset.topic||g.parentNode.tabIndex!==0)
      const enlarge=document.querySelector('#fig-route button')
      enlarge.click()
      const zoomed=document.querySelector('#fig-route svg').getBoundingClientRect().width
      enlarge.click()
      const ids=[...document.querySelectorAll('[id]')].map(e=>e.id)
      return {cones,targets:maps.length,broken:broken.length,zoomed,duplicateIds:ids.length-new Set(ids).size}
    })
    console.log(checks)
    assert(!checks.broken&&!checks.duplicateIds&&checks.zoomed>=900,'Diagram navigation')
    assert(checks.cones[0].includes('timelike')&&checks.cones[1].includes('null')&&checks.cones[2].includes('spacelike'),'Tilt example')
    await page.setViewportSize({width:816,height:1056})
    await page.emulateMedia({media:'print'})
    await page.addStyleTag({content:'@page{margin:0}'})
    await page.evaluate(async()=>{await document.fonts.ready})
    const report=await page.evaluate(require('./paginate.cjs'))
    console.log(report)
    assert(!errors.length,errors.join('\n'))
    assert(!report.over.length&&!report.lost,'Print overflow or missing content')
    if(process.env.SEMINAR_PREVIEW){
      const preview=inDir('.preview')
      fs.mkdirSync(preview,{recursive:true})
      await page.addStyleTag({content:'.page{background:white}'})
      for(const [i,p] of (await page.locator('.page').all()).entries()) {
        await p.screenshot({path:path.join(preview,'p'+(i+1)+'.png')})
      }
    }
    const data=await page.pdf({preferCSSPageSize:true,printBackground:true,tagged:true,outline:true})
    const s=data.toString('latin1')
    const pages=s.match(/\/Type \/Page\b/g)||[]
    assert(pages.length===report.pages,'PDF pagination mismatch '+pages.length+' vs '+report.pages)
    assert(!/file:\/\/|C:\\Users/.test(s),'Machine-specific link in PDF')
    assert((s.match(/\/Dest \/lecture-/g)||[]).length>=7,'Missing PDF contents links')
    const destinations=(s.match(/\/Dest \/topic-/g)||[]).length
    assert(destinations>=checks.targets,'PDF diagram links '+destinations+' of '+checks.targets)
    write('seminar.pdf',data)
    console.log('PDF',pages.length,'pages',data.length,'bytes')
  }finally{await browser.close()}
}
render().catch(e=>{console.error(e);process.exitCode=1})
