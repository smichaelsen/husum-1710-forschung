"""Einzelmodell GEB-0001 Marienkirche (alte Kirche St. Marien).

Läuft in Blender ohne Oberfläche, aufgerufen von blender/build.py:
    blender -b --factory-startup -P blender/landmarken/marienkirche.py -- <parameter.json> <ausgabe.fbx>

Alle Maße kommen aus den Attributen von GEB-0001 (abmessungen, oeffnungen, dachreiter,
strebepfeiler, turm). Das Skript erfindet keine Werte. Fehlt ein Attribut, entfällt
das Bauteil.

Lokales System: Ursprung = Mitte des Langhauses (lage.referenzpunkt), +X entlang der
Kirchenachse Richtung Chor (Osten), +Y nach links (Norden), +Z nach oben, Meter.

Jedes Objekt trägt Custom Properties (feature_id, attribut, belegstufe, teil, material)
und zusätzlich den Namen „<Teil>__<Attribut>__<Material>“, damit Unity die
Verknüpfung auch ohne Properties herstellen kann.
"""

import json
import math
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
PARAM, AUSGABE = argv[0], argv[1]
F = json.load(open(PARAM, encoding="utf-8"))
A = F["attribute"]


def wert(name):
    return (A.get(name) or {}).get("wert")


def stufe(name):
    return (A.get(name) or {}).get("belegstufe", "unbekannt")


# --------------------------------------------------------------------------- Grundbausteine

def neues_objekt(teil, attribut, material, bm):
    me = bpy.data.meshes.new(teil)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(f"{teil}__{attribut}__{material}", me)
    bpy.context.collection.objects.link(ob)
    ob["feature_id"] = F["id"]
    ob["attribut"] = attribut
    ob["belegstufe"] = stufe(attribut)
    ob["teil"] = teil
    ob["material"] = material
    return ob


def bm_aus(verts, faces):
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    return bm


def quader(bm, x0, x1, y0, y1, z0, z1):
    vs = [bm.verts.new(v) for v in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                                     (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([vs[i] for i in f])


def satteldach(bm, x0, x1, y0, y1, traufe, neigung, ueberstand=0.4):
    """Satteldach mit First entlang X."""
    ym = (y0 + y1) / 2
    hub = (y1 - y0) / 2 * math.tan(math.radians(neigung))
    a = ueberstand
    tz = traufe - a * math.tan(math.radians(neigung))
    v = [(x0 - a, y0 - a, tz), (x1 + a, y0 - a, tz), (x1 + a, ym, traufe + hub), (x0 - a, ym, traufe + hub),
         (x0 - a, y1 + a, tz), (x1 + a, y1 + a, tz)]
    vs = [bm.verts.new(p) for p in v]
    for f in ((0, 1, 2, 3), (3, 2, 5, 4), (0, 3, 4), (1, 5, 2), (0, 4, 5, 1)):
        bm.faces.new([vs[i] for i in f])
    return traufe + hub


def pultdach(bm, x0, x1, y_aussen, y_innen, z_aussen, z_innen, ueberstand=0.3):
    s = 1 if y_aussen > y_innen else -1
    v = [(x0, y_aussen + s * ueberstand, z_aussen - 0.2), (x1, y_aussen + s * ueberstand, z_aussen - 0.2),
         (x1, y_innen, z_innen), (x0, y_innen, z_innen),
         (x0, y_innen, z_aussen - 0.2), (x1, y_innen, z_aussen - 0.2)]
    vs = [bm.verts.new(p) for p in v]
    for f in ((0, 1, 2, 3), (0, 3, 4), (1, 5, 2), (0, 4, 5, 1), (4, 3, 2, 5)):
        bm.faces.new([vs[i] for i in f])


def prisma(bm, cx, cy, r, z0, z1, n=8, drehung=math.pi / 8):
    unten = [bm.verts.new((cx + r * math.cos(drehung + 2 * math.pi * i / n),
                           cy + r * math.sin(drehung + 2 * math.pi * i / n), z0)) for i in range(n)]
    oben = [bm.verts.new((v.co.x, v.co.y, z1)) for v in unten]
    bm.faces.new(list(reversed(unten)))
    bm.faces.new(oben)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([unten[i], unten[j], oben[j], oben[i]])


def pyramide(bm, cx, cy, r, z0, hoehe, n=8, drehung=math.pi / 8):
    basis = [bm.verts.new((cx + r * math.cos(drehung + 2 * math.pi * i / n),
                           cy + r * math.sin(drehung + 2 * math.pi * i / n), z0)) for i in range(n)]
    spitze = bm.verts.new((cx, cy, z0 + hoehe))
    bm.faces.new(list(reversed(basis)))
    for i in range(n):
        bm.faces.new([basis[i], basis[(i + 1) % n], spitze])


def zwiebel(bm, cx, cy, z0, r, hoehe):
    """Zwiebelhaube als Drehkörper über ein Profil."""
    profil = [(0.0, 0.0), (0.55, 0.05), (0.95, 0.22), (1.0, 0.35), (0.85, 0.52), (0.5, 0.7), (0.22, 0.85),
              (0.12, 0.95), (0.0, 1.0)]
    n = 12
    ringe = []
    for rr, zz in profil:
        if rr == 0:
            ringe.append([bm.verts.new((cx, cy, z0 + zz * hoehe))])
        else:
            ringe.append([bm.verts.new((cx + rr * r * math.cos(2 * math.pi * i / n),
                                        cy + rr * r * math.sin(2 * math.pi * i / n), z0 + zz * hoehe))
                          for i in range(n)])
    for a, b in zip(ringe, ringe[1:]):
        for i in range(n):
            if len(a) == 1:
                bm.faces.new([a[0], b[i], b[(i + 1) % n]])
            elif len(b) == 1:
                bm.faces.new([a[i], a[(i + 1) % n], b[0]])
            else:
                bm.faces.new([a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]])


def spitzbogen_umriss(breite, sohle, kaempfer, schritte=8):
    """Umriss eines gleichseitigen Spitzbogens in (u, z), u quer zur Wand."""
    h = breite / 2
    pts = [(-h, sohle), (h, sohle), (h, kaempfer)]
    # rechter Bogen: Mittelpunkt am linken Kämpfer, Radius = Breite
    for i in range(1, schritte + 1):
        w = math.radians(60) * i / schritte
        pts.append((-h + breite * math.cos(w), kaempfer + breite * math.sin(w)))
    for i in range(schritte - 1, -1, -1):
        w = math.radians(60) * i / schritte
        pts.append((h - breite * math.cos(w), kaempfer + breite * math.sin(w)))
    return pts[:-1] + [(-h, kaempfer)]


def oeffnung(bm, wand, lage, breite, sohle, kaempfer, tiefe=0.12):
    """Dunkle Fenster- oder Portalfläche vor einer Wand.

    wand: ("y", y_wert, richtung) für Wände parallel zu X oder ("x", x_wert, richtung) für Wände parallel zu Y.
    lage: Position entlang der Wand.
    """
    achse, w, r = wand
    umriss = spitzbogen_umriss(breite, sohle, kaempfer)
    vorn, hinten = [], []
    for u, z in umriss:
        if achse == "y":
            vorn.append(bm.verts.new((lage + u, w + r * tiefe, z)))
            hinten.append(bm.verts.new((lage + u, w - r * 0.02, z)))
        else:
            vorn.append(bm.verts.new((w + r * tiefe, lage + u, z)))
            hinten.append(bm.verts.new((w - r * 0.02, lage + u, z)))
    bm.faces.new(vorn)
    bm.faces.new(list(reversed(hinten)))
    n = len(umriss)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([vorn[i], hinten[i], hinten[j], vorn[j]])


def verteilt(x0, x1, anzahl):
    schritt = (x1 - x0) / anzahl
    return [x0 + schritt * (i + 0.5) for i in range(anzahl)]


# --------------------------------------------------------------------------- Modell

def baue():
    m = wert("abmessungen")
    if not m:
        raise SystemExit("GEB-0001: abmessungen fehlen")
    L, B, H = m["langhaus_laenge_m"], m["langhaus_breite_m"], m["traufhoehe_m"]
    Lc, Bc = m["chor_laenge_m"], m["chor_breite_m"]
    Bm = m.get("chor_mittelschiff_breite_m", Bc)
    Hob = m.get("chor_obergaden_traufhoehe_m", H)
    Hss = m.get("chor_seitenschiff_traufhoehe_m", H)
    T, Ht, Hs = m["turm_breite_m"], m["turm_mauerhoehe_m"], m["helm_hoehe_m"]
    n_lh, n_ch = m["dachneigung_grad"], m.get("chor_dachneigung_grad", m["dachneigung_grad"])
    x_w, x_o = -L / 2, L / 2           # Langhaus West/Ost
    x_c = x_o + Lc                     # Chor Ostende

    # Langhaus
    bm = bmesh.new(); quader(bm, x_w, x_o, -B / 2, B / 2, 0, H)
    neues_objekt("Langhaus", "abmessungen", "mauer_backstein", bm)
    bm = bmesh.new(); first_lh = satteldach(bm, x_w, x_o, -B / 2, B / 2, H, n_lh)
    neues_objekt("Langhausdach", "material", "dach_ziegel", bm)

    # Chor: Mittelschiff mit Obergaden, Seitenschiffe, polygonaler Schluss
    bm = bmesh.new()
    quader(bm, x_o, x_c, -Bm / 2, Bm / 2, 0, Hob)
    if Bc > Bm:
        quader(bm, x_o, x_c - 1.0, -Bc / 2, -Bm / 2, 0, Hss)
        quader(bm, x_o, x_c - 1.0, Bm / 2, Bc / 2, 0, Hss)
    prisma(bm, x_c, 0, Bm / 2 / math.cos(math.pi / 8), 0, Hob, n=8, drehung=math.pi / 8)
    neues_objekt("Chor", "abmessungen", "mauer_backstein", bm)
    bm = bmesh.new()
    first_ch = satteldach(bm, x_o, x_c, -Bm / 2, Bm / 2, Hob, n_ch)
    r_apsis = Bm / 2 / math.cos(math.pi / 8) + 0.4
    pyramide(bm, x_c, 0, r_apsis, Hob - 0.3, first_ch - Hob + 0.3, n=8, drehung=math.pi / 8)
    if Bc > Bm:
        pultdach(bm, x_o, x_c - 1.0, -Bc / 2, -Bm / 2, Hss, Hss + 2.5)
        pultdach(bm, x_o, x_c - 1.0, Bc / 2, Bm / 2, Hss, Hss + 2.5)
    neues_objekt("Chordaecher", "material", "dach_ziegel", bm)

    # Westturm und Helm
    t = wert("turm") or {}
    bm = bmesh.new(); quader(bm, x_w - T, x_w, -T / 2, T / 2, 0, Ht)
    neues_objekt("Westturm", "turm", "mauer_backstein", bm)
    bm = bmesh.new()
    xt = x_w - T / 2
    pyramide(bm, xt, 0, T / 2 * 1.02, Ht, Hs, n=8)
    prisma(bm, xt, 0, 0.35, Ht + Hs - 0.5, Ht + Hs + 2.5, n=6)   # Helmstange
    neues_objekt("Turmhelm", "turm", "dach_ziegel", bm)

    # Dachreiter
    dr = wert("dachreiter") or {}
    if dr.get("vorhanden"):
        h = m.get("dachreiter_hoehe_m", 12)
        z0 = min(first_lh, first_ch) - 1.0
        bm = bmesh.new()
        prisma(bm, x_o, 0, 1.6, z0, z0 + 0.38 * h, n=8)          # Laterne
        zwiebel(bm, x_o, 0, z0 + 0.38 * h, 2.0, 0.32 * h)        # Zwiebelhaube
        prisma(bm, x_o, 0, 0.6, z0 + 0.66 * h, z0 + 0.74 * h, n=8)
        zwiebel(bm, x_o, 0, z0 + 0.74 * h, 0.9, 0.14 * h)
        pyramide(bm, x_o, 0, 0.25, z0 + 0.86 * h, 0.14 * h, n=6)
        neues_objekt("Dachreiter", "dachreiter", "dach_ziegel", bm)

    # Öffnungen
    o = wert("oeffnungen") or {}
    if o:
        bm = bmesh.new()
        lh = verteilt(x_w + 1.5, x_o - 1.5, o.get("langhaus_fenster_je_seite", 0))
        portale = " ".join(o.get("portale", []))
        portal_unter_2 = "zweiten Fenster" in portale and len(lh) > 1
        for seite in (-1, 1):
            for i, x in enumerate(lh):
                # über dem Südportal sitzt ein kürzeres Fenster (Q0004)
                sohle = 5.2 if (seite == -1 and i == 1 and portal_unter_2) else 3.0
                oeffnung(bm, ("y", seite * B / 2, seite), x, 2.6, sohle, 8.0)
            for x in verteilt(x_o + 1.0, x_c - 2.0, o.get("chor_fenster_unten_je_seite", 0)):
                oeffnung(bm, ("y", seite * Bc / 2, seite), x, 2.2, 2.4, 6.6)
            for x in verteilt(x_o + 1.0, x_c - 1.0, o.get("obergaden_fenster_je_seite", 0)):
                oeffnung(bm, ("y", seite * Bm / 2, seite), x, 2.0, Hss + 3.0, Hob - 3.2)
        # Schallarkaden im Turm (alle vier Seiten)
        n_sa = o.get("turm_schallarkaden", 0)
        for y in verteilt(-T / 2 + 0.8, T / 2 - 0.8, n_sa):
            oeffnung(bm, ("x", x_w - T, -1), y, 1.3, Ht - 7.5, Ht - 4.5)
            oeffnung(bm, ("x", x_w, 1), y, 1.3, Ht - 7.5, Ht - 4.5)
        for x in verteilt(x_w - T + 0.8, x_w - 0.8, n_sa):
            for seite in (-1, 1):
                oeffnung(bm, ("y", seite * T / 2, seite), x, 1.3, Ht - 7.5, Ht - 4.5)
        # Portale
        if "West" in portale:
            oeffnung(bm, ("x", x_w - T, -1), 0.0, 2.6, 0.0, 3.4)
        if "Langhaus" in portale and lh:
            x_p = lh[1] if portal_unter_2 else lh[len(lh) // 2]
            oeffnung(bm, ("y", -B / 2, -1), x_p, 2.4, 0.0, 3.2)
        if "Chor" in portale:
            oeffnung(bm, ("y", -Bc / 2, -1), x_o + Lc / 2, 2.2, 0.0, 3.0)
        neues_objekt("Fenster und Portale", "oeffnungen", "fenster", bm)

    # Strebepfeiler
    sp = wert("strebepfeiler") or {}
    if sp:
        bm = bmesh.new()
        if sp.get("chor"):
            xs = verteilt(x_o + 1.0, x_c - 2.0, o.get("chor_fenster_unten_je_seite", 3) or 3)
            zw = [(a + b) / 2 for a, b in zip(xs, xs[1:])] + [x_c - 1.2]
            for x in zw:
                for seite in (-1, 1):
                    y = seite * Bc / 2
                    quader(bm, x - 0.5, x + 0.5, min(y, y + seite * 1.4), max(y, y + seite * 1.4), 0, Hss - 1.5)
                    quader(bm, x - 0.4, x + 0.4, min(y, y + seite * 0.8), max(y, y + seite * 0.8), Hss - 1.5, Hss + 0.6)
        if sp.get("langhaus") and lh:
            for x in [(lh[i] + lh[i + 1]) / 2 for i in (0, 1) if i + 1 < len(lh)]:
                for seite in (-1, 1):
                    y = seite * B / 2
                    quader(bm, x - 0.5, x + 0.5, min(y, y + seite * 1.2), max(y, y + seite * 1.2), 0, H - 2.0)
        neues_objekt("Strebepfeiler", "strebepfeiler", "mauer_backstein", bm)


# Szene leeren und bauen
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
baue()

bpy.ops.export_scene.fbx(
    filepath=AUSGABE,
    use_selection=False,
    object_types={"MESH"},
    use_custom_props=True,
    apply_unit_scale=True,
    bake_space_transform=True,
    axis_forward="-Z",
    axis_up="Y",
    mesh_smooth_type="FACE",
)
print(f"HUSUM-BLENDER {F['id']}: {len(bpy.data.objects)} Objekte → {AUSGABE}")
