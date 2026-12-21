---
name: simuleaza-sticla-lichida
description: Simulează sticlă lichidă, margini refractive și dispersie cromatică pentru notificări, carduri, ecrane și titluri video. Activează pentru „liquid glass”, „sticlă reală”, „se vede doar blur”, „curbează liniile la margine” sau referințele reel-09 și reel-23-sticla-reala. Include un fragment shader WebGL 2 pentru fundaluri în mișcare.
---

# Sticlă lichidă și refracție

Construiește efectul din cadrul aflat efectiv sub panou. Alege modul de prezentare după cerere. Pentru o notificare aplică direct efectul. Pentru o comparație citește [reperele din reelurile 09 și 23 și parametrii de pornire](references/optica.md).

## Compoziție

1. Confirmă în material dimensiunea, orientarea, frecvența și poziția subiectului. Stabilizează vibrațiile nedorite și corectează culoarea înainte de eșantionare. Alege un loc cu detalii recognoscibile sub cel puțin o muchie. Protejează fața, produsul și zonele rezervate interfeței platformei.
2. La fiecare cadru păstrează o copie curată a fundalului fără text. Calculează o mască rotunjită și normala locală la contur. Deplasează eșantionarea spre interior în banda perimetrală. Redu deplasarea continuu spre centru. Pentru colțuri, curbează direcția după rază.
3. Adaugă discret separarea canalelor la margine, o linie de lumină direcțională și umbră de contact dedesubt. Dozează contrastul central dintr-un strat separat. Dacă se văd franjuri pe text, mută textul după trecerea de refracție.
4. Folosește [fragmentul GLSL pentru WebGL 2](assets/sticla.frag) cu valorile din ghid sau construiește în compositor o hartă de deplasare XY din gradientul măștii, cu gri neutru în centru. Păstrează același sistem de coordonate pentru fundal și panou. La export cu transparență livrează și harta ori compoziția dacă fundalul urmează să fie schimbat.
5. Leagă masca, efectul, iconul și textul de același control de transformare. Animă intrarea prin translație și așezare scurtă, păstrează un interval de citire. La mai multe panouri folosește un decalaj mic între intrări. Dacă sunt suprapuse, compune din spate în față, fără recircularea imaginii din cadrul anterior.

## Probe înainte de export

- Trece un fundal cu dungi sub un card imobil. Liniile trebuie să intre drepte, să se curbeze vizibil în bandă și să redevină stabile în centru. Apoi deplasează cardul cu fundalul fix. Respinge umbrele de la cadre precedente și efectul care alunecă independent de mască.
- Verifică textul pe zone albe și negre. Reglează tenta sau adaugă un voal local discret sub text. Păstrează culorile și sigla din proiectul curent.
- Redă la mărimea telefonului și mărește un colț la 200% pentru tremur și muchii tăiate. Oprește pista camerei în cadrele fără persoane. Dacă se cere un video, exportă și verifică rezultatul. Descrie aproximarea folosită corect, fără a revendica ray tracing pentru un efect 2D.
