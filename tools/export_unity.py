#!/usr/bin/env python3
"""Erzeugt die Unity-Importdaten (Low-Fi) aus /features.

Ausgabe ist eine JSON-Datei mit fertigen Dreiecksnetzen. Jedes Teil trägt
Feature-ID, das zugehörige Attribut und dessen Belegstufe, damit Unity den
Belegstufen-Modus und die Info-Anzeige ohne weitere Logik umsetzen kann.

Low-Fi-Regeln (siehe docs/entscheidungen.md, E-014 bis E-016):
- Häuser: umschließendes Rechteck entlang der Firstrichtung, Satteldach.
- Kirche: Langhaus, Chor, Westturm und achtseitiger Helm aus GEB-0001 abmessungen.
- Straßen: Bänder entlang der Achsen; Markt: triangulierte Fläche.
Es wird nichts hinzugefügt, was nicht in den Feature-Dateien steht. Fehlen
Geometriewerte, wird das Feature übersprungen und gemeldet.

Aufruf:  uv run tools/export_unity.py
"""

from __future__ import annotations

import json
import math
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
import geo  # noqa: E402
from common import ROOT  # noqa: E402

MAX_DACHHOEHE_M = 14.0
DACHUEBERSTAND_M = 0.3
BODEN_HALB_M = 2400.0   # Boden bis zum Horizont (im Nebel), E-030

MAUER_MATERIAL = {
    "backstein": "mauer_backstein",
    "backstein_hell": "mauer_backstein_hell",
    "fachwerk": "mauer_fachwerk",
    "holz": "mauer_holz",
}
DACH_MATERIAL = {"ziegel": "dach_ziegel", "reet": "dach_reet"}
# Belag → Material und Höhe über dem Boden (gegen Z-Fighting an Einmündungen)
BELAG_MATERIAL = {"feldsteinpflaster": ("belag_feldstein", 0.04), "unbefestigt": ("belag_erde", 0.03)}
BELAG_STANDARD = ("pflaster", 0.035)
TEXTUR_HERKUNFT = ROOT / "unity/Assets/Husum/Texturen/herkunft.yaml"
LANDMARKEN_FBX = "Assets/Husum/Generiert/Landmarken"   # von blender/build.py erzeugt
HAEUSER_FBX = "Assets/Husum/Generiert/Haeuser/Haeuser.fbx"


# Darstellungsregeln für Straßen (E-030, erfunden, schema/haustypen.yaml → darstellung_boden)
BODEN_REGELN = {
    "schritt_m": 1.0,              # Abtastung der Straßenachse
    "rand_rauschen_m": 0.25,       # Unregelmäßigkeit der Pflasterkante
    "rand_rauschen_weg_m": 0.45,   # Unregelmäßigkeit unbefestigter Wege
    "randstreifen_m": (0.3, 1.1),  # Erdstreifen am Pflaster: unter das Pflaster / darüber hinaus
    "randstreifen_rauschen_m": 0.5,
    "randstreifen_hoehe": 0.02,
    "rinnstein": "beidseitig",     # beidseitig | mittig | keine
    "rinnstein_m": (0.25, 0.55),   # Abstand der Innen-/Außenkante zur Pflasterkante (beidseitig)
    "rinnstein_mittig_breite_m": 0.6,
    "rinnstein_hoehe": 0.043,
}
REGEL = "darstellungsregel"


def belag_material(attribute):
    wert = str((attribute.get("belag") or {}).get("wert") or "").lower()
    return BELAG_MATERIAL.get(wert, BELAG_STANDARD)


# --------------------------------------------------------------------------- Netz


def kreuz(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def minus(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def punkt(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


class Netz:
    """Dreiecksnetz mit flacher Schattierung (eigene Eckpunkte je Fläche).

    Unity zeigt die Vorderseite, wenn Vector3.Cross(b - a, c - a) zum Betrachter zeigt.
    """

    def __init__(self):
        self.v: list[float] = []
        self.t: list[int] = []

    def dreieck(self, a, b, c, aussen):
        if punkt(kreuz(minus(b, a), minus(c, a)), aussen) < 0:
            b, c = c, b
        i = len(self.v) // 3
        for p in (a, b, c):
            self.v.extend(round(x, 3) for x in p)
        self.t.extend((i, i + 1, i + 2))

    def flaeche(self, punkte, aussen):
        """Konvexes Polygon als Fächer."""
        for i in range(1, len(punkte) - 1):
            self.dreieck(punkte[0], punkte[i], punkte[i + 1], aussen)

    def leer(self):
        return not self.t


# --------------------------------------------------------------------------- Körper


def achsen(az_grad):
    r = math.radians(az_grad)
    u = (math.sin(r), math.cos(r))   # entlang (Ost, Nord)
    v = (u[1], -u[0])                # quer
    return u, v


def p3(mitte, u, v, s, t, h):
    return (mitte[0] + s * u[0] + t * v[0], h, mitte[1] + s * u[1] + t * v[1])


def quader(mauern: Netz, mitte, az, laenge, breite, h0, h1):
    u, v = achsen(az)
    s, t = laenge / 2, breite / 2
    ecken = [(-s, -t), (s, -t), (s, t), (-s, t)]
    for (s1, t1), (s2, t2) in zip(ecken, ecken[1:] + ecken[:1]):
        a, b = p3(mitte, u, v, s1, t1, h0), p3(mitte, u, v, s2, t2, h0)
        c, d = p3(mitte, u, v, s2, t2, h1), p3(mitte, u, v, s1, t1, h1)
        m = ((s1 + s2) / 2, (t1 + t2) / 2)
        aussen = (m[0] * u[0] + m[1] * v[0], 0, m[0] * u[1] + m[1] * v[1])
        mauern.flaeche([a, b, c, d], aussen)


def satteldach(mauern: Netz, dach: Netz, mitte, az, laenge, breite, traufe, neigung):
    """First entlang az. Giebeldreiecke gehören zu den Mauern."""
    u, v = achsen(az)
    s, t = laenge / 2, breite / 2
    hub = min(t * math.tan(math.radians(neigung)), MAX_DACHHOEHE_M)
    first = traufe + hub
    for vz in (-1, 1):  # Giebel an beiden Enden
        a = p3(mitte, u, v, vz * s, -t, traufe)
        b = p3(mitte, u, v, vz * s, t, traufe)
        c = p3(mitte, u, v, vz * s, 0, first)
        mauern.dreieck(a, b, c, (vz * u[0], 0, vz * u[1]))
    ue = DACHUEBERSTAND_M
    abfall = ue * hub / t if t > 0 else 0
    for vz in (-1, 1):  # Dachflächen
        a = p3(mitte, u, v, -s - ue, vz * (t + ue), traufe - abfall)
        b = p3(mitte, u, v, s + ue, vz * (t + ue), traufe - abfall)
        c = p3(mitte, u, v, s + ue, 0, first)
        d = p3(mitte, u, v, -s - ue, 0, first)
        n_quer = math.sin(math.radians(neigung))
        aussen = (vz * v[0] * n_quer, math.cos(math.radians(neigung)), vz * v[1] * n_quer)
        dach.flaeche([a, b, c, d], aussen)


def helm(netz: Netz, mitte, radius, h0, hoehe, seiten=8):
    spitze = (mitte[0], h0 + hoehe, mitte[1])
    pts = []
    for i in range(seiten):
        w = 2 * math.pi * (i + 0.5) / seiten
        pts.append((mitte[0] + radius * math.cos(w), h0, mitte[1] + radius * math.sin(w)))
    for a, b in zip(pts, pts[1:] + pts[:1]):
        m = ((a[0] + b[0]) / 2 - mitte[0], 0.3, (a[2] + b[2]) / 2 - mitte[1])
        netz.dreieck(a, b, spitze, m)


def band(netz: Netz, linie, breite, hoehe):
    for a, b in zip(linie, linie[1:]):
        dx, dz = b[0] - a[0], b[1] - a[1]
        laenge = math.hypot(dx, dz)
        if laenge < 0.01:
            continue
        ux, uz = dx / laenge, dz / laenge
        vx, vz = uz, -ux
        h = breite / 2
        a2 = (a[0] - ux * h, a[1] - uz * h)
        b2 = (b[0] + ux * h, b[1] + uz * h)
        ecken = [(a2[0] + vx * h, hoehe, a2[1] + vz * h), (b2[0] + vx * h, hoehe, b2[1] + vz * h),
                 (b2[0] - vx * h, hoehe, b2[1] - vz * h), (a2[0] - vx * h, hoehe, a2[1] - vz * h)]
        netz.flaeche(ecken, (0, 1, 0))


def rauschen(seed: str, kanal: int):
    """Glatte, reproduzierbare 1D-Funktion im Bereich etwa −1…1 (Summe zweier Sinus)."""
    h = sum(ord(c) * (i + 1) for i, c in enumerate(f"{seed}/{kanal}"))
    p1, p2 = (h % 628) / 100.0, (h * 7 % 628) / 100.0
    l1, l2 = 2.5 + (h % 17) / 10.0, 0.9 + (h % 11) / 20.0
    return lambda s: 0.65 * math.sin(s / l1 + p1) + 0.35 * math.sin(s / l2 + p2)


def abtasten(linie, schritt, verlaengern):
    """Linienzug gleichmäßig abtasten; Enden um `verlaengern` verlängern.

    Rückgabe: Liste (Punkt, Normale links, Bogenlänge). Normalen an Knicken gemittelt.
    """
    pts = list(linie)
    if len(pts) < 2:
        return []
    for i0, i1 in ((0, 1), (-1, -2)):
        dx, dz = pts[i0][0] - pts[i1][0], pts[i0][1] - pts[i1][1]
        l = math.hypot(dx, dz)
        if l > 0:
            pts[i0] = (pts[i0][0] + dx / l * verlaengern, pts[i0][1] + dz / l * verlaengern)
    proben, s = [], 0.0
    for a, b in zip(pts, pts[1:]):
        dx, dz = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dz)
        if l < 0.01:
            continue
        n = max(1, round(l / schritt))
        for i in range(n):
            t = i / n
            proben.append([(a[0] + dx * t, a[1] + dz * t), (dx / l, dz / l), s + l * t])
        s += l
    if not proben:
        return []
    letzte = proben[-1]
    proben.append([pts[-1], letzte[1], s])
    # Richtung an jedem Punkt: Mittel der angrenzenden Segmente
    richtungen = [pr[1] for pr in proben]
    for i, pr in enumerate(proben):
        r0 = richtungen[i - 1] if i > 0 else richtungen[i]
        r1 = richtungen[i]
        rx, rz = r0[0] + r1[0], r0[1] + r1[1]
        l = math.hypot(rx, rz) or 1.0
        rx, rz = rx / l, rz / l
        # Gehrung: Versatz so strecken, dass die Breite am Knick erhalten bleibt (begrenzt)
        cos_halb = max(0.5, rx * r1[0] + rz * r1[1])
        pr[1] = (-rz / cos_halb, rx / cos_halb)
    return proben


def streifen(netz: Netz, proben, links, rechts, hoehe):
    """Streifen zwischen zwei Abständen von der Achse; links/rechts: Funktionen der Bogenlänge.

    Positiver Abstand liegt links der Laufrichtung.
    """
    for p, q in zip(proben, proben[1:]):
        ecken = []
        for (pt, nrm, s) in (p, q):
            ecken.append(((pt[0] + nrm[0] * links(s), hoehe, pt[1] + nrm[1] * links(s)),
                          (pt[0] + nrm[0] * rechts(s), hoehe, pt[1] + nrm[1] * rechts(s))))
        (a_l, a_r), (b_l, b_r) = ecken
        netz.flaeche([a_l, b_l, b_r, a_r], (0, 1, 0))


def flaeche_eben(netz: Netz, poly, hoehe):
    poly = geo.ohne_doppelte(poly)
    for i, j, k in geo.ohrenschneiden(poly):
        netz.dreieck(*((poly[x][0], hoehe, poly[x][1]) for x in (i, j, k)), (0, 1, 0))


# --------------------------------------------------------------------------- Export


class Export:
    def __init__(self, ursprung):
        self.e0, self.n0 = ursprung
        self.teile: list[dict] = []
        self.features: list[dict] = []
        self.hindernisse: list[tuple] = []   # (mitte, az, laenge, breite) für die Startplatzsuche
        self.landmarken: list[dict] = []     # Einzelmodelle aus Blender
        self.haus_index: set[int] = set()    # Indizes der Häuser in self.hindernisse
        self.strassen_segmente: list[tuple] = []
        self.meldungen: list[str] = []

    def lokal(self, pt):
        return (pt[0] - self.e0, pt[1] - self.n0)

    def teil(self, feature, teil, attribut, material, netz: Netz, kollider=True):
        if netz.leer():
            return
        a = feature["attribute"].get(attribut, {})
        self.teile.append({
            "feature_id": feature["id"],
            "teil": teil,
            "attribut": attribut,
            "belegstufe": "erfunden" if attribut == REGEL else a.get("belegstufe", "unbekannt"),
            "material": material,
            "kollider": kollider,
            "vertices": netz.v,
            "triangles": netz.t,
        })

    def feature_info(self, feature):
        zeilen = []
        for name, a in feature["attribute"].items():
            q = ", ".join(r["id"] for r in a.get("quellen") or []) or "keine Quelle"
            zeilen.append({
                "name": name,
                "belegstufe": a.get("belegstufe"),
                "pruefstatus": a.get("pruefstatus"),
                "autor": (a.get("autor") or {}).get("name", "?"),
                "quellen": q,
                "text": (a.get("text") or "").strip(),
            })
        self.features.append({
            "id": feature["id"], "name": feature["name"], "typ": feature["typ"], "attribute": zeilen,
        })

    # ------------------------------------------------------------------ Typen

    def kirche(self, f):
        a = f["attribute"]
        ref = (a.get("lage", {}).get("wert") or {}).get("referenzpunkt")
        m = (a.get("abmessungen") or {}).get("wert")
        if not ref or not m:
            self.meldungen.append(f"{f['id']}: Referenzpunkt oder Abmessungen fehlen, übersprungen")
            return
        az = m["achse_grad"]
        u, v = achsen(az)
        c = self.lokal(ref)
        L, B, H = m["langhaus_laenge_m"], m["langhaus_breite_m"], m["traufhoehe_m"]
        Lc, Bc = m["chor_laenge_m"], m["chor_breite_m"]
        T, Ht, Hs = m["turm_breite_m"], m["turm_mauerhoehe_m"], m["helm_hoehe_m"]
        chor = (c[0] + (L / 2 + Lc / 2) * u[0], c[1] + (L / 2 + Lc / 2) * u[1])
        turm = (c[0] - (L / 2 + T / 2) * u[0], c[1] - (L / 2 + T / 2) * u[1])
        fbx = ROOT / "unity" / LANDMARKEN_FBX / f"{f['id']}.fbx"
        if fbx.exists():
            # Einzelmodell aus Blender: Unity setzt es an den Referenzpunkt (Mitte des Langhauses)
            self.landmarken.append({"feature_id": f["id"], "fbx": f"{LANDMARKEN_FBX}/{f['id']}.fbx",
                                    "x": round(c[0], 3), "z": round(c[1], 3), "achse_grad": az})
            for zentrum, laenge, breite in ((c, L, B), (chor, Lc, Bc), (turm, T, T)):
                self.hindernisse.append((zentrum, az, laenge, breite))
            self.kirche_lokal = c
            self.feature_info(f)
            return
        neigung = m["dachneigung_grad"]
        mauer = MAUER_MATERIAL["backstein"] if "Backstein" in str(a.get("material", {}).get("wert")) else "mauer_backstein"

        mauern, dach = Netz(), Netz()
        quader(mauern, c, az, L, B, 0, H)
        satteldach(mauern, dach, c, az, L, B, H, neigung)
        chor = (c[0] + (L / 2 + Lc / 2) * u[0], c[1] + (L / 2 + Lc / 2) * u[1])
        quader(mauern, chor, az, Lc, Bc, 0, H * 0.9)
        satteldach(mauern, dach, chor, az, Lc, Bc, H * 0.9, neigung)
        self.teil(f, "Langhaus und Chor", "abmessungen", mauer, mauern)
        self.teil(f, "Dächer", "material", "dach_ziegel", dach)

        turm = (c[0] - (L / 2 + T / 2) * u[0], c[1] - (L / 2 + T / 2) * u[1])
        tn, hn = Netz(), Netz()
        quader(tn, turm, az, T, T, 0, Ht)
        dachdeckel = [p3(turm, u, v, s, t, Ht) for s, t in ((-T / 2, -T / 2), (T / 2, -T / 2), (T / 2, T / 2), (-T / 2, T / 2))]
        tn.flaeche(dachdeckel, (0, 1, 0))
        helm(hn, turm, T / 2 * 0.95, Ht, Hs)
        self.teil(f, "Westturm", "turm", mauer, tn)
        self.teil(f, "Turmhelm", "turm", "dach_ziegel", hn)

        for zentrum, laenge, breite in ((c, L, B), (chor, Lc, Bc), (turm, T, T)):
            self.hindernisse.append((zentrum, az, laenge, breite))
        self.kirche_lokal = c
        self.feature_info(f)

    def haus(self, f):
        a = f["attribute"]
        poly = (a.get("grundriss", {}).get("wert") or {}).get("polygon")
        dach = (a.get("dach") or {}).get("wert") or {}
        traufe = (a.get("traufhoehe_m") or {}).get("wert")
        if not poly or traufe is None or "firstrichtung_grad" not in dach:
            self.meldungen.append(f"{f['id']}: Grundriss, Traufhöhe oder Firstrichtung fehlt, übersprungen")
            return
        lokal = [self.lokal(p) for p in poly]
        az = dach["firstrichtung_grad"]
        mitte, laenge, breite = geo.ausgerichtetes_rechteck(lokal, az)
        if (ROOT / "unity" / HAEUSER_FBX).exists():
            # Geometrie kommt aus Blender (blender/haustypen/haeuser.py)
            self.haus_index.add(len(self.hindernisse))
            self.hindernisse.append((mitte, az, laenge, breite))
            self.feature_info(f)
            return
        mauern, dn = Netz(), Netz()
        quader(mauern, mitte, az, laenge, breite, 0, traufe)
        satteldach(mauern, dn, mitte, az, laenge, breite, traufe, dach.get("neigung_grad", 50))
        mauer = MAUER_MATERIAL.get((a.get("material", {}).get("wert") or {}).get("mauer"), "mauer_backstein")
        self.teil(f, "Mauern", "grundriss", mauer, mauern)
        self.teil(f, "Dach", "dach", DACH_MATERIAL.get((a.get("dachdeckung") or {}).get("wert") or dach.get("deckung"), "dach_ziegel"), dn)
        self.haus_index.add(len(self.hindernisse))
        self.hindernisse.append((mitte, az, laenge, breite))
        self.feature_info(f)

    def strasse(self, f):
        a = f["attribute"]
        linien = (a.get("verlauf", {}).get("wert") or {}).get("linien")
        breite = (a.get("breite") or {}).get("wert")
        if not linien or breite is None:
            return  # Straße ohne Geometrie: im Low-Fi-Ausschnitt nicht enthalten
        material, hoehe = belag_material(a)
        R = BODEN_REGELN
        gepflastert = material == "belag_feldstein"
        n, rand, rinne = Netz(), Netz(), Netz()
        h = breite / 2
        for k, linie in enumerate(linien):
            lok = [self.lokal(p) for p in linie]
            self.strassen_segmente += list(zip(lok, lok[1:]))
            proben = abtasten(lok, R["schritt_m"], h)
            if not proben:
                continue
            r = R["rand_rauschen_m"] if gepflastert else R["rand_rauschen_weg_m"]
            nl, nr = rauschen(f["id"], 4 * k), rauschen(f["id"], 4 * k + 1)
            streifen(n, proben, lambda s: h + r * nl(s), lambda s: -h - r * nr(s), hoehe)
            if gepflastert:
                # Erdstreifen als Übergang zwischen Pflaster und Gras
                ri, ra = R["randstreifen_m"]
                rr = R["randstreifen_rauschen_m"]
                ml, mr = rauschen(f["id"], 4 * k + 2), rauschen(f["id"], 4 * k + 3)
                hr = R["randstreifen_hoehe"]
                streifen(rand, proben, lambda s: h + ra + rr * ml(s), lambda s: h - ri, hr)
                streifen(rand, proben, lambda s: -h + ri, lambda s: -h - ra - rr * mr(s), hr)
                # Rinnsteine
                hz = R["rinnstein_hoehe"]
                if R["rinnstein"] == "beidseitig" and breite >= 5:
                    i_, a_ = R["rinnstein_m"]
                    streifen(rinne, proben, lambda s: h - i_, lambda s: h - a_, hz)
                    streifen(rinne, proben, lambda s: -h + a_, lambda s: -h + i_, hz)
                elif R["rinnstein"] == "mittig":
                    b2 = R["rinnstein_mittig_breite_m"] / 2
                    streifen(rinne, proben, lambda s: b2, lambda s: -b2, hz)
        self.teil(f, "Straße", "verlauf", material, n, kollider=False)
        self.teil(f, "Straßenrand", REGEL, "belag_erde", rand, kollider=False)
        self.teil(f, "Rinnstein", REGEL, "rinnstein", rinne, kollider=False)
        self.feature_info(f)

    def platz(self, f):
        lage = (f["attribute"].get("lage", {}).get("wert") or {})
        if not lage.get("flaeche"):
            return
        material, hoehe = belag_material(f["attribute"])
        n = Netz()
        flaeche_eben(n, [self.lokal(p) for p in lage["flaeche"]], hoehe - 0.005)
        for linie in lage.get("linien") or []:
            band(n, [self.lokal(p) for p in linie], lage.get("linien_breite_m", 8.0), hoehe)
        self.teil(f, "Platz", "lage", material, n, kollider=False)
        self.feature_info(f)
        self.markt_lokal = geo.schwerpunkt([self.lokal(p) for p in geo.ohne_doppelte(lage["flaeche"])])

    # ------------------------------------------------------------------ Start

    def frei(self, p, abstand=1.5, nur=None):
        for i, (mitte, az, laenge, breite) in enumerate(self.hindernisse):
            if nur is not None and i not in nur:
                continue
            u, v = achsen(az)
            d = (p[0] - mitte[0], p[1] - mitte[1])
            if abs(d[0] * u[0] + d[1] * u[1]) < laenge / 2 + abstand and abs(d[0] * v[0] + d[1] * v[1]) < breite / 2 + abstand:
                return False
        return True

    def startpunkt(self):
        """Startpunkt auf einer Straße, 50–90 m von der Kirche, mit freier Sicht auf sie."""
        ziel = getattr(self, "kirche_lokal", (0.0, 0.0))
        def sicht(p):
            for i in range(1, 20):
                q = (p[0] + (ziel[0] - p[0]) * i / 20, p[1] + (ziel[1] - p[1]) * i / 20)
                if not self.frei(q, abstand=0.0, nur=self.haus_index):
                    return False
            return True
        kandidaten = []
        for a, b in self.strassen_segmente:
            for i in range(11):
                p = (a[0] + (b[0] - a[0]) * i / 10, a[1] + (b[1] - a[1]) * i / 10)
                d = math.dist(p, ziel)
                if 50 <= d <= 90 and self.frei(p, abstand=3.0) and sicht(p):
                    kandidaten.append((abs(d - 70), p))
        if not kandidaten:
            return {"x": 0.0, "z": 0.0, "blick_grad": 0.0}
        p = min(kandidaten)[1]
        blick = math.degrees(math.atan2(ziel[0] - p[0], ziel[1] - p[1]))
        return {"x": round(p[0], 2), "z": round(p[1], 2), "blick_grad": round(blick, 1)}


def main() -> int:
    projekt = common.lade_projekt()
    stufen = common.lade_belegstufen()
    ursprung = projekt["unity"]["ursprung_epsg25832"]
    ziel = ROOT / projekt["unity"]["ausgabe"]
    ex = Export(ursprung)

    # Boden
    boden = Netz()
    h = BODEN_HALB_M
    boden.flaeche([(-h, 0, -h), (h, 0, -h), (h, 0, h), (-h, 0, h)], (0, 1, 0))
    ex.teile.append({"feature_id": "", "teil": "Boden (ohne Daten)", "attribut": "", "belegstufe": "keine",
                     "material": "boden", "kollider": True, "vertices": boden.v, "triangles": boden.t})

    for d in common.lade_entitaeten():
        if d.art != "feature" or d.fehler:
            continue
        f = d.objekt
        if (f["attribute"].get("existenz_stichjahr") or {}).get("wert") is False:
            continue
        praefix = f["id"][:3]
        if f["id"] == "GEB-0001":
            ex.kirche(f)
        elif praefix == "GEB" and f.get("modell") == "parametrisch":
            ex.haus(f)
        elif praefix == "STR":
            ex.strasse(f)
        elif praefix == "PLA":
            ex.platz(f)

    daten = {
        "meta": {
            "titel": "Husum – Low-Fi-Build",
            "stichjahr": common.stichjahr(),
            "stichjahr_status": projekt.get("stichjahr_status"),
            "erzeugt_am": date.today().isoformat(),
            "commit": common.git("rev-parse", "--short", "HEAD").stdout.strip(),
            "ursprung_epsg25832": ursprung,
            "hinweis": "Low-Fi-Platzhalter: fast alle Werte sind erfunden.",
            "namensnennung": "Kartengrundlage Platzhalter: © OpenStreetMap-Mitwirkende (ODbL), Q0002. "
                             "Q0001: Mejer, Grundriss Husum 1651 (gemeinfrei).",
            "start": ex.startpunkt(),
        },
        "belegstufen": [{"id": s["id"], "bezeichnung": s["bezeichnung"], "farbe": s["farbe"]}
                        for s in sorted(stufen.stufen, key=lambda s: s["rang"])],
        "texturen": [{"material": verwendung, "id": t["id"], "kachel_m": t["kachel_m"],
                      "kachel_y_m": t.get("kachel_y_m", t["kachel_m"]), "toenung": toenung}
                     for t in common.lade_yaml(TEXTUR_HERKUNFT)["texturen"]
                     for verwendung, toenung in [(t["verwendung"], t.get("toenung", "#ffffff"))]
                     + list((t.get("weitere_verwendung") or {}).items())],
        "features": ex.features,
        "landmarken": ex.landmarken,
        "gruppen": [{"fbx": HAEUSER_FBX}] if (ROOT / "unity" / HAEUSER_FBX).exists() else [],
        "teile": ex.teile,
    }
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(json.dumps(daten, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    n_dreiecke = sum(len(t["triangles"]) // 3 for t in ex.teile)
    print(f"{len(ex.features)} Features, {len(ex.teile)} Teile, {n_dreiecke} Dreiecke → {ziel.relative_to(ROOT)}"
          f" ({ziel.stat().st_size // 1024} KB)")
    print(f"Start: {daten['meta']['start']}")
    for m in ex.meldungen:
        print("Hinweis:", m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
