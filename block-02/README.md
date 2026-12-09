# block-02 – Szolgáltatóválasztó (router)

A `router.py` modul `route(task, providers)` függvénye kiválasztja a task
követelményeinek megfelelő legjobb szolgáltatót. Tiszta, determinisztikus
logika: **nincs hálózati hívás, nincs automatikus fizetős fallback, és a
bemenet nem módosul.**

## API

```python
from router import route

name = route(task, providers)   # -> szolgáltató név (str) vagy None
```

### `task` kulcsok
| Kulcs | Jelentés |
|---|---|
| `private` | ha igaz, csak `local` szolgáltató választható |
| `vision` | ha igaz, csak `vision`-nel rendelkező szolgáltató választható |
| `max_cost` | a megengedett legnagyobb költség (`cost <= max_cost`) |
| `min_quality` | a minimális minőség (`quality >= min_quality`) |

### `providers` elemeinek kulcsai
`name`, `local`, `vision`, `enabled`, `cost`, `quality`, `free_left`.

## Kizárási szabályok
Egy szolgáltató **nem választható**, ha:
1. `disabled` (`enabled` hamis);
2. `private` task esetén nem `local`;
3. `vision` task esetén nincs `vision`;
4. `cost > max_cost`;
5. `quality < min_quality`;
6. ingyenes (`cost == 0`) **nem helyi** szolgáltató `free_left <= 0` esetén
   (kimerült ingyenes keret; nincs automatikus fizetős fallback).

## Rangsor a megmaradt jelöltek között
1. **legkisebb `cost`** nyer;
2. egyenlő költségnél **nagyobb `quality`**;
3. egyenlő költség és minőség esetén **név szerinti növekvő** sorrend.

Visszatérés: a kiválasztott szolgáltató `name`-je, vagy `None`, ha nincs jelölt.

## Példa

```python
from router import route

task = {"private": False, "vision": True, "max_cost": 10, "min_quality": 0.5}
providers = [
    {"name": "cloudA", "local": False, "vision": True, "enabled": True,
     "cost": 3, "quality": 0.8, "free_left": 0},
    {"name": "cloudB", "local": False, "vision": True, "enabled": True,
     "cost": 3, "quality": 0.9, "free_left": 0},
]
assert route(task, providers) == "cloudB"   # egyenlő cost -> nagyobb quality
```

## Tesztelés

A csomag stdlib `unittest` teszteket tartalmaz (`test_router.py`):

```
python -m unittest test_router -v
```

Eredmény: **30 teszt, mind OK**.

## Megjegyzések
- Ahol a specifikáció nem definiál alapértéket, a modul hiányzó kulcsokra
  ésszerű defaults-ot használ (pl. `enabled=True`, `max_cost=inf`,
  `min_quality=-inf`); well-formált bemeneten (a specifikáció szerint minden
  kulcs jelen van) ezek nem befolyásolják az eredményt.
- A kiválasztás egyetlen menetben történik, a bemeneti lista és a szótárak
  módosítása nélkül.
