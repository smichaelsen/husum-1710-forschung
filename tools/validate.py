#!/usr/bin/env python3
"""Prüft alle Daten gegen die Schemata und die harten Regeln aus CLAUDE.md.

Aufruf:
    uv run tools/validate.py              # Arbeitskopie gegen HEAD
    uv run tools/validate.py --streng     # Warnungen zählen als Fehler
    uv run tools/validate.py --ohne-git   # ohne Vergleich mit dem Git-Stand
    uv run tools/validate.py --basis REF  # Historie-Vergleich gegen REF statt HEAD

Exit-Code 0 = keine Fehler, 1 = Fehler gefunden.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402
from common import DATEN, ROOT, AttributRef, Datei  # noqa: E402

ID_MUSTER = re.compile(r"^(GEB|STR|PLA|WAS|BRU|GEL|PER|STA)-\d{4,}$")
JAHR_IM_NAMEN = re.compile(r"(^|_)1\d{3}($|_)")
# Angaben, die nicht vom Stichjahr abhängen (E-036): Regel 9 prüft sie nicht.
ZEITLOS = {"name", "name_normiert", "lebensdaten", "bauzeit", "familie"}
GENERISCHE_KI_NAMEN = {"ki", "ai", "claude", "chatgpt", "gpt", "llm", "modell", "assistant"}
KI_MODELL_ID = re.compile(r"^[a-z][a-z0-9.\-]*\d[a-z0-9.\-]*$")
ZEITRAUM = re.compile(r"^\s*(\d{4})\s*(?:[-–]\s*(\d{4}))?\s*$")


@dataclass
class Befunde:
    fehler: list[tuple[str, str]] = field(default_factory=list)
    warnungen: list[tuple[str, str]] = field(default_factory=list)

    def f(self, ort: str, text: str) -> None:
        self.fehler.append((ort, text))

    def w(self, ort: str, text: str) -> None:
        self.warnungen.append((ort, text))


# ---------------------------------------------------------------------------
# Schemata
# ---------------------------------------------------------------------------


def lade_validatoren() -> dict[str, Draft202012Validator]:
    ressourcen = []
    schemata = {}
    for pfad in (DATEN / "schema").glob("*.schema.json"):
        inhalt = json.loads(pfad.read_text(encoding="utf-8"))
        ressourcen.append((inhalt["$id"], Resource.from_contents(inhalt)))
        schemata[pfad.name] = inhalt
    registry = Registry().with_resources(ressourcen)
    return {
        name.removesuffix(".schema.json"): Draft202012Validator(inhalt, registry=registry)
        for name, inhalt in schemata.items()
    }


def schema_pruefen(validator: Draft202012Validator, daten, ort: str, b: Befunde) -> bool:
    ok = True
    for err in sorted(validator.iter_errors(daten), key=lambda e: list(e.absolute_path)):
        pfad = "/".join(str(p) for p in err.absolute_path) or "(Wurzel)"
        b.f(ort, f"Schema: {pfad}: {err.message}")
        ok = False
    return ok


# ---------------------------------------------------------------------------
# Hilfen
# ---------------------------------------------------------------------------


def zeitraum(wert) -> tuple[int, int] | None:
    if isinstance(wert, int):
        return (wert, wert)
    if isinstance(wert, str):
        m = ZEITRAUM.match(wert)
        if m:
            von = int(m.group(1))
            return (von, int(m.group(2) or von))
    return None


def zahlen_in(wert, pfad: str = "") -> list[str]:
    """Pfade aller Zahlenwerte (ohne bool) in einem verschachtelten Wert."""
    if isinstance(wert, bool):
        return []
    if isinstance(wert, (int, float)):
        return [pfad or "wert"]
    if isinstance(wert, dict):
        return [p for k, v in wert.items() for p in zahlen_in(v, f"{pfad}.{k}" if pfad else str(k))]
    if isinstance(wert, list):
        return [p for i, v in enumerate(wert) for p in zahlen_in(v, f"{pfad}[{i}]")]
    return []


def hat_unsicherheitsschluessel(wert) -> bool:
    if isinstance(wert, dict):
        return any("unsicherheit" in str(k) or hat_unsicherheitsschluessel(v) for k, v in wert.items())
    if isinstance(wert, list):
        return any(hat_unsicherheitsschluessel(v) for v in wert)
    return False


def id_verweise(wert) -> list[str]:
    if isinstance(wert, str):
        return [wert] if ID_MUSTER.match(wert) else []
    if isinstance(wert, dict):
        return [i for v in wert.values() for i in id_verweise(v)]
    if isinstance(wert, list):
        return [i for v in wert for i in id_verweise(v)]
    return []


def kanonisch(obj) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


# ---------------------------------------------------------------------------
# Prüfungen
# ---------------------------------------------------------------------------


PRUEFSUMMEN = DATEN / "quellen" / "pruefsummen.sha256"


def welt_ids() -> set[str]:
    """IDs, die bei der Teilung an das Welt-Repository gingen (E-040)."""
    pfad = DATEN / "schema" / "ids_welt.yaml"
    return set((common.lade_yaml(pfad) or {}).get("ids", [])) if pfad.exists() else set()


def parse_pruefsummen(text: str) -> dict[str, str]:
    """Zeilen im Format von `shasum -a 256`: <sha256>  <pfad>."""
    ergebnis = {}
    for zeile in text.splitlines():
        if zeile.strip() and not zeile.startswith("#"):
            summe, pfad = zeile.split(None, 1)
            ergebnis[pfad.strip()] = summe
    return ergebnis


def lade_pruefsummen() -> dict[str, str]:
    return parse_pruefsummen(PRUEFSUMMEN.read_text(encoding="utf-8")) if PRUEFSUMMEN.exists() else {}


def sha256(pfad) -> str:
    h = hashlib.sha256()
    with open(pfad, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def pruefe_quellen(validatoren, b: Befunde, jahr: int) -> dict[str, dict]:
    ort = "quellen/quellen.yaml"
    try:
        daten = common.lade_quellen()
    except Exception as e:  # noqa: BLE001
        b.f(ort, f"nicht lesbar: {e}")
        return {}
    if not schema_pruefen(validatoren["quellen"], daten, ort, b):
        return {q["id"]: q for q in (daten or {}).get("quellen", []) if isinstance(q, dict) and "id" in q}

    pruefsummen = lade_pruefsummen()
    register: dict[str, dict] = {}
    for q in daten["quellen"]:
        qid = q["id"]
        if qid in register:
            b.f(ort, f"Quellen-ID {qid} doppelt vergeben")
        register[qid] = q
        if q.get("bezugszeit") is not None and zeitraum(q["bezugszeit"]) is None:
            b.w(ort, f"{qid}: bezugszeit {q['bezugszeit']!r} ist nicht maschinenlesbar (\"1651\" oder \"1648-1652\")")
        for datei in q.get("dateien", []):
            # Quelldateien liegen nur lokal in workbench/ (E-040). Fehlt eine, ist das kein
            # Fehler; ihre Prüfsumme muss aber im Register der Prüfsummen stehen (Regel 10).
            soll = pruefsummen.get(datei)
            if soll is None:
                b.f(ort, f"{qid}: Datei {datei} hat keine Prüfsumme in quellen/pruefsummen.sha256 (Regel 10)")
            elif (ROOT / datei).exists() and sha256(ROOT / datei) != soll:
                b.f(datei, "Originalquelle verändert: Prüfsumme weicht ab (Regel 10)")
        if q.get("exzerpt") and DATEN == ROOT and not (ROOT / q["exzerpt"]).exists():
            b.w(ort, f"{qid}: Exzerpt {q['exzerpt']} fehlt")
    return register


def pruefe_quellenrefs(refs, register, ort: str, b: Befunde, schluessel: str = "id") -> None:
    for ref in refs or []:
        qid = ref.get(schluessel)
        if qid not in register:
            b.f(ort, f"Quelle {qid} steht nicht in quellen/quellen.yaml (Regel 1)")
        if not str(ref.get("fundstelle", "")).strip():
            b.f(ort, f"Quelle {qid} ohne Fundstelle (Regel 3)")
        if not str(ref.get("aussage", "")).strip():
            b.f(ort, f"Quelle {qid} ohne Aussage (Regel 3)")


def pruefe_autor(autor: dict, ort: str, b: Befunde) -> None:
    if not isinstance(autor, dict) or not autor.get("name"):
        b.f(ort, "Autor fehlt (Regel 4)")
        return
    if autor.get("typ") == "ki":
        name = str(autor["name"]).strip()
        if name.lower() in GENERISCHE_KI_NAMEN or not KI_MODELL_ID.match(name):
            b.f(ort, f"KI-Autor {name!r} ist keine exakte Modell-ID wie 'claude-opus-5-5' (Regel 4)")


def pruefe_attribut(a: AttributRef, register, stufen: common.Belegstufen, jahr: int, b: Befunde) -> None:
    attr = a.attr
    ort = f"{a.datei.relpfad} → {a.name}"
    stufe = attr.get("belegstufe")
    quellen = attr.get("quellen") or []
    autor = attr.get("autor") or {}

    if JAHR_IM_NAMEN.search(a.name):
        b.f(ort, "Attributname enthält eine Jahreszahl; Feldnamen sind jahresneutral (z. B. existenz_stichjahr)")

    # Belegstufe aus zentraler Definition
    stufe_def = stufen.stufe(stufe) if stufe else None
    if stufe_def is None:
        b.f(ort, f"Belegstufe {stufe!r} ist nicht in schema/belegstufen.yaml definiert")
    else:
        if len(quellen) < stufe_def.get("min_quellen", 0):
            b.f(ort, f"'{stufe}' braucht mindestens {stufe_def['min_quellen']} Quelle(n)")

    pruefe_quellenrefs(quellen, register, ort, b)
    pruefe_autor(autor, ort, b)

    # Regel 2: KI ohne Quelle = Weltwissen → nur Erfindungsstufen
    if autor.get("typ") == "ki" and not quellen and stufe and stufe not in stufen.erfindungsstufen:
        b.f(ort, f"KI-Eintrag ohne Quelle mit Stufe '{stufe}'; Weltwissen ist höchstens "
                 f"{' oder '.join(stufen.erfindungsstufen)} (Regel 2)")

    # Regel 5: geprueft nur durch Menschen
    if attr.get("pruefstatus") == "geprueft":
        pruefer = attr.get("geprueft_von")
        if pruefer is not None:
            if pruefer.get("typ") != "mensch":
                b.f(ort, "geprueft_von muss ein Mensch sein (Regel 5)")
        elif autor.get("typ") != "mensch":
            b.f(ort, "KI-Eintrag mit pruefstatus geprueft ohne menschlichen Prüfer in geprueft_von (Regel 5)")
    elif attr.get("geprueft_von") is not None:
        b.w(ort, "geprueft_von gesetzt, aber pruefstatus ist nicht geprueft")

    # Regel 6: Zahlen ohne Quelle nur mit Unsicherheit
    zahlen = zahlen_in(attr.get("wert"))
    if a.datei.art != "statistik" and zahlen and not quellen:
        if "unsicherheit" not in attr and not hat_unsicherheitsschluessel(attr.get("wert")):
            b.f(ort, f"Zahlenwert(e) {', '.join(zahlen)} ohne Quelle und ohne Unsicherheit (Regel 6)")
        if stufe and stufe not in stufen.erfindungsstufen:
            b.f(ort, f"Zahlenwert(e) {', '.join(zahlen)} ohne Quelle, aber Stufe '{stufe}' (Regel 6)")

    # Regel 9: Bezugszeit der Quellen. Klammerregel (E-033): Belege davor und danach
    # genügen für 'gesichert'; ob sie dieselbe Aussage stützen, prüft der Mensch.
    # Ausgenommen (E-036): Angaben, die nicht vom Stichjahr abhängen (ZEITLOS), und alle Angaben
    # zu Personen, die im Stichjahr nicht nachweislich anwesend sind.
    anwesend = None
    if a.datei.art == "person":
        anwesend = ((a.datei.objekt.get("attribute") or {}).get("anwesend_stichjahr") or {}).get("wert")
    # Abwesenheit (anwesend_stichjahr false) folgt aus Ereignissen davor oder danach (Tod, Zuzug)
    # und wird ebenfalls nicht über die Bezugszeit geprüft.
    regel9 = a.name not in ZEITLOS and not (a.datei.art == "person" and anwesend is not True)
    if stufe == "gesichert" and quellen and regel9:
        zeiten = []
        for ref in quellen:
            q = register.get(ref.get("id"))
            z = zeitraum(ref["bezugszeit"]) if ref.get("bezugszeit") else (zeitraum(q.get("bezugszeit")) if q else None)
            if z is not None:
                zeiten.append(z)
        im_jahr = any(z[0] <= jahr <= z[1] for z in zeiten)
        klammer = any(z[1] < jahr for z in zeiten) and any(z[0] > jahr for z in zeiten)
        if not (im_jahr or klammer):
            b.w(ort, f"'gesichert', aber keine Quelle hat das Stichjahr {jahr} in ihrer bezugszeit und "
                     "keine Klammer aus Belegen davor und danach (E-033); ist die Kontinuität belegt? "
                     "Sonst höchstens 'wahrscheinlich' (Regel 9)")

    # Widersprüche, Alternativen, Historie
    for w in attr.get("widersprueche") or []:
        pruefe_quellenrefs([w], register, f"{ort} (widerspruch)", b, schluessel="quelle")
        if "autor" in w:
            pruefe_autor(w["autor"], f"{ort} (widerspruch)", b)
    for alt in attr.get("alternativen") or []:
        if alt.get("belegstufe") and stufen.stufe(alt["belegstufe"]) is None:
            b.f(f"{ort} (alternative)", f"Belegstufe {alt['belegstufe']!r} unbekannt")
        pruefe_quellenrefs(alt.get("quellen"), register, f"{ort} (alternative)", b)
        pruefe_autor(alt.get("autor"), f"{ort} (alternative)", b)
    for h in attr.get("historie") or []:
        if h.get("belegstufe") and stufen.stufe(h["belegstufe"]) is None:
            b.w(f"{ort} (historie)", f"Belegstufe {h['belegstufe']!r} ist nicht (mehr) definiert")
        pruefe_autor(h.get("autor"), f"{ort} (historie)", b)


def pruefe_datei(d: Datei, validatoren, register, stufen, jahr: int, haustyp_ids: set[str], b: Befunde) -> None:
    ort = d.relpfad
    if d.fehler:
        b.f(ort, d.fehler)
        return
    if not schema_pruefen(validatoren[d.art], d.daten, ort, b):
        return
    o = d.objekt
    eid = o["id"]

    if not Path(d.relpfad).name.startswith(eid):
        b.f(ort, f"Dateiname beginnt nicht mit der ID {eid}")
    rolle = common.rolle()
    if rolle == "forschung":
        # E-040: Erfundenes, Darstellung und Modellierung gehören ins Welt-Repository.
        for schluessel in ("modell", "seed", "darstellung"):
            if schluessel in o:
                b.f(ort, f"'{schluessel}' gehört ins Welt-Repository (E-040)")
        if d.art == "person" and o.get("art") == "generiert":
            b.f(ort, "generierte Personen gehören ins Welt-Repository (E-040)")
        if eid in welt_ids():
            b.f(ort, f"ID {eid} ist an das Welt-Repository abgegeben (schema/ids_welt.yaml) und wird nicht neu vergeben")
        for a in common.attribute(d):
            if a.attr.get("belegstufe") in stufen.erfindungsstufen:
                b.f(f"{ort} → {a.name}", f"Stufe '{a.attr['belegstufe']}' gehört ins Welt-Repository (E-040)")

    if d.art == "feature":
        verzeichnis = Path(d.relpfad).parts[1]
        praefix = common.FEATURE_VERZEICHNISSE[verzeichnis]
        if not eid.startswith(praefix + "-"):
            b.f(ort, f"ID {eid} passt nicht zum Verzeichnis features/{verzeichnis} (erwartet {praefix}-…)")
        attrs = o.get("attribute", {})
        if praefix == "GEB" and rolle != "forschung":
            modell = o.get("modell")
            if modell is None:
                b.f(ort, "Gebäude ohne 'modell' (landmarke | parametrisch)")
            elif modell == "parametrisch":
                if "haustyp" not in attrs:
                    b.f(ort, "parametrisches Gebäude ohne Attribut 'haustyp'")
                elif attrs["haustyp"].get("wert") not in haustyp_ids | {None}:
                    b.f(ort, f"Haustyp {attrs['haustyp'].get('wert')!r} fehlt in schema/haustypen.yaml")
        elif o.get("modell") is not None:
            b.w(ort, "'modell' ist nur für Gebäude vorgesehen")

    if d.art == "person":
        if o["art"] == "generiert" and "generator" not in o:
            b.f(ort, "generierte Person ohne Angaben im Feld 'generator' (Seed, Statistiken)")
        if o["art"] == "generiert":
            for name, attr in o.get("attribute", {}).items():
                if attr.get("belegstufe") == "gesichert":
                    b.w(f"{ort} → {name}", "generierte Person mit 'gesichert'; belegt ist nur die Verteilung")
        if "darstellung" in o:
            pruefe_autor(o["darstellung"].get("autor"), f"{ort} → darstellung", b)

    if d.art == "statistik":
        bj = o.get("bezugsjahr")
        stufe = o.get("belegstufe")
        if bj is not None and bj != jahr and stufe and stufen.besser_als(stufe, "wahrscheinlich"):
            b.f(ort, f"bezugsjahr {bj} ≠ Stichjahr {jahr}: höchstens 'wahrscheinlich'")

    for a in common.attribute(d):
        pruefe_attribut(a, register, stufen, jahr, b)


def pruefe_verweise(dateien: list[Datei], register, b: Befunde) -> None:
    bekannte = {d.id for d in dateien if d.id}
    gesehen: dict[str, str] = {}
    for qid in register:
        gesehen[qid] = "quellen/quellen.yaml"
    for d in dateien:
        if not d.id:
            continue
        if d.id in gesehen:
            b.f(d.relpfad, f"ID {d.id} ist doppelt vergeben (auch in {gesehen[d.id]})")
        gesehen[d.id] = d.relpfad

    for d in dateien:
        for a in common.attribute(d):
            werte = [a.attr.get("wert")] + [alt.get("wert") for alt in a.attr.get("alternativen") or []]
            for v in werte:
                for ziel in id_verweise(v):
                    if ziel not in bekannte:
                        b.f(f"{d.relpfad} → {a.name}", f"Verweis auf unbekannte ID {ziel}")
        o = d.objekt
        for sid in (o.get("generator") or {}).get("statistiken", []) + o.get("hochrechnung_von", []):
            if sid not in bekannte:
                b.f(d.relpfad, f"Verweis auf unbekannte Statistik {sid}")


def pruefe_git(basis: str, dateien: list[Datei], b: Befunde, gesamt: list[Datei] | None = None) -> None:
    """Regeln 7 und 10: Historie bleibt erhalten, Originalquellen bleiben unverändert.

    `dateien` sind die Dateien des Repositorys selbst. `gesamt` ist im Welt-Repository die
    zusammengeführte Welt: Was dort weiter vorhanden ist, gilt nicht als gelöscht (E-040)."""
    if common.git("rev-parse", "--git-dir").returncode != 0:
        b.w("git", "kein Git-Repository; Historie- und Originalprüfung übersprungen")
        return
    if not common.git_ref_existiert(basis):
        return  # erster Commit: nichts zu vergleichen

    # Regel 10: Prüfsummen dürfen hinzukommen, aber nicht wegfallen oder sich ändern.
    pfad = "quellen/pruefsummen.sha256"
    alt = common.git("show", f"{basis}:{pfad}")
    if alt.returncode == 0 and DATEN == ROOT:
        jetzt = lade_pruefsummen()
        for datei, summe in parse_pruefsummen(alt.stdout).items():
            if jetzt.get(datei) != summe:
                b.f(pfad, f"Prüfsumme von {datei} entfernt oder geändert; Originalquellen sind unveränderlich (Regel 10)")

    # Regel 7
    stufen = common.lade_belegstufen()
    abgegeben = welt_ids() if common.rolle() == "forschung" else set()
    weiter = {d.id: d for d in (gesamt or []) if d.id}
    alt = {d.id: d for d in common.lade_entitaeten(basis) if d.id}
    neu = {d.id: d for d in dateien if d.id}
    for eid, d_alt in alt.items():
        if eid not in neu and (eid in abgegeben or eid in weiter):
            continue  # an das andere Repository abgegeben (E-040)
        if eid not in neu:
            b.f(d_alt.relpfad, f"{eid} ist gegenüber {basis} verschwunden; Features werden nicht gelöscht, "
                               "sondern z. B. über existenz_stichjahr: false ausgeschlossen (Regel 7)")
            continue
        alt_attrs = {a.name: a.attr for a in common.attribute(d_alt)}
        neu_attrs = {a.name: a.attr for a in common.attribute(neu[eid])}
        for name, a_alt in alt_attrs.items():
            ort = f"{neu[eid].relpfad} → {name}"
            if name not in neu_attrs:
                if common.rolle() == "forschung" and a_alt.get("belegstufe") in stufen.erfindungsstufen:
                    continue  # Erfundenes ins Welt-Repository verschoben (E-040)
                if eid in weiter and name in {a.name for a in common.attribute(weiter[eid])}:
                    continue  # steht weiter in der zusammengeführten Welt (aus der Forschung)
                b.f(ort, f"Attribut gegenüber {basis} entfernt (Regel 7)")
                continue
            a_neu = neu_attrs[name]
            h_neu = [kanonisch(h) for h in a_neu.get("historie") or []]
            for h in a_alt.get("historie") or []:
                if kanonisch(h) not in h_neu:
                    b.f(ort, f"Historieneintrag vom {h.get('ersetzt_am')} wurde gelöscht oder verändert (Regel 7)")
            gewachsen = len(h_neu) > len(a_alt.get("historie") or [])
            if kanonisch(a_alt.get("wert")) != kanonisch(a_neu.get("wert")) and not gewachsen:
                b.f(ort, "Wert geändert, ohne den alten Wert in die historie zu verschieben (Regel 7)")
            elif a_alt.get("belegstufe") != a_neu.get("belegstufe") and not gewachsen:
                b.w(ort, f"Belegstufe {a_alt.get('belegstufe')} → {a_neu.get('belegstufe')} ohne Historieneintrag")


# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--streng", action="store_true", help="Warnungen als Fehler werten")
    parser.add_argument("--ohne-git", action="store_true", help="keinen Vergleich mit dem Git-Stand")
    parser.add_argument("--basis", default="HEAD", help="Git-Stand für den Historie-Vergleich (Standard: HEAD)")
    args = parser.parse_args()

    b = Befunde()
    jahr = common.stichjahr()
    stufen = common.lade_belegstufen()
    validatoren = lade_validatoren()
    haustyp_ids = {h["id"] for h in common.lade_yaml(DATEN / "schema" / "haustypen.yaml")["haustypen"]}

    register = pruefe_quellen(validatoren, b, jahr)
    dateien = common.lade_entitaeten()
    for d in dateien:
        pruefe_datei(d, validatoren, register, stufen, jahr, haustyp_ids, b)
    pruefe_verweise(dateien, register, b)
    if not args.ohne_git:
        if DATEN == ROOT:
            pruefe_git(args.basis, dateien, b)
        else:
            pruefe_git(args.basis, common.lade_entitaeten(wurzel=ROOT), b, gesamt=dateien)

    for ort, text in b.fehler:
        print(f"FEHLER   {ort}: {text}")
    for ort, text in b.warnungen:
        print(f"WARNUNG  {ort}: {text}")

    n_attr = sum(1 for d in dateien for _ in common.attribute(d))
    print(
        f"\n{len(dateien)} Dateien, {n_attr} Attribute, {len(register)} Quellen geprüft "
        f"(Stichjahr {jahr}, Skala {stufen.skala}): "
        f"{len(b.fehler)} Fehler, {len(b.warnungen)} Warnungen."
    )
    if b.fehler or (args.streng and b.warnungen):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
