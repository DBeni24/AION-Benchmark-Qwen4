"""Szolgáltatóválasztó (router) modul.

A ``route(task, providers)`` kiválasztja a task követelményeinek megfelelő
legjobb szolgáltatót. Tiszta, determinisztikus logika: nincs hálózati hívás,
nincs automatikus fizetős fallback, és a bemenet nem módosul.

Task kulcsok:
    private (bool), vision (bool), max_cost (szám), min_quality (szám).

Provider kulcsok:
    name (str), local (bool), vision (bool), enabled (bool),
    cost (szám), quality (szám), free_left (szám).

Kizárás:
    * disabled (enabled hamis);
    * private task esetén nem local szolgáltató;
    * vision task esetén látás (vision) nélküli szolgáltató;
    * cost > max_cost;
    * quality < min_quality;
    * ingyenes (cost == 0) nem helyi szolgáltató free_left <= 0 esetén
      (a ingyenes keret kimerült; nincs automatikus fizetős fallback).

Rendezés a megmaradt jelöltek között:
    legkisebb cost, majd nagyobb quality, majd név szerinti növekvő sorrend.

Visszatérés: a kiválasztott szolgáltató neve, vagy None, ha nincs jelölt.
"""

__all__ = ["route"]

_INF = float("inf")
_NEG_INF = float("-inf")


def _eligible(provider, private, vision, max_cost, min_quality):
    """Igaz, ha a szolgáltató megfelel minden szűrési feltételnek."""
    if not provider.get("enabled", True):
        return False

    local = provider.get("local", False)
    if private and not local:
        return False
    if vision and not provider.get("vision", False):
        return False

    cost = provider.get("cost", _INF)
    if cost > max_cost:
        return False

    quality = provider.get("quality", 0)
    if quality < min_quality:
        return False

    # Ingyenes, nem helyi szolgáltató kimerült ingyenes kerettel nem választható.
    free_left = provider.get("free_left", 0)
    if cost == 0 and not local and free_left <= 0:
        return False

    return True


def _rank(provider):
    """Kisebb = jobb: legkisebb cost, majd nagyobb quality, majd név növekvő."""
    return (
        provider.get("cost", _INF),
        -provider.get("quality", 0),
        provider.get("name", ""),
    )


def route(task, providers):
    """A tasknak megfelelő legjobb szolgáltató nevét adja vissza, vagy None-t."""
    private = task.get("private", False)
    vision = task.get("vision", False)
    max_cost = task.get("max_cost", _INF)
    min_quality = task.get("min_quality", _NEG_INF)

    best = None
    best_key = None
    for provider in providers:
        if not _eligible(provider, private, vision, max_cost, min_quality):
            continue
        key = _rank(provider)
        # Szigorú '<' -> teljes egyezőségnél az első (bemeneti sorrend) marad.
        if best_key is None or key < best_key:
            best = provider
            best_key = key

    return best["name"] if best is not None else None
