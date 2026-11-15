#!/usr/bin/env python3
"""Baut alle Landmarken reproduzierbar aus den Feature-Dateien neu (Blender ohne Oberfläche).

Für jedes Gebäude mit `modell: landmarke`, für das ein Skript in LANDMARKEN eingetragen
ist, schreibt dieses Programm die Feature-Daten als JSON nach blender/export/ und ruft
Blender mit dem Skript auf. Ergebnis: FBX-Dateien unter
unity/Assets/Husum/Generiert/Landmarken/<ID>.fbx

Aufruf:  uv run blender/build.py
Blender-Pfad über die Umgebungsvariable BLENDER, sonst /Applications/Blender.app.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "tools"))
import common  # noqa: E402

LANDMARKEN = {
    "GEB-0001": "landmarken/marienkirche.py",
}
EXPORT = WURZEL / "blender" / "export"
ZIEL = WURZEL / "unity" / "Assets" / "Husum" / "Generiert" / "Landmarken"
BLENDER = os.environ.get("BLENDER", "/Applications/Blender.app/Contents/MacOS/Blender")


def main() -> int:
    EXPORT.mkdir(parents=True, exist_ok=True)
    ZIEL.mkdir(parents=True, exist_ok=True)
    fehler = 0
    for d in common.lade_entitaeten():
        f = d.objekt
        if d.art != "feature" or f.get("modell") != "landmarke" or f.get("id") not in LANDMARKEN:
            continue
        param = EXPORT / f"{f['id']}.json"
        param.write_text(json.dumps(f, ensure_ascii=False, indent=1), encoding="utf-8")
        fbx = ZIEL / f"{f['id']}.fbx"
        skript = WURZEL / "blender" / LANDMARKEN[f["id"]]
        r = subprocess.run([BLENDER, "-b", "--factory-startup", "-noaudio", "-P", str(skript), "--",
                            str(param), str(fbx)], capture_output=True, text=True)
        zeilen = [z for z in (r.stdout + r.stderr).splitlines() if "HUSUM-BLENDER" in z or "Error" in z or "Traceback" in z]
        print("\n".join(zeilen) or f"{f['id']}: keine Ausgabe")
        if r.returncode != 0 or not fbx.exists():
            print((r.stdout + r.stderr)[-3000:])
            fehler += 1
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
