# Husum 1710 – Forschung

Quellen, Auswertung und belegte Fakten zur Stadt Husum im Jahr 1710. Grundlage für ein
begehbares 3D-Modell der Stadt.

Jede Aussage ist ein Attribut mit Belegstufe (`gesichert` oder `wahrscheinlich`), Quellen
mit Fundstelle, Autor (Mensch oder exakte KI-Modell-ID) und Prüfstatus. Ersetzte Werte
bleiben in der `historie`, Widersprüche zwischen Quellen in `widersprueche`. Das Projekt
folgt der London Charter und der Extended Matrix; Details in `CLAUDE.md` und
`docs/entscheidungen.md`.

## Drei Repositories

| Repository | Inhalt |
|---|---|
| **Forschung** (hier) | Quellenregister, Exzerpte, belegte Features, Personen, Statistiken, Georeferenzierung |
| [Welt](https://github.com/smichaelsen/husum-1710-welt) | ein mögliches, vollständiges Husum 1710: diese Forschung plus gekennzeichnete Erfindungen |
| [Spiel](https://github.com/smichaelsen/husum-1710-spiel) | Engine-Projekt (derzeit Unity-Prototyp) |

Die Welt bindet eine feste Version dieser Forschung ein (Release-Archiv eines Git-Tags)
und wechselt nur bewusst auf eine neue.

## Quelldateien

Scans, PDFs und Fotos der Quellen sind nicht im Repository, weil viele davon
urheberrechtlich geschützt sind. Das Register `quellen/quellen.yaml` nennt jede Quelle
mit Standort bzw. URL; `quellen/pruefsummen.sha256` hält die SHA-256 jeder verwendeten
Datei fest. Lokal liegen die Dateien in `workbench/quellen/` (gitignored).

## Werkzeuge

```sh
uv run tools/validate.py       # Schema und Regeln
uv run tools/report.py         # Belegstufen-Statistik
uv run tools/release.py vX.Y.Z # Release-Archiv zu einem Tag
```

## Lizenz

Code MIT, Daten und Texte CC BY 4.0; Einzelheiten und Ausnahmen in `LIZENZ.md`.
