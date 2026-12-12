"""Gemeinsame Hilfsfunktionen für validate.py, report.py und spätere Werkzeuge.

Alle Werkzeuge lesen Stichjahr und Belegstufen ausschließlich über diese Funktionen,
damit beides nur an einer Stelle definiert ist (projekt.yaml, schema/belegstufen.yaml).
"""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

import yaml

ROOT = Path(__file__).resolve().parent.parent
# Datenwurzel: standardmäßig das Repository selbst. Das Welt-Repository setzt HUSUM_DATEN auf
# die zusammengeführte Welt (build/welt), um dieselben Werkzeuge darauf anzuwenden (E-040).


def _datenwurzel() -> Path:
    if os.environ.get("HUSUM_DATEN"):
        return Path(os.environ["HUSUM_DATEN"]).resolve()
    projekt = ROOT / "projekt.yaml"
    if projekt.exists() and (ROOT / "build" / "welt" / "projekt.yaml").exists():
        if (yaml.safe_load(projekt.read_text(encoding="utf-8")) or {}).get("repository", {}).get("rolle") == "welt":
            return ROOT / "build" / "welt"   # zusammengeführte Welt (tools/zusammenfuehren.py)
    return ROOT


DATEN = _datenwurzel()

# Verzeichnis unter /features → ID-Präfix
FEATURE_VERZEICHNISSE = {
    "gebaeude": "GEB",
    "strassen": "STR",
    "plaetze": "PLA",
    "wasser": "WAS",
    "bruecken": "BRU",
    "gelaende": "GEL",
}

ENTITAETSARTEN = ("feature", "person", "statistik")


class _Loader(yaml.SafeLoader):
    """SafeLoader, der Datumsangaben als String belässt (für JSON-Schema)."""


_Loader.yaml_implicit_resolvers = {
    schluessel: [(tag, rx) for tag, rx in liste if tag != "tag:yaml.org,2002:timestamp"]
    for schluessel, liste in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def lade_yaml_text(text: str) -> Any:
    return yaml.load(text, Loader=_Loader)


def lade_yaml(pfad: Path) -> Any:
    return lade_yaml_text(pfad.read_text(encoding="utf-8"))


def lade_projekt() -> dict:
    return lade_yaml(DATEN / "projekt.yaml")


def rolle() -> str:
    """Rolle des Repositorys (E-040): forschung, welt oder gesamt (vor der Teilung)."""
    return lade_projekt().get("repository", {}).get("rolle", "gesamt")


def stichjahr() -> int:
    return int(lade_projekt()["stichjahr"])


@dataclass(frozen=True)
class Belegstufen:
    skala: str
    stufen: list[dict]
    obergrenzen: dict
    erfindungsstufen: list[str]

    @property
    def ids(self) -> list[str]:
        return [s["id"] for s in sorted(self.stufen, key=lambda s: s["rang"])]

    def stufe(self, stufen_id: str) -> dict | None:
        return next((s for s in self.stufen if s["id"] == stufen_id), None)

    def rang(self, stufen_id: str) -> int | None:
        s = self.stufe(stufen_id)
        return s["rang"] if s else None

    def besser_als(self, a: str, b: str) -> bool:
        """True, wenn Stufe a besser belegt ist als Stufe b."""
        ra, rb = self.rang(a), self.rang(b)
        return ra is not None and rb is not None and ra < rb


def lade_belegstufen() -> Belegstufen:
    projekt = lade_projekt()
    pfad = DATEN / projekt.get("belegstufen", {}).get("datei", "schema/belegstufen.yaml")
    daten = lade_yaml(pfad)
    return Belegstufen(
        skala=daten["skala"],
        stufen=daten["stufen"],
        obergrenzen=daten.get("obergrenzen", {}),
        erfindungsstufen=daten.get("erfindungsstufen", []),
    )


# ---------------------------------------------------------------------------
# Dateizugriff: Arbeitskopie oder ein Git-Stand
# ---------------------------------------------------------------------------


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def git_ref_existiert(ref: str) -> bool:
    return git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}").returncode == 0


def entitaetsart(relpfad: str) -> str | None:
    teile = Path(relpfad).parts
    if Path(relpfad).suffix not in (".yaml", ".yml"):
        return None
    if len(teile) == 3 and teile[0] == "features" and teile[1] in FEATURE_VERZEICHNISSE:
        return "feature"
    if len(teile) == 2 and teile[0] == "personen":
        return "person"
    if len(teile) == 2 and teile[0] == "statistik":
        return "statistik"
    return None


@dataclass
class Datei:
    relpfad: str
    art: str            # feature | person | statistik
    daten: Any | None   # None bei YAML-Fehler
    fehler: str | None = None

    @property
    def objekt(self) -> dict:
        if isinstance(self.daten, dict) and isinstance(self.daten.get(self.art), dict):
            return self.daten[self.art]
        return {}

    @property
    def id(self) -> str | None:
        return self.objekt.get("id")


def _parse(relpfad: str, art: str, text: str) -> Datei:
    try:
        return Datei(relpfad, art, lade_yaml_text(text))
    except yaml.YAMLError as e:
        return Datei(relpfad, art, None, f"YAML-Fehler: {e}")


def lade_entitaeten(ref: str | None = None, wurzel: Path | None = None) -> list[Datei]:
    """Alle Feature-, Personen- und Statistikdateien: aus einem Verzeichnis (Standard: DATEN)
    oder aus Git-Stand `ref` des Repositorys."""
    dateien: list[Datei] = []
    if ref is None:
        wurzel = wurzel or DATEN
        kandidaten = sorted(
            [*wurzel.glob("features/*/*.y*ml"), *wurzel.glob("personen/*.y*ml"), *wurzel.glob("statistik/*.y*ml")]
        )
        for pfad in kandidaten:
            rel = pfad.relative_to(wurzel).as_posix()
            art = entitaetsart(rel)
            if art:
                dateien.append(_parse(rel, art, pfad.read_text(encoding="utf-8")))
        return dateien

    liste = git("ls-tree", "-r", "--name-only", ref)
    for rel in sorted(liste.stdout.splitlines()):
        art = entitaetsart(rel)
        if art:
            inhalt = git("show", f"{ref}:{rel}")
            dateien.append(_parse(rel, art, inhalt.stdout))
    return dateien


def lade_quellen(ref: str | None = None) -> Any:
    if ref is None:
        return lade_yaml(DATEN / "quellen" / "quellen.yaml")
    inhalt = git("show", f"{ref}:quellen/quellen.yaml")
    return lade_yaml_text(inhalt.stdout) if inhalt.returncode == 0 else {"quellen": []}


# ---------------------------------------------------------------------------
# Attribute einheitlich durchlaufen
# ---------------------------------------------------------------------------


@dataclass
class AttributRef:
    datei: Datei
    name: str
    attr: dict

    @property
    def entitaet_id(self) -> str | None:
        return self.datei.id

    @property
    def entitaet_typ(self) -> str:
        """Feature-Typ (kirche, strasse …), bei Personen die Art, bei Statistik 'statistik'."""
        o = self.datei.objekt
        if self.datei.art == "feature":
            return str(o.get("typ", "?"))
        if self.datei.art == "person":
            return f"person_{o.get('art', '?')}"
        return "statistik"


def attribute(datei: Datei) -> Iterator[AttributRef]:
    o = datei.objekt
    if datei.art in ("feature", "person"):
        for name, attr in (o.get("attribute") or {}).items():
            if isinstance(attr, dict):
                yield AttributRef(datei, name, attr)
    elif datei.art == "statistik" and o:
        # Eine Statistik ist ein einziger belegter Wert.
        yield AttributRef(datei, "wert", o)
