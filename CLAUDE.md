# CLAUDE.md – Husum um 1700

## Projektziel

Wir bauen in Unity ein begehbares 3D-Modell der Stadt Husum zu einem festen
**Stichjahr** (siehe unten). Dazu gehören auch die Einwohner als NPCs.
Oberstes Ziel ist **nachvollziehbare historische Genauigkeit**. Das Modell darf Lücken
haben, die mit Erfindungen gefüllt werden. Jede Aussage muss aber erkennbar machen, wie
gut sie belegt ist und wer sie verfasst hat.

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

Jedes **Attribut** eines Features (nicht das Feature als Ganzes) trägt genau eine Stufe:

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
2. **Weltwissen ist kein Beleg.** Alles, was du aus deinem Trainingswissen beiträgst,
   wird als `erfunden` eingetragen, mit `begruendung: "KI-Weltwissen, Quelle ausstehend"`.
   Ist es eine plausible typologische Ableitung aus belegten Fakten, nimmst du
   `historisch_erfunden` und nennst die Herleitung.
3. **Fundstellen sind Pflicht.** Jede Quellenreferenz hat eine `fundstelle` (Seite,
   Blatt, Bildausschnitt, Signatur) und eine kurze `aussage`: was genau die Quelle zeigt
   oder sagt. Ohne Fundstelle gibt es höchstens `wahrscheinlich`.
4. **Autor immer erfassen.** Jedes Attribut hat `autor: {typ: mensch|ki, name: ...}`.
   Für dich selbst trägst du deine **exakte Modell-ID** ein (z. B. `claude-opus-5-5`),
   nicht nur „Claude“ oder „KI“. Bei `historisch_erfunden` und `erfunden` ist der Autor
   der Urheber der Erfindung, sonst derjenige, der den Eintrag erfasst hat.
5. **`geprueft` setzen nur Menschen.** Du setzt `pruefstatus` nie auf `geprueft`.
6. **Keine Zahlen ohne Grundlage.** Maße, Höhen und Jahreszahlen ohne Quelle trägst du
   als `null` ein und begründest das. Willst du für die Darstellung trotzdem einen Wert,
   kennzeichnest du ihn als `erfunden` und gibst eine Unsicherheit an.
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
    Charakterzüge, Handlungen oder Dialoge als Tatsache eingetragen. Erfundenes zu einer
    realen Person steht ausschließlich in `darstellung` (siehe Personen) und ist dort
    als `erfunden` gekennzeichnet.

---

## Repository-Struktur

```
/CLAUDE.md
/projekt.yaml                  # zentrale Einstellungen, u. a. stichjahr
/schema/
    attribut.schema.json       # gemeinsame Bausteine: Attribut, Quellenreferenz, Autor
    feature.schema.json        # JSON-Schema für Feature-Dateien
    person.schema.json         # JSON-Schema für Personen
    statistik.schema.json      # JSON-Schema für Bevölkerungs- und Berufsstatistik
    quellen.schema.json        # JSON-Schema für quellen.yaml
    belegstufen.yaml           # zentrale Definition der Belegstufen
    haustypen.yaml             # Haustypen und ihre Parameter
/quellen/
    quellen.yaml               # Quellenregister (nur Menschen legen IDs an)
    pruefsummen.sha256         # SHA-256 der Quelldateien (Regel 10)
    exzerpte/                  # Transkriptionen/Exzerpte, je Quelle eine Datei Q0001.md
/features/
    gebaeude/   GEB-0001_marienkirche.yaml
    strassen/   STR-....yaml
    plaetze/    PLA-....yaml
    wasser/     WAS-....yaml   # Hafen, Au, Gräben, Deiche, Schleusen
    bruecken/   BRU-....yaml
    gelaende/   GEL-....yaml   # Gärten, Freiflächen, Gelände, Befestigungen
/personen/      PER-....yaml   # belegte und erfundene Einwohner
/statistik/     STA-....yaml   # Zählungen: Einwohner, Haushalte, Berufsstände …
/workbench/                    # nur lokal, gitignored (E-040)
    quellen/                   # gelieferte Scans, PDFs, Bilder (unveränderlich)
    abgeleitet/                # daraus abgeleitete Arbeitsbilder (z. B. Kartenausschnitte)
/gis/
    husum1700.qgz              # QGIS-Projekt
    georef/                    # georeferenzierte Karten
/tools/
    validate.py                # prüft Schema und Regeln
    report.py                  # Statistik der Belegstufen, offene Lücken
    export_unity.py            # erzeugt den Welt-Export (JSON) für das Spiel nach /export
    npc_generator.py           # erzeugt NPCs aus /statistik (reproduzierbar per Seed)
/blender/
    landmarken/                # Einzelmodelle signifikanter Gebäude (Python-Skripte)
    haustypen/                 # Geometry-Nodes-Bäume, je Haustyp einer
    bauteile/                  # gemeinsamer Teilebaukasten
    build.py                   # baut alle Gebäude aus den Feature-Dateien
/beschreibung/
    husum1700.md               # aus den Features erzeugte Gesamtbeschreibung
/export/                       # Welt-Export für das Spiel (gitignored, Inhalt der Release-Archive)
/docs/
    entscheidungen.md          # Projektentscheidungen mit Datum und Begründung
    offene_fragen.md           # Fragen an die Projektleitung, Lücken, Quellenbedarf
    quellen_vorschlaege.md     # mögliche Quellen, die noch nicht im Register stehen
    changelog.md
```

---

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
      belegstufe: gesichert | wahrscheinlich | historisch_erfunden | erfunden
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

Das Beispiel `husum1700_schema_beispiel.yaml` verwendet noch `existenz_1700`. Beim
Übernehmen wird es auf `existenz_stichjahr` umbenannt.

### Haustypen

Signifikante Gebäude (Kirche, Schloss, Rathaus, Schule, markante Bürgerhäuser) werden
als Einzelmodelle gebaut (`typ: landmarke`). Alle übrigen Gebäude bekommen einen
parametrischen Haustyp. Ausgangsliste, noch ohne Belege und daher selbst
`historisch_erfunden`:

| ID | Haustyp | Kennzeichen |
|---|---|---|
| `buergerhaus_giebel` | Giebelständiges Bürgerhaus | schmal, 2–3 Geschosse, Backstein, Giebel zur Straße, Brandmauern; Hauptstraßen, Markt |
| `kleinhaus_trauf` | Traufständiges Kleinhaus | 1–1½ Geschosse, Traufe zur Straße; Handwerker, Nebenstraßen |
| `bude` | Bude / Hinterhaus | sehr klein, in Gängen und Höfen hinter der Straßenbebauung |
| `speicher` | Speicher / Packhaus | am Hafen, hoch, wenige Fenster, Ladeluken, Aufzugsbalken |
| `laendlich_wohnwirtschaft` | Ländliches Wohn-Wirtschafts-Haus | Stadtrand, Wohnen und Stall unter einem Reetdach; regionale Form durch Quellen zu klären (Übergang Geest/Marsch) |
| `nebengebaeude` | Scheune, Stall, Schuppen | einfache Wirtschaftsbauten |

Regeln:
- Jeder Haustyp ist ein eigener Geometry-Nodes-Baum. Alle nutzen denselben
  Teilebaukasten (Fenster, Türen, Giebelformen, Dachdeckungen, Mauerwerk).
- `haustyp` ist ein Attribut mit eigener Belegstufe. Typ und Stellung sind oft besser
  belegt als Details, z. B. durch eine Stadtansicht.
- In der dichten Innenstadt ergibt sich die Hausbreite aus der `parzelle`. Spätere
  Katasterkarten können Parzellen als `wahrscheinlich` belegen, weil sich
  Parzellenstrukturen oft über Jahrhunderte kaum ändern.
- Details, die nur per Zufallswert innerhalb der Typgrenzen gestreut werden, gelten als
  `erfunden`. Der Seed wird im Feature gespeichert, damit das Ergebnis reproduzierbar
  ist.
- Neue Haustypen werden in `schema/haustypen.yaml` angelegt und in
  `docs/entscheidungen.md` begründet.

---

## Personen

Personen sind eigene Entitäten unter `/personen/`, im selben Attributformat wie
Features (Belegstufe, Quellen, Autor, Prüfstatus, Historie pro Attribut).

```yaml
person:
  id: PER-0001
  art: belegt | generiert        # belegt = in Quellen nachgewiesen
  attribute:
    name:          {wert: "...", ...}   # Originalschreibung der Quelle
    lebensdaten:   {wert: {geboren: null, gestorben: null}, ...}
    beruf:         {wert: "...", ...}   # Originalbezeichnung + normierte Berufsgruppe
    stand:         {wert: "...", ...}   # z. B. Bürger, Einwohner, Geistlicher, Gesinde
    familie:       {wert: [{rolle: ehefrau, person: PER-0002}], ...}
    wohnort:       {wert: [{gebaeude: GEB-0042, von: null, bis: null}], ...}
    anwesend_stichjahr: {wert: true, ...}
  darstellung:                    # nur für die NPC-Darstellung, immer erfunden
    erscheinung: "..."
    tagesablauf: "..."
    dialoge: []
    autor: {typ: ki, name: "..."}
```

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
- `tools/npc_generator.py` erzeugt aus den Statistiken generierte Personen
  (`art: generiert`). Belegt ist dann die **Verteilung**, nicht der einzelne NPC:
  Name, Wohnhaus und Darstellung eines generierten NPCs sind `historisch_erfunden`.
  Namen werden aus den in Quellen belegten Namen der Region gezogen.
- Belegte Personen gehen den generierten vor: Ist ein Bäcker namentlich bekannt,
  ersetzt er einen generierten Bäcker. Die Gesamtzahl bleibt erhalten.
- Der Generator arbeitet mit festem Seed und ist reproduzierbar.

Koordinaten: **EPSG:25832** (ETRS89 / UTM 32N), Meter. Geometrien kommen aus
georeferenzierten Karten in QGIS. Eine Geometrie, die nur geschätzt ist, bekommt
die entsprechend niedrige Belegstufe.

---

## Arbeitsablauf

### Phase 1 – Grundgerüst (erste Aufgabe)

1. Lege die Repository-Struktur an und initialisiere Git.
2. Lege `projekt.yaml` an (Stichjahr vorläufig 1700, als offen markiert). Schreibe
   die Schemata für Features, Personen, Statistik und Quellen sowie
   `schema/belegstufen.yaml` und `schema/haustypen.yaml`.
3. Schreibe `tools/validate.py`. Es prüft das Schema und zusätzlich die harten Regeln:
   - Quellen-IDs existieren in `quellen.yaml`.
   - Jede Quellenreferenz hat eine Fundstelle.
   - `gesichert` hat mindestens eine Quelle.
   - Ein Autor ist vorhanden.
   - KI-Autoren haben keinen `pruefstatus: geprueft`.
   - IDs sind eindeutig.
4. Schreibe `tools/report.py`: Anteil der Belegstufen insgesamt, pro Feature-Typ und
   pro Attribut; Liste der Attribute mit `erfunden`.
5. Übernimm das Beispiel Marienkirche (`GEB-0001`) als erstes Feature.
6. Erstelle eine **Featureliste** der Stadt im Stichjahr aus deinem Weltwissen (Kirche,
   Schloss vor Husum, Markt, Hafen, Hauptstraßen, Au, Deiche usw.), als knappe
   Feature-Dateien, durchgehend `erfunden` oder `historisch_erfunden`.
7. Trage in `docs/offene_fragen.md` ein, welche Quellen die größten Lücken schließen
   würden (z. B. Stadtkarte für Straßenverlauf, Stadtansicht für Silhouette).

Erst wenn Validator und Report laufen, beginnt die inhaltliche Ausarbeitung.

### Phase 2 – Quellen einarbeiten (wiederkehrend)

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
   - Neue Features, die die Quelle zeigt.
4. Lass `validate.py` und `report.py` laufen.
5. Committe pro Quelle und fasse die Änderungen in `docs/changelog.md` zusammen,
   mit Vorher/Nachher-Statistik der Belegstufen.

### Phase 3 – Blender und Unity

- Gebäude entstehen in **Blender**, gesteuert über Python-Skripte:
  - Landmarken als Einzelmodelle unter `blender/landmarken/`.
  - Alle übrigen Gebäude über die parametrischen Haustypen unter `blender/haustypen/`,
    mit Parametern aus den Feature-Dateien.
  - `blender/build.py` baut alles reproduzierbar neu. Jedes erzeugte Objekt trägt die
    Feature-ID und die Attributnamen als Custom Properties, damit die Belegstufen bis
    nach Unity verknüpft bleiben.
  - KI-generierte freie Meshes nur nach Absprache.
- `tools/export_unity.py` erzeugt aus Features und Personen Importdaten (JSON) nach
  `export/`, zusammen mit den Blender-Exporten. Das Unity-Projekt liegt seit 2026-12-12 im
  eigenen Spiel-Repository `husum-1710-spiel` (E-040) und übernimmt diesen Export.
- Es gibt einen **Belegstufen-Modus**, der Bauteile nach der Belegstufe des
  zugehörigen Attributs einfärbt. Beim Anklicken eines Objekts zeigt er Attribute,
  Quellen und Autoren an.
- NPCs werden aus `/personen/` erzeugt. Beim Ansprechen oder Anklicken ist erkennbar,
  ob eine Person belegt oder generiert ist.
- Änderungen am Modell entstehen immer über die Feature-Dateien, nie direkt in Blender
  oder Unity.

---

## Werkzeuge

```sh
uv run tools/validate.py              # Schema und harte Regeln, vergleicht mit HEAD
uv run tools/validate.py --streng     # Warnungen zählen als Fehler
uv run tools/report.py                # Belegstufen-Statistik und Lücken (Markdown)
uv run tools/report.py --vergleich REF  # Vorher/Nachher für docs/changelog.md
git config core.hooksPath tools/hooks # einmal pro Klon: validate.py vor jedem Commit
uv run tools/export_unity.py          # Features → export/husum_lowfi.json (Welt-Export für das Spiel)
uv run blender/build.py               # Landmarken und Häuser (Blender, ohne Oberfläche) → export/*.fbx
# Unity-Build: im Spiel-Repository husum-1710-spiel, tools/build_unity.sh [--test] [EXPORT]
uv run tools/georef.py Q0001          # Georeferenzierung (TPS) aus gis/georef/Q0001_passpunkte.yaml, --geotiff
uv run tools/georef.py Q0039_vorsatz_vorn  # mehrere Karten je Quelle: eigener Name, `bild` in der YAML
tools/gis_aktualisieren.sh            # GeoTIFF, features.geojson, gis/husum1700.qgz für QGIS
uv run tools/modellgrenze.py          # Modellgrenze (E-039) aus Q0032 → gis/modellgrenze.geojson
```

---

## Commits

- Ein Commit pro logischer Änderung (eine Quelle eingearbeitet, ein Feature angelegt …).
- Format der Nachricht: `[GEB-0001] turm: erfunden → wahrscheinlich (Q0007)`.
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
  `docs/offene_fragen.md` und arbeitest mit klar gekennzeichneten Erfindungen weiter,
  statt zu warten.
- Grundsätzliche Entscheidungen (Schemaänderungen, neue Belegstufen, Stilfragen
  der Darstellung) trägst du mit Datum und Begründung in `docs/entscheidungen.md` ein
  und legst sie der Projektleitung vor.
- Antworte und dokumentiere auf **Deutsch**. Historische Namen und Zitate aus Quellen
  bleiben in Originalschreibung.
