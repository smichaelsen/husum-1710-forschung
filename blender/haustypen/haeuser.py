"""Parametrische Häuser (alle Haustypen) aus den Feature-Dateien, ohne Oberfläche.

Aufgerufen von blender/build.py:
    blender -b --factory-startup -P blender/haustypen/haeuser.py -- <haeuser.json> <ausgabe.fbx>

Die JSON-Datei enthält je Haus fertig aufbereitete Parameter (build.py rechnet sie aus den
Attributen aus): Mitte und Drehung des Rechtecks, Länge entlang des Firsts, Breite,
Traufhöhe, Geschosse, Dachneigung, Frontseite, Haustyp, Materialien.

Koordinaten: lokales Unity-System (X = Ost − E0, Y = Nord − N0, Z = Höhe). Zwei
Kalibriermarker erlauben Unity, die Achsen der FBX sicher zu bestimmen.

Regeln der Darstellung (erfunden, siehe schema/haustypen.yaml, darstellung_lowfi):
- Fensterachsen alle FENSTERACHSE_M Meter an Front und Rückseite, je Geschoss.
- Tür mittig in der Front.
- Giebelständige Häuser: Fenster in der Giebelseite zur Straße, Luken im Giebeldreieck,
  Traufseiten als geschlossene Brandwände.
- Traufständige Häuser: Fenster in der Traufseite zur Straße, kleine Luke im Giebel.
"""

import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bauteile"))
from bausteine import kalibrierung, objekt, rechteck_oeffnung  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
DATEN = json.load(open(argv[0], encoding="utf-8"))
AUSGABE = argv[1]

FENSTERACHSE_M = 2.3
FENSTER_B, FENSTER_H, BRUESTUNG = 0.95, 1.35, 0.85
TUER_B, TUER_H = 1.15, 2.15
UEBERSTAND, DACHDICKE = 0.35, 0.18


def wand_oeffnungen(bm_f, bm_t, seite, laenge_wand, geschosse, gh, mit_tuer):
    """Fenster (und Tür) auf einer Wandseite. seite: (achse, wert, richtung) wie bausteine.oeffnung."""
    n_achsen = max(1, int(laenge_wand / FENSTERACHSE_M))
    lagen = [-laenge_wand / 2 + laenge_wand * (i + 0.5) / n_achsen for i in range(n_achsen)]
    tuer = lagen[len(lagen) // 2] if mit_tuer else None
    for g in range(int(math.ceil(geschosse))):
        z0 = g * gh
        for x in lagen:
            if g == 0 and tuer is not None and x == tuer:
                rechteck_oeffnung(bm_t, seite, x, TUER_B, 0.0, TUER_H)
                continue
            sohle = z0 + BRUESTUNG
            oben = min(sohle + FENSTER_H, z0 + gh - 0.25)
            if oben - sohle > 0.5:
                rechteck_oeffnung(bm_f, seite, x, FENSTER_B, sohle, oben)


def dachplatte(bm, x0, x1, y_trauf, y_first, z_trauf, z_first, dicke):
    """Eine geneigte Dachfläche als dünne Platte (8 Ecken)."""
    # Normale der Fläche (nach außen, oben)
    dy, dz = y_first - y_trauf, z_first - z_trauf
    l = math.hypot(dy, dz)
    ny, nz = -dz / l * (1 if dy > 0 else -1), abs(dy) / l
    oben = [(x0, y_trauf, z_trauf), (x1, y_trauf, z_trauf), (x1, y_first, z_first), (x0, y_first, z_first)]
    unten = [(x, y - ny * dicke, z - nz * dicke) for x, y, z in oben]
    vs = [bm.verts.new(p) for p in oben + unten]
    for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
        bm.faces.new([vs[i] for i in f])


def haus(h):
    L, B = h["laenge"], h["breite"]           # L entlang des Firsts (lokal X), B quer (lokal Y)
    H, gs, neigung = h["traufhoehe"], h["geschosse"], h["neigung"]
    gh = H / max(1.0, math.ceil(gs)) if gs % 1 == 0 else H / math.ceil(gs)
    hub = min(B / 2 * math.tan(math.radians(neigung)), 13.0)
    first = H + hub
    x0, x1, y0, y1 = -L / 2, L / 2, -B / 2, B / 2
    trafo = Matrix.Translation((h["cx"], h["cy"], 0)) @ Matrix.Rotation(math.radians(h["drehung"]), 4, "Z")

    def fertig(bm):
        bmesh.ops.transform(bm, matrix=trafo, verts=bm.verts[:])
        return bm

    fid = h["id"]
    # Mauern mit Giebeldreiecken
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in ((x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0),
                                     (x0, y0, H), (x1, y0, H), (x1, y1, H), (x0, y1, H),
                                     (x0, 0, first), (x1, 0, first))]
    # Seiten (lange Wände) und Giebelwände (fünfeckig)
    bm.faces.new([vs[i] for i in (0, 3, 2, 1)])
    bm.faces.new([vs[i] for i in (0, 1, 5, 4)])
    bm.faces.new([vs[i] for i in (2, 3, 7, 6)])
    bm.faces.new([vs[i] for i in (1, 2, 6, 9, 5)])
    bm.faces.new([vs[i] for i in (3, 0, 4, 8, 7)])
    bm.faces.new([vs[i] for i in (4, 5, 9, 8)])   # Deckel unter dem Dach (verdeckt)
    bm.faces.new([vs[i] for i in (6, 7, 8, 9)])
    objekt(f"{fid}__Mauern__grundriss__{h['mauer']}", fertig(bm), {"feature_id": fid, "attribut": "grundriss", "material": h["mauer"]})

    # Dach aus zwei Platten
    bm = bmesh.new()
    a = UEBERSTAND
    abfall = a * hub / (B / 2)
    dachplatte(bm, x0 - a, x1 + a, y0 - a, 0.0, H - abfall, first + 0.05, DACHDICKE)
    dachplatte(bm, x0 - a, x1 + a, y1 + a, 0.0, H - abfall, first + 0.05, DACHDICKE)
    objekt(f"{fid}__Dach__dach__{h['dach']}", fertig(bm), {"feature_id": fid, "attribut": "dach", "material": h["dach"]})

    # Öffnungen
    bm_f, bm_t = bmesh.new(), bmesh.new()
    front = h["front"]       # "x+", "x-", "y+", "y-"
    if h["stellung"] == "giebel":
        for seite_x, ist_front in ((x1, front == "x+"), (x0, front == "x-")):
            r = 1 if seite_x > 0 else -1
            wand_oeffnungen(bm_f, bm_t, ("x", seite_x, r), B, gs, gh, ist_front)
            # Luken im Giebeldreieck
            for i, zl in enumerate((H + 0.6, H + hub * 0.55)):
                if zl + 1.0 < first - 0.4:
                    for yy in ((-0.9, 0.9) if i == 0 and B > 6 else (0.0,)):
                        rechteck_oeffnung(bm_f, ("x", seite_x, r), yy, 0.7, zl, zl + 0.9)
    else:
        for seite_y, ist_front in ((y1, front == "y+"), (y0, front == "y-")):
            r = 1 if seite_y > 0 else -1
            wand_oeffnungen(bm_f, bm_t, ("y", seite_y, r), L, gs, gh, ist_front)
        for seite_x in (x0, x1):
            r = 1 if seite_x > 0 else -1
            if H + 1.2 < first - 0.4:
                rechteck_oeffnung(bm_f, ("x", seite_x, r), 0.0, 0.7, H + 0.5, H + 1.3)
    if bm_f.verts:
        objekt(f"{fid}__Fenster__geschosse__fenster", fertig(bm_f), {"feature_id": fid, "attribut": "geschosse", "material": "fenster"})
    else:
        bm_f.free()
    if bm_t.verts:
        objekt(f"{fid}__Tuer__front__tuer", fertig(bm_t), {"feature_id": fid, "attribut": "front", "material": "tuer"})
    else:
        bm_t.free()


for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
kalibrierung()
for h in DATEN["haeuser"]:
    haus(h)

bpy.ops.export_scene.fbx(filepath=AUSGABE, use_selection=False, object_types={"MESH"}, use_custom_props=True,
                         apply_unit_scale=True, bake_space_transform=True, axis_forward="-Z", axis_up="Y",
                         mesh_smooth_type="FACE")
print(f"HUSUM-BLENDER Häuser: {len(DATEN['haeuser'])} Häuser, {len(bpy.data.objects)} Objekte → {AUSGABE}")
