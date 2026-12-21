# Catalog de pornire

| Intenție | Export și director | Decizie |
| --- | --- | --- |
| Clarificare din defocalizare | SoftBlurIn, soft-blur-in | Folosește blur mic pe titluri scurte. Evită desenul fin al etichetelor. |
| Litere care urcă | PerCharacterRise, per-character-rise | Reglează distance pentru ritm. Verifică literele cu semne deasupra și dedesubt. |
| Continuarea unei panoramări | ShortSlideRight, short-slide-right | Verifică distance și staggerDelay. Evită schimbarea direcției fără motiv. |
| Scriere într-un câmp | Typewriter, typewriter | Verifică charsPerSecond și cursor. Leagă fiecare caracter de apăsarea corectă. |

Consultă [catalogul](https://remocn.dev/docs) și [registrul](https://github.com/Remocn/remocn/blob/main/registry/remocn/registry.json) înainte de alegerea unei versiuni. Dacă proiectul are deja registrul configurat, adaugă strict elementele necesare prin fluxul său de import. Verifică rezultatul pentru dependențele interne, în special frame-rate, glide și timeline.

## Două titluri sincronizate

Exemplul presupune aliasul @ configurat către directorul unde sunt instalate componentele. Pune secvente.mjs lângă componenta de mai jos. Folosește fondul proiectului și păstrează o zonă pentru text. Configurează fontul efectiv din componentă.

```jsx
import React from "react"
import {Sequence, useVideoConfig} from "remotion"
import {SoftBlurIn} from "@/components/remocn/soft-blur-in"
import {PerCharacterRise} from "@/components/remocn/per-character-rise"
import {secvente} from "./secvente.mjs"

const biblioteca = {SoftBlurIn, PerCharacterRise}
export function Titluri() {
  const {fps, durationInFrames, width} = useVideoConfig()
  const plan = secvente([
    {component:"SoftBlurIn", text:"Ghimbir"},
    {component:"PerCharacterRise", text:"și mango."}
  ], fps, durationInFrames)
  return plan.map(({component, text, from, durationInFrames:n}) => {
    const Titlu = biblioteca[component]
    return <Sequence key={from} from={from} durationInFrames={n}>
      <div style={{position:"absolute",inset:"55% 12% 25% 8%"}}>
        <Titlu text={text} fontSize={Math.round(width*0.065)} color="#FFF4DA" />
      </div>
    </Sequence>
  })
}
```

Planificatorul consideră un decalaj de un cadru la 30 fps între caractere și o intrare de 27 sau 21 de cadre pentru ultimul caracter. Transformă timpul în cadrele proiectului, rezervă cadrul stabil și o pauză de lectură. Câmpul stabil conține indexul absolut. Se pot afla timpii reali în [SoftBlurIn](https://github.com/Remocn/remocn/blob/main/registry/remocn/soft-blur-in/timeline.ts) și [PerCharacterRise](https://github.com/Remocn/remocn/blob/main/registry/remocn/per-character-rise/timeline.ts). La versiuni diferite, schimbări de viteză sau timing personalizat recalculează din sursa locală. În exemplu titlurile dispar după pauză. Păstrează imaginea principală în fundal.

## Referință

[Postarea analizată](https://www.instagram.com/reel/DhATeHBNoH4/) · [Proiectul prezentat](https://github.com/remocn/remocn)
