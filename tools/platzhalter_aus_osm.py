#!/usr/bin/env python3
"""Erzeugt aus dem OSM-Auszug Q0002 die Low-Fi-Geometrie um Markt und Marienkirche.

- Straßenverläufe und Breiten für vorhandene Straßen-Features
- Fläche des Markts (PLA-0001)
- Platzhalterhäuser (neue GEB-Features) aus heutigen Gebäudegrundrissen

Alles ist erfunden bzw. historisch_erfunden. Q0002 zeigt den heutigen Zustand.
Werte, die per Zufall innerhalb der Haustyp-Grenzen gestreut werden, sind mit dem
Seed (= OSM-Weg-ID) reproduzierbar. Vorhandene Werte werden nach Regel 7 in die
Historie verschoben. Bereits angelegte Platzhalter (erkennbar an der Fundstelle in
Q0002) werden nicht noch einmal angelegt.

Aufruf:  uv run tools/platzhalter_aus_osm.py [--radius 130] [--trocken]
"""

from __future__ import annotations

import argparse
import math
import random
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
import geo  # noqa: E402
from common import ROOT  # noqa: E402

QUELLE = "Q0002"
OSM_DATEI = ROOT / "quellen/dateien/Q0002_osm_husum_markt_2026-11-15.osm"
HEUTE = "2026-11-15"
KI = {"typ": "ki", "name": "claude-opus-5-5"}

KIRCHE_WAY = 26216987
MARKTPLATZ_WAY = 115728817
MARKT_WAYS = (111794088, 111794090)

# Ausschlusszone um die alte Kirche: Kirchenkörper (aus GEB-0001 abmessungen)
# plus Kirchhof-Rand. Häuser, die hineinragen, werden nicht angelegt.
KIRCHHOF_RAND_M = 8.0

STRASSEN = {
    # Feature-ID: (OSM-Name, Darstellungsbreite m, Unsicherheit m)
    "STR-0001": ("Großstraße", 16.0, 5.0),
    "STR-0002": ("Krämerstraße", 6.0, 2.0),
    "STR-0003": ("Norderstraße", 9.0, 3.0),
    "STR-0004": ("Süderstraße", 9.0, 3.0),
    "STR-0007": ("Schiffbrücke", 10.0, 4.0),
    "STR-0010": ("Zingel", 7.0, 3.0),
}
HAUPTSTRASSEN = {"Großstraße", "Markt", "Marktplatz", "Krämerstraße"}

GEBAEUDE_AUSSCHLUSS = {
    "garage", "garages", "carport", "roof", "shed", "hut", "kiosk", "construction",
    "ruins", "transformer_tower", "service", "bunker", "container", "toilets", "church",
}
FLAECHE_MIN, FLAECHE_MAX = 25.0, 350.0


# --------------------------------------------------------------------------- YAML


class Dumper(yaml.SafeDumper):
    pass


def _dict(dumper, data):
    flow = set(data.keys()) == {"typ", "name"}
    return dumper.represent_mapping("tag:yaml.org,2002:map", data, flow_style=flow)


def _list(dumper, data):
    flow = len(data) <= 3 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in data)
    return dumper.represent_sequence("tag:yaml.org,2002:seq", data, flow_style=flow)


Dumper.add_representer(dict, _dict)
Dumper.add_representer(list, _list)


def schreibe(pfad: Path, daten: dict) -> None:
    text = yaml.dump(daten, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=100)
    text = re.sub(r"(erfasst_am|ersetzt_am|geprueft_am): '(\d{4}-\d{2}-\d{2})'", r"\1: \2", text)
    pfad.write_text(text, encoding="utf-8")


# --------------------------------------------------------------------------- Attribute


def attr(wert, text, stufe, begruendung, quellen=None, unsicherheit=None):
    a = {
        "wert": wert,
        "text": text,
        "belegstufe": stufe,
        "begruendung": begruendung,
        "quellen": quellen or [],
        "autor": dict(KI),
        "pruefstatus": "ungeprueft",
        "erfasst_am": HEUTE,
        "widersprueche": [],
        "historie": [],
    }
    if unsicherheit is not None:
        a["unsicherheit"] = unsicherheit
    return a


def setze(feature: dict, name: str, neu: dict, grund: str) -> None:
    """Setzt ein Attribut; ein abweichender alter Wert wandert in die Historie (Regel 7)."""
    attrs = feature.setdefault("attribute", {})
    alt = attrs.get(name)
    if alt is not None:
        if alt.get("wert") == neu["wert"] and alt.get("belegstufe") == neu["belegstufe"]:
            return
        eintrag = {
            "wert": alt.get("wert"),
            "text": alt.get("text"),
            "belegstufe": alt.get("belegstufe"),
            "begruendung": alt.get("begruendung"),
            "quellen": alt.get("quellen", []),
            "autor": alt.get("autor"),
            "erfasst_am": alt.get("erfasst_am"),
            "ersetzt_am": HEUTE,
            "ersetzt_von": dict(KI),
            "grund": grund,
        }
        neu["historie"] = list(alt.get("historie") or []) + [eintrag]
    attrs[name] = neu


def q(fundstelle: str, aussage: str) -> list[dict]:
    return [{"id": QUELLE, "fundstelle": fundstelle, "aussage": aussage}]


def r1(x: float) -> float:
    return round(x, 1)


# --------------------------------------------------------------------------- OSM


def lade_osm():
    wurzel = ET.parse(OSM_DATEI).getroot()
    knoten = {}
    for n in wurzel.iter("node"):
        e, nn = geo.wgs84_zu_utm32(float(n.get("lat")), float(n.get("lon")))
        knoten[n.get("id")] = (e, nn)
    wege = {}
    for w in wurzel.iter("way"):
        tags = {t.get("k"): t.get("v") for t in w.iter("tag")}
        refs = [nd.get("ref") for nd in w.iter("nd")]
        if all(r in knoten for r in refs):
            wege[int(w.get("id"))] = {"tags": tags, "punkte": [knoten[r] for r in refs]}
    return wege


def ring(punkte):
    return geo.ohne_doppelte(list(punkte))


# --------------------------------------------------------------------------- Hauptteil


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--radius", type=float, default=130.0, help="Umkreis um die Kirche in m")
    ap.add_argument("--trocken", action="store_true", help="nichts schreiben, nur berichten")
    args = ap.parse_args()

    wege = lade_osm()
    kirche = ring(wege[KIRCHE_WAY]["punkte"])
    zentrum = geo.schwerpunkt(kirche)

    # Ausschlusszone aus den Darstellungsmaßen der alten Kirche (GEB-0001)
    geb1 = common.lade_yaml(ROOT / "features/gebaeude/GEB-0001_marienkirche.yaml")["feature"]
    m = geb1["attribute"]["abmessungen"]["wert"]
    ref = geb1["attribute"]["lage"]["wert"]["referenzpunkt"]
    achse = math.radians(m["achse_grad"])
    u = (math.sin(achse), math.cos(achse))   # Längsachse (Ost, Nord), Richtung Chor
    v = (u[1], -u[0])                        # quer dazu
    s0 = -m["langhaus_laenge_m"] / 2 - m["turm_breite_m"] - KIRCHHOF_RAND_M
    s1 = m["langhaus_laenge_m"] / 2 + m["chor_laenge_m"] + KIRCHHOF_RAND_M
    t1 = m["langhaus_breite_m"] / 2 + KIRCHHOF_RAND_M
    zone = [(ref[0] + s * u[0] + t * v[0], ref[1] + s * u[1] + t * v[1])
            for s, t in ((s0, -t1), (s1, -t1), (s1, t1), (s0, t1))]

    # Benannte Straßen für Nachbarschaft und Firstrichtung
    strassensegmente = []
    for wid, w in wege.items():
        t = w["tags"]
        if "highway" in t and t.get("name") and t.get("area") != "yes":
            for a, b in zip(w["punkte"], w["punkte"][1:]):
                strassensegmente.append((t["name"], a, b))

    def naechste_strasse(p):
        return min(strassensegmente, key=lambda s: geo.abstand_punkt_strecke(p, s[1], s[2]))

    # ---------------------------------------------------------------- Straßen
    geaendert = []
    for fid, (osm_name, breite, unsich) in STRASSEN.items():
        pfad = next((ROOT / "features/strassen").glob(f"{fid}_*.yaml"))
        daten = common.lade_yaml(pfad)
        f = daten["feature"]
        ids = sorted(wid for wid, w in wege.items()
                     if w["tags"].get("name") == osm_name and "highway" in w["tags"] and w["tags"].get("area") != "yes")
        if not ids:
            continue
        linien = [[[r1(e), r1(n)] for e, n in wege[wid]["punkte"]] for wid in ids]
        alt_beschr = (f["attribute"].get("verlauf", {}).get("wert") or {}).get("beschreibung")
        setze(f, "verlauf", attr(
            {"linien": linien, "beschreibung": alt_beschr},
            f"Heutige Straßenachse „{osm_name}“ als Platzhalter für den Verlauf im Stichjahr.",
            "historisch_erfunden",
            "Heutiger Verlauf aus Q0002 übernommen. Die Altstadtstraßen haben ihre Lage seit der "
            "frühen Neuzeit vermutlich wenig verändert; das ist hier nicht belegt (Regel 9). "
            "Q0001 ist noch nicht eingearbeitet.",
            q(", ".join(f"way {i}" for i in ids), f"heutige Achse „{osm_name}“"),
            "Lage ±10 m; Verlauf im Stichjahr unbekannt",
        ), "Platzhalter-Verlauf aus Q0002 für den Low-Fi-Build")
        setze(f, "breite", attr(
            breite, f"Darstellungsbreite {breite:g} m.", "erfunden",
            "Lückenfüller für die Darstellung, keine Quelle.", unsicherheit=f"±{unsich:g} m",
        ), "Darstellungsbreite für den Low-Fi-Build")
        geaendert.append((pfad, daten))

    # ---------------------------------------------------------------- Markt
    pfad = ROOT / "features/plaetze/PLA-0001_markt.yaml"
    daten = common.lade_yaml(pfad)
    f = daten["feature"]
    flaeche = [[r1(e), r1(n)] for e, n in ring(wege[MARKTPLATZ_WAY]["punkte"])]
    linien = [[[r1(e), r1(n)] for e, n in wege[w]["punkte"]] for w in MARKT_WAYS if w in wege]
    setze(f, "lage", attr(
        {"flaeche": flaeche, "linien": linien, "linien_breite_m": 8.0,
         "beschreibung": "im Zentrum der Altstadt, im Bereich des heutigen Marktplatzes"},
        "Heutiger Marktplatz und die Straße „Markt“ als Platzhalter für den Markt im Stichjahr.",
        "erfunden",
        "Heutige Platzfläche aus Q0002. Ob der Markt im Stichjahr diese Form hatte, ist offen; "
        "nach dem Abbruch der alten Kirche (laut KI-Weltwissen 1807) dürfte sich der Platz verändert haben.",
        q(f"way {MARKTPLATZ_WAY}, " + ", ".join(f"way {w}" for w in MARKT_WAYS),
          "heutiger Marktplatz (Fußgängerfläche) und Straße „Markt“"),
        "Lage ±15 m; Form im Stichjahr unbekannt; Linienbreite 8 m ±3 m erfunden",
    ), "Platzhalter-Fläche aus Q0002 für den Low-Fi-Build")
    geaendert.append((pfad, daten))

    # ---------------------------------------------------------------- Häuser
    vorhanden_ways = set()
    hoechste_geb = 0
    for d in common.lade_entitaeten():
        if d.id and d.id.startswith("GEB-"):
            hoechste_geb = max(hoechste_geb, int(d.id[4:]))
        for a in common.attribute(d):
            for ref_q in a.attr.get("quellen") or []:
                if ref_q.get("id") == QUELLE and a.name == "grundriss":
                    vorhanden_ways.update(int(x) for x in re.findall(r"way (\d+)", ref_q["fundstelle"]))

    haustypen = {h["id"]: h for h in common.lade_yaml(ROOT / "schema/haustypen.yaml")["haustypen"]}
    kandidaten = []
    for wid, w in wege.items():
        t = w["tags"]
        if "building" not in t or t["building"] in GEBAEUDE_AUSSCHLUSS or wid == KIRCHE_WAY:
            continue
        if t.get("layer", "0").startswith("-") or "building:part" in t or wid in vorhanden_ways:
            continue
        poly = ring(w["punkte"])
        if len(poly) < 3:
            continue
        a = geo.flaeche(poly)
        c = geo.schwerpunkt(poly)
        if not (FLAECHE_MIN <= a <= FLAECHE_MAX) or math.dist(c, zentrum) > args.radius:
            continue
        if any(geo.punkt_in_polygon(p, zone) for p in poly) or geo.punkt_in_polygon(c, zone):
            continue
        kandidaten.append((math.dist(c, zentrum), wid, poly, a, c))
    kandidaten.sort()

    neu = []
    for nr, (_, wid, poly, a, c) in enumerate(kandidaten, start=hoechste_geb + 1):
        fid = f"GEB-{nr:04d}"
        rng = random.Random(wid)
        strasse, sa, sb = naechste_strasse(c)
        strassen_az = geo.azimut(sa, sb)

        if a < 45:
            typ = "bude"
        elif strasse in HAUPTSTRASSEN:
            typ = "buergerhaus_giebel"
        else:
            typ = rng.choice(["buergerhaus_giebel", "kleinhaus_trauf"])
        ht = haustypen[typ]
        dl = ht["darstellung_lowfi"]
        stellung = "giebel" if typ == "buergerhaus_giebel" else "trauf"

        g_min, g_max = dl["geschosse"]
        geschosse = rng.choice([g_min, g_max]) if g_min != g_max else g_min
        gh = round(rng.uniform(*dl["geschosshoehe_m"]), 1)
        traufhoehe = round(math.ceil(geschosse) * gh if geschosse % 1 == 0 else math.floor(geschosse) * gh + 1.0, 1)
        neigung = round(rng.uniform(*dl["dachneigung_grad"]))
        # Giebelständig: First quer zur Straße; traufständig: First parallel zur Straße
        first = (strassen_az + (90 if stellung == "giebel" else 0)) % 180
        hauptachse = geo.hauptachse_grad(poly)
        if typ == "bude":
            first = hauptachse

        polygon = [[r1(e), r1(n)] for e, n in poly]
        wer = f"heutiger Grundriss (OSM way {wid})"
        attrs = {
            "existenz_stichjahr": attr(
                True, "Platzhalter: An dieser Stelle steht im Stichjahr ein Haus.", "erfunden",
                "Lückenfüller für den Low-Fi-Build. Die heutige Bebauung (Q0002) dient nur als Anhalt "
                "für eine dichte Altstadtbebauung.",
            ),
            "grundriss": attr(
                {"polygon": polygon},
                f"Grundriss des heutigen Gebäudes (nächste Straße: {strasse}) als Platzhalter.",
                "erfunden",
                "Heutiger Grundriss aus Q0002. Parzellen- und Baukontinuität seit dem Stichjahr sind nicht belegt.",
                q(f"way {wid}", wer),
                "Lage ±3 m; Form im Stichjahr unbekannt",
            ),
            "haustyp": attr(
                typ, f"Haustyp {ht['bezeichnung']}.", "erfunden",
                "Zugewiesen nach Grundfläche und Straße (Hauptstraße → Bürgerhaus), sonst per Seed.",
            ),
            "stellung": attr(stellung, "Giebelständig." if stellung == "giebel" else "Traufständig.",
                             "erfunden", "Folgt aus dem zugewiesenen Haustyp."),
            "geschosse": attr(geschosse, f"{geschosse:g} Geschosse.", "erfunden",
                              "Per Seed innerhalb der Haustyp-Grenzen gezogen.", unsicherheit="±1 Geschoss"),
            "traufhoehe_m": attr(traufhoehe, f"Traufhöhe etwa {traufhoehe:g} m.", "erfunden",
                                 "Aus Geschosszahl und per Seed gezogener Geschosshöhe.", unsicherheit="±2 m"),
            "dach": attr(
                {"form": "satteldach", "neigung_grad": neigung, "firstrichtung_grad": round(first, 1),
                 "deckung": dl["dach"]},
                f"Satteldach, {neigung}° Neigung, {dl['dach']}.", "erfunden",
                "Neigung per Seed; Firstrichtung aus Stellung und Richtung der nächsten heutigen Straße (Q0002).",
                q(f"way {wid}; Straßenachse {strasse}", "Richtung der nächstgelegenen heutigen Straße"),
                "Neigung ±10°; Firstrichtung ±20°",
            ),
            "material": attr({"mauer": dl["mauer"]}, f"Mauerwerk: {dl['mauer']}.", "erfunden",
                             "Aus der Darstellungsvorgabe des Haustyps."),
        }
        feature = {
            "feature": {
                "id": fid,
                "typ": "wohnhaus",
                "name": f"Platzhalterhaus, nächste Straße: {strasse} (OSM way {wid})",
                "modell": "parametrisch",
                "schema_version": 0.1,
                "seed": wid,
                "beschreibung": f"Platzhalter für den Low-Fi-Build an der Stelle eines heutigen Gebäudes (nächste Straße: {strasse}). "
                                "Alle Werte erfunden.",
                "attribute": attrs,
            }
        }
        slug = re.sub(r"[^a-z0-9]+", "_", strasse.lower().replace("ß", "ss").replace("ä", "ae")
                      .replace("ö", "oe").replace("ü", "ue")).strip("_")
        neu.append((ROOT / f"features/gebaeude/{fid}_platzhalter_{slug}.yaml", feature))

    print(f"Zentrum (heutige Kirche): {zentrum[0]:.1f} / {zentrum[1]:.1f}")
    print(f"{len(geaendert)} Features aktualisiert, {len(neu)} Platzhalterhäuser neu")
    for p, _ in geaendert:
        print("  ~", p.relative_to(ROOT))
    for p, f in neu:
        print("  +", p.relative_to(ROOT), "|", f["feature"]["attribute"]["haustyp"]["wert"])
    if not args.trocken:
        for p, d in geaendert + neu:
            schreibe(p, d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
