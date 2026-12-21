# Hartă de montaj

În Reel, o propoziție se construiește în centru, mai multe ecrane intră în perspectivă, apoi vedem o aplicație, un indicator și un simbol circular. Șablonul mută aceste elemente într-un demo original de meniu de 11 s la 30 fps. Timpii sunt alegeri de montaj.

| Cadre incluse | Acțiune | Verificare |
| --- | --- | --- |
| 0–35 | Titlu pe fond cald | Primul cuvânt se citește înaintea intrării ecranelor |
| 36–104 | Intrări la 36, 39, 42 și 45 | Verifică simetria și spațiul pentru text |
| 105–133 | Ecranul din dreapta se apropie și ajunge frontal | Evită intersectarea ramelor în timpul deplasării |
| 134–169 | Cursorul ajunge la țintă și începe apăsarea | Masca butonului rămâne fixă |
| 170–210 | Selecția se confirmă | Compară 169, 170 și 171. Textul trebuie să se schimbe o singură dată |
| 211–255 | Indicatorul se umple de la stânga | Originea barei rămâne pe loc |
| 256–329 | Trei inele, apoi mesajul final | Ultima stare rămâne fixă după cadrul 285 |

## Folosește și modifică

Deschide o copie UTF-8 în After Effects prin File → Scripts → Run Script File. Scriptul creează un folder nou, o compoziție 1920 × 1080 și patru precompoziții 540 × 960. Fiecare rulare creează un set separat, grupat pentru anulare. Scriptul nu salvează proiectul și nu exportă automat. Nu include o pistă audio.

Modifică uiNames și details pentru textele scurte. Înlocuiește conținutul din precompoziții cu ecranele reale, mascate la interiorul ramei. Păstrează centrul butonului din ecranul 2 la (270, 760) sau recalculează traiectoria ambelor inele ale cursorului. Cu centrul compoziției (960, 540), ancora (270, 480), scala 90% și rotațiile zero, punctul se proiectează la (960, 792). Dacă muți momentul apăsării, actualizează și schimbarea textului, comprimarea și marcajul.

Pentru ecran în mișcare și cursor 2D fără părinte, leagă Position de punctul de pe stratul 3D printr-o expresie de tipul `thisComp.layer("Ecran 2 · Limonadă").toComp([270,760,0]).slice(0,2)`. Verifică denumirea reală, mai ales dacă ai rulat scriptul de două ori. Folosește această ancoră pentru poziția de contact și păstrează traseul liber până la apăsare.

Pentru un cadru exterior, urmărește colțurile reale ale displayului și încadrează filmul în ele. Menține reflexiile și contrastul mediului pe straturi distincte. Un decupaj drept peste perspectiva laptopului va aluneca la mișcare.

[Straturi de formă](https://ae-scripting.docsforadobe.dev/matchnames/layer/shapelayer/) · [Proprietăți de transformare](https://ae-scripting.docsforadobe.dev/matchnames/layer/avlayer/)

## Referință

[Postarea analizată](https://www.instagram.com/reel/Df0Sn6AA-KX/)
