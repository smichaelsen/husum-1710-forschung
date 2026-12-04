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


def dachdeckung_attr(deckung: str) -> dict:
    """Dachdeckung als eigenes Attribut (E-037). Ziegel ist nach Q0022 hergeleitet, alles andere erfunden."""
    if deckung != "ziegel":
        return attr(deckung, f"Dachdeckung: {deckung}.", "erfunden", "Aus der Darstellungsvorgabe des Haustyps.")
    a = attr("ziegel", "Ziegeldach.", "historisch_erfunden",
             "Herleitung nach E-037: Nach den Bränden 1540 und 1549 wurden laut Voss binnen vier Jahren „alle "
             "Strohdächer entfernt und Ziegeldächer an ihre Stelle gesetzt“ (Q0022, ohne Beleg an der Stelle). "
             "Das Reskript von 1754 setzt aber noch weiche Dächer voraus (siehe widersprueche). Für das einzelne "
             "Haus und das Stichjahr nicht belegt; bei kleinen Häusern ist Reet oder Stroh möglich.",
             [{**q("Q0022", "S. 6 (Scan 14)", "nach dem Brand 1549 „innerhalb 4 Jahren … alle Strohdächer entfernt und "
                   "Ziegeldächer an ihre Stelle gesetzt“"), "bezugszeit": "1549-1553"}])
    a["widersprueche"] = [{
        "quelle": "Q0008", "fundstelle": "S. 281 (Scan 309), nur OCR",
        "aussage": "Reskript 1754: wer es vermag, soll sein Gebäude „mit Dach Ziegeln“ belegen; neue Wohnungen und "
                   "Ställe nur mit Ziegeldach. Weiche Dächer gab es also 1754 noch.",
        "bewertung": "Voss' „alle“ ist übertrieben oder galt nur für die abgebrannte Kernstadt. Für giebelständige "
                     "Bürgerhäuser bleibt Ziegel plausibel, für Kleinhäuser ist es unsicherer. Gewählt: Ziegel nach "
                     "der Darstellungsvorgabe des Haustyps.",
        "autor": dict(KI)}, PETERSEN_STROH, MOMSEN_RESKRIPTE, KDSH_FEUERORDNUNG, VOSS_SODEN]
    return a


PETERSEN_STROH = {
    "quelle": "Q0026", "fundstelle": "S. 248 (n249), am Bild",
    "aussage": "1839 in den Hauptstraßen „auch reichlich viele sehr unansehnliche und schlechte Häuser, worunter "
               "selbst mit Stroh gedeckte“.",
    "bewertung": "Bezugszeit 1839, also lange nach dem Stichjahr; zeigt aber, dass es weiche Dächer in der Stadt "
                 "auch nach 1754 noch gab. Stützt den Zweifel an Voss' „alle“. Wert unverändert (Darstellungsvorgabe "
                 "des Haustyps).",
    "autor": dict(KI)}

MOMSEN_RESKRIPTE = {
    "quelle": "Q0028", "fundstelle": "S. 124, am Bild",
    "aussage": "„1754 und 1758 drangen königliche Reskripte darauf, daß in Husum möglichst alle Wohnhäuser mit "
               "Ziegeln gedeckt würden“ (LAS Abt. 10 Nr. 299); „1860 besaßen von den 1 418 Gebäuden und "
               "Nebengebäuden der Stadt nur noch 4 ein Strohdach.“",
    "bewertung": "Bestätigt das Reskript von 1754 aus Q0008 (dort nur OCR) aus einer unabhängigen Aktenstelle und "
                 "ergänzt ein zweites von 1758. Weiche Dächer gab es in der Stadt also um 1754 noch in nennenswerter "
                 "Zahl; ihr Anteil 1710 ist unbekannt. Wert unverändert (Darstellungsvorgabe des Haustyps), Zweifel "
                 "an Voss' „alle“ verstärkt.",
    "autor": dict(KI)}

KDSH_FEUERORDNUNG = {
    "quelle": "Q0029", "fundstelle": "S. 102–103 (PDF 109–110), am Bild",
    "aussage": "„Schwere Brände 1540 und 1549 veränderten das Stadtbild; 1550 wird durch herzogliche Feuerordnung für "
               "Husum das Strohdach verboten, stattdessen Lehmdeckung. Backstein-Brandmauer verdrängt den "
               "Fachwerkbau.“",
    "bewertung": "Bestätigt ein Strohdachverbot nach den Bränden, nennt als Ersatz aber „Lehmdeckung“, nicht Ziegel "
                 "wie Voss. Gemeint ist vielleicht ein mit Lehm verstrichenes Weichdach als Brandschutz; die "
                 "Feuerordnung selbst ist nicht zitiert und liegt nicht vor. Zusammen mit den Reskripten 1754/1758 "
                 "zeigt das, dass die Ziegeldeckung lange nicht durchgesetzt war. Wert unverändert "
                 "(Darstellungsvorgabe des Haustyps).",
    "autor": dict(KI)}

VOSS_SODEN = {
    "quelle": "Q0030", "fundstelle": "S. 85–87 (PDF 95–97), am Bild",
    "aussage": "Auf die Fennen des Gasthauses „kamen häufig die Besitzer der Strohdachhäuser hierher, um sich für ihre "
               "Dachfirst auf Gasthausgrund die nötigen Soden zu stechen.“ Mandat von Bürgermeister und Rat vom 29. "
               "April 1693 gegen die „Abstechung der Soden“ auf der Lämmerfenne, bei 10 Rthlr. Strafe.",
    "bewertung": "Nächster Hinweis auf weiche Dächer beim Stichjahr: Das Mandat von 1693 setzt so viel Sodenstechen "
                 "voraus, dass der Rat es verbieten musste. Dass die Soden für Strohdachfirste gebraucht wurden, ist "
                 "Voss' Erläuterung; das Mandat nennt nur das Sodenstechen. Wert unverändert (Darstellungsvorgabe des "
                 "Haustyps); der Zweifel an Voss' „alle Strohdächer entfernt“ (Q0022) wird stärker.",
    "autor": dict(KI)}


def r1(x: float) -> float:
    return round(x, 1)
