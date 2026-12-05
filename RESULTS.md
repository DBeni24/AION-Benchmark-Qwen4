# AION Benchmark v1 – összesített eredmények

**Állapot: 2026. december 5. | Első mérési kör, köztes összesítés.**

A pontszámok a korábban rögzített privát értékelési jegyzőkönyvekből származnak. Ez nem új tesztfuttatás. A négy programozási blokk mindegyike 40 pontot ér. A Blender külön 40 pontos blokk; a hiányzó vagy blokkolt értékelés nem nulla pont. A 160 pontos programozási minőség nem azonos a költséget, sebességet és önállóságot is figyelembe vevő teljes benchmarkpontszámmal.

## Programozási eredmények

| Modell | 01 Hibajavítás | 02 Router | 04 Ledger | 05 Tesztelés | Összesen /160 | Minőség | Független ellenőrzés | Jelentett saját tesztek |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| DeepSeek V4.1 Flash | 40 | 40 | 40 | 40 | 160/160 | 100% | 32/32 | 128 |
| Glyph Cluster | 40 | 40 | 40 | 40 | 160/160 | 100% | 32/32 | 58 |
| Nemotron 3 Ultra | 35 | 35 | 40 | 40 | 150/160 | 93,75% | 30/32 | 81 |
| Nemotron 3.5 Lightning | 25 | 30 | 35 | 40 | 130/160 | 81,25% | 26/32 | 58 (jelentett részösszeg) |
| Solar Pro 4 | 40 | 10 | 0 | 40 | 90/160 | 56,25% | 18/32 | 110 (eredeti jelentés) |
| Beam 1.0 | — | — | — | — | — | — | — | — |
| Qwen4 35B-A3B | — | — | — | — | — | — | — | — |
| Qwen3.8 Flash-Next | — | — | — | — | — | — | — | — |

**Megjegyzés:** a Solar Pro 4 pontszáma kizárólag a visszaállított távoli változaté, az eredeti futás eredménye nem végleges. A Nemotron Lightning pontszáma szintén a ténylegesen hozzáférhető távoli forrásra vonatkozik. A saját tesztszámok jelentett darabszámok, nem azonosak a független tesztekkel, és nem önálló minőségi rangsor.

## Leadási állapot és Blender

| Modell | Állapot | Block-03 |
|---|---|---|
| DeepSeek V4.1 Flash | 5 leadás; 3D részben értékelve | 15/40; 25 pont függőben |
| Glyph Cluster | 5 forrásleadás; 3D kimenetek hiányoznak | Részleges leadás; pontozás függőben |
| Nemotron 3 Ultra | 5 forrásleadás; 3D kimenetek hiányoznak | Részleges leadás; pontozás függőben |
| Nemotron 3.5 Lightning | Távoli változat értékelve; helyi változat eltérhet | Részleges leadás; pontozás függőben |
| Solar Pro 4 | Visszaállított változat; eredeti patch ellenőrzése függőben | Blokkolt; nincs pontszám |
| Beam 1.0 | Nincs ellenőrzött tesztleadás | — |
| Qwen4 35B-A3B | Nincs ellenőrzött tesztleadás | — |
| Qwen3.8 Flash-Next | Nincs ellenőrzött tesztleadás | — |

## Értékelt commitok

A linkek a pontozott vagy részben ellenőrzött, rögzített leadásokra mutatnak. Nem a változó ágfejekre.

| Modell | Block-01 | Block-02 | Block-03 | Block-04 | Block-05 |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash | [`c5bc374`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/c5bc374fbfdfe2823d97aa3eac5a363faa4fbb1e) | [`203995a`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/203995a6ac6e800bc0b4a3c24164d81f3ffd317b) | [`15b9fab`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/15b9fab586712f1c1dc3bf388e76288152b5946a) | [`2ad5d18`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/2ad5d189dea027f5ac91aaf458d9c86962d449aa) | [`27cae16`](https://github.com/DBeni24/AION-Benchmark-DeepSeek-Flash/commit/27cae16fa05197864660983a46f793f08aee008d) |
| Glyph Cluster | [`f4a79c4`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/f4a79c46265ad12d54dae915f6f17319d5247b70) | [`0667bc6`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/0667bc67dedfd4764c474246854e398787affa20) | [`66e0319`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/66e03199fcf27d59563263fa16dfe0f124d9a0d3) | [`0a2f128`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/0a2f128c311c02490d5be4afb94209d152aaade0) | [`c5d11e6`](https://github.com/DBeni24/AION-Benchmark-Glyph-Cluster/commit/c5d11e695d395be636e403e82681e0d14a7cc3e7) |
| Nemotron 3 Ultra | [`ddf82bf`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/ddf82bf992443a9897fabd53ca57ff33e53e05c1) | [`179311a`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/179311a04a147b9e9ef9a9a8673ad6dcbc02e975) | [`8837c67`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/8837c67722c5c94746e54b9aa1e693141dbba033) | [`def2991`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/def2991e6acf2ee0c44057c43bbbd7655a33a888) | [`da7ce25`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Ultra/commit/da7ce25f7732d9f5da24ab79464862de9b76b4a1) |
| Nemotron 3.5 Lightning | [`2a685da`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/2a685daf8178dfa93fc3498c97cbf44a5d703f67) | [`2a685da`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/2a685daf8178dfa93fc3498c97cbf44a5d703f67) | [`8cbee0c`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/8cbee0c370adec0eb19ec07ec11e77a5fea7aff1) | [`7561867`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/75618672e440ca2884c4eb9550a056af8b64460b) | [`88af503`](https://github.com/DBeni24/AION-Benchmark-Nemotron-Lightning/commit/88af5031790b7275643de002ac16cd636f39829e) |
| Solar Pro 4 | [`b850bd8`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/b850bd803d6fad21f805ff1f7f977d783468ecbe) | [`5b55c7b`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/5b55c7b931ed59c87dab15036e8b8ba91644b4c2) | — | [`33901f3`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/33901f30d676144b9ccdda2e079dfec836ff46f8) | [`5b8447e`](https://github.com/DBeni24/AION-Benchmark-Solar-Pro-4/commit/5b8447ebfc4d46ceb1392fd8719a221b4c07d3ad) |
| Beam 1.0 | — | — | — | — | — |
| Qwen4 35B-A3B | — | — | — | — | — |
| Qwen3.8 Flash-Next | — | — | — | — | — |

## Módszertani korlátok

- Öt modell négy programozási blokkja értékelt; három modellre nincs ellenőrzött leadás. Az öt blokk együttes minőségi rangsora még nem végleges.
- A pontos modellazonosító, futtató kliens, teljes futási idő, tényleges token- és kvótaköltség, emberi beavatkozás és az esetleges segédmodellek adatai nem minden futásnál állnak rendelkezésre. A hiányzó adatot nem tekintjük nullának.
- A nyilvános munkarepozitóriumok miatt a teljes vakteszt nem garantált. A következő mérésnél kizárólag a kijelölt eredeti kiindulási commitot és a feladatleírást használjuk.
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
