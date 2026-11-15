"""Fassadenbausteine: Wände mit echten Öffnungen, Fenster, Türen, Luken, Sockel, Gesimse.

Alle Formen sind Darstellungsregeln (erfunden, E-029). Maße stehen gesammelt in REGELN
und werden aus schema/haustypen.yaml (darstellung_regeln) gespiegelt.

Konvention: Eine Wand liegt in einer Ebene x = w oder y = w des lokalen Hauskoordinatensystems.
Wandkoordinaten (u, z, d): u entlang der Wand (= lokales y bei x-Wänden, x bei y-Wänden),
z Höhe, d Abstand nach außen (d < 0 liegt in der Wand bzw. dahinter).
Flächen werden mit fester Außenrichtung angelegt; die Meshes sind offen und dürfen nicht
mit recalc_face_normals nachbehandelt werden.
"""

from mathutils import Vector
from mathutils.geometry import tessellate_polygon

REGELN = {
    "fenster_breite": 1.0,       # Kreuzstockfenster, Außenmaß der Öffnung
    "fenster_hoehe": 1.6,
    "bruestung": 0.85,
    "fenster_abstand_oben": 0.55, # Mindestabstand Fensteroberkante – nächste Geschossebene
    "laibung_fenster": 0.18,     # Tiefe der Laibung bis zur Glasebene
    "rahmen": 0.07,              # Breite der Rahmenhölzer
    "rahmen_tiefe": 0.06,
    "pfosten": 0.08,             # Pfosten und Kämpfer des Kreuzstocks
    "kaempfer_anteil": 0.62,     # Lage des Kämpfers (Anteil der Fensterhöhe von unten)
    "kreuzstock_ab": 1.2,        # darunter nur Mittelpfosten
    "sohlbank": (0.06, 0.07, 0.05),  # Überstand seitlich, Höhe, Überstand vor der Wand
    "tuer_breite": 1.15,
    "tuer_hoehe": 2.1,
    "laibung_tuer": 0.24,
    "oberlicht": 0.4,            # Höhe des Oberlichts über dem Kämpferholz (0.08)
    "stufe": (0.15, 0.18, 0.45), # seitlicher Überstand, Höhe, Tiefe vor der Wand
    "luke": (0.7, 0.9),          # Breite, Höhe
    "laibung_luke": 0.12,
    "sockel": (0.55, 0.05),      # Höhe, Überstand
    "traufgesims": (0.34, 0.50, 0.14),   # umlaufend unter der Traufe: Abstand Ober-/Unterkante zur Traufe, Überstand
}


class Wand:
    def __init__(self, achse, w, r):
        self.achse, self.w, self.r = achse, w, r
        self.n = Vector((r, 0, 0)) if achse == "x" else Vector((0, r, 0))

    def p(self, u, z, d=0.0):
        if self.achse == "x":
            return Vector((self.w + self.r * d, u, z))
        return Vector((u, self.w + self.r * d, z))

    def richtung(self, du, dz, dd):
        """Richtungsvektor aus Wandkoordinaten."""
        return self.p(du, dz, dd) - self.p(0, 0, 0)


def flaeche(bm, punkte, soll):
    """Fläche aus 3D-Punkten, deren Normale in Richtung soll zeigt."""
    vs = [bm.verts.new(p) for p in punkte]
    f = bm.faces.new(vs)
    f.normal_update()
    if f.normal.dot(soll) < 0:
        f.normal_flip()
    return f


def kasten(bm, wand, u0, u1, z0, z1, d0, d1, ohne=()):
    """Quader in Wandkoordinaten; ohne: Seiten, die entfallen ('unten', 'oben', 'hinten', ...)."""
    p = wand.p
    seiten = {
        "vorn":   ([p(u0, z0, d1), p(u1, z0, d1), p(u1, z1, d1), p(u0, z1, d1)], wand.richtung(0, 0, 1)),
        "hinten": ([p(u0, z0, d0), p(u1, z0, d0), p(u1, z1, d0), p(u0, z1, d0)], wand.richtung(0, 0, -1)),
        "unten":  ([p(u0, z0, d0), p(u1, z0, d0), p(u1, z0, d1), p(u0, z0, d1)], wand.richtung(0, -1, 0)),
        "oben":   ([p(u0, z1, d0), p(u1, z1, d0), p(u1, z1, d1), p(u0, z1, d1)], wand.richtung(0, 1, 0)),
        "links":  ([p(u0, z0, d0), p(u0, z1, d0), p(u0, z1, d1), p(u0, z0, d1)], wand.richtung(-1, 0, 0)),
        "rechts": ([p(u1, z0, d0), p(u1, z1, d0), p(u1, z1, d1), p(u1, z0, d1)], wand.richtung(1, 0, 0)),
    }
    for name, (pts, soll) in seiten.items():
        if name not in ohne:
            flaeche(bm, pts, soll)


def wandflaeche(bm, wand, umriss, loecher):
    """Ebene Wand mit rechteckigen Löchern (u0, u1, z0, z1), trianguliert."""
    aussen = [Vector((u, z, 0)) for u, z in umriss]
    innen = [[Vector((u0, z0, 0)), Vector((u1, z0, 0)), Vector((u1, z1, 0)), Vector((u0, z1, 0))]
             for u0, u1, z0, z1 in loecher]
    alle = aussen + [v for l in innen for v in l]
    for tri in tessellate_polygon([aussen] + innen):
        flaeche(bm, [wand.p(alle[i].x, alle[i].y) for i in tri], wand.n)


def laibung(bm, wand, rect, tiefe, ohne_unten=False):
    """Innenseiten einer Öffnung von der Wandebene bis zur Tiefe; Normalen zeigen in die Öffnung."""
    u0, u1, z0, z1 = rect
    p = wand.p
    if not ohne_unten:
        flaeche(bm, [p(u0, z0, 0), p(u1, z0, 0), p(u1, z0, -tiefe), p(u0, z0, -tiefe)], wand.richtung(0, 1, 0))
    flaeche(bm, [p(u0, z1, 0), p(u1, z1, 0), p(u1, z1, -tiefe), p(u0, z1, -tiefe)], wand.richtung(0, -1, 0))
    flaeche(bm, [p(u0, z0, 0), p(u0, z1, 0), p(u0, z1, -tiefe), p(u0, z0, -tiefe)], wand.richtung(1, 0, 0))
    flaeche(bm, [p(u1, z0, 0), p(u1, z1, 0), p(u1, z1, -tiefe), p(u1, z0, -tiefe)], wand.richtung(-1, 0, 0))


def scheibe(bm, wand, u0, u1, z0, z1, d):
    p = wand.p
    flaeche(bm, [p(u0, z0, d), p(u1, z0, d), p(u1, z1, d), p(u0, z1, d)], wand.n)


def fenster(bms, wand, uc, sohle, oben, breite=None):
    """Kreuzstockfenster (bei kleiner Höhe nur Mittelpfosten) mit Laibung und Sohlbank.

    bms: dict mit bmesh je Material: 'mauer', 'rahmen', 'glas'. Rückgabe: Rechteck des Lochs.
    """
    R = REGELN
    b = breite or R["fenster_breite"]
    u0, u1 = uc - b / 2, uc + b / 2
    rect = (u0, u1, sohle, oben)
    t, rb, rt, pf = R["laibung_fenster"], R["rahmen"], R["rahmen_tiefe"], R["pfosten"]
    laibung(bms["mauer"], wand, rect, t, ohne_unten=True)
    su, sh, sd = R["sohlbank"]
    kasten(bms["mauer"], wand, u0 - su, u1 + su, sohle - sh, sohle, -t, sd, ohne=("hinten",))
    d0, d1 = -t, -t + rt
    m = bms["rahmen"]
    kasten(m, wand, u0, u0 + rb, sohle, oben, d0, d1, ohne=("hinten",))
    kasten(m, wand, u1 - rb, u1, sohle, oben, d0, d1, ohne=("hinten",))
    kasten(m, wand, u0 + rb, u1 - rb, sohle, sohle + rb, d0, d1, ohne=("hinten",))
    kasten(m, wand, u0 + rb, u1 - rb, oben - rb, oben, d0, d1, ohne=("hinten",))
    kasten(m, wand, uc - pf / 2, uc + pf / 2, sohle + rb, oben - rb, d0, d1, ohne=("hinten",))
    if oben - sohle >= R["kreuzstock_ab"]:
        zk = sohle + (oben - sohle) * R["kaempfer_anteil"]
        kasten(m, wand, u0 + rb, u1 - rb, zk - pf / 2, zk + pf / 2, d0, d1, ohne=("hinten",))
    scheibe(bms["glas"], wand, u0, u1, sohle, oben, d0 + 0.015)
    return rect


def tuer(bms, wand, uc, raum_oben):
    """Haustür mit Laibung, Blatt (zweigeteilt), Stufe und, wenn Platz ist, Oberlicht.

    raum_oben: höchste zulässige Oberkante der Öffnung. Rückgabe: Rechteck des Lochs.
    """
    R = REGELN
    b, h, t = R["tuer_breite"], R["tuer_hoehe"], R["laibung_tuer"]
    kaempfer, ol = 0.08, R["oberlicht"]
    mit_ol = h + kaempfer + ol <= raum_oben
    oben = h + kaempfer + ol if mit_ol else min(h, raum_oben)
    u0, u1 = uc - b / 2, uc + b / 2
    rect = (u0, u1, 0.0, oben)
    laibung(bms["mauer"], wand, rect, t, ohne_unten=True)
    su, sh, sd = R["stufe"]
    kasten(bms["stufe"], wand, u0 - su, u1 + su, -0.1, sh, -t, sd, ohne=("hinten", "unten"))
    d0 = -t
    blatt_oben = h if mit_ol else oben
    kasten(bms["tuer"], wand, u0, u1, sh, blatt_oben, d0, d0 + 0.06, ohne=("hinten",))
    # Teilung des Blatts (oben und unten getrennt zu öffnen) und Zarge
    rb = R["rahmen"]
    m = bms["rahmen"]
    zt = sh + (blatt_oben - sh) * 0.5
    kasten(m, wand, u0, u1, zt - 0.03, zt + 0.03, d0, d0 + 0.08, ohne=("hinten",))
    kasten(m, wand, u0, u0 + rb, sh, oben, d0, d0 + 0.09, ohne=("hinten",))
    kasten(m, wand, u1 - rb, u1, sh, oben, d0, d0 + 0.09, ohne=("hinten",))
    if mit_ol:
        kasten(m, wand, u0 + rb, u1 - rb, h, h + kaempfer, d0, d0 + 0.09, ohne=("hinten",))
        kasten(m, wand, u0 + rb, u1 - rb, oben - rb, oben, d0, d0 + 0.07, ohne=("hinten",))
        for f in (1 / 3, 2 / 3):
            uu = u0 + (u1 - u0) * f
            kasten(m, wand, uu - 0.025, uu + 0.025, h + kaempfer, oben - rb, d0, d0 + 0.06, ohne=("hinten",))
        scheibe(bms["glas"], wand, u0, u1, h + kaempfer, oben, d0 + 0.015)
    return rect


def luke(bms, wand, uc, z0, breite=None, hoehe=None):
    """Bretterluke im Giebel. Rückgabe: Rechteck des Lochs."""
    R = REGELN
    b, h = breite or R["luke"][0], hoehe or R["luke"][1]
    rect = (uc - b / 2, uc + b / 2, z0, z0 + h)
    t = R["laibung_luke"]
    laibung(bms["mauer"], wand, rect, t, ohne_unten=True)
    su, sh, sd = R["sohlbank"]
    kasten(bms["mauer"], wand, rect[0] - su, rect[1] + su, z0 - sh, z0, -t, sd, ohne=("hinten",))
    kasten(bms["tuer"], wand, rect[0], rect[1], z0, z0 + h, -t, -t + 0.04, ohne=("hinten",))
    return rect


def band(bm, wand, u0, u1, z0, z1, ueberstand, aussparungen=()):
    """Waagerechtes Band (Sockel, Gesims) vor der Wand, an Öffnungen (u0, u1) unterbrochen."""
    stuecke, start = [], u0
    for a0, a1 in sorted(aussparungen):
        if a0 > start:
            stuecke.append((start, a0))
        start = max(start, a1)
    if start < u1:
        stuecke.append((start, u1))
    for s0, s1 in stuecke:
        kasten(bm, wand, s0, s1, z0, z1, -0.02, ueberstand, ohne=("hinten",))
