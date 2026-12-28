// Original vector figures for both the notes and the offline reader.
const ink = '#183344', teal = '#006855', rust = '#ac4724', gray = '#526977'
const text = (x,y,t,size=20,c=ink,anchor='middle',extra='') =>
  '<text x="'+x+'" y="'+y+'" fill="'+c+'" font-size="'+size+'" text-anchor="'+anchor+'" '+extra+'>'+t+'</text>'
const path = (d,c=gray,w=1.6,extra='') =>
  '<path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+w+'" '+extra+'/>'
const dot = (x,y,c,extra='') => '<circle cx="'+x+'" cy="'+y+'" r="5.6" stroke="white" stroke-width="2" fill="'+c+'" '+extra+'/>'
const arrow = (d) => path(d,gray,1.7,'marker-end="url(#tip)"')
const drawing = (h,desc,body) => ({
  h, svg:'<svg role="img" aria-label="'+desc+'" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 '+h+'" width="900" height="'+h+'" font-family="Segoe UI, Arial, sans-serif">'+body+'</svg>'
})
const bold='font-weight="600"'
const argument = drawing(235,'Scalar waves and div–curl energy meet in the spatial output estimate, followed by the return to initial energy.',
  '<defs><marker id="tip" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7" fill="'+gray+'"/></marker></defs>'+
  path('M14 18 V92',teal,4)+path('M14 141 V215',rust,4)+
  text(34,44,'Scalar waves',24,teal,'start',bold)+text(34,75,'Corrected phase · §§3–4',19,gray,'start')+
  text(34,167,'One-forms',24,rust,'start',bold)+text(34,198,'Frame and current · §5',19,gray,'start')+
  arrow('M280 55 H300 Q315 55 326 71 L348 105 H377')+
  arrow('M280 178 H300 Q315 178 326 162 L348 128 H377')+
  '<rect x="387" y="57" width="229" height="121" rx="6" fill="#e7f2ef"/>'+
  text(501,91,'Compare at',21,ink)+text(501,118,'one time',21,ink,'middle',bold)+
  text(501,154,'Spatial output · §§6–7',18,teal)+
  arrow('M622 117 H681')+
  text(795,94,'Sum intervals',22,ink,'middle',bold)+text(795,122,'Recover energy',22,ink,'middle',bold)+
  text(795,154,'§8',19,gray))

const cone = drawing(282,'A unit-speed domain of dependence, with initial radius rho and later radius rho minus h.',
  '<polygon points="144,224 314,69 566,69 736,224" fill="#e7f2ef"/>'+
  '<path d="M342 69 L172 224 H512Z" fill="#bfded5"/>'+
  path('M80 224 H810 M80 69 H810','#aabfbe',1.4)+
  path('M144 224 L314 69 M566 69 L736 224',teal,2.8)+
  path('M342 69 L172 224 M342 69 L512 224',rust,2.2,'stroke-dasharray="8 5"')+
  path('M440 40 V236',gray,1.6,'stroke-dasharray="4 6"')+
  path('M144 224 H736',teal,5)+path('M314 69 H566',teal,5)+
  dot(342,69,rust)+text(440,35,'later ball   ·   radius ρ − h',21,teal,'middle',bold)+
  text(440,262,'initial ball   ·   radius ρ',21,teal,'middle',bold)+
  text(339,166,'past of one',19,ink)+text(339,190,'observation',19,ink)+
  text(831,76,'t₀ + h',21,ink,'start')+text(831,231,'t₀',21,ink,'start'))

function margins(s) {
  const a=(1-s)/(1+s)
  return [0.75-a/2-s,1/12-a/3]
}
const mx=s=>90+752*(s-.56)/.10, my=g=>36+245*(.0625-g)/.09
function graph() {
  const s=11/18, [q,t]=margins(s)
  let b='<rect x="'+mx(.6)+'" width="'+(mx((1+Math.sqrt(17))/8)-mx(.6))+'" y="36" height="245" fill="#e3f1ed"/>'
  for(const g of [-.02,0,.02,.04,.06]){
    b+=path('M90 '+my(g)+' H842',g?'#ccd9da':ink,g?1.1:1.7)+text(73,my(g)+6,g.toFixed(2).replace('-','−'),17,gray,'end')
  }
  for(let i=56;i<=66;i+=2) {
    b+=text(mx(i/100),307,(i/100).toFixed(2),18,gray)
  }
  b+=text(878,306,'σ',23,ink)+text(88,21,'decay exponent',17,gray,'start','id="axislabel"')
  for(let c=0;c<2;c++) {
    const curve=Array.from({length:181},(_,i)=>{
      const v=.56+.1*i/180
      return (i?'L':'M')+mx(v).toFixed(2)+' '+my(margins(v)[c]).toFixed(2)
    }).join(' ')
    b+=path(curve,c?rust:teal,3.3,c?'stroke-dasharray="10 5"':'')
  }
  b+=text(202,52,'slope',21,teal,'start',bold)+text(816,130,'second form',21,rust,'end',bold)+
     path('M'+mx(s)+' 34 V281',gray,1.4,'stroke-dasharray="4 4" id="marker"')+
     text(mx(s),22,'11/18',18,ink,'middle','id="marklabel" '+bold)+
     dot(mx(s),my(q),teal,'id="mq"')+dot(mx(s),my(t),rust,'id="mt"')
  return drawing(324,'The weighted slope margin decreases with sigma, while the second form margin increases. They are both positive between 0.6 and about 0.6404.',b)
}
module.exports={figures:{argument,cone,powers:graph()},margins,mx,my}
