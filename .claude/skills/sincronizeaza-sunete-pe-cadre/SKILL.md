---
name: sincronizeaza-sunete-pe-cadre
description: Creează sound design pentru microinteracțiuni, apăsări, pop, swipe, stickere, notificări sau motion graphics. Sincronizează efecte la cadru cu mișcarea sau construiește o demonstrație cu forme de undă precum reel-06, reel-07 și reel-20. Include sinteză WAV locală din repere de montaj. Folosește când contează momentul exact al gestului, al opririi sau al schimbării de stare.
---

# Efecte sonore sincronizate la cadru

Pornește de la mișcarea montată. Selectează doar evenimentele care schimbă ceva pentru spectator. Dacă utilizatorul cere liniște completă, respectă cerința. Pentru „fără muzică” păstrează doar sunetele cerute sau potrivite.

## Construiește lista de repere

1. Confirmă frecvența reală și durata secvenței de livrare. Indexează cadrele de la zero. Pentru surse cu rată variabilă, folosește timpii de prezentare și convertește la cadre după conformarea montajului final. La o schimbare de viteză regenerează lista.
2. Marchează în fiecare gest începutul, contactul sau viteza maximă și oprirea. Pentru buton plasează atacul pe primul cadru comprimat, pentru traversare centrul sunetului la viteza maximă, pentru lipire atacul pe contact. La o numărătoare păstrează accentul puternic pentru valoarea finală.
3. Construiește accentele principale înainte de detalii. Alternează densitatea cu pauze și păstrează o familie sonoră coerentă. Folosește [reperele analizate și regulile de montaj](references/repere.md) pentru a alege timbrul și pentru a verifica sincronizarea.
4. Izolează efectele de voce, muzică și sunetul camerei. Dezactivează sunetul original al filmării unde nu se văd oameni. Păstrează vocea narativă intenționată. Evită dublarea unui impact deja înregistrat.
5. Folosește efecte originale, surse autorizate sau [generatorul WAV](scripts/accente.py). Pentru o comandă de editare, combină pista cu montajul și exportă și verifică videoclipul. Livrează separat o pistă sau o listă de repere când aceasta este cererea.

## Sinteză locală

Rulează cu Python 3 din directorul skillului. Nu sunt necesare biblioteci externe. Exemplul generează o pistă de 6 secunde.

```bash
python3 scripts/accente.py references/exemplu.csv ./accente.wav --fps 30 --frames 180
```

Pornește de la [lista CSV de probă](references/exemplu.csv) și rescrie evenimentele pentru montajul curent într-o copie de lucru. Folosește punct zecimal, fps exact precum 30000/1001 și un nume nou de fișier. Generatorul nu suprascrie o ieșire existentă.

| Câmp | Sens |
|---|---|
| frame | Indice întreg de la 0 până la numărul de cadre minus 1 |
| effect | tap, pop, chime, swish, flip sau impact |
| db | Nivel de vârf înainte de panoramare, între −80 și 0 dBFS |
| pitch | Multiplicator între 0,5 și 2. Creșterea scurtează și sunetul |
| pan | De la −1 pentru stânga la 1 pentru dreapta. Zero este centrul |

Ieșirea este WAV stereo PCM pe 16 biți la 48 kHz. Pentru swish reperul definește centrul anvelopei, pentru celelalte definește începutul atacului. Verifică avertismentele de scurtare la limite. Limitarea nivelului pistei generate lasă loc pentru mixaj, dar nu garantează nivelul după însumarea cu celelalte piste.
