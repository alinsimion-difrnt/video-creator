# Proiect de produs cu două încadrări

Într-un proiect React cu Remotion și CLI-ul compatibil deja instalate, folosește fișierul produs.js ca intrare separată în src. Pentru a-l integra într-o intrare existentă, elimină apelul registerRoot din copia de lucru și adaugă compozițiile în rădăcina curentă. Evită înregistrarea dublă.

```bash
npx remotion still src/produs.js ProdusVertical proba.png --frame=115
npx remotion render src/produs.js ProdusVertical vertical.mp4
npx remotion render src/produs.js ProdusOrizontal orizontal.mp4
```

Exemplu de proprietăți pentru un fișier public/produse/limonada.png existent. Transmite fișierul JSON prin opțiunea de proprietăți acceptată de versiunea instalată sau adaptează valorile implicite.

```json
{"titlu":"Ghimbir și mango","final":"Tu ai gusta?","imagine":"produse/limonada.png","fundal":"#F9EBD7","accent":"#C55023","cerneala":"#153A2A","font":"Arial, sans-serif"}
```

La 30 fps ai 180 de cadre pentru șase secunde. La început produsul e vizibil și se așază, apoi apare singur între cele două texte. Verifică 0, 32, 90, 110, 115, 137 și 179. La 25 fps schimbă durata la 150 și recalculează probele. Exemplul este mut. Nicio coloană sonoră nu este introdusă implicit.

## Predare reproductibilă

- Verifică pachetele și managerul proiectului înainte de comenzi. Folosește aceeași versiune pentru pachetele Remotion asociate.
- Măsoară textul în fontul real. Pentru titluri lungi refă împărțirea pe rânduri sau separă în două scene. Ferește ultimul rând de controalele aplicației.
- Deschide exportul și verifică durata, rezoluția, cadrele și pistele. Poți folosi `ffprobe -v error -show_streams -show_format -of json vertical.mp4`.
- Livrează sursele cu căi relative. Păstrează separat fișierele care cer licență și nu pot fi redistribuite.

[Înregistrarea compozițiilor](https://www.remotion.dev/docs/register-root) · [Timpul local](https://www.remotion.dev/docs/use-current-frame) · [Randare](https://www.remotion.dev/docs/cli/render)

## Referință

[Postarea analizată](https://www.instagram.com/reel/DhATeHBNoH4/) · [Proiectul prezentat](https://github.com/remotion-dev/skills)
