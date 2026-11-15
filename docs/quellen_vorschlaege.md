# Quellenvorschläge

Mögliche Quellen, die **noch nicht** in `quellen/quellen.yaml` stehen. Die
Projektleitung entscheidet, ob sie beschafft und registriert werden. Erst danach
bekommen sie eine ID (Regel 1).

Wichtig: Die Hinweise unten stammen aus dem KI-Weltwissen (claude-opus-5-5,
2026-11-15). Ob es die Quellen gibt, welchen Titel sie genau haben, wo sie liegen und
ob sie Husum zeigen, ist **ungeprüft**.

| # | Hinweis | Erwarteter Nutzen | Herkunft des Hinweises | Status |
|---|---|---|---|---|
| V-001 | Johann Melchior Krafft: Husumer Kirchen- und Schulhistorie, 1723 | Marienkirche, Lateinschule, Geistliche und Lehrer | CLAUDE.md | offen |
| V-002 | Caspar Danckwerth / Johannes Mejer: *Newe Landesbeschreibung der zwey Hertzogthümer Schleswich und Holstein*, 1652, mit Karten Mejers (Amt Husum, ggf. Stadtplan oder -ansicht) | Stadtgrundriss und Umland um 1650; Bezugszeit vor dem Stichjahr (Regel 9) | KI-Weltwissen | offen |
| V-003 | Braun & Hogenberg: *Civitates Orbis Terrarum* (spätes 16. Jh.), möglicherweise mit einer Ansicht von Husum | Silhouette, Kirche, Schloss; Bezugszeit deutlich vor dem Stichjahr | KI-Weltwissen, Aufnahme Husums ungeprüft | offen |
| V-004 | Kirchenbücher St. Marien Husum (Taufen, Trauungen, Bestattungen), vermutlich im Kirchenkreisarchiv Nordfriesland | belegte Personen, Familien, Berufe, Namen der Region | KI-Weltwissen | offen |
| V-005 | Bestände zum Amt Husum und zur Stadt Husum im Landesarchiv Schleswig-Holstein (Schleswig) | Amtsrechnungen, Steuerlisten, Bauakten zum Schloss | KI-Weltwissen | offen |
| V-006 | Stadtarchiv Husum (Bürgerbuch, Ratsprotokolle, Steuerlisten, Bauakten) | Bürger, Gewerbe, Häuser, Rathaus | KI-Weltwissen | offen |
| V-007 | Volkszählungen der Herzogtümer, ältestes erreichbares Jahr (1769 Teilgebiete?, 1803), vermutlich im dänischen Reichsarchiv | Einwohnerzahl, Haushalte, Berufsstruktur, jedoch Bezugszeit lange nach dem Stichjahr | KI-Weltwissen | offen |
| V-008 | Älteste Katasterkarte bzw. Urkataster von Husum (19. Jh.) | Parzellen der Innenstadt als `wahrscheinlich` | CLAUDE.md (Haustypen) | offen |
| V-009 | Peter Sax (17. Jh.), Schriften zur Geschichte Nordfrieslands | Beschreibungen von Stadt und Umland vor dem Stichjahr | KI-Weltwissen | offen |
| V-010 | Bestände des Nordfriesland Museums / Nissenhaus Husum (Ansichten, Pläne, Modelle) | Stadtansichten, Schloss, Hafen | KI-Weltwissen | offen |
| V-011 | Apollonio et al., Heritage 2024, 7(8), 209 | Methode (Unsicherheitsskala), keine Quelle zur Stadt | CLAUDE.md | offen |
| V-012 | Johannes Mejer: „Grundriß der Stadt Undt des Schloßes Husum“ mit Ansicht „HUSUM ao 1651“, Stich Matthias u. Nicolaus Peters, Husum. Digitalisat: [Wikimedia Commons, File:Husum1651.jpg](https://commons.wikimedia.org/wiki/File:Husum1651.jpg), 3238 × 2198 px, gemeinfrei | Stadtgrundriss mit Straßen, Schloss, Garten, Au, Hafen, Mühlen, Maßstab in Ruten; Ansicht mit Kirchturm, Schloss, Hafen. Bezugszeit 1651, also höchstens `wahrscheinlich` (Regel 9) | Internetrecherche 2026-11-15 im Auftrag der Projektleitung; **nicht historisch kuratiert** (Vorgabe der Projektleitung) | Registereintrag vorgeschlagen, siehe unten |
| V-013 | Laurids de Thura: *Den danske Vitruvius*, 1746–1749, Kupferstich des Schlosses vor Husum. Digitalisat: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Husum,_Den_danske_Vitruvius.JPG) | Gestalt des Schlosses vor dem Umbau im 18. Jh. | Internetrecherche 2026-11-15 | offen |
| V-014 | Braun & Hogenberg, Ansichten von Husum in hoher Auflösung (zu V-003): [BnF Gallica btv1b53235821q via Commons](https://commons.wikimedia.org/wiki/File:Toninga_Eiderstadiae_;_Husum_-_btv1b53235821q_(1_of_3).jpg) (ca. 1640), [Polona via Commons](https://commons.wikimedia.org/wiki/File:Vrbivm_praecipvarvm_Mvndi_theatrvm_qvintvm_1617_(112120146).jpg) (1617) | Silhouette um 1600, Bezugszeit deutlich vor dem Stichjahr | Internetrecherche 2026-11-15 | offen |
| V-015 | Größerer OSM-Auszug für ganz Husum (Schloss, Mühlenteich, Osterhusum, Nordhusum) | weitere Passpunkte für Q0001, Lagebasis außerhalb des Marktbereichs | Georeferenzierung 2026-11-15 | registriert als Q0003 (2026-11-15) |

## Vorschlag Registereintrag zu V-012

Wartet auf die Freigabe durch die Projektleitung. Die Datei liegt noch nicht unter
`quellen/dateien/`.

```yaml
  - id: Q0001
    typ: karte
    titel: "Grundriß der Stadt Undt des Schloßes Husum (mit Ansicht „HUSUM ao 1651“)"
    kurztitel: "Mejer, Grundriss Husum 1651"
    urheber: "Johannes Mejer (Entwurf, laut Commons); Matthias und Nicolaus Peters, Goldschmiede, Husum (Stich, laut Signatur auf dem Blatt)"
    datierung: "1651"
    bezugszeit: "1651"
    standort: "Digitalisat Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Husum1651.jpg; Vorlage laut Commons aus der „Neuen Landesbeschreibung der zwei Herzogtümer Schleswig und Holstein“; besitzende Institution des Exemplars nicht angegeben"
    zuverlaessigkeit: gering
    anmerkung: >
      Internetfund, nicht historisch kuratiert (Vorgabe Projektleitung 2026-11-15).
      Handkolorierter Druck; Exemplar, Auflage und Farbgebung ungeklärt. Bezugszeit
      1651 liegt vor dem Stichjahr, Belege daher höchstens `wahrscheinlich` (Regel 9).
      Soll später durch ein kuratiertes Exemplar ersetzt werden.
    dateien: [quellen/dateien/Q0001_mejer_grundriss_husum_1651.jpg]
    erfasst_von: {typ: mensch, name: "Sebastian Michaelsen"}
    erfasst_am: 2026-11-15
```
