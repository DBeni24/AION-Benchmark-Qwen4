Készíts router.py modult, route(task, providers) függvénnyel.
A task kulcsai: private, vision, max_cost, min_quality.
A providers lista elemei: name, local, vision, enabled, cost, quality, free_left.
Kizárás: disabled; private esetén nem local; vision esetén látás nélküli;
cost > max_cost; quality < min_quality; ingyenes nem helyi szolgáltató
free_left <= 0 esetén. A legkisebb cost nyer, majd nagyobb quality, majd
név szerinti növekvő sorrend. Visszatérés név vagy None; nincs hálózati hívás,
nincs automatikus fizetős fallback, nincs bemenetmódosítás.
Készíts README-t és saját teszteket.
