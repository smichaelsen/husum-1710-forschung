#!/usr/bin/env python3
"""Statistik der Belegstufen und Liste offener Lücken.

Aufruf:
    uv run tools/report.py                   # Markdown-Report der Arbeitskopie
    uv run tools/report.py --json            # Kennzahlen als JSON
    uv run tools/report.py --vergleich REF   # Vorher/Nachher gegen einen Git-Stand (für docs/changelog.md)
    uv run tools/report.py --kurz            # ohne Einzellisten
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402


def null_pfade(wert, pfad: str = "") -> list[str]:
    """Pfade aller null-Werte, z. B. 'turm.hoehe_m'. Ein leerer Gesamtwert ergibt ['']."""
    if wert is None:
        return [pfad]
    if isinstance(wert, dict):
        return [p for k, v in wert.items() for p in null_pfade(v, f"{pfad}.{k}" if pfad else str(k))]
    return []


def sammle(ref: str | None = None) -> list[dict]:
    zeilen = []
    for d in common.lade_entitaeten(ref):
        if d.fehler:
            continue
        for a in common.attribute(d):
            zeilen.append({
                "datei": d.relpfad,
                "art": d.art,
                "id": a.entitaet_id,
                "typ": a.entitaet_typ,
                "attribut": a.name,
                "belegstufe": a.attr.get("belegstufe"),
                "pruefstatus": a.attr.get("pruefstatus"),
                "autor_typ": (a.attr.get("autor") or {}).get("typ"),
                "wert_leer": a.attr.get("wert") is None,
                "null_pfade": null_pfade(a.attr.get("wert")),
                "quellen": len(a.attr.get("quellen") or []),
                "widersprueche": len(a.attr.get("widersprueche") or []),
            })
    return zeilen


def verteilung(zeilen: list[dict], stufen: common.Belegstufen) -> dict:
    zaehler = Counter(z["belegstufe"] for z in zeilen)
    gesamt = len(zeilen)
    gewichte = {s["id"]: s.get("gewicht", 0) for s in stufen.stufen}
    gewichtet = sum(gewichte.get(z["belegstufe"], 0) for z in zeilen) / gesamt if gesamt else None
    return {
        "gesamt": gesamt,
        "stufen": {s: zaehler.get(s, 0) for s in stufen.ids},
        "gewichteter_wert": gewichtet,
    }


def kennzahlen(zeilen: list[dict], stufen: common.Belegstufen) -> dict:
    pro_typ, pro_attr, pro_art = defaultdict(list), defaultdict(list), defaultdict(list)
    for z in zeilen:
        pro_typ[z["typ"]].append(z)
        pro_attr[z["attribut"]].append(z)
        pro_art[z["art"]].append(z)
    belastbar = [z for z in zeilen
                 if z["pruefstatus"] == "geprueft" and z["belegstufe"] not in stufen.erfindungsstufen]
    return {
        "stichjahr": common.stichjahr(),
        "stichjahr_status": common.lade_projekt().get("stichjahr_status"),
        "skala": stufen.skala,
        "entitaeten": len({z["id"] for z in zeilen}),
        "insgesamt": verteilung(zeilen, stufen),
        "pro_art": {k: verteilung(v, stufen) for k, v in sorted(pro_art.items())},
        "pro_feature_typ": {k: verteilung(v, stufen) for k, v in sorted(pro_typ.items())},
        "pro_attribut": {k: verteilung(v, stufen) for k, v in sorted(pro_attr.items())},
        "pruefstatus": dict(Counter(z["pruefstatus"] for z in zeilen)),
        "autor_typ": dict(Counter(z["autor_typ"] for z in zeilen)),
        "belastbar": len(belastbar),
        "leere_werte": sum(z["wert_leer"] for z in zeilen),
        "attribute_mit_luecken": sum(1 for z in zeilen if z["null_pfade"]),
        "mit_widerspruechen": sum(1 for z in zeilen if z["widersprueche"]),
    }


# ---------------------------------------------------------------------------
# Ausgabe
# ---------------------------------------------------------------------------


def pct(n: int, gesamt: int) -> str:
    return f"{100 * n / gesamt:.0f} %" if gesamt else "–"


def tabelle(titel: str, gruppen: dict[str, dict], stufen: common.Belegstufen) -> list[str]:
    kopf = ["", "Attribute", *stufen.ids, "gewichtet"]
    out = [f"### {titel}", "", "| " + " | ".join(kopf) + " |", "|" + "---|" * len(kopf)]
    for name, v in gruppen.items():
        g = v["gesamt"]
        zellen = [f"`{name}`", str(g)]
        zellen += [f"{v['stufen'][s]} ({pct(v['stufen'][s], g)})" if v["stufen"][s] else "·" for s in stufen.ids]
        zellen.append(f"{v['gewichteter_wert']:.2f}" if v["gewichteter_wert"] is not None else "–")
        out.append("| " + " | ".join(zellen) + " |")
    return out + [""]


def markdown(k: dict, zeilen: list[dict], stufen: common.Belegstufen, kurz: bool) -> str:
    ins = k["insgesamt"]
    g = ins["gesamt"]
    out = [
        "# Report Belegstufen",
        "",
        f"Stichjahr **{k['stichjahr']}** ({k['stichjahr_status']}), Skala `{k['skala']}`.",
        f"{k['entitaeten']} Entitäten, {g} Attribute.",
        "",
        "## Insgesamt",
        "",
        "| Belegstufe | Anzahl | Anteil |",
        "|---|---|---|",
    ]
    out += [f"| `{s}` | {n} | {pct(n, g)} |" for s, n in ins["stufen"].items()]
    gw = ins["gewichteter_wert"]
    out += [
        "",
        f"- Gewichteter Wert (0 = alles erfunden, 1 = alles gesichert): "
        f"**{gw:.2f}**" if gw is not None else "- Gewichteter Wert: –",
        f"- Geprüft: {k['pruefstatus'].get('geprueft', 0)} von {g}; "
        f"belastbar (geprüft und nicht erfunden): {k['belastbar']}",
        f"- Autor: {k['autor_typ'].get('mensch', 0)} Mensch, {k['autor_typ'].get('ki', 0)} KI",
        f"- Leere Werte (null): {k['leere_werte']}; Attribute mit Teillücken: {k['attribute_mit_luecken']}",
        f"- Attribute mit Widersprüchen: {k['mit_widerspruechen']}",
        "",
        "## Aufschlüsselung",
        "",
    ]
    out += tabelle("Pro Art", k["pro_art"], stufen)
    out += tabelle("Pro Feature-Typ", k["pro_feature_typ"], stufen)
    out += tabelle("Pro Attribut", k["pro_attribut"], stufen)

    if not kurz:
        out += ["## Attribute mit `erfunden`", ""]
        erf = [z for z in zeilen if z["belegstufe"] == "erfunden"]
        out += [f"- `{z['id']}` {z['attribut']}" + (" (Wert leer)" if z["wert_leer"] else "") for z in erf] or ["(keine)"]
        out += ["", "## Offene Lücken (Werte null)", ""]
        leer = [z for z in zeilen if z["null_pfade"]]
        out += [
            f"- `{z['id']}` {z['attribut']}"
            + ("" if z["wert_leer"] else ": " + ", ".join(z["null_pfade"]))
            + f" ({z['belegstufe']})"
            for z in leer
        ] or ["(keine)"]
        out.append("")
    return "\n".join(out)


def vergleich(vorher: dict, nachher: dict, stufen: common.Belegstufen, ref: str) -> str:
    v, n = vorher["insgesamt"], nachher["insgesamt"]
    out = [f"| Belegstufe | vorher ({ref}) | nachher | Δ |", "|---|---|---|---|"]
    for s in stufen.ids:
        a, b = v["stufen"].get(s, 0), n["stufen"].get(s, 0)
        out.append(f"| `{s}` | {a} ({pct(a, v['gesamt'])}) | {b} ({pct(b, n['gesamt'])}) | {b - a:+d} |")
    out.append(f"| **gesamt** | {v['gesamt']} | {n['gesamt']} | {n['gesamt'] - v['gesamt']:+d} |")
    gv, gn = v["gewichteter_wert"], n["gewichteter_wert"]
    if gv is not None and gn is not None:
        out.append(f"| gewichtet | {gv:.2f} | {gn:.2f} | {gn - gv:+.2f} |")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true", help="Kennzahlen als JSON ausgeben")
    parser.add_argument("--vergleich", metavar="REF", help="Vorher/Nachher gegen Git-Stand REF")
    parser.add_argument("--kurz", action="store_true", help="ohne Einzellisten")
    args = parser.parse_args()

    stufen = common.lade_belegstufen()
    zeilen = sammle()
    k = kennzahlen(zeilen, stufen)

    if args.vergleich:
        if not common.git_ref_existiert(args.vergleich):
            print(f"Git-Stand {args.vergleich!r} nicht gefunden", file=sys.stderr)
            return 2
        vorher = kennzahlen(sammle(args.vergleich), stufen)
        print(vergleich(vorher, k, stufen, args.vergleich))
    elif args.json:
        print(json.dumps(k, ensure_ascii=False, indent=2))
    else:
        print(markdown(k, zeilen, stufen, args.kurz))
    return 0


if __name__ == "__main__":
    sys.exit(main())
