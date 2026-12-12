# CLAUDE.md – Husum 1710, Forschung

## Projektziel

Das Gesamtprojekt baut ein begehbares 3D-Modell der Stadt Husum zu einem festen
**Stichjahr** (siehe unten), mit den Einwohnern als NPCs. Oberstes Ziel ist
**nachvollziehbare historische Genauigkeit**. Es ist auf drei Repositories verteilt
(`docs/entscheidungen.md` E-040):

| Repository | Inhalt |
|---|---|
| **husum-1710-forschung** (hier) | Quellen sammeln und auswerten; nur belegte Aussagen (`gesichert`, `wahrscheinlich`) und ausdrücklich offene Lücken |
| husum-1710-welt | ein mögliches, vollständiges Husum 1710: diese Forschung plus gekennzeichnete Erfindungen, Haustyp-Parameter, Blender, NPCs |
| husum-1710-spiel | Engine-Projekt (derzeit Unity-Prototyp) |

Daten fließen nur in diese Richtung. Jedes Repository veröffentlicht versionierte
Release-Archive (Git-Tags). Das nachgelagerte Repository bindet eine feste Version ein und
wechselt nur bewusst, mit Migration der eigenen Daten.

**In dieses Repository gehört nichts Erfundenes.** Was du aus Weltwissen oder als
Lückenfüller beitragen würdest, gehört ins Welt-Repository. Hier bleibt die Lücke offen:
Wert `null` mit Begründung, oder ein Eintrag in `docs/offene_fragen.md`.

### Stichjahr: 1710 (entschieden 2026-12-03)

Das Modell zeigt einen einzigen festen Zeitpunkt, kein Zeitfenster. Die Projektleitung
hat am 2026-12-03 **1710** gewählt (`docs/entscheidungen.md` E-036); bis dahin galt
vorläufig 1700. Gründe: Haustaxierung (Mandat 14.11.1710) und Steuerrolle der
Professionen (Veranlagung 1710) fallen auf das Jahr, Johann Melchior Krafft ist seit
1709 Archidiakon, die Garnison mit ihren Baracken besteht, und 1710 ist anders als 1700
kein Kriegsjahr in Husum. Henning Friedrich von Bassewitz ist erst ab 1711 Amtmann
(Q0008); wer 1710 amtierte, ist offen. Husum gehört zum Gottorfer Anteil.

Weiterhin gilt:
- Im Code und in den Daten steht das Stichjahr an genau **einer** Stelle:
  `projekt.yaml` → `stichjahr`. Nirgends wird es fest einprogrammiert.
- Belegte Zustände für 1700 bleiben unter `alternativen` erhalten.
- Feldnamen sind jahresneutral (`existenz_stichjahr`, `name_stichjahr`). Datei- und
  Projektnamen mit „1700“ (z. B. `gis/husum1700.qgz`) bleiben aus Kompatibilität.

### Methodische Grundlage

Das Projekt orientiert sich an etablierten Standards der Kulturerbe-Visualisierung
und weicht nur bewusst und dokumentiert davon ab (`docs/entscheidungen.md`):
- **London Charter**: Grundsatzrahmen. Alle Quellen, Interpretationen und Ergänzungen
  werden offengelegt. Die Dokumentation der Entscheidungen hinter jedem Detail heißt
  dort **Paradaten**. In diesem Projekt sind das `begruendung`, `widersprueche` und
  `historie`.
- **Extended Matrix** (Demetrescu): praktische Methode. Jedes Bauteil ist über die Kette
  Quelle → Schlussfolgerung → Eigenschaft nachvollziehbar, alternative Hypothesen
  werden nebeneinander dargestellt.
- **Unsicherheitsskala der Gruppe um Apollonio (Bologna, CoVHer)**: Kandidat für die
  Belegstufen (siehe unten). Grundlage: Heritage 2024, 7(8), 209,
  https://www.mdpi.com/2571-9408/7/8/209
- **CIDOC CRM** mit **CRMinf**: Museumsstandard für Daten und Schlussfolgerungen.
  Ein späterer Export dorthin soll möglich bleiben; die Feldnamen werden dafür im
  Schema dokumentiert.

Das Projekt wächst iterativ:
1. Eine erste Version entsteht aus einfachen historischen Karten und dem Weltwissen der KI.
2. Die Projektleitung liefert nach und nach historische Quellen (Texte, Dokumente,
   Karten, Ansichten).
3. Mit jeder Quelle werden schwächer belegte Attribute durch besser belegte ersetzt.

**Maßgeblich ist die Beschreibung.** Die strukturierten Feature-Dateien sind die
einzige verbindliche Wahrheit. Das 3D-Modell wird daraus erzeugt und nie von Hand so
verändert, dass es von den Daten abweicht.

---

## Belegstufen

Jedes **Attribut** eines Features (nicht das Feature als Ganzes) trägt genau eine Stufe.
Die Skala ist für alle drei Repositories gemeinsam und hier definiert; in diesem Repository
sind nur `gesichert` und `wahrscheinlich` zulässig (der Validator prüft das).

| Stufe | Bedeutung |
|---|---|
| `gesichert` | Durch eine oder mehrere Quellen direkt belegt. |
| `wahrscheinlich` | Quellen belegen es nicht direkt, machen es aber sehr plausibel (z. B. Vergleichsbauten, regionale Bautypen, Quellen aus benachbarten Jahrzehnten). |
| `historisch_erfunden` | Fiktiv, fügt sich aber stimmig in belegte Fakten ein. |
| `erfunden` | Lückenfüller ohne Beleg. |

Zusätzlich hat jedes Attribut einen `pruefstatus`: `ungeprueft` oder `geprueft`.
`geprueft` heißt: Ein Mensch hat den Eintrag gegen die Quelle kontrolliert.

**Geplanter Wechsel der Skala:** Die vier Stufen sollen voraussichtlich durch die
Unsicherheitsskala von Apollonio et al. ersetzt werden (7, 5 oder 3 Stufen, Einstufung
über ein Ja-Nein-Flussdiagramm nach Verfügbarkeit, Urheberschaft, Typ, Qualität und
Detailgrad der Quellen; gewichteter Gesamtwert des Modells möglich). Die genauen
Stufentexte stehen im Paper nur als Grafik und müssen von der Projektleitung
übertragen werden. Bis dahin:
- Die Belegstufe wird im Code nur über eine zentrale Definition
  (`schema/belegstufen.yaml`) verwendet, damit der Wechsel eine Migration ist und kein
  Umbau.
- Das Autorenfeld bleibt in jedem Fall bestehen. Es ist eine bewusste Ergänzung zur
  Skala.

---

## Harte Regeln

Gegen diese Regeln wird nie verstoßen, auch nicht, um eine Aufgabe schneller abzuschließen.

1. **Keine erfundenen Quellen.** Du referenzierst ausschließlich Quellen-IDs, die in
   `quellen/quellen.yaml` existieren. Du legst **nie selbst** eine neue Quellen-ID an.
   Stößt du auf einen Hinweis auf eine mögliche Quelle (z. B. in einem gelieferten Text),
   trägst du ihn in `docs/quellen_vorschlaege.md` ein. Die Projektleitung entscheidet.
2. **Weltwissen ist kein Beleg.** Was du aus deinem Trainingswissen beitragen würdest,
   kommt nicht in dieses Repository. Hinweise auf mögliche Belege trägst du in
   `docs/quellen_vorschlaege.md` ein, Erfindungen gehören ins Welt-Repository
   (dort `erfunden` bzw. `historisch_erfunden`).
3. **Fundstellen sind Pflicht.** Jede Quellenreferenz hat eine `fundstelle` (Seite,
   Blatt, Bildausschnitt, Signatur) und eine kurze `aussage`: was genau die Quelle zeigt
   oder sagt. Ohne Fundstelle gibt es höchstens `wahrscheinlich`.
4. **Autor immer erfassen.** Jedes Attribut hat `autor: {typ: mensch|ki, name: ...}`.
   Für dich selbst trägst du deine **exakte Modell-ID** ein (z. B. `claude-opus-5-5`),
   nicht nur „Claude“ oder „KI“. Bei `historisch_erfunden` und `erfunden` ist der Autor
   der Urheber der Erfindung, sonst derjenige, der den Eintrag erfasst hat.
5. **`geprueft` setzen nur Menschen.** Du setzt `pruefstatus` nie auf `geprueft`.
6. **Keine Zahlen ohne Grundlage.** Maße, Höhen und Jahreszahlen ohne Quelle trägst du
   als `null` ein und begründest das. Werte für die Darstellung setzt das Welt-Repository.
7. **Nichts geht verloren.** Ersetzte Werte verschiebst du nach `historie`, mit Datum,
   altem Autor und Grund. Einträge in `historie` werden nie gelöscht.
8. **Widersprüche dokumentieren statt auflösen.** Widersprechen sich Quellen, trägst du
   beide unter `widersprueche` ein, mit deiner Bewertung. Den gewählten Wert begründest du.
9. **Stichjahr beachten.** Zeigt eine Quelle einen anderen Zeitpunkt als das Stichjahr,
   ist ihre `bezugszeit` zu berücksichtigen. Eine Quelle von 1650 oder 1750 belegt den
   Zustand im Stichjahr nur dann als `gesichert`, wenn Kontinuität ebenfalls belegt ist.
   Andernfalls gilt höchstens `wahrscheinlich`. Als belegte Kontinuität gilt auch eine
   Klammer aus Belegen davor und danach (E-033). Bezieht sich eine Fundstelle auf eine
   andere Zeit als die Quelle insgesamt, trägt die Quellenreferenz eine eigene
   `bezugszeit` (E-036).
10. **Gelieferte Quellen nicht verändern.** Dateien unter `workbench/quellen/` sind
    unveränderliche Originale. Ihre SHA-256-Prüfsummen stehen in
    `quellen/pruefsummen.sha256`; dort kommen Zeilen nur hinzu. Die Dateien selbst liegen
    nur lokal (`workbench/` ist gitignored, E-040) und werden nie veröffentlicht, auch keine
    daraus abgeleiteten Bilder (die gehören nach `workbench/abgeleitet/`).
11. **Reale Personen respektvoll behandeln.** Für belegte Personen werden keine
    Charakterzüge, Handlungen oder Dialoge als Tatsache eingetragen. Die `darstellung`
    für NPCs steht ausschließlich im Welt-Repository.
12. **Abgegebene IDs nicht neu vergeben.** IDs in `schema/ids_welt.yaml` gehören dem
    Welt-Repository. Wird ein solches Feature belegt, übernimmst du es mit derselben ID und
    streichst sie dort (eigener Commit, Hinweis im Changelog für das Welt-Repository).

---

## Repository-Struktur

```
/CLAUDE.md
/projekt.yaml                  # zentrale Einstellungen, u. a. stichjahr, repository.rolle
/schema/
    attribut.schema.json       # gemeinsame Bausteine: Attribut, Quellenreferenz, Autor
    feature.schema.json        # JSON-Schema für Feature-Dateien
    person.schema.json         # JSON-Schema für Personen
    statistik.schema.json      # JSON-Schema für Bevölkerungs- und Berufsstatistik
    quellen.schema.json        # JSON-Schema für quellen.yaml
    belegstufen.yaml           # zentrale Definition der Belegstufen (alle Repositories)
    haustypen.yaml             # Haustypen (IDs für das Attribut haustyp)
    ids_welt.yaml              # an das Welt-Repository abgegebene IDs (E-040)
/quellen/
    quellen.yaml               # Quellenregister (nur Menschen legen IDs an)
    pruefsummen.sha256         # SHA-256 der Quelldateien (Regel 10)
    exzerpte/                  # Transkriptionen/Exzerpte, je Quelle eine Datei Q0001.md
/workbench/                    # nur lokal, gitignored, nie veröffentlichen (E-040)
    quellen/                   # gelieferte Scans, PDFs, Bilder (unveränderlich)
    abgeleitet/                # daraus abgeleitete Arbeitsbilder (z. B. Kartenausschnitte)
/features/                     # nur belegte Attribute
    gebaeude/   GEB-0001_marienkirche.yaml
    strassen/   STR-....yaml
    plaetze/    PLA-....yaml
    wasser/     WAS-....yaml   # Hafen, Au, Gräben, Deiche, Schleusen
    bruecken/   BRU-....yaml
    gelaende/   GEL-....yaml   # Gärten, Freiflächen, Gelände, Befestigungen
/personen/      PER-....yaml   # in Quellen nachgewiesene Einwohner
/statistik/     STA-....yaml   # Zählungen: Einwohner, Haushalte, Berufsstände …
/gis/
    husum1700.qgz              # QGIS-Projekt (erzeugt)
    georef/                    # Passpunkte georeferenzierter Karten
/tools/
    validate.py                # prüft Schema und Regeln
    report.py                  # Statistik der Belegstufen, offene Lücken
    release.py                 # Release-Archiv zu einem Git-Tag
/docs/
    entscheidungen.md          # Projektentscheidungen mit Datum und Begründung
    offene_fragen.md           # Fragen an die Projektleitung, Lücken, Quellenbedarf
    quellen_vorschlaege.md     # mögliche Quellen, die noch nicht im Register stehen
    changelog.md
```

## Feature-Format

Ein Feature ist eine YAML-Datei. Pflichtfelder pro Attribut:

```yaml
feature:
  id: GEB-0001                 # Präfix nach Typ, fortlaufend, nie wiederverwenden
  typ: kirche
  name: "Marienkirche (alte Kirche St. Marien)"
  schema_version: 0.1
  beschreibung: >              # zusammenfassender Text für Menschen
    ...
  attribute:
    <attributname>:
      wert: ...                # strukturierter Wert (oder null)
      text: "..."              # Beschreibung des Attributs in Prosa
      belegstufe: gesichert | wahrscheinlich
      begruendung: "..."
      quellen:                 # leer, wenn keine
        - id: Q0001
          fundstelle: "..."
          aussage: "..."
      autor: {typ: mensch | ki, name: "..."}
      pruefstatus: ungeprueft | geprueft
      erfasst_am: YYYY-MM-DD
      widersprueche: []
      historie: []
```

Typische Attribute für Gebäude: `existenz_stichjahr`, `lage`, `parzelle`, `haustyp`,
`stellung` (giebel- oder traufständig), `grundriss`, `geschosse`, `hoehe`, `dachform`,
`material`, `fassade_details`, `nutzung`, `eigentuemer`, `bewohner` (Verweise auf
Personen-IDs).
Für Straßen: `existenz_stichjahr`, `verlauf`, `breite`, `belag`, `name_stichjahr`.
Weitere Attribute sind erlaubt, wenn sie im Schema ergänzt werden.

Ein Feature steht hier nur, wenn seine Existenz im Stichjahr belegt ist
(`existenz_stichjahr` mindestens `wahrscheinlich`). `modell`, `seed` und `darstellung`
gehören ins Welt-Repository.

### Haustypen

`schema/haustypen.yaml` definiert die Haustypen, auf die das Attribut `haustyp` verweist.
Ein Haustyp ist hier nur eingetragen, wenn er belegt ist (z. B. E-034). Parameter für die
Darstellung (Geometry Nodes, Seeds, Streuung) gehören ins Welt-Repository. In der dichten
Innenstadt ergibt sich die Hausbreite aus der `parzelle`; spätere Katasterkarten können
Parzellen als `wahrscheinlich` belegen, weil sich Parzellenstrukturen oft über
Jahrhunderte kaum ändern.

---

## Personen

Personen sind eigene Entitäten unter `/personen/`, im selben Attributformat wie
Features (Belegstufe, Quellen, Autor, Prüfstatus, Historie pro Attribut).

```yaml
person:
  id: PER-0001
  art: belegt                    # generierte Personen stehen im Welt-Repository
  attribute:
    name:          {wert: "...", ...}   # Originalschreibung der Quelle
    lebensdaten:   {wert: {geboren: null, gestorben: null}, ...}
    beruf:         {wert: "...", ...}   # Originalbezeichnung + normierte Berufsgruppe
    stand:         {wert: "...", ...}   # z. B. Bürger, Einwohner, Geistlicher, Gesinde
    familie:       {wert: [{rolle: ehefrau, person: PER-0002}], ...}
    wohnort:       {wert: [{gebaeude: GEB-0042, von: null, bis: null}], ...}
    anwesend_stichjahr: {wert: true, ...}
```

Die `darstellung` für NPCs (Erscheinung, Tagesablauf, Dialoge) steht im Welt-Repository.

- Der Wohnort verweist auf eine Gebäude-ID und hat einen Zeitraum.
- Wichtige Quellentypen: Kirchenbücher (Taufen, Trauungen, Bestattungen),
  Steuer- und Bürgerregister, Kraffts Kirchen- und Schulhistorie (1723).
- Namen werden in der Schreibweise der Quelle erfasst. Normierte Formen kommen in ein
  eigenes Feld, damit Personen über Quellen hinweg zusammengeführt werden können.
  Zusammenführungen sind selbst Schlussfolgerungen und brauchen eine Belegstufe.

## Statistik und NPCs

Zählungen kommen nach `/statistik/`, z. B. Einwohnerzahl, Haushalte, Anzahl der
Vertreter eines Berufsstands oder Gewerks.

```yaml
statistik:
  id: STA-0001
  merkmal: "Anzahl Bäcker"
  wert: null
  einheit: personen | haushalte | betriebe
  bezugsjahr: null               # Jahr der Zählung, nicht das Stichjahr
  raum: "Stadt Husum"
  belegstufe: ...
  begruendung: "..."
  quellen: []
  autor: {typ: ..., name: "..."}
  pruefstatus: ungeprueft
```

- Weicht das `bezugsjahr` vom Stichjahr ab, gilt der Wert für das Stichjahr höchstens
  als `wahrscheinlich`. Eine Hochrechnung auf das Stichjahr ist eine eigene Statistik
  mit eigener Begründung.
- Generierte NPCs entstehen im Welt-Repository aus diesen Statistiken. Belegte Personen
  gehen dort den generierten vor.

Koordinaten: **EPSG:25832** (ETRS89 / UTM 32N), Meter. Geometrien kommen aus
georeferenzierten Karten in QGIS. Eine Geometrie, die nur geschätzt ist, bekommt
die entsprechend niedrige Belegstufe; ist sie nur erfunden, gehört sie ins Welt-Repository.

---

## Arbeitsablauf

### Quellen einarbeiten (wiederkehrend)

Für jede neu gelieferte Quelle:
1. Prüfe, ob sie im Register steht. Wenn nicht, bitte die Projektleitung um den
   Registereintrag und arbeite nicht mit ihr weiter. Die Datei kommt nach
   `workbench/quellen/`, ihre Prüfsumme (`shasum -a 256`) nach `quellen/pruefsummen.sha256`.
2. Lege ein Exzerpt unter `quellen/exzerpte/<ID>.md` an: Was zeigt oder sagt die
   Quelle, mit Fundstellen? Wo ist sie unzuverlässig?
3. Gehe alle betroffenen Features durch und schlage Änderungen vor:
   - Hochstufung, wenn die Quelle ein Attribut stützt.
   - Korrektur des Werts, wenn die Quelle widerspricht. Der alte Wert kommt in `historie`.
   - Eintrag unter `widersprueche`, wenn die Lage unklar ist.
   - Neue Features, die die Quelle zeigt. Steht die ID in `schema/ids_welt.yaml`,
     übernimmst du das Feature mit dieser ID (Regel 12).
4. Lass `validate.py` und `report.py` laufen.
5. Committe pro Quelle und fasse die Änderungen in `docs/changelog.md` zusammen,
   mit Vorher/Nachher-Statistik der Belegstufen.

### Releases

- Ein Release ist ein annotierter Git-Tag mit Release-Archiv (`tools/release.py`), dazu
  ein GitHub-Release mit dem Archiv.
- Versionsnummern nach Semantic Versioning, auf Daten übertragen (E-040):
  - MAJOR: Schemabruch, entfernte oder zusammengelegte IDs.
  - MINOR: neue Features oder Attribute, geänderte Werte oder Belegstufen.
  - PATCH: Korrekturen ohne inhaltliche Wirkung.
- Das Archiv enthält eine maschinenlesbare Änderungsliste (`MANIFEST.yaml`). Das
  Welt-Repository stellt beim Upgrade daran fest, was es migrieren muss.

---

## Werkzeuge

```sh
uv run tools/validate.py              # Schema und harte Regeln, vergleicht mit HEAD
uv run tools/validate.py --streng     # Warnungen zählen als Fehler
uv run tools/report.py                # Belegstufen-Statistik und Lücken (Markdown)
uv run tools/report.py --vergleich REF  # Vorher/Nachher für docs/changelog.md
git config core.hooksPath tools/hooks # einmal pro Klon: validate.py vor jedem Commit
uv run tools/release.py v0.2.0        # Release-Archiv zum Tag v0.2.0 → dist/
uv run tools/georef.py Q0001          # Georeferenzierung (TPS) aus gis/georef/Q0001_passpunkte.yaml, --geotiff
uv run tools/georef.py Q0039_vorsatz_vorn  # mehrere Karten je Quelle: eigener Name, `bild` in der YAML
tools/gis_aktualisieren.sh            # GeoTIFF, features.geojson, gis/husum1700.qgz für QGIS
uv run tools/modellgrenze.py          # Modellgrenze (E-039) aus Q0032 → gis/modellgrenze.geojson
```

---

## Commits

- Ein Commit pro logischer Änderung (eine Quelle eingearbeitet, ein Feature angelegt …).
- Format der Nachricht: `[GEB-0001] turm: wahrscheinlich → gesichert (Q0007)`.
  Bei mehreren Features: `[Q0007] Stadtansicht eingearbeitet: 12 Attribute aktualisiert`.
- Vor jedem Commit muss `tools/validate.py` fehlerfrei laufen.

---

## Offene Grundsatzentscheidungen

Diese Punkte entscheidet die Projektleitung. Bis dahin baust du so, dass jede Option
möglich bleibt:
1. ~~Stichjahr 1700 oder 1710.~~ Entschieden: 1710 (E-036, 2026-12-03).
2. Wechsel der Belegstufen auf die Skala von Apollonio et al., und welche Feinheit
   (7, 5 oder 3 Stufen).

---

## Zusammenarbeit mit der Projektleitung

- Quellen liefert die Projektleitung nach und nach. Fehlt eine, notierst du sie in
  `docs/offene_fragen.md`. Erfindungen, mit denen weitergearbeitet wird, entstehen im
  Welt-Repository.
- Grundsätzliche Entscheidungen (Schemaänderungen, neue Belegstufen, Stilfragen
  der Darstellung) trägst du mit Datum und Begründung in `docs/entscheidungen.md` ein
  und legst sie der Projektleitung vor.
- Antworte und dokumentiere auf **Deutsch**. Historische Namen und Zitate aus Quellen
  bleiben in Originalschreibung.
