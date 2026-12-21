# De la player la un meniu interactiv

În referință, desenul explică acțiunea din dreptul fiecărui ecran. Butonul transparent eliberează coperți, căutarea deschide un player, cardul albastru derulează rânduri, apoi piesa ajunge în favorite. Ultima mișcare readuce coperțile în centru și transformă simbolul în butonul inițial. Mai jos este o cronologie originală, la 30 fps. Intervalele includ ambele capete.

| Cadre | Acțiune | Adaptare pentru un meniu |
| --- | --- | --- |
| 0–14 | Cerc cu buton de pornire | Meniu închis |
| 15–50 | Deschidere și dispersie | Imaginile preparatelor pleacă din centru |
| 51–104 | Atingere, tastare | Caută „mango” și arată tastatura |
| 105–115 | Rezultat | Apare miniatura băuturii potrivite |
| 116–191 | Deschidere | Miniatura crește, păstrând centrul optic |
| 192–263 | Derulare | Dezvăluie ingredientele reale, câte un rând |
| 264–282 | Salvare | Bifa apare abia la atingere |
| 283–309 | Lista de favorite | Arată aceeași miniatură și același nume |
| 310–338 | Reluare | Redeschide produsul salvat |
| 339–400 | Regrupare | Readu imaginile în cerc în ordine inversă |
| 401–424 | Identitate | Păstrează simbolul aprobat în centru |
| 425–449 | Revenire | Reformează butonul inițial |

## Generează datele de animație

```bash
python3 scripts/bucla.py --text "mango" --fps 30 > gesturi.csv
```

CSV-ul folosește un rând per cadru. Sunt acceptate 24–60 fps întregi și maximum 12 caractere latine, inclusiv spații. Literele cu diacritice se mapează la tasta de bază în exemplu. Adaugă meniul de apăsare lungă dacă arăți fidel o tastatură care îl cere. Pentru altă limbă sau altă tastatură adaptează funcția tasta. Pentru un text mai lung extinde intervalul înainte să mărești viteza.

- x și y sunt fracții din ecranul activ, măsurate din stânga sus. Într-un montaj cu două panouri convertește coordonatele în dreptunghiul interfeței. Dacă lentila folosește un sistem cu originea jos, inversează o singură dată axa verticală.
- raza este raportată la lățimea ecranului. Pentru sticlă rotundă folosește aceeași rază în pixeli pe ambele axe. În shaderul de sticlă lichidă poți seta semidimensiunile și raza la aceeași valoare. Sari peste efect cât timp raza este zero. Dacă utilizezi raza animată, evită aplicarea comprimării de două ori.
- eveniment marchează cadrul acțiunii. apasare descrie anticiparea și revenirea gestului. Câmpurile cautare, salvat și redare controlează starea, fără afișarea anticipată a rezultatului.
- dispersie merge de la zero la unu și înapoi. Păstrează pentru fiecare imagine un unghi, o distanță, un decalaj și o rotație fixă. Maschează imaginile din fundal în timpul activității din player. Refolosește aceleași traiectorii la întoarcere.
- rand reprezintă deplasarea continuă în înălțimi de rând. simbol și play sunt opacități pentru tranziția de final. Exclude butonul play din zona de citire a playerului, unde redare controlează un indicator separat.

## Probe

Compară ultimul și primul rând fără numărul cadrului și timp. Parametrii vizuali trebuie să coincidă în exemplu. Verifică separat fundalul, particulele, identitatea produsului, starea audio și lipsa unei pauze duble. La o buclă mereu în mișcare calculează și cadrul virtual de la 15 s, apoi exportă numai cadrele 0–449.

## Referință

[Postarea analizată](https://www.instagram.com/reel/DhMR221N8zp/)
