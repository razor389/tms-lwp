// Reader enhancements. The complete text and static chart also work without JS.
const slider=document.getElementById('sigma')
function show(s,label) {
  const [q,t]=margins(s)
  const at=(id,values)=>{
    for (const [key,n] of Object.entries(values)) document.getElementById(id).setAttribute(key,n)
  }
  const x=mx(s)
  at('marker',{d:'M'+x+' 34 V281'})
  at('marklabel',{x})
  at('axislabel',{'text-anchor':x<267?'end':'start',x:x<267?842:88})
  at('mq',{cx:x,cy:my(q)})
  at('mt',{cx:x,cy:my(t)})
  document.getElementById('marklabel').textContent=label
  document.getElementById('sigmavalue').textContent=label
  const num=g=>Math.abs(g)<1e-8?'0':g.toFixed(5).replace('-','−')
  const message=Math.min(q,t)>1e-8?'Both sums have power decay.':
     (Math.abs(Math.min(q,t))<1e-8?'One exponent is zero. The bound gives no power gain.':
         q<0?'The weighted slope estimate grows.':'The second form estimate grows.')
  document.getElementById('readout').textContent='Slope '+num(q)+'   ·   Second form '+num(t)+'   ·   '+message
}
function preset(key){
  const [a,b]=key.split('/').map(Number)
  slider.value=String(a/b)
  show(a/b,key)
}
slider.addEventListener('input',()=>show(+slider.value,Number(slider.value).toFixed(4)))
for(const b of document.querySelectorAll('[data-set]')) b.addEventListener('click',()=>preset(b.dataset.set))
preset('11/18')

const speed=document.getElementById('speed')
function setTilt(){
  const v=Number(speed.value), {n,left,right,attrs}=tiltModel(v)
  for(const [id,obj] of Object.entries(attrs))
    for(const [key,value] of Object.entries(obj))document.getElementById(id).setAttribute(key,value)
  const print=x=>x.toFixed(3).replace('-','−')
  document.getElementById('vlabel').textContent=v.toFixed(2)
  const type=v<1?'timelike':v>1?'spacelike':'null'
  document.getElementById('tiltreadout').textContent=
    'Q = '+print(2-v*v)+'   ·   n = '+print(n)+'   ·   ∂ₜ is '+type+
    '. The two coordinate speeds are '+print(left)+' and '+print(right)+'.'
}
speed.addEventListener('input',setTilt)
for(const button of document.querySelectorAll('[data-tilt]'))button.addEventListener('click',()=>{
  speed.value=button.dataset.tilt
  setTilt()
})
setTilt()

for(const box of document.querySelectorAll('g[data-topic]')){
  const target=document.getElementById(box.dataset.topic)
  const link=document.createElementNS(box.namespaceURI,'a')
  link.setAttribute('href','#'+target.id)
  link.setAttribute('tabindex','0')
  link.setAttribute('aria-label',target.textContent)
  box.querySelector('title').textContent=target.textContent
  box.before(link)
  link.append(box)
  target.tabIndex=-1
}
for(const button of document.querySelectorAll('.actions button')){
  const drawing=button.closest('figure').querySelector('.drawing')
  button.addEventListener('click',()=>{
    const large=drawing.classList.toggle('large')
    button.setAttribute('aria-pressed',String(large))
    button.textContent=large?'Fit to width':'Enlarge'
    drawing.tabIndex=large?0:-1
    drawing.scrollLeft=(drawing.scrollWidth-drawing.clientWidth)/2
  })
}
document.body.classList.add('interactive')

const sections=[...document.querySelectorAll('article')]
function highlight(){
  const current=sections.filter(e=>e.getBoundingClientRect().top<window.innerHeight*.27).pop()||sections[0]
  for(const a of document.querySelectorAll('aside a')){
    if(a.getAttribute('href')==='#'+current.id) a.setAttribute('aria-current','location')
    else a.removeAttribute('aria-current')
  }
}
function fit(){
  for(const eq of document.querySelectorAll('.formula')){
    const math=eq.querySelector('.katex-display')
    math.style.fontSize=''
    if(math.scrollWidth>eq.clientWidth-6){
      math.style.fontSize=Math.max(.79,(eq.clientWidth-8)/math.scrollWidth)+'em'
      if(math.scrollWidth>eq.clientWidth) {
        eq.tabIndex=0
        eq.setAttribute('aria-label','Scrollable equation')
      }
    }
  }
  highlight()
}
addEventListener('scroll',highlight,{passive:true})
addEventListener('resize',fit)
document.fonts.ready.then(fit)
