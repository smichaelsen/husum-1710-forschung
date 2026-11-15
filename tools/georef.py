#!/usr/bin/env python3
"""Georeferenzierung einer Karte über Passpunkte (gis/georef/<Quelle>_passpunkte.yaml).

Transformationen: `aehnlichkeit`, `affin` (kleinste Quadrate) oder `tps`
(Thin-Plate-Spline: geht exakt durch alle Passpunkte, gleicht örtliche Verzerrungen
historischer Karten aus). Gemeldet werden Restfehler an Pass- und Prüfpunkten, bei TPS
die Leave-one-out-Fehler (Punkt weglassen, vorhersagen). Das Ergebnis steht danach im
Abschnitt `ergebnis` der YAML-Datei.

Mit --geotiff entsteht gis/georef/<Quelle>_georef.tif (entzerrt, EPSG:25832) über GDAL
aus der QGIS-Installation; QGIS lädt die Datei direkt.

Aufruf:  uv run tools/georef.py Q0001 [--geotiff]

Als Modul: pixel_zu_ziel("Q0001", (x, y)) → (E, N)
"""

from __future__ import annotations

import argparse
import math
import os
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
from common import ROOT  # noqa: E402

_PRJ_UNBENUTZT = ('PROJCS["ETRS89 / UTM zone 32N",GEOGCS["ETRS89",DATUM["European_Terrestrial_Reference_System_1989",'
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


# --------------------------------------------------------------------------- TPS

TPS_NORM = 1000.0  # Pixel werden für die Numerik durch diesen Wert geteilt


def _u(r2):
    return r2 * math.log(r2) if r2 > 0 else 0.0


def tps_anpassen(punkte):
    """punkte: [((x, y), (E, N)), …] → Modell (Stützstellen, Gewichte E, Gewichte N)."""
    xy = [(x / TPS_NORM, y / TPS_NORM) for (x, y), _ in punkte]
    n = len(xy)
    L = [[0.0] * (n + 3) for _ in range(n + 3)]
    for i in range(n):
        for j in range(n):
            L[i][j] = _u((xy[i][0] - xy[j][0]) ** 2 + (xy[i][1] - xy[j][1]) ** 2)
        L[i][n:n + 3] = [1.0, xy[i][0], xy[i][1]]
        L[n][i], L[n + 1][i], L[n + 2][i] = 1.0, xy[i][0], xy[i][1]
    we = loese(L, [e for _, (e, _) in punkte] + [0.0, 0.0, 0.0])
    wn = loese(L, [nn for _, (_, nn) in punkte] + [0.0, 0.0, 0.0])
    return xy, we, wn


def tps_anwenden(modell, p):
    xy, we, wn = modell
    n = len(xy)
    x, y = p[0] / TPS_NORM, p[1] / TPS_NORM
    u = [_u((x - a) ** 2 + (y - b) ** 2) for a, b in xy]
    e = we[n] + we[n + 1] * x + we[n + 2] * y + sum(w * v for w, v in zip(we, u))
    nn = wn[n] + wn[n + 1] * x + wn[n + 2] * y + sum(w * v for w, v in zip(wn, u))
    return e, nn


def lade(quelle):
    return yaml.safe_load(pfad(quelle).read_text(encoding="utf-8"))


_CACHE = {}


def pixel_zu_ziel(quelle: str, p):
    if quelle not in _CACHE:
        d = lade(quelle)
        if d["transformation"] == "tps":
            pp = [(tuple(x["pixel"]), tuple(x["ziel"])) for x in d["passpunkte"] if x.get("verwenden")]
            _CACHE[quelle] = ("tps", tps_anpassen(pp))
        else:
            _CACHE[quelle] = ("linear", d["ergebnis"]["koeffizienten"])
    art, m = _CACHE[quelle]
    return tps_anwenden(m, p) if art == "tps" else anwenden(m, p)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("quelle")
    ap.add_argument("--geotiff", action="store_true")
    args = ap.parse_args()

    text = pfad(args.quelle).read_text(encoding="utf-8")
    daten = yaml.safe_load(text)
    art = daten["transformation"]
    pp = [p for p in daten["passpunkte"] if p.get("verwenden")]
    punkte = [(tuple(p["pixel"]), tuple(p["ziel"])) for p in pp]
    if len(pp) < 3:
        print("Zu wenige Passpunkte")
        return 1

    # Lineare Referenzlösung (Ähnlichkeit) immer mitrechnen: Maßstab, Drehung
    k = passe(punkte, "aehnlichkeit" if art == "tps" else art)
    massstab = math.hypot(k[0], k[3])
    drehung = math.degrees(math.atan2(-k[3], k[0]))
    if art == "tps":
        modell = tps_anpassen(punkte)
        f = lambda p: tps_anwenden(modell, p)  # noqa: E731
    else:
        f = lambda p: anwenden(k, p)  # noqa: E731
    print(f"Transformation {art}; lineare Referenz: {massstab:.3f} m/px, Drehung {drehung:+.1f}°")

    reste, loo = {}, {}
    for p in daten["passpunkte"]:
        e, n = f(p["pixel"])
        reste[p["id"]] = round(math.dist((e, n), p["ziel"]), 1)
        if p.get("verwenden") and art == "tps" and len(pp) > 3:
            ohne = [(tuple(x["pixel"]), tuple(x["ziel"])) for x in pp if x["id"] != p["id"]]
            le, ln = tps_anwenden(tps_anpassen(ohne), p["pixel"])
            loo[p["id"]] = round(math.dist((le, ln), p["ziel"]), 1)
        rolle = "Passpunkt" if p.get("verwenden") else "Prüfpunkt"
        zusatz = f", Leave-one-out {loo[p['id']]:6.1f} m" if p["id"] in loo else ""
        print(f"  {p['id']:3s} {rolle}: Restfehler {reste[p['id']]:6.1f} m{zusatz}")
    if loo:
        rms = math.sqrt(sum(v ** 2 for v in loo.values()) / len(loo))
        print(f"  RMS Leave-one-out {rms:.1f} m")
    else:
        rms = math.sqrt(sum(reste[p["id"]] ** 2 for p in pp) / len(pp))
        print(f"  RMS Passpunkte {rms:.1f} m")
    if "massstab_karte" in daten and art != "tps":
        print(f"  daraus Rute ≈ {massstab * daten['massstab_karte']['pixel_je_rute']:.2f} m")

    daten["ergebnis"] = {
        "berechnet_am": "2026-11-15",
        "autor": {"typ": "ki", "name": "claude-opus-5-5"},
        "transformation": art,
        "lineare_referenz": {
            "koeffizienten": [round(x, 9) for x in k],
            "formel": "E = a·x + b·y + c ; N = d·x + e·y + f  (x, y in Pixel)",
            "massstab_m_je_pixel": round(massstab, 4),
            "drehung_grad": round(drehung, 2),
        },
        "restfehler_m": reste,
        **({"leave_one_out_m": loo, "rms_leave_one_out_m": round(rms, 1)} if loo else {"rms_passpunkte_m": round(rms, 1)}),
    }
    if art != "tps":
        daten["ergebnis"]["koeffizienten"] = daten["ergebnis"]["lineare_referenz"]["koeffizienten"]
    kopf = text.split("\nquelle:")[0] + "\n"
    pfad(args.quelle).write_text(kopf + yaml.safe_dump(daten, sort_keys=False, allow_unicode=True, width=100),
                                 encoding="utf-8")

    if args.geotiff:
        gdal = sorted(Path("/Applications").glob("QGIS*.app/Contents/MacOS"))
        if not gdal:
            print("GDAL (QGIS) nicht gefunden")
            return 1
        umgebung = dict(os.environ)
        proj = sorted(gdal[-1].parent.glob("Resources/qgis/proj"))
        if proj:
            umgebung.setdefault("PROJ_DATA", str(proj[-1]))
            umgebung.setdefault("PROJ_LIB", str(proj[-1]))
        reg = {q["id"]: q for q in common.lade_quellen()["quellen"]}
        bild = ROOT / reg[args.quelle]["dateien"][0]
        tmp = ROOT / "gis" / "georef" / f"{args.quelle}_gcp.tif"
        ziel = ROOT / "gis" / "georef" / f"{args.quelle}_georef.tif"
        gcps = [x for p in pp for x in ("-gcp", str(p["pixel"][0]), str(p["pixel"][1]), str(p["ziel"][0]), str(p["ziel"][1]))]
        subprocess.run([str(gdal[-1] / "gdal_translate"), "-q", "-of", "GTiff", "-a_srs", "EPSG:25832", *gcps,
                        str(bild), str(tmp)], check=True, env=umgebung)
        methode = ["-tps"] if art == "tps" else ["-order", "1"]
        subprocess.run([str(gdal[-1] / "gdalwarp"), "-q", "-overwrite", *methode, "-r", "bilinear",
                        "-t_srs", "EPSG:25832", "-dstalpha", "-co", "COMPRESS=DEFLATE", "-co", "PREDICTOR=2",
                        str(tmp), str(ziel)], check=True, env=umgebung)
        tmp.unlink()
        print(f"GeoTIFF: {ziel.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
