# block-01 – változásleírás (hibajavítás)

## Feladat
A `scheduler.py` `pick(jobs, available, remaining)` függvényének hibajavítása az
API (függvény aláírása és visszatérés: `id` vagy `None`) megtartásával.

## Javított hibák
1. **Hiányzó állapot-szűrés**: csak `queued` állapotú feladat választható.
2. **Hiányzó költség-validáció**: csak nem negatív **egész** költségű feladat
   választható (a `bool`, `float`, `str`, `None` költség kizárva).
3. **Hibás keret-összehasonlítás**: `cost < remaining` helyett `cost <= remaining`
   („a remaining keretbe beleférő” – az egyenlőség is belefér).
4. **Rossz priority-irány**: `min` helyett nagyobb `priority` nyer.
5. **Egyenlőség kezelése**: azonos prioritásnál a bemeneti sorrend dönt (az első
   előfordulás nyer; szigorú `>` összehasonlítás egy menetben).

## Egyéb
- A bemenet (`jobs` lista és a szótárak) **nem módosul**.
- `available` hamis / üres lista / nincs választható feladat esetén `None`.
- A kiválasztás egyetlen menetben történik, új lista építése nélkül.

## Módosított / új fájlok
- `scheduler.py` – javított implementáció (API változatlan).
- `test_scheduler.py` – 27 db stdlib `unittest` teszt (új).
- `.gitignore` – `__pycache__` kizárása (új).

## Tesztelés
- `python -m unittest test_scheduler -v` → **27 teszt, mind OK**.
- Az eredeti hibák reprodukálva: pl. az eredeti kód a kisebb prioritásút
  választotta, és `cost == remaining` esetén `None`-t adott.
