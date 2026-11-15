#!/usr/bin/env python3
"""Georeferenzierung einer Karte über Passpunkte (gis/georef/<Quelle>_passpunkte.yaml).

Rechnet eine Ähnlichkeits- oder Affintransformation (kleinste Quadrate), meldet die
Restfehler an Pass- und Prüfpunkten und schreibt das Ergebnis zurück in die YAML-Datei
(Abschnitt `ergebnis`). Mit --worldfile entsteht zusätzlich eine Bildkopie mit
World-File (.jgw) und .prj unter gis/georef/, die QGIS direkt lädt.

Aufruf:  uv run tools/georef.py Q0001 [--worldfile]

Als Modul: pixel_zu_ziel("Q0001", (x, y)) → (E, N)
"""

from __future__ import annotations

import argparse
import math
import shutil
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
from common import ROOT  # noqa: E402

PRJ_25832 = ('PROJCS["ETRS89 / UTM zone 32N",GEOGCS["ETRS89",DATUM["European_Terrestrial_Reference_System_1989",'
             'SPHEROID["GRS 1980",6378137,298.257222101]],PRIMEM["Greenwich",0],UNIT["degree",0.0174532925199433]],'
             'PROJECTION["Transverse_Mercator"],PARAMETER["latitude_of_origin",0],PARAMETER["central_meridian",9],'
             'PARAMETER["scale_factor",0.9996],PARAMETER["false_easting",500000],PARAMETER["false_northing",0],'
             'UNIT["metre",1]]')


def pfad(quelle: str) -> Path:
    return ROOT / "gis" / "georef" / f"{quelle}_passpunkte.yaml"


def loese(a, b):
    """Normalgleichungen a·x = b per Gauß (kleine Systeme)."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                f = m[r][i] / m[i][i]
                m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def kleinste_quadrate(zeilen, werte):
    k = len(zeilen[0])
    ata = [[sum(z[i] * z[j] for z in zeilen) for j in range(k)] for i in range(k)]
    atb = [sum(z[i] * w for z, w in zip(zeilen, werte)) for i in range(k)]
    return loese(ata, atb)


def passe(punkte, art):
    """Liefert affine Koeffizienten (a, b, c, d, e, f): E = a·x + b·y + c, N = d·x + e·y + f."""
    if art == "aehnlichkeit":
        # E = p·x − q·y + c ; N = −q·x − p·y + f   (y nach unten, Bild nicht gespiegelt)
        zeilen, werte = [], []
        for (x, y), (e, n) in punkte:
            zeilen.append([x, -y, 1, 0]); werte.append(e)
            zeilen.append([-y, -x, 0, 1]); werte.append(n)
        p, q, c, f = kleinste_quadrate(zeilen, werte)
        return (p, -q, c, -q, -p, f)
    ze = [[x, y, 1] for (x, y), _ in punkte]
    a, b, c = kleinste_quadrate(ze, [e for _, (e, _) in punkte])
    d, e_, f = kleinste_quadrate(ze, [n for _, (_, n) in punkte])
    return (a, b, c, d, e_, f)


def anwenden(k, p):
    a, b, c, d, e, f = k
    return (a * p[0] + b * p[1] + c, d * p[0] + e * p[1] + f)


def lade(quelle):
    return yaml.safe_load(pfad(quelle).read_text(encoding="utf-8"))


def pixel_zu_ziel(quelle: str, p):
    k = lade(quelle)["ergebnis"]["koeffizienten"]
    return anwenden(k, p)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("quelle")
    ap.add_argument("--worldfile", action="store_true")
    args = ap.parse_args()

    text = pfad(args.quelle).read_text(encoding="utf-8")
    daten = yaml.safe_load(text)
    pp = [p for p in daten["passpunkte"] if p.get("verwenden")]
    if len(pp) < 2 or (daten["transformation"] == "affin" and len(pp) < 3):
        print("Zu wenige Passpunkte")
        return 1
    k = passe([(p["pixel"], p["ziel"]) for p in pp], daten["transformation"])
    massstab = math.hypot(k[0], k[3])
    drehung = math.degrees(math.atan2(-k[3], k[0]))
    print(f"Transformation {daten['transformation']}: {massstab:.3f} m/px, Drehung {drehung:+.1f}°")
    reste = {}
    for p in daten["passpunkte"]:
        e, n = anwenden(k, p["pixel"])
        d = math.dist((e, n), p["ziel"])
        reste[p["id"]] = round(d, 1)
        print(f"  {p['id']} {'Passpunkt' if p.get('verwenden') else 'Prüfpunkt'}: Restfehler {d:6.1f} m"
              f"  (dE {e - p['ziel'][0]:+.1f}, dN {n - p['ziel'][1]:+.1f})")
    rms = math.sqrt(sum(reste[p["id"]] ** 2 for p in pp) / len(pp))
    print(f"  RMS Passpunkte {rms:.1f} m")
    if "massstab_karte" in daten:
        pr = daten["massstab_karte"]["pixel_je_rute"]
        print(f"  daraus Rute ≈ {massstab * pr:.2f} m")

    daten["ergebnis"] = {
        "berechnet_am": "2026-11-15",
        "autor": {"typ": "ki", "name": "claude-opus-5-5"},
        "koeffizienten": [round(x, 9) for x in k],
        "formel": "E = a·x + b·y + c ; N = d·x + e·y + f  (x, y in Pixel)",
        "massstab_m_je_pixel": round(massstab, 4),
        "drehung_grad": round(drehung, 2),
        "restfehler_m": reste,
        "rms_passpunkte_m": round(rms, 1),
    }
    kopf = text.split("\nquelle:")[0] + "\n"
    pfad(args.quelle).write_text(kopf + yaml.safe_dump(daten, sort_keys=False, allow_unicode=True, width=100),
                                 encoding="utf-8")

    if args.worldfile:
        reg = {q["id"]: q for q in common.lade_quellen()["quellen"]}
        bild = ROOT / reg[args.quelle]["dateien"][0]
        ziel = ROOT / "gis" / "georef" / f"{args.quelle}_georef{bild.suffix}"
        shutil.copyfile(bild, ziel)
        a, b, c, d, e, f = k
        # World-File: Pixelmitte des ersten Pixels
        c0, f0 = anwenden(k, (0.5, 0.5))
        ziel.with_suffix(".jgw").write_text(f"{a:.9f}\n{d:.9f}\n{b:.9f}\n{e:.9f}\n{c0:.4f}\n{f0:.4f}\n")
        ziel.with_suffix(".prj").write_text(PRJ_25832)
        print(f"World-File: {ziel.relative_to(ROOT)} (+ .jgw, .prj)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
