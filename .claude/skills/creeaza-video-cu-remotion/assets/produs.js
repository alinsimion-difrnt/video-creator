import {createElement as h, Fragment} from "react"
import {AbsoluteFill, Composition, Img, registerRoot, staticFile, useCurrentFrame, useVideoConfig} from "remotion"

const smooth = x => {
  const u = Math.max(0, Math.min(1, x))
  return u*u*(3 - 2*u)
}
export function stare(f, frames) {
  if (!Number.isInteger(frames) || frames < 2) throw Error("Durată insuficientă")
  const t = f/(frames-1)
  const enter = smooth(t/0.18)
  const finish = smooth((t-0.64)/0.12)
  return {
    scale: 0.82 + 0.18*enter + 0.04*Math.sin(t*Math.PI)**2,
    turn: -16*(1-enter) + 4*Math.sin(2*Math.PI*t),
    showTitle: 1 - smooth((t-0.49)/0.12),
    showEnd: finish,
    travel: 1 - enter
  }
}

function Citrice({size, color, paper}) {
  const slice = i => h("path", {key:i, d:"M 50 50 L 50 9 A 41 41 0 0 1 78.99 21.01 Z",
    fill:color, stroke:paper, strokeWidth:2, strokeLinejoin:"round", transform:"rotate("+45*i+" 50 50)"})
  return h("svg", {width:size, height:size, viewBox:"0 0 100 100"},
    h("circle",{cx:50,cy:50,r:48,fill:paper,stroke:color,strokeWidth:3}),
    Array.from({length:8},(_,i)=>slice(i)), h("circle",{cx:50,cy:50,r:4,fill:paper}))
}

export function Produs({titlu, final, imagine, fundal, accent, cerneala, font}) {
  const {width:w, height:hgt, durationInFrames:frames} = useVideoConfig()
  const f = useCurrentFrame()
  const s = stare(f,frames)
  const v = hgt > w
  const side = Math.round(Math.min(w,hgt)*(v ? 0.65 : 0.68))
  const centerY = v ? 0.385 : 0.5
  const area = {position:"absolute", top:(v ? 0.59 : 0.24)*hgt, height:(v ? 0.195 : 0.52)*hgt,
    left:(v ? 0.10 : 0.5)*w, width:(v ? 0.76 : 0.425)*w, textAlign:v ? "center" : "left",
    display:"flex",alignItems:"center", justifyContent:v ? "center" : "flex-start", fontWeight:800,
    lineHeight:1.04,fontSize:Math.round(Math.min(w,hgt)*0.092),overflowWrap:"anywhere"}
  const product = {position:"absolute", width:side,height:side, left:(v ? 0.48 : 0.26)*w-side/2,
    top:hgt*centerY-side/2+s.travel*side*0.1, transform:"rotate("+s.turn+"deg) scale("+s.scale+")"}
  return h(AbsoluteFill,{style:{backgroundColor:fundal,color:cerneala,fontFamily:font}},
    h("div",{style:product},imagine ? h(Img,{src:staticFile(imagine), style:{width:"100%",height:"100%",objectFit:"contain"}})
      : h(Citrice,{size:side,color:accent,paper:fundal})),
    h("div",{style:{...area,opacity:s.showTitle}},titlu),
    h("div",{style:{...area,opacity:s.showEnd,transform:"translateY("+(1-s.showEnd)*36+"px)"}},final))
}
const defaults = {titlu:"Ce pui în pahar?",final:"Lămâie și gheață.",imagine:"",fundal:"#FFF4DA",
  accent:"#EC541B",cerneala:"#17392F",font:"Arial, sans-serif"}
export function Root() {
  const comp = (id,width,height) => h(Composition,{id,width,height,component:Produs,fps:30,durationInFrames:180,defaultProps:defaults})
  return h(Fragment,null,comp("ProdusVertical",1080,1920),comp("ProdusOrizontal",1920,1080))
}
registerRoot(Root)
