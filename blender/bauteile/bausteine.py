"""Gemeinsamer Teilebaukasten für Landmarken und Haustypen (Blender, bmesh).

Alle Maße in Metern. Koordinaten: +Z nach oben. UVs werden per Box-Projektion in Metern
erzeugt; die Kachelgröße setzt Unity über die Texturskalierung des Materials.
"""

import math

import bmesh
import bpy

def box_uv(bm, massstab=1.0, tauschen=False):
    """UVs in Metern per Box-Projektion: Projektion auf die Ebene der dominanten Normalenachse.

    tauschen: U und V vertauschen (z. B. senkrechte statt waagerechte Bretter).
    """
    uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        n = f.normal
        ax, ay, az = abs(n.x), abs(n.y), abs(n.z)
        for loop in f.loops:
            c = loop.vert.co
            if az >= ax and az >= ay:
                w = (c.x * massstab, c.y * massstab)
            elif ax >= ay:
                w = (c.y * massstab, c.z * massstab)
            else:
                w = (c.x * massstab, c.z * massstab)
            loop[uv].uv = (w[1], w[0]) if tauschen else w


def objekt(name, bm, eigenschaften, normalen=True, uv=True):
    """Erzeugt ein Mesh-Objekt mit Normalen, Box-UVs und Custom Properties.

    normalen=False: Flächen sind bereits richtig orientiert (offene Meshes, siehe fassade.py).
    uv=False: UVs wurden schon gesetzt (z. B. im lokalen Hauskoordinatensystem).
    """
    if normalen:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.normal_update()
    if uv:
        box_uv(bm)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    for k, v in eigenschaften.items():
        ob[k] = v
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




def rechteck_oeffnung(bm, wand, lage, breite, sohle, oben, tiefe=0.10):
    """Rechteckige Fenster- oder Türfläche vor einer Wand (wie oeffnung, aber ohne Bogen)."""
    achse, w, r = wand
    h = breite / 2
    umriss = [(-h, sohle), (h, sohle), (h, oben), (-h, oben)]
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
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new([vorn[i], hinten[i], hinten[j], vorn[j]])


def kalibrierung():
    """Zwei kleine Marker bei (+100, 0, 0) und (0, +100, 0) zur Achsenbestimmung in Unity."""
    for name, (x, y) in (("Kalibrierung_X", (100.0, 0.0)), ("Kalibrierung_Y", (0.0, 100.0))):
        bm = bmesh.new()
        quader(bm, x - 0.05, x + 0.05, y - 0.05, y + 0.05, -0.2, -0.1)
        objekt(name, bm, {"kalibrierung": True})
