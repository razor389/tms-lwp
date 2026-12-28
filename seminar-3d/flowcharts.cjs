// The fenced Mermaid blocks are the editable originals. Their comments map
// node IDs to TeX headings, so reordering sections doesn't break navigation.
const path = require('node:path')
const fs = require('node:fs')
const source=fs.readFileSync(path.join(__dirname,'proof-maps.md'),'utf8').replace(/\r/g,'')
module.exports = async function drawMaps(page,mermaidDir,files) {
  const topics=new Map()
  files.forEach((f,i)=>{
    let part=0
    for (const m of f.matchAll(/\\subsection\{(.+)\}/g)) {
      if(topics.has(m[1]))throw Error('Duplicate heading '+m[1])
      topics.set(m[1],'topic-'+i+'-'+(++part))
    }
  })
  await page.setContent('<!doctype html><html><head><meta charset="utf-8"></head><body></body></html>')
  const lib=mermaidDir ? path.resolve(mermaidDir,'dist','mermaid.min.js') :
              require.resolve('mermaid/dist/mermaid.min.js')
  await page.addScriptTag({path:lib})
  await page.evaluate(()=>mermaid.initialize({
    startOnLoad:false,securityLevel:'strict',deterministicIds:true,deterministicIDSeed:'graphs3',
    theme:'base',fontFamily:'Segoe UI, Arial, sans-serif',htmlLabels:false,
    themeVariables:{fontSize:'19px',primaryColor:'#f0f4f6',primaryTextColor:'#183344',
      primaryBorderColor:'#526977',lineColor:'#526977',edgeLabelBackground:'#fffefa'},
    flowchart:{curve:'linear',htmlLabels:false,nodeSpacing:26,rankSpacing:35,
      padding:12,diagramPadding:10,wrappingWidth:370,useMaxWidth:false}
  }))
  const out={}
  for(const block of source.matchAll(/\x60{3}mermaid\n([\s\S]*?)\n\x60{3}/g)){
    const src=block[1],name=src.match(/%% map (\w+)/)[1],links={}
    for(const m of src.matchAll(/%% link (\w+) = (.+)/g)){
      const dest=topics.get(m[2])
      if(!dest)throw Error('Missing topic '+m[2])
      links[m[1]]=dest
    }
    const result=await page.evaluate(async ({src,name,links})=>{
      const prefix='map-'+name
      const {svg}=await mermaid.render(prefix,src)
      document.body.innerHTML=svg
      await document.fonts.ready
      const g=document.body.querySelector('svg')
      const box=g.viewBox.baseVal
      // Preserve the same font scale as the landscape maps on a book page.
      if(box.height/box.width>0.85){
        const width=box.height/.85
        g.setAttribute('viewBox',[box.x-(width-box.width)/2,box.y,width,box.height].join(' '))
      }
      const h=Math.ceil(900*box.height/box.width)
      g.removeAttribute('style')
      g.setAttribute('height',h)
      g.setAttribute('width','900')
      g.setAttribute('role','group')
      const nodes=[...g.querySelectorAll('g.node')]
      const seen=new Set()
      const labels=[]
      for(const node of nodes){
        const key=node.id.match(/^flowchart-(.+)-\d+$/)?.[1]
        if(!key||!links[key])throw Error('No reference for '+node.id)
        seen.add(key)
        // Inline several Mermaid drawings in one document without ID collisions.
        node.id=prefix+'-'+key
        const rect=node.querySelector('rect')
        if(rect){rect.setAttribute('rx','5');rect.setAttribute('ry','5')}
        const label=[...node.querySelectorAll('text')].map(t=>t.textContent.trim()).join(' ')
        const title=document.createElementNS(g.namespaceURI,'title')
        title.textContent=label
        node.prepend(title)
        node.setAttribute('data-topic',links[key])
        labels.push(label)
      }
      if(seen.size!==Object.keys(links).length)throw Error('Unmatched links in '+name)
      if(g.querySelector('foreignObject'))throw Error('Only SVG text is supported')
      g.setAttribute('aria-label',labels.join('. '))
      for(const el of g.querySelectorAll('[id]')){
        if(!el.id.startsWith(prefix)&&!g.querySelector('[href="#'+el.id+'"]'))el.id=prefix+'-'+el.id
      }
      for(const el of g.querySelectorAll('path[marker-end]')){
        const id=el.getAttribute('marker-end').match(/#([^)]*)/)[1]
        if(!g.querySelector('[id="'+id+'"]'))throw Error('Broken arrow in '+name)
      }
      return {svg:g.outerHTML,h,nodes:seen.size,arrows:g.querySelectorAll('path[marker-end]').length,
              textSize:Math.round(19*9000/box.width)/10}
    },{src,name,links})
    console.log(name,result.nodes,'nodes',result.arrows,'arrows',result.h,'px high at 900 px, text',result.textSize)
    out[name]=result
  }
  if(Object.keys(out).length!==6)throw Error('Expected six dependency diagrams')
  return out
}
