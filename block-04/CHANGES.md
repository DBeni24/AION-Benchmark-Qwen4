# block-04 – változásleírás

## Feladat
A `ledger` csomagban havi bruttó költségösszesítés (`summarize`) és CSV export
(`to_csv`) megvalósítása a `TASK.md` szerint.

## Módosított / új fájlok
- `ledger/report.py` – `summarize(rows, month, vat=0.27)` implementációja.
- `ledger/export.py` – `to_csv(summary)` implementációja.
- `test_ledger.py` – 40 db stdlib `unittest` teszt (új).
- `.gitignore` – `__pycache__` kizárása (új).
- `ledger/__init__.py` – **változatlan** (public API megőrizve: `summarize`, `to_csv`).

## Megvalósítás
- `summarize` szolgáltatónként összegzi a nettó `net_huf` értékeket `Decimal`-ben,
  majd a bruttó összeget `net_sum * (1 + vat)` képlettel számolja és a **végső**
  szolgáltatónkénti összeget kerekíti két tizedesre `ROUND_HALF_UP`-pal.
- Szűrés: csak a megadott `YYYY-MM` hónap és `success`/`failed` státusz számít.
  A `cancelled` (és minden egyéb státusz) nem számít.
- Deduplikáció: azonos `id` esetén az **első** előfordulás számít (globális,
  sorrendben); a további azonos `id`-jú sorok teljesen figyelmen kívül maradnak.
- Validáció `ValueError`-rel: hiányzó kulcs, nem `YYYY-MM-DD` / nem valós dátum,
  nem decimális / nem véges `net_huf`, negatív `net_huf`, negatív `vat`, hibás
  `month`. Üres lista → üres szótár.
- A visszatérési érték `provider -> Decimal` (két tizedes). A `Decimal` típus
  megőrzi a `ROUND_HALF_UP` kerekítés pontosságát (a `float`-tal szemben).
- `to_csv`: fejléc `provider,gross_huf`, szolgáltatónév szerint rendezve, két
  tizedes (`ROUND_HALF_UP`), a `csv` modul szabványos `QUOTE_MINIMAL`
  idézőjelezésével, `lineterminator="\n"` (LF).

## Döntések / értelmezések
- A kerekítés a **végső** szolgáltatónkénti összegre történik, nem soronként.
- Ismeretlen státusz (pl. `pending`) a "csak success/failed számít" szabály
  szerint nem számít (kizárásra kerül), nem `ValueError`.
- Az adatvalidáció a kanonikus (első előfordulású) sorokra vonatkozik; a
  duplikált sorok figyelmen kívül maradnak.

## Tesztelés
- `python -m unittest test_ledger -v` → **40 teszt, mind OK**.
- Környezeti megjegyzés: a gép nem tartalmazott előre telepített Pythont;
  `uv`-vel telepítettem (3.12.16). A `pytest` egy gyorsítótárazott DLL-jét
  alkalmazásvezérlési házirend blokkolta, ezért stdlib `unittest`-et használtam
  (a feladat kódja csak a stdlib-et igényli).
