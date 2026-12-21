# Regie și parametri pentru sticlă

## Ce diferențiază cele două referințe

| Sursa și secunda aproximativă | Ce se vede | Ce preiei |
|---|---|---|
| 09 · 0–7,5 | Același card, jumătate difuză și jumătate refractivă, peste dungi roșii, oraș nocturn, bazin, dungi albastre, cod | O singură mască, un singur fundal și o separație verticală. Alternează frecvența detaliilor pentru a proba efectul |
| 09 · 7,5–14,63 | Cardul difuz se desprinde, rămâne panoul întreg cu text pe bokeh, apă și oraș | Păstrează geometria și urmărește contrastul pe fiecare fundal. Sursa nu are pistă audio |
| 23 · 0–4,5 | O apropiere până la aproximativ 20× izolează colțul unei suprafețe mate | Fixează centrul măririi pe colț, păstrează detaliul fundalului la aceeași scară în ambele variante |
| 23 · 4,5–8 | O linie luminoasă trece peste același loc. Apar refracția, dispersia și reflexul | Interpolează între două randări ale aceluiași cadru, cu o mască mobilă îngustă |
| 23 · 8–14,43 | Patru notificări, apoi un buton. Modelul de sub panouri se mișcă | Scoate comparația din versiunea de uz curent și lasă mișcarea de dedesubt să arate materialul |

## Integrare WebGL 2

Compilează fișierul ca fragment shader GLSL ES 3.00 și folosește un triunghi pe tot ecranul. Citește un cadru opac din textura uBack, cu filtrare LINEAR și CLAMP_TO_EDGE. Separă textura sursă de ținta de randare. Activează UNPACK_FLIP_Y_WEBGL pentru o sursă video HTML cu originea sus, dacă orientarea nu a fost deja corectată. Folosește dimensiunea efectivă a bufferului, în pixeli, cu originea jos-stânga. Pentru un centru măsurat de sus, trimite y = H − y_sus.

| Parametru | Exemplu de pornire la 1080 × 1920 | Rol |
|---|---|---|
| uSize | 1080, 1920 | Dimensiunile întregii texturi și ale ieșirii |
| uCenter | 510, 1000 | Centrul panoului |
| uHalf | 396, 102 | Jumătăți de lățime și înălțime |
| uRadius | 42 | Raza colțurilor |
| uBand | 30 | Lățimea zonei curbate |
| uBend | 17 | Deplasarea maximă de eșantionare |
| uSplit | 0,85 | Decalajul roșu și albastru față de verde, în pixeli |
| uRim | 0,45 | Intensitatea reflexului pe muchie |
| uDim | 0,14 | Atenuare pentru text alb |

Scalează valorile în pixeli proporțional cu dimensiunea cardului. Valorile sunt propuneri de lucru. La o demonstrație macro mărește întâi geometria și textura la rezoluție suficientă. Pentru o interfață discretă, începe cu uSplit la zero și adaugă doar cât se vede pe contur. Ajustează uBend înainte de a crește saturația. Pentru mai multe panouri fără suprapuneri poți repeta randarea cu aceleași dimensiuni și centre diferite.

Shaderul produce imaginea compusă opacă. Literele, umbra exterioară, desenul pictogramelor și intrările în scenă se adaugă separat. Un fișier RGBA independent de fundal poate transporta reflexul și grafica. Pentru refracție dinamică ai nevoie de fundalul efectiv la compoziție.
