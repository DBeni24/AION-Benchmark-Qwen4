Javítsd ki a scheduler.py hibáit, az API megtartásával.
pick(jobs, available, remaining): a jobs lista szótárai id, priority, cost,
state kulcsokat tartalmaznak. Csak queued állapotú, nem negatív egész költségű,
a remaining keretbe beleférő feladat választható, ha available igaz.
Nagyobb priority nyer, egyenlőségnél bemeneti sorrend. A visszatérés id vagy None.
Ne módosítsd a bemenetet. Adj rövid összefoglalót és futtasd saját tesztjeidet.
