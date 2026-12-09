# block-05 – változásleírás (automatizált szoftvertesztelés)

## Feladat
`test_pricing.py` unittest tesztek írása a `pricing.py` `quote` függvényéhez.
A `pricing.py` **nem módosult**. A tesztek csak a publikus működést ellenőrzik
(nem vizsgálják a forráskódot vagy a fájlnevet), determinisztikusak és
hálózatmentesek.

## Új / módosított fájlok
- `test_pricing.py` – 45 db stdlib `unittest` teszt (új).
- `.gitignore` – `__pycache__` kizárása (új).
- `pricing.py` – **változatlan**.

## Lefedettség
- **Normál esetek**: csak input / csak output / csak cached / vegyes; egy tokenes
  esetek; default `cached_tokens=0`; keyword argumentum; több eset a specifikációs
  képlettel összevetve.
- **Szélső esetek**: minden nulla; `cached == input` (megengedett); nagy értékek
  (`10^12`) pontosan; cached csökkenti a költséget; cached a bemenet része (nem
  adódik hozzá); output ár különbözik az inputtól; determinizmus.
- **Visszatérési típus / pontosság**: `Decimal` (nem `float`); kerekítés nélkül
  (7 tizedesjegyű értékek is pontosak).
- **Hibás értékek (`ValueError`)**: negatív input/output/cached; `cached > input`;
  `bool` (True/False) mindhárom argumentumnál; `float` (egész értékű is); `str`;
  `None`.

## Elvárt értékek
A tesztek a specifikáció szintetikus benchmarkáraiból számítanak:
normál input `0.00003`, cached input `0.0000006`, output `0.00012` (nettó cent,
`Decimal`, kerekítés nélkül). Több kulcsérték hardcoded `Decimal` literál is.

## Tesztelés és validálás
- `python -m unittest test_pricing -v` a helyes referencián → **45 teszt, mind OK**.
- A tesztkészlet hatékonyságának igazolására 12 szándékosan hibás implementációt
  futtattam a tesztekkel (elkülönített temp környezetben, a `pricing.py`
  módosítása nélkül). Eredmény: a helyes referencia átment, **mind a 12 hibás
  változatot a tesztek elcsípték** (bukó tesztek száma változatonként 2–25):
  felcserélt input/output árak, cached nem levonása, 2 tizedesre kerekítés,
  `float` visszatérés, `bool` elfogadása, negatív elfogadása, `cached>input`
  elfogadása, cached figyelmen kívül hagyása, `cached==input` elutasítása,
  rossz cached ár, output figyelmen kívül hagyása, nulla tokenek elutasítása.

## Megjegyzés
A `quote` publikus aláírása (`cached_tokens` paraméternév) is ellenőrzött a
keyword-argumentum teszttel; ez a specifikáció része.
