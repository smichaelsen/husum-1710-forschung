"""Erzeugt das QGIS-Projekt gis/husum1700.qgz (mit der Python-Umgebung von QGIS).

Aufruf:
  uv run tools/export_geojson.py
  QT_QPA_PLATFORM=offscreen /Applications/QGIS-*.app/Contents/MacOS/python gis/projekt_erzeugen.py

Ebenen:
- Q0001 Mejer 1651, georeferenziert (gis/georef/Q0001_georef.tif)
- Q0039 Flurkarte Süderstraße um 1990 (Vorsatzblätter Erichsen 1996), georeferenziert
- Q0002 OSM-Auszug (Linien, Flächen)
- Features (gis/features.geojson), nach Belegstufe eingefärbt
"""

import glob
import os
import sys
from pathlib import Path

# GDAL braucht osmconf.ini zum Lesen von .osm-Dateien
if "OSM_CONFIG_FILE" not in os.environ:
    _kandidaten = glob.glob(str(Path(sys.executable).resolve().parents[1] / "**" / "osmconf.ini"), recursive=True)
    if _kandidaten:
        os.environ["OSM_CONFIG_FILE"] = _kandidaten[0]

from qgis.core import (
    QgsApplication, QgsCategorizedSymbolRenderer, QgsCoordinateReferenceSystem, QgsProject,
    QgsRasterLayer, QgsRendererCategory, QgsSymbol, QgsVectorLayer,
)
from qgis.PyQt.QtGui import QColor

GIS = Path(__file__).resolve().parent
FARBEN = {"gesichert": "#2e7d32", "wahrscheinlich": "#9e9d24", "historisch_erfunden": "#ef6c00", "erfunden": "#c62828"}

app = QgsApplication([], False)
app.initQgis()
projekt = QgsProject.instance()
projekt.setCrs(QgsCoordinateReferenceSystem("EPSG:25832"))
projekt.setTitle("Husum – Stichjahr (Arbeitsprojekt)")
projekt.setFileName(str(GIS / "husum1700.qgz"))

def relativ(p):
    return os.path.relpath(p, GIS)

mejer = QgsRasterLayer(str(GIS / "georef" / "Q0001_georef.tif"), "Q0001 Mejer 1651 (georeferenziert, TPS)")
mejer.setCrs(QgsCoordinateReferenceSystem("EPSG:25832"))
mejer.renderer().setOpacity(0.75)
projekt.addMapLayer(mejer)

for teil, titel in (("vorn", "vorn: Markt bis Plan, Polynom 2. Ordnung"), ("hinten", "hinten: Plan bis Schöneweg, affin")):
    flur = QgsRasterLayer(str(GIS / "georef" / f"Q0039_vorsatz_{teil}_georef.tif"),
                          f"Q0039 Flurkarte um 1990 ({titel})")
    if flur.isValid():
        flur.setCrs(QgsCoordinateReferenceSystem("EPSG:25832"))
        flur.renderer().setOpacity(0.6)
        projekt.addMapLayer(flur)

osm = GIS.parent / "workbench" / "quellen" / "Q0002_osm_husum_markt_2026-11-15.osm"
for teil, name in (("multipolygons", "Q0002 OSM Flächen"), ("lines", "Q0002 OSM Linien")):
    lyr = QgsVectorLayer(f"{osm}|layername={teil}", name, "ogr")
    if lyr.isValid():
        lyr.setOpacity(0.5)
        projekt.addMapLayer(lyr)

grenze = QgsVectorLayer(str(GIS / "modellgrenze.geojson"), "Modellgrenze (E-039, heutiges Stadtgebiet)", "ogr")
if grenze.isValid():
    s = QgsSymbol.defaultSymbol(grenze.geometryType())
    s.symbolLayer(0).setStrokeColor(QColor("#c0392b"))
    s.symbolLayer(0).setStrokeWidth(0.8)
    s.symbolLayer(0).setFillColor(QColor(0, 0, 0, 0))
    grenze.renderer().setSymbol(s)
    projekt.addMapLayer(grenze)

for geomtyp, name in (("Polygon", "Features Flächen"), ("LineString", "Features Linien"), ("Point", "Features Punkte")):
    lyr = QgsVectorLayer(f"{GIS / 'features.geojson'}|geometrytype={geomtyp}", name, "ogr")
    if not lyr.isValid():
        continue
    kategorien = []
    for stufe, farbe in FARBEN.items():
        s = QgsSymbol.defaultSymbol(lyr.geometryType())
        s.setColor(QColor(farbe))
        if geomtyp == "LineString":
            s.setWidth(1.2)
        elif geomtyp == "Polygon":
            s.setOpacity(0.55)
        kategorien.append(QgsRendererCategory(stufe, s, stufe))
    lyr.setRenderer(QgsCategorizedSymbolRenderer("belegstufe", kategorien))
    projekt.addMapLayer(lyr)

ok = projekt.write()
print("geschrieben" if ok else "FEHLER", projekt.fileName())
app.exitQgis()
sys.exit(0 if ok else 1)
