#!/bin/sh
# Erzeugt die GIS-Arbeitsdateien neu: Georeferenzierung, GeoJSON der Features, QGIS-Projekt.
#   tools/gis_aktualisieren.sh   → gis/husum1700.qgz (in QGIS öffnen)
set -e
cd "$(dirname "$0")/.."
uv run tools/georef.py Q0001 --geotiff
uv run tools/georef.py Q0039_vorsatz_vorn --geotiff
uv run tools/georef.py Q0039_vorsatz_hinten --geotiff
uv run tools/export_geojson.py
uv run tools/modellgrenze.py
QGIS_PY=$(ls -d /Applications/QGIS*.app/Contents/MacOS/python 2>/dev/null | head -1)
if [ -z "$QGIS_PY" ]; then echo "QGIS nicht gefunden"; exit 1; fi
QT_QPA_PLATFORM=offscreen "$QGIS_PY" gis/projekt_erzeugen.py 2>&1 | grep -E "geschrieben|FEHLER|Error"
