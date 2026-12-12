# Entscheidungen

Projektentscheidungen mit Datum und Begründung. Einträge mit Status **vorgelegt** hat
die KI getroffen, um weiterarbeiten zu können. Die Projektleitung bestätigt oder
verwirft sie. Einträge werden nicht gelöscht; verworfene Entscheidungen bekommen
den Status **verworfen** und einen Verweis auf die neue Entscheidung.

| Nr. | Datum | Thema | Status |
|---|---|---|---|
| E-001 | 2026-11-15 | Gemeinsames Attributschema | vorgelegt |
| E-002 | 2026-11-15 | Landmarken über `modell`, nicht über `typ` oder Haustyp | vorgelegt |
| E-003 | 2026-11-15 | Widersprüche mit Fundstelle und Autor | vorgelegt |
| E-004 | 2026-11-15 | Prüfung von KI-Einträgen über `geprueft_von` | vorgelegt |
| E-005 | 2026-11-15 | Angabe der Unsicherheit bei Zahlen ohne Quelle | vorgelegt |
| E-006 | 2026-11-15 | KI-Einträge ohne Quelle nur mit Erfindungsstufe | vorgelegt |
| E-007 | 2026-11-15 | Features und Attribute werden nicht gelöscht | vorgelegt |
| E-008 | 2026-11-15 | Alternative Hypothesen im Feld `alternativen` | vorgelegt |
| E-009 | 2026-11-15 | Format des Quellenregisters | vorgelegt |
| E-010 | 2026-11-15 | Python-Werkzeuge mit uv, Pre-Commit-Hook | vorgelegt |
| E-011 | 2026-11-15 | Gewichte und Farben der Belegstufen sind Platzhalter | vorgelegt |
| E-012 | 2026-11-15 | Anpassungen beim Übernehmen von GEB-0001 | vorgelegt |
| E-013 | 2026-11-15 | Haustyp-Parameter ohne Zahlen | vorgelegt |
| E-014 | 2026-11-15 | Low-Fi-Build ohne Blender: Geometrie aus dem Exporter | freigegeben (Projektleitung 2026-11-15) |
| E-015 | 2026-11-15 | Built-in Render Pipeline statt URP für den Low-Fi-Build | vorgelegt |
| E-016 | 2026-11-15 | OSM (Q0002) als Lagebasis, Platzhalterhäuser auf heutigen Grundrissen | freigegeben (Projektleitung 2026-11-15) |
| E-017 | 2026-11-15 | Erzeugte Unity-Dateien nicht im Repository | vorgelegt |
| E-018 | 2026-11-15 | Darstellungsmaße als eigenes Attribut `abmessungen` | vorgelegt |
| E-019 | 2026-11-15 | CC0-Texturen von ambientCG, Herkunft außerhalb des Quellenregisters | freigegeben (Projektleitung 2026-11-15) |
| E-020 | 2026-11-15 | Georeferenzierung von Q0001 per Ähnlichkeitstransformation | freigegeben, ersetzt durch E-023 |
| E-021 | 2026-11-15 | Belegstufen für Aussagen aus Q0001 | freigegeben (Projektleitung 2026-11-15) |
| E-022 | 2026-11-15 | Belag-Werte und Vorgabe für die Darstellung | freigegeben (Projektleitung 2026-11-15) |
| E-023 | 2026-11-15 | Georeferenzierung von Q0001 per Thin-Plate-Spline (ersetzt E-020) | vorgelegt |
| E-024 | 2026-11-15 | Landmarken als Blender-Einzelmodelle, Übergabe per FBX | vorgelegt |
| E-025 | 2026-11-15 | Hinweise aus unregistrierten Quellen nur als `erfunden` mit Verweis | vorgelegt |
| E-026 | 2026-11-15 | Häuser entlang Mejers Häuserreihen statt OSM-Platzhaltern | vorgelegt |
| E-027 | 2026-11-15 | Darstellungsregeln des parametrischen Hauses | vorgelegt |
| E-028 | 2026-11-15 | Zwei Darstellungsmodi: immersiv und lehrreich (Abweichung von der London Charter) | freigegeben (Projektleitung 2026-11-15); Ausgestaltung vorgelegt |
| E-029 | 2026-11-15 | Fassadenbausteine des parametrischen Hauses (Fenster, Tür, Sockel, Gesims) | vorgelegt |
| E-030 | 2026-11-15 | Darstellung des Bodens: Straßenränder, Erdstreifen, Rinnsteine, Horizont | vorgelegt |
| E-033 | 2026-12-03 | Klammerregel: Belege davor und danach genügen für `gesichert` | entschieden (Projektleitung 2026-12-03) |
| E-034 | 2026-12-03 | Haustyp `buergerhaus_giebel` belegt | entschieden (Projektleitung 2026-12-03) |
| E-035 | 2026-12-03 | Massivbau: Material der Haustypen | entschieden (Projektleitung 2026-12-03) |
| E-036 | 2026-12-03 | Stichjahr 1710 | entschieden (Projektleitung 2026-12-03), Validator-Anpassungen bestätigt |
| E-037 | 2026-12-03 | Dachdeckung als eigenes Attribut | entschieden (Projektleitung 2026-12-03) |
| E-038 | 2026-12-04 | Datierte Bürgerhäuser als eigene Features, Lage über heutige Hausnummern | entschieden (Projektleitung 2026-12-04) |
| E-039 | 2026-12-04 | Modellgebiet: heutiges Stadtgebiet Husum | entschieden (Projektleitung 2026-12-04) |
| E-040 | 2026-12-12 | Aufteilung in Forschungs-, Welt- und Spiel-Repository mit versionierten Paketen | Grundsatz, Paketform, Öffentlichkeit und Engine entschieden (Projektleitung 2026-12-12), Einzelheiten vorgelegt; umgesetzt 2026-12-12 |

---

## E-001 Gemeinsames Attributschema

**Entscheidung:** Attribut, Quellenreferenz, Autor, Widerspruch, Historien-Eintrag und
Alternative stehen einmal in `schema/attribut.schema.json`. Feature-, Personen- und
Statistik-Schema verweisen darauf. Die Datei ist in der Repository-Struktur in
`CLAUDE.md` ergänzt.

**Begründung:** Features und Personen nutzen laut CLAUDE.md dasselbe Attributformat.
Wenn es nur einmal definiert ist, können die beiden nicht auseinanderlaufen.

## E-002 Landmarken über `modell`, nicht über `typ` oder Haustyp

**Entscheidung:** Gebäude tragen das Feld `modell: landmarke | parametrisch`.
`typ` bleibt die funktionale Art (`kirche`, `schloss` …), wie im Beispiel. Nur
parametrische Gebäude haben das Attribut `haustyp` mit einer ID aus
`schema/haustypen.yaml`. `modell` hat keine Belegstufe.

**Begründung:** CLAUDE.md nennt `typ: landmarke`, das Beispiel `typ: kirche`.
Beides in `typ` geht nicht. Ob ein Gebäude als Einzelmodell gebaut wird, ist eine
Modellierungsentscheidung und keine historische Aussage, deshalb hat sie keine
Belegstufe. Typ und Stellung eines Gebäudes bleiben dagegen historische Aussagen mit
Belegstufe.

## E-003 Widersprüche mit Fundstelle und Autor

**Entscheidung:** Ein Eintrag unter `widersprueche` hat `quelle`, `fundstelle`,
`aussage`, `bewertung` und `autor` (Pflicht) sowie optional `wert` und `erfasst_am`.

**Abweichung vom Beispiel:** Dort fehlen `fundstelle` und `autor`.

**Begründung:** Nach Regel 3 braucht jede Quellenreferenz eine Fundstelle, auch eine
widersprechende. Die Bewertung ist eine Schlussfolgerung (Paradaten), also muss ihr
Urheber erkennbar sein.

## E-004 Prüfung von KI-Einträgen über `geprueft_von`

**Entscheidung:** Für `pruefstatus: geprueft` gilt:
- Ist der Autor ein Mensch, gilt er selbst als Prüfer (so wie im Beispiel `beispiel_nach_update`).
- Ist der Autor eine KI, braucht das Attribut `geprueft_von: {typ: mensch, name: …}`,
  optional mit `geprueft_am`.

**Begründung:** Laut CLAUDE.md prüft `validate.py`: „KI-Autoren haben keinen
`pruefstatus: geprueft`.“ Wörtlich genommen ließe sich ein KI-Eintrag dann nie
prüfen, ohne den Autor zu überschreiben. Das widerspräche Regel 4 (Autor = Urheber
der Erfindung). Mit `geprueft_von` bleibt der Autor erhalten, und die Prüfung ist
trotzdem einem Menschen zugeordnet.

**Frage an die Projektleitung:** Ist das so gemeint, oder soll ein KI-Eintrag bei der
Prüfung neu von einem Menschen erfasst werden?

## E-005 Angabe der Unsicherheit bei Zahlen ohne Quelle

**Entscheidung:** Enthält ein Wert ohne Quelle eine Zahl, verlangt der Validator
- eine Erfindungsstufe (`historisch_erfunden` oder `erfunden`) und
- eine Unsicherheit, entweder als Attributfeld `unsicherheit` oder als Schlüssel
  mit `unsicherheit` im Namen innerhalb des Werts (wie `hoehe_unsicherheit_m` im Beispiel).

**Begründung:** Regel 6.

## E-006 KI-Einträge ohne Quelle nur mit Erfindungsstufe

**Entscheidung:** Ein Attribut mit KI-Autor und ohne Quellenreferenz darf nur
`historisch_erfunden` oder `erfunden` sein. Der Validator meldet sonst einen Fehler.

**Begründung:** Regel 2. Ohne Quelle stammt der Inhalt aus dem Weltwissen. Will die
KI `wahrscheinlich` vergeben (z. B. wegen eines Vergleichsbaus), muss sie die
stützende Quelle referenzieren.

## E-007 Features und Attribute werden nicht gelöscht

**Entscheidung:** Der Validator vergleicht mit dem letzten Commit (`HEAD`). Fehler sind:
- ein verschwundenes Feature, eine verschwundene Person oder Statistik,
- ein entferntes Attribut,
- ein gelöschter oder veränderter Historien-Eintrag,
- ein geänderter `wert`, ohne dass die Historie gewachsen ist.

Ändert sich nur die Belegstufe ohne Historien-Eintrag, gibt es eine Warnung.
Was im Stichjahr nicht existiert, wird über `existenz_stichjahr: false`
ausgeschlossen und nicht gelöscht. Außerdem meldet der Validator jede Änderung an
bereits committeten Dateien unter `quellen/dateien/` (Regel 10).

**Begründung:** Regel 7 („Nichts geht verloren“) und die Vorgabe, IDs nie
wiederzuverwenden.

## E-008 Alternative Hypothesen im Feld `alternativen`

**Entscheidung:** Ein Attribut kann optional `alternativen` haben: konkurrierende
Werte mit eigener Belegstufe, Begründung, eigenen Quellen und eigenem Autor.

**Begründung:** Die Extended Matrix verlangt, alternative Hypothesen nebeneinander
darzustellen. `widersprueche` hält Quellenkonflikte fest, `alternativen` dagegen
gleichrangige Deutungen, etwa zwei mögliche Turmformen.

## E-009 Format des Quellenregisters

**Entscheidung:** Das Format folgt dem Beispiel (`typ`, `titel`, `urheber`,
`datierung`, `bezugszeit`, `standort`, `zuverlaessigkeit`, `anmerkung`,
`erfasst_von`). Ergänzt sind optional `kurztitel`, `dateien`, `exzerpt` und
`erfasst_am`. `erfasst_von.typ` muss `mensch` sein.

`bezugszeit` sollte maschinenlesbar sein (`"1651"` oder `"1648-1652"`), damit der
Validator Regel 9 prüfen kann. Freie Angaben wie „um 1650“ sind erlaubt, erzeugen
aber eine Warnung.

**Begründung:** Regel 1 (nur Menschen legen Quellen an) und Regel 9.

## E-010 Python-Werkzeuge mit uv, Pre-Commit-Hook

**Entscheidung:** Die Abhängigkeiten (`pyyaml`, `jsonschema`) stehen in
`pyproject.toml`, aufgerufen wird mit `uv run tools/validate.py`. Der Hook
`tools/hooks/pre-commit` startet den Validator vor jedem Commit. Er muss pro Klon
einmal aktiviert werden: `git config core.hooksPath tools/hooks`.

**Begründung:** Damit sind die Umgebungen reproduzierbar, und die Commit-Regel
(„Vor jedem Commit muss `tools/validate.py` fehlerfrei laufen“) wird erzwungen.

## E-011 Gewichte und Farben der Belegstufen sind Platzhalter

**Entscheidung:** `schema/belegstufen.yaml` enthält je Stufe ein `gewicht` (1,0 /
0,66 / 0,33 / 0) für den gewichteten Gesamtwert im Report und eine `farbe` für den
Belegstufen-Modus.

**Begründung:** Die Skala von Apollonio et al. sieht einen gewichteten Gesamtwert
vor. Die Werte sind nicht abgestimmt und werden mit dem Wechsel der Skala ersetzt.

## E-012 Anpassungen beim Übernehmen von GEB-0001

**Entscheidung:** Beim Übernehmen aus `husum1700_schema_beispiel.yaml` wurde
- `existenz_1700` in `existenz_stichjahr` umbenannt (laut CLAUDE.md),
- `text` dieses Attributs von „steht um 1700“ zu „steht im Stichjahr“ geändert,
- `modell: landmarke` ergänzt (E-002).

Die Beispieldatei liegt unverändert, nur mit einem Kopfkommentar versehen, unter
`docs/husum1700_schema_beispiel.yaml`.

**Begründung:** Feldnamen und Texte sollen jahresneutral sein.

## E-013 Haustyp-Parameter ohne Zahlen

**Entscheidung:** In `schema/haustypen.yaml` sind alle Maß-Grenzen `null`. Belegt sind
nur die Geschosszahlen aus der Tabelle in CLAUDE.md. Die Liste trägt als Ganzes
`historisch_erfunden`, Autor ist die Projektleitung.

**Begründung:** Regel 6. Die Grenzen werden mit Quellen (Ansichten, Kataster,
Vergleichsbauten) gefüllt.

## E-014 Low-Fi-Build ohne Blender: Geometrie aus dem Exporter

**Entscheidung:** Für den ersten Low-Fi-Build erzeugt `tools/export_unity.py` die
Dreiecksnetze direkt:
- Häuser als Rechteck entlang der Firstrichtung mit Satteldach,
- die Kirche aus Langhaus, Chor, Westturm und achtseitigem Helm,
- Straßen als Bänder, den Markt als triangulierte Fläche.

Unity baut daraus mit `unity/Assets/Husum/Editor/HusumAufbau.cs` Szene und App.
Jedes Teil trägt Feature-ID, Attribut und Belegstufe (Komponente `BelegTeil`).

**Abweichung von CLAUDE.md:** Phase 3 sieht Blender mit Geometry Nodes vor. Blender
ist nicht installiert, und die Projektleitung hat die erste Version ohne Blender
freigegeben. Der Datenweg bleibt derselbe (Feature-Dateien → Export → Unity), sodass
Blender später den Netzteil des Exporters ersetzen kann.

## E-015 Built-in Render Pipeline statt URP für den Low-Fi-Build

**Entscheidung:** Das Unity-Projekt (Unity 6000.0.85f2) nutzt vorerst die Built-in
Render Pipeline und den alten Input Manager.

**Begründung:** Beides ist bei einem leeren Projekt voreingestellt. Damit lassen sich
Szene und Build ohne Zusatzpakete im Batchmode erzeugen. URP kann später eingeführt
werden.

## E-016 OSM (Q0002) als Lagebasis, Platzhalterhäuser auf heutigen Grundrissen

**Entscheidung:** `tools/platzhalter_aus_osm.py` übernimmt aus Q0002 die heutigen
Straßenachsen und die Fläche des Marktplatzes. Außerdem legt es für heutige Gebäude
im Umkreis von 130 m um die Kirche (25–350 m² Grundfläche, außerhalb der Kirche samt
8 m Kirchhofrand) Platzhalterhäuser an (GEB-0007 bis GEB-0076).

Haustyp, Geschosse, Traufhöhe und Dach werden per Seed (= OSM-Weg-ID) innerhalb der
Darstellungsgrenzen in `schema/haustypen.yaml` gezogen. Alles ist `erfunden`, die
Straßenverläufe sind `historisch_erfunden`.

**Begründung:** Für eine erste begehbare Version braucht es Koordinaten, und vor der
Georeferenzierung von Q0001 gibt es keine andere Grundlage. Sobald Q0001 oder bessere
Quellen eingearbeitet sind, werden die Platzhalter ersetzt; nach E-007 werden sie
nicht gelöscht, sondern über `existenz_stichjahr: false` ausgeschlossen.

## E-017 Erzeugte Unity-Dateien nicht im Repository

**Entscheidung:** `unity/Assets/Husum/Generiert/` (JSON, Szene, Netze, Materialien),
`unity/Build/` und `unity/Library/` stehen in `.gitignore`.
`tools/build_unity.sh` erzeugt alles neu.

**Begründung:** Maßgeblich sind die Feature-Dateien. Erzeugte Dateien im Repository
könnten von den Daten abweichen.

## E-018 Darstellungsmaße als eigenes Attribut `abmessungen`

**Entscheidung:** GEB-0001 hat ein neues Attribut `abmessungen` mit Zahlen für die
Darstellung (`erfunden`, mit Unsicherheit je Wert). Historische Maßangaben wie
`turm.hoehe_m` bleiben `null`, bis eine Quelle sie trägt.

**Begründung:** Regel 6. So wird ein Darstellungswert nicht mit einer historischen
Aussage verwechselt.

## E-019 CC0-Texturen von ambientCG, Herkunft außerhalb des Quellenregisters

**Entscheidung:** Für Oberflächen werden CC0-Texturen von ambientCG genutzt (1K-JPG:
Farbe, Normal Map OpenGL, Ambient Occlusion). Herkunft, Lizenz, Abrufdatum und
Kachelgröße stehen in `unity/Assets/Husum/Texturen/herkunft.yaml`, nicht in
`quellen/quellen.yaml`.

**Begründung:** Texturen sind Darstellungsmittel, keine historischen Belege. Welche
Textur gezeigt wird, folgt aus dem Attribut (z. B. `belag`) und dessen Belegstufe.

## E-020 Georeferenzierung von Q0001 per Ähnlichkeitstransformation

**Entscheidung:** Q0001 wird mit einer Ähnlichkeitstransformation (Verschiebung,
Drehung, ein Maßstab) georeferenziert. Die Passpunkte stehen in
`gis/georef/Q0001_passpunkte.yaml`, jeder mit eigener Belegstufe; berechnet wird mit
`tools/georef.py`. Ergebnis: 0,558 m/px, Drehung −12°, RMS 10,5 m.

**Begründung:** Die Karte ist schematisch. Eine Affin- oder höhere Transformation
würde die Zeichenfehler bei nur vier Passpunkten überanpassen. Mejers Blatt ist
gegen Gitternord gedreht; die Drehung ergibt sich bei drei und bei vier Passpunkten
übereinstimmend (−10° bzw. −12°).

**Vorbehalte:** P1 (Kirche) setzt voraus, dass die alte Kirche am Platz der heutigen
stand. K2 (Koßtieg = Schulstraße) ist eine Hypothese, die sich nur durch die Passung
stützt. Mehr Passpunkte außerhalb des Q0002-Ausschnitts (Schloss, Mühlenteich,
Osterhusum) bräuchten einen größeren OSM-Auszug (Vorschlag V-015).

## E-021 Belegstufen für Aussagen aus Q0001

**Entscheidung:** Was Q0001 zeigt, wird höchstens `wahrscheinlich` (Bezugszeit 1651,
Regel 9). Das gilt für Existenz, Lage und Verlauf von Straßen sowie für Namen in
Originalschreibung (langes s: „Norderſtraße“, „Suderſtraße“). Verläufe aus Q0002, die
mit Q0001 im Rahmen der Georeferenzierung übereinstimmen, werden ebenfalls
`wahrscheinlich`. Linien, die nur aus Q0001 abgegriffen sind, bekommen eine
Unsicherheit von ±20 m.

## E-022 Belag-Werte und Vorgabe für die Darstellung

**Entscheidung:** `belag` hat vorerst die Werte `feldsteinpflaster` und
`unbefestigt`. Hauptstraßen, Markt und Hafenstraße bekommen `feldsteinpflaster`
(`historisch_erfunden`), Nebenwege und Feldwege `unbefestigt` (`erfunden` bzw.
`historisch_erfunden`). Der Exporter wählt danach die Textur.

**Begründung:** Für Husum gibt es noch keinen Beleg zum Pflaster. Die Vorgabe folgt
dem typischen Bild norddeutscher Kleinstädte und wird durch Quellen ersetzt.

## E-023 Georeferenzierung von Q0001 per Thin-Plate-Spline (ersetzt E-020)

**Entscheidung:** Q0001 wird mit einer Thin-Plate-Spline (TPS) über sechs Passpunkte
georeferenziert: P1 Kirche, P2/P3 Twiete, K1 Schloßgang/Asmussenstraße, K2/K3 Kuhsteig.
Die TPS geht exakt durch die Passpunkte. Als Gütemaß dient der Leave-one-out-Fehler
(RMS 70 m); er ist bei sechs Punkten pessimistisch. Zwischen den Passpunkten, also
in der Kernstadt, decken sich Mejers Straßenbänder und die heutigen Achsen auf etwa
10–15 m. Das entzerrte Bild liegt als GeoTIFF vor (GDAL aus QGIS).

**Warum E-020 nicht reichte:** Mit Q0003 ließen sich weitere Punkte prüfen. Dabei zeigte
sich:
- Mejers Karte ist ungleichmäßig verzerrt; der Norden ist gestaucht.
- Meine Zuordnung K2 (Koßtieg = Schulstraße) war falsch. Die Beschriftung lautet
  „Kohſtieg“ und entspricht dem heutigen Kuhsteig. Mit der falschen Zuordnung lag
  das „Closter“ 200 m daneben, jetzt sind es 49 m.
- Der verworfene Punkt K1 war richtig: Mejers Weg bei y ≈ 897 ist die heutige
  Asmussenstraße.
- Die in E-020 genannte Rute von 3,6 m beruhte auf der falschen Zuordnung und ist
  hinfällig. Aus einer verzerrten Karte lässt sich keine Rutenlänge ableiten.

**Widerspruch:** Das Schloss liegt heute rund 140–150 m westlich von Mejers
Graben-Quadrat. Als Passpunkt erzwingt es eine Faltung und wird deshalb nur als
Prüfpunkt geführt (siehe `docs/offene_fragen.md`).

## E-024 Landmarken als Blender-Einzelmodelle, Übergabe per FBX

**Entscheidung:**
- **Ablauf:** Landmarken (zuerst GEB-0001) baut `blender/build.py` reproduzierbar mit
  Blender ohne Oberfläche (5.3, Homebrew). Je Landmarke gibt es ein Skript unter
  `blender/landmarken/`. Es liest ausschließlich die Feature-Attribute und erfindet
  keine Werte; fehlt ein Attribut, entfällt das Bauteil.
- **Übergabe:** FBX nach `unity/Assets/Husum/Generiert/Landmarken/`, also erzeugt und
  nicht im Repository.
- **Verknüpfung:** Jedes Objekt trägt Feature-ID, Attribut, Belegstufe, Teil und
  Material als Custom Properties, zusätzlich im Namen („Teil__Attribut__Material“).
  Unity liest den Namen, setzt das Projektmaterial und verknüpft die Belegstufe aus
  den Feature-Daten.
- **Ausrichtung:** Unity bestimmt die Drehung aus der Geometrie (Turm → Chor =
  `abmessungen.achse_grad`). Achsenkonventionen zwischen Blender und Unity können
  sich so nicht unbemerkt einschleichen.
- **Darstellung:** Fenster und Portale sind dunkle, leicht vorstehende
  Spitzbogenflächen ohne Maßwerk. Die Apsis ist ein Achteck-Schluss.
- **Kontrolle:** `blender/werkzeuge/vorschau.py` rendert eine Kontrollansicht.
- Der Exporter liefert für Landmarken mit FBX nur noch Lage und Metadaten. Fehlt die
  FBX, fällt er auf das Low-Fi-Modell zurück.

**Begründung:** Phase 3 in CLAUDE.md, ergänzt um eine robuste Verknüpfung über
Objektnamen.

## E-025 Hinweise aus unregistrierten Quellen nur als `erfunden` mit Verweis

**Entscheidung:** Was ich aus Quellenvorschlägen gelesen habe, die noch nicht im
Register stehen, darf als Darstellungswert in die Daten. Es bleibt aber `erfunden`,
die Begründung nennt den Vorschlag („Hinweis aus V-016, nicht registriert“), und
`quellen` bleibt leer. Das gilt etwa für Bautyp, Maße und Fenster der Marienkirche
nach dem Stich V-016. Nach der Registrierung wird hochgestuft.

**Begründung:** Regel 1 verbietet Referenzen auf nicht registrierte Quellen. Den
Hinweis zu verschweigen, wäre aber intransparent, und ihn nicht zu nutzen, ergäbe
ein schlechteres Modell als nötig. So bleibt erkennbar, woher der Wert kommt.

## E-026 Häuser entlang Mejers Häuserreihen statt OSM-Platzhaltern

**Entscheidung:**
- **Reihen:** Auf dem entzerrten Q0001 sind 13 Häuserreihen abgegriffen, jeweils mit
  Straße, Seite, Abschnitt und Fundstelle (`gis/mejer_haeuserreihen.yaml`).
- **Häuser:** `tools/haeuser_nach_mejer.py` setzt entlang jeder Reihe Häuser an die
  Kante der modellierten Straße, dicht an dicht mit gelegentlichen Gängen (216 Häuser,
  GEB-0077 bis GEB-0292). Häuser, die Kirche samt Kirchhofrand, Markt oder anderen
  Straßen zu nahe kommen, entfallen.
- **Belegstufen:** Existenz, Front und Stellung an Hauptstraßen sind
  `historisch_erfunden` (Q0001 zeigt die Reihe 1651, das einzelne Haus ist erfunden).
  Grundriss, Haustyp an Nebenstraßen, Geschosse, Höhen und Dach sind `erfunden`
  (Seed). Neues Attribut `front` (Straße, Reihe, Azimut der Straßenseite).
- **Platzhalter:** Die 70 OSM-Platzhalter sind über `existenz_stichjahr: false`
  ausgeschlossen (E-007).

**Begründung:** Die OSM-Grundrisse sind heutig, ihre Kontinuität ist nicht belegt.
Mejer zeigt dagegen, an welchen Straßenseiten 1651 Häuser standen und wo Gärten
lagen. Die Reihen werden an die modellierten Straßen gesetzt und nicht an die
entzerrten Linien, weil die Entzerrung örtlich bis zu 30 m abweicht. Parzellenbreiten
kommen später aus einer Katasterkarte.

**Hinweis zur Statistik:** Der Report zählt auch die Attribute ausgeschlossener
Features. Der Anstieg auf 2615 Attribute kommt von den neuen Häusern.

## E-027 Darstellungsregeln des parametrischen Hauses

**Entscheidung** (`blender/haustypen/haeuser.py`, alles Darstellung und `erfunden`):
- **Grundkörper:** Rechteck entlang der Firstrichtung, Satteldach aus zwei Platten
  mit 0,35 m Überstand, Giebeldreiecke aus Mauerwerk.
- **Öffnungen:** Fensterachsen alle 2,3 m an Front und Rückseite, je Geschoss.
  Tür mittig in der Front zur Straße.
- **Giebelständige Häuser:** Luken im Giebeldreieck, Traufseiten als geschlossene
  Brandwände.
- **Traufständige Häuser:** Fenster in der Traufseite, Luke im Giebel.
- **Texturen:** Backstein `Bricks094` mit rötlicher Tönung (`#d99a84`), heller
  Backstein mit `#f0c8b0`, Dach `RoofingTiles014B`. UVs in Metern, die Kachelgröße
  steckt in der Materialskalierung.
- **Achsen:** Unity bestimmt sie über zwei Kalibriermarker in der FBX
  (Drehung/Spiegelung in 90°-Schritten, Restfehler wird geloggt).

**Begründung:** Sichtbare Detailtreue ohne historische Behauptung; jedes Detail folgt
aus Attributen (Breite, Geschosse, Stellung, Front) und festen, dokumentierten Regeln.
Quellen zu Fassaden (Ansichten, Bauaufnahmen) können die Regeln später ersetzen,
etwa mit Treppengiebeln oder Fachwerk.

## E-028 Zwei Darstellungsmodi: immersiv und lehrreich (Abweichung von der London Charter)

**Entscheidung (Projektleitung, 2026-11-15):** Die App bekommt zwei umschaltbare Modi:
- **Immersiv:** möglichst realistische Darstellung. Sie zeigt, wie es sich im
  Stichjahr angefühlt haben *könnte*, durch Husum zu gehen. Unsicherheit wird im Bild
  nicht markiert.
- **Lehrreich:** klare Abgrenzung zwischen belegten Fakten und Erfindung
  (Belegstufen, Quellen, Autoren).

Das Realismusziel ist so hoch, wie es mit den Mitteln des Projekts erreichbar ist.
Künstlerische Überhöhung ist nicht gewünscht. Wirkt die Stadt monoton und
unspektakulär, ist das richtig, wenn sie nach bestem Wissen so aussah.

**Abweichung von der London Charter:** Im immersiven Modus ist nicht erkennbar, welche
Teile Hypothese sind. Ausgleich:
- Die Daten ändern sich nicht. Jedes Attribut behält Belegstufe, Quellen und Autor.
- Der lehrreiche Modus ist jederzeit erreichbar.
- Der immersive Modus zeigt nichts, was nicht aus den Daten oder aus dokumentierten
  Darstellungsregeln folgt.

**Ausgestaltung (vorgelegt, claude-opus-5-5):**
1. **Gleiche Szene:** Beide Modi zeigen dieselbe Szene. Sie unterscheiden sich nur in
   Materialien, Einfärbung und Einblendungen, nicht in Geometrie oder Inhalt.
2. **Das Typische statt des Malerischen:** Darstellungsregeln füllen Lücken mit der
   häufigsten plausiblen Ausprägung, solange keine Quelle anderes zeigt. Ein Beispiel
   ist ein schlichter Giebel statt eines Prunkgiebels. Sie wählen nicht die
   eindrucksvollste.
3. **Atmosphäre ist keine Aussage:** Licht, Tageszeit, Wetter, Verschmutzung und
   Abnutzung sind Darstellung und keine Aussage über das Stichjahr. Ihre Regeln stehen
   wie bei E-027 dokumentiert und gelten als `erfunden`.
4. **Ausstattung mit Belegstufe:** Stände, Fässer, Karren, Pflanzen und Figuren werden
   nach Regeln aus den Daten platziert. Jedes Teil trägt eine Belegstufe, damit es im
   lehrreichen Modus erkennbar ist. Wie das im Schema abgebildet wird, ist noch offen.
5. **Bausteine:** Hochwertige Bausteine (Fenster, Türen, Pflaster, Requisiten) dürfen
   aufwendig modelliert oder als CC0 übernommen sein. Lage, Maße und Auswahl kommen
   immer aus den Daten oder aus Darstellungsregeln.

## E-029 Fassadenbausteine des parametrischen Hauses

**Entscheidung** (`blender/bauteile/fassade.py`, Maße in `schema/haustypen.yaml` →
`darstellung_regeln`). Alles ist Darstellung und `erfunden`, Autor claude-opus-5-5:
- **Wände mit echten Öffnungen:** Fenster und Türen sind Löcher mit Laibung (Fenster
  0,18 m tief, Türen 0,24 m). Bisher waren es dunkle Flächen vor der Wand.
- **Fenster:** Kreuzstockfenster (1,0 × 1,6 m) mit Mittelpfosten, Kämpfer und
  Bleiverglasung in Rautenfeldern, Rahmen in dunklem Eichenholz, Sohlbank aus Backstein.
  Unter 1,2 m Höhe gibt es nur einen Mittelpfosten. Ein halbes Geschoss ist ein Drempel
  mit kleinen Fenstern.
- **Tür:** senkrechtes Bretterblatt, waagerecht geteilt, mit Zarge und einer Stufe aus
  Werkstein. Ein Oberlicht mit zwei Sprossen kommt dazu, wenn das Erdgeschoss hoch
  genug ist.
- **Luken** im Giebel als Bretterluken mit Sohlbank.
- **Sockel:** 0,55 m hoch, 0,05 m vorstehend, aus dunklerem Backstein, an der Tür
  unterbrochen.
- **Traufgesims:** umlaufend knapp unter der Traufe, auch über die Giebelseiten.
- **Belegstufen-Modus:** Diese Teile tragen statt eines Feature-Attributs das Attribut
  `darstellungsregel`. Unity zeigt sie als `erfunden` und verweist in der Info auf
  diese Entscheidung. Die Fenster hängen damit nicht mehr an `geschosse` und die Tür
  nicht mehr an `front` (Änderung gegenüber E-027): Wird ein Attribut hochgestuft,
  bleibt die Form der Öffnung trotzdem erfunden.
- **Texturen:**
  - Tür und Luken: Planks023A (CC0, ambientCG), mit gedrehten UVs, damit die Bretter
    senkrecht stehen.
  - Bleiglas: wird in Unity prozedural erzeugt (keine Fremdtextur).
  - Sockel: Bricks094, dunkler getönt.
  - UVs entstehen jetzt im lokalen Hauskoordinatensystem. Damit ist das Mauerwerk auch
    an schräg stehenden Häusern unverzerrt.

**Begründung:** E-028 verlangt im immersiven Modus das Typische statt des Malerischen.
Kreuzstockfenster mit Bleiverglasung, Bretterhaustüren, Backsteinsockel und schlichte
Traufgesimse sind für norddeutsche Backsteinstädte des 17. Jahrhunderts eine typische,
zurückhaltende Annahme (KI-Weltwissen, Quelle ausstehend). Ansichten, Bauaufnahmen
oder erhaltene Häuser in Husum sollen die Regeln ersetzen.

**Offen:**
- Farbe der Rahmen (naturdunkles Holz, Ochsenblut oder Weiß).
- Fensterläden.
- Klöntür, also eine Tür mit getrennt zu öffnendem Ober- und Unterteil: Ist sie für Husum
  um 1700 typisch?

## E-030 Darstellung des Bodens

**Entscheidung** (`tools/export_unity.py` → `BODEN_REGELN`, gespiegelt in
`schema/haustypen.yaml` → `darstellung_boden`). Alles ist Darstellung und `erfunden`,
Autor claude-opus-5-5:
- **Straßenbänder:**
  - Die Achse wird alle 1 m abgetastet; an Knicken gibt es Gehrungen statt sich
    überlappender Rechtecke.
  - Die Kanten folgen einer glatten, reproduzierbaren Unregelmäßigkeit: ±0,25 m bei
    Pflaster, ±0,45 m bei unbefestigten Wegen. Der Seed ist die Feature-ID.
  - Die Breite aus dem Attribut `breite` bleibt der Mittelwert.
- **Erdstreifen:** Gepflasterte Straßen bekommen an beiden Seiten einen Streifen aus
  Erde (Ground049C), 1,1 m über die Pflasterkante hinaus und unregelmäßig. Er bildet
  den Übergang zum Gras.
- **Rinnsteine:** beidseitig, 0,25 bis 0,55 m innerhalb der Pflasterkante, also vor
  den Hausfronten. Sie sind dunkler (Pflastertextur getönt) und glänzen feucht. Als
  Alternative ist eine Mittelrinne vorgesehen (`rinnstein: mittig`).
- **Pflaster:** Höhenkarte von PavingStones141 als Parallaxe (Relief der Steine).
- **Kachelmuster:** Ein großflächiges, prozedural erzeugtes Helligkeitsrauschen
  (Detailtextur, ±14 %) bricht die Wiederholung von Gras, Erde und Pflaster auf.
- **Horizont:** Der Boden reicht 2,4 km in jede Richtung, der Dunst endet bei 1,4 km,
  und der Himmel hat unten die Dunstfarbe. Die graue Kante am Ende der Welt entfällt.
- **Belegstufen-Modus:** Erdstreifen und Rinnsteine tragen das Attribut
  `darstellungsregel` und erscheinen als `erfunden`. Die Pflasterfläche hängt weiter
  an `verlauf`.

**Begründung:** E-028, also das Typische statt des Malerischen. Lineal-gerade
Pflasterkanten und hart an Gras stoßendes Pflaster wirken künstlich. Ungepflasterte
Ränder und Gossen vor den Häusern sind für Kleinstädte der Zeit eine zurückhaltende
Annahme (KI-Weltwissen, Quelle ausstehend).

**Offen:**
- Lage der Rinnsteine: beidseitig vor den Häusern oder als Mittelrinne?
- Gibt es Rinnsteinbrücken (Bohlen vor den Türen)?
- Die Flächen außerhalb der Straßen bleiben einheitlich Gras, bis Gärten, Höfe, Au,
  Hafen, Marsch und Geest Geometrie haben (siehe `docs/offene_fragen.md`, Abschnitt 5).
- Das feine Kachelmuster der Grastextur bleibt aus der Höhe sichtbar. Eine saubere
  Lösung ist zufällig variierte Kachelung im Shader; sie gehört in die Engine-Entscheidung.

## E-031 – Neue Attributnamen aus der Einarbeitung von Q0001 und Q0005 bis Q0008 (vorgelegt)

Datum: 2026-11-16. Autor: claude-fable-5-2. Status: der Projektleitung vorgelegt.

**Entscheidung:** Die Einarbeitung verwendet Attributnamen, die bisher nicht in
`CLAUDE.md` genannt sind. Das Schema lässt freie Attributnamen zu; dokumentiert sind
sie erst hier.

- Features allgemein: `bauzeit`, `lagebeschreibung`, `name_stichjahr`, `ereignisse`,
  `bauzustand`, `umbauten`, `identifikation`, `abmessungen`, `nebengebaeude`.
- Kirche und Kloster: `mittelkirche`, `chor`, `kapellen`, `tueren`, `windfang`,
  `emporen`, `altar`, `kanzel`, `taufe`, `orgel`, `glocken`, `turmuhr`, `turm_abschluss`,
  `turm_hoehe_umrechnung`, `buecherschrank`, `ausstattung`, `anbauten`, `kirchhof_linde`,
  `kapelle`, `uhr`, `insassen`, `kirchhof_einfriedung`.
- Schloss und Rathaus: `schlosskirche`, `amtmann`, `dachdeckung`, `durchfahrt`,
  `nebenbogen`, `baurechnung`, `ratsweinkeller`, `klassen`, `kantorwohnung`, `versetzung`.
- Straßen, Plätze, Wasser, Gelände: `markttage`, `schiffbarkeit`, `zustand`, `damm`,
  `einfriedung`, `bebauung`, `grenzsteine`, `gestaltung`.
- Neue `typ`-Werte: `koppel`, `grube`, `niederung`, `kirchhof`, `teich`, `windmuehle`,
  `wassermuehle` sowie die Typen der Features GEB-0298 ff.

**Regeln dazu:**
- `ereignisse` hält datierte Ereignisse fest, keinen Zustand im Stichjahr.
- Fußmaße der Quellen stehen in eigenen Schlüsseln (`breite_fuss`, `hoehe_fuss`) und
  werden nicht umgerechnet. Eine Umrechnung ist ein eigenes Attribut mit
  Unsicherheitsangabe. Ihre Belegstufe richtet sich nach dem Umrechnungsmaß
  (geändert 2026-12-03, siehe Nachtrag):
  - `historisch_erfunden`, wenn der Meterwert des Fußes nur aus KI-Weltwissen stammt;
  - höchstens `wahrscheinlich`, wenn der Meterwert aus einer registrierten Quelle stammt,
    aber nur angenommen ist, dass die umgerechnete Quelle dieses Maß verwendet;
  - `gesichert` nur, wenn die Quelle ihr Maß selbst benennt (z. B. „Husumer Fuß“) und
    dessen Meterwert ebenfalls belegt ist.
- Unterscheidet sich ein Attribut zwischen 1700 und 1710, steht der Wert für das
  Stichjahr aus `projekt.yaml` im Feld `wert`, der andere Zustand unter `alternativen`
  und im Text. Bei einem Wechsel des Stichjahrs sind diese Attribute umzustellen
  (Liste in `docs/offene_fragen.md`, Abschnitt 6).

**Offen:** Soll die Liste ins Schema, damit der Validator Tippfehler in Attributnamen
erkennt?

**Nachtrag 2026-11-17 (claude-opus-5-5):** Mit Q0009 bis Q0011 kamen hinzu:
`grundriss_form` (Form und Maße ohne Koordinaten, in den Einheiten der Quelle),
`tuerme`, `dachform`, `hoehe` (in Einheiten der Quelle), `inselgaerten`,
`kapelle_raum`. `grundriss_form` dient Plänen ohne Nordrichtung oder Georeferenz;
`grundriss` bleibt der georeferenzierten Geometrie vorbehalten.

**Nachtrag 2026-12-03 (claude-opus-5-5):** Mit Q0016 bis Q0020 kamen hinzu: `fassade`,
`geschosse`, `raumaufteilung`, `giebel` (GEB-0004, GEB-0321), `ueberweg` (WAS-0005);
neue `typ`-Werte `kaserne` (GEB-0319, GEB-0320) und `amtshaus` (GEB-0321).
**Regel zu Fußmaßen geändert:** GEB-0001 `turm_hoehe_umrechnung` steht seit
2026-12-03 auf `wahrscheinlich` statt `historisch_erfunden`, weil das Fußmaß (Husumer Fuß
0,29573 m) nun aus einer registrierten Quelle stammt (Q0019) statt aus KI-Weltwissen.
Offen bleibt, ob Laß mit diesem Fuß rechnete. Die Regel oben ist entsprechend abgestuft;
**entschieden** durch die Projektleitung am 2026-12-03 (im Chat). Weitere Umrechnungen
sind davon derzeit nicht betroffen.

**Nachtrag 2026-12-03 (claude-opus-5-5, Q0023/Q0024):** neue Attribute `bauausfuehrung`
(GEB-0319, GEB-0320: Vergabe und Unternehmer eines Baus) und `hofanlage` (GEB-0324:
Einfriedung, Eingang, Nebengebäude, Wasser eines Hofes). Abmessungen mit Spanne als
`laenge_m_von`/`laenge_m_bis` im Wert von `abmessungen`.

## E-032 – BRU-0001 (Aubrücke) und WAS-0005 (Stadtschleuse) zusammengelegt

Datum: 2026-12-03. Autor: claude-opus-5-5. Status: **entschieden** durch die
Projektleitung (2026-12-03, im Chat: „gebäude zusammenlegen“).

**Anlass:** Iben (Q0018) schreibt, die Brücke im Damm nach Rödemis sei 1582 durch eine
Spülschleuse ersetzt worden; die Karte von 1692 nennt die „Husumer große Schleuße“. Mejer
(Q0001) zeigt 1651 an der Stelle ein einziges Bauwerk mit Bogenöffnung. Brücke und
Schleuse waren im Stichjahr demnach ein Bauwerk: die Schleuse im Damm, über die der Weg
nach Rödemis führt.

**Umsetzung:**
- WAS-0005 heißt jetzt „Stadtschleuse im Damm nach Rödemis (mit Überweg)“ und führt das
  Bauwerk allein. Neu: `ueberweg` (früher BRU-0001 `existenz_stichjahr`, gesichert),
  `bautyp` (Spülschleuse, wahrscheinlich), `material` (Holz/Eiche, historisch_erfunden,
  mit den Widersprüchen aus BRU-0001). `lage` übernimmt die Lage aus BRU-0001
  (historisch_erfunden → wahrscheinlich). Die Historien beider Features sind mitgenommen.
- BRU-0001 bleibt als Datei bestehen (IDs werden nicht wiederverwendet, Attribute nicht
  entfernt, Regel 7): `existenz_stichjahr` false, `lage` und `material` mit Wert null und
  Verweis auf WAS-0005. Export und Blender lassen BRU-0001 dadurch aus.
- `gis/mejer_abgriff.yaml`: Punkt `bauwerk_au` verweist jetzt auf WAS-0005.

**Folge für das Modell:** An der Au steht ein Schleusenbauwerk mit Überweg statt einer
offenen Holzbrücke. Eine Form für Blender gibt es dafür noch nicht.

## E-033 – Klammerregel: Belege davor und danach genügen für `gesichert`

Datum: 2026-12-03. Autor: claude-opus-5-5. Status: **entschieden** durch die
Projektleitung (2026-12-03, im Chat: „Klammerregel: ja“; Frage aus
`docs/offene_fragen.md` §7).

**Regel:** Ein Zustand gilt im Stichjahr als `gesichert`, wenn Quellen ihn **vor und
nach** dem Stichjahr direkt belegen (Klammer), auch wenn keine Quelle das Stichjahr selbst
zeigt. Das ergänzt Regel 9 aus CLAUDE.md. Bedingungen, die der Mensch beim Einstufen prüft
(der Validator kann sie nicht prüfen):
- Beide Belege stützen **dieselbe Aussage** (z. B. „der Graben besteht“), nicht nur
  ähnliche. Für Form, Maß oder Ausstattung genügt die Klammer nur, wenn beide Belege
  übereinstimmen und keine Quelle einen Umbau oder eine Reparatur dazwischen nennt.
- Beide Stellen sind **am Bild gelesen** (keine reine OCR).
- Keine Quelle nennt oder legt eine Unterbrechung nahe (Abriss, Brand, Neuanlage).
- Die Gleichsetzung der Belege mit dem Feature ist nicht allein eine Deutung.

**Validator:** Regel 9 warnt bei `gesichert` nicht mehr, wenn unter den Quellen eine mit
Bezugszeit vor und eine mit Bezugszeit nach dem Stichjahr ist (`tools/validate.py`).

**Angewandt (2026-12-03):** WAS-0006 Schlossgraben, STR-0001 Großstraße und STR-0017
Fischerstraße, jeweils `existenz_stichjahr` `wahrscheinlich` → `gesichert`. Geprüft und
nicht hochgestuft, weil eine Bedingung fehlt: GEB-0001 `dachreiter` (Form, Deutung, OCR),
GEB-0002 `dachdeckung` (nicht am Bild) und `tuerme` (Reparatur 1721), GEB-0003
`existenz_stichjahr` (beide Belege aus 1887, Mejer nur Deutung), GEB-0004 `fassade` (zweite
Hand, Umbau 1702) und `ratsweinkeller` (OCR), GEB-0297 (Gleichsetzung über Name und Lage),
GEB-0304 und GEB-0316 (OCR), PLA-0003 `nutzung` (Zuordnung der Fläche), STR-0017 und STR-0018
`name_stichjahr` (Namenswechsel). Die bisher schon so behandelten Fälle (STR-0002, STR-0006,
STR-0008; Ratslisten bei PER-0024 bis PER-0027, PER-0030, PER-0031) sind damit bestätigt.

**Folge bei Wechsel des Stichjahrs:** Die Klammer hängt am Stichjahr. Bei 1710 verschieben
sich die Grenzen (z. B. liegt Q0006, Bezugszeit 1089–1700, dann davor).

## E-034 – Haustyp `buergerhaus_giebel` belegt

Datum: 2026-12-03. Autor: claude-opus-5-5. Status: **entschieden** durch die
Projektleitung (2026-12-03, im Chat: „Haustyp: ja“; Vorschlag aus `docs/offene_fragen.md` §7).

**Entscheidung:** Die Beschreibung des Typs in `schema/haustypen.yaml` folgt Haupt (Q0011
S. 468–471), Danckwerth (Q0009 S. 139), Braun/Hogenberg (Q0013) und Panten (Q0015 S. 276):
lübsche Art, schmal und sehr tief; Staffelgiebel mit Rundbogenblenden, daneben glatte
Dreiecksgiebel; Gesimse, Maueranker, Blenden, Stromschichten, Sandstein für Zierteile;
hohe Diele, Dielenportal mit Rundbogen, Erker neben dem Eingang (Utlucht), Beischläge;
Variante „massiver Giebel auf Eichenschwelle“ (Westseite der Neustadt). Die Typbeschreibung
ist `wahrscheinlich` (Block `beleg`). Der „Kellerhals“ aus dem Vorschlag ist nicht
übernommen, weil er keine Fundstelle hat.

**Abgrenzung:** Belegt ist der Typ als verbreitete Bauform, nicht die Zuweisung einzelner
Häuser. Die 137 Häuser an Hauptstraßen behalten `haustyp` `historisch_erfunden`, haben aber
jetzt eine Herleitung mit Quellen statt „für Husum unbelegt“
(`tools/haeuser_nach_mejer.py`, `haustyp_attr`).

**Offen für die Darstellung:** Die Giebelformen `staffelgiebel_rundbogenblenden` und
`dreiecksgiebel_glatt` fehlen noch im Teilebaukasten (`blender/bauteile/`).

## E-035 – Massivbau: Material der Haustypen

Datum: 2026-12-03. Autor: claude-opus-5-5. Status: **entschieden** durch die
Projektleitung (2026-12-03, im Chat: „Massivbau: ja“; Frage aus `docs/offene_fragen.md` §8).

**Grundlage:** Pontoppidan: 1767 „alle Husene opførte af Grundmuur“ (Q0012 S. 786);
Danckwerth: nach 1547 „viele grosse steinern Häuser“ (Q0009 S. 139); Haupt: massive Giebel,
Ziegelmauerwerk mit Ankern (Q0011); Braun/Hogenberg: am Stadtrand teils dunklere Häuser,
vielleicht Holz oder Fachwerk (Q0013, Deutung unsicher).

**Entscheidung:**
- `buergerhaus_giebel`: Backstein, Material des Typs `wahrscheinlich`.
- `kleinhaus_trauf`, `bude`, `speicher`: Backstein, `historisch_erfunden` (Herleitung aus
  1767 und 1652). `bude` wird nicht mehr als Fachwerk, sondern hell gemauert dargestellt.
- `laendlich_wohnwirtschaft` und `nebengebaeude` bleiben unverändert: Pontoppidan zählt
  Häuser, und ob Stadtrandhöfe und Wirtschaftsbauten dazugehören, ist offen.
- Bei den Häusern: `material` `erfunden` → `historisch_erfunden` mit Quellen (216 bestehende
  Häuser, künftig über `material_attr` in `tools/haeuser_nach_mejer.py`). Für das einzelne
  Haus und das Stichjahr bleibt es eine Herleitung; die helle Fassung der Kleinhäuser ist
  erfunden.

**Nachtrag 2026-12-03 (claude-opus-5-5):** Q0021 (Pontoppidan, *Theatrum Daniae* 1730,
S. 295: die Stadt „mit schönen steinern Häusern recht wohl bebauet“) ergänzt die Grundlage.
Mit Danckwerth 1652 klammern zwei Belege das Stichjahr ein (E-033). Die Belegstufen bleiben
unverändert: Beide Stellen betreffen die Stadt allgemein, nicht einen Haustyp oder ein
einzelnes Haus. Q0021 steht in `material_beleg` der vier gemauerten Typen und bei den 216
Häusern unter `material`.

## E-036 – Stichjahr 1710

Datum: 2026-12-03. Autor: claude-opus-5-5. Status: **entschieden** durch die
Projektleitung (2026-12-03, im Chat: „ja, stell auf 1710 um“, auf Empfehlung der KI).
Die Anpassungen an Schema und Validator (unten) hat die Projektleitung am 2026-12-03
bestätigt („E-036 bestätigt“).

**Gründe (Empfehlung der KI):** Haustaxierung nach dem Mandat vom 14.11.1710 (Q0007 S. 24)
und Steuerrolle der Professionen, Veranlagung 1710 (V-079), fallen auf das Jahr; die
Bürger-Schatzungen 1702 und 1713 (V-075) liegen nah davor und danach. Krafft ist seit 1709
Archidiakon, Laß (Q0007) berichtet die Jahre ab 1701 Jahr für Jahr, die Garnison mit
Baracken ist belegt. 1700 ist in Husum ein Kriegsjahr (Schanze am 11.4.1700 geschleift,
Graben neu) und hätte einen Stichtag im Jahr verlangt. Dagegen: Bassewitz ist erst ab 1711
Amtmann (das Argument in CLAUDE.md war nicht gedeckt), die Karte von 1692 liegt näher an
1700, der Rathaus-Umbau 1702 ist nur vom Autor datiert, der Deich am Porrenkoog ist 1710
in der Schadenszeit.

**Umsetzung:**
- `projekt.yaml`: `stichjahr: 1710`, `stichjahr_status: entschieden`. CLAUDE.md angepasst.
- Personen: `anwesend_stichjahr` bei allen 77 Personen nach dem in der Begründung
  vorbereiteten „Kandidat 1710“ gesetzt (44 Werte geändert, Historie erhalten).
- Features: 13 Attribute mit vorbereiteter Alternative für 1710 getauscht; der Zustand
  für 1700 steht jetzt unter `alternativen` (GEB-0001 `emporen`, `buecherschrank`; GEB-0004
  `bauzustand`, `raumaufteilung`; GEB-0302, GEB-0311 `bauzustand`; GEB-0318, GEB-0319,
  GEB-0320, GEL-0010, WAS-0010 `existenz_stichjahr`; GEL-0001 `zustand`; WAS-0004
  `zustand`). GEL-0001 `einfriedung` bleibt (Höhe null, Erhöhung undatiert).
- STA-0003 (Bestattungen 1700): `gesichert` → `wahrscheinlich`, weil das Bezugsjahr vom
  Stichjahr abweicht.

**Bestätigt – Anpassungen an Regel 9 (`tools/validate.py`, `schema/attribut.schema.json`):**
1. Eine Quellenreferenz kann eine eigene `bezugszeit` tragen, wenn sich die Fundstelle auf
   eine andere Zeit bezieht als die Quelle im Register (Laß' „jetzo annoch stehende“ =
   1750 in Q0006 mit Bezugszeit 1089–1700). Verwendet bei GEB-0298 (`existenz_stichjahr`,
   `lage`, `nutzung`: 1571–1750) und GEB-0004 `material` (1601–1750).
2. Regel 9 prüft keine zeitlosen Angaben: `name`, `name_normiert`, `lebensdaten`,
   `bauzeit`, `familie`.
3. Bei Personen prüft Regel 9 nur, wenn `anwesend_stichjahr` true ist. Abwesenheit folgt
   aus Ereignissen davor oder danach (Tod, Zuzug), und Angaben zu abwesenden oder
   ungeklärten Personen beschreiben nicht den Zustand im Stichjahr.

**Nachtrag 2026-12-03:** Statistiken geprüft; einzig STA-0010 (Bestattungen 1710) hat das
Bezugsjahr 1710 und ist nach Bildprüfung `gesichert`. Reihe 1707–1713 ergänzt (STA-0094 bis STA-0099). Datei- und Projektnamen mit „1700“ bleiben.

## E-037 – Dachdeckung als eigenes Attribut

Datum: 2026-12-03. Autor: claude-opus-5-5. Status: **entschieden** durch die Projektleitung
(2026-12-03, im Chat: „E-037 bestätigt“). Anlass: Einarbeitung von Q0022 (Voss).

**Problem:** Bei den parametrischen Häusern stand die Deckung im Attribut `dach` zusammen
mit der per Seed gezogenen Neigung. Das ganze Attribut war deshalb `erfunden`, obwohl es
für die Deckung Quellen gibt.

**Entscheidung:**
- Neues Attribut `dachdeckung` (Wert z. B. `ziegel`, `reet`) mit eigener Belegstufe;
  `dach` behält Form, Neigung und Firstrichtung. Bei 286 Häusern umgestellt, der alte Wert
  steht in der `historie` von `dach`.
- Ziegel: `historisch_erfunden` nach Voss (Q0022 S. 6: nach 1549 „alle Strohdächer“
  ersetzt), mit Widerspruch aus dem Reskript von 1754 (Q0008 S. 281, nur OCR), das noch
  weiche Dächer voraussetzt. Andere Deckungen bleiben `erfunden`.
- Erzeugung über `dachdeckung_attr()` in `tools/feature_io.py` (genutzt von
  `haeuser_nach_mejer.py` und `platzhalter_aus_osm.py`). `export_unity.py` und
  `blender/build.py` lesen `dachdeckung` und fallen auf `dach.deckung` zurück.
- In Unity bleibt das Dachteil mit dem Attribut `dach` verknüpft (Belegstufen-Modus); die
  Deckung erscheint in der Attributliste.

**Begründung:** Belegstufen gelten je Attribut. Ein besser belegter Teil soll nicht von
einem zufällig gestreuten Teil im selben Attribut nach unten gezogen werden.

## E-038 – Datierte Bürgerhäuser als eigene Features, Lage über heutige Hausnummern

Datum: 2026-12-04. Autor: claude-opus-5-5. Status: **entschieden** durch die Projektleitung
(2026-12-04, im Chat: „Datierte Bürgerhäuser: Sehr wertvoll, bitte als features aufnehmen. auch
wenn wir deren genaue Lage vermutlich erstmal nur „historisch erfinden“ können.“). Die
Umsetzung im Einzelnen (Ersatz der Reihenhäuser, Belegstufen) ist ein Vorschlag von
claude-opus-5-5 und liegt der Projektleitung zur Prüfung vor.

**Problem:** Q0029 (1939) nennt Bürgerhäuser mit Jahreszahlen vor 1710 nach der
Hausnummerierung von 1939. Eine Konkordanz der Nummern von 1939 zu Grundstücken um 1710 liegt
nicht vor. An den Hauptstraßen stehen im Modell schon generierte Reihenhäuser (E-026).

**Entscheidung:**
- 20 Häuser als eigene Features GEB-0325 bis GEB-0344, Haustyp `buergerhaus_giebel`.
  Aufgenommen ist jedes Haus mit einer Jahreszahl vor 1710 am Bau (Maueranker, Wappen,
  Wetterfahne, Beischlag, Kaminsturz) oder einer Stildatierung vor 1700 in Q0029, dazu das
  Hoyersche Haus (1523 bis 1852). Nicht aufgenommen: undatierte Häuser (Großstraße 13,
  Markt 6, Markt 8), Häuser mit Jahreszahlen nach 1710 (Hohlegasse 4: 1712).
- **Lage `historisch_erfunden`:** Die Hausnummer von 1939 wird der heutigen gleichgesetzt; der
  Punkt ist der Schwerpunkt des heutigen Gebäudes mit dieser Adresse im OSM-Auszug (Q0003) oder
  zwischen Nachbarnummern interpoliert. Bestätigt ist die Gleichsetzung nur für Haus Werner
  (Großstraße 18 in Q0029 und OSM). Haupts Nummern von 1887 weichen ab (Werner 1887 Nr. 30).
- **Ersatz von Reihenhäusern:** Liegt an der Stelle ein generiertes Reihenhaus nach Mejer, übernimmt
  das datierte Haus dessen Grundriss und Front; das Reihenhaus bekommt
  `existenz_stichjahr: false` (Regel 7, alter Wert in der Historie). Betroffen: 11 Häuser.
  An Straßen ohne Reihen (Neustadt, Osterende, Wasserreihe, Westerende, Markt) wird ein
  Rechteck nach Seed gesetzt, ausgerichtet an der modellierten Straße oder an den heutigen
  Nachbarhäusern.
- **Belegstufen:** `existenz_stichjahr` ist `gesichert`, wenn eine Jahreszahl fest am Bau sitzt
  (Maueranker, Wappen über dem Portal, Wetterfahne) und der Bau 1939 noch stand oder erst
  nach 1710 abgebrochen wurde (Klammer, E-033). Bei versetzbaren Teilen (Beischläge,
  Kaminstürze, Portale) und bei Stildatierungen gilt `wahrscheinlich`. Giebel, Stellung und
  Haustyp sind `wahrscheinlich` (beschrieben ist der Zustand 1939 oder vor dem Abbruch),
  Maße bleiben `erfunden`.
- Neue Attribute: `bauzeit` (Jahr und Angabe), `datierte_bauteile`, `giebel` (Form und
  Beschreibung; der Low-Fi-Build zeigt sie noch nicht), `lage.wert.adresse_1939`.

**Begründung:** Die Maueranker sind die einzigen Befunde am Bau, die den Bestand einzelner
Häuser im Stichjahr belegen. Ihre Lage ist unsicher, ihre Existenz nicht. Ein generiertes
Reihenhaus an derselben Stelle wäre eine Doppelung.

**Folgen:** Eine Konkordanz (Brandkataster, Stadtplan um 1939, Haupts Nummern von 1887) würde
die Lage von `historisch_erfunden` auf `wahrscheinlich` heben (`docs/offene_fragen.md` §15).


**Nachtrag 2026-12-04 (claude-opus-5-5, Q0031):** Die Denkmalliste 2022 bestätigt für fünf
Häuser die Gleichsetzung der Nummern; deren Lage steht jetzt auf `wahrscheinlich`. Dasselbe
Verfahren gilt für Häuser, die erst die Denkmalliste datiert (GEB-0345 bis GEB-0351): Lage
`wahrscheinlich` über die heutige Adresse (das Haus steht dort noch), Existenz im Stichjahr
`wahrscheinlich` (Datierung „im Kern“ oder „bez.“ ohne Beleg), Gestalt aus dem Zustand 2022
höchstens `wahrscheinlich`, sonst nach Haustyp erfunden. Statt `adresse_1939` trägt die Lage
dann `adresse_heute`.

## E-039 – Modellgebiet: heutiges Stadtgebiet Husum

Datum: 2026-12-04. Autor: claude-opus-5-5. Status: **entschieden** durch die Projektleitung
(2026-12-04, im Chat: „ich würde gerne grob das heutige stadtgebiet von Husum vorsehen, also
inkl. Schobüll und dem damaligen Osterhusum, ohne Mildstedt“; Umsetzung nach Vorschlag von
claude-opus-5-5 freigegeben: „lege das so an und registriere den entsprechenden OSM-Ausschnitt
als Quelle“).

**Problem:** Das Modell war räumlich nicht abgegrenzt. Faktisch reichte es so weit wie Mejers
Stadtplan (Q0001) und der OSM-Auszug Q0003. Orte am Rand (Osterhusum, Harringhof, Wassermühle,
Ziegeleien, Schobüll) ließen sich nicht eindeutig zuordnen.

**Entscheidung:**
- **Modellgrenze** ist das heutige Stadtgebiet der Stadt Husum (Gemeindeschlüssel 01054056)
  einschließlich Schobüll, ohne Mildstedt. Die Geometrie stammt aus der OSM-Gemeindegrenze
  (Q0032, Relation 1405432) und wird mit `tools/modellgrenze.py` nach
  `gis/modellgrenze.geojson` (EPSG:25832, 25,77 km²) geschrieben. Einstellung in
  `projekt.yaml` → `modellgebiet`.
- Die Modellgrenze ist eine **Projektgrenze, keine historische Aussage**. Sie trägt keine
  Belegstufe und erscheint im Modell nicht als Feature.
- **Neues Attribut `jurisdiktion`** (in `schema/attribut.schema.json` beschrieben): zu welchem
  Rechtsbezirk ein Ort im Stichjahr gehörte, mit eigener Belegstufe. Werte `stadt` (innerhalb
  der Stadtgrenze, GEL-0011), `amt` (Amt Husum: Dörfer, Höfe, Schlossgrund und andere
  Amtsgründe), `sonstige`. So wird nicht der Eindruck erweckt, Schobüll oder Osterhusum hätten
  1710 zur Stadt gehört.
- **Detailstufen:** Die bebaute Stadt wird wie bisher Gebäude für Gebäude modelliert. Im übrigen
  Modellgebiet (Umland) zunächst nur Dörfer und Höfe als Punkte, Wege, Deiche, Gewässer,
  Mühlen und Kirchen; das Gelände grob.

**Begründung:** Die heutige Gemeindegrenze ist eindeutig, amtlich und nachprüfbar. Sie umfasst
die Orte, die 1710 wirtschaftlich zur Stadt gehörten (Mühlen, Ziegeleien, Fennen, Höfe), ohne
das Modell auf das ganze Amt auszudehnen. Die gestaffelten Detailstufen verhindern, dass auf
rund 25 km² vor allem erfundene Flächen entstehen.

**Folgen:**
- Weite Teile im Westen sind später eingedeichte Köge; dort zeigt das Modell 1710 Watt oder
  Vorland. Die Deichlinie von 1710 wird zur offenen Frage (`docs/offene_fragen.md` §17).
- Erstes Feature des Umlands: GEB-0352, Hof der Hardesvögte in Osterhusum (Harringhof).
- `jurisdiktion` wird für bestehende Features schrittweise nachgetragen, zuerst für Orte am
  Stadtrand und Amtsgründe (Momsen, Q0028 S. 37, 44, 52).
- Q0003 bleibt für die Innenstadt in Gebrauch; Verweise werden nicht umgestellt.

## E-040 – Aufteilung in Forschungs-, Welt- und Spiel-Repository mit versionierten Paketen

Datum: 2026-12-12. Autor: claude-opus-5-5. Status: **Grundsatz entschieden** durch die
Projektleitung (2026-12-12, im Chat: drei Repositories für Forschung, ergänzte Welt und Spiel;
„Deine Regeln zur Aufteilung der Features nach Belegstufen finde ich sinnvoll. Jedes Repository
sollte eigene Packages mit Versionierung veröffentlichen und Updates downstream sollten dann
bewusst passieren.“). Die Einzelheiten unten, soweit nicht so zitiert, sind **vorgelegt**.

**Problem:** Belegtes und Erfundenes stehen in denselben Feature-Dateien, oft im selben Feature
(Stand 2026-12-12: 410 Features, davon 26 vollständig belegt, 94 gemischt, 290 ohne belegtes
Attribut; bei 294 ist schon die Existenz im Stichjahr erfunden). Die harten Regeln sind für die
Forschung gemacht und stehen dem Ergänzen im Weg. Spielcode und große Binärdateien (`unity/`
370 MB) liegen neben den Daten.

**Entscheidung (Grundsatz):**
- **Drei Repositories**, Datenfluss nur in eine Richtung:
  1. *Forschung*: Quellen, Exzerpte, Auswertung; nur Belegtes.
  2. *Welt*: ein mögliches, vollständiges Husum 1710; ergänzt die Forschung um Erfindungen.
  3. *Spiel*: macht aus der Welt ein Spiel (Engine offen, im Gespräch: Unreal).
- **Grenze nach Belegstufe:** Ins Forschungs-Repo gehören Attribute mit `gesichert` oder
  `wahrscheinlich`, ins Welt-Repo Attribute mit `historisch_erfunden` oder `erfunden`.
  Gemischte Features werden geteilt: Der belegte Kern behält seine ID in der Forschung, die
  Welt ergänzt ihn über dieselbe ID.
- **Versionierte Pakete:** Jedes Repository veröffentlicht seine Ergebnisse als versioniertes
  Paket. Das nachgelagerte Repository bindet eine **feste Version** ein. Ein Upgrade ist eine
  **bewusste Entscheidung** mit Migration der eigenen Daten, nie ein automatisches Nachziehen.

**Einzelheiten (vorgelegt):**
- **Lücken sind Daten:** Die Forschung erfasst ausdrücklich, was unbekannt ist (Wert `null`
  mit Begründung). Daraus entsteht die Arbeitsliste der Welt.
- **Vorrang:** Belegte Werte gehen vor. Die Welt überschreibt sie nicht. Hält die Welt einen
  belegten Wert für falsch, meldet sie das an die Forschung, wie bei
  `docs/quellen_vorschlaege.md`, und ändert ihn nicht selbst.
- **Herkunft bleibt erhalten:** Das Zusammenführen in der Welt erzeugt die vollständige Welt.
  Jedes Attribut behält dabei Belegstufe, Autor, Quellen und Herkunft (Repository und
  Paketversion), damit der Belegstufen-Modus im Spiel weiter funktioniert.
- **IDs:** Die Forschung vergibt `GEB-0001` usw., die Welt einen eigenen Bereich (Vorschlag
  `GEB-W0001`). IDs werden in keinem Repository wiederverwendet.
- **Versionsnummern** nach Semantic Versioning, auf Daten übertragen:
  - MAJOR: Schemabruch, entfernte oder zusammengelegte IDs.
  - MINOR: neue Features oder Attribute, geänderte Werte oder Belegstufen.
  - PATCH: Korrekturen ohne inhaltliche Wirkung (Tippfehler, Fundstellen-Format).

  Zu jedem Release gehören ein Changelog und eine maschinenlesbare Änderungsliste (neue,
  geänderte, entfernte IDs und Attribute mit altem und neuem Wert).
- **Upgrade-Werkzeug** im Welt-Repo: Es vergleicht die eingebundene mit der neuen
  Forschungsversion und listet auf:
  - Erfindungen, die jetzt belegt sind; sie entfallen und kommen in die `historie`.
  - Erfindungen, die neuen Belegen widersprechen.
  - Entfernte oder zusammengelegte IDs.
  - Nötige Schemamigrationen.

  Das Upgrade ist ein eigener Commit mit Changelog-Eintrag. Dasselbe gilt zwischen Welt und
  Spiel.
- **Schema:** Das gemeinsame Attributschema und die Belegstufen-Definition liegen in der
  Forschung und werden mit ihrem Paket versioniert. Die Welt erweitert das Schema, ändert es
  aber nicht. Der geplante Wechsel auf die Apollonio-Skala ist damit ein MAJOR-Release der
  Forschung.
- **Zuordnung der heutigen Inhalte:**

  | Repository | Inhalt |
  |---|---|
  | Forschung | Quellenregister, Exzerpte, GIS und Georeferenzierung, belegte Personen, Statistik, Schema, `validate.py`, `report.py`, methodische Entscheidungen |
  | Welt | Haustypen, Seeds, erfundene Features und Attribute, NPC-Generator, generierte Personen, `darstellung` |
  | Spiel | Engine-Projekt und Spielmechanik |

  Die Blender-Pipeline gehört zur Welt oder zum Spiel. Vorschlag: zur Welt, mit einem neutralen
  Austauschformat (JSON plus glTF oder FBX mit Belegstufen als Metadaten). Dann ist die
  Engine austauschbar.

**Entschieden am 2026-12-12 (Projektleitung, im Chat), vorher offen:**
1. **Paketform:** Git-Tags mit Release-Archiv („Git Tags mit Release-Archiv klingen gut“).
   Vorschlag zur Umsetzung: Ein Archiv je Tag enthält die Daten, das Schema, ein Manifest mit
   SHA-256 je Datei und die maschinenlesbare Änderungsliste.
2. **Öffentlichkeit:** Die Repositories dürfen öffentlich werden. Geschützte oder
   problematische Werke bleiben in einem lokalen, von Git ausgeschlossenen
   **Workbench-Ordner** („Die Quellen sind ohnehin nur während der Arbeitssessions nötig und
   können einfach in einem lokal ignorierten Folder gesammelt werden“). Die Datenqualität
   leidet nicht, weil die Daten ihre Quellen über Register-ID und Fundstelle referenzieren,
   egal wo die Datei liegt.
3. **Engine:** Offen und für jetzt unerheblich. Der bestehende Unity-Teil wird unverändert in
   ein eigenes Repository abgespalten und ruht, bis Hardware für die Spielentwicklung da ist.

**Umsetzung (vorgelegt):**
- **Workbench:** Alle Dateien aus `quellen/dateien/` kommen nach `workbench/quellen/`
  (gitignored), nicht nur die geschützten. So entfällt die Rechteprüfung Datei für Datei, und
  gemeinfreie Digitalisate sind über ihre URL im Register ohnehin erreichbar. Das Register
  behält Dateinamen und SHA-256. Der Validator prüft Hash und Unveränderlichkeit (Regel 10),
  wenn die Datei lokal vorliegt, und sonst nur den Registereintrag. Abgeleitete Bilder
  geschützter Werke gehören ebenfalls in die Workbench (z. B.
  `gis/georef/Q0039_vorsatz_*.jpg`). Exzerpte bleiben im Repository; Zitate darin bleiben kurz
  (Zitatrecht).
- **Git-Historie:** Vor der ersten Veröffentlichung wird die Historie jedes neuen Repositorys
  mit `git filter-repo` bereinigt, damit keine Quelldatei mehr in einem alten Commit steckt.
  Das bisherige Repository bleibt als privates Archiv unverändert erhalten.
- **Reihenfolge:**
  - A. *Spiel abtrennen* (**erledigt 2026-12-12**, Repository `husum-1710-spiel`): `unity/` und `tools/build_unity.sh` mit ihrer Historie in ein
    eigenes Repository. `blender/build.py` und `tools/export_unity.py` schreiben künftig nach
    `export/` (gitignored, Inhalt des Release-Archivs) statt in das Unity-Projekt.
  - B. *Workbench einrichten* (**erledigt 2026-12-12**): Quelldateien verschieben, Werkzeuge auf den neuen Pfad
    umstellen, Validator anpassen.
  - C. *Forschung und Welt teilen* (**erledigt 2026-12-12**, `husum-1710-forschung` und `husum-1710-welt`): per Skript nach Belegstufe. Abnahme: Das Zusammenführen
    ergibt Attribut für Attribut dieselbe Welt wie vorher.
  - D. *Veröffentlichen* (**erledigt 2026-12-12**: github.com/smichaelsen/husum-1710-forschung, -welt, -spiel, je mit Release v0.1.0 bzw. v0.1.1 beim Spiel): Historie bereinigen, erste Tags (`v0.1.0`), Release-Archive, Push.
    Ziel (Konto, Namen) legt die Projektleitung fest.

**Begründung:** Getrennte Repositories erlauben eigene Regeln und Prüfungen je Aufgabe, eine
zitierfähige Veröffentlichung der Forschung und eine austauschbare Engine. Feste Versionen mit
bewusstem Upgrade verhindern, dass neue Belege die Welt unbemerkt verändern. Jede Ersetzung
einer Erfindung durch einen Beleg wird dadurch selbst zu Paradaten.
