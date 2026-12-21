# Trei construcții pentru reclame de produs

Timpii țin de exemplarele analizate. Adaptează durata în funcție de cadrele furnizate și timpul de citire. Exemplele de text din clipuri sunt demonstrații. Păstrează numele, grafica și formulările aprobate pentru proiectul curent.

## 17 · Filmul din tutorial · 58 s la 30 fps

La început se vede demonstrația suprapusă prezentatorului. Între aproximativ 9 și 47 s sunt pregătite referințele și setările. Pentru o reclamă preia structura rezultatului din ultimele aproximativ 10 secunde. Decupează benzile demonstrației doar când nu pierzi acțiunea.

| Secunde în sursă | Acțiune | Adaptare |
|---|---|---|
| 48–50 | Travelling jos pe mers, apoi ridicare către personaj | Orientează privirea și stabilește sensul de mers |
| 50–52 | Două persoane se intersectează, pleacă ochelarii și doza | Marchează atingerea și ieșirea din priză |
| 52–55 | Ochelarii cresc în prim-plan, personajul pierde claritatea | Folosește trecerea ca ocluzie pentru schimbul de focalizare |
| 55–58 | Doza domină cadrul, lichidul se arcuiește pe lateral | Încheie cu eticheta la cameră și fundalul defocalizat |

Într-o simulare, după eliberare folosește poziția P(t) = P₀ + v₀t + ½gt² în spațiul scenei, pentru t măsurat de la eliberare. Proiectează apoi prin camera animată. Pentru încetinire modifică timpul de redare al întregii scene, inclusiv particulele și reflexiile.

## 18 · Montaj mecanic · 10 s la 30 fps

Exemplul conține un panou cu instrucțiuni și fotografia, lângă randarea motocicletei. În randare, motorul cade pe podea și se fixează, apare cadrul, apoi sosesc furca și roțile. Șaua, rezervorul deschis la culoare și farul finalizează silueta. Camera joasă schimbă lent unghiul.

- 0–1,5 s pentru bază, 1,5–5 s pentru structură, 5–8 s pentru finisaje și 8–10 s pentru activarea farului și verificarea produsului complet. Sunt intervalele orientative ale demonstrației.
- Pentru un bol văzut de sus adaptează ordinea la vas, bază, ingrediente, sos, garnitură și oprire. Păstrează bolul circular și porțiile credibile. Oprește mișcarea ingredientelor deja așezate în afara zonei de contact.

## 19 · Brumă pe o suprafață transparentă · 6 s la 24 fps

Cele 144 de cadre se pot organiza astfel, cu aproximări la limitele gesturilor.

| Cadre, începând de la zero | Ce rămâne vizibil |
|---|---|
| 0–20 | Strat mat continuu. Produsul abia se distinge |
| 21–34 | Mănușa crem intră din dreapta și atinge suprafața |
| 35–94 | Două mișcări arcuite descoperă o fereastră în brumă |
| 95–103 | Mâna iese. Urma și marginea de pulbere rămân |
| 104–143 | Produsul se citește prin zona curățată |

Pentru masca de ștergere notează cu C contactul local între 0 și 1 și cu M suprafața deja curățată. Inițializează M cu zero. La fiecare cadru actualizează M = max(M_vechi, C) în coordonatele geamului. Opacitatea brumei este opacitatea inițială × (1 − M). Emite particule din creșterea pozitivă a măștii, apoi urmărește particulele în timp. O mână care doar planează are C = 0. La o filmare pe geam urmărește planul sticlei înainte de acest calcul.

### Exemplu de instrucțiune pentru o băutură

„Cadru vertical continuu de 6 secunde. Camera perpendiculară pe geam rămâne fixă. Un singur pahar, identic sursei aprobate, stă sub geamul acoperit de brumă fină. Din dreapta intră o mănușă. La prima atingere se deplasează bruma. Două treceri deschid o fereastră cât eticheta. Urma persistă când mâna se ridică. În ultimele 1,6 secunde eticheta rămâne clară, la aceeași scară și poziție. Lumina vine din stânga sus. Păstrează inscripția originală.”
