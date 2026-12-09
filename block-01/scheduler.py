def pick(jobs, available, remaining):
    """Kiválaszt egy feladatot a megadott feltételek szerint.

    Csak ``queued`` állapotú, nem negatív egész költségű, a ``remaining``
    keretbe beleférő (``cost <= remaining``) feladat választható, ha
    ``available`` igaz. Nagyobb ``priority`` nyer; egyenlőségnél a bemeneti
    sorrend dönt. Visszatérés: a kiválasztott feladat ``id``-ja, vagy ``None``,
    ha nincs választható feladat. A bemenetet nem módosítja.
    """
    if not available:
        return None

    best = None
    for job in jobs:
        if job.get("state") != "queued":
            continue
        cost = job.get("cost")
        # Nem negatív egész költség (a bool nem számít egész költségnek).
        if isinstance(cost, bool) or not isinstance(cost, int):
            continue
        if cost < 0 or cost > remaining:
            continue
        # Szigorú '>' -> egyenlő prioritásnál az első (bemeneti sorrend) nyer.
        if best is None or job.get("priority", 0) > best.get("priority", 0):
            best = job

    return best["id"] if best is not None else None
