// The functions below also run offline in the reader. All coordinates are in viewBox units.
function plot(name, control) {
  const ink="#243c51", teal="#086064", rust="#a44523", grid="#cad8db", light="#e0f0ed"
  let out=""
  function line(x,y,X,Y,c=grid,w=1,dash=""){
    out+='<line x1="'+x+'" y1="'+y+'" x2="'+X+'" y2="'+Y+'" stroke="'+c+'" stroke-width="'+w+'" stroke-dasharray="'+dash+'"/>'
  }
  function label(x,y,t,c=ink,align="start",size=14){
    out+='<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+c+'" text-anchor="'+align+'">'+t+'</text>'
  }
  function poly(pts,fill,s="none",w=1){
    out+='<polygon points="'+pts.map(p=>p.join(",")).join(" ")+'" fill="'+fill+'" stroke="'+s+'" stroke-width="'+w+'"/>'
  }
  function dot(x,y,c){
    out+='<circle cx="'+x+'" cy="'+y+'" r="4.5" fill="'+c+'" stroke="white" stroke-width="1"/>'
  }
  let height=156
  if(name==="slices"){
    const c=control, eps=0.13
    for(let i=0;i<2;i++){
      const a=i?0:c, x0=i?399:62, x1=x0+220, y=t=>77-57*t
      const lo=y(-a-eps), hi=y(a+eps)
      label(x0,13,i?"ε = 0.13":"c = "+c.toFixed(2),teal)
      poly([[x0,lo],[x1,y(a-eps)],[x1,hi],[x0,y(-a+eps)]],light,teal,1.6)
      for(let n=-4;n<=4;n++)line(x0,y(n/4),x1,y(n/4),n===0?ink:grid,1,n===0?"":"3 3")
      line(x0-10,hi,x0-10,lo,rust,4)
      for(const t of [hi,lo])line(x0-16,t,x0-4,t,rust,1.5)
      line(x0+110,20,x0+110,134,ink)
      label(x0+119,27,i?"τ":"t")
      label(x1+6,81,"x₁")
      label(x0+110,153,(i?"Tilted time":"Graph time")+"    ·    length "+(2*(a+eps)).toFixed(2),rust,"middle")
      label(x0,94,"−1",ink,"middle",12)
      label(x1,94,"1",ink,"middle",12)
    }
  }else if(name==="pulse"){
    height=136
    const X=t=>128+530*t
    for(const [i,y] of [[0,49],[1,103]]){
      label(5,y+4,i?"Equal mass":"Equal time")
      poly([[X(.4),y-18],[X(.45),y-18],[X(.45),y+18],[X(.4),y+18]],"#f7e3d6")
      line(X(0),y,X(1),y,ink,1.6)
      for(let k=0;k<=(i?12:8);k++){
        const u=k/8,t=i?(u<=.4?u:u<=.95?.4+(u-.4)/11:u-.5):u
        line(X(t),y-11,X(t),y+11,t>.4&&t<.45?rust:teal,2.1)
      }
    }
    label(X(.425),17,"Pulse",rust,"middle")
    label(X(0),134,"0",ink,"middle")
    label(X(1),134,"1",ink,"middle")
    label(X(.72),19,"Mass per cut  1/8",teal)
  }else if(name==="sector"){
    height=171
    const k=control,angle=Math.acos(1-1/k),u=105,v=92
    const point=(r,t)=>[u+r*Math.cos(t),v-r*Math.sin(t)]
    const arc=(r,a)=>Array.from({length:61},(_,i)=>point(r,-a+2*a*i/60))
    for(const r of [120,163])poly([...arc(r,.45),...arc(r+1,.45).reverse()],grid)
    poly([...arc(120,angle),...arc(163,angle).reverse()],light,teal,1.6)
    for(const t of [angle,-angle])line(u,v,...point(181,t),teal,1.5)
    line(69,v,309,v,ink);line(u,15,u,163,ink)
    label(112,23,"ξ₂");label(312,v+4,"ξ₁")
    label(188,18,"Input sector",teal)
    label(218,112,"λ");label(275,157,"(1 + c)λ")
    const X=t=>507+202*t,Y=h=>142-87*h
    const cap=.67
    poly([[X(-angle),Y(0)],[X(-angle),Y(1)],[X(angle),Y(1)],[X(angle),Y(0)]],light)
    line(X(-cap),Y(0),X(cap),Y(0),ink);line(X(0),Y(0),X(0),20,ink)
    line(X(-cap),Y(1),X(cap),Y(1),rust,1.4,"4 3");label(X(-cap)-6,Y(1)+4,"1",rust,"end")
    const span=Math.min(cap,Math.acos(1-1.34/k))
    const pts=Array.from({length:100},(_,i)=>{const t=span*(2*i/99-1);return [X(t),Y(k*(1-Math.cos(t)))]})
    out+='<polyline points="'+pts.map(p=>p.join(",")).join(" ")+'" fill="none" stroke="'+teal+'" stroke-width="2.4"/>'
    for(const sign of [-1,1])dot(X(sign*angle),Y(1),rust)
    label(510,15,"Phase size at ρ = λ",teal,"middle")
    label(X(cap)+4,146,"θ")
    label(510,166,"Half-angle  "+angle.toFixed(3)+" radians",teal,"middle")
  }else if(name==="scales"){
    height=179
    const X=t=>52+540*(t-1/3),Y=t=>86-201*t, theta=control/12
    for(let i=-2;i<=2;i++){
      const val=i/6
      line(X(1/3),Y(val),X(1),Y(val),i===0?ink:grid)
      label(41,Y(val)+4,["−1/3","−1/6","0","1/6","1/3"][i+2],ink,"end",13)
    }
    for(const t of [1/3,2/3,1])line(X(t),Y(1/3),X(t),Y(-1/3))
    for(const [f,c] of [[t=>t/2-1/3,teal],[t=>2/3-t,rust]]){
      line(X(1/3),Y(f(1/3)),X(1),Y(f(1)),c,2.5)
      dot(X(theta),Y(f(theta)),c)
    }
    line(X(theta),Y(1/3),X(theta),Y(-1/3),ink,1,"3 4")
    label(X(1/3),174,"1/3",ink,"middle");label(X(2/3),174,"2/3",ink,"middle");label(X(1),174,"1",ink,"middle")
    label(444,174,"θ")
    label(445,36,"Ray bound",teal);label(445,58,"θ/2 − 1/3",teal,"start",17)
    label(445,110,"Wave error",rust);label(445,132,"2/3 − θ",rust,"start",17)
  }
  return '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'+
     ({slices:"Time projections of a slanted strip",pulse:"Time cuts concentrating inside a short pulse",sector:"Fourier sector and phase size versus angle",scales:"Frequency exponents meeting at two thirds"})[name]+
     '" viewBox="0 0 684 '+height+'" style="display:block;width:100%;font-family:Segoe UI,Arial,sans-serif">'+out+'</svg>'
}
function controls() {
  document.querySelectorAll("figure input").forEach(input=>{
    const box=input.closest("figure")
    input.addEventListener("input",()=>{
      const v=Number(input.value), name=box.dataset.chart
      box.querySelector("svg").outerHTML=plot(name,v)
      box.querySelector("output").textContent=name==="scales"?
        "θ = "+v+"/12     ·     rays "+((v-8)/24).toFixed(3)+"     ·     wave "+((8-v)/12).toFixed(3):input.value
    })
  })
}
const options={slices:["Tilt c",.05,.8,.05,.6],sector:["Frequency × time",16,128,4,32],scales:["Smoothing power",4,12,1,8]}
function figure(name,caption){
  const [label,min,max,step,value]=options[name]||[]
  const input=label?'<label>'+label+'<input aria-label="'+label+'" type="range" min="'+min+'" max="'+max+'" step="'+step+'" value="'+value+'"><output>'+(name==="scales"?"θ = 8/12     ·     rays 0.000     ·     wave 0.000":value)+'</output></label>':""
  return '<figure data-chart="'+name+'">'+plot(name,value)+input+'<figcaption>'+caption+'</figcaption></figure>'
}
module.exports={figure,script:"("+controls.toString()+")()\n"+plot.toString()}
