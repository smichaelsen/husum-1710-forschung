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
import geo  # noqa: E402

LANDMARKEN = {
    "GEB-0001": "landmarken/marienkirche.py",
}
EXPORT = WURZEL / "blender" / "export"
ZIEL = WURZEL / "unity" / "Assets" / "Husum" / "Generiert" / "Landmarken"
ZIEL_HAEUSER = WURZEL / "unity" / "Assets" / "Husum" / "Generiert" / "Haeuser"
HAUS_SKRIPT = WURZEL / "blender" / "haustypen" / "haeuser.py"
MAUER = {"backstein": "mauer_backstein", "backstein_hell": "mauer_backstein_hell", "fachwerk": "mauer_fachwerk",
         "holz": "mauer_holz"}
DACH = {"ziegel": "dach_ziegel", "reet": "dach_reet"}


def winkel_diff(a, b):
    return abs((a - b + 180) % 360 - 180)


def haus_parameter(f, ursprung):
    """Bereitet die Attribute eines parametrischen Hauses für Blender auf (ohne neue Werte)."""
    a = f["attribute"]
    poly = [(x - ursprung[0], y - ursprung[1]) for x, y in a["grundriss"]["wert"]["polygon"]]
    dach = a["dach"]["wert"]
    az = dach["firstrichtung_grad"]
    mitte, laenge, breite = geo.ausgerichtetes_rechteck(poly, az)
    front_az = ((a.get("front") or {}).get("wert") or {}).get("azimut_grad")
    front = "y-"
    if front_az is not None:
        kandidaten = {"x+": az, "x-": az + 180, "y+": az - 90, "y-": az + 90}
        front = min(kandidaten, key=lambda k: winkel_diff(front_az, kandidaten[k]))
    return {
        "id": f["id"], "cx": round(mitte[0], 3), "cy": round(mitte[1], 3), "drehung": round(90 - az, 3),
        "laenge": round(laenge, 3), "breite": round(breite, 3),
        "traufhoehe": a["traufhoehe_m"]["wert"], "geschosse": a["geschosse"]["wert"],
        "neigung": dach["neigung_grad"], "stellung": a["stellung"]["wert"], "front": front,
        "mauer": MAUER.get((a.get("material", {}).get("wert") or {}).get("mauer"), "mauer_backstein"),
        "dach": DACH.get((a.get("dachdeckung") or {}).get("wert") or dach.get("deckung"), "dach_ziegel"),
    }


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
    # Parametrische Häuser: eine FBX für alle
    ursprung = common.lade_projekt()["unity"]["ursprung_epsg25832"]
    haeuser = []
    for d in common.lade_entitaeten():
        f = d.objekt
        if d.art != "feature" or f.get("modell") != "parametrisch":
            continue
        if not (f["attribute"].get("existenz_stichjahr") or {}).get("wert"):
            continue
        haeuser.append(haus_parameter(f, ursprung))
    if haeuser:
        ZIEL_HAEUSER.mkdir(parents=True, exist_ok=True)
        param = EXPORT / "haeuser.json"
        param.write_text(json.dumps({"ursprung": ursprung, "haeuser": haeuser}, ensure_ascii=False), encoding="utf-8")
        fbx = ZIEL_HAEUSER / "Haeuser.fbx"
        r = subprocess.run([BLENDER, "-b", "--factory-startup", "-noaudio", "-P", str(HAUS_SKRIPT), "--",
                            str(param), str(fbx)], capture_output=True, text=True)
        zeilen = [z for z in (r.stdout + r.stderr).splitlines() if "HUSUM-BLENDER" in z or "Error" in z or "Traceback" in z]
        print("\n".join(zeilen) or "Häuser: keine Ausgabe")
        if r.returncode != 0 or not fbx.exists():
            print((r.stdout + r.stderr)[-3000:])
            fehler += 1
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
