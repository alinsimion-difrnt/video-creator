---
name: creeaza-video-cu-remotion
description: Construiește și randează video prin cod în React cu Remotion. Folosește când se cer compoziții Remotion, un Reel parametrizat, un video editabil din cod, variante de format sau randare automată pe produse. Pentru selecția de componente Remocn folosește fluxul de catalog alături de acesta.
---

# Creează video cu Remotion

## Pregătește compoziția

1. Inspectează cerința, materialele, proiectul existent, versiunile React și Remotion și comenzile disponibile. Respectă structura și modificările utilizatorului. Pentru un proiect nou pornește de la [exemplul de intrare React](assets/produs.js) și [ghidul de integrare](references/productie.md). Exemplul conține două încadrări ale aceleiași animații și acceptă un produs decupat.
2. Scrie o listă de scene în cadre, cu început inclus și sfârșit exclus. Setează dimensiunile, fps și durata din brief. Pune textele, culorile, căile și variațiile de produs în props. La variante multiple reutilizează mișcarea și schimbă încadrarea, fără a deforma materialele.
3. Derivă mișcarea din `useCurrentFrame()` și `useVideoConfig()`. Într-un `Sequence`, timpul primit este local. Folosește interpolare limitată, arcuri controlate sau traiectorii dependente de cadru. Evită cronometrele de browser, animațiile CSS autonome, datele curente și aleatoriul nereproductibil.
4. Pentru imagini locale folosește `Img` cu `staticFile` din directorul public al proiectului. Verifică API-ul media instalat înainte de a introduce filmări ori sunet. Încarcă fonturile înainte de captură. Păstrează logo-ul original. Pentru filmări corectează culoarea, elimină tremurul nedorit și oprește pista camerei în intervalele fără oameni vizibili. Ține separat muzica, vocea și efectele.
5. Înlocuiește grafica demonstrativă cu materialul cerut. Fă un test de cadru la început, la fiecare schimbare și la ultimul cadru. Verifică textul cel mai lung, decupajul, zonele sigure, diacriticele și lizibilitatea la dimensiunea telefonului. Randează formatul solicitat și verifică fișierul rezultat.

Predă ce s-a cerut. Pentru un proiect editabil include sursele portabile, dependențele fixate, valorile variabile și comanda de randare. Dacă motorul lipsește, distinge codul testat local de o randare verificată în Remotion. Când se cere și video, continuă printr-o metodă de randare disponibilă și comunică precis metoda folosită.
