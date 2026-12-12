# Changelog

Neueste Einträge oben. Pro eingearbeiteter Quelle ein Eintrag mit
Vorher/Nachher-Statistik (`uv run tools/report.py --vergleich <commit-vorher>`).

## 2026-12-12 – Lizenzen, Release v0.1.1

Autor: claude-opus-5-5. Auf Entscheidung der Projektleitung.

- Code (`tools/`, `gis/projekt_erzeugen.py`) unter MIT (`LICENSE`), Daten und Texte unter
  CC BY 4.0 (`LICENSE-DATEN.txt`); Übersicht und Ausnahmen in `LIZENZ.md`.
- Ausnahmen: aus OpenStreetMap übernommene Geometrien (Q0002, Q0003, Q0032) bleiben ODbL 1.0;
  Zitate in Exzerpten fallen nicht unter CC BY.
- Release v0.1.1 enthält die Lizenzdateien; inhaltlich unverändert gegenüber v0.1.0.

## 2026-12-12 – Veröffentlicht (E-040, Schritt D)

- Forschung: https://github.com/smichaelsen/husum-1710-forschung, Release v0.1.0 (Archiv
  mit MANIFEST.yaml; keine Quelldateien).
- Welt: https://github.com/smichaelsen/husum-1710-welt, Release v0.1.0 auf Forschung v0.1.0.
- Spiel: https://github.com/smichaelsen/husum-1710-spiel, v0.1.1 baut gegen Welt v0.1.0
  (`welt.lock`); Build und Selbsttest OK.

## 2026-12-12 – Teilung in Forschung und Welt (E-040, Schritt C)

Autor: claude-opus-5-5. Auf Entscheidung der Projektleitung (E-040).

Ab hier ist dies das Forschungs-Repository `husum-1710-forschung`. Die Historie bis zur
Teilung teilt es mit `husum-1710-welt`; Quelldateien, Museumsfotos und das Unity-Projekt
sind aus der gesamten Historie entfernt (`git filter-repo`). Die Quelldateien selbst liegen
lokal in `workbench/`.

- **Teilung** nach Belegstufe mit `tools/teilen_e040.py` (Skript in der Historie, Commit
  vor der Teilung):
  - 19 Features vollständig hier.
  - 97 Features geteilt: Der belegte Kern bleibt hier, mit einer Beschreibung aus den Texten
    der belegten Attribute; Erfundenes, `modell` und `seed` gehen in die Welt.
  - 294 Features ganz in die Welt, weil ihre Existenz nicht belegt ist. Ihre IDs stehen in
    `schema/ids_welt.yaml`. Fünf davon tragen Attribute, die nur unter der Annahme der
    Existenz `wahrscheinlich` sind: GEB-0309 und GEB-0310 `bautyp`, STR-0019 `verlauf`,
    WAS-0010 `verlauf` und `abmessungen`.
  - 85 Personen hier, ihre 98 erfundenen Attribute in der Welt.
  - Alle 122 Statistiken hier.
- **Abnahme:** Forschung und Welt zusammengeführt (`tools/zusammenfuehren.py` im
  Welt-Repository) ergeben alle 617 Dateien inhaltlich identisch zum Stand vor der Teilung.
- **Validator** mit Rolle `forschung`: Erfundenes, `modell`, `seed`, `darstellung`,
  generierte Personen und abgegebene IDs sind Fehler.
- **Entfernt**, weil sie zur Welt gehören: `blender/`, `beschreibung/`,
  `tools/export_unity.py`, `tools/platzhalter_aus_osm.py`, `tools/haeuser_nach_mejer.py`.
- **Neu:** `tools/release.py` für Release-Archive, README.

Belegstufen (`report.py`):

| Belegstufe | vorher (gemeinsam) | Forschung |
|---|---|---|
| `gesichert` | 314 | 314 |
| `wahrscheinlich` | 755 | 750 |
| `historisch_erfunden` | 1383 | 0 |
| `erfunden` | 1866 | 0 |
| **gesamt** | 4318 | 1064 |

## 2026-12-12 – Workbench für Quelldateien (E-040, Schritt B)

Autor: claude-opus-5-5. Auf Entscheidung der Projektleitung (E-040).

- Alle 125 Dateien aus `quellen/dateien/` liegen jetzt in `workbench/quellen/` (gitignored,
  nur lokal). Die abgeleiteten Kartenbilder von Q0039 liegen in `workbench/abgeleitet/`.
- Neue Datei `quellen/pruefsummen.sha256` mit der SHA-256 jeder Quelldatei. Prüfen lässt sie
  sich mit `shasum -a 256 -c quellen/pruefsummen.sha256`.
- Pfade im Register, im Schema, in den Exzerpten, Passpunktdateien und Werkzeugen sind
  umgestellt (`workbench/quellen/…`). Changelog und Entscheidungen bleiben als Historie
  unverändert.
- `validate.py` (Regel 10):
  - Jede registrierte Datei braucht eine Prüfsumme.
  - Liegt die Datei lokal vor, muss die Prüfsumme stimmen.
  - Prüfsummen dürfen gegenüber HEAD nicht wegfallen oder sich ändern.
  - Eine fehlende Datei ist kein Fehler mehr.
- `georef.py --geotiff` überspringt Karten, deren Bild lokal fehlt.
- In der Git-Historie stecken die Dateien weiterhin. Sie wird vor der Veröffentlichung
  bereinigt (Schritt D).

## 2026-12-12 – Spiel in eigenes Repository abgespalten (E-040, Schritt A)

Autor: claude-opus-5-5. Auf Entscheidung der Projektleitung (E-040).

- `unity/` und `tools/build_unity.sh` liegen mit ihrer Historie (9 Commits, per
  `git filter-repo`) im neuen Repository `husum-1710-spiel`.
- `blender/build.py` und `tools/export_unity.py` schreiben nach `export/` (gitignored): JSON,
  Landmarken- und Häuser-FBX. Das ist der Inhalt des künftigen Release-Archivs der Welt. Die
  FBX-Pfade im JSON bleiben auf `Assets/Husum/Generiert/` bezogen.
- Die Zuordnung von Texturen zu Materialien gehört zur Darstellung. Sie fehlt im Export und
  wird im Spiel ergänzt (`tools/texturen_einbinden.py` dort).
- Probe: Der Unity-Build im Spiel-Repository aus `export/` mit Selbsttest ergibt `OK`.
- Keine Änderung an Features; die Belegstufen-Statistik ist unverändert.

## 2026-12-09 – Q0039: Flurkarten der Vorsatzblätter georeferenziert

Autor: claude-opus-5-5. Auf Entscheidung der Projektleitung („erstmal den Stand von 1990“,
`offene_fragen.md` §20).

- Kartenbilder verlustfrei aus dem Auswahl-PDF gezogen (`gis/georef/Q0039_vorsatz_vorn.jpg`,
  `…_hinten.jpg`, eingebettete JPEGs unverändert).
- Passpunkte automatisch: OSM-Gebäudeumrisse (Q0003) werden einzeln über die Karte geschoben,
  bis ihre Kanten auf Kartenlinien liegen (Chamfer-Abgleich). Danach folgt eine robuste
  Ausgleichung (RANSAC), die umgebaute Häuser als Ausreißer verwirft. Je Gebäude gibt es
  zwei Ecken als Passpunkt mit OSM-Knoten als Fundstelle, verworfene Gebäude bleiben als
  Prüfpunkte erhalten.
- **Vorn** (Markt bis Plan): Polynom 2. Ordnung, 28 Passpunkte aus 14 Gebäuden. Prüfpunkte:
  RMS 2,0 m; die manuell abgelesenen Kirchenecken weichen 0,1–0,5 m ab, die geschätzte
  Straßeneinmündung am Plan 5,6 m.
- **Hinten** (Plan bis Schöneweg): affin, 24 Passpunkte, Prüfpunkte RMS 1,1 m. Verlässlich
  ist die Passung nur entlang der Süderstraße. Im Norden fehlen Passpunkte, weil die Häuser
  seit 1990 umgebaut wurden.
- `tools/georef.py`: neue Transformation `polynom2` (GDAL `-order 2`) und mehrere Karten je
  Quelle über einen eigenen Namen und den Schlüssel `bild`. `berechnet_am` bleibt erhalten,
  solange sich das Ergebnis nicht ändert (vorher fest eingetragen).
- Die Ebenen sind im QGIS-Projekt; `tools/gis_aktualisieren.sh` erzeugt sie mit.
- Keine Änderung an Features, die Belegstufen-Statistik ist unverändert. Die Parzellen sind
  noch nicht digitalisiert (§20).

## 2026-12-09 – Q0039: neue Features Süderstraße 97, Klostergang, Luusmarkt, Faule Rinne

Autor: claude-opus-5-5. Auf Entscheidung der Projektleitung (`offene_fragen.md` §20).

- **GEB-0353–0355:** drei Kleinhäuser an der Stelle des Handwerkerhauses Süderstraße 97 („um 1735
  … drei Grundstücke mit kleinen Häusern“, Q0039 S. 53). Existenz wahrscheinlich, Lage
  historisch_erfunden (heutige Front gedrittelt), Gestalt erfunden (Seed).
- **STR-0020 Klostergang:** Gang vom Kloster über die Süderstraße zu den Lämmerfennen, Verlauf
  nach dem heutigen Fußweg (OSM), alles historisch_erfunden.
- **PLA-0007 Luusmarkt (Kleinmarkt):** Platz mit Pumpe vor Süderstraße 15/17, ohne Fläche.
- **WAS-0012 Faule Rinne:** Wasserlauf von Nordhusum zur Au, ohne Geometrie.
- Foto S. 72/73 als zweite Datei zu Q0039; Tast-Haus (Nr. 13) bleibt ohne Feature.

Belegstufen (`report.py --vergleich d8bdcf4`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 314 (7 %) | 314 (7 %) | +0 |
| `wahrscheinlich` | 752 (18 %) | 755 (17 %) | +3 |
| `historisch_erfunden` | 1362 (32 %) | 1383 (32 %) | +21 |
| `erfunden` | 1846 (43 %) | 1866 (43 %) | +20 |
| **gesamt** | 4274 | 4318 | +44 |
| gewichtet | 0,29 | 0,29 | −0,00 |

## 2026-12-07 – Q0039 Erichsen, Die Husumer Süderstraße (1996)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-032 (Freigabe Projektleitung). Abgelegt ist
eine Auswahl aus den Scans der Projektleitung (`quellen/dateien/Q0039_erichsen_1996_auswahl.pdf`,
15 PDF-Seiten, etwa 29 von rund 100 Buchseiten; S. 64/65 aus einem Foto zugeschnitten). Kunstband,
Zuverlässigkeit gering für alles vor 1900.

- **GEB-0313 Schützenhof:** `existenz_stichjahr` historisch_erfunden → wahrscheinlich (Klammer aus
  Erichsens „Gildehaus aus dem 16. Jahrhundert“ und Laß 1750); `lage` historisch_erfunden →
  wahrscheinlich, jetzt Süderstraße 42 mit Referenzpunkt (OSM way 409968005). Alte Werte in `historie`.
- **GEB-0347 Süderstraße 11:** Q0039 als weitere Quelle bei `existenz_stichjahr` („Töpferhaus“,
  um 1600 Harmen Hansen Potter, Funde mit der Jahreszahl 1629). Stufe unverändert.
- **GEB-0005 Lateinschule:** Q0039 S. 30 (Hielmcrone) als weitere Quelle bei `lage`; Bildunterschrift
  S. 65 als Scheinwiderspruch dokumentiert. Stufe unverändert.
- **STR-0004 Süderstraße:** „Papenstraat“ für den Westteil unter `name_stichjahr.widersprueche`;
  Beschreibung um Fernweg und Handwerkerstraße ergänzt (Hielmcrone, ohne Belege).
- Neuer Quellenhinweis V-166 (Fundbericht Süderstraße 11); Rückfragen in `offene_fragen.md` §20.

Belegstufen (`report.py --vergleich bee9280`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 314 (7 %) | 314 (7 %) | +0 |
| `wahrscheinlich` | 750 (18 %) | 752 (18 %) | +2 |
| `historisch_erfunden` | 1364 (32 %) | 1362 (32 %) | −2 |
| `erfunden` | 1846 (43 %) | 1846 (43 %) | +0 |
| **gesamt** | 4274 | 4274 | +0 |
| gewichtet | 0,29 | 0,29 | +0,00 |

## 2026-12-05 – Q0038 Nissenhaus, Ausstellungstafeln (fotografiert 2026)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-159 (Freigabe Projektleitung). Die 25 Fotos
sind von `quellen/eingang/2026-12-05_nissenhaus/` nach `quellen/dateien/Q0038_nissenhaus_*.jpg`
verschoben; die Übersicht ist jetzt das Exzerpt `quellen/exzerpte/Q0038.md`. Der Ordner
`quellen/eingang/` ist wieder leer und entfällt.

- **GEB-0294–0297 `bautyp`:** Bockmühle Ockholm (Tafel und Modell) als Vergleichsbau für die
  Gestalt ergänzt. Stufe bleibt wahrscheinlich.
- **`schema/haustypen.yaml`, `laendlich_wohnwirtschaft`:** neuer Block `regionalform_beleg`
  (wahrscheinlich): Kandidaten Geesthardenhaus und utlandfriesisches Langhaus, Haubarg und
  Hallenhaus unwahrscheinlich; Marschhaus um 1710 als Ständerbau auf Findlingen.
  `regionalform` selbst bleibt null, bis Kühnast (V-160) gelesen ist.
- Belegstufen der Features unverändert.

## 2026-12-05 – Museumsbesuch Nissenhaus: Hinweise gesichtet (V-159–V-165)

Autor: claude-opus-5-5. Fotos der Projektleitung (25 Bilder) unter
`quellen/eingang/2026-12-05_nissenhaus/` mit Übersicht (README). **Nicht registriert.**

- Neue Vorschläge: V-159 Ausstellungstafeln, V-160 Kühnast 2000 (hohe Priorität), V-161
  Bantelmann 1995, V-162 Wolf 1940, V-163 Hinrichs (Ms.), V-164 Ostenfelder Bauernhaus,
  V-165 Berend Cornelissen. V-010 ergänzt.
- Rückfragen in `offene_fragen.md` §19 (Registrierung der Tafeln, Regionalform der ländlichen
  Häuser, Graupenmühle bei Osterhusum, Kanzel der Marienkirche, Ausstattung Innenräume).
- Neuer Ordner `quellen/eingang/` für geliefertes, noch nicht registriertes Material.
- Features und Belegstufen unverändert.

## 2026-12-05 – Mejers Windmühlensymbole geprüft (§18)

Autor: claude-opus-5-5. Auf Anweisung der Projektleitung.

- **GEB-0294–0297 `bautyp`:** Mejers Symbole im unkolorierten Exemplar Q0009 (Scan 113)
  vergrößert betrachtet. Sie zeigen ein Mühlenhaus mit Giebeldach auf einem Bock mit
  Streben, ohne Turm und Kappe, also ein Bockmühlen-Zeichen. Q0009 ist als Quelle ergänzt.
  Die Stufe bleibt `wahrscheinlich`, weil die Karte 1651 zeigt und die Zeichen klein und
  gleichförmig sind.
- Belegstufen unverändert.

## 2026-12-05 – Q0037 Petersen, Geschichte der Mühlen zwischen Eider und Königsau (1988)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-157 (Freigabe Projektleitung). Fotos der
Projektleitung (Umschlag, Impressum, S. 78–81, 236–239, 252–253) unter `quellen/dateien/`,
Exzerpt `quellen/exzerpte/Q0037.md`.

- **GEB-0294–0297 Windmühlen:** neues Attribut `bautyp: Bockmühle` (wahrscheinlich). Holländer
  kommen im Raum Schleswig erst um 1704 auf, der erste im Amt Husum 1711 bei Hattstedt. Bei
  GEB-0294 zusätzlich die Bockmühle „im Norden der Stadt“ von 1862.
- **GEB-0293 Wassermühle:** `bauzeit` 1587 zusätzlich durch Q0037 gestützt (nach von Schröder);
  `zugehoerige_windmuehlen`: Widerspruch (drei statt vier Windmühlen), Wert unverändert.
- **WAS-0007 Mühlenteich:** `abmessungen`: Widerspruch (3 km, 100 ha vor 1867 gegenüber einer
  Viertelmeile bei Danckwerth und Laß), Wert unverändert.
- Neu V-158 (Mühlenakten im LASH nach Petersen), Rückfragen in `offene_fragen.md` §18
  (Stampfmühle bei Rosendahl 1691–1706, Zahl der Windmühlen, Bautyp).

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 314 (7 %) | 314 (7 %) | +0 |
| `wahrscheinlich` | 746 (17 %) | 750 (18 %) | +4 |
| `historisch_erfunden` | 1364 (32 %) | 1364 (32 %) | +0 |
| `erfunden` | 1846 (43 %) | 1846 (43 %) | +0 |
| **gesamt** | 4270 | 4274 | +4 |
| gewichtet | 0.29 | 0.29 | +0.00 |

## 2026-12-05 – Deiche und Porrenkoog aus Q0032 ergänzt (§17 c, d)

Autor: claude-opus-5-5. Auf Anweisung der Projektleitung.

- **WAS-0004 `verlauf`:** Die zweite Linie (Band südlich der Au, aus Q0001 extrapoliert) ist durch
  den heutigen Südermarsch-Deich aus Q0032 ersetzt, 1,8 km im Modellgebiet, mit dem Bogen um die
  Halbmondwehle. Der alte Wert steht in `historie`.
- **GEL-0002 `lage`:** Die Fläche des Porrenkoogs reicht jetzt bis an den alten Deich und die
  Geest bei Hockensbüll: Stadtteil Porrenkoog ohne den späteren Dockkoog, 324 ha. Vorher endete
  sie am Blattrand von Q0001.
- Belegstufen unverändert (beide Attribute bleiben historisch_erfunden).

## 2026-12-04 – Q0033–Q0036 Deichliteratur (Wohlenberg 1991 und 1989, Meier 2011, Dittmer 1953)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-143, V-144, V-146, V-147 (Freigabe
Projektleitung). PDFs aus BAW HENRY (CC BY-NC-ND 4.0) unter `quellen/dateien/`, Exzerpte.

- **WAS-0004 Seedeich:**
  - `verlauf`: dritte Linie für den Porrenkoog-Seedeich von der Kleikuhle bis Hockensbüll,
    aus den heutigen Deichen (Q0032). Begründet mit Mejer 1642, dem Protokoll 1798 und dem
    Grabungsbefund 1977 (Q0033). Bleibt historisch_erfunden, weil das Stück am Nordufer der Au
    eine gerade Verbindung ist.
  - `bauweise`: historisch_erfunden → wahrscheinlich. Stackdeich mit Bollwerk, belegt durch
    Deichprotokolle 1653/1658 und 1747/1767; 1747 hatte der Deich 937 Ruten, davon 712 mit
    Bollwerk.
  - `existenz_stichjahr` um Mejer 1642 und 1798 ergänzt. Das südliche Band gilt jetzt als
    wahrscheinlicher Südermarsch-Deich.
  - `zustand`: Widerspruch zum Ort des „halben Monds“.
- **GEL-0002 Porrenkoog:** `nutzung` historisch_erfunden → wahrscheinlich (Grünland,
  unbesiedelt; Q0033 S. 40).
- **Neu WAS-0011** Wehle zum Halben Mond im Südermarsch-Deich (seit 1483, Q0034).
- **Neu GEL-0014** Purren Koegs Hallig, das Vorland vor dem Porrenkoog-Deich (Mejer 1642;
  später Dockkoog).
- Q0035 nur für die regionale Deichbauweise genutzt. Q0036 betrifft Padelek und Finkhaushallig,
  die außerhalb des Modellgebiets liegen. Die Aussage in §17 und im Q0032-Exzerpt ist
  korrigiert.
- Belegstufen (vorher cbfc2ed → nachher): wahrscheinlich 740 → 746, historisch_erfunden
  1362 → 1364, gesamt 4262 → 4270.

## 2026-12-04 – Modellgebiet (E-039) und Q0032 OSM-Auszug Stadtgebiet

Autor: claude-opus-5-5. Auf Anweisung der Projektleitung.

- **Q0032 registriert:** OSM-Auszug des ganzen Stadtgebiets mit Gemeindegrenze (Relation
  1405432), Datei `quellen/dateien/Q0032_osm_husum_stadtgebiet_2026-12-04.osm.gz`, Exzerpt.
- **E-039:** Modellgrenze = heutiges Stadtgebiet Husum mit Schobüll, ohne Mildstedt;
  `projekt.yaml` → `modellgebiet`; `tools/modellgrenze.py` erzeugt `gis/modellgrenze.geojson`
  (25,77 km²). Alle bestehenden Features liegen innerhalb.
- **Neues Attribut `jurisdiktion`** (Stadt oder Amt im Stichjahr), im Schema beschrieben.
- **GEB-0352** Hof der Hardesvögte in Osterhusum (Harringhof) neu, nach Q0031 und Q0032; ohne
  Grundriss, bis Haustyp und Gestalt geklärt sind.
- Rückfragen in `docs/offene_fragen.md` §17 (Deichlinie 1710, Umland, Teilfläche, Nachtrag
  `jurisdiktion`).
- Belegstufen (vorher 54e1e06 → nachher): wahrscheinlich 735 → 740, historisch_erfunden
  1361 → 1362, gesamt 4256 → 4262.

## 2026-12-04 – Q0031 Denkmalliste Kreis Nordfriesland (2022)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-132 (Freigabe Projektleitung).

- **Hausnummern bestätigt:** Für Markt 1, Markt 3, Neustadt 56, Norderstraße 21 und
  Wasserreihe 21 beschreibt die Denkmalliste unter der heutigen Adresse dasselbe datierte Haus
  wie Q0029 unter der Nummer von 1939. `lage` dieser fünf Häuser: historisch_erfunden →
  wahrscheinlich (alter Wert in `historie`).
- **Norderstraße 21 (GEB-0338):** Beischlagpfosten 1616 „seit dieser Zeit am heutigen
  Standort“. `datierte_bauteile` und `existenz_stichjahr`: wahrscheinlich → gesichert.
- **7 neue datierte Häuser GEB-0345 bis GEB-0351 (nach E-038):** Großstraße 21
  (Schwan-Apotheke, bez. 1656), Norderstraße 3 (Kern 16. Jh.), Süderstraße 11 (um 1600),
  Hohle Gasse 4 (Kern 17. Jh., Umbau 1712), Wasserreihe 31 (Kern 16. Jh.), Neustadt 26 (Kern
  17. Jh.), Osterende 4 (Scharfrichterhaus, Kern 1593). Lage `wahrscheinlich` über die heutige
  Adresse; Gestalt und Maße erfunden. Drei generierte Reihenhäuser entfallen dafür (GEB-0089,
  GEB-0214, GEB-0257, `existenz_stichjahr: false` mit Historie).
- **Rathaus (GEB-0004):** Freitreppe 1702 als weitere Quelle zu `umbauten` und
  `raumaufteilung`; „Aufsetzen des Dachreiters von 1702“ als Widerspruch zu Hielmcrone
  (1809–1812) unter `dachform` und `umbauten`. Modell weiter ohne Dachreiter.
- **Kavalierhaus/Amtshaus (GEB-0321):** neues Attribut `bauzeit` („um 1630“ gegen Hielmcrones
  „nach 1639/1659“), wahrscheinlich.
- Weitere Belege: Schloss Umbau 1751/52 mit Abbruch des Westflügels (GEB-0002), Torhaus bez.
  1612 (GEB-0003), Gasthauskirche 1563–65 (GEB-0006, Widerspruch 1566–77 gegen Voß 1566–71),
  Stuckdecke Markt 1 (Widerspruch zur Datierung in Q0029).

| Belegstufe | vorher (2a596ee) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 312 | 314 | +2 |
| `wahrscheinlich` | 702 | 735 | +33 |
| `historisch_erfunden` | 1341 | 1361 | +20 |
| `erfunden` | 1815 | 1846 | +31 |
| **gesamt** | 4170 | 4256 | +86 |

## 2026-12-04 – Datierte Bürgerhäuser aus Q0029 (E-038, Freigabe Projektleitung)

Autor: claude-opus-5-5. Auf Rückfrage §13 angelegt.

- **20 neue Häuser GEB-0325 bis GEB-0344:** Großstraße 9 (1582), 10, 15, 16, 17 (1685?),
  18 (Haus Werner, 1624), 30 (1635); Markt 1 und 3, 17 (1625), 19 (Beischläge 1605), 30 (1606);
  Neustadt 56 (1675); Norderstraße 21 (Beischläge 1616); Osterende 46 (1701); Süderstraße 46
  (1693), 49 (Kaminsturz 1585); Wasserreihe 21 (1594); Westerende 18 (1692); Hoyersches Haus
  (1523–1852). Existenz bei fest sitzenden Jahreszahlen `gesichert` (Klammer, E-033, 10 Häuser),
  sonst `wahrscheinlich`; Lage `historisch_erfunden` über die heutige Hausnummer (Q0003).
- **11 generierte Reihenhäuser** ausgeschlossen (`existenz_stichjahr: false`, Historie), weil ein
  datiertes Haus ihren Grundriss übernimmt.
- Exzerpt Q0029: Bürgerhaus-Tabelle am Bild nachgelesen (Markt 17 statt „13 oder 19“,
  Großstraße 32 statt 72), Abgleich mit Haupts Nummern von 1887.
- Neue Entscheidung E-038, Rückfragen §15, Vorschläge V-129 bis V-131.

| Belegstufe | vorher (f761952) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 292 (7 %) | 312 (7 %) | +20 |
| `wahrscheinlich` | 616 (16 %) | 702 (17 %) | +86 |
| `historisch_erfunden` | 1266 (32 %) | 1341 (32 %) | +75 |
| `erfunden` | 1722 (44 %) | 1815 (44 %) | +93 |
| **gesamt** | 3896 | 4170 | +274 |
| gewichtet | 0.29 | 0.29 | +0.01 |

## 2026-12-04 – Q0030 Voß, Chronik des Gasthauses zum Ritter St. Jürgen (1902)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-034 mit Freigabe der Projektleitung; Digitalisat
archive.org (`bub_gb_344wAAAAYAAJ`), keine Datei abgelegt. Kapitel VII, X, XII, XV und XVII gelesen,
übrige nach Jahreszahlen 1690–1719 durchsucht.

- **Exzerpt** `quellen/exzerpte/Q0030.md`.
- **GEB-0006 Gasthaus:** `bauzeit` 1531 (`gesichert`) → Kirche 1563–65, Gasthaus 1566–71
  (`wahrscheinlich`); alter Wert in Historie, Krafft/Laß als Widerspruch. Neu `dachreiter`
  („Klockthorn“, Rechnung 1637) und `glocken` (Franziskusglocke, Stundenglocke 1575, Hungerglocke 1686).
  `uhr` belegt seit 1643 im Giebel; `kapelle_raum` mit Kanzel 1635 an der Nordwand und Altar 1641;
  `insassen` mit Speisezahlen 1676–1694 (29–46), Anzahl 1710 weiter `null`; weitere Belege für
  Kirchhof, Glockenhaus 1658 und Giebel 1665/66.
- **GEB-0298:** Widerspruch, „das lange weisse Hauss“ sei das Gasthaus selbst (Rückfrage §14).
- **GEB-0293 Wassermühle:** Widerspruch zur Bauzeit (1590 neu aufgeführt, Amtsrechnung).
- **Dachdeckung (286 Häuser, `tools/feature_io.py`):** Widerspruch Ratsmandat 29.04.1693 gegen das
  Sodenstechen (nach Voß für Strohdachfirste); Wert unverändert.
- **Personen:** Gasthausvorsteher-Liste als Beleg bei PER-0021, -0030, -0033, -0035, -0036, -0037,
  -0042, -0050; neu PER-0084 Friedrich Nummensen (Rechnungsführer 1710, anwesend `gesichert`) und
  PER-0085 Thomas Albertsen (1709); PER-0004 Widerspruch zum Geburtsjahr.
- Rückfragen in `docs/offene_fragen.md` §14.

| Belegstufe | vorher (2a091a0) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 290 (7 %) | 292 (7 %) | +2 |
| `wahrscheinlich` | 608 (16 %) | 616 (16 %) | +8 |
| `historisch_erfunden` | 1264 (33 %) | 1266 (32 %) | +2 |
| `erfunden` | 1720 (44 %) | 1722 (44 %) | +2 |
| **gesamt** | 3882 | 3896 | +14 |
| gewichtet | 0.29 | 0.29 | +0.00 |

## 2026-12-04 – Grenzsteine von 1609 (Q0029, Freigabe Projektleitung)

Autor: claude-opus-5-5. Auf Rückfrage §13 angelegt.

- **Neu GEL-0012** (bei Feldbergstraße 2) und **GEL-0013** (an der Schleswiger Chaussee): Inschrift
  „HA“ unter Krone und „IAH 1609“; Existenz und Inschrift `gesichert` (Klammer 1609/1939, E-033),
  Lage `historisch_erfunden` (Ortsangabe 1939, Koordinate aus dem heutigen OSM-Auszug Q0003),
  Zugehörigkeit zur Stadtgrenze von 1609 (GEL-0011) als Hypothese. Stein 1 liegt etwa 100 m
  westlich der Osterhusumer Wassermühle, passend zum Grenzpunkt „Oster-Husumer hohler Mühlen-Weg“.
- Exzerpt Q0029: Süderstraße 49 statt 48 (am Bild).

| Belegstufe | vorher (1b95d3a) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 286 (7 %) | 290 (7 %) | +4 |
| `wahrscheinlich` | 607 (16 %) | 608 (16 %) | +1 |
| `historisch_erfunden` | 1259 (33 %) | 1264 (33 %) | +5 |
| `erfunden` | 1720 (44 %) | 1720 (44 %) | +0 |
| **gesamt** | 3872 | 3882 | +10 |
| gewichtet | 0.28 | 0.29 | +0.00 |

## 2026-12-04 – Q0029 Die Kunstdenkmäler des Kreises Husum (1939)

Autor: claude-opus-5-5. PDF von der Projektleitung geliefert (UB Heidelberg, DOI
10.11588/diglit.66536), registriert auf Vorschlag V-018 mit Freigabe; keine Datei abgelegt.
Abschnitt Stadt Husum (S. 100–136) ganz gelesen, alle eingearbeiteten Stellen außer S. 104/105,
114, 118 und 129 am Bild.

- **Exzerpt** `quellen/exzerpte/Q0029.md`, mit Liste der datierten Bürgerhäuser bis 1710.
- **GEB-0003 Torhaus:** Maueranker „A 612“ am Ostgiebel → `bauzeit` und `existenz_stichjahr`
  `wahrscheinlich` → `gesichert` (Klammer 1612/1887/1939, E-033); `lage` `historisch_erfunden` →
  `wahrscheinlich` (Südseite des westlichen Vorplatzes); `bautyp` ergänzt (vier Giebel, runde
  Durchfahrt, Südportal).
- **GEB-0006 Gasthaus:** `fassade_details` neu nach Grelstorffs Album (Treppengiebel, rechter höher,
  Durchfahrtstor, Uhr, Glocke; Giebel 1665–66 neu), Haupts Abbildung als Widerspruch; `bauzeit`
  Widerspruch 1563–71 (nach Voß) gegen 1531.
- **GEB-0005 Lateinschule:** `lage` genauer (Garten Norderstraße 2, Schmalseite zur Süderstraße),
  neu `bautyp` (Backstein, Treppengiebel).
- **GEB-0293 Wassermühle:** neu `dachdeckung` (Reet), `wasserraeder` (zwei oberschlächtige),
  `zugehoerige_windmuehlen` (vier im 18. Jh.).
- **GEB-0004 Rathaus:** neu `wappenfenster` (Scheiben 1704/1705); Widersprüche zu `dachform`
  (Dachreiter) und `ausstattung` (Stifter „Lavt“).
- **GEB-0001 Kirche:** Holzschnitt 1669 bei `dachreiter`; Pseudobasilika als Widerspruch bei
  `bautyp`; `turm`, `turm_abschluss` ergänzt. **GEB-0002 Schloss:** `tuerme` ergänzt, Widerspruch
  bei `geschosse` (Flügel ursprünglich dreigeschossig).
- **286 Häuser** `dachdeckung`: Widerspruch Feuerordnung 1550 („Lehmdeckung“); `tools/feature_io.py`
  entsprechend. Der Momsen-Eintrag ist dabei nur neu umbrochen.
- **Personen:** PER-0007 Carstens Todesdatum 14.2.1740 (Bildnisinschrift); Belege aus Bildnissen
  und Epitaph bei PER-0001, -0003, -0004; Wappenscheiben 1705 bei PER-0021, -0023, -0025, -0030,
  -0033.
- **Neue Hinweise** V-124 bis V-128 (Grelstorff, Witt 1773, Posselt, Riewerts, Biernatzki/Hirschfeld).
- Rückfragen in `docs/offene_fragen.md` §13 (u. a. datierte Bürgerhäuser als Features).

| Belegstufe | vorher (7b42375) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 284 (7 %) | 286 (7 %) | +2 |
| `wahrscheinlich` | 603 (16 %) | 607 (16 %) | +4 |
| `historisch_erfunden` | 1260 (33 %) | 1259 (33 %) | -1 |
| `erfunden` | 1720 (44 %) | 1720 (44 %) | +0 |
| **gesamt** | 3867 | 3872 | +5 |
| gewichtet | 0.28 | 0.28 | +0.00 |

## 2026-12-04 – Q0028 Momsen, Die Bevölkerung der Stadt Husum von 1769 bis 1860 (1969)

Autor: claude-opus-5-5. Digitalisat gefunden von der Projektleitung (slaegtsbibliotek.dk),
registriert auf Vorschlag V-072 mit Freigabe; PDF abgelegt (urheberrechtlich geschützt, nur intern).
Das ganze Buch wurde in vier Teilen von Subagenten gelesen, Kernstellen am Bild.

- **Exzerpt** `quellen/exzerpte/Q0028.md`, mit der Berufstabelle 1769 (Anlage 3, Summe 3342).
- **Neu STA-0113** Glasermeister 1710 (8) und **STA-0114** Klempner 1710 (0), beide `gesichert`
  aus dem Steuersetzungsregister der Generalvisitation 1710 (LAS Abt. 7 Nr. 338, über Momsen).
- **Neu STA-0115 bis STA-0120** aus dem Extrasteuerregister 1743: Glaser 5, Klempner 1, Vieh- und
  Pferdehändler 8, Gastwirte 44, Ärzte 2, Fuhrleute 15 (`wahrscheinlich`).
- **Neu STA-0121** bebaute Grundstücke 1770 (723), **STA-0122** Zivilbevölkerung 1769 bereinigt (3384).
- **STA-0110** Einwohner 1769: Q0028 ergänzt, Abweichung 3342/3384 erklärt (alter Stand in `historie`).
- **Widersprüche:** STA-0033 (Glaser 1668: 12 Meister gegen 8 Stellen), STA-0072 (Fuhrleute 1767 als
  Tiefstand), STR-0017 `name_stichjahr` (Pracherstraße bis Ende 18. Jh.), GEB-0312 `lage`
  (Borkmühle „vor dem Ostertor“), **286 Häuser** `dachdeckung` (Reskripte 1754/1758 für
  Ziegeldächer; `tools/feature_io.py` entsprechend).
- **Neue Hinweise** V-109 bis V-123 (u. a. Steuersetzungsregister 1710, Extrasteuer 1743,
  Zustandsberichte 1735/1770, Reskripte 1754/58, Hoffmann 1953 mit Neubürgern bis 1750, Arends
  *Gejstligheden*, Henningsen *Stiftungsbuch*, städtische Akten im Kreisarchiv).
- Rückfragen in `docs/offene_fragen.md` §12; Nachtrag zu §10 (Dachdeckung).

| Belegstufe | vorher (977599b) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 282 (7 %) | 284 (7 %) | +2 |
| `wahrscheinlich` | 595 (15 %) | 603 (16 %) | +8 |
| `historisch_erfunden` | 1260 (33 %) | 1260 (33 %) | +0 |
| `erfunden` | 1720 (45 %) | 1720 (44 %) | +0 |
| **gesamt** | 3857 | 3867 | +10 |
| gewichtet | 0.28 | 0.28 | +0.00 |

## 2026-12-03 – Q0027 Beccau, Geschichte der Stadtverfassung von Husum (1840)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-107 mit Freigabe der Projektleitung;
Digitalisat bei archive.org (Michelsens *Archiv* Bd. 4), keine Datei abgelegt.

- **Exzerpt** `quellen/exzerpte/Q0027.md` (S. 44–46, 49 am Bild).
- **STA-0027** Bürgermeister: Q0007 S. 2 am Bild geprüft (Verordnung April 1700: zwei
  Bürgermeister und ältester Ratsverwandter als Beisitzer im Unterkonsistorium), Q0027 als
  Quelle; Widerspruch Beccau („drei Stadtprediger ohne weltliche Behörden“) mit Bewertung
  zugunsten von Laß. Wert und Stufe unverändert, alter Stand in `historie`.
- **STA-0028** Ratsverwandte 1752: Widerspruch aus dem Reglement 1712 (vier Senatoren);
  für 1710 unerheblich, da vorher die Ordnung von 1603 galt (8 Mitglieder).
- Exzerpt Q0007, S. 2: Eintrag nach dem Bild präzisiert.
- Keine Änderung der Belegstufen-Statistik (nur Statistik-Begründungen und Widersprüche).

## 2026-12-03 – Q0025 Jensen, Kirchliche Statistik (1840); Q0026 Petersen, Wanderungen (1839)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-050 und V-051 mit Freigabe der
Projektleitung; Digitalisate bei archive.org, keine Dateien abgelegt.

- **Exzerpte** `quellen/exzerpte/Q0025.md`, `Q0026.md` (Kernstellen am Bild).
- **Neu PER-0083** Zacharias Hasselmann, Vikar des Hauptpastors 1705–1711; 1710
  `wahrscheinlich` anwesend.
- **PER-0001** Rechelius: `beruf` und `anwesend_stichjahr` um den Vikar ergänzt (Text, Q0025;
  Wert und Stufe unverändert, alter Stand in `historie`).
- **Neu STA-0110** Einwohner 1769 (3342), **STA-0111** Familien 1797 (843), **STA-0112**
  Einwohner 1803 (3658), je `wahrscheinlich` für ihr Bezugsjahr.
- **286 Häuser** `dachdeckung`: Widerspruch aus Q0026 (Strohdächer 1839) ergänzt, Wert
  unverändert; `tools/feature_io.py` (`dachdeckung_attr`) entsprechend.
- Rödemishof: Kanzleigut 1839 (Q0026), Nachtrag in `docs/offene_fragen.md` §11.
- Vorher gesichtet ohne Registrierung: Hansen 1770, Schröder 1853, Heimreich, Beccau 1854;
  neue Hinweise V-107 (Beccau, Stadtverfassung) und V-108 (königliche Amtmänner).

| Belegstufe | vorher (7bb680a) | nachher | Δ |
|---|---|---|---|
| `wahrscheinlich` | 587 | 595 | +8 |
| `historisch_erfunden` | 1259 | 1260 | +1 |
| `erfunden` | 1719 | 1720 | +1 |
| **gesamt** | 3847 | 3857 | +10 |
| gewichtet | 0.28 | 0.28 | +0.00 |

## 2026-12-03 – Q0023 Hielmcrone, Baracken; Q0024 Schumacher, Krach im Quartier

Autor: claude-opus-5-5. Registriert auf Vorschlag V-091 und V-093 mit Freigabe der
Projektleitung; PDFs aus dem Webarchiv abgelegt (nur intern).

- **Exzerpte** `quellen/exzerpte/Q0023.md`, `Q0024.md`.
- **GEB-0320** Baracke Pracherstraße: `abmessungen` null → 148 × 34 Fuß ≈ 43,8 × 10,1 m
  (`erfunden` → `wahrscheinlich`, Widerspruch: Zuordnung zu GEB-0319 möglich); Q0023 bei
  `existenz_stichjahr` und `lage`; `bauausfuehrung` neu (offen).
- **GEB-0319** Baracke Langenharmstraße: Widersprüche zum Bezug (Sommer 1706 statt Ende
  1705) und zur Zahl der Baracken; `bauausfuehrung` neu (Pellis Angebot 1704 verworfen,
  Bau „auf Rechnung“).
- **Neu GEB-0324** Baracke in Rödemis (1710 ja, 1700 nein; 50–60 × 10 m, zweigeschossig,
  steinern; Hofanlage `historisch_erfunden`, weil undatiert). Ohne Geometrie.
- **Neu PER-0082** Rittmeister Hartewig, 1706 Chef der Kavallerie (anwesend 1710 offen).
- Quellenhinweise **V-104** (Militärakten im Kreisarchiv) und **V-105** (Knüppel 1972);
  Rückfragen in `docs/offene_fragen.md` §11; Attributnamen als Nachtrag zu E-031.

| Belegstufe | vorher (3202096) | nachher | Δ |
|---|---|---|---|
| `wahrscheinlich` | 575 | 587 | +12 |
| `historisch_erfunden` | 1258 | 1259 | +1 |
| `erfunden` | 1717 | 1719 | +2 |
| **gesamt** | 3832 | 3847 | +15 |
| gewichtet | 0.28 | 0.28 | +0.00 |

## 2026-12-03 – Q0022: Meisterlisten gesucht, Meisterzahlen 1797

Autor: claude-opus-5-5.

- **Meisterlisten:** Alle Seiten von Q0022 über eine Übersicht gesichtet. Einzige
  Meisterliste ist die des Snitker-Amts 1602–1680 (S. 150–152, ins Exzerpt übernommen);
  für 1710 enthält Voss keine Meisterliste. Weg dorthin: Bürgerbuch 1691–1713 (V-075).
- **Neu STA-0100 bis STA-0109:** Meisterzahlen 1797 nach Voss (Provinzialberichte 1798):
  Schuster 45, Schuhflicker 5, Klobbenmacher 3, Ledertauer 2, Lohgerber 2, Sattler und
  Riemer 6, Schneider 31, Grobschmiede 9, Kleinschmiede 5, Kupferschmiede 22 (auffällig).
- **E-037** von der Projektleitung bestätigt; offene Frage zu Reet- und Strohdächern
  (`docs/offene_fragen.md` §10).

| Belegstufe | vorher (c487b96) | nachher | Δ |
|---|---|---|---|
| `wahrscheinlich` | 565 | 575 | +10 |
| übrige | unverändert | | |

## 2026-12-03 – Q0022 Voss, Innungen und Zünfte (1896)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-046 mit Freigabe der Projektleitung.

- **Exzerpt** `quellen/exzerpte/Q0022.md`: Stichproben am Bild (S. 5–8, 28–30, 54, 56,
  92–93, 103–104, 161–162); Meisterlisten um 1710 noch offen.
- **E-037 (vorgeschlagen):** neues Attribut `dachdeckung` bei 286 parametrischen Häusern
  (Ziegel `historisch_erfunden`, Widerspruch Q0008 1754); `dach` ohne Deckung, alter Wert in
  der Historie. Werkzeuge angepasst (`feature_io.py`, `haeuser_nach_mejer.py`,
  `platzhalter_aus_osm.py`, `export_unity.py`, `blender/build.py`).
- **Neu GEB-0322** Ratsapotheke am Markt, **GEB-0323** Glockengießerei gegenüber dem
  Gasthaus (beide ohne Geometrie).
- **Neu PER-0079** Joachim Buchart, **PER-0080** Marten Ingwersen (beide anwesend 1710
  offen), **PER-0081** Johann Asmussen, Glockengießer (anwesend 1710 `wahrscheinlich`).
- **Zusätzliche Belege:** GEB-0001 `turm` (1604, 335 Fuß), GEB-0004 `ausstattung`
  (Stifter der Wappenscheiben), `beruf` bei PER-0021, PER-0025, PER-0033.

| Belegstufe | vorher (0166172) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 282 (8 %) | 282 (7 %) | +0 |
| `wahrscheinlich` | 545 (16 %) | 565 (15 %) | +20 |
| `historisch_erfunden` | 970 (28 %) | 1258 (33 %) | +288 |
| `erfunden` | 1713 (49 %) | 1717 (45 %) | +4 |
| **gesamt** | 3510 | 3822 | +312 |
| gewichtet | 0.27 | 0.28 | +0.01 |

## 2026-12-03 – Q0021 Pontoppidan, Theatrum Daniae (1730)

Autor: claude-opus-5-5. Registriert auf Vorschlag V-103 mit Freigabe der Projektleitung.

- **Exzerpt** `quellen/exzerpte/Q0021.md`: Husum-Text S. 294–296 (am Bild), Kupfertafel.
  Die Tafel (Ansicht und Grundriss) ist von Mejer 1651 abgeleitet und keine eigene
  Bildquelle; Kempes „Husum nach 1700“ ist irreführend.
- **216 Häuser, `material`:** Q0021 ergänzt („mit schönen steinern Häusern recht wohl
  bebauet“), Begründung nennt die Klammer 1652/1730 (E-033). Belegstufe unverändert
  `historisch_erfunden`. `schema/haustypen.yaml` und `tools/haeuser_nach_mejer.py` angepasst.
- **PLA-0001 `markttage`:** Donnerstags-Vieh- und Pferdemarkt um 1730 im Text, nicht im Wert.
- **PER-0062:** Normierung „Hattiesen, Lubbe“ von der Projektleitung bestätigt.

| Belegstufe | vorher (2dec3ae) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 282 (8 %) | 282 (8 %) | +0 |
| `wahrscheinlich` | 545 (16 %) | 545 (16 %) | +0 |
| `historisch_erfunden` | 970 (28 %) | 970 (28 %) | +0 |
| `erfunden` | 1713 (49 %) | 1713 (49 %) | +0 |
| **gesamt** | 3510 | 3510 | +0 |
| gewichtet | 0.27 | 0.27 | +0.00 |

## 2026-12-03 – Kirchgeschworene 1706–1713 und Amtmann 1710

Autor: claude-opus-5-5, Entscheidungen der Projektleitung im Chat (offene_fragen §9).

- **GEB-0002 `amtmann`:** Wohnsfleth für 1710 angesetzt (`wahrscheinlich` → `historisch_erfunden`,
  Indiz: Beisetzung seiner Frau in Husum 1709, Q0006 Fußnote q); Reventlow als Alternative.
  **PER-0070** `anwesend_stichjahr` null → true (`historisch_erfunden`).
- **Kirchgeschworene** aus Q0006 S. 168–169 (am Bild) bei PER-0059 (1706), PER-0061 (1707),
  PER-0039 (1708), PER-0060 (1709), PER-0042 (1710), PER-0046 (1712), PER-0062 (1713) im
  `beruf` ergänzt. PER-0060 anwesend 1710 null → true (`wahrscheinlich`).
- **Neu PER-0078** Hinrich Büscher (Kirchgeschworener 1711), anwesend 1710 `wahrscheinlich`.
- **PER-0062** Lubbe „Hatthieſen“ statt OCR „Matthiesen“ (Q0007 S. 48 am Bild); Datei
  umbenannt in `PER-0062_hattiesen_lubbe.yaml`; `name` und `beruf` `gesichert`.

| Belegstufe | vorher (bf8dad3) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 279 (8 %) | 282 (8 %) | +3 |
| `wahrscheinlich` | 543 (15 %) | 545 (16 %) | +2 |
| `historisch_erfunden` | 968 (28 %) | 970 (28 %) | +2 |
| `erfunden` | 1714 (49 %) | 1713 (49 %) | -1 |
| **gesamt** | 3504 | 3510 | +6 |
| gewichtet | 0.27 | 0.27 | +0.00 |

## 2026-12-03 – Statistik für Stichjahr 1710

Autor: claude-opus-5-5. E-036 von der Projektleitung bestätigt.

- **STA-0010** Bestattungen mit Glockengeld 1710 (64): am Bild geprüft (Q0006 S. 169,
  Scan 171), Bezugsjahr = Stichjahr: `wahrscheinlich` → `gesichert`. Fundstelle mit
  `bezugszeit` 1710.
- **Neu STA-0094 bis STA-0099:** Bestattungen mit Glockengeld 1707 (72), 1708 (66),
  1709 (58), 1711 (89), 1712 (93), 1713 (141), am Bild geprüft, `wahrscheinlich`.
- **STA-0011** (227 Leichen ohne Glocken 1713): am Bild geprüft, Stufe unverändert.
- Exzerpt Q0006: Reihe, Kirchgeschworene 1707–1713 und Fußnoten p (Läuteordnung 1706) und
  q (Beisetzung der Frau von Wohnsfleth 1709) am Bild nachgetragen.
- Offene Fragen §9: Amtmann-Indiz, Kirchgeschworene als Personen, Hochrechnung Einwohner.

| Belegstufe | vorher (a47f05b) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 278 (8 %) | 279 (8 %) | +1 |
| `wahrscheinlich` | 538 (15 %) | 543 (15 %) | +5 |
| `historisch_erfunden` | 968 (28 %) | 968 (28 %) | +0 |
| `erfunden` | 1714 (49 %) | 1714 (49 %) | +0 |
| **gesamt** | 3498 | 3504 | +6 |
| gewichtet | 0.27 | 0.27 | +0.00 |

## 2026-12-03 – E-036: Stichjahr 1710

Entscheidung der Projektleitung im Chat, umgesetzt von claude-opus-5-5.

- `projekt.yaml` und CLAUDE.md: Stichjahr 1710, entschieden.
- Personen: `anwesend_stichjahr` auf die vorbereiteten Werte für 1710 (44 geändert).
- Features: 13 Attribute mit Alternative für 1710 getauscht, Zustand 1700 unter
  `alternativen` (u. a. Baracken GEB-0319/0320 stehen, Hinterhaus GEB-0318 abgebrochen,
  Schanze GEL-0010 geschleift, Deich WAS-0004 beschädigt, Rathaus nach Umbau 1702).
- STA-0003 `gesichert` → `wahrscheinlich` (Bezugsjahr 1700).
- Validator (vorgelegt): `bezugszeit` je Quellenreferenz; Regel 9 ohne zeitlose Angaben und
  nur für anwesende Personen. Export getestet.

| Belegstufe | vorher (ea678e5) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 268 (8 %) | 278 (8 %) | +10 |
| `wahrscheinlich` | 536 (15 %) | 538 (15 %) | +2 |
| `historisch_erfunden` | 967 (28 %) | 968 (28 %) | +1 |
| `erfunden` | 1727 (49 %) | 1714 (49 %) | -13 |
| **gesamt** | 3498 | 3498 | +0 |
| gewichtet | 0.27 | 0.27 | +0.00 |

## 2026-12-03 – E-033 bis E-035: Klammerregel, Haustyp Bürgerhaus, Massivbau

Entscheidungen der Projektleitung im Chat, umgesetzt von claude-opus-5-5.

- **E-033 Klammerregel:** Belege vor und nach dem Stichjahr genügen für `gesichert`
  (mit Bedingungen, siehe Entscheidung). `tools/validate.py` Regel 9 erkennt die Klammer.
  `existenz_stichjahr` `wahrscheinlich` → `gesichert`: WAS-0006 Schlossgraben, STR-0001
  Großstraße, STR-0017 Fischerstraße. 13 weitere Kandidaten geprüft und nicht hochgestuft
  (Gründe in E-033).
- **E-034 Haustyp `buergerhaus_giebel`:** Typbeschreibung in `schema/haustypen.yaml` nach
  Q0011, Q0009, Q0013, Q0015 (`beleg`, `merkmale`, Typ `wahrscheinlich`). 137 Häuser an
  Hauptstraßen: `haustyp` bleibt `historisch_erfunden`, Begründung „für Husum unbelegt“
  durch Herleitung mit Quellen ersetzt.
- **E-035 Massivbau:** `material_beleg` je Haustyp; `bude` jetzt gemauert statt Fachwerk.
  216 Häuser `material` `erfunden` → `historisch_erfunden` mit Quellen (Q0012, Q0009, u. a.).
  `tools/haeuser_nach_mejer.py` erzeugt künftige Häuser genauso (`haustyp_attr`,
  `material_attr`). Export getestet.

| Belegstufe | vorher (a409506) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 265 (8 %) | 268 (8 %) | +3 |
| `wahrscheinlich` | 539 (15 %) | 536 (15 %) | -3 |
| `historisch_erfunden` | 751 (21 %) | 967 (28 %) | +216 |
| `erfunden` | 1943 (56 %) | 1727 (49 %) | -216 |
| **gesamt** | 3498 | 3498 | +0 |
| gewichtet | 0.25 | 0.27 | +0.02 |

## 2026-12-03 – E-031: Regel zur Umrechnung von Fußmaßen abgestuft

Entscheidung der Projektleitung im Chat. Umrechnungen sind `historisch_erfunden` (Fußmaß aus
KI-Weltwissen), höchstens `wahrscheinlich` (Fußmaß aus registrierter Quelle, Verwendung
angenommen) oder `gesichert` (Maß von der Quelle selbst benannt und Meterwert belegt).
Keine Datenänderung; GEB-0001 `turm_hoehe_umrechnung` entspricht der neuen Regel.

## 2026-12-03 – BRU-0001 und WAS-0005 zusammengelegt (E-032)

Autor: claude-opus-5-5, Entscheidung der Projektleitung im Chat.

- **WAS-0005** „Stadtschleuse im Damm nach Rödemis (mit Überweg)“ führt das Bauwerk allein:
  neu `ueberweg` (aus BRU-0001, gesichert), `bautyp` Spülschleuse (wahrscheinlich),
  `material` Holz/Eiche (historisch_erfunden, Q0006 S. 91); `lage` aus BRU-0001
  übernommen (historisch_erfunden → wahrscheinlich). Historien beider Features mitgenommen.
- **BRU-0001** bleibt bestehen: `existenz_stichjahr` gesichert true → wahrscheinlich false;
  `lage` und `material` als Verweise auf WAS-0005 (Wert null). Die Verweise zählen im
  Report mit (je ein Attribut `wahrscheinlich` und `historisch_erfunden`).
- `gis/mejer_abgriff.yaml`: `bauwerk_au` → WAS-0005. Export getestet.
- E-031 Nachtrag: neue Attributnamen und Abweichung bei `turm_hoehe_umrechnung` (zur Bestätigung).

| Belegstufe | vorher (cb8848e) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 265 (8 %) | 265 (8 %) | +0 |
| `wahrscheinlich` | 536 (15 %) | 539 (15 %) | +3 |
| `historisch_erfunden` | 751 (21 %) | 751 (21 %) | +0 |
| `erfunden` | 1943 (56 %) | 1943 (56 %) | +0 |
| **gesamt** | 3495 | 3498 | +3 |
| gewichtet | 0.25 | 0.25 | +0.00 |

## 2026-12-03 – Q0016 bis Q0020 (Artikel aus dem Webarchiv husumer-stadtgeschichte.de) eingearbeitet

Autor: claude-opus-5-5 im Auftrag der Projektleitung. Registriert am 2026-12-03 auf
Vorschlag V-041, V-092, V-095, V-096, V-042; PDFs aus dem Internet Archive abgelegt (nur
intern), weil die Website offline ist.

- **Q0016 Hielmcrone, Rathaus von 1601 → GEB-0004:** neue Attribute `fassade` (Arkade mit
  vier Bögen, drei geschweifte Giebel, Maueranker „A O 1601“), `dachform`, `geschosse`,
  `raumaufteilung` (mit Zustand nach 1702 als Alternative); `umbauten` (1702, 1809, 1858),
  `ratsweinkeller` (im Rathaus), `ausstattung` (Gemälde, Wappenscheiben 1679/1704/1705).
- **Q0017 Sehnert/Knüppel, Garnison → GEB-0319, GEB-0320 neu:** Baracken von 1704–1707,
  1700 nicht vorhanden, 1710 vorhanden. STA-0092/0093: Anteil verheirateter Soldaten 1690
  und 1711.
- **Q0018 Iben, Hafen- und Deichbau (Karte 1692):** WAS-0005 `name_stichjahr` „Husumer große
  Schleuße“ (1692), Reparaturbedarf 1692 und Schleuse 1582 im Text, Widerspruch zu Laß;
  WAS-0002 Verschlammung 1692; BRU-0001 Widerspruch (Schleuse statt Holzbrücke).
- **Q0019 Iben, Hafeneinrichtungen:** GEB-0001 `turm_hoehe_umrechnung` mit Husumer Fuß
  0,29573 m: 71 m bis zum Gitterwerk (`historisch_erfunden` → `wahrscheinlich`), `abmessungen`
  angepasst. GEB-0304 Kran: `bautyp` Drehkran mit Handspaken nach Inventar 1710
  (`erfunden` → `wahrscheinlich`), `abmessungen` neu (Plan 1784).
- **Q0020 Hielmcrone, Amtshaus → GEB-0321 neu:** zweigeschossig, drei Stufengiebel, westlich
  gegenüber dem Schloss. PLA-0006 `lage` `erfunden` → `wahrscheinlich`. Wohnort der
  Amtsschreiber Geritz (PER-0074) und Loseck (PER-0075).

| Belegstufe | vorher (5e45731) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 265 (8 %) | 265 (8 %) | +0 |
| `wahrscheinlich` | 513 (15 %) | 536 (15 %) | +23 |
| `historisch_erfunden` | 751 (22 %) | 751 (21 %) | +0 |
| `erfunden` | 1943 (56 %) | 1943 (56 %) | +0 |
| **gesamt** | 3472 | 3495 | +23 |
| gewichtet | 0.25 | 0.25 | +0.00 |

## 2026-12-03 – Q0015 (Panten, Residenzstädte-Handbuch 2018) registriert und eingearbeitet

Autor: claude-opus-5-5 im Auftrag der Projektleitung. Registriert am 2026-12-03 auf Vorschlag
V-086 (Freigabe im Chat); PDF der Akademie Göttingen abgelegt (nur intern).

- **Statistik:** STA-0087 Hauswirte 1438 (214), STA-0088 Wohnungen 1543 (1168), STA-0089
  Anteil Keller und Buden 1543 (die Hälfte), STA-0090 Hausbesitzer 1543 (609), STA-0091
  Einwohnerschätzung 16. Jh. (5–6000) mit Widerspruch zu Pontoppidan 1767.
- **STA-0049** (Einwohner über 12 Jahre 1767): Widerspruch zu Panten eingetragen, Wert
  unverändert.
- **GEB-0004 Rathaus** `lage`: `erfunden` → `wahrscheinlich` (Großstraße nach Q0015 und Q0012).
- Turmhöhe 96 m (1507) nur im Exzerpt: ohne Herleitung, für das Stichjahr ohne Bedeutung.

| Belegstufe | vorher (HEAD) | nachher | Δ |
|---|---|---|---|
| `gesichert` | 265 (8 %) | 265 (8 %) | +0 |
| `wahrscheinlich` | 507 (15 %) | 513 (15 %) | +6 |
| `historisch_erfunden` | 751 (22 %) | 751 (22 %) | +0 |
| `erfunden` | 1944 (56 %) | 1943 (56 %) | -1 |
| **gesamt** | 3467 | 3472 | +5 |
| gewichtet | 0.24 | 0.25 | +0.00 |

## 2026-12-03 – Q0014 (Braun/Hogenberg Bd. 5, Husum, um 1582–1599) eingearbeitet

Autor: claude-opus-5-5 im Auftrag der Projektleitung. Registriert am 2026-12-03 (Q0014),
Datei von der Projektleitung bei der UB Heidelberg geladen.

- Zweite, eigene Ansicht Husums aus dem späten 16. Jahrhundert, von Süden über die Au.
- **GEB-0001 Dachreiter:** zweiter Widerspruch (schlanke Spitze); mit Q0013 sprechen zwei
  Ansichten um 1590 gegen Mejers Zwiebel, vermutlich ein Umbau vor 1651. Wert für das
  Stichjahr unverändert (Mejer).
- **Tore GEB-0305 bis GEB-0310:** Widerspruch zum Plankenzaun (Häuser bis ans Ufer).
- **BRU-0001 Aubrücke:** `material` Holz von `erfunden` auf `historisch_erfunden` (Holzbrücke
  um 1590), Widerspruch mit Mejers Bogenbau 1651. Existenz und **STR-0015** Stein-Damm um
  Q0014 ergänzt; **GEB-0002** Schlosstürme ebenso.

Belegstufen: `historisch_erfunden` +1, `erfunden` −1 (gesamt 3467, gewichtet 0,24).

## 2026-12-03 – Q0013 (Braun/Hogenberg, Husum, um 1582–1594) eingearbeitet

Autor: claude-opus-5-5 im Auftrag der Projektleitung. Registriert am 2026-12-03 (Q0013),
Datei von der Projektleitung bei der UB Heidelberg geladen.

- Die Vogelschau liegt über 100 Jahre vor dem Stichjahr; sie stützt Mejer (1651), ändert
  aber keine Belegstufe.
- **GEB-0001:** Kirchhof um 1585 als Mauer mit Torbau dargestellt (Bauart im Stichjahr
  weiter unbelegt); neuer Widerspruch beim Dachreiter (schlanke Spitze statt Zwiebel,
  vielleicht ein Vorgänger des Baus von 1588/1591).
- **GEB-0002:** Mittelturm mit Zwiebel und Laterne, Ecktürme und Zwerchgiebel schon um 1585.
- **PLA-0003:** „Forum“ westlich der Kirche, zusammen mit Pontoppidans „Torvet“.
- **GEB-0305 bis GEB-0310 (Tore):** Plankenzaun am ganzen Südrand um 1585, am Hafen keiner.
- Kandidaten für spätere Features (nur im Exzerpt): Bau an der Südseite des Kirchhofs,
  zwei Ladeplätze am Hafen, Friedhof („Coemiterium“) im Nordwesten.

Belegstufen: unverändert (gesamt 3467 Attribute, gewichtet 0,24).

## 2026-12-03 – Q0012 (Pontoppidan, Danske Atlas VII, 1781) eingearbeitet

Autor: claude-opus-5-5 im Auftrag der Projektleitung. Registriert am 2026-12-03 (Q0012);
Bildvergleich der Tafeln mit Mejer siehe Exzerpt (freie Neuzeichnungen, kein unabhängiger
Beleg für das Stadtbild).

- **Statistik, neu STA-0048 bis STA-0086:** Häuser 1767 (735, „alle opførte af
  Grundmuur“), Einwohner über 12 Jahre 1767 (2640), Geborene, Gestorbene und getraute
  Paare 1757 (volle Reihe 1757–1767 in der Begründung), Schiffe um 1781 (12), Kaufleute
  (32), Krämer (16), Brauer und Branntweinbrenner (27), Amtsmeister von zehn Ämtern und
  20 Gewerbe ohne Amt, Stand 1767. Alle `wahrscheinlich` (Bezugsjahr ≠ Stichjahr), keine
  Hochrechnung. STA-0025 (sechs Quartiere), STA-0031 (Schiffe nach 1634) und STA-0046
  (Einwohner 1372) um Q0012 ergänzt.
- **GEB-0005 Lateinschule:** `lage` von `erfunden` (null) auf `wahrscheinlich`: im 4.
  Quartier am Markt (1781), Gebäude von 1531 bis 1781 dasselbe; Punkt weiter unbekannt.
- **Straßen:** Quartierliste S. 774 als Beleg nach dem Stichjahr bei STR-0001 bis STR-0006,
  STR-0008, STR-0009 und GEB-0308 (Zingel-Tor); keine Stufe geändert. Neu ohne Geometrie:
  STR-0017 Fischerstraße und STR-0018 Hans Baxens Straße (`wahrscheinlich`, Belege 1540/1561
  und 1752/1781), STR-0019 Lange Harmens Gasse (`historisch_erfunden`, nur 1781).
- **PLA-0003:** neues Attribut `nutzung`: Fläche westlich der Kirche ist der Markt
  („2. Torvet“). **GEB-0004:** Durchfahrt und Baukosten (8836 Mk 9 ß 5 ₰ nach Pontoppidan,
  Summe der Posten bei Laß 6662 Mk 1 ß 5 ₰; gesamtsumme bleibt null). **GEB-0312
  Borkmühle:** „10. Bark-Møllen“ nordöstlich der Stadt.
- STR-0001 und STR-0017 wären bei Anerkennung der Klammerregel (Belege vor und nach dem
  Stichjahr) `gesichert`; siehe `docs/offene_fragen.md`, Abschnitt 7.

Belegstufen (`report.py --vergleich a857220`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 265 (8 %) | 265 (8 %) | +0 |
| `wahrscheinlich` | 459 (13 %) | 507 (15 %) | +48 |
| `historisch_erfunden` | 749 (22 %) | 750 (22 %) | +1 |
| `erfunden` | 1945 (57 %) | 1945 (56 %) | +0 |
| **gesamt** | 3418 | 3467 | +49 |
| gewichtet | 0,24 | 0,24 | +0,01 |

## 2026-11-17 – Q0009 bis Q0011 registriert und eingearbeitet

Autoren: claude-fable-5-2 (Registrierung, Beginn der Exzerpte), claude-opus-5-5
(Abschluss der Exzerpte, Einarbeitung) im Auftrag der Projektleitung.

- **Registriert** (Freigabe 2026-11-16): Q0009 Danckwerth/Mejer 1652 (ULB Halle),
  Q0010 Thurah, *Den danske Vitruvius* II 1749, Q0011 Haupt 1887. Exzerpte angelegt.
- **GEB-0002 Schloss:** Gestalt nach Thurah (vier Flügel um einen Hof, Mittelturm,
  Treppentürme), Maße nur in Thurahs Einheiten; Schiefer und Kapelle nach Danckwerth;
  Rückbau erst 1752. `schlosskirche` → `gesichert` (Danckwerth 1652, am Bild nachgeprüft,
  und Laß 1712/1714).
- **GEB-0003 Torhaus:** Existenz → `wahrscheinlich` (Haupt: „von 1612“).
- **WAS-0006, GEL-0001:** Graben als geschlossener Ring mit einer Brücke, Inselgärten;
  neuer Widerspruch Mejer gegen Thurah. Neu: BRU-0002 Schlossbrücke.
- **Lage des Schlosses:** Thurahs Formvergleich (Blatt um 180° gedreht) stützt den
  heutigen Standort, ist aber eine Schlussfolgerung der KI; der Widerspruch bleibt offen.
- **GEB-0001, GEB-0004, GEB-0006, Mühlen, Deiche, Tore:** Belege ergänzt; neue
  Widersprüche Langhaus (Halle?), Orgel (1573/1580/„1180“), Gasthaus (1531/1571).
- Haupt gibt oft Laß wieder und zählt dann nicht als unabhängiger Beleg.

Belegstufen (`report.py --vergleich c009089`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 264 (8 %) | 265 (8 %) | +1 |
| `wahrscheinlich` | 431 (13 %) | 459 (13 %) | +28 |
| `historisch_erfunden` | 749 (22 %) | 749 (22 %) | +0 |
| `erfunden` | 1953 (57 %) | 1945 (57 %) | −8 |
| **gesamt** | 3397 | 3418 | +21 |
| gewichtet | 0,23 | 0,24 | +0,01 |

## 2026-11-16 – Q0005 bis Q0008 (Krafft, Laß) eingearbeitet: Features, Personen, Statistik

Autor: claude-fable-5-2 im Auftrag der Projektleitung.

- **Exzerpte** Q0005 bis Q0008 erweitert (Prüfstand je Stelle: am Bild geprüft oder nur OCR).
- **Gebäude:** GEB-0001 Marienkirche (Turm im Stichjahr ohne hohe Spitze, 240 Fuß bis
  zum Gitterwerk; Ausstattung), GEB-0002 Schloss (Bau 1577–1582), GEB-0004 Rathaus
  (Bau 1601 am Markt, Durchfahrt, Baurechnung), GEB-0005 Schule (um 1531), GEB-0006
  Gasthaus St. Jürgen (1531), Mühlen. Neu: GEB-0298 bis GEB-0318 (Armenhaus, Pastorat,
  Predigerhäuser, Waage, Kran, sechs Tore, Hohes Gericht, Borkmühle u. a.), alle ohne
  Koordinaten und ohne Gestalt.
- **Straßen, Wasser, Plätze, Gelände:** Existenz und Namen im Stichjahr; WAS-0005 heißt
  jetzt Stadtschleuse und ist `gesichert` vorhanden. Neu: STR-0014 bis STR-0016,
  PLA-0004 bis PLA-0006, WAS-0010, GEL-0010, GEL-0011.
- **Personen:** PER-0001 bis PER-0077 (`art: belegt`), ohne `darstellung`.
- **Statistik:** STA-0001 bis STA-0047. Keine Einwohner- oder Häuserzahl nahe am
  Stichjahr; nichts hochgerechnet.
- **Stufe `gesichert`** erstmals vergeben: nur bei am Bild geprüften Stellen und wenn
  die Bezugszeit das Stichjahr einschließt oder Belege davor und danach vorliegen.
  Grenzfälle stehen in `docs/offene_fragen.md`, Abschnitt 6.
- **Verzerrung im Report:** 100 Personenattribute mit unbekanntem Wert (null) zählen
  als `erfunden`, weil eine Kennzeichnung „unbekannt“ fehlt.
- Neue Attributnamen: E-031 (vorgelegt).

Belegstufen (`report.py --vergleich ec30865`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 0 (0 %) | 264 (8 %) | +264 |
| `wahrscheinlich` | 80 (3 %) | 431 (13 %) | +351 |
| `historisch_erfunden` | 741 (28 %) | 749 (22 %) | +8 |
| `erfunden` | 1850 (69 %) | 1953 (57 %) | +103 |
| **gesamt** | 2671 | 3397 | +726 |
| gewichtet | 0,11 | 0,23 | +0,12 |

Nur Features: 80 `gesichert`, 166 `wahrscheinlich`, 749 `historisch_erfunden`,
1853 `erfunden` (gewichtet 0,15).

## 2026-11-16 – Q0001 (Mejer 1651): Wasser, Gelände, Schloss, Kloster, Mühlen

Autor: claude-fable-5-2 im Auftrag der Projektleitung.

- **Hochgestuft auf `wahrscheinlich`** (Bezugszeit 1651, Regel 9): Existenz und Verlauf
  bzw. Lage von WAS-0001 Au, WAS-0002 Binnenhafen, WAS-0006 Schlossgraben, BRU-0001
  Aubrücke, GEB-0002 Schloss, GEB-0006 Kloster (mit Umriss), GEL-0001 Schlossgarten;
  Existenz von WAS-0003, WAS-0004, GEL-0002.
- **Neue Features:** WAS-0007 Mühlenteich, WAS-0008 Teich südlich des Schlossbezirks,
  WAS-0009 „Lagetaich“, GEL-0004 Korn Coppell, GEL-0005 Kleykuhle, GEL-0006 Closter
  fenen, GEL-0007 bis GEL-0009 Gartenstreifen, PLA-0002 Kirchhof, PLA-0003 Freifläche
  westlich der Kirche, GEB-0293 Wassermühle, GEB-0294 bis GEB-0297 Windmühlen.
- **WAS-0005 Siel:** `existenz_stichjahr` von true auf null. Mejer zeigt kein Siel; der
  alte Wert war nur funktional gefolgert und steht in `historie`.
- **Widerspruch Schloss:** Mejers Schloss liegt 139 m östlich des heutigen (Q0003).
  Unaufgelöst unter `widersprueche` bei GEB-0002, GEB-0003, WAS-0006, GEL-0001.
- **Abgriff:** `gis/mejer_abgriff.yaml` (Pixel, per TPS umgerechnet). Unsicherheit nach
  Abstand zum nächsten Passpunkt gestuft (±20, ±70, ±150, ±300 m); ab ±150 m ist die
  Geometrie `historisch_erfunden`. Die Stufung ist eine Festlegung der KI, keine Messung.
- **Exzerpt Q0001:** Beschriftungen nachgetragen und berichtigt.

Belegstufen (`report.py --vergleich 67b04bc`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 0 (0 %) | 0 (0 %) | +0 |
| `wahrscheinlich` | 20 (1 %) | 80 (3 %) | +60 |
| `historisch_erfunden` | 725 (28 %) | 741 (28 %) | +16 |
| `erfunden` | 1870 (72 %) | 1850 (69 %) | −20 |
| **gesamt** | 2615 | 2671 | +56 |
| gewichtet | 0,10 | 0,11 | +0,01 |

## 2026-11-15 – Boden: Straßenränder, Erdstreifen, Rinnsteine, Horizont (E-030)

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- **Exporter:**
  - Straßen werden entlang der Achse abgetastet; die Kanten sind unregelmäßig.
  - Erdstreifen als Übergang zum Gras.
  - Rinnsteine beidseitig.
  - Der Boden reicht bis zum Horizont.
- **Unity:**
  - Parallaxe fürs Pflaster (Höhenkarte von PavingStones141 nachgeladen).
  - Prozedurales Helligkeitsrauschen gegen Kachelmuster.
  - Himmel unten in Dunstfarbe; Dunst und Sichtweite angepasst.
- **Datenwunsch:** In `docs/offene_fragen.md` stehen Flächen und Linien für Au,
  Hafen, Deich, Schlossgraben, Gärten, Marsch und Geest.
- Die Feature-Daten sind unverändert.

## 2026-11-15 – Fassadenbausteine für die parametrischen Häuser (E-029)

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- **Entscheidungen:**
  - E-028: Zwei Darstellungsmodi, immersiv und lehrreich, freigegeben.
  - E-029: Fassadenbausteine, vorgelegt.
- **Blender:** neues Modul `blender/bauteile/fassade.py`:
  - Wände mit echten Öffnungen und Laibungen,
  - Kreuzstockfenster mit Bleiverglasung,
  - Tür mit Stufe und Oberlicht,
  - Bretterluken, Sockel, umlaufendes Traufgesims.

  UVs entstehen im lokalen Hauskoordinatensystem.
- **Unity:**
  - neue Materialien: Rahmen, prozedurales Bleiglas, Werkstein, Sockel und eine
    Holztextur Planks023A (CC0) für die Türen;
  - Teile mit dem Attribut `darstellungsregel` erscheinen im Belegstufen-Modus als
    `erfunden`;
  - neue Selbsttest-Ansichten `9_haus_nah` und `10_strasse`.
- Die Feature-Daten sind unverändert, die Belegstufen-Statistik also auch.

## 2026-11-15 – [Q0004] registriert, Häuser nach Mejer, parametrische Häuser

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- **[Q0004] registriert** (Stich der alten Kirche, V-016, Freigabe Projektleitung).
  GEB-0001: `bautyp`, `oeffnungen` und `strebepfeiler` erfunden → wahrscheinlich.
  Die Turmhelm-Alternative ist mit Q0004 belegt und als Widerspruch zu Q0001
  dokumentiert.
- **[Q0001] Häuser:** 13 Häuserreihen abgegriffen, 216 Häuser (GEB-0077 bis
  GEB-0292) entlang der Reihen. Die 70 OSM-Platzhalter sind ausgeschlossen (E-026).
- **Blender:** Teilebaukasten (`blender/bauteile/bausteine.py`) und parametrisches
  Haus (`blender/haustypen/haeuser.py`, E-027).
- **Texturen:** Backstein und Ziegel (CC0), Kirche und Häuser texturiert.
- Selbsttest bestanden; Ansichten in `unity/Build/selbsttest/`.

Belegstufen (`report.py --vergleich d7842a0`; zählt auch ausgeschlossene Platzhalter):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 0 (0 %) | 0 (0 %) | +0 |
| `wahrscheinlich` | 20 (3 %) | 20 (1 %) | +0 |
| `historisch_erfunden` | 19 (3 %) | 725 (28 %) | +706 |
| `erfunden` | 632 (94 %) | 1870 (72 %) | +1238 |
| **gesamt** | 671 | 2615 | +1944 |
| gewichtet | 0,03 | 0,10 | +0,07 |

Ohne die Q0004-Hochstufung wären es 17 `wahrscheinlich`; die drei hochgestuften
Attribute stammen aus dem Commit d7842a0 selbst und sind deshalb in „vorher“
schon enthalten.

## 2026-11-15 – Marienkirche als Blender-Einzelmodell

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- **Recherche:**
  - Stich „Den gamle Kirke i Husum (nedrevet 1807.)“ gefunden (V-016,
    Registrierung empfohlen).
  - Literaturhinweise V-017 bis V-022 (Laß 1752, Kunstdenkmäler 1939, Iben,
    Appuhn, Dehio, Wikipedia).
- **[GEB-0001]:**
  - `turm` erfunden → wahrscheinlich (Q0001), Helmform präzisiert, mit Alternative.
  - Neu: `dachreiter` (wahrscheinlich, Q0001); `oeffnungen` und `strebepfeiler`
    (erfunden, Hinweis V-016).
  - `bautyp` (Hallenlanghaus mit basilikalem Chor), `abmessungen` (Turm gesamt 80 m)
    und `lage` (Westturm am Tinebrunnen) neu, alle erfunden.
  - Widerspruch zur Dachfarbe bei `material`. Alte Werte stehen in `historie`.
- **Blender-Pipeline** (E-024): `blender/build.py`, `blender/landmarken/marienkirche.py`,
  `blender/werkzeuge/vorschau.py`. Unity setzt die FBX ein; der Startpunkt liegt auf
  der Großstraße mit Blick auf die Kirche. Der Selbsttest ist bestanden.
- Entscheidungen E-024, E-025 vorgelegt.

Belegstufen (`report.py --vergleich 4fe3517`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 0 (0 %) | 0 (0 %) | +0 |
| `wahrscheinlich` | 15 (2 %) | 17 (3 %) | +2 |
| `historisch_erfunden` | 19 (3 %) | 19 (3 %) | +0 |
| `erfunden` | 634 (95 %) | 635 (95 %) | +1 |
| **gesamt** | 668 | 671 | +3 |

## 2026-11-15 – [Q0003] registriert, Georeferenzierung überarbeitet

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- **[Q0003] registriert** (V-015, Freigabe Projektleitung): OSM-Auszug für ganz Husum.
- **Georeferenzierung überarbeitet** (E-023, ersetzt E-020): Thin-Plate-Spline über 6
  Passpunkte, GeoTIFF für QGIS. Korrekturen eigener Fehler:
  - Die Beschriftung lautet „Kohſtieg“ (= Kuhsteig), nicht „Koßtieg“. K2 war deshalb
    der Schulstraße falsch zugeordnet.
  - Der Weg nördlich der Norderstraße besteht heute als Asmussenstraße; „heute nicht
    mehr vorhanden“ war falsch.
  - Die abgeleitete Rutenlänge von 3,6 m ist hinfällig.
- **[Q0001]/[Q0003] Straßen:**
  - STR-0011: Mejers gerade Linie über die TPS.
  - STR-0012: jetzt Asmussenstraße.
  - STR-0013: jetzt Kohſtieg/Kuhsteig; der Name ist neu gelesen, der Verlauf stammt aus Q0003.
  - Alte Werte stehen in `historie`; bei STR-0001, -0003 und -0004 ist die Begründung
    um einen Nachtrag ergänzt.
- **Neue Befunde:** Das Kloster liegt bei Mejer wie heute (49 m Abweichung); beim
  Schloss gibt es einen Widerspruch von rund 145 m.

Belegstufen (`report.py --vergleich aa320dd`): unverändert in der Summe. Die
Änderungen betreffen Werte, Quellen und Begründungen, nicht die Stufen.

## 2026-11-15 – Q0001 georeferenziert, Straßen eingearbeitet, Texturen

Autor: claude-opus-5-5 im Auftrag der Projektleitung.

- **[Q0001] Georeferenzierung:** 4 Passpunkte aus Q0002, Ähnlichkeitstransformation,
  RMS 10,5 m, Drehung −12° (E-020).
- **QGIS-Projekt** `gis/husum1700.qgz`, erzeugt mit `tools/gis_aktualisieren.sh`:
  Mejer entzerrt, OSM, Features nach Belegstufe eingefärbt.
- **[Q0001] Straßen:**
  - STR-0001 Großstraße, STR-0003 Norderſtraße, STR-0004 Suderſtraße: Existenz und
    Verlauf hochgestuft auf `wahrscheinlich`; bei Norder- und Suderſtraße zusätzlich
    der Name in Originalschreibung (E-021).
  - Neu nur aus Q0001: STR-0011 Nord-Süd-Straße westlich der Kirche, STR-0012 Weg
    nördlich der Norderstraße, STR-0013 Koßtieg.
  - `belag` für alle Straßen und den Markt (E-022).
- **Texturen:** CC0 von ambientCG für Feldsteinpflaster, Erdwege und Boden (E-019).
  Der Selbsttest ist bestanden.
- Befunde zur Au (Lage der heutigen Ludwig-Nissen-Straße) und zu später angelegten
  Straßen stehen in `docs/offene_fragen.md`.

Belegstufen (`report.py --vergleich 86a91a7`):

| Belegstufe | vorher | nachher | Δ |
|---|---|---|---|
| `gesichert` | 0 (0 %) | 0 (0 %) | +0 |
| `wahrscheinlich` | 0 (0 %) | 15 (2 %) | +15 |
| `historisch_erfunden` | 16 (2 %) | 19 (3 %) | +3 |
| `erfunden` | 631 (98 %) | 634 (95 %) | +3 |
| **gesamt** | 647 | 668 | +21 |
| gewichtet | 0,01 | 0,02 | +0,02 (gerundet) |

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
