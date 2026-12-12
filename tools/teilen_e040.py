#!/usr/bin/env python3
"""Einmalige Teilung der Daten in Forschung und Welt nach Belegstufe (E-040, 2026-12-12).

Regeln:
- Ein Attribut mit `gesichert` oder `wahrscheinlich` gehört zur Forschung, eines mit
  `historisch_erfunden` oder `erfunden` zur Welt.
- Ist die Existenz eines Features im Stichjahr nicht belegt, geht das ganze Feature in die
  Welt (auch Attribute, die nur unter der Annahme seiner Existenz `wahrscheinlich` sind).
- `modell`, `seed` und `darstellung` gehören zur Welt.
- Bei geteilten Features bekommt die Forschung eine Beschreibung aus den Texten der belegten
  Attribute; die bisherige Beschreibung bleibt in der Welt.

Aufruf:  uv run tools/teilen_e040.py ZIEL_FORSCHUNG ZIEL_WELT
Schreibt features/, personen/, statistik/ beider Seiten und schema/ids_welt.yaml (Forschung).
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
from common import ROOT  # noqa: E402

BELEGT = ("gesichert", "wahrscheinlich")


class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper, data):
    stil = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=stil)


_Dumper.add_representer(str, _str)


def schreibe(pfad: Path, daten: dict) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text(yaml.dump(daten, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100),
                    encoding="utf-8")


def kopiere(rel: Path, ziel: Path) -> None:
    """Unveränderte Datei wörtlich übernehmen (Kommentare und Formatierung bleiben)."""
    (ziel / rel).parent.mkdir(parents=True, exist_ok=True)
    (ziel / rel).write_text((ROOT / rel).read_text(encoding="utf-8"), encoding="utf-8")


def teile(attribute: dict) -> tuple[dict, dict]:
    belegt = {k: v for k, v in attribute.items() if v.get("belegstufe") in BELEGT}
    erfunden = {k: v for k, v in attribute.items() if v.get("belegstufe") not in BELEGT}
    return belegt, erfunden


def main() -> int:
    forschung, welt = Path(sys.argv[1]), Path(sys.argv[2])
    welt_ids, bericht = [], {"feature_forschung": 0, "feature_welt": 0, "feature_geteilt": 0,
                             "bedingt": [], "person_welt": 0}
    for d in common.lade_entitaeten(wurzel=ROOT):
        o = d.objekt
        rel = Path(d.relpfad)
        if d.art == "statistik":
            ziel = forschung if o.get("belegstufe") in BELEGT else welt
            if ziel is welt:
                welt_ids.append(o["id"])
            kopiere(rel, ziel)
            continue
        attrs = o.get("attribute") or {}
        if d.art == "feature":
            existenz = (attrs.get("existenz_stichjahr") or {}).get("belegstufe")
            if existenz not in BELEGT:
                welt_ids.append(o["id"])
                bericht["feature_welt"] += 1
                bericht["bedingt"] += [f"{o['id']} → {k}" for k, v in attrs.items() if v.get("belegstufe") in BELEGT]
                kopiere(rel, welt)
                continue
        belegt, erfunden = teile(attrs)
        kopf = {k: v for k, v in o.items() if k not in ("attribute", "modell", "seed", "darstellung")}
        welt_extra = {k: o[k] for k in ("modell", "seed", "darstellung") if k in o}
        if not erfunden and not welt_extra:
            if d.art == "feature":
                bericht["feature_forschung"] += 1
            kopiere(rel, forschung)
            continue
        if d.art == "feature":
            if erfunden or welt_extra:
                bericht["feature_geteilt"] += 1
                texte = [v["text"].strip() for v in belegt.values() if str(v.get("text") or "").strip()]
                kopf["beschreibung"] = ("Belegter Kern, bei der Teilung (E-040) aus den Texten der belegten "
                                        "Attribute zusammengestellt: " + " ".join(texte)) if texte else o["name"]
            else:
                bericht["feature_forschung"] += 1
        schreibe(forschung / rel, {d.art: {**kopf, "attribute": belegt}})
        if erfunden or welt_extra:
            w = {k: v for k, v in o.items() if k != "attribute" and k not in welt_extra}
            if d.art == "person":
                bericht["person_welt"] += 1
            schreibe(welt / rel, {d.art: {**w, **welt_extra, "attribute": erfunden}})
    schreibe(forschung / "schema" / "ids_welt.yaml", {
        "beschreibung": "IDs, die bei der Teilung am 2026-12-12 (E-040) vollständig an das Welt-Repository "
                        "gingen, weil ihre Existenz im Stichjahr nicht belegt ist. Die Forschung vergibt sie "
                        "nicht neu. Wird ein solches Feature später belegt, übernimmt die Forschung es mit "
                        "derselben ID und streicht sie hier.",
        "ids": sorted(welt_ids)})
    print({k: (len(v) if isinstance(v, list) else v) for k, v in bericht.items()})
    print("bedingt belegt:", bericht["bedingt"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
