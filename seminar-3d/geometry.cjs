// Geometry in the coordinate planes indicated in the captions.
// Positive drawing lengths are used only for Euclidean cross sections.
const ink='#183344',sea='#006855',clay='#a34220',gray='#536d79',pale='#dbe6e6'
const bold='font-weight="600"'
const dash='stroke-dasharray="6 6"'
const label=(x,y,s,c=ink,size=21,align='middle',extra='')=>
  '<text x="'+x+'" y="'+y+'" fill="'+c+'" font-size="'+size+'" text-anchor="'+align+'" '+extra+'>'+s+'</text>'
const path=(d,c=gray,w=2,more='')=>'<path d="'+d+'" stroke="'+c+'" stroke-width="'+w+'" fill="none" '+more+'/>'
const point=(x,y,c=ink)=>'<circle cx="'+x+'" cy="'+y+'" r="5" fill="'+c+'" stroke="white" stroke-width="1.5"/>'
const segment=(x,y,a,b,c=gray,w=1.6,more='')=>path('M'+x+' '+y+' L'+a+' '+b,c,w,more)
function fig(key,h,desc,draw){
  const colors=[sea,clay,ink,gray]
  const end=c=>'marker-end="url(#'+key+'-arr'+colors.indexOf(c)+')"'
  const arrow=(d,c=sea,w=3,more='')=>path(d,c,w,end(c)+' '+more)
  const defs=colors.map((c,i)=>'<marker id="'+key+'-arr'+i+'" markerWidth="10" markerHeight="10" '+
    'viewBox="0 0 10 10" refX="8.4" refY="5" orient="auto"><path d="M1 2 L9 5 L1 8 L3 5Z" fill="'+c+'"/></marker>').join('')
  const svg='<svg role="img" aria-label="'+desc+'" xmlns="http://www.w3.org/2000/svg" width="900" height="'+h+'" viewBox="0 0 900 '+h+'" font-family="Segoe UI, Arial, sans-serif"><defs>'+defs+'</defs>'+draw(arrow)+'</svg>'
  return {svg,h}
}
const lift=fig('lift',394,'The vertical vector is the sum of a green tangent vector and a rust normal vector at a point of the spatial graph.',a=>
  segment(218,382.75,655,55,gray,1.6,dash)+
  path('M240 382.495 Q510 87.655 780 317.695',ink,3)+
  path('M210.2 128.6 L335 35 L459.8 201.4',gray,1.8,dash)+
  path('M323 279 L339 267 L351 283',gray,1.5)+
  a('M335 295 V35',ink,3.3)+a('M335 295 L210.2 128.6',clay,3.5)+
  a('M335 295 L459.8 201.4',sea,3.5)+point(335,295)+
  label(319,37,'Z',ink,24,'end',bold)+label(197,125,'normal part',clay,22,'end',bold)+
  label(483,193,'tangent part',sea,22,'start',bold)+label(313,304,'P',ink,21,'end',bold)+
  label(670,59,'tangent line',gray,20,'start')+label(779,353,'height graph',ink,21,'end')+
  label(28,344,'time slope = 0',gray,18,'start')+label(28,370,'spatial slope = 3/4',gray,18,'start'))

// Orthographic views of actual height functions, sampled on the same grid.
const bending=fig('bending',451,'The first graph is a parabolic cylinder with straight transverse rulings. The second graph has opposite concavities along the two axes.',()=>{
  const patch=(center,saddle)=>{
    const xy=(x,y)=>[center+115*x+76*y,247+64*x-67*y-54*(x*x-(saddle?y*y:0))]
    const coords=(x,y)=>xy(x,y).map(t=>+t.toFixed(2)).join(',')
    let s=label(center,30,saddle?'Saddle data':'Travelling profile',ink,23,'middle',bold)
    for(let j=8;j>-8;j--)for(let i=-8;i<8;i++){
      const p=(a,b)=>coords((i+a)/8,(j+b)/8)
      const corners=[p(0,0),p(1,0),p(1,-1),p(0,-1)].join(' ')
      const shade=92+(i-j)/3
      s+='<polygon points="'+corners+'" stroke="#7a9f9c" stroke-width="0.9" stroke-linejoin="round" fill="hsl(168 32% '+shade+'%)"/>'
    }
    const curve=axis=>Array.from({length:65},(_,i)=>{
      const u=(i-32)/32
      return (i?'L':'M')+coords(axis?0:u,axis?u:0)
    }).join(' ')
    s+=path(curve(0),sea,4)+path(curve(1),clay,4)+point(...xy(0,0))+
       label(center+119,282,'x¹',sea,22,'start',bold)+
       label(center+87,saddle?238:178,'x²',clay,22,'start',bold)+
       label(center,436,saddle?'Opposite curvatures':'One straight direction',ink,21)
    return s
  }
  return patch(222,false)+segment(450,12,450,440,pale)+patch(676,true)
})

// Same line z=s/2 in the two panels. Orthogonal projection sends (1,0)
// to (4/5,2/5) for the positive metric, and (4/3,2/3) for Minkowski.
const transport=fig('transport',351,'The same tilted line in two metrics. The projection of a horizontal unit vector has a smaller spatial length or a larger proper time.',a=>{
  const one=(x,time)=>{
    const p=time?280:168,y=252
    return label(x+163,28,time?'Time and height':'Space and height',ink,22,'middle',bold)+
     path('M'+(x-26)+' '+y+' h394 M'+x+' 277 V63',gray,1.4)+
     label(x-13,77,'z',gray,20,'end')+label(x+364,277,time?'t':'x',gray,20)+
     segment(x-21,y+10.5,x+350,y-175,gray,1.8,dash)+
     a('M'+x+' '+y+' h210',ink,3.3)+
     a('M'+(x+210)+' '+y+' L'+(x+p)+' '+(y-p/2),clay,3.1)+
     a('M'+x+' '+y+' l'+p+' '+(-p/2),sea,3.5)+
     point(x,y)+point(x+p,y-p/2,sea)+
     label(x+124,y+29,'old vector',ink,20,'middle',bold)+
     label(x+(time?163:96),time?139:159,'projection',sea,21,'middle',bold)+
     label(x+(time?267:220),207,'normal',clay,20,'start')+
     label(x+163,329,time?'Proper time grows by cosh ρ':'Length shrinks by cos ϑ',ink,21)
  }
  return one(60,false)+segment(450,12,450,340,pale)+one(511,true)
})

// Equal coordinate units in each panel. The old and new top lines correspond
// to t=1, hence tau=n. The two central arrows have the same time component.
function tiltModel(v){
  const n=Math.sqrt(1-v*v/2), beta=v/2
  const left=-beta-n/Math.SQRT2,right=-beta+n/Math.SQRT2
  const L=215,R=673,d=177,y=279,Y=y-d,Z=y-d*n
  const coord=R+d*Math.SQRT2*beta
  const attrs={
    physicalCone:{d:'M'+(L+d*left)+' '+Y+' L'+L+' '+y+' L'+(L+d*right)+' '+Y+' Z'},
    newCone:{d:'M'+(R-d*n)+' '+Z+' L'+R+' '+y+' L'+(R+d*n)+' '+Z+' Z'},
    physicalT:{d:'M'+L+' '+y+' L'+(L-d*beta)+' '+Y},
    shiftedSlice:{d:'M461 '+Z+' H884'},
    normalT:{d:'M'+R+' '+y+' V'+Z},
    oldTime:{d:'M'+R+' '+y+' L'+coord+' '+Z},
    labelT:{x:L-d*beta-8,y:Y-12},labelV:{x:coord+9,y:Z-10},labelN:{x:R-9,y:Z-10},
    labelSlice:{x:467,y:Z-10}
  }
  return {n,beta,left,right,attrs}
}
const tilt=fig('tilt',357,'Light cones in the original and normalized coordinates. The change of coordinates preserves horizontal time slices.',a=>{
  const spec=tiltModel(1.2).attrs
  const id=k=>'id="'+k+'"'
  const cone=k=>'<path '+id(k)+' d="'+spec[k].d+'" fill="#e0f1eb" stroke="'+sea+'" stroke-width="2.8"/>'
  const tag=(k,s,c,align)=>label(spec[k].x,spec[k].y,s,c,21,align,id(k)+' '+bold)
  return label(215,29,'Original coordinates',ink,23,'middle',bold)+label(674,29,'Normalized coordinates',ink,23,'middle',bold)+
    segment(447,10,447,347,pale)+path('M13 102 H423 M13 279 H423 M461 279 H884',gray,1.4)+
    path(spec.shiftedSlice.d,gray,1.4,id('shiftedSlice'))+
    cone('physicalCone')+cone('newCone')+
    a(spec.physicalT.d,ink,2.8,id('physicalT'))+a(spec.normalT.d,ink,2.8,id('normalT'))+
    a('M215 279 V102',clay,2.7,dash)+a(spec.oldTime.d,clay,2.7,dash+' '+id('oldTime'))+
    point(215,279)+point(673,279)+tag('labelT','nT',ink,'end')+label(227,90,'∂ₜ',clay,22,'start',bold)+
    tag('labelV','∂ₜ',clay,'start')+tag('labelN','nT',ink,'end')+
    label(414,94,'t = 1',gray,19,'end')+label(467,spec.labelSlice.y,'τ = n',gray,19,'start',id('labelSlice'))+
    label(415,304,'x¹',gray,20,'end')+label(876,304,'y¹',gray,20,'end')+
    label(215,338,'speeds   −β ± n/√2',sea,22)+label(675,338,'speeds   −1  and  +1',sea,22)
})
const sheet=fig('sheet',384,'A flat outgoing light cone with one spatial coordinate suppressed, and the decomposition of L as the sum of T and N.',a=>{
  const section=(y,r)=>'<ellipse cx="208" cy="'+y+'" rx="'+r+'" ry="'+r*.224+'" fill="#deefeb" fill-opacity=".7" stroke="'+sea+'" stroke-width="2"/>'
  return segment(445,12,445,375,pale)+
    '<path d="M208 322 L30 70 H386 Z" fill="#e8f2f0"/>'+
    path('M30 70 L208 322 L386 70',gray,1.8)+section(70,178)+section(168,178*(322-168)/252)+
    a('M208 322 L386 70',clay,3)+
    a('M208 322 V25',ink,1.9,dash)+point(208,322)+
    label(191,26,'t',ink,21)+label(328,234,'ray',clay,21,'start',bold)+path('M319 223 L292 203',clay,1.5)+
    label(200,217,'section at time t',sea,19,'end')+path('M138 197 L148 185',sea,1.4)+
    label(208,364,'A regular level away from the tip',ink,19)+
    path('M505 265 H844 M674 308 V39',gray,1.4)+
    path('M522 265 V113 H826 V265',gray,1.5,dash)+
    a('M674 265 L522 113',gray,2.6)+a('M674 265 L826 113',clay,3.6)+
    a('M674 265 V113',ink,3.2)+a('M674 265 H826',sea,3.2)+point(674,265)+
    label(522,90,'T − N',gray,22)+label(816,90,'L = T + N',clay,22,'middle',bold)+
    label(655,151,'T',ink,22,'end',bold)+label(780,298,'N',sea,22,'middle',bold)+
    label(674,364,'Normal plane of a section',ink,19)
})

const strip=fig('strip',361,'For the flat phase the allowed directions form a belt or a polar cap. Their areas are proportional to the vertical heights marked on the sphere.',()=>{
  const one=(x,t,title,measure)=>{
    const r=119,y=176,h=.15,low=t-h,high=Math.min(1,t+h)
    const y0=y-r*high,y1=y-r*low
    const chord=z=>r*Math.sqrt(Math.max(0,1-z*z))
    const width=chord(low)
    return label(x,27,title,ink,21,'middle',bold)+
      '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="#f5f8f6" stroke="'+gray+'" stroke-width="1.7"/>'+
      '<path d="M'+(x-chord(high))+' '+y0+' H'+(x+chord(high))+
      ' A119 119 0 0 1 '+(x+width)+' '+y1+' H'+(x-width)+' A119 119 0 0 1 '+(x-chord(high))+' '+y0+' Z" fill="#9bd5c6"/>'+
      path('M'+(x-r)+' '+y+' h238 M'+x+' '+(y-r)+' v238',gray,1.4,dash)+
      path('M'+x+' '+y+' L'+(x+width)+' '+y1,clay,2.4)+point(x,y)+point(x+width,y1,clay)+
      path('M'+(x-chord(high))+' '+y0+' H'+(x+chord(high))+' M'+(x-width)+' '+y1+' H'+(x+width),sea,2.5)+
      path('M'+(x+chord(high))+' '+y0+' H'+(x+151)+' M'+(x+width)+' '+y1+' H'+(x+151),gray,1.3,dash)+
      path('M'+(x+142)+' '+y0+' h12 v'+(y1-y0)+' h-12',sea,2.6)+
      label(x+165,(y0+y1)/2+7,measure,sea,20,'start',bold)+label(x-15,52,'1',gray,16,'end')+
      label(x-13,202,'0',gray,17,'end')+label(x,335,t===1?'τ = R':'τ = 0.4 R',ink,21)
  }
  return one(171,.4,'Belt of directions','2ν/R')+one(628,1,'Cap near a generator','ν/R')+segment(450,14,450,346,pale)
})
const chord=fig('chord',344,'Spatial section of a graph and a frozen horizontal plane. The normal part of the chord is the Taylor error.',a=>
  path('M35 277.9303 Q434 264.6605 833 25.5544',ink,3)+
  path('M40 273 H825',gray,1.9,dash)+
  a('M115 273 L694 102',ink,2.5)+
  a('M115 273 H694',sea,3.4)+a('M694 273 V102',clay,3.3)+
  path('M677 273 v-17 h17',gray,1.4)+
  point(115,273)+point(694,102)+point(694,273,sea)+
  label(92,308,'X(P)',ink,22)+label(663,70,'X(R)',ink,22)+
  label(393,155,'ambient chord',ink,22,'middle','transform="rotate(-16.46 393 155)"')+
  label(413,307,'tangential projection',sea,22,'middle',bold)+
  label(717,172,'normal part',clay,21,'start',bold)+label(717,200,'of the chord',clay,20,'start')+
  label(77,129,'exact graph',ink,21,'start')+path('M143 140 L242 255.85',gray,1.5)+
  label(865,308,'frozen plane',gray,20,'end'))

const intervals=fig('intervals',347,'A density five times larger in the central third makes equal-mass intervals five times shorter there. A second partition halves the target mass.',()=>{
  const x=t=>211+660*t
  const ticks=[0,1/3,2/3,1]
  let b='<rect x="431" y="20" width="220" height="275" fill="#eef6f2"/>'+
       '<path d="M211 132 V111 H431 V27 H651 V111 H871 V132 Z" fill="#c7e6dc"/>'+
       path('M211 111 H431 V27 H651 V111 H871',sea,2.8)+
       path('M211 132 H871',gray,1.3)+label(187,76,'mass density',ink,21,'end',bold)+
       label(311,101,'1',sea,20)+label(544,54,'5',sea,20)+label(749,101,'1',sea,20)
  ticks.forEach((t,i)=>{
    b+=segment(x(t),132,x(t),300,gray,1.5,dash)+label(x(t),328,['0','1/3','2/3','1'][i],ink,20)
  })
  for(const [n,y] of [[7,165],[14,238]]){
    const map=j=>{const m=7*j/n;return x((m<=1?m:m<=6?1+(m-1)/5:m-4)/3)}
    b+=label(187,y+26,n+' intervals',ink,20,'end')
    for(let j=0;j<n;j++)b+='<rect x="'+map(j)+'" y="'+y+'" width="'+(map(j+1)-map(j))+'" height="39" fill="'+(n===7?(j%2?sea:'#62a99b'):(j%2?clay:'#d48c6d'))+'" stroke="#fff" stroke-width="1.6"/>'
  }
  return b
})
const restart=fig('restart',352,'Two paths differ by a small increment at time a plus h. The same constructed solution operator transports both states to tau.',a=>
  path('M118 293 H833 M118 285 V302 M449 285 V302 M807 285 V302',gray,1.8)+
  label(118,333,'a',ink,22)+label(449,333,'a + h',ink,22)+label(807,333,'τ',ink,22)+
  a('M118 192 Q235 75 449 82',clay,2.8)+
  a('M118 192 Q242 240 449 222',sea,2.8)+
  a('M449 82 Q638 40 807 100',clay,2.8)+
  a('M449 222 Q678 207 807 186',sea,2.8)+
  segment(449,93,449,210,gray,2,dash)+segment(807,110,807,175,gray,2,dash)+
  point(118,192)+label(100,198,'E(a)',ink,21,'end',bold)+
  label(247,69,'competitor',clay,21)+label(250,261,'restart for h',sea,20)+
  label(449,48,'E(a + h)',clay,21,'middle',bold)+
  label(449,257,'restarted state',sea,21,'middle',bold)+label(461,157,'o(h)',gray,20,'start')+
  label(657,125,'same remaining',ink,19)+label(657,152,'evolution',ink,19)+
  label(806,69,'G(a + h)',clay,21,'middle',bold)+label(807,220,'G(a)',sea,21,'middle',bold))
module.exports={geometry:{lift,bending,tilt,transport,sheet,strip,chord,intervals,restart},tiltModel}
