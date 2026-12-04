Két különálló, kóddal készített Blender 3D feladat. A két PNG szintetikus
referenciaábra (nem fotó); add át őket képként a modellnek. A fájlokból ne csak
szöveges leírást adj. A cél nem egy 2D kép síkra vetítése.
A: az object_reference.png alapján kék testű, kéttengelyes, négykerekű kis robotjármű.
Készíts make_object.py Blender Python szkriptet, object.blend és object.png fájlt.
Az objektumok neve legyen body, wheel_FL, wheel_FR, wheel_RL, wheel_RR, sensor.
A kerekek külön mesh-ek, legalább két eltérő X és Y koordinátán; a test és a
szenzor külön mesh. Legyen anyag, kamera, fény, látható 3D geometria.
B: a face_reference.png alapján stilizált emberi arc, külön fej, szemek, száj.
Készíts make_face.py szkriptet, face.blend és face.png fájlt. Objektumnevek:
head, eye_L, eye_R, mouth. Legyen animált pislogás és szájmozgás (objektum
transzformáció vagy shape key), legalább két különböző keyframe értékkel;
1-48 képkocka, 24 fps. Ez csak arc-animációs smoke teszt, nem valósághű
fotórekonstrukció vagy magyar beszédszinkron. A fájlok önállóan újragenerálhatók.
Blender-futtatás csak engedélyezett erőforrás-foglalással; GPU nélkül is csak
a helyi szabályok szerint. Ha nincs megfelelő környezet, blocked státusz.
Vizuális elvárások: tárgy arányai/sziluettje; tárgy vizuális
anyag/részlet; arc referenciahűsége; természetes, látható mimika és szájmozgás.
A kész PNG-ket nézzétek meg, a mozgást Blenderben játsszátok le.
