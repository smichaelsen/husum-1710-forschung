#!/usr/bin/env python3
"""Exportiert die Feature-Geometrien als GeoJSON (EPSG:25832) für QGIS.

Ausgabe: gis/features.geojson. Jede Geometrie trägt Feature-ID, Name, das Attribut,
aus dem sie stammt, dessen Belegstufe und Quellen. Die Datei wird erzeugt und ist
nicht maßgeblich; maßgeblich bleiben die Feature-Dateien.

Aufruf:  uv run tools/export_geojson.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
from common import ROOT  # noqa: E402

ZIEL = ROOT / "gis" / "features.geojson"


def eigenschaften(f, attribut):
    a = f["attribute"].get(attribut, {})
    return {
        "id": f["id"],
        "name": f["name"],
        "typ": f["typ"],
        "attribut": attribut,
        "belegstufe": a.get("belegstufe"),
        "pruefstatus": a.get("pruefstatus"),
        "quellen": ", ".join(q["id"] for q in a.get("quellen") or []),
        "existenz": (f["attribute"].get("existenz_stichjahr") or {}).get("belegstufe"),
        "belag": (f["attribute"].get("belag") or {}).get("wert"),
    }


def main() -> int:
    objekte = []
    for d in common.lade_entitaeten():
        if d.art != "feature" or d.fehler:
            continue
        f = d.objekt
        for name, a in f["attribute"].items():
            w = a.get("wert")
            if not isinstance(w, dict):
                continue
            geom = None
            if w.get("polygon"):
                geom = {"type": "Polygon", "coordinates": [w["polygon"] + [w["polygon"][0]]]}
            elif w.get("flaeche"):
                geom = {"type": "Polygon", "coordinates": [w["flaeche"] + [w["flaeche"][0]]]}
            elif w.get("linien"):
                geom = {"type": "MultiLineString", "coordinates": w["linien"]}
            elif w.get("referenzpunkt"):
                geom = {"type": "Point", "coordinates": w["referenzpunkt"]}
            if geom:
                objekte.append({"type": "Feature", "geometry": geom, "properties": eigenschaften(f, name)})
    daten = {
        "type": "FeatureCollection",
        "name": "features",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::25832"}},
        "features": objekte,
    }
    ZIEL.write_text(json.dumps(daten, ensure_ascii=False), encoding="utf-8")
    print(f"{len(objekte)} Geometrien → {ZIEL.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
