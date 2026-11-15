# Changelog

Neueste Einträge oben. Pro eingearbeiteter Quelle ein Eintrag mit
Vorher/Nachher-Statistik (`uv run tools/report.py --vergleich <commit-vorher>`).

## 2026-11-15 – Erster Low-Fi-Unity-Build

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- **[Q0001] [Q0002] registriert** (Freigabe Projektleitung): Mejer, Grundriss Husum
  1651 (Internetfund, nicht kuratiert) und ein OSM-Auszug um den Markt (heutiger
  Zustand). Für beide gibt es Exzerpte. Q0001 ist noch nicht in die Features
  eingearbeitet.
- **[Q0002] Low-Fi-Geometrie:**
  - GEB-0001: Referenzpunkt gesetzt, neues Attribut `abmessungen` (Darstellungsmaße, erfunden).
  - STR-0001, -0002, -0003, -0004, -0007, -0010: Verlauf aus OSM, Breite.
  - PLA-0001: Fläche aus OSM.
  - GEB-0007 bis GEB-0076: 70 Platzhalterhäuser.
  - Alte Werte stehen in `historie`.
- **Werkzeuge:** `tools/geo.py`, `tools/platzhalter_aus_osm.py`, `tools/export_unity.py`,
  `tools/build_unity.sh`.
- **Unity-Projekt** (Unity 6000.0.85f2): erzeugte Szene, generische Figur mit
  Third-Person-Steuerung, Belegstufen-Modus, Info-Anzeige, Selbsttest.
- Entscheidungen E-014 bis E-018.

Belegstufen (`report.py --vergleich 1915016`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 0 (0 %) | 0 (0 %) | +0 |
| `wahrscheinlich` | 0 (0 %) | 0 (0 %) | +0 |
| `historisch_erfunden` | 10 (12 %) | 16 (2 %) | +6 |
| `erfunden` | 70 (88 %) | 631 (98 %) | +561 |
| **gesamt** | 80 | 647 | +567 |
| gewichtet | 0,04 | 0,01 | −0,03 |

## 2026-11-15 – Phase 1: Grundgerüst

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- Repository-Struktur, `projekt.yaml` (Stichjahr vorläufig 1700, offen).
- Schemata: `attribut`, `feature`, `person`, `statistik`, `quellen`;
  `belegstufen.yaml` (vierstufig, vorläufig), `haustypen.yaml`.
- `tools/validate.py` mit Prüfungen zu Schema und harten Regeln, dazu ein
  Pre-Commit-Hook.
- `tools/report.py` mit Anteilen insgesamt, pro Art, pro Feature-Typ und pro
  Attribut, Lücken und Vorher/Nachher-Vergleich.
- GEB-0001 Marienkirche aus der Beispieldatei übernommen.
- Featureliste aus dem KI-Weltwissen: 26 weitere Features (5 Gebäude, 10 Straßen,
  1 Platz, 6 Gewässer und Wasserbauten, 1 Brücke, 3 Gelände).
- Quellenregister leer, keine Personen, keine Statistiken.
- Vorgelegte Entscheidungen E-001 bis E-013, offene Fragen, Quellenvorschläge V-001 bis V-011.

Stand der Belegstufen:

| Belegstufe | vorher | nachher |
|---|---|---|
| `gesichert` | 0 | 0 (0 %) |
| `wahrscheinlich` | 0 | 0 (0 %) |
| `historisch_erfunden` | 0 | 10 (12 %) |
| `erfunden` | 0 | 70 (88 %) |
| **gesamt** | 0 | 80 |
| gewichtet | – | 0,04 |
