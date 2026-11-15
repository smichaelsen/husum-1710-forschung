#!/usr/bin/env python3
"""Setzt parametrische Häuser entlang der Häuserreihen nach Q0001 (gis/mejer_haeuserreihen.yaml).

- Jede Reihe gehört zu einer modellierten Straße (Seite und Abschnitt). Die Häuser stehen
  mit der Front an der Straßenkante, dicht an dicht mit gelegentlichen Gängen.
- Breite, Tiefe, Geschosse, Höhen und Dach werden per Seed innerhalb der Grenzen aus
  schema/haustypen.yaml gezogen (erfunden). Lage in der Reihe und Straßenseite stützen
  sich auf Q0001 (historisch_erfunden).
- Häuser, die mit der Kirche (mit Kirchhofrand), dem Markt, anderen Straßen oder bereits
  gesetzten Häusern kollidieren, entfallen.
- Bereits angelegte Häuser einer Reihe (erkennbar an `reihe`) werden nicht doppelt angelegt.
- Mit --platzhalter-ersetzen werden die OSM-Platzhalter (GEB-0007 bis GEB-0076) über
  existenz_stichjahr: false ausgeschlossen (Regel 7, E-007).

Aufruf:  uv run tools/haeuser_nach_mejer.py [--trocken] [--platzhalter-ersetzen]
"""

from __future__ import annotations

import argparse
import hashlib
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
import geo  # noqa: E402
from common import ROOT  # noqa: E402
from feature_io import attr, q, r1, schreibe, setze  # noqa: E402

REIHEN = ROOT / "gis" / "mejer_haeuserreihen.yaml"
KIRCHHOF_RAND_M = 6.0
ABSTAND_STRASSE_M = 0.3          # Hausfront hinter der Straßenkante
R9 = "Q0001 zeigt den Zustand 1651; Kontinuität bis zum Stichjahr ist nicht belegt (Regel 9)."

# Darstellungsgrenzen je Haustyp für die Grundfläche (erfunden, wie haustypen.yaml)
GRUNDFLAECHE = {
    "buergerhaus_giebel": {"breite": (6.5, 10.0), "tiefe": (12.0, 16.0)},
    "kleinhaus_trauf": {"breite": (8.0, 12.5), "tiefe": (7.5, 9.5)},
}
GANG = {"wahrscheinlichkeit": 0.18, "breite": (1.2, 2.4)}


# --------------------------------------------------------------------------- Geometrie

def lokal_linie(linien):
    """Verbindet mehrere Linienzüge zu einem (Endpunkte innerhalb von 2 m)."""
    rest = [list(map(tuple, l)) for l in linien if len(l) > 1]
    rest.sort(key=lambda l: -sum(math.dist(a, b) for a, b in zip(l, l[1:])))
    kette = rest.pop(0)
    geaendert = True
    while geaendert and rest:
        geaendert = False
        for l in list(rest):
            for a, b in ((l, kette), (l[::-1], kette)):
                if math.dist(a[-1], b[0]) < 2:
                    kette = a[:-1] + b; rest.remove(l); geaendert = True; break
                if math.dist(b[-1], a[0]) < 2:
                    kette = b + a[1:]; rest.remove(l); geaendert = True; break
            if geaendert:
                break
    return kette


class Polylinie:
    def __init__(self, pts):
        self.p = pts
        self.s = [0.0]
        for a, b in zip(pts, pts[1:]):
            self.s.append(self.s[-1] + math.dist(a, b))
        self.laenge = self.s[-1]

    def punkt(self, s):
        s = max(0.0, min(self.laenge, s))
        for i in range(len(self.p) - 1):
            if s <= self.s[i + 1] or i == len(self.p) - 2:
                seg = self.s[i + 1] - self.s[i] or 1e-9
                t = (s - self.s[i]) / seg
                a, b = self.p[i], self.p[i + 1]
                tang = ((b[0] - a[0]) / seg, (b[1] - a[1]) / seg)
                return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), tang

    def bereich(self, achse, von, bis):
        k = 0 if achse == "E" else 1
        drin = [s * 0.5 for s in range(int(self.laenge * 2) + 1)
                if von <= self.punkt(s * 0.5)[0][k] <= bis]
        return (min(drin), max(drin)) if drin else None


def normale_zur_seite(tang, seite):
    n1 = (-tang[1], tang[0])
    n2 = (tang[1], -tang[0])
    ziel = {"nord": (0, 1), "sued": (0, -1), "ost": (1, 0), "west": (-1, 0)}[seite]
    return n1 if n1[0] * ziel[0] + n1[1] * ziel[1] >= 0 else n2


def azimut(v):
    return math.degrees(math.atan2(v[0], v[1])) % 360


def rechteck(front_mitte, tang, n, breite, tiefe):
    h = breite / 2
    a = (front_mitte[0] - tang[0] * h, front_mitte[1] - tang[1] * h)
    b = (front_mitte[0] + tang[0] * h, front_mitte[1] + tang[1] * h)
    return [a, b, (b[0] + n[0] * tiefe, b[1] + n[1] * tiefe), (a[0] + n[0] * tiefe, a[1] + n[1] * tiefe)]


def ueberschneiden(p1, p2):
    if any(geo.punkt_in_polygon(x, p2) for x in p1) or any(geo.punkt_in_polygon(x, p1) for x in p2):
        return True
    for a1, b1 in zip(p1, p1[1:] + p1[:1]):
        for a2, b2 in zip(p2, p2[1:] + p2[:1]):
            d = (b1[0] - a1[0]) * (b2[1] - a2[1]) - (b1[1] - a1[1]) * (b2[0] - a2[0])
            if abs(d) < 1e-12:
                continue
            t = ((a2[0] - a1[0]) * (b2[1] - a2[1]) - (a2[1] - a1[1]) * (b2[0] - a2[0])) / d
            u = ((a2[0] - a1[0]) * (b1[1] - a1[1]) - (a2[1] - a1[1]) * (b1[0] - a1[0])) / d
            if 0 < t < 1 and 0 < u < 1:
                return True
    return False


def schrumpfen(poly, um=0.15):
    c = geo.schwerpunkt(poly)
    return [(c[0] + (x - c[0]) * (1 - um / 10), c[1] + (y - c[1]) * (1 - um / 10)) for x, y in poly]


# --------------------------------------------------------------------------- Hauptteil

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--trocken", action="store_true")
    ap.add_argument("--platzhalter-ersetzen", action="store_true")
    args = ap.parse_args()

    reihen = common.lade_yaml(REIHEN)
    haustypen = {h["id"]: h for h in common.lade_yaml(ROOT / "schema/haustypen.yaml")["haustypen"]}
    dateien = common.lade_entitaeten()
    features = {d.id: (d, d.objekt) for d in dateien if d.art == "feature" and d.id}

    # Hindernisse: Kirche mit Kirchhofrand, Markt, Straßenbänder, vorhandene Mejer-Häuser
    g1 = features["GEB-0001"][1]["attribute"]
    m, ref = g1["abmessungen"]["wert"], g1["lage"]["wert"]["referenzpunkt"]
    a = math.radians(m["achse_grad"]); u = (math.sin(a), math.cos(a)); v = (u[1], -u[0])
    def rect_k(s0, s1, t):
        return [(ref[0] + s * u[0] + tt * v[0], ref[1] + s * u[1] + tt * v[1]) for s, tt in ((s0, -t), (s1, -t), (s1, t), (s0, t))]
    L, B, T = m["langhaus_laenge_m"], m["langhaus_breite_m"], m["turm_breite_m"]
    Lc, Bc = m["chor_laenge_m"], m["chor_breite_m"]
    R = KIRCHHOF_RAND_M
    hindernisse = [rect_k(-L / 2 - T - R, -L / 2 + R, T / 2 + R), rect_k(-L / 2 - R, L / 2 + R, B / 2 + R),
                   rect_k(L / 2 - R, L / 2 + Lc + R, Bc / 2 + R)]
    markt = (features["PLA-0001"][1]["attribute"]["lage"]["wert"] or {}).get("flaeche")
    if markt:
        hindernisse.append([tuple(p) for p in geo.ohne_doppelte([tuple(p) for p in markt])])

    strassen = {}
    for fid, (d, f) in features.items():
        if fid.startswith("STR-"):
            w = (f["attribute"].get("verlauf") or {}).get("wert") or {}
            br = (f["attribute"].get("breite") or {}).get("wert")
            if w.get("linien") and br:
                strassen[fid] = (w["linien"], br)

    belegt = []
    vorhandene_reihen = set()
    hoechste = 0
    for fid, (d, f) in features.items():
        if fid.startswith("GEB-"):
            hoechste = max(hoechste, int(fid[4:]))
            r = (f["attribute"].get("front") or {}).get("wert") or {}
            if r.get("reihe"):
                vorhandene_reihen.add(r["reihe"])
                if (f["attribute"].get("existenz_stichjahr") or {}).get("wert"):
                    belegt.append([tuple(p) for p in f["attribute"]["grundriss"]["wert"]["polygon"]])

    def strassen_konflikt(poly, eigene):
        for sid, (linien, br) in strassen.items():
            if sid == eigene:
                continue
            for l in linien:
                for p1, p2 in zip(l, l[1:]):
                    for x in poly + [geo.schwerpunkt(poly)]:
                        if geo.abstand_punkt_strecke(x, tuple(p1), tuple(p2)) < br / 2 + 0.3:
                            return True
        return False

    neu, nr = [], hoechste
    statistik = {}
    for reihe in reihen["reihen"]:
        if reihe["id"] in vorhandene_reihen:
            continue
        sid = reihe["strasse"]
        linien, breite_str = strassen[sid]
        pl = Polylinie(lokal_linie(linien))
        ab = reihe["abschnitt"]
        bereich = pl.bereich(ab["achse"], ab["von"], ab["bis"])
        if not bereich:
            print("Reihe ohne Bereich:", reihe["id"]); continue
        rng = random.Random(int(hashlib.sha1(reihe["id"].encode()).hexdigest()[:8], 16))
        s, ende = bereich
        gesetzt = verworfen = 0
        while s < ende - 4:
            if reihe["art"] == "hauptstrasse":
                typ = "buergerhaus_giebel"
            else:
                typ = rng.choice(["buergerhaus_giebel", "kleinhaus_trauf", "kleinhaus_trauf"])
            gf = GRUNDFLAECHE[typ]
            breite = round(rng.uniform(*gf["breite"]), 1)
            tiefe = round(rng.uniform(*gf["tiefe"]), 1)
            if s + breite > ende:
                breite = round(ende - s, 1)
                if breite < 5.5:
                    break
            mitte, tang = pl.punkt(s + breite / 2)
            n = normale_zur_seite(tang, reihe["seite"])
            front = (mitte[0] + n[0] * (breite_str / 2 + ABSTAND_STRASSE_M),
                     mitte[1] + n[1] * (breite_str / 2 + ABSTAND_STRASSE_M))
            poly = rechteck(front, tang, n, breite, tiefe)
            pruef = schrumpfen(poly)
            if (any(ueberschneiden(pruef, h) for h in hindernisse) or any(ueberschneiden(pruef, h) for h in belegt)
                    or strassen_konflikt(pruef, sid)):
                verworfen += 1
                s += 2.0
                continue
            belegt.append(poly)
            nr += 1
            seed = int(hashlib.sha1(f"{reihe['id']}-{gesetzt}".encode()).hexdigest()[:8], 16)
            neu.append(haus(nr, reihe, typ, poly, tang, n, seed, haustypen[typ], features[sid][1]["name"]))
            gesetzt += 1
            s += breite
            if rng.random() < GANG["wahrscheinlichkeit"]:
                s += rng.uniform(*GANG["breite"])
        statistik[reihe["id"]] = (gesetzt, verworfen)

    for rid, (g, vw) in statistik.items():
        print(f"  {rid}: {g} Häuser, {vw} Positionen verworfen")
    print(f"{len(neu)} Häuser neu (GEB-{hoechste + 1:04d} bis GEB-{nr:04d})")

    if args.trocken:
        return 0
    for pfad, daten in neu:
        schreibe(pfad, daten)

    if args.platzhalter_ersetzen:
        n_aus = 0
        for fid, (d, f) in features.items():
            if not fid.startswith("GEB-") or f.get("modell") != "parametrisch":
                continue
            if (f["attribute"].get("front") or {}).get("wert"):
                continue  # Mejer-Haus
            if not (f["attribute"].get("existenz_stichjahr") or {}).get("wert"):
                continue
            daten = common.lade_yaml(ROOT / d.relpfad)
            setze(daten["feature"], "existenz_stichjahr", attr(
                False, "Platzhalter entfällt: ersetzt durch Häuser entlang der Häuserreihen nach Q0001.", "erfunden",
                "Die OSM-Platzhalter (heutige Grundrisse) werden durch Häuser nach Mejers Häuserreihen ersetzt (E-026)."),
                "Ersetzt durch Häuser nach Q0001 (E-026)")
            schreibe(ROOT / d.relpfad, daten)
            n_aus += 1
        print(f"{n_aus} OSM-Platzhalter ausgeschlossen")
    return 0


def haus(nr, reihe, typ, poly, tang, n, seed, ht, strassenname):
    rng = random.Random(seed)
    fid = f"GEB-{nr:04d}"
    dl = ht["darstellung_lowfi"]
    haupt = reihe["art"] == "hauptstrasse"
    stellung = "giebel" if typ == "buergerhaus_giebel" else "trauf"
    g_min, g_max = dl["geschosse"]
    geschosse = rng.choice([g_min, g_max]) if g_min != g_max else g_min
    gh = round(rng.uniform(*dl["geschosshoehe_m"]), 1)
    traufhoehe = round(math.ceil(geschosse) * gh if geschosse % 1 == 0 else math.floor(geschosse) * gh + 1.0, 1)
    neigung = round(rng.uniform(*dl["dachneigung_grad"]))
    first = azimut(n) % 180 if stellung == "giebel" else azimut(tang) % 180
    qr = q("Q0001", reihe["fundstelle"], reihe["aussage"])
    polygon = [[r1(x), r1(y)] for x, y in poly]
    seite = {"nord": "Nordseite", "sued": "Südseite", "ost": "Ostseite", "west": "Westseite"}[reihe["seite"]]
    kurz = strassenname.split(" (")[0]
    attrs = {
        "existenz_stichjahr": attr(True, f"Haus in der Häuserreihe an der {seite} ({kurz}).", "historisch_erfunden",
                                   f"Q0001 zeigt an dieser Straßenseite eine Häuserreihe (Reihe {reihe['id']} in "
                                   f"gis/mejer_haeuserreihen.yaml). Das einzelne Haus ist innerhalb der Reihe erfunden. {R9}",
                                   [qr]),
        "front": attr({"strasse": reihe["strasse"], "reihe": reihe["id"], "azimut_grad": round(azimut((-n[0], -n[1])), 1)},
                      f"Front zur Straße ({seite}).", "historisch_erfunden",
                      f"Straßenseite und Reihe nach Q0001. {R9}", [qr]),
        "grundriss": attr({"polygon": polygon}, f"Rechteckiger Grundriss, Front an der Straßenkante.", "erfunden",
                          "Breite und Tiefe per Seed innerhalb der Haustyp-Grenzen gezogen; Lage in der Reihe nach Q0001.",
                          [qr], "Lage entlang der Reihe ±10 m; Breite und Tiefe erfunden"),
        "haustyp": attr(typ, f"Haustyp {ht['bezeichnung']}.",
                        "historisch_erfunden" if haupt else "erfunden",
                        ("An Hauptstraßen und Markt standen in norddeutschen Kleinstädten typischerweise giebelständige "
                         "Bürgerhäuser; für Husum unbelegt." if haupt else "An Nebenstraßen per Seed gemischt; unbelegt.")),
        "stellung": attr(stellung, "Giebelständig." if stellung == "giebel" else "Traufständig.",
                         "historisch_erfunden" if haupt else "erfunden",
                         ("Q0001 zeichnet die Häuserreihen der Hauptstraßen als Folge von Giebeln; ob das eine Zeichen"
                          "konvention ist, bleibt offen." if haupt else "Folgt aus dem zugewiesenen Haustyp."),
                         [qr] if haupt else None),
        "geschosse": attr(geschosse, f"{geschosse:g} Geschosse.", "erfunden",
                          "Per Seed innerhalb der Haustyp-Grenzen gezogen.", unsicherheit="±1 Geschoss"),
        "traufhoehe_m": attr(traufhoehe, f"Traufhöhe etwa {traufhoehe:g} m.", "erfunden",
                             "Aus Geschosszahl und per Seed gezogener Geschosshöhe.", unsicherheit="±2 m"),
        "dach": attr({"form": "satteldach", "neigung_grad": neigung, "firstrichtung_grad": round(first, 1),
                      "deckung": dl["dach"]}, f"Satteldach, {neigung}° Neigung, {dl['dach']}.", "erfunden",
                     "Neigung per Seed; Firstrichtung aus der Stellung zur Straße.", unsicherheit="Neigung ±10°"),
        "material": attr({"mauer": dl["mauer"]}, f"Mauerwerk: {dl['mauer']}.", "erfunden",
                         "Aus der Darstellungsvorgabe des Haustyps."),
    }
    daten = {"feature": {
        "id": fid, "typ": "wohnhaus",
        "name": f"Haus an der {seite} ({kurz}, Reihe {reihe['id']})",
        "modell": "parametrisch", "schema_version": 0.1, "seed": seed,
        "beschreibung": f"Parametrisches Haus in der Häuserreihe {reihe['id']} nach Q0001; Maße und Details erfunden.",
        "attribute": attrs}}
    slug = reihe["id"].lower()
    return ROOT / f"features/gebaeude/{fid}_haus_{slug}.yaml", daten


if __name__ == "__main__":
    sys.exit(main())
