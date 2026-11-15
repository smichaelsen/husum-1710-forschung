"""Schreibhilfen für Feature-Dateien: Attribute anlegen, Werte mit Historie ersetzen (Regel 7)."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

HEUTE = "2026-11-15"
KI = {"typ": "ki", "name": "claude-opus-5-5"}


class Dumper(yaml.SafeDumper):
    pass


def _dict(dumper, data):
    flow = set(data.keys()) == {"typ", "name"}
    return dumper.represent_mapping("tag:yaml.org,2002:map", data, flow_style=flow)


def _list(dumper, data):
    flow = len(data) <= 3 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in data)
    return dumper.represent_sequence("tag:yaml.org,2002:seq", data, flow_style=flow)


Dumper.add_representer(dict, _dict)
Dumper.add_representer(list, _list)


def schreibe(pfad: Path, daten: dict) -> None:
    text = yaml.dump(daten, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=100)
    text = re.sub(r"(erfasst_am|ersetzt_am|geprueft_am): '(\d{4}-\d{2}-\d{2})'", r"\1: \2", text)
    pfad.write_text(text, encoding="utf-8")


def attr(wert, text, stufe, begruendung, quellen=None, unsicherheit=None):
    a = {
        "wert": wert,
        "text": text,
        "belegstufe": stufe,
        "begruendung": begruendung,
        "quellen": quellen or [],
        "autor": dict(KI),
        "pruefstatus": "ungeprueft",
        "erfasst_am": HEUTE,
        "widersprueche": [],
        "historie": [],
    }
    if unsicherheit is not None:
        a["unsicherheit"] = unsicherheit
    return a


def setze(feature: dict, name: str, neu: dict, grund: str) -> None:
    """Setzt ein Attribut; ein abweichender alter Wert wandert in die Historie (Regel 7)."""
    attrs = feature.setdefault("attribute", {})
    alt = attrs.get(name)
    if alt is not None:
        if alt.get("wert") == neu["wert"] and alt.get("belegstufe") == neu["belegstufe"]:
            return
        eintrag = {
            "wert": alt.get("wert"),
            "text": alt.get("text"),
            "belegstufe": alt.get("belegstufe"),
            "begruendung": alt.get("begruendung"),
            "quellen": alt.get("quellen", []),
            "autor": alt.get("autor"),
            "erfasst_am": alt.get("erfasst_am"),
            "ersetzt_am": HEUTE,
            "ersetzt_von": dict(KI),
            "grund": grund,
        }
        neu["historie"] = list(alt.get("historie") or []) + [eintrag]
    attrs[name] = neu


def q(quelle: str, fundstelle: str, aussage: str) -> dict:
    return {"id": quelle, "fundstelle": fundstelle, "aussage": aussage}


def r1(x: float) -> float:
    return round(x, 1)
