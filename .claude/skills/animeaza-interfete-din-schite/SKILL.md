---
name: animeaza-interfete-din-schite
description: Transformă schițe într-o animație de interfață în buclă, ca Reelul cu player muzical și desene alăturate. Folosește pentru sketch to motion, player, carcase de sticlă, coperți în dispersie, tastare, card derulabil, listă de favorite, gesturi urmărite de lentilă și loop fără salt.
---

# Animează interfețe din schițe

## Din schițe în stări funcționale

1. Numerotează schițele în ordinea povestită. Pentru fiecare identifică ecranul anterior, gestul, punctul de contact, elementul care se transformă, consecința și noua stare. Dacă se cere procesul creativ, păstrează desenul și rezultatul în zone distincte și schimbă-le simultan. Pentru un demo final arată numai interfața. Când nu există schițe, pornește de la un storyboard original.
2. Folosește o singură identitate pentru obiectul selectat. Numele, miniatura, culoarea, starea de favorit și acțiunea disponibilă trebuie să rămână coerente în toate ecranele. Folosește exemplul din [harta interacțiunilor](references/gesturi.md) și adaptează parcursul la produsul cerut.
3. Pregătește straturi separate pentru fundal, ecran, conținut mascat, obiecte partajate, traseul atingerii, refracție, reflexii și text clar. La deschidere distribuie coperțile pe traiectorii memorate, cu variații mici de adâncime și ocluzie. La întoarcere urmărește aceleași obiecte până dispar în cerc.
4. Sincronizează tastatura cu textul și schimbarea de stare cu apăsarea. Refractă fundalul curent în marginea lentilei, păstrează centrul lizibil și mișcă punctul de lumină împreună cu lentila. Un element atins răspunde o singură dată. Pentru derulare mișcă lista sub masca unui card fix.
5. Leagă ultimul și primul cadru prin aceeași geometrie, lumină și viteză. Păstrează separat animația vizuală și acțiunile reale ale aplicației. Nu modifica o listă sau un cont real.

## Execuție și control

Generează [tabelul pe cadre](scripts/bucla.py) pentru versiunea de 15 secunde și adaptează-l înainte de compoziție. Tabelul descrie stările. Construiește și randează efectiv animația când se cere video. Respectă brandul, zona sigură și opțiunile audio. Pentru filmări auxiliare stabilizează, potrivește culoarea și oprește pista camerei unde nu apar persoane.

Verifică tasta, caracterul, rezultatul, selecția, bifarea și revenirea. Rulează bucla de trei ori cu și fără sunet. Verifică și câte un cadru de fiecare parte a contactelor. Dacă se simte o săritură, compară mișcarea și reflexiile de la îmbinare. Nu masca o eroare de continuitate printr-o dizolvare generală.
