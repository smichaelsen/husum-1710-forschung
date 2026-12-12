# Offene Fragen

Fragen an die Projektleitung, Lücken und Quellenbedarf. Erledigte Fragen werden
abgehakt und mit Datum und Ergebnis versehen, nicht gelöscht.

## 1. Grundsatzentscheidungen

- [x] **Stichjahr 1700 oder 1710.** Vorläufig 1700 (`projekt.yaml`). Die Entscheidung
      soll fallen, sobald erste Karten und Stadtansichten vorliegen.
      **Entschieden 2026-12-03: 1710** (E-036). Zustände für 1700 stehen unter `alternativen`.
- [ ] **Belegstufen-Skala:** Wechsel auf Apollonio et al., in welcher Feinheit
      (7, 5 oder 3)? Die Stufentexte und das Flussdiagramm müssen aus den Grafiken des
      Papers übertragen werden.
- [ ] **Vorgelegte Entscheidungen E-001 bis E-013** in `docs/entscheidungen.md`
      bestätigen oder verwerfen. Rückfrage vor allem zu E-004 (Prüfung von KI-Einträgen).
- [ ] **Engine: Unity oder Unreal Engine 5** (Stand 2026-11-15). Die Projektleitung
      erwägt den Wechsel zu Unreal 5, um das Realismusziel aus E-028 zu erreichen. Die
      Entscheidung ist vertagt, bis neue Hardware da ist. Auf dem jetzigen Gerät
      (M1 Pro, 32 GB) fehlt der Plattenplatz. Bis dahin gilt:
      - Arbeit an der Darstellung geht vorrangig in die engine-neutralen Teile:
        Blender-Baukasten, Texturen, Darstellungsregeln, Exportformat (FBX und JSON).
      - In Unity wird nur so viel investiert, wie für Vorschau und Selbsttest nötig ist.
        Kein Umstieg auf URP.
      - Vor der Entscheidung baut ein Probestück (Markt vor der Kirche) dieselben Daten
        in beiden Engines.

## 2. Quellenbedarf, nach Wirkung geordnet

Welche Quelle die meisten Lücken schließt. Konkrete Kandidaten stehen in
`docs/quellen_vorschlaege.md`.

| # | Quelle | Schließt Lücken bei | Betroffen |
|---|---|---|---|
| 1 | **Stadtplan** um 1650–1750, georeferenzierbar | Straßenverlauf, Lage aller Features, Hafen, Au, Schloss und Gräben, Bebauungsgrenzen | alle `lage`- und `verlauf`-Attribute (derzeit 28 mit Lücken) |
| 2 | **Stadtansicht** (Vogelschau oder Profil von See) | Silhouette, Turm und Helm der Marienkirche, Schlosstürme, Haustypen und Stellung der Häuser | GEB-0001 `turm`, `bautyp`; GEB-0002 `bautyp`; künftige `haustyp` und `stellung` |
| 3 | **Älteste Katasterkarte** (auch 19. Jh.) | Parzellen der Innenstadt, damit Hausbreiten; kann Parzellen als `wahrscheinlich` belegen | alle künftigen `parzelle`-Attribute |
| 4 | **Krafft, Kirchen- und Schulhistorie (1723)** | Marienkirche (Bau, Ausstattung), Lateinschule (Gebäude, Lage), Geistliche und Lehrer als belegte Personen | GEB-0001, GEB-0005, Personen |
| 5 | **Einwohnerzahl, Haushalte, Berufe** nahe am Stichjahr (Steuerlisten, Bürgerbuch, Zählungen) | Grundlage für `npc_generator.py` | `/statistik/` (noch leer) |
| 6 | **Kirchenbücher St. Marien** | belegte Personen, Familien, Berufe, Namen der Region für generierte NPCs | `/personen/` (noch leer) |
| 7 | **Baugeschichte des Schlosses** | Gestalt um 1700/1710 im Unterschied zum heutigen Zustand, Torhaus, Garten, Gräben | GEB-0002, GEB-0003, GEL-0001, WAS-0006 |
| 8 | **Deich- und Sielakten / Deichkarten** | Verlauf des Seedeichs, Existenz und Lage eines Siels, Hafenzufahrt | WAS-0003, WAS-0004, WAS-0005 |

**Stand der Recherche (2026-11-15):**
- Nr. 4 (Krafft 1723) und die drei Bände von Laß sind registriert: **Q0005** (Krafft),
  **Q0006** (Laß 1089–1700), **Q0007** (Laß 1701–1750), **Q0008** (Laß 1752).
  Exzerpte mit Fundstellen liegen unter `quellen/exzerpte/`. Zur Einarbeitung bereit
  (Features-Session):
  - **Turm der Marienkirche:** 1669 Spitze nach Blitzschlag abgehauen, Turm danach
    240 Fuß bis zum Gitterwerk; neuer Aufsatz („Verdeck“, 12 Fuß, Kupfer) erst 1731
    (Q0008 S. 15, Q0007 S. 103). Im Stichjahr also **keine hohe Spitze**, sowohl 1700
    als auch 1710. Widerspruch: Q0006 S. 129 nennt schon für 1669 ein „Verdeck“.
    Q0001 (1651) zeigt die Spitze noch; bei Q0004 ist nur der Teil über dem Gitterwerk
    (Laterne) sicher jünger, der Helm darunter könnte älter sein. Lage des Gitterwerks offen.
  - **Dachreiter** = „Schüler-Glockenthurm“, 1588/1591 errichtet, 1592 mit Kupfer
    gedeckt (Q0006 S. 71).
  - **Schanze und Graben 1700:** Schanze beim Finckenteich (ab 1696), am 11.4.1700
    erobert und geschleift; Graben „26 Fuß breit und 10 biß 12 Fuß tief“ zwischen
    Husum und Nordhusum zum Porrenkoog (Q0006 S. 145). Für Abschnitt 4 relevant.
  - **Tore:** Wachen an den Toren 1700 (Q0006 S. 146), Schlagbäume an allen Toren 1712,
    Norder Thor 1724, Tor bei der Schiffbrücke 1731 (Q0007). Betrifft die Frage
    „Befestigung“ in Abschnitt 3.
  - **Personal 1700 gegen 1710:** Archidiakon 1700 Joachim Giese (seit 1691), ab
    24.6.1709 Krafft; Hauptpastor Simon Rachelius (bis 1712); Diakon ab 1706 Johann von
    Strassen; Bürgermeister u. a. Peter Ipsen, Simon Petersen; Amtmann von Bassewitz
    1712 als Präsident belegt (Q0007 S. 20, 35, 38; Q0005).
  - **Q0004:** Die Laterne stammt nach Q0007/Q0008 von 1731. Bezugszeit von Q0004 auf
    „1731-1807“ geändert (Freigabe 2026-11-16).
- [x] PDFs: Von Q0005 bis Q0008 liegen nur Auszüge der zitierten Bildbereiche unter
  `workbench/quellen/` (Entscheidung 2026-11-16, zusammen 51 MB). Weitere MDZ-Seiten
  werden nicht abgelegt (Entscheidung 2026-12-02); Fundstelle mit Scan-Nummer genügt.
- Kirchenbücher (Nr. 6) sind bei Archion digitalisiert und kostenpflichtig (V-004).
- **Q0012 Pontoppidan 1781 (registriert und eingearbeitet 2026-12-03)**: 1767 etwa
  735 Häuser, „alle opførte af Grundmuur“; 2640 Einwohner über 12 Jahre; Geborene, Tote,
  Getraute 1757–1767; Gewerbetreibende je Gewerbe; sechs Stadtquartiere mit Straßen;
  Rathaus 1601 mit Durchfahrt Markt–Schloss; Lateinschule (Bau um 1531) in der Ansicht
  markiert. Bezugszeit 1757–1767, für das Stichjahr höchstens `wahrscheinlich`. Die
  Tafeln sind freie Neuzeichnungen nach Mejer 1651 (Bildvergleich 2026-12-03, siehe
  Exzerpt) und kein unabhängiger Beleg für Stadtgrundriss oder Silhouette; verwendbar sind
  nur die Legendenzuordnungen (Markt, Rathaus, Lohmühle, Lateinschule; Bezugszeit 1781).
- **Q0013 Braun/Hogenberg (registriert und eingearbeitet 2026-12-03)**: Vogelschau
  um 1582–1594. Stützt zusammen mit Mejer die Gestalt von Kirche (Westturm mit Spitzhelm,
  ummauerter Kirchhof) und Schloss vor 1650, den Markt westlich der Kirche, giebelständige
  Häuser mit Treppengiebeln und den Plankenzaun am Südrand. Für das Stichjahr höchstens
  `wahrscheinlich`, nur bei Kontinuität.
  Für Nr. 5 (Einwohner, Berufe) außerdem Momsen 1969 (V-072). **Erledigt 2026-12-03:** als
  Digitalisat gefunden und registriert (Q0028); Ausleihe entfällt (Projektleitung hat ihn von der
  Merkliste genommen).
- **Nr. 5, Stand 2026-12-03:** Laß nennt für 1690–1720 keine Häuser- oder Einwohnerzahl
  (Volltextsuche Q0006–Q0008). Das Mandat zur Haustaxierung vom 14.11.1710 ist am Bild
  bestätigt (Q0007 S. 24). Die städtischen Schatzungs- und Bürgerbücher um 1700 liegen im
  **Kreisarchiv Nordfriesland in Husum**: Bürger-Schatzung 1696, 1702, 1713; Bürgerbuch
  1691–1713; Häuserliste mit Besitzern und Berufen 1733; Kopfsteuer-Register 1717
  (Abschrift); Sootbücher (V-075 bis V-078). Vorschlag: Archivbesuch der Projektleitung,
  zuerst das Hauptbuch der Wohnplätze 1733 (D2-1294) und die Schatzungen 1702 (D2-1303) und
  1713 (D2-1189), Aufnahmen fotografieren. Momsen 1969 vorher lesen: Er dürfte diese
  Bestände kennen.
- **Arcinsys-Recherche 2026-12-03** (V-079 bis V-085): Im Landesarchiv Schleswig liegt die
  **Steuerrolle der Professionen mit Namenlisten aller Kaufleute, Handwerker, Schiffer,
  Höker, Tagelöhner, Veranlagung 1710** (LASH Abt. 7 Nr. 5672), dazu eine **Karte von Husum
  und Osterhusum von 1692** (Abt. 402 A 20 Nr. 11), die Generalvisitation von Amt und Stadt
  1709–1712, Schlossakten 1689–1712 und ein Katasterplan 1:500 von 1897. Betrifft Nr. 1, 3,
  5 und 7 dieser Tabelle. **Frage an die Projektleitung:** Reproduktionen von Abt. 7 Nr. 5672
  und Abt. 402 A 20 Nr. 11 beim Landesarchiv bestellen (kostenpflichtig) oder vor Ort
  einsehen?
- Bibliotheksliteratur zu Nr. 4, 7 und zu Hafen, Schule und Kloster: V-018, V-020,
  V-021 und V-025 bis V-044; Merkliste „Husum um 1700 – Quellenrecherche“ im Konto
  der Projektleitung bei der Stadtbibliothek Husum.

- **Gedruckte Landesbeschreibungen 1770–1853 (2026-12-03):** Zu Nr. 5: Jensen 1840 (Q0025)
  nennt amtliche Einwohnerzahlen 1769: 3342 und 1803: 3658, dazu 1797: 843 Familien (am Bild).
  Schröder 1853 (V-049): 740 Häuser, also kaum mehr als 1767 (735). Zu Personen: Rechelius
  predigte ab 1705 nicht mehr; Vikar war bis 1711 **Zacharias Hasselmann** (Jensen S. 584, am
  Bild), im Stichjahr also der tatsächliche Prediger an St. Marien neben Krafft und von
  Strassen. Eingearbeitet: PER-0083, STA-0110 bis STA-0112; Strohdächer 1839 (Q0026) als
  Widerspruch bei 286 `dachdeckung`-Attributen.
- **Webarchiv husumer-stadtgeschichte.de (2026-12-03):** Funde zu Nr. 1, 2 und 7 sowie zu
  Abschnitt 4 (V-041, V-042, V-091 bis V-103). Zwei belegte Unterschiede 1700/1710, sobald
  registriert: **Baracken** für 200 Soldaten ab 1704 (fertig 1705/06) und Pracherstraße
  (1707), 1700 noch nicht vorhanden (V-092, V-093); **Rathaus-Umbau 1702** (Freitreppe,
  Gewölbe; Datierung ist Hypothese des Autors, V-041). Für Nr. 1: Stadtgrundriss 1775 im
  Kreisarchiv Nordfriesland (V-097) und eine kleine Abbildung der Karte 1692 (V-095).

## 3. Zu prüfende KI-Annahmen

Alles in der Featureliste stammt aus dem KI-Weltwissen. Diese Annahmen wiegen am
schwersten oder sind am unsichersten:

- [ ] Marienkirche: Abbruch erst 1807 (also im Stichjahr vorhanden), gotische
      Hallenkirche, Westturm mit Spitzhelm als Seezeichen, Lage im Bereich des heutigen
      Marktes bzw. der heutigen Marienkirche.
- [ ] Schloss: Bauzeit im späten 16. Jahrhundert; Nutzung im Stichjahr (Amtssitz?
      Witwensitz?); wie stark sich das Bild um 1700 vom heutigen unterscheidet.
- [ ] Torhaus des Schlosses: steht es im Stichjahr? Wo genau liegt es?
- [ ] Rathaus: Lage an der Großstraße, Bau aus dem frühen 17. Jahrhundert.
- [ ] Lateinschule: hat sie ein eigenes Gebäude, und wo steht es?
- [ ] Kloster zum Ritter St. Jürgen: Bestehen, Lage und Gebäude im Stichjahr; der
      genaue Name ist ungeprüft.
- [ ] Straßennamen: Gelten die heutigen Namen (Großstraße, Krämerstraße, Norderstraße,
      Süderstraße, Hohle Gasse, Wasserreihe, Schiffbrücke, Neustadt, Osterende, Zingel)
      schon im Stichjahr? Gibt es die Straßenzüge überhaupt schon?
- [ ] Neustadt: Wann wurde dieser Teil angelegt, und gehört er im Stichjahr zum
      bebauten Stadtgebiet?
- [ ] Hafen: Lage und Ausdehnung, Kaianlagen, Packhäuser.
- [ ] Siel oder Schleuse an der Mündung der Au: Gab es eines? Diese Annahme ist nur
      funktional erschlossen.
- [ ] Brücken über die Au: wie viele, wo, aus welchem Material?
- [ ] **Befestigung:** Meines Wissens hatte Husum keine Stadtmauer. Deshalb gibt es
      kein Feature dafür. Bitte bestätigen. Gab es Tore, Schlagbäume oder Gräben an den
      Ausfallstraßen?
- [ ] Fehlende Features: Wassermühle, Armenhaus, Pastorat, Zollhaus, Werften,
      Fischerhäuser am Hafen, Hospital, Gasthäuser, Galgenplatz? Jedes davon erst
      anlegen, wenn eine Quelle oder ein konkreter Hinweis vorliegt.

## 4. Unterschiede zwischen 1700 und 1710

**Stand 2026-12-03:** Stichjahr ist 1710 (E-036). Die Einträge bleiben als Nachweis, welche
Attribute umgestellt wurden; Hauptwert ist jetzt jeweils der Zustand 1710.

Hierher gehören Attribute, die sich zwischen den beiden Kandidaten nachweislich
unterscheiden. Bisher ist keines belegt. Hinweise aus CLAUDE.md, die noch eine Quelle
brauchen:

- [ ] Johann Melchior Krafft als Archidiakon in Husum (1710; und 1700?).
- [ ] Henning Friedrich von Bassewitz als Amtmann im Schloss (1710; wer ist es 1700?).
- [ ] Bauliche Veränderungen zwischen 1700 und 1710 (Brände, Neubauten, Deichbrüche,
      Sturmfluten)?
- [x] **Baracken** (Q0017, 2026-12-03): GEB-0319 (Langenharmstraße, fertig vermutlich
      Ende 1705) und GEB-0320 (Pracherstraße, fertig 1707) bestehen 1710, nicht 1700.
      `existenz_stichjahr` steht für 1700 auf false, 1710 unter `alternativen`.
      Nachtrag 2026-12-03: Mit Q0023 kommt GEB-0324 (Baracke in Rödemis) hinzu, ebenfalls
      1710 ja, 1700 nein. Bezug nach Q0024 erst „im Sommer 1706“.
- [ ] **Rathaus-Umbau 1702** (Q0016): GEB-0004 `raumaufteilung` – 1700 ebenerdige Halle
      hinter der Arkade, 1710 vermutlich Gewölbekeller und Freitreppe (`alternativen`,
      nur historisch_erfunden, weil die Zuordnung zu 1702 eine Hypothese des Autors ist).
      Dazu `bauzustand` (Ausbesserung 1702) und `ausstattung` (Wappenscheiben 1704, 1705).
- [ ] **Amtsschreiber im Amtshaus** (Q0020, Q0008): GEB-0321 – 1700 Iuarus Geritz
      (PER-0074), 1710 Georg Loseck (PER-0075 oder PER-0076).

## 5. Schema und Werkzeuge

- [ ] **Low-Fi-Build von Hand testen:** Selbsttest im Fenster am 2026-11-15
      erfolgreich (Laufen, Anzeige, Info-Feld, Belegstufen-Modus, Legende). Steuerung
      mit Maus und Tastatur hat noch kein Mensch geprüft.
- [x] **Q0001 georeferenziert** (2026-11-15, E-020) und für die Straßen im
      Low-Fi-Ausschnitt eingearbeitet.
- [ ] **Q0001 weiter einarbeiten:**
  - Kirche und Kirchplatz (Mejer zeigt eine Freifläche westlich der Kirche; der
    heutige Marktplatz liegt anders),
  - „Closter“ (GEB-0006), Schloss mit Garten und Graben, Au, Mühlen, Kleykuhle,
  - Platzhalterhäuser gegen Mejers Häuserreihen abgleichen (z. B. Häuserreihe am Weg
    nördlich der Norderstraße).
- [ ] **Befund Au:** Mejers Au verläuft südlich der Stadt dort, wo heute die
      Ludwig-Nissen-Straße liegt. WAS-0001 sollte danach einen Verlauf bekommen. Wann
      wurde die Au verlegt bzw. überbaut?
- [ ] **Schloss: Widerspruch zwischen Mejer und heute.** Mejers Graben-Quadrat liegt
      rund 140–150 m östlich des heutigen Schlosses, am heutigen Standort zeigt er
      Nebengebäude. War die Anlage 1651 anders angeordnet, oder hat Mejer verschoben?
      Ein Plan oder eine Ansicht des Schlossbezirks aus dem 17./18. Jh. würde helfen.
- [ ] **Häuserreihen prüfen** (`gis/mejer_haeuserreihen.yaml`): Abschnitte und Seiten
      sind von mir auf dem entzerrten Plan abgegriffen. Bitte stichprobenweise
      gegen Q0001 prüfen.
- [ ] **Fehlende Gassen bei Mejer:**
  - eine Gasse mit Häuserreihe zwischen Kirche und Suderſtraße,
  - Gassen westlich der Nord-Süd-Straße zur Kleykuhle hin,
  - der Innenhof-Block zwischen Nord-Süd-Straße und Markt.

  Sie sind noch keine Features; ihre Häuser fehlen deshalb.
- [ ] **Geometrie für Boden und Wasser (Wunsch der Darstellung, E-030):** Diese Features
      haben noch keine Fläche oder Linie und erscheinen deshalb nicht im Modell:
      WAS-0001 Au, WAS-0002 Binnenhafen, WAS-0003 Hafenzufahrt, WAS-0004 Seedeich,
      WAS-0006 Schlossgraben, GEL-0001 Schlossgarten, GEL-0002 Marsch, GEL-0003 Geest.
      Gärten und Höfe hinter den Häuserreihen (Mejer zeigt sie) wären als GEL-Flächen
      mit `nutzung` nützlich. Die Darstellung würde je Nutzung einen eigenen Boden
      zeigen: Wasser, Weide, Acker, Garten, Hof.
- [ ] **Parzellen:** Hausbreiten sind erfunden. Eine Katasterkarte (V-008) würde sie
      als `wahrscheinlich` stützen.
- [ ] **Fassaden:** Treppengiebel, Fachwerk, Utluchten? Eine Stadtansicht aus der Nähe
      oder Bauaufnahmen erhaltener Häuser würde die Darstellungsregeln (E-027) ersetzen.
- [x] **Marienkirche, Registrierung:** V-016 ist als Q0004 registriert (2026-11-15).
- [ ] **Marienkirche, Literatur beschaffen:** V-016 (Stich vor 1807) als Quelle
      aufnehmen. Danach lassen sich Bautyp, Gliederung, Fenster und Dachreiter
      hochstufen. Die Literatur V-017 bis V-021 beschaffen, besonders Laß 1752
      (zeitlich nah am Stichjahr) und Brauer 1939 (Kunstdenkmäler, vermutlich mit
      Grundriss).
- [ ] **Marienkirche, Turmhelm im Stichjahr:** Q0001 (1651) zeigt einen hohen, schlanken
      Spitzhelm, V-016 (vor 1807) einen geschweiften Helm mit barocker Laterne. Wann
      wurde der Helm umgebaut?
- [ ] **Marienkirche, Dachdeckung:** Ziegel, Schiefer oder Blei? Q0001 koloriert das
      Dach blau (Widerspruch bei `material`).
- [ ] **Marienkirche, Lage:** Turm am Tinebrunnen (unregistrierter Hinweis); die
      Georadarmessung 2006 (V-019) würde Lage und Achse klären. Danach Passpunkt P1
      der Georeferenzierung anpassen.
- [ ] **Kloster (GEB-0006):** Mejers „Closter“ liegt wie das heutige Kloster St. Jürgen
      zwischen Norder- und Suderstraße östlich des Kohſtiegs. Kandidat für die
      nächste Hochstufung.
- [ ] **Krämerstraße (STR-0002):** Bei Mejer ist eine Verbindung vom Markt zur Au
      erkennbar, der Verlauf weicht aber ab. Bleibt vorerst `erfunden`.
- [ ] **Später angelegt?** Herzog-Adolf-Straße südlich der Norderstraße und Rote
      Pforte fehlen bei Mejer. Für das Modell werden sie nicht dargestellt.
- [x] **Koßtieg:** Lesung geklärt (2026-11-15): „Kohſtieg“, heute Kuhsteig (STR-0013).
- [ ] **Pflaster:** Quellen zum Straßenbelag um 1700 (Stadtrechnungen,
      Pflasterordnungen, Reiseberichte)?
- [ ] **Platzhalterhäuser:** Große heutige Gebäude (> 350 m²) und Gebäude außerhalb
      von 130 m fehlen; dadurch gibt es Lücken in den Häuserzeilen. Ist das für die
      erste Version in Ordnung?

- [ ] `tools/export_unity.py` und `tools/npc_generator.py` sind erst für Phase 3 bzw.
      sobald Statistiken vorliegen geplant und noch nicht geschrieben.
- [ ] Personen: Für Krafft und Bassewitz noch keine Einträge anlegen, solange keine
      Quelle im Register steht? (Vorschlag: ja, warten.)
- [ ] Koordinaten: Alle Geometrien sind `null`, bis eine georeferenzierte Karte in
      QGIS vorliegt. `gis/husum1700.qgz` ist noch nicht angelegt.

## 6. Befunde und Rückfragen aus der Einarbeitung vom 2026-11-16

Eingetragen von claude-fable-5-2. Einzelheiten stehen in den Features und Exzerpten.

### Widerspruch zu CLAUDE.md

- [x] **Amtmann 1710 ist nicht Bassewitz.** Q0008 (Scan 63–64, am Bild geprüft) führt
      Bassewitz als Amtmann 1711–1713, davor 1711 ein halbes Jahr Bannier, davor Graf
      Reventlow (ab 1684) und Landrat von Wohnsfleth ohne Jahre. Q0007 belegt Bassewitz
      erst am 21.7.1712. Wer 1700 und 1710 amtierte, ist offen (GEB-0002 `amtmann`,
      PER-0069 bis PER-0072). Das Argument für 1710 in `CLAUDE.md` („Bassewitz residiert
      als Amtmann im Schloss“) ist durch die registrierten Quellen nicht gedeckt.
      **Erledigt 2026-12-03:** CLAUDE.md korrigiert (E-036); wer 1710 Amtmann war, bleibt offen
      (GEB-0002 `amtmann`).
- [x] Krafft als Archidiakon 1710: bestätigt (eingeführt 24.6.1709; Q0005, Q0007).
      1700 ist Joachim Giese Archidiakon.

### Belegte Unterschiede 1700 gegen 1710 (zu Abschnitt 4)

- Personal: Archidiakon Giese → Krafft; Diakon Richardi → von Strassen (1706); Küster
  Matthiæ → Carstens (1701/02); Konrektor → Bendel (1706); Subrektor Ebio → Brodersen
  (1704); Kantor Steinbrecher → Laurentius (1702); Landesherr Friedrich IV. († 1702) →
  Carl Friedrich. Unverändert: Hauptpastor Rechelius, Rektor Prætorius, Organist Bruhn.
- Bauten: Rathaus 1702 ausgebessert; Empore der Kirche 1705/06 erweitert; Bücherschrank
  unter dem Turm ab 1708; Hinterhaus in der Süderstraße 1705 abgebrochen (GEB-0318);
  Diakonatshaus 1709 repariert; Hohes Gericht 1707/08 verbessert.
- Befestigung: Schanze beim Finckenteich (GEL-0010) am 11.4.1700 geschleift; Graben
  Husum–Nordhusum (WAS-0010) im Frühjahr 1700 angelegt. **Für Stichjahr 1700 braucht es
  einen Stichtag im Jahr.** (Entfällt mit Stichjahr 1710, E-036.) Für 1710: Schanze weg, Graben unbelegt.
- Deich am Porrenkoog: 1700 intakt, ab 1702 mehrfach gebrochen (WAS-0004).
- Erst nach 1710, also in keinem der beiden Jahre: Galgen vor den Toren (1711),
  Schlagbäume (1712), Feuerspritze (1712), Wachthaus am Schrang (1719).

### Rückfragen zur Einstufung

- [x] **`gesichert` aus Namensbelegen:** STR-0002 Krämerstraße, STR-0006 Wasserreihe,
      STR-0008 Neustadt sind als existent `gesichert`, weil der Name vor und nach dem
      Stichjahr am Bild geprüft belegt ist; bei der Wasserreihe hängt die spätere Seite
      allein an der Flut von 1756. Zu großzügig?
      **Entschieden 2026-12-03:** zulässig nach der Klammerregel (E-033).
- [x] **`gesichert` aus Ratslisten:** PER-0024, -0025, -0026, -0027, -0030, -0031 gelten
      1700 als anwesend, weil Eintritt davor und Tod danach in der Liste stehen.
      **Entschieden 2026-12-03:** zulässig nach der Klammerregel (E-033).
- [ ] **`gesichert` bei Lage in Worten:** GEB-0298 Armenhaus und GEB-0318 Hinterhaus
      haben `lage` `gesichert` ohne Koordinate. GEB-0001 `turm` ist `gesichert` trotz
      des Widerspruchs zum „Verdeck“ (betrifft nur den Abschluss).
- [ ] **„Unbekannt“ zählt als `erfunden`:** 100 Personenattribute mit `wert: null`.
      Eigene Kennzeichnung im Schema einführen?
- [ ] **Statistik:** Einheiten für Schiffe, Quartiere, Pflüge, Paare fehlen
      (Notbehelfe in STA-0025, -0030 bis -0032, -0042, -0016 bis -0018); `bezugsjahr`
      kennt keinen Zeitraum. Fundstellen für STA-0033 (Glaser) und STA-0034 (Barbiere)
      fehlen im Exzerpt Q0006 und sind nachzutragen.
- [ ] **Personen zusammenführen?** Johannes Feddersen (PER-0038, Rat 1708) und Johann
      Feddersen (PER-0041, Kläger 1710); Peter Thomsen 1699 (PER-0052) und 1710 (PER-0043).
- [ ] **Konrektor um 1700:** Q0005 nennt Kistener 1669–1705, die Liste in Q0006
      Dassovius 1669–1705 und Kistner ab 1706. Beide Stellen am Bild geprüft.

### Karte und Lage

- [ ] **Schloss:** Mejer (Q0001) setzt es 139 m östlich des heutigen Standorts.
      Davon hängen Graben, Garten und Torhaus ab. Thurahs Grundriss (V-013) könnte klären.
- [ ] **Rathaus:** `lage` sagt noch „an der Großstraße“ (erfunden); `lagebeschreibung`
      nach Q0006 „am Markt“, mit Fahrweg zum Schloss darunter (STR-0016). Koordinate fehlt.
- [ ] **Markt:** Ist Mejers Freifläche westlich der Kirche (PLA-0003) der Markt (PLA-0001)?
- [ ] **Kirche:** Mitte der Kirchhof-Einfriedung bei Mejer liegt rund 22 m östlich des
      Referenzpunkts von GEB-0001.
- [ ] **Tore:** Lage aller sechs Tore (GEB-0305 bis GEB-0310) fehlt. Nach den Texten
      liegt das Norder Thor bei der Osterende (Schluss der KI). Sind „Süderstes Thor“
      und „Zingel-Thor“ dasselbe?
- [ ] **Bauwerk über der Au** bei Mejer, Pixel (805, 1280): Brücke, Tor oder Schleuse?
- [ ] **Mejer:** Mast- und Pfostensymbole (x 2680–2760, y 815–900): Galgen oder Baken?
      Häuserzeile östlich des Kohſtiegs (y ≈ 895–915) fehlt in `gis/mejer_haeuserreihen.yaml`.
      Passpunkte im Osten (Mühlendamm, Wassermühle) würden die Geometrien verbessern.
- [ ] **Unsicherheitsklassen** in `gis/mejer_abgriff.yaml` (±20/70/150/300 m) bestätigen.
- [ ] **WAS-0004** fasst zwei Deichbänder zusammen; `gesichert` gilt nur für das nördliche.

### Darstellung (für die Blender-/Unity-Session)

- [ ] **Turm der Marienkirche:** Im Stichjahr keine hohe Spitze (Stumpf bis zum
      Gitterwerk, 240 Fuß; Aufsatz erst 1731). `abmessungen` ist angepasst, Blender und
      Export zeichnen aber weiter eine spitze Pyramide. Welches Fußmaß gilt, ist offen.
- [ ] Neue Flächen (Au, Hafen, Gärten, Kirchhof, Teiche) haben jetzt Geometrie;
      `export_unity.py` stellt WAS- und GEL-Flächen noch nicht dar.
- [ ] Mühlen und neue Gebäude sind `modell: landmarke` ohne Blender-Skript.

### Quellenarbeit

- [ ] **PDF-Auszüge** der neu zitierten Scans von Q0005 bis Q0008 fehlen unter
      `workbench/quellen/` (mehrere hundert Scans; MDZ nur nacheinander).
- [ ] **Prüfen am Bild:** alle mit „nur OCR“ vermerkten Stellen; besonders Q0007 Scan 32
      (Mandat 14.11.1710, Haustaxierung) und Scan 9–10 (Preistafel 1699/1700).
- [ ] **Nicht gelesen:** Q0005 S. 105–202 und Beilagen; Q0007 Register und Flut-Anhang;
      Q0008 Urkunden-Anlagen.
- [x] **Registrierung** (Freigabe 2026-11-16): Q0009 Danckwerth/Mejer 1652 (V-002),
      Q0010 Thurah 1749 (V-013), Q0011 Haupt 1887 (V-045).
- [ ] **Q0009 bis Q0011 auswerten:** Exzerpte fehlen noch. Q0009 Scan 113 ist dasselbe
      Blatt wie Q0001, unkoloriert und mit Signatur: Soll es Q0001 als Grundlage der
      Georeferenzierung ablösen? Q0010 Tab. CLI gegen Mejers Schlosslage prüfen.

## 7. Rückfragen aus Q0009 bis Q0011 (2026-11-17)

Eingetragen von claude-opus-5-5.

- [x] **Klammerregel für `gesichert`:** Der Schlossgraben (WAS-0006) ist 1651 (Q0001,
      Q0009) und in den 1740er Jahren (Q0010) belegt, aber von keiner Quelle mit
      Bezugszeit im Stichjahr. Der Validator lässt dann nur `wahrscheinlich` zu. Soll
      eine Klammer aus Belegen davor und danach für `gesichert` genügen? Das betrifft die
      Regel allgemein (bisher bei Straßen und Ratslisten großzügiger gehandhabt, siehe
      Abschnitt 6).
      **Entschieden 2026-12-03 (E-033):** ja, mit Bedingungen; WAS-0006 `existenz_stichjahr`
      ist jetzt `gesichert`, der Validator akzeptiert die Klammer.
- [ ] **Thurahs Maßeinheit:** Tab. CLI ist mit „Fod/Fus“, Tab. CLII mit „alen/ellen“
      beschriftet, die Leisten sind gleich lang. Meterlänge offen. Haupts „125 m“
      entsprächen rechnerisch etwa 0,39 m je Einheit (Schluss der KI).
- [ ] **Nordrichtung bei Thurah:** fehlt. Die Lesung „Blatt um 180° gedreht“ (Q0010,
      Abschnitt 6) ist eine Hypothese und stützt den heutigen Schlossstandort.
- [ ] **Torhaus 1612:** Woher hat Haupt das Jahr? Die Ziffern am Giebelfries (Fig. 684)
      sind im Scan unlesbar; vor Ort oder an einem besseren Scan prüfen.
- [ ] **Laß S. 62 (Q0006, Scan 64) am Bild:** Ist „1180“ das Baujahr der Orgel oder die
      Reparatursumme (Haupt: 5180 M.)? Sind Haupts 10 600 M. die Gesamtsumme der
      Rathaus-Baurechnung?
- [ ] **Hausnummern:** Haupt datiert Große Str. 9 (1582) und „Nr. 24“ (1582). Die
      Haus-Features tragen keine Hausnummer, deshalb ist keine Zuordnung möglich. Eine
      Zuordnung über heutige Adressen bräuchte eine Umnummerierungsliste 1887 → heute.
- [x] **Haustyp `buergerhaus_giebel`:** Vorschlag zur Ergänzung von `schema/haustypen.yaml`
      nach Haupt S. 468–471 und Danckwerth S. 139: „in lübscher Art, nicht breit, sehr
      tief“; Staffelgiebel mit Rundbogenblenden, daneben glatte Dreiecksgiebel; Dielenportal,
      Beischläge, Erker neben dem Eingang, Kellerhals; Variante „Steingiebel auf
      Eichenschwelle“ (Neustadt). Belegstufe des Typs `historisch_erfunden` →
      `wahrscheinlich`. Bitte freigeben.
      **Entschieden 2026-12-03 (E-034):** freigegeben, ohne „Kellerhals“ (keine Fundstelle).
- [x] **Gartenzustand 1700/1710:** GEL-0001 `zustand` ist für 1700 null, für 1710
      „Verfall seit 1702“ (Haupt nach Vernon). Bei einem Wechsel des Stichjahrs umstellen.
      **Erledigt 2026-12-03:** auf 1710 umgestellt (E-036).
- [ ] **Q0009, Scan 113:** soll das unkolorierte, schärfere Exemplar Q0001 als Grundlage
      der Georeferenzierung ablösen? (Platte identisch, Versatz etwa x + 4000, y + 400.)

## 8. Rückfragen aus Q0012 und Q0013 (2026-12-03)

Eingetragen von claude-opus-5-5.

- [ ] **Einwohnerzahl, Widerspruch:** Pontoppidan nennt für 1767 etwa 2640 Einwohner über
      12 Jahre und 735 Häuser (STA-0048, STA-0049); 1769 sollen es 3384 Einwohner gewesen
      sein (V-074, unregistriert). Panten (V-086, unregistriert) schätzt dagegen für das 16.
      Jahrhundert 5000–6000 Einwohner nach dem Steuerregister von 1543 (1168 Wohnungen, die
      Hälfte Keller und Buden, 609 Hausbesitzer) und meint, die Zahl sei in der frühen
      Neuzeit in dieser Größenordnung geblieben. **Erledigt 2026-12-03:** V-086 ist als
      Q0015 registriert, der Widerspruch steht bei STA-0049 und STA-0091; Zahlen 1438 und
      1543 als STA-0087 bis STA-0091. Offen bleibt: Für eine Hochrechnung auf das Stichjahr
      fehlt eine Zahl um 1700; Kandidaten sind die Steuerrolle 1710 (V-079) und die
      Bürger-Schatzungen 1702 und 1713 (V-075).
- [x] **Klammerregel, neue Fälle:** STR-0001 Großstraße (1549/1651 und 1781) und STR-0017
      Fischerstraße (1561 und 1752, beide am Bild) wären nach der bei STR-0002 bis STR-0008
      angewandten Praxis `gesichert`. Sie stehen bis zur Entscheidung (Abschnitt 7) auf
      `wahrscheinlich`.
      **Erledigt 2026-12-03 (E-033):** beide `gesichert`.
- [x] **Massivbau:** Pontoppidan: 1767 „alle Husene opførte af Grundmuur“; Danckwerth 1652:
      „viele grosse steinern Häuser“; Braun/Hogenberg um 1585: hell gefasste Giebelhäuser,
      am Rand dunklere Bauten. Soll das Material der Haustypen danach angepasst werden
      (Vorschlag zu `buergerhaus_giebel` in Abschnitt 7)?
      **Entschieden 2026-12-03 (E-035):** ja; 216 Häuser `material` → `historisch_erfunden`.
- [x] **Brücke und Schleuse an der Au:** Braun/Hogenberg Bd. 5 (Q0014, um 1590) zeigt eine
      lange Holzbrücke mit Damm nach Rödemis, Mejer (1651) an derselben Stelle ein Bauwerk
      mit Bogenöffnung und Dach. Ist das die Schleuse (WAS-0005), ein Tor oder die Brücke?
      Eine Quelle zu Brücke und Schleuse um 1700 fehlt.
      **Stand 2026-12-03 (Q0018):** Iben schreibt, die Brücke im Damm sei 1582 durch eine
      Spülschleuse ersetzt worden (nach Fischer, ohne Quelle); die Karte von 1692 vermerkt
      die „Husumer große Schleuße“ als reparaturbedürftig. Mejers Bogenbau ist danach die
      Schleuse. **Vorschlag:** BRU-0001 und WAS-0005 als ein Bauwerk führen (Schleuse im Damm
      mit Überweg), BRU-0001 `material` dann auf das Schleusenbauwerk umstellen. Bitte
      entscheiden.
      **Entschieden 2026-12-03:** zusammengelegt, siehe `docs/entscheidungen.md` E-032.
- [ ] **Kapelle mit Glockenstuhl bei Rödemis** (Q0014, unten links): welche? Als Feature
      erst anlegen, wenn geklärt.

## 9. Rückfragen aus der Statistikprüfung für 1710 (2026-12-03)

Eingetragen von claude-opus-5-5.

- [x] **Amtmann 1710, Hinweis:** Laß vermerkt zu 1709, die „Frau Land-Räthin von Wohnsfleth“
      sei mit allen Glocken beläutet worden (Q0006 S. 168, Fußnote q, am Bild). Die Familie
      des Landrats von Wohnsfleth war also um 1709 in Husum. Das stützt Wohnsfleth als
      Amtmann um 1710 (GEB-0002 `amtmann`, PER-0070), belegt es aber nicht. Soll das als
      Indiz eingetragen werden (Stufe höchstens `historisch_erfunden`)?
      **Erledigt 2026-12-03:** GEB-0002 `amtmann` Wohnsfleth (`historisch_erfunden`, Reventlow als
      Alternative); PER-0070 `anwesend_stichjahr` true (`historisch_erfunden`).
- [x] **Kirchgeschworene 1707–1713** (Q0006 S. 168–169, am Bild): Michael Peterſen (1707),
      Johannes Janſen (1708), Hans Laſſ (1709), Chriſt. Albrecht Woldſen (1710), Hinrich
      Büſcher (1711), Christian Moriz (1712), Lubbe Hattieſen (1713). Mögliche
      Zusammenführungen: PER-0061, PER-0039, PER-0060, PER-0042, PER-0046, PER-0062 (dort
      „Lubbe Matthiesen“; Druck hier „Hattieſen“). Hinrich Büscher fehlt als Person. Für
      `anwesend_stichjahr` 1710 wären mehrere davon `wahrscheinlich` statt offen. Bitte
      bestätigen, dass die Einarbeitung gewünscht ist.
      **Erledigt 2026-12-03:** eingearbeitet; PER-0060 und neu PER-0078 (Büscher) 1710 `wahrscheinlich`
      anwesend. PER-0062 heißt am Bild in Q0007 S. 48 „Lubbe Hatthieſen“ (OCR „Matthiesen“ war
      falsch); normiert „Hattiesen, Lubbe“, Datei umbenannt. Die Projektleitung hielt „Matthiesen“
      für plausibler: bitte bestätigen oder die Normierung ändern.
      **Entschieden 2026-12-03 (Projektleitung):** „Hattiesen“ bleibt, weil es besser belegt ist
      (drei Druckstellen am Bild mit H, „Matthiesen“ nur aus der OCR).
- [x] **Einwohnerzahl 1710 (Hochrechnung):** Es gibt keine Zählung um 1710. Eine
      Hochrechnung aus den Bestattungen (Untergrenze der Todesfälle; Zählweise 1706
      geändert) und Pontoppidans Zahlen für 1757/1767 bräuchte zwei unbelegte Annahmen
      (Anteil der Bestattungen ohne Geläut, Sterberate). Sie wäre `historisch_erfunden` mit
      großer Spanne. Vorschlag: erst nach Momsen (V-072) und den Schatzungen 1702/1713
      (V-075) anstellen.
      **Entschieden 2026-12-03:** zurückgestellt bis Momsen und Schatzungen vorliegen.

## 10. Rückfragen aus Q0022 (Voss, 2026-12-03)

- [ ] **Reet- und Strohdächer um 1710.** Hinweis der Projektleitung (2026-12-03): Heute gibt
      es in Husum vereinzelt Reetdachhäuser; ob die Tradition durchgehend besteht oder
      wiederbelebt wurde, ist offen. Heutige Dächer sind kein Beleg für 1710. Stand der
      Quellen: Voss (Q0022 S. 6) behauptet für die Zeit nach 1549 Ziegel für „alle“ Dächer,
      das Reskript von 1754 (Q0008 S. 281, nur OCR) setzt weiche Dächer voraus. Klären würden
      das **Brandkassen- oder Brandgilderegister** des 18. Jahrhunderts (Angaben „hart“ oder
      „weich“ gedeckt je Haus) und die Haustaxierung 1710 (Q0007 S. 24, Mandat; Register
      selbst nicht bekannt). Bis dahin: Ziegel `historisch_erfunden` mit Widerspruch (E-037);
      denkbar wäre, Kleinhäuser am Stadtrand und ländliche Häuser mit Reet darzustellen.
      **Nachtrag 2026-12-03 (claude-opus-5-5):** Momsen 1969 (V-072, S. 124, am Bild) bestätigt
      königliche Reskripte von **1754 und 1758**, „daß in Husum möglichst alle Wohnhäuser mit
      Ziegeln gedeckt würden“ (LAS Abt. 10 Nr. 299, V-112). Um 1754 gab es also noch weiche Dächer;
      1860 hatten nur noch 4 von 1418 Gebäuden Stroh. Der Anteil um 1710 bleibt offen. Nächster
      Schritt: Wortlaut der Reskripte in der gedruckten Verordnungssammlung suchen.

## 11. Rückfragen aus Q0023 und Q0024 (Baracken, 2026-12-03)

Eingetragen von claude-opus-5-5.

- [ ] **Eine oder zwei Baracken in der Stadt?** Q0017 nennt zwei (Langenharmstraße ab 1704,
      Pracherstraße fertig 1707), Hielmcrone (Q0023) nur eine in der Pracherstraße. Das
      Modell folgt Q0017; die Maße 148 × 34 Fuß (≈ 43,8 × 10,1 m) stehen bei GEB-0320, könnten
      aber zur größeren Baracke GEB-0319 gehören. Klären würde Knüppel 1972 (V-105, nicht in
      der Stadtbibliothek; Fernleihe?).
- [ ] **Maße 50–60 × 10 m:** Q0017 ordnet sie Friedrichstadt zu, Q0023 Rödemis (GEB-0324).
      Gewählt: Rödemis, mit Widerspruch. Ebenfalls über Knüppel zu klären.
- [ ] **Hofanlage in Rödemis** (Pappeln, schwarzer Lattenzaun, rote Schilderhäuschen) steht
      als `historisch_erfunden`, weil die Beschreibung undatiert ist. Einverstanden, oder
      soll sie als `wahrscheinlich` gelten?
- [ ] **Einquartierung in Bürgerhäusern 1710:** Nach Q0024 lagen auch nach dem Barackenbau
      Soldaten in Bürgerhäusern. Für den NPC-Generator fehlt eine Zahl; Spur sind die Akten
      im Kreisarchiv (V-104).
- [ ] **Rödemishof = Baracke Rödemis?** (Frage der Projektleitung 2026-12-03.) Nicht belegt.
      Der heutige Wohnblock „Rödemishof“ führt seinen Namen laut einer Immobilienanzeige auf
      ein ehemaliges Kanzleigut der Vogtei Rödemis zurück (unbelegt). Die Kaserne lebt dagegen
      im Wegnamen „Bracken“ fort (OSM: Fußweg bei 54,4694 N, 9,0537 O, nahe dem
      Therapiezentrum Rödemis). **Nachtrag 2026-12-03:** Der Rödemishof ist Friedrichstraße 40
      (Projektleitung). Nr. 40 fehlt in OSM; nach den Nachbarhäusern (Nr. 34c, 42, 43) liegt
      sie bei etwa 54,4665 N, 9,0605 O, rund 500–550 m südöstlich des Wegs „Bracken“. Die
      Häuser Friedrichstraße 1–13 stehen dagegen direkt am Weg (40–90 m). Der Rödemishof ist
      damit wohl ein anderer Ort als die Kaserne; das passt zur Herleitung des Namens vom
      Kanzleigut. Offen: Lage und Geschichte des Kanzleiguts; Lage der Baracke auf einer Karte
      vor 1850 (z. B. Jansen 1849, V-097; Karte 1692, V-082).
      **Nachtrag 2026-12-03 (claude-opus-5-5):** Petersen 1839 (Q0026, S. 252, am Bild) nennt
      in Rödemis „das Kanzelleigut Rödemishof“ unter den ansehnlichen Landstellen. Der Name ist
      damit 1839 als Kanzleigut belegt und hängt nicht an der Kaserne.


## 12. Rückfragen aus Q0028 (Momsen 1969, 2026-12-04)

Eingetragen von claude-opus-5-5.

- [ ] **Berufsverteilung für den NPC-Generator.** Momsen liefert die vollständige Berufstabelle 1769
      (Anlage 3, am Bild gelesen, Summe 3342; im Exzerpt Q0028). Für Gastwirte, Vieh- und
      Pferdehändler und Fuhrleute hält er 1769 für einen seuchenbedingten Tiefstand; für sie gibt es
      Zahlen von 1743 (STA-0117, -0118, -0120). Für 1710 selbst nur Glaser (8) und Klempner (0).
      Vorschlag: die Tabelle 1769 als **eine** Statistik je Berufsgruppe anlegen (etwa 80 Einträge,
      `wahrscheinlich` für 1769) und eine Hochrechnung auf 1710 als eigene Statistik
      (`historisch_erfunden`), mit 1743 statt 1769 für die genannten drei Berufe und ohne Gewerbe, die
      erst nach 1710 entstanden (Zuckersieder, Fabriken). Einverstanden, oder lieber erst nach dem
      Kreisarchiv (Schatzungen 1702/1713) und dem Landesarchiv (Steuerrolle 1710, V-079/V-109)?
- [ ] **Hochrechnung der Einwohnerzahl 1710** (zurückgestellt, §9): Jetzt vorhanden sind 723 bebaute
      Grundstücke 1770 (STA-0121), Personen je Gebäude um 1769 (rund 4,8 nach Momsen S. 57), Sterbe-
      und Geburtenziffern 1765–74 (30,4 ‰ und 28,9 ‰) und Momsens Annahme eines Rückgangs im 17. und
      frühen 18. Jh. (S. 31). Die Häuserzahl 1710 fehlt weiter (Haustaxierung 1710, V-058). Soll die
      Hochrechnung jetzt mit großer Spanne angestellt werden oder weiter warten?
- [ ] **Fischerstraße oder Pracherstraße 1710?** Momsen: „hieß bis zum Ende des 18. Jahrhunderts
      Pracherstraße“ (S. 36, ohne Beleg); Laß 1752: „Fischer-Strasse“. Eingetragen als Widerspruch bei
      STR-0017, Wert unverändert. Soll für die Beschilderung im Modell „Pracherstraße“ gelten?
- [ ] **Norder Tor = Ostertor?** Laß 1752 setzt die Borkmühle „vor dem Norder-Thor“, Momsen 1769 „vor
      dem Ostertor“, mit demselben Eigentümer Erichsen. Das spricht dafür, dass GEB-0305 (Norder Thor)
      und GEB-0306 (Oster Thor) dasselbe Tor sein könnten oder dicht beieinander lagen. Am Bild der
      Tafeln und bei Laß prüfen.
- [ ] **Arlewattsche Häuser in der Fischerstraße:** Amtsgrund innerhalb der Stadt (Momsen S. 37, 258).
      Als eigenes Feature anlegen? Für 1710 nicht belegt (Gut erst 1772 parzelliert, Zugehörigkeit
      „ursprünglich“).

## 13. Rückfragen aus Q0029 (Kunstdenkmäler Kreis Husum 1939, 2026-12-04)

Eingetragen von claude-opus-5-5.

- [x] **Datierte Bürgerhäuser als eigene Features?** Q0029 nennt Häuser mit Mauerankern oder
      Inschriften vor 1710 (Liste im Exzerpt Q0029): Großstraße 9 (1582), 18 (um 1570, Wetterfahne
      1624), 30 (1635), 17 (1685?); Markt 1/3 (Beischläge 1605), Markt 30 (1606), ein Haus am Markt
      mit 1625; Neustadt 56 (1675); Norderstraße 21 (Beischläge 1616); Osterende 46 (1701);
      Süderstraße 46 (1693), 49 (1585); Wasserreihe 21 (1594, Krüppelwalm); Westerende 18 (1692,
      abgewalmt). Sie sind die einzigen Häuser, deren Bestand 1710 am Bau belegt ist. Vorschlag: als
      `buergerhaus_giebel` mit Haustyp `gesichert` anlegen. Dafür fehlt die Zuordnung der Hausnummern
      von 1939 zu Koordinaten (Kataster oder Stadtplan um 1939). Liegt so ein Plan vor, oder sollen die
      Häuser zunächst ohne Geometrie angelegt werden? **Entschieden 2026-12-04: ja**, auch wenn die Lage zunächst
      nur `historisch_erfunden` ist. Angelegt als GEB-0325 bis GEB-0344 (E-038).
- [x] **Grenzsteine 1609** (HA unter Krone, „IAH 1609“, bei Feldbergstraße 2 und an der Schleswiger
      Chaussee): als Features (GEL) anlegen? Sie markieren vermutlich die Grenze des Schlossbezirks oder
      des Stadtfelds. **Entschieden 2026-12-04: ja**, angelegt als GEL-0012 und GEL-0013.
- [x] **Gasthaus St. Jürgen: 1531 oder 1563–71?** Q0029 (nach Voß 1902) widerspricht Krafft und Laß,
      eingetragen als Widerspruch. Voß (V-034) liegt als Digitalisat vor; soll er als Quelle registriert
      werden? **Entschieden 2026-12-04: ja**, Voß wird als Q0030 registriert.
- [ ] **Rathaus-Dachreiter:** Q0029 nennt ihn 1939 „alt“, die Ansichten von 1650 und 1768 (nach
      Hielmcrone) zeigen keinen. Im Modell vorerst ohne Dachreiter.
      **Nachtrag 2026-12-04 (claude-opus-5-5):** Die Denkmalliste Nordfriesland 2022 nennt für
      Großstraße 27 „Anbau der Freitreppe und Aufsetzen des Dachreiters von 1702“ (V-132, S. 115).
      Danach hätte das Rathaus 1710 Dachreiter und Freitreppe; die Ansicht von 1768 widerspricht.
      Seit der Registrierung als Q0031 als Widerspruch an GEB-0004 `dachform` eingetragen; Modell
      weiter ohne Dachreiter. Klären ließe es die Kämmereirechnung 1702 (Q0016 Anm. 10).
- [ ] **Feuerordnung 1550 („Lehmdeckung“):** Wortlaut fehlt. Wenn sie in einer gedruckten
      Verordnungssammlung steht, klärt sie die Dachdeckung des 16. Jahrhunderts.
- [ ] **Kavalierhaus und Nordportal des Schlosses:** Q0029 beschreibt ein Kavalierhaus (Backstein,
      Treppengiebel, Treppenturm, Renaissancetür) an der Westseite des Vorplatzes und ein Portal vom
      Anfang des 17. Jh. GEB-0002 führt `cavalierhaus: null`. Erst nach Abgleich mit Thurah (Q0010)
      eintragen?

## 14. Rückfragen aus Q0030 (Voß, Chronik des Gasthauses 1902, 2026-12-04)

Eingetragen von claude-opus-5-5.

- [ ] **GEB-0298 „lange weisse Hauss“ und GEB-0006 Gasthaus: dasselbe Gebäude?** Voß S. 61 nennt das
      1566–71 erbaute Gasthaus selbst im Volksmund „das lange weisse Hauss“; S. 139 liegt „das lange
      Haus“ östlich des Kirchhofs. GEB-0298 (Armenhaus St. Jürgen) wäre dann eine Doppelung. Bisher nur
      als Widerspruch in GEB-0298 eingetragen. Zusammenführen (GEB-0298 als Dublette stilllegen, ID nicht
      wiederverwenden) oder beide behalten?
- [ ] **Bauzeit Gasthaus jetzt 1563–71 (wahrscheinlich).** Der bisherige Wert 1531 (Krafft, Laß) steht in
      der Historie und als Widerspruch. Einverstanden? Für die Darstellung ändert sich nichts, weil der
      Bau 1710 in beiden Fällen steht.
- [ ] **Weiche Dächer:** Das Ratsmandat vom 29. April 1693 gegen das Sodenstechen auf der Lämmerfenne
      (Voß: für Strohdachfirste) ist der nächste Hinweis auf Strohdächer beim Stichjahr. Zusammen mit den
      Reskripten 1754/1758 spricht das dafür, Kleinhäusern (`kleinhaus_trauf`, `bude`) in der Darstellung
      Reet- oder Strohdächer zu geben. Haustyp-Vorgabe ändern (Entscheidung, E-037 betroffen)?
- [ ] **Ziegeleien, Hopfenhof, Schützenhof** (Voß S. 58–60, Lage relativ zu Kirchhof und Mönckeweg) als
      Gelände-Features anlegen? Ob sie 1710 noch bestanden, sagt Voß nicht.

## 15. Rückfragen zu den datierten Bürgerhäusern (E-038, 2026-12-04)

Eingetragen von claude-opus-5-5.

- [ ] **Konkordanz der Hausnummern:** Die Lage der 20 Häuser hängt an der Annahme, dass die
      Nummern von 1939 den heutigen entsprechen. Gibt es einen Stadtplan um 1939, ein
      Brandkataster oder ein Häuserbuch mit alten und neuen Nummern? Damit ließe sich die Lage
      auf `wahrscheinlich` heben. Haupts Nummern von 1887 weichen schon ab.
      **Recherche 2026-12-04 (claude-opus-5-5):** Ein gedrucktes Häuserbuch für Husum ist nicht
      bekannt. Gefunden wurden: (1) die **Denkmalliste Nordfriesland 2022** (V-132), deren
      Datierungen für Neustadt 56, Wasserreihe 21, Markt 1, Markt 3 und Norderstraße 21 mit Q0029
      übereinstimmen. Die Nummern von 1939 sind also für diese 5 Häuser die heutigen. (2) Im
      Kreisarchiv die Akte **Häusernumerierung 1897–1907** (D2-4115, V-133): Damals wurde von
      Quartier-Nummern auf Straßennummern umgestellt; das erklärt die Abweichung bei Haupt 1887.
      (3) **Stadtplan 1900** von Stadtbaumeister Hillbrecht, 1:2500 (V-134), Hauseigentümer um
      1900 und Adressbuch 1900 (V-135). (4) **Brandkataster ab 1760** nach Quartieren (V-136), die
      über Momsens Quartiertabelle (Q0028 S. 37–39) mit V-133 bis auf das Stichjahr zurückreichen.
      Vorschlag: V-132 registrieren (online, sofort nutzbar); beim Kreisarchiv-Besuch V-133,
      V-134 und die Häuserliste 1712 (V-137) ansehen.
      **Stand 2026-12-04:** V-132 ist als Q0031 registriert und eingearbeitet; die Lage der fünf
      Häuser steht auf `wahrscheinlich`. Für die übrigen 15 Häuser aus Q0029 bleibt die Frage
      offen (Kreisarchiv-Besuch, Reihenfolge von der Projektleitung bestätigt: V-137, V-076,
      V-133/V-134).
- [ ] **Ersatz der Reihenhäuser:** 11 generierte Reihenhäuser (u. a. GEB-0077, -0080, -0093)
      sind ausgeschlossen, weil ein datiertes Haus ihre Stelle einnimmt. Einverstanden, oder sollen
      die datierten Häuser lieber zwischen die Reihenhäuser geschoben werden?
- [ ] **Belegstufe bei versetzbaren Bauteilen:** Häuser, die nur über Beischläge oder einen
      Kaminsturz datiert sind (Markt 19, Norderstraße 21, Süderstraße 49), stehen auf
      `wahrscheinlich`. Einverstanden?
- [ ] **Giebelformen im Modell:** Die Häuser tragen ein Attribut `giebel` (Staffelgiebel,
      Krüppelwalm, abgewalmt). Der Low-Fi-Build zeigt nur glatte Satteldächer. Sollen Staffelgiebel
      und Walme im Teilebaukasten ergänzt werden (Phase 3)?

## 16. Rückfragen aus Q0031 (Denkmalliste Kreis Nordfriesland 2022, 2026-12-04)

Eingetragen von claude-opus-5-5.

- [ ] **Baugruppen mit altem Kern:** Hohle Gasse 3, 5, 10, 12 („im Kern 15. Jh.“), Hohle Gasse
      2 und 6 („im Kern 16. Jh.“), Krämerstraße 2–14 („im Kern spätmittelalterlich“) und
      Krämerstraße 8 (zwei spätmittelalterliche Häuser) sind nur als Gruppe datiert. Sollen sie
      wie die Einzelhäuser als Features mit `existenz_stichjahr: wahrscheinlich` angelegt werden?
      Hohle Gasse und Krämerstraße liegen im Modell neben den Mejer-Straßen; die Häuser würden
      frei nach heutiger Adresse gesetzt.
- [x] **Harringhof (Osterhusumer Straße 47):** Als GEB-0352 aufgenommen (E-039, Modellgebiet).
      Noch offen: **Welcher Haustyp oder welche Gestalt?** (Backstein-Wohnhaus eines
      Amtsträgers, kein Bauernhaus.) Bis dahin ohne Grundriss. OSM nennt `construction_year=1764`
      (Widerspruch zu „1. Hälfte 17. Jh.“, unter `bauzeit`).
- [ ] **Schwan-Apotheke (GEB-0345):** Das Haus Großstraße 21 ist 1656 bezeichnet, die
      Apothekenausstattung stammt aus dem 18. Jh. Q0022 nennt um 1710 nur die Ratsapotheke „am
      Markt“ (GEB-0322) und eine zweite, 1682 mit ihr vereinigte Apotheke. War Großstraße 21 diese
      zweite Apotheke? Ohne Beleg bleibt `nutzung` offen.
- [ ] **Scharfrichterhaus (GEB-0351):** Die Nutzung 1710 steht auf `wahrscheinlich` (Klammer
      1638 Scharfrichter, 1769 Scharfrichterhaus im Osterende). Momsen nennt 1769 zwei Häuser
      (III 140–141, mit Fronerei). Einverstanden?

## 17. Rückfragen zum Modellgebiet (E-039, 2026-12-04)

Eingetragen von claude-opus-5-5.

- [ ] **Deichlinie und Küste 1710:** Im Westen des Modellgebiets liegen später eingedeichte
      Köge (Porrenkoog, Dockkoog, Bereich Finkhaushallig). Welche Quellen zeigen Deiche und
      Vorland um 1710? Kandidaten: Mejers Landkarten bei Danckwerth 1652 (V-002), Karte von
      Husum und Osterhusum 1692 (V-082), Feldmarkkarte 1849 (V-097).
      **Recherche 2026-12-04 (claude-opus-5-5), Ergebnis V-142 bis V-156:**
      - Vor dem Stichjahr: Mejers Vermessung der Lundenberg Harde 1642 mit Porrenkoog-Deich und
        Sielen (V-142; abgebildet bei Fischer 1956, V-149), Danckwerth/Mejer 1648/52 (Q0009,
        V-002), Karte 1692 (V-082), Deichgrafenkarte 1679 (V-145, Digitalisat im LASH).
      - Im Stichjahr: Gottorfer Deichakten bis 1712, darin eine Skizze der Südermarsch 1705 und
        der Streit um den Rödemisser Steindamm 1705–1709 (V-152). Nur im LASH, nicht digital.
      - Danach: Flutkarten 1717 (Meier 2011, V-146), Randahl 1744 (V-154), Jakobsen 1775 (V-097),
        Landesaufnahme 1878 (V-156) als Bezugskarte.
      - Literatur frei online: Wohlenberg 1991 und 1989, Meier 2011, Dittmer 1953
        (V-143, V-144, V-146, V-147). ~~Sollen sie registriert werden?~~ Ja, registriert als
        Q0033–Q0036 und eingearbeitet (2026-12-04).
      - ~~Neuer Befund: Padelecker Köge im Südwesten des Modellgebiets 1650–1717 eingedeicht.~~
        **Korrektur:** Padelek und Finkhaushallig liegen in Simonsberg, außerhalb des
        Modellgebiets (Q0036-Exzerpt). Für die Kulisse nach Südwesten bleibt der Befund nützlich.
      - **Stand nach Q0033–Q0036:** Porrenkoog-Seedeich von der Kleikuhle bis Hockensbüll auf
        der heutigen Deichlinie (WAS-0004 `verlauf`, dritte Linie, historisch_erfunden), als
        Stackdeich (`bauweise` wahrscheinlich); davor Vorland „Purren Koegs hallig“ (GEL-0014,
        später Dockkoog); südlich der Au der Südermarsch-Deich mit der Halbmondwehle (WAS-0011).
        Offen bleiben: (a) das Stück am Nordufer der Au zwischen Kleikuhle und Dockkoog (gerade
        Verbindung ohne Vorlage), (b) Mejers Karte 1642 aus Fischer 1956 (V-149) georeferenzieren
        und damit Linie 3 prüfen, (c) der Südermarsch-Deich westlich des Halbmonds bis zur
        Modellgrenze (nur das Band aus Q0001 ist erfasst), (d) die Fläche des Porrenkoogs
        (GEL-0002) reicht bisher nur bis zum Blattrand von Q0001 und sollte bis an den Deich und
        die Geest bei Hockensbüll erweitert werden. Soll ich (c) und (d) aus Q0032 ergänzen?
        **Erledigt 2026-12-05:** (c) Südermarsch-Deich aus Q0032 als zweite Linie von WAS-0004
        (ersetzt das extrapolierte Band aus Q0001); (d) GEL-0002 `lage` = Stadtteil Porrenkoog
        ohne Dockkoog (324 ha). Beides historisch_erfunden. Offen bleiben (a) und (b).
      - **Halber Mond:** Laß meldet 1719 einen neu geschlagenen „halben Mond“ am Porrenkoog,
        Wohlenberg 1989 und das Messtischblatt zeigen die Halbmondwehle südlich der Au (seit 1483).
        Als Widerspruch in WAS-0004 `zustand` eingetragen; für 1710 ohne Folgen.
- [ ] **Dörfer und Höfe im Umland:** Schobüll, Halebüll, Hockensbüll, Lund, Osterhusum,
      Rödemis, Nordhusum, Dreimühlen um 1710: Welche Quellen nennen Häuser- oder Hofzahlen
      (Amtsrechnungen, Erdbücher des Amtes Husum im Landesarchiv)? Bis dahin nur als Orte.
      Gefunden 2026-12-04: Erdbücher des Amtes Husum 1709–1710 für Schobüll, Mildstedt,
      Hattstedt und die Vogtei Rödemis (V-155). Rödemis gehörte damals zum Amt Schwabstedt.
- [ ] **Kleine Teilfläche im Westen:** Die Gemeindegrenze hat eine zweite Fläche von 0,18 km²
      im Watt vor Schobüll (Q0032). Gehört sie ins Modell, oder reicht die Hauptfläche?
- [ ] **`jurisdiktion` nachtragen:** Für Amtsgründe in der Stadt (Schloss, Schlossgrund,
      Fischerstraße, Arlewattsche Häuser nach Momsen) und für Orte am Stadtrand (Wassermühle
      Osterhusum, Ziegeleien) als nächsten Schritt?


## 18. Rückfragen aus Q0037 (Petersen, Mühlen zwischen Eider und Königsau 1988, 2026-12-05)

Eingetragen von claude-opus-5-5.

- [ ] **Stampfmühle bei Rosendahl:** 1691 beantragen die Husumer Bürger Setgast und Geritzen
      eine Stampfmühle „auf der alten Mühlenstelle“ (nach dem Zusammenhang die stillgelegte
      Gutsmühle bei Rosendahl, LAS 7 – 4716); 1706 ist sie gebaut, aber durch Diebstahl des
      Eisens unbrauchbar, Abbruch beantragt. Liegt die Stelle im Modellgebiet, und soll sie als
      Feature angelegt werden (Existenz im Stichjahr offen)? Klären ließe sich das mit V-158.
- [ ] **Zahl der Windmühlen:** Petersen nennt drei zugehörige Windmühlen (1587 nach von
      Schröder 1834, 1804, 1830), Laß 1752 und Q0029 vier im 18. Jh. Als Widerspruch in GEB-0293
      `zugehoerige_windmuehlen` eingetragen; das Modell behält Mejers vier (GEB-0294–0297).
      Akten V-080 (Abt. 7 Nr. 5670) und V-158 könnten den Stand um 1710 klären.
- [ ] **Bautyp Bockmühle:** Für GEB-0294–0297 neu `bautyp: Bockmühle` (wahrscheinlich, regionale
      Typologie). ~~Zeigt Mejers Symbol (Q0001) eine Bockmühle? Am Bild prüfen.~~ **Geprüft
      2026-12-05 (claude-opus-5-5) am unkolorierten Exemplar Q0009 Scan 113:** Alle vier Symbole
      zeigen ein Mühlenhaus mit Giebeldach auf einem Bock mit Streben, ohne Turm und Kappe, also
      ein Bockmühlen-Zeichen. Als Quelle bei `bautyp` ergänzt, Stufe bleibt wahrscheinlich (1651,
      kleines Kartenzeichen). Eine Prüfung durch einen Menschen steht aus. Für das
      Blender-Modell fehlen Maße; Petersen nennt nur Ruten um 80 Fuß an Vergleichsmühlen.

## 19. Rückfragen aus dem Museumsbesuch Nissenhaus (V-159, 2026-12-05)

Eingetragen von claude-opus-5-5. Fotos: `workbench/quellen/Q0038_nissenhaus_*.jpg`.

- [x] ~~**Tafeln registrieren?**~~ Ja, registriert als Q0038 (Projektleitung 2026-12-05).
      Eingearbeitet in GEB-0294–0297 `bautyp` und `schema/haustypen.yaml`
      (`regionalform_beleg`).
- [ ] **Regionalform `laendlich_wohnwirtschaft`:** Die Wandtafel nennt vier Hausformen in
      Nordfriesland. Für Husum (Übergang Geest/Marsch) kommen das Geesthardenhaus („auf der Geest
      und in der Marsch“) und das utlandfriesische Langhaus (Marsch) in Frage, der Haubarg (v. a.
      Eiderstedt) allenfalls für die Südermarsch. Klären mit Kühnast 2000 (V-160) und dem
      Ostenfelder Bauernhaus (V-164). Soll der Haustyp danach in zwei Typen (Geest, Marsch)
      geteilt werden?
- [ ] **Graupenmühle bei Osterhusum:** Die Museumstafel setzt eine Graupenmühle (Galerieholländer,
      Modell 1937) an den Ostrand Husums, Ortsteil Dreimühlen; Laß 1752 nennt eine Graupenmühle
      „bey Osterhusum“ (Hartwig Böhl, Q0008 S. 59–64 laut Exzerpt), Petersen (Q0037 S. 238) eine in Rödemis seit
      1748/49. Für 1710 ohne Folgen (erste Holländer im Amt Husum 1711). Seit wann gilt der Name
      „Dreimühlen“, und steht das Müllerhaus aus dem 18. Jh. in der Denkmalliste (Q0031)?
- [ ] **Kanzel der Marienkirche:** Stammte die Kanzel der Marienkirche (GEB-0001) von Berend
      Cornelissen (V-165)? Q0005 (Krafft) und Q0029 prüfen.
- [ ] **Ausstattung Innenräume** (niedrige Priorität, erst für Innenräume): Kufentruhe aus Eiche,
      erste Hälfte 18. Jh. (Bemalung 1798 später, um 1710 also unbemalt); Schenkschieve 1642
      von Cornelissen als Repräsentationsmöbel; Kupferkanne mit Seitengriff, Gravur „H.R. 1712“
      (Objektdatierung ungeprüft). Alles Vorlagen, keine Belege für bestimmte Husumer Häuser.

## 20. Rückfragen aus Q0039 (Erichsen, Die Husumer Süderstraße 1996, 2026-12-07)

Eingetragen von claude-opus-5-5. Exzerpt: `quellen/exzerpte/Q0039.md`.

- [x] **Süderstraße 46 (GEB-0340, Maueranker 1693):** Erledigt 2026-12-09: Foto der Seite liegt vor. 1988 „Wilhelm Henkens – Tapeten- und Fußbodenbeläge“; ob das Haus von 1693 noch stand, bleibt offen. GEB-0340 unverändert. Ursprüngliche Frage: Die Zeichnung S. 72 (1988) zeigt an
      Nr. 46/48 einen flachen Geschäftsbau; die Bildunterschrift ist im Scan unten abgeschnitten.
      Bitte S. 72/73 mit vollständiger Unterschrift nachfotografieren. Stand das Haus von 1693
      (Q0029, 1939) 1988 noch, oder ist es abgebrochen? Für 1710 ändert das nichts, aber für die
      Bildvorlage.
- [x] **Süderstraße 97 (Handwerkerhaus):** Entschieden 2026-12-09: ja, angelegt als GEB-0353–0355 (Existenz wahrscheinlich, Lage historisch_erfunden). Ursprüngliche Frage: Um 1735 waren dort „drei Grundstücke mit kleinen
      Häusern“, der Giebel stammt von 1743 (S. 53). Für 1710 also drei Kleinhäuser statt eines
      Hauses. Soll an der Stelle (OSM way 422378972) ein Feature mit drei Kleinhäusern angelegt
      bzw. die Mejer-Reihe dort entsprechend geteilt werden (`historisch_erfunden`)?
- [x] **Klostergang / Lämmerfennengang:** Entschieden 2026-12-09: ja, angelegt als STR-0020 (Verlauf nach OSM, historisch_erfunden). Mejer noch nicht geprüft. Ursprüngliche Frage: Ein Gang „vom Kloster über die Süderstraße hinweg“
      zwischen Nr. 80 und 84 „zu den Lämmerfennen“, Wirtschaftsweg fürs Vieh (S. 52, 78). Zeit
      unbekannt. Als Weg-Feature (STR) anlegen? Mejer (Q0001) prüfen, ob dort ein Durchgang
      eingezeichnet ist.
- [x] **Luusmarkt (Kleinmarkt):** Entschieden 2026-12-09: ja, angelegt als PLA-0007 (ohne Fläche). Ursprüngliche Frage: Platz mit Pumpe vor Süderstraße 15/17 (S. 37), Zeit
      unbekannt; Nr. 17 „aus dem 18. Jahrhundert“, 1785 Kirchenwohnungen. Als Platz-Feature
      anlegen, oder erst nach einem älteren Beleg?
- [x] **Tast-Haus Süderstraße 13:** Entschieden 2026-12-09: kein eigenes Feature, bis ein Beleg vorliegt. Tradition „Hermann Tast lebte in diesem Haus um 1530“
      (S. 36), ohne Beleg; nicht in der Denkmalliste (Q0031). Als datiertes Haus wie GEB-0347
      anlegen? Vorschlag: nein, bis ein Beleg vorliegt.
- [ ] **Bürgerhäuser auf dem Gymnasiumsgelände (Süderstraße 2–8):** Für den Bau 1867 wurde „eine
      Reihe von Bürgerhäusern“ abgerissen (S. 30). 1710 stand dort also eine geschlossene
      Häuserreihe. Die Platzhalter an dieser Stelle prüfen.
- [x] **Flurkarte auf den Vorsätzen:** Entschieden 2026-12-09: erst einmal der Stand um 1990,
      bessere Quellen (ALKIS, Urkataster um 1870) später. Beide Vorsatzkarten sind
      georeferenziert (`gis/georef/Q0039_vorsatz_vorn|hinten_*`, im QGIS-Projekt). Vorn
      Polynom 2. Ordnung, Prüfpunkte RMS 2,0 m (Kirchenecken 0,1–0,5 m). Hinten affin,
      Prüfpunkte RMS 1,1 m entlang der Süderstraße. Im Norden der hinteren Karte (St. Jürgen,
      Schöneweg) gibt es keine verlässlichen Passpunkte, weil die Häuser seit 1990 umgebaut
      wurden; dort ist mit mehreren Metern Fehler zu rechnen. Ursprüngliche Frage:
      Flurstücksgrenzen um 1990 für `parzelle` georeferenzieren oder ALKIS bzw. Urkataster
      beschaffen? Hielmcrone vermutet im dichten Parzellengefüge bei Süderstraße/Plan den
      Kern von Osterhusum (S. 29).
- [ ] **Parzellen aus der Flurkarte digitalisieren:** Flurstücke entlang der Süderstraße als
      `parzelle` der Gebäude übernehmen. Wegen Regel 9 höchstens `wahrscheinlich`, und nur
      dort, wo die Teilung nicht offensichtlich jünger ist (Zusammenlegungen,
      Gymnasiumsgelände, Neubauten im Norden). Reihenfolge? Vorschlag: zuerst die
      Süderstraße-Gebäude mit eigenem Feature.
- [x] **Faule Rinne:** Entschieden 2026-12-09: ja, angelegt als WAS-0012 (ohne Geometrie). Ursprüngliche Frage: Unterirdischer Wasserlauf von Nordhusum zur Au beim Klosterkirchhof
      (S. 30). Lag er 1710 offen? Als Gewässer (WAS) anlegen, wenn eine ältere Quelle ihn nennt.
