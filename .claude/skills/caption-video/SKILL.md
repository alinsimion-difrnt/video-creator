---
name: caption-video
description: Pune caption (subtitrări) pe un video, stil Reels/TikTok, cu o casetă de sticlă blurată, text alb Poppins Bold și cuvinte care se aprind pe rând, exact când sunt spuse. Folosește-l când cineva cere caption, captions, subtitrare, subtitrări, subtitles sau text pe video, ori vrea ca vorbele dintr-un clip să apară pe ecran, chiar dacă nu descrie stilul. Merge cu română și alte limbi, pe clipuri verticale, orizontale sau pătrate.
---

# Caption pentru video

Transformă vorbirea dintr-un video în caption ars pe imagine. Stilul e fix, măsurat cadru cu cadru pe un clip de referință, și e deja în `scripts/render.py`:

- casetă cu colțuri „squircle”, de sticlă: fundalul e blurat puternic la mijloc și rămâne mai clar spre margini, cu o tentă gri-albastră
- Poppins Bold alb, un singur rând, 1-5 cuvinte odată, centrat, la circa 3/4 din înălțime pe clipurile verticale
- cuvintele nespuse încă sunt șterse (30%) și se aprind liniar, în 0,1 s, când sunt rostite; cele foarte scurte („de”, „un”, „să”) se aprind brusc
- caseta apare odată cu primul cuvânt și ține până la următoarea; la o pauză dispare brusc, la 0,3 s după ultimul cuvânt. O casetă de un singur cuvânt apare treptat, odată cu el

Skill-ul pune doar caption. Nu tăia, nu muta și nu adăuga altceva pe video dacă nu ți se cere.

## Pași

Lucrează pe o copie; nu suprascrie fișierul primit. Comenzile de mai jos se rulează din folderul skill-ului.

**1. Pregătire** (o singură dată, descarcă ~830 MB):

```bash
bash scripts/setup.sh
```

**2. Transcriere:**

```bash
python3 scripts/transcribe.py VIDEO -o captions.txt --lang ro
```

Pune la `--lang` limba vorbită. Pentru un clip de un minut durează cam un minut.

**3. Corectează `captions.txt`.** E pasul care contează cel mai mult: transcrierea automată scapă diacritice, nume proprii și cuvinte acoperite de muzică, iar pe ecran orice greșeală se vede. Formatul:

```
[7.18-15.60]
60{șaizeci} ml{de mililitri} de suc de pere,
rețeta mai are 20{douăzeci} ml{de mililitri}
sirop de turtă dulce.
```

- `[start-sfârșit]` este intervalul din video, în secunde, în care se aude textul de sub el. O linie = o casetă pe ecran.
- `scris{rostit}` se folosește când pe ecran scrie altceva decât se aude (cifre, prescurtări, o formă corectată). Fără el, cuvântul se poate aprinde la momentul greșit.
- Rupe liniile după sens, la maximum ~21 de caractere: `de un profesionist.`, nu `de un` / `profesionist.`
- Pune diacriticele și punctuația. Păstrează vorbele omului, inclusiv glumele și bâlbele; nu rescrie.
- Șterge textul inventat peste muzică sau zgomot. Tipic: „Să vă mulțumesc pentru vizionare”, „Nu uitați să vă abonați la canal”, aceeași frază repetată.
- Fragmentele cu `# DE VERIFICAT` se potrivesc slab cu sunetul. Taie bucata cu ffmpeg și transcrie-o separat, sau uită-te la cadre ca să înțelegi contextul. Ce rămâne nesigur îi spui omului, cu secunda la care apare.
- Poți împărți un interval în mai multe. Intervalele scurte, de o propoziție, se sincronizează mai sigur.

**4. Previzualizare**, înainte de randarea lungă:

```bash
python3 scripts/render.py VIDEO captions.txt preview.jpg --preview auto
```

Deschide imaginea și verifică: textul corect, nimic peste față, nicio casetă prea lată. Dacă acoperă ceva important, mută-l cu `--y` (0 = sus, 1 = jos). Pe vertical nu trece de 0.80, fiindcă în partea de jos aplicațiile își pun butoanele și descrierea. Pentru anumite momente: `--preview 3.2,14.5,40`.

**5. Randare:**

```bash
python3 scripts/render.py VIDEO captions.txt "Nume clip - cu caption.mp4"
```

Un minut de video la 1080p durează câteva minute. Clipurile mai lungi rulează-le în fundal și așteaptă să se termine.

**6. Verifică și livrează.** Compară durata cu originalul, uită-te la câteva cadre din rezultat, apoi trimite fișierul. Spune-i omului scurt ce cuvinte să verifice, fiindcă tu nu auzi sunetul, ci îl transcrii.

## Opțiuni

| Opțiune | Efect |
|---|---|
| `--y 0.68` | poziția pe verticală |
| `--size 1.15` | text și casetă mai mari sau mai mici |
| `--keep-size` | păstrează 4K; implicit iese la 1080p, suficient pentru social media și mult mai rapid |

Culoarea casetei, opacitatea și viteza aprinderii sunt constantele `TINT`, `MIX`, `DIM` și `FADE` (iar blurul și colțurile, `BLUR`, `RAD`, `SQ`) din `scripts/render.py`. Sunt valori măsurate pe referință: schimbă-le doar dacă se cere alt stil.

Clipurile HDR (iPhone) sunt convertite automat la culori normale. Clipurile rotite, cu rată variabilă sau fără sunet funcționează.

## Fără modele

Dacă `setup.sh` spune că modelele nu s-au putut descărca, rețeaua blochează GitHub. Nu încerca să ocolești blocajul. Spune-i omului că are două variante:

- să permită accesul la GitHub din setările de rețea ale contului, dacă planul lui are opțiunea
- să trimită textul rostit sau un fișier .srt

Cu textul primit, scrii tu `captions.txt` cu intervale scurte, câte o propoziție, și rulezi pașii 4-6. `render.py` merge și fără modele, dar momentele cuvintelor sunt estimate, nu măsurate, așa că spune-i că sincronizarea e aproximativă.
