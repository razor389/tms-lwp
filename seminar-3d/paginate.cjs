// Executed in the local print tab. Balance complete paragraphs across each
// lecture, keep displayed math with the preceding explanation and avoid
// separating a question from its solution.
module.exports = function paginate() {
  removeEventListener('resize',fit)
  removeEventListener('scroll',highlight)
  const main=document.querySelector('main'), articles=[...main.querySelectorAll('article')]
  const count=document.querySelectorAll('math').length
  document.body.classList.add('paginated')
  for(const el of document.querySelectorAll('aside,.return,.notice,.explore,.actions')) el.remove()
  for(const link of document.querySelectorAll('.paperlink')) link.removeAttribute('href')
  for(const elem of document.querySelectorAll('.katex-display'))elem.style.fontSize=''
  const beginnings={},sizes=[],chapters=[],scaled=[]
  const maps=['','route','gauss','route','optics','transfer','energy','cauchy']
  let pageNo=0
  for(const [n,article] of articles.entries()){
    const heading=article.querySelector('h2')?.innerText
    const container=document.createElement('div')
    container.className='pagebody'
    const font=n===0?16.55:16.85
    container.style.cssText='width:650px;font-size:'+font+'px;--gap:0px'
    main.append(container)
    const blocks=[...article.children]
    container.append(...blocks)
    for(const eq of container.querySelectorAll('.formula')){
      const display=eq.querySelector('.katex-display')
      display.style.width='max-content'
      display.style.margin='0 auto'
      const factor=Math.min(1,636/display.offsetWidth)
      if(factor<1) {
        scaled.push([n,factor.toFixed(2)])
        display.style.fontSize=factor+'em'
      }
    }
    const length=blocks.length, limit=901
    const info=blocks.map(el=>{
      const css=getComputedStyle(el)
      return {height:el.getBoundingClientRect().height+parseFloat(css.marginBottom),top:parseFloat(css.marginTop)}
    })
    // Find the lowest cost set of legal breaks. Avoid short last pages.
    const cost=Array(length+1).fill(Infinity),next=[],heights=[]
    cost[length]=0
    for(let i=length-1;i>=0;i--) {
      let h=0
      for(let end=i+1;end<=length;end++){
        const item=info[end-1]
        h+=item.height+(end>i+1?item.top:0)
        const min=h+Math.max(0,end-i-1)*5
        if(min>limit)break
        const last=blocks[end-1],after=blocks[end]
        if(last.matches('h3,header,.problem'))continue
        if(after?.matches('.formula')||last.previousElementSibling?.matches('.problem'))continue
        const slack=limit-(h+(end-i-1)*9.5)
        let score=42000+slack*slack*(end===length?.43:1)
        if(slack<0)score+=slack*slack*1.2
        if(after?.matches('h3,.problem'))score-=3200
        if(last.matches('.formula')&&after?.matches('p')&&/^[a-z]/.test(after.innerText))score+=13000
        if(after?.querySelector('.solution'))score+=25000
        if(score+cost[end]<cost[i]){
          cost[i]=score+cost[end]
          next[i]=end
          heights[i]=h
        }
      }
    }
    if(!Number.isFinite(cost[0]))throw Error('No legal layout in lecture '+n)
    beginnings[article.id]=pageNo+1
    const usage=[]
    for(let i=0;i<length;) {
      const end=next[i],page=document.createElement('div')
      pageNo++
      page.className='page'
      if(i===0)page.id=article.id
      const maxGap=n===0?20:end===length?12.5:16.5
      const gap=Math.min(maxGap,(limit-heights[i])/Math.max(end-i-1,1))
      if(i>0)page.innerHTML='<div class="running"><span>'+(n>1?'LECTURE &nbsp; 0'+(n-1):'FIRST READING')+'</span><span>'+heading+'</span></div>'
      const body=document.createElement('div')
      body.className='pagebody'
      body.style.cssText='font-size:'+font+'px;--gap:'+Math.floor(gap*100)/100+'px'
      body.append(...blocks.slice(i,end))
      page.append(body)
      const foot=document.createElement('div')
      foot.className='folio'
      const links='<span><a href="#contents">CONTENTS</a> &nbsp; / &nbsp; <a href="#fig-route">PROOF MAP</a>'+
        (maps[n]&&maps[n]!=='route'?' &nbsp; / &nbsp; <a href="#fig-'+maps[n]+'">LECTURE DIAGRAM</a>':'')+'</span>'
      foot.innerHTML=(n?links:'<span>Companion to the review draft of 22 December 2026</span>')+'<b>'+pageNo+'</b>'
      page.append(foot)
      main.append(page)
      usage.push(Math.round(body.getBoundingClientRect().height))
      sizes.push(gap)
      i=end
    }
    chapters.push(usage.join(' / '))
    container.remove()
    article.remove()
  }
  for(const link of document.querySelectorAll('.toc a')) link.querySelector('small').textContent=beginnings[link.hash.slice(1)]
  const over=[]
  for(const [i,p] of [...main.children].entries()){
    const body=p.querySelector('.pagebody')
    if(body.getBoundingClientRect().height>902)over.push([i+1,body.getBoundingClientRect().height])
    for(const el of body.children){
      if(el.scrollWidth>el.clientWidth+2)over.push([i+1,el.scrollWidth-el.clientWidth,el.innerText.slice(0,30)])
    }
  }
  const figurePages=Object.fromEntries([...main.querySelectorAll('figure')].map(f=>
    [f.id.slice(4),[...main.children].indexOf(f.closest('.page'))+1]))
  return {pages:pageNo,chapters,figurePages,scaled,over,lost:count-document.querySelectorAll('math').length}
}
