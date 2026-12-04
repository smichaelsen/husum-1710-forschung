#!/usr/bin/env python3
"""Modellgrenze (E-039) aus dem OSM-Auszug des Stadtgebiets erzeugen.

Liest die Gemeindegrenze (Relation aus projekt.yaml → modellgebiet) aus der Quelldatei und
schreibt sie als GeoJSON in EPSG:25832 nach gis/modellgrenze.geojson. Die Grenze ist eine
Projektgrenze (heutiges Stadtgebiet), keine historische Aussage.

    uv run tools/modellgrenze.py
"""

from __future__ import annotations

import gzip
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
import geo  # noqa: E402

ROOT = common.ROOT
AUS = ROOT / "gis/modellgrenze.geojson"


def lade_osm(pfad: Path) -> ET.Element:
    oeffne = gzip.open if pfad.suffix == ".gz" else open
    with oeffne(pfad, "rb") as f:
        return ET.parse(f).getroot()


def ringe(wege: list[list[str]]) -> list[list[str]]:
    """Fügt Wege an gemeinsamen Endknoten zu geschlossenen Ringen zusammen."""
    offen = [list(w) for w in wege]
    fertig = []
    while offen:
        ring = offen.pop(0)
        while ring[0] != ring[-1]:
            for i, w in enumerate(offen):
                if w[0] == ring[-1]:
                    ring += w[1:]
                elif w[-1] == ring[-1]:
                    ring += w[::-1][1:]
                elif w[-1] == ring[0]:
                    ring = w[:-1] + ring
                elif w[0] == ring[0]:
                    ring = w[::-1][:-1] + ring
                else:
                    continue
                offen.pop(i)
                break
            else:
                raise SystemExit(f"Ring nicht geschlossen ({len(ring)} Knoten)")
        fertig.append(ring)
    return fertig


def main() -> None:
    mg = common.lade_projekt()["modellgebiet"]
    quelle, rel_id = mg["quelle"], str(mg["osm_relation"])
    eintrag = next(q for q in common.lade_yaml(ROOT / "quellen/quellen.yaml")["quellen"] if q["id"] == quelle)
    root = lade_osm(ROOT / eintrag["dateien"][0])
    knoten = {n.get("id"): (float(n.get("lat")), float(n.get("lon"))) for n in root.iter("node")}
    wege = {w.get("id"): [nd.get("ref") for nd in w.findall("nd")] for w in root.iter("way")}
    rel = next(r for r in root.iter("relation") if r.get("id") == rel_id)
    aussen = [wege[m.get("ref")] for m in rel.findall("member") if m.get("type") == "way" and m.get("role") == "outer"]
    polygone = []
    for ring in ringe(aussen):
        pts = [geo.wgs84_zu_utm32(*knoten[k]) for k in ring]
        if geo.flaeche_signiert(pts) < 0:
            pts.reverse()
        polygone.append([[[round(x, 1), round(y, 1)] for x, y in pts]])
    flaeche_km2 = sum(geo.flaeche([tuple(p) for p in poly[0]]) for poly in polygone) / 1e6
    tags = {t.get("k"): t.get("v") for t in rel.findall("tag")}
    gj = {
        "type": "FeatureCollection",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::25832"}},
        "features": [{
            "type": "Feature",
            "properties": {
                "name": "Modellgrenze (heutiges Stadtgebiet Husum)",
                "entscheidung": "E-039",
                "quelle": quelle,
                "osm_relation": int(rel_id),
                "osm_version": int(rel.get("version")),
                "gemeindeschluessel": tags.get("de:amtlicher_gemeindeschluessel"),
                "flaeche_km2": round(flaeche_km2, 2),
                "hinweis": "Projektgrenze, keine historische Grenze; 1710 lagen hier Stadt und Amt Husum (Attribut jurisdiktion).",
            },
            "geometry": {"type": "MultiPolygon", "coordinates": polygone},
        }],
    }
    AUS.write_text(json.dumps(gj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{AUS.relative_to(ROOT)}: {len(polygone)} Polygon(e), {flaeche_km2:.2f} km²")


if __name__ == "__main__":
    main()
