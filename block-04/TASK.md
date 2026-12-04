A meglévő ledger csomagban implementáld a havi bruttó költségösszesítést
és a CSV exportot. ledger/report.py summarize(rows, month, vat=0.27) egy
szótárat ad provider -> bruttó Ft, a végső összeget szolgáltatónként két
tizedesre kerekítve (Decimal ROUND_HALF_UP). rows: id, timestamp (ISO dátum
YYYY-MM-DD), provider, net_huf, status. Csak az adott YYYY-MM hónap és
success/failed státusz számít, mert a sikertelen kérés is kerülhet pénzbe.
Azonos id első előfordulása számít; cancelled nem számít. A net_huf nem
negatív, decimális számmá alakítható; hibás adat, dátum, hiányzó kulcs vagy
negatív összeg esetén ValueError. Üres lista -> üres szótár. A vat nem negatív.
ledger/export.py to_csv(summary) fejléc: provider,gross_huf; szolgáltatónév
szerint rendezve, 2 tizedes, CSV szabványos idézőjelezéssel, LF sorvég.
A public API-t (ledger/__init__.py) őrizd meg. Ne írj át más csomagokat.
Adj tesztet és rövid változásleírást.
