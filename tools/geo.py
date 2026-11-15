"""Geometrie-Hilfen ohne externe Abhängigkeiten.

- WGS84 → ETRS89 / UTM 32N (EPSG:25832). ETRS89 und WGS84 werden gleichgesetzt;
  die Abweichung (< 1 m) ist für dieses Projekt unerheblich.
- Ebene Polygon-Hilfen (Fläche, Schwerpunkt, Punkt-in-Polygon, Ohrenschneiden).
"""

from __future__ import annotations

import math

# --------------------------------------------------------------------------- UTM

_A = 6378137.0
_F = 1 / 298.257223563
_K0 = 0.9996
_LON0 = math.radians(9.0)   # Zone 32
_FE = 500000.0

_N = _F / (2 - _F)
_AA = _A / (1 + _N) * (1 + _N**2 / 4 + _N**4 / 64)
_ALPHA = (
    _N / 2 - 2 * _N**2 / 3 + 5 * _N**3 / 16,
    13 * _N**2 / 48 - 3 * _N**3 / 5,
    61 * _N**3 / 240,
)
_C = 2 * math.sqrt(_N) / (1 + _N)


def wgs84_zu_utm32(lat: float, lon: float) -> tuple[float, float]:
    """Breite/Länge in Grad → (Ostwert, Nordwert) in Metern, EPSG:25832."""
    phi = math.radians(lat)
    dl = math.radians(lon) - _LON0
    t = math.sinh(math.atanh(math.sin(phi)) - _C * math.atanh(_C * math.sin(phi)))
    xi = math.atan2(t, math.cos(dl))
    eta = math.atanh(math.sin(dl) / math.sqrt(1 + t * t))
    e = eta + sum(a * math.cos(2 * j * xi) * math.sinh(2 * j * eta) for j, a in enumerate(_ALPHA, 1))
    n = xi + sum(a * math.sin(2 * j * xi) * math.cosh(2 * j * eta) for j, a in enumerate(_ALPHA, 1))
    return _FE + _K0 * _AA * e, _K0 * _AA * n


# --------------------------------------------------------------------------- Polygone

Punkt = tuple[float, float]


def flaeche_signiert(poly: list[Punkt]) -> float:
    """Positiv bei Umlauf gegen den Uhrzeigersinn (mathematisch positiv)."""
    s = 0.0
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        s += x1 * y2 - x2 * y1
    return s / 2


def flaeche(poly: list[Punkt]) -> float:
    return abs(flaeche_signiert(poly))


def schwerpunkt(poly: list[Punkt]) -> Punkt:
    a = flaeche_signiert(poly)
    if abs(a) < 1e-9:
        xs, ys = zip(*poly)
        return sum(xs) / len(xs), sum(ys) / len(ys)
    cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        k = x1 * y2 - x2 * y1
        cx += (x1 + x2) * k
        cy += (y1 + y2) * k
    return cx / (6 * a), cy / (6 * a)


def punkt_in_polygon(p: Punkt, poly: list[Punkt]) -> bool:
    x, y = p
    innen = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            innen = not innen
    return innen


def ohne_doppelte(poly: list[Punkt], eps: float = 1e-6) -> list[Punkt]:
    out: list[Punkt] = []
    for p in poly:
        if not out or math.dist(out[-1], p) > eps:
            out.append(p)
    if len(out) > 1 and math.dist(out[0], out[-1]) <= eps:
        out.pop()
    return out


def ohrenschneiden(poly: list[Punkt]) -> list[tuple[int, int, int]]:
    """Triangulierung eines einfachen Polygons. Dreiecke gegen den Uhrzeigersinn (in x/y)."""
    n = len(poly)
    if n < 3:
        return []
    idx = list(range(n))
    if flaeche_signiert(poly) < 0:
        idx.reverse()

    def konvex(a, b, c):
        (ax, ay), (bx, by), (cx, cy) = poly[a], poly[b], poly[c]
        return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) > 1e-12

    def in_dreieck(p, a, b, c):
        (px, py) = poly[p]
        (ax, ay), (bx, by), (cx, cy) = poly[a], poly[b], poly[c]
        d1 = (px - bx) * (ay - by) - (ax - bx) * (py - by)
        d2 = (px - cx) * (by - cy) - (bx - cx) * (py - cy)
        d3 = (px - ax) * (cy - ay) - (cx - ax) * (py - ay)
        neg = d1 < 0 or d2 < 0 or d3 < 0
        pos = d1 > 0 or d2 > 0 or d3 > 0
        return not (neg and pos)

    dreiecke = []
    sicherung = 0
    while len(idx) > 3 and sicherung < 10 * n * n:
        sicherung += 1
        gefunden = False
        for i in range(len(idx)):
            a, b, c = idx[i - 1], idx[i], idx[(i + 1) % len(idx)]
            if not konvex(a, b, c):
                continue
            if any(in_dreieck(p, a, b, c) for p in idx if p not in (a, b, c)):
                continue
            dreiecke.append((a, b, c))
            idx.pop(i)
            gefunden = True
            break
        if not gefunden:
            break  # entartetes Polygon: Rest als Fächer
    for i in range(1, len(idx) - 1):
        dreiecke.append((idx[0], idx[i], idx[i + 1]))
    return dreiecke


def ausgerichtetes_rechteck(poly: list[Punkt], richtung_grad: float) -> tuple[Punkt, float, float]:
    """Umschließendes Rechteck mit einer Achse in Richtung `richtung_grad`.

    Richtung als Azimut (0 = Nord, im Uhrzeigersinn). Ergebnis: (Mitte, Länge entlang
    der Richtung, Breite quer dazu).
    """
    r = math.radians(richtung_grad)
    u = (math.sin(r), math.cos(r))     # (Ost, Nord)
    v = (u[1], -u[0])
    pu = [x * u[0] + y * u[1] for x, y in poly]
    pv = [x * v[0] + y * v[1] for x, y in poly]
    mu, mv = (min(pu) + max(pu)) / 2, (min(pv) + max(pv)) / 2
    mitte = (mu * u[0] + mv * v[0], mu * u[1] + mv * v[1])
    return mitte, max(pu) - min(pu), max(pv) - min(pv)


def hauptachse_grad(poly: list[Punkt]) -> float:
    """Azimut (0–180) der längeren Achse des kleinsten umschließenden Rechtecks."""
    bester = None
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if math.dist((x1, y1), (x2, y2)) < 1e-6:
            continue
        az = math.degrees(math.atan2(x2 - x1, y2 - y1)) % 180
        _, l, b = ausgerichtetes_rechteck(poly, az)
        kandidat = (l * b, az if l >= b else (az + 90) % 180)
        if bester is None or kandidat[0] < bester[0]:
            bester = kandidat
    return bester[1] if bester else 0.0


def abstand_punkt_strecke(p: Punkt, a: Punkt, b: Punkt) -> float:
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    l2 = dx * dx + dy * dy
    t = 0.0 if l2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / l2))
    return math.dist(p, (ax + t * dx, ay + t * dy))


def azimut(a: Punkt, b: Punkt) -> float:
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def winkeldifferenz_achse(a: float, b: float) -> float:
    """Kleinster Winkel zwischen zwei Achsen (ohne Richtungssinn), 0–90."""
    d = abs(a - b) % 180
    return min(d, 180 - d)
