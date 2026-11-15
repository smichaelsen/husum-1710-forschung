# Changelog

Neueste Einträge oben. Pro eingearbeiteter Quelle ein Eintrag mit
Vorher/Nachher-Statistik (`uv run tools/report.py --vergleich <commit-vorher>`).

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
