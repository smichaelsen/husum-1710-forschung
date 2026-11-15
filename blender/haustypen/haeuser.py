"""Parametrische Häuser (alle Haustypen) aus den Feature-Dateien, ohne Oberfläche.

Aufgerufen von blender/build.py:
    blender -b --factory-startup -P blender/haustypen/haeuser.py -- <haeuser.json> <ausgabe.fbx>

Die JSON-Datei enthält je Haus fertig aufbereitete Parameter (build.py rechnet sie aus den
Attributen aus): Mitte und Drehung des Rechtecks, Länge entlang des Firsts, Breite,
Traufhöhe, Geschosse, Dachneigung, Frontseite, Haustyp, Materialien.

Koordinaten: lokales Unity-System (X = Ost − E0, Y = Nord − N0, Z = Höhe). Zwei
Kalibriermarker erlauben Unity, die Achsen der FBX sicher zu bestimmen.

Regeln der Darstellung (erfunden, E-027 und E-029, schema/haustypen.yaml → darstellung_regeln):
- Fensterachsen alle FENSTERACHSE_M Meter an Front und Rückseite, je Geschoss.
- Tür mittig in der Front.
- Giebelständige Häuser: Fenster in der Giebelseite zur Straße, Luken im Giebeldreieck,
  Traufseiten als geschlossene Brandwände.
- Traufständige Häuser: Fenster in der Traufseite zur Straße, kleine Luke im Giebel.
- Fassadenbausteine aus blender/bauteile/fassade.py: echte Öffnungen mit Laibung,
  Kreuzstockfenster mit Bleiverglasung, Tür mit Stufe und Oberlicht, Sockel, umlaufendes
  Traufgesims. Diese Teile tragen das Attribut „darstellungsregel“ (Belegstufe erfunden).
"""

import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bauteile"))
import fassade  # noqa: E402
from bausteine import box_uv, kalibrierung, objekt  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
DATEN = json.load(open(argv[0], encoding="utf-8"))
AUSGABE = argv[1]

FENSTERACHSE_M = 2.3
UEBERSTAND, DACHDICKE = 0.35, 0.18
R = fassade.REGELN


def dachplatte(bm, x0, x1, y_trauf, y_first, z_trauf, z_first, dicke):
    """Eine geneigte Dachfläche als dünne Platte (8 Ecken)."""
    dy, dz = y_first - y_trauf, z_first - z_trauf
    l = math.hypot(dy, dz)
    ny, nz = -dz / l * (1 if dy > 0 else -1), abs(dy) / l
    oben = [(x0, y_trauf, z_trauf), (x1, y_trauf, z_trauf), (x1, y_first, z_first), (x0, y_first, z_first)]
    unten = [(x, y - ny * dicke, z - nz * dicke) for x, y, z in oben]
    vs = [bm.verts.new(p) for p in oben + unten]
    for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
        bm.faces.new([vs[i] for i in f])


def geschossebenen(H, gs):
    """Geschosse als (Unterkante, Höhe). Ein halbes Geschoss ist ein Drempel mit halber Höhe."""
    voll = int(gs)
    halb = gs - voll > 0
    gh = H / (voll + (0.5 if halb else 0))
    ebenen = [(i * gh, gh) for i in range(voll)]
    if halb:
        ebenen.append((voll * gh, gh / 2))
    return ebenen


def achsen(u0, u1):
    n = max(1, int((u1 - u0) / FENSTERACHSE_M))
    return [u0 + (u1 - u0) * (i + 0.5) / n for i in range(n)]


def wand_oeffnungen(bms, wand, u0, u1, ebenen, mit_tuer):
    """Fensterachsen je Geschoss, Tür mittig im Erdgeschoss. Rückgabe: Löcher und Türrechteck."""
    loecher, tuer_rect = [], None
    lagen = achsen(u0, u1)
    tuer_u = lagen[len(lagen) // 2] if mit_tuer else None
    for i, (z0, gh) in enumerate(ebenen):
        drempel = i == len(ebenen) - 1 and gh < ebenen[0][1] * 0.75
        for u in lagen:
            if i == 0 and u == tuer_u:
                tuer_rect = fassade.tuer(bms, wand, u, z0 + gh - R["fenster_abstand_oben"])
                loecher.append(tuer_rect)
                continue
            if drempel:
                sohle, oben, b = z0 + 0.25, z0 + gh - 0.3, 0.8
            else:
                sohle = z0 + R["bruestung"]
                oben = min(sohle + R["fenster_hoehe"], z0 + gh - R["fenster_abstand_oben"])
                b = None
            if oben - sohle >= 0.5:
                loecher.append(fassade.fenster(bms, wand, u, sohle, oben, b))
    return loecher, tuer_rect


def haus(h):
    L, B = h["laenge"], h["breite"]           # L entlang des Firsts (lokal X), B quer (lokal Y)
    H, gs, neigung = h["traufhoehe"], h["geschosse"], h["neigung"]
    ebenen = geschossebenen(H, gs)
    hub = min(B / 2 * math.tan(math.radians(neigung)), 13.0)
    first = H + hub
    x0, x1, y0, y1 = -L / 2, L / 2, -B / 2, B / 2
    trafo = Matrix.Translation((h["cx"], h["cy"], 0)) @ Matrix.Rotation(math.radians(h["drehung"]), 4, "Z")
    fid = h["id"]

    bms = {k: bmesh.new() for k in ("mauer", "sockel", "rahmen", "glas", "tuer", "stufe")}
    front = h["front"]       # "x+", "x-", "y+", "y-"
    waende = {
        "y-": (fassade.Wand("y", y0, -1), x0, x1, [(x0, 0), (x1, 0), (x1, H), (x0, H)]),
        "y+": (fassade.Wand("y", y1, 1), x0, x1, [(x0, 0), (x1, 0), (x1, H), (x0, H)]),
        "x-": (fassade.Wand("x", x0, -1), y0, y1, [(y0, 0), (y1, 0), (y1, H), (0, first), (y0, H)]),
        "x+": (fassade.Wand("x", x1, 1), y0, y1, [(y0, 0), (y1, 0), (y1, H), (0, first), (y0, H)]),
    }
    # Welche Wände Fenster bekommen (E-027): giebelständig die Giebel, traufständig die Traufseiten
    mit_fenstern = ("x-", "x+") if h["stellung"] == "giebel" else ("y-", "y+")
    sh, su = R["sockel"]
    for seite, (wand, u0, u1, umriss) in waende.items():
        loecher, tuer_rect = [], None
        if seite in mit_fenstern:
            loecher, tuer_rect = wand_oeffnungen(bms, wand, u0, u1, ebenen, seite == front)
        ist_giebel = seite in ("x-", "x+")
        # Umlaufendes Traufgesims knapp unter der Traufe, auch über die Giebelseiten
        o, u_, d = R["traufgesims"]
        fassade.band(bms["mauer"], wand, u0 - 0.02, u1 + 0.02, H - u_, H - o, d)
        if ist_giebel:
            if h["stellung"] == "giebel":
                for i, zl in enumerate((H + 0.6, H + hub * 0.55)):
                    if zl + 1.0 < first - 0.4:
                        for uu in ((-0.9, 0.9) if i == 0 and B > 6 else (0.0,)):
                            loecher.append(fassade.luke(bms, wand, uu, zl))
            elif H + 1.3 < first - 0.4:
                loecher.append(fassade.luke(bms, wand, 0.0, H + 0.5, 0.7, 0.8))
        fassade.wandflaeche(bms["mauer"], wand, umriss, loecher)
        aussparung = [(tuer_rect[0] - R["stufe"][0], tuer_rect[1] + R["stufe"][0])] if tuer_rect else []
        fassade.band(bms["sockel"], wand, u0 - su, u1 + su, -0.2, sh, su, aussparung)

    def fertig(bm, tauschen=False):
        box_uv(bm, tauschen=tauschen)           # UVs im lokalen System: Wände achsparallel
        bmesh.ops.transform(bm, matrix=trafo, verts=bm.verts[:])
        return bm

    teile = (("mauer", "Mauern", "grundriss", h["mauer"]),
             ("sockel", "Sockel", "darstellungsregel", "mauer_sockel"),
             ("rahmen", "Rahmen", "darstellungsregel", "rahmen"),
             ("glas", "Glas", "darstellungsregel", "glas"),
             ("tuer", "Tuer", "darstellungsregel", "tuer"),
             ("stufe", "Stufe", "darstellungsregel", "werkstein"))
    for schluessel, teil, attribut, material in teile:
        bm = bms[schluessel]
        if not bm.verts:
            bm.free()
            continue
        objekt(f"{fid}__{teil}__{attribut}__{material}", fertig(bm, tauschen=schluessel == "tuer"),
               {"feature_id": fid, "attribut": attribut, "material": material}, normalen=False, uv=False)

    # Dach aus zwei Platten
    bm = bmesh.new()
    a = UEBERSTAND
    abfall = a * hub / (B / 2)
    dachplatte(bm, x0 - a, x1 + a, y0 - a, 0.0, H - abfall, first + 0.05, DACHDICKE)
    dachplatte(bm, x0 - a, x1 + a, y1 + a, 0.0, H - abfall, first + 0.05, DACHDICKE)
    objekt(f"{fid}__Dach__dach__{h['dach']}", fertig(bm), {"feature_id": fid, "attribut": "dach", "material": h["dach"]},
           uv=False)


for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
kalibrierung()
for h in DATEN["haeuser"]:
    haus(h)

bpy.ops.export_scene.fbx(filepath=AUSGABE, use_selection=False, object_types={"MESH"}, use_custom_props=True,
                         apply_unit_scale=True, bake_space_transform=True, axis_forward="-Z", axis_up="Y",
                         mesh_smooth_type="FACE")
print(f"HUSUM-BLENDER Häuser: {len(DATEN['haeuser'])} Häuser, {len(bpy.data.objects)} Objekte → {AUSGABE}")
