# Repere audio observate

Secundele sunt relative la început. Ferestrele aproximative de energie au fost extrase din semnal mono în pași de 10 ms, la un prag de 4% din maximul RMS localizat pe ferestre în fiecare clip. Intervalele sunt orientative, fiindcă o coadă discretă poate continua după prag. Etichetele din interfața clipului descriu exemplele acelui autor. Sunetele sintetizate aici sunt originale.

## Reel 06 · 14,40 s · Douăsprezece gesturi scurte

Formele de undă traversează o linie fixă, rândurile alternează. Un impuls vizual subliniază contactul. Lasă distanță între probe, mai ales după clopoței.

| Reper energetic în secunde | Familie observată | Utilizare propusă |
|---|---|---|
| 0,09–0,34 | notificare | semnal de intrare |
| 1,08–1,22 și 1,96–2,16 | două clicuri | atingere, apoi schimbare de stare |
| 2,87–2,90 | pop scurt | selectarea unei opțiuni |
| 3,74–4,17 | ton cu rezonanță | confirmare importantă |
| 4,97–5,09 | pop înfundat | apariție secundară |
| 5,85–6,27 | trecere de aer | schimbarea întregului plan |
| 7,02–7,07 | buton | contact tactil |
| 7,83–8,33 | notificare | rezultat citibil |
| 9,16–10,05 | serie de impulsuri | succesiune de alegeri |
| 10,80–11,29 | traversare | cursă rapidă |
| 12,05–12,31 | întoarcere de card | schimbarea feței unui obiect |
| 13,06–13,60 | traversare finală | ieșirea din cadru |

## Reel 07 · 10,87 s · Ritm mai aerisit

Apar șapte grupuri de energie cu începuturi în jur de 0,10, 1,61, 3,07, 4,59, 5,67, 7,23 și 8,18 s. Ultimul se întinde până la circa 10,04 s. Păstrează cursorul pe loc și mișcă formele de undă cu viteza constantă a timpului. Calculează poziția unui eveniment prin x = x_cursor + (t_eveniment − t_curent) × pixeli_pe_secundă. Desenează forma de undă din semnalul exportat.

## Reel 20 · 47,97 s · Comparație cu și fără efecte

Între aproximativ 8 și 11 s, panoul grafic arată versiunea fără efecte. Urmează apariția pistei și a listei de evenimente. Între aproximativ 14 și 29 s, un punct se deformează, urmărește o curbă, primește greutate, apoi se multiplică în litere. După 30 s interfața explică plasarea la cadru. Numărul 73 apare în demonstrație. Alege numărul de sunete după acțiunile noului clip.

- Pentru comparație randează aceeași mișcare de două ori, cu aceeași voce și cu muzica la același nivel. Comută doar efectele.
- Pentru un obiect elastic, plasează impactul la comprimarea de contact, apoi un ecou mult mai fin la următoarea atingere. La o grilă de puncte grupează accentele pe valuri.
- Aliniază primul tranzient la eșantionul rotunjit din cadru × 48000 / fps. La 30 fps cadrul 18 pornește la eșantionul 28800. Verifică atacurile la viteză mică și ascultă mixul la viteză normală în mono. Controlează și fișierul comprimat final.
