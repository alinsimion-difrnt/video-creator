// Durate din cele două timeline-uri la 30 fps, speed=1, fără timing personalizat.
const durate = new Map([["SoftBlurIn",27],["PerCharacterRise",21]])
export function secvente(lista, fps=30, limita=Infinity) {
  if (!Number.isFinite(fps) || fps<=0 || !Array.isArray(lista) || !lista.length) throw Error("Verifică lista și fps")
  if (limita!==Infinity && (!Number.isInteger(limita) || limita<=0)) throw Error("Limita trebuie dată în cadre")
  let from=0
  return lista.map(({component,text,pauza=1.1})=>{
    if (!durate.has(component) || typeof text!=="string" || !text.trim() ||
        !Number.isFinite(pauza) || pauza<0) throw Error("Verifică titlul, componenta și pauza")
    const titlu=text.trim().normalize("NFC")
    const stabil=Math.ceil((Array.from(titlu).length-1+durate.get(component))*fps/30)
    const durationInFrames=stabil+1+Math.ceil(pauza*fps)
    const row={component,text:titlu,from,durationInFrames,stabil:from+stabil}
    from+=durationInFrames
    if(from>limita) throw Error("Titlurile necesită cel puțin "+from+" cadre")
    return row
  })
}
