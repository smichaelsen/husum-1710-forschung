#!/usr/bin/env python3
"""Führt die eingebundene Forschungsversion und die Erfindungen der Welt zusammen (E-040).

Eingaben:  vendor/forschung/   (Release-Archiv der Forschung, siehe forschung.lock)
           features/, personen/, statistik/ dieses Repositorys (nur Erfundenes)
Ausgabe:   build/welt/          vollständige Welt im Format der Forschung, dazu
           build/welt/herkunft.yaml (welches Attribut aus welchem Repository stammt)

Regeln:
- Belegte Werte haben Vorrang. Ein Attribut, das in beiden Repositorys steht, ist ein Konflikt:
  Der Forschungswert gilt, der Welt-Wert muss bewusst migriert werden (Fehler).
- Zu einem Forschungs-Feature darf die Welt nur Erfundenes beitragen (historisch_erfunden,
  erfunden) sowie modell, seed, darstellung und eine eigene Beschreibung.
- Kopfdaten (typ, name) kommen aus der Forschung; Abweichungen werden gemeldet.

Aufruf:  uv run tools/zusammenfuehren.py
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import yaml

WURZEL = Path(__file__).resolve().parent.parent
FORSCHUNG = WURZEL / "vendor" / "forschung"
ZIEL = WURZEL / "build" / "welt"
BELEGT = ("gesichert", "wahrscheinlich")
WELT_SCHLUESSEL = ("modell", "seed", "darstellung", "beschreibung")
ARTEN = {"features": "feature", "personen": "person", "statistik": "statistik"}


def lade(pfad: Path):
    return yaml.safe_load(pfad.read_text(encoding="utf-8"))


def entitaeten(wurzel: Path) -> dict[str, tuple[str, Path, dict]]:
    """ID → (art, relativer Pfad, Objekt)."""
    ergebnis = {}
    for muster, art in (("features/*/*.yaml", "feature"), ("personen/*.yaml", "person"), ("statistik/*.yaml", "statistik")):
        for pfad in sorted(wurzel.glob(muster)):
            o = lade(pfad)[art]
            ergebnis[o["id"]] = (art, pfad.relative_to(wurzel), o)
    return ergebnis


def main() -> int:
    if not (FORSCHUNG / "MANIFEST.yaml").exists():
        print("vendor/forschung fehlt: zuerst uv run tools/forschung_holen.py")
        return 1
    manifest = lade(FORSCHUNG / "MANIFEST.yaml")
    projekt_welt = lade(WURZEL / "projekt.yaml")
    projekt = lade(FORSCHUNG / "projekt.yaml")
    fehler, hinweise = [], []
    for k, v in projekt_welt.items():
        if k in projekt and k not in ("projekt", "repository") and projekt[k] != v:
            fehler.append(f"projekt.yaml: '{k}' weicht von der Forschung ab; die Forschung ist maßgeblich")
    projekt.update({k: v for k, v in projekt_welt.items() if k not in projekt or k in ("projekt", "repository")})

    if ZIEL.exists():
        shutil.rmtree(ZIEL)
    for teil in ("schema", "quellen"):
        shutil.copytree(FORSCHUNG / teil, ZIEL / teil)
    (ZIEL / "projekt.yaml").write_text(yaml.safe_dump(projekt, sort_keys=False, allow_unicode=True), encoding="utf-8")

    forschung, welt = entitaeten(FORSCHUNG), entitaeten(WURZEL)
    herkunft = {}
    for eid in sorted(set(forschung) | set(welt)):
        f, w = forschung.get(eid), welt.get(eid)
        if f and w:
            art, rel, of = f
            _, rel_w, ow = w
            if rel != rel_w:
                fehler.append(f"{eid}: Pfad {rel_w} in der Welt, {rel} in der Forschung")
            for k in ("typ", "name", "art"):
                if k in ow and ow[k] != of.get(k):
                    hinweise.append(f"{eid}: {k} {ow[k]!r} (Welt) ≠ {of.get(k)!r} (Forschung); Forschung gilt")
            obj = dict(of)
            for k in WELT_SCHLUESSEL:
                if k in ow:
                    obj[k] = ow[k]
            attrs = dict(of.get("attribute") or {})
            for name, a in (ow.get("attribute") or {}).items():
                if name in attrs:
                    fehler.append(f"{eid} → {name}: steht in Forschung und Welt; Welt-Wert migrieren (E-040)")
                    continue
                if a.get("belegstufe") in BELEGT:
                    fehler.append(f"{eid} → {name}: Stufe '{a.get('belegstufe')}' gehört in die Forschung")
                attrs[name] = a
            # Reihenfolge wie in der Welt-Datei, wo möglich (stabile Ausgabe)
            reihenfolge = list(ow.get("attribute") or {}) + [n for n in of.get("attribute") or {} if n not in (ow.get("attribute") or {})]
            obj["attribute"] = {n: attrs[n] for n in reihenfolge if n in attrs}
            herkunft[eid] = {"forschung": sorted(of.get("attribute") or {}), "welt": sorted(ow.get("attribute") or {})}
        else:
            art, rel, obj = f or w
            herkunft[eid] = {"forschung" if f else "welt": sorted(obj.get("attribute") or {}) if art != "statistik" else ["wert"]}
        ziel = ZIEL / rel
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(yaml.safe_dump({art: obj}, sort_keys=False, allow_unicode=True, width=100), encoding="utf-8")

    (ZIEL / "herkunft.yaml").write_text(yaml.safe_dump(
        {"forschung_version": manifest.get("version"), "entitaeten": herkunft}, sort_keys=False, allow_unicode=True),
        encoding="utf-8")
    for h in hinweise:
        print(f"HINWEIS  {h}")
    for f_ in fehler:
        print(f"FEHLER   {f_}")
    print(f"Welt aus Forschung {manifest.get('version')} und {len(welt)} eigenen Dateien → "
          f"{ZIEL.relative_to(WURZEL)} ({len(herkunft)} Entitäten), {len(fehler)} Fehler")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
