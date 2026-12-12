#!/usr/bin/env python3
"""Baut das Release-Archiv der Forschung zu einem Git-Tag (E-040).

Inhalt: Lizenzdateien, projekt.yaml, schema/, quellen/ (Register, Prüfsummen, Exzerpte), features/,
personen/, statistik/ und die gemeinsamen Werkzeuge (common, geo, feature_io, validate,
report), dazu MANIFEST.yaml mit SHA-256 je Datei und der Änderungsliste gegenüber dem
vorigen Tag. Quelldateien (workbench/) sind nie enthalten.

Ablauf:  git tag -a v0.2.0 -m "…"
         uv run tools/release.py v0.2.0            → dist/husum-1710-forschung-v0.2.0.tar.gz
         gh release create v0.2.0 dist/husum-1710-forschung-v0.2.0.tar.gz --notes-file dist/…-notizen.md
"""

from __future__ import annotations

import argparse
import hashlib
import io
import subprocess
import sys
import tarfile
from datetime import date
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
from common import ROOT  # noqa: E402

NAME = "husum-1710-forschung"
INHALT = ("LICENSE", "LICENSE-DATEN.txt", "LIZENZ.md", "projekt.yaml", "schema/", "quellen/quellen.yaml", "quellen/pruefsummen.sha256", "quellen/exzerpte/",
          "features/", "personen/", "statistik/", "tools/common.py", "tools/geo.py", "tools/feature_io.py",
          "tools/validate.py", "tools/report.py")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def aenderungen(vorher: str | None, tag: str) -> dict:
    if vorher is None:
        return {"vorher": None, "hinweis": "erstes Release"}
    alt = {d.id: d for d in common.lade_entitaeten(vorher) if d.id}
    neu = {d.id: d for d in common.lade_entitaeten(tag) if d.id}
    geaendert = {}
    for eid in sorted(set(alt) & set(neu)):
        a = {x.name: x.attr for x in common.attribute(alt[eid])}
        n = {x.name: x.attr for x in common.attribute(neu[eid])}
        liste = []
        for name in sorted(set(a) | set(n)):
            if name not in a:
                liste.append({"attribut": name, "art": "neu", "belegstufe": n[name].get("belegstufe")})
            elif name not in n:
                liste.append({"attribut": name, "art": "entfernt"})
            else:
                wert = a[name].get("wert") != n[name].get("wert")
                stufe = a[name].get("belegstufe") != n[name].get("belegstufe")
                if wert or stufe:
                    eintrag = {"attribut": name, "art": "geaendert", "wert_geaendert": wert}
                    if stufe:
                        eintrag["belegstufe"] = [a[name].get("belegstufe"), n[name].get("belegstufe")]
                    liste.append(eintrag)
        if liste:
            geaendert[eid] = liste
    return {"vorher": vorher, "neu": sorted(set(neu) - set(alt)), "entfernt": sorted(set(alt) - set(neu)),
            "geaendert": geaendert}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tag")
    ap.add_argument("--vorher", help="voriger Tag (Standard: der letzte Tag vor diesem)")
    args = ap.parse_args()
    git("rev-parse", "--verify", f"{args.tag}^{{commit}}")
    vorher = args.vorher
    if vorher is None:
        r = subprocess.run(["git", "describe", "--tags", "--abbrev=0", f"{args.tag}^"], cwd=ROOT,
                           capture_output=True, text=True)
        vorher = r.stdout.strip() or None

    roh = subprocess.run(["git", "archive", "--format=tar", args.tag, *INHALT], cwd=ROOT,
                         capture_output=True, check=True).stdout
    praefix = f"{NAME}-{args.tag}"
    ziel = ROOT / "dist" / f"{praefix}.tar.gz"
    ziel.parent.mkdir(exist_ok=True)
    dateien, summen = [], {}
    with tarfile.open(fileobj=io.BytesIO(roh)) as quelle:
        for m in quelle.getmembers():
            if m.isfile():
                inhalt = quelle.extractfile(m).read()
                dateien.append((m.name, inhalt))
                summen[m.name] = hashlib.sha256(inhalt).hexdigest()
    projekt = common.lade_yaml_text(git("show", f"{args.tag}:projekt.yaml"))
    manifest = {
        "name": NAME, "version": args.tag, "commit": git("rev-parse", f"{args.tag}^{{commit}}").strip(),
        "erstellt_am": date.today().isoformat(), "stichjahr": projekt["stichjahr"],
        "belegstufen_skala": projekt["belegstufen"]["skala"],
        "aenderungen": aenderungen(vorher, args.tag), "dateien": summen,
    }
    dateien.append(("MANIFEST.yaml", yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True).encode()))
    with tarfile.open(ziel, "w:gz") as tar:
        for name, inhalt in sorted(dateien):
            info = tarfile.TarInfo(f"{praefix}/{name}")
            info.size, info.mtime, info.mode = len(inhalt), 0, 0o644
            tar.addfile(info, io.BytesIO(inhalt))
    summe = hashlib.sha256(ziel.read_bytes()).hexdigest()
    a = manifest["aenderungen"]
    notizen = ziel.with_name(f"{praefix}-notizen.md")
    notizen.write_text(
        f"Release {args.tag} der Forschung (Stichjahr {projekt['stichjahr']}).\n\n"
        + (f"Gegenüber {vorher}: {len(a['neu'])} neue, {len(a['entfernt'])} entfernte, "
           f"{len(a['geaendert'])} geänderte Entitäten (Einzelheiten in MANIFEST.yaml).\n\n" if vorher else "Erstes Release.\n\n")
        + f"Archiv: `{ziel.name}`, SHA-256 `{summe}`\n", encoding="utf-8")
    print(f"{ziel.relative_to(ROOT)}  ({len(dateien)} Dateien)\nSHA-256 {summe}\nNotizen: {notizen.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
