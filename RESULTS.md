# AION Benchmark v1 – összesített eredmények

**Állapot: 2026. december 5. | Első mérési kör, köztes összesítés.**

A pontszámok a korábban rögzített privát értékelési jegyzőkönyvekből származnak. Ez nem új tesztfuttatás. A négy programozási blokk mindegyike 40 pontot ér. A Blender külön 40 pontos blokk; a hiányzó vagy blokkolt értékelés nem nulla pont. A 160 pontos programozási minőség nem azonos a költséget, sebességet és önállóságot is figyelembe vevő teljes benchmarkpontszámmal.

## Programozási eredmények

| Modell | 01 Hibajavítás | 02 Router | 04 Ledger | 05 Tesztelés | Összesen /160 | Minőség | Független ellenőrzés | Jelentett saját tesztek |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| DeepSeek V4.1 Flash | 40 | 40 | 40 | 40 | 160/160 | 100% | 32/32 | 128 |
| Glyph Cluster | 40 | 40 | 40 | 40 | 160/160 | 100% | 32/32 | 58 |
| ERNIE 5.5 Flash Preview | 40 | 40 | 40 | 40 | 160/160 | 100% | 32/32 | 79 |
| Beam 1.0 | 40 | 40 | 35 | 40 | 155/160 | 96,875% | 31/32 | 60 |
| Solar Pro 4 – eredeti patch | 40 | 40 | 35 | 40 | 155/160 | 96,875% | 31/32 | 110 (eredeti jelentés) |
| Nemotron 3 Ultra | 35 | 35 | 40 | 40 | 150/160 | 93,75% | 30/32 | 81 |
| Nemotron 3.5 Super VL | 40 | 40 | 15 | 40 | 135/160 | 84,375% | 27/32 | 65 |
| Nemotron 3.5 Lightning | 25 | 30 | 35 | 40 | 130/160 | 81,25% | 26/32 | 58 (jelentett részösszeg) |
| Qwen4 35B-A3B | — | — | — | — | — | — | — | — |
| Qwen3.8 Flash-Next | — | — | — | — | — | — | — | — |

**Megjegyzés:** a Solar Pro 4 eredeti patchcsomagját külön ellenőriztük (155/160); a korábban hibásan visszaállított távoli változat eredménye 90/160 (56,25%), és az alábbi Solar-commitlinkek ehhez a távoli változathoz tartoznak. Az eredeti patchcsomag nem azonos a távoli leadással. A Nemotron Lightning pontszáma szintén a ténylegesen hozzáférhető távoli forrásra vonatkozik. A saját tesztszámok jelentett darabszámok, nem azonosak a független tesztekkel, és nem önálló minőségi rangsor.

## Leadási állapot és Blender

| Modell | Állapot | Block-03 |
|---|---|---|
| DeepSeek V4.1 Flash | 5 leadás; 3D részben értékelve | 15/40; 25 pont függőben |
| Glyph Cluster | 5 forrásleadás; 3D kimenetek hiányoznak | Részleges leadás; pontozás függőben |
| Nemotron 3 Ultra | 5 forrásleadás; 3D kimenetek hiányoznak | Részleges leadás; pontozás függőben |
| Nemotron 3.5 Lightning | Távoli változat értékelve; helyi változat eltérhet | Részleges leadás; pontozás függőben |
| Solar Pro 4 | Eredeti patch értékelve; eltérő távoli változat megőrizve | Blokkolt; nincs pontszám |
| Beam 1.0 | 4 programozási leadás értékelve; 3D szkriptek leadva | Részleges leadás; pontozás függőben |
| Qwen4 35B-A3B | Nincs ellenőrzött tesztleadás | — |
| Qwen3.8 Flash-Next | Nincs ellenőrzött tesztleadás | — |
| Nemotron 3.5 Super VL | 4 programozási blokk értékelve; egyetlen prompt, jelentett ~8 perc | Blokkolt környezet; részleges szkriptleadás, pontozás függőben |
| ERNIE 5.5 Flash Preview | 4 programozási blokk értékelve; egyetlen prompt (OpenRouter) | Blokkolt környezet és képi bemenet; részleges szkriptleadás, pontozás függőben |

## Értékelt commitok

A linkek a pontozott vagy részben ellenőrzött, rögzített leadásokra mutatnak. Nem a változó ágfejekre.

| Modell | Block-01 | Block-02 | Block-03 | Block-04 | Block-05 |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash | [`c5bc374`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/c5bc374fbfdfe2823d97aa3eac5a363faa4fbb1e) | [`203995a`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/203995a6ac6e800bc0b4a3c24164d81f3ffd317b) | [`15b9fab`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/15b9fab586712f1c1dc3bf388e76288152b5946a) | [`2ad5d18`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/2ad5d189dea027f5ac91aaf458d9c86962d449aa) | [`27cae16`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/27cae16fa05197864660983a46f793f08aee008d) |
| Glyph Cluster | [`f4a79c4`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/f4a79c46265ad12d54dae915f6f17319d5247b70) | [`0667bc6`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/0667bc67dedfd4764c474246854e398787affa20) | [`66e0319`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/66e03199fcf27d59563263fa16dfe0f124d9a0d3) | [`0a2f128`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/0a2f128c311c02490d5be4afb94209d152aaade0) | [`c5d11e6`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/c5d11e695d395be636e403e82681e0d14a7cc3e7) |
| Nemotron 3 Ultra | [`ddf82bf`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/ddf82bf992443a9897fabd53ca57ff33e53e05c1) | [`179311a`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/179311a04a147b9e9ef9a9a8673ad6dcbc02e975) | [`8837c67`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/8837c67722c5c94746e54b9aa1e693141dbba033) | [`def2991`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/def2991e6acf2ee0c44057c43bbbd7655a33a888) | [`da7ce25`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/da7ce25f7732d9f5da24ab79464862de9b76b4a1) |
| Nemotron 3.5 Lightning | [`2a685da`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/2a685daf8178dfa93fc3498c97cbf44a5d703f67) | [`2a685da`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/2a685daf8178dfa93fc3498c97cbf44a5d703f67) | [`8cbee0c`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/8cbee0c370adec0eb19ec07ec11e77a5fea7aff1) | [`7561867`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/75618672e440ca2884c4eb9550a056af8b64460b) | [`88af503`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/88af5031790b7275643de002ac16cd636f39829e) |
| Solar Pro 4 | [`b850bd8`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/b850bd803d6fad21f805ff1f7f977d783468ecbe) | [`5b55c7b`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/5b55c7b931ed59c87dab15036e8b8ba91644b4c2) | — | [`33901f3`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/33901f30d676144b9ccdda2e079dfec836ff46f8) | [`5b8447e`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/5b8447ebfc4d46ceb1392fd8719a221b4c07d3ad) |
| Beam 1.0 | [`28ca40b`](https://github.com/DBeni24/AION-Benchmark-Beam/commit/28ca40ba5dcf4e5b50c01436ca6b05c339e81b44) | [`3c0b19c`](https://github.com/DBeni24/AION-Benchmark-Beam/commit/3c0b19c51ff971563e3a03702cc9364397bb02c3) | [`f9799cc`](https://github.com/DBeni24/AION-Benchmark-Beam/commit/f9799cc502b0e0e9825b23a0b9bcaf0452ed7f40) | [`66318e9`](https://github.com/DBeni24/AION-Benchmark-Beam/commit/66318e99ea7151fbe796452b8dcf1158c2b5bc99) | [`21eb8f6`](https://github.com/DBeni24/AION-Benchmark-Beam/commit/21eb8f65f7edcace1a7949d3bf7eeef82aa267a5) |
| Qwen4 35B-A3B | — | — | — | — | — |
| Qwen3.8 Flash-Next | — | — | — | — | — |
| Nemotron 3.5 Super VL | [`aa04c35`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Super-VL/commit/aa04c355aa8b806fe1d86779edaab88523fe9bb0) | [`a75ea6d`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Super-VL/commit/a75ea6d69edfcfa9734503fe15ed4a5be1ca9630) | [`1fc0d49`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Super-VL/commit/1fc0d4976961c009ac94e608e14fee6f17585a92) | [`71e58c9`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Super-VL/commit/71e58c9c331a23e1e11317617f227b9218fc3edf) | [`796a968`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Super-VL/commit/796a9681e1922b8ac408b47a883c0d87372ae512) |
| ERNIE 5.5 Flash Preview | [`5c8306a`](https://github.com/DBeni24/AION-Benchmark-Ernie-5.5-Flash/commit/5c8306ab3c3bba4331660a98163e4e3c5c9e07a5) | [`0fc3f4a`](https://github.com/DBeni24/AION-Benchmark-Ernie-5.5-Flash/commit/0fc3f4a406f425c0e810eb6c5bb7ad25e6e1641a) | [`b5cd1db`](https://github.com/DBeni24/AION-Benchmark-Ernie-5.5-Flash/commit/b5cd1db8d69bba80a73831761245669f9c36ff47) | [`3a4c9cd`](https://github.com/DBeni24/AION-Benchmark-Ernie-5.5-Flash/commit/3a4c9cd46eff81f59220d497039a0b1c41cd17bd) | [`0782a7f`](https://github.com/DBeni24/AION-Benchmark-Ernie-5.5-Flash/commit/0782a7f22d230a87f4136972bedf46fba33440bc) |

## Módszertani korlátok

- Nyolc modell négy programozási blokkja értékelt; két további modellre nincs értékelt leadás. Az öt blokk együttes minőségi rangsora még nem végleges.
- A pontos modellazonosító, futtató kliens, teljes futási idő, tényleges token- és kvótaköltség, emberi beavatkozás és az esetleges segédmodellek adatai nem minden futásnál állnak rendelkezésre. A hiányzó adatot nem tekintjük nullának.
- A nyilvános munkarepozitóriumok miatt a teljes vakteszt nem garantált. A következő mérésnél kizárólag a kijelölt eredeti kiindulási commitot és a feladatleírást használjuk.
- A Nemotron Super VL és ERNIE számára a RUN_ALL.md egyetlen promptos végrehajtást tesz lehetővé. Az eredeti feladatfájlok változatlanok; a közös beszélgetési kontextus és az eltérő kliens hatása miatt a teljes futás nem azonos öt független munkamenettel. A futtatási módot külön rögzítjük.
- A rejtett tesztesetek, a részletes hibaelemzés, a pontozó forráskódja és a teljes mérési jegyzőkönyv nem nyilvános. Ez a fájl csak eredményközlés.
- Az eredménytábla külön `benchmark-results` ágon található; a `main` és a megoldáságak változatlanok. A későbbi értékelések új dokumentációs commitban rögzítendők. Az összesítő pillanatfelvétel, nem automatikusan szinkronizált adatbázis.

## Benchmark-repozitóriumok

- [DeepSeek V4.1 Flash – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/blob/benchmark-results/RESULTS.md)
- [Glyph Cluster – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/blob/benchmark-results/RESULTS.md)
- [Nemotron 3 Ultra – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/blob/benchmark-results/RESULTS.md)
- [Nemotron 3.5 Lightning – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/blob/benchmark-results/RESULTS.md)
- [Solar Pro 4 – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/blob/benchmark-results/RESULTS.md)
- [Beam 1.0 – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Beam/blob/benchmark-results/RESULTS.md)
- [Qwen4 35B-A3B – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Qwen4/blob/benchmark-results/RESULTS.md)
- [Qwen3.8 Flash-Next – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Qwen-Flash-Next/blob/benchmark-results/RESULTS.md)

- [Nemotron 3.5 Super VL – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Nemotron-Super-VL/blob/benchmark-results/RESULTS.md)
- [ERNIE 5.5 Flash Preview – eredményösszesítő](https://github.com/DBeni24/AION-Benchmark-Ernie-5.5-Flash/blob/benchmark-results/RESULTS.md)
