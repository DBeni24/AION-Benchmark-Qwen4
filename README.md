# AION modellbenchmark – v1

Ez egy szintetikus fejlesztői tesztprojekt. Öt egymástól független feladatot tartalmaz; minden modell ugyanazt a kiindulási csomagot kapja. Egy futásban kizárólag a kijelölt blokkot végezd el.

| Blokk | Mappa | Feladat |
|---|---|---|
| 01 | block-01 | Hibajavítás: feladatütemező |
| 02 | block-02 | Autonóm fejlesztés: szolgáltatóválasztó |
| 03 | block-03 | Blender: referencia alapján tárgy és stilizált arc |
| 04 | block-04 | Többfájlos projekt: használati napló és CSV |
| 05 | block-05 | Automatizált szoftvertesztelés |

## Indítás

1. Válassz egy blokkot; nyiss friss munkamappát a kiindulási verzióból.
2. A modellnek add meg a kijelölt mappát, a TASK.md-t, és a 03-as blokkban a két PNG-t képi bemenetként.
3. Másold be az alábbi promptot a blokk számával.
4. Maximum 40 perc modellmunka; utána rögzítsd az eredményt és az elakadást is. Az előkészítés és ellenőrzés együtt blokkonként további legfeljebb 20 perc; a teljes keret fejenként 5 óra.
5. A futtató csak az adott munkamappához kapjon hozzáférést. A 03-as blokkhoz szükséges Blender és képbemenet támogatása; GPU-s munka csak a tulajdonos erőforrás-foglalási szabályai szerint.

## Egységes indítóprompt

> A kijelölt blokk: block-XX. Olvasd el a blokk TASK.md fájlját és vizsgáld meg az induló fájlokat. Önállóan valósítsd meg a követelményeket, futtasd a rendelkezésedre álló engedélyezett ellenőrzéseket, és dokumentáld röviden a módosításaidat. Kizárólag a kijelölt munkaterületen dolgozz. Ne módosítsd a feladatleírást, ne olvass más modellek megoldásaiból, ne használj fizetős API-t, ne kérj hozzáférést más projektekhez vagy titkokhoz. Ha biztonsági jóváhagyásra vagy hiányzó előfeltételre van szükséged, jelezd; ha elakadsz, add meg a pontos okot. A megoldást, a saját teszteredményeket és a rövid változásleírást add át.

## Izoláció és eredmények

A repo nyilvános, csak szintetikus feladatokat tartalmaz. A megoldást lehetőleg helyben vagy elkülönített, nem publikus munkaterületen őrizd meg a kör végéig. Ha a kliens GitHub-ágra kényszeríti a mentést, ne olvassátok egymás ágait; ilyen esetben az összevetés nem tekinthető garantált vaktesztnek. A main kiindulási állapotot ne írd felül. Ne tegyél közzé kulcsot, privát kódot, személyes adatot vagy nyers promptnaplót. A független értékelő és a rejtett tesztesetek nem részei ennek a repónak. A modell saját tesztjei nem helyettesítik a független értékelést. Nincs automatikus fizetős modellváltás, éles telepítés vagy előfizetés-vásárlás.
