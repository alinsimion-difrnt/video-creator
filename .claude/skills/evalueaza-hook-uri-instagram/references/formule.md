# 26 de unghiuri pentru începutul unui Reel

Alege câte unul din familii diferite. Completează cu ce există în material.

| Familie | Puncte de pornire |
| --- | --- |
| Alegere | 1. Care dintre X și Y alegi? · 2. Ai păstra doar unul? · 3. Ce scoți din comandă? · 4. Alege după sunet · 5. Recunoști preparatul din secțiune? |
| Demonstrație | 6. Arată rezultatul și revino la pasul decisiv · 7. Taie exact pe gest · 8. Compară aceeași porție din două unghiuri · 9. Izolează textura · 10. Dezvăluie ce ascunde ambalajul |
| Utilitate | 11. Cum păstrezi X? · 12. Când schimbi pasul Y? · 13. Ce verifici înainte să începi? · 14. Cum repari greșeala vizibilă? · 15. Ce face diferența între două încercări? |
| Curiozitate | 16. Ce lipsește din imagine? · 17. Ce se întâmplă dacă inversezi ordinea? · 18. Ghicește ingredientul · 19. De unde vine sunetul? · 20. Ce e sub stratul de sus? |
| Experiență | 21. Arată prima încercare · 22. Refă o alegere a comunității, când e documentată · 23. Răspunde unei întrebări reale · 24. Arată locul celui care pregătește · 25. Ce ai lua în pauză? · 26. Ce ai comanda a doua oară? |

## Calibrare

```bash
python3 scripts/hook.py --detalii "tacos,sos,burrito" --miza "alegi,pastrezi" "Salutare tuturor" "Tacos sau burrito, ce alegi?" "Tu ce sos păstrezi?"
```

Cinci criterii cu câte 20 de puncte. Lungimea favorizează 3–9 cuvinte. Specificitatea caută un detaliu sau un număr. Miza verifică o alegere sau o consecință. Poziția privilegiază un detaliu ori verb-cheie în primele trei cuvinte. Adresarea recunoaște persoana a doua sau o întrebare. O simplă formulă de salut are scor zero. Intervalele și ponderile sunt convenții proprii. Un cuvânt găsit poate avea alt sens. Arată scorul inițial și explică separat rezerva.

Exemplu de filmare pentru a doua variantă. Deschide cu ambele produse în cadru, apropie pe rând secțiunile, apoi revino la pereche. Dacă dispui de un singur produs, schimbă alegerea în una între detalii pe care le poți arăta.

## Referință

[Postarea analizată](https://www.instagram.com/reel/DhATeHBNoH4/) · [Proiectul prezentat](https://github.com/jakeschincariol/instagram-agent-skill)
