---
name: compune-animatii-remocn
description: Alege, temporizează și integrează componente din catalogul Remocn în videoclipuri Remotion. Folosește când se cer componente gata făcute, preseturi pentru titluri, animații de interfață, text dezvăluit literă cu literă sau selecția unei animații Remocn pentru o scenă.
---

# Compune animații cu Remocn

## De la scenă la componentă

1. Scrie pentru fiecare secvență acțiunea văzută de spectator, obiectul principal, durata și elementul transmis secvenței următoare. Începe cu o singură mișcare dominantă. Dacă se cere doar o selecție, prezintă opțiunile cu momentul și motivul folosirii.
2. Caută întâi componentele existente în proiect. Consultă [catalogul de pornire și integrarea](references/catalog.md), apoi documentația sau sursa actuală a componentei. Verifică numele exportat, parametrii, durata, dependențele și ce porțiune din ecran ocupă. Nu deduce API-ul dintr-un nume sau dintr-o previzualizare.
3. Selectează doar componentele necesare. Verifică aliasurile, fișierele care ar fi modificate, versiunile și condițiile de folosire. Păstrează personalizările existente. Când nu ai acces la o componentă, creează un echivalent propriu pe cadre și identifică-l ca alternativă locală.
4. Adaptează fontul, paleta, contrastul, intensitatea, direcția și pauzele la subiect. Pentru titluri simple cu SoftBlurIn și PerCharacterRise, folosește [planificatorul](assets/secvente.mjs) la viteza implicită, după verificarea constantei de durată din componenta instalată. Pentru alte efecte, citește durata fiecărui element și adaugă timp de lectură.
5. Plasează fiecare componentă într-un `Sequence` cu un container dimensionat corect. Păstrează vizibil produsul când intră textul. Nu da drumul tuturor intrărilor simultan. Sincronizează accentul cu momentul de așezare sau contact.

## Control

Randează primul cadru, mijlocul mișcării, ultimul caracter așezat, finalul și intrarea în scena următoare. Verifică lizibilitatea cu diacritice, margini, cadre goale, elemente mascate și ritmul de redare. Înlocuiește componentele care distrag de la mesaj. Predă integrarea cerută și precizează componentele utilizate efectiv, modificările și ce s-a putut testa.
