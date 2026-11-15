# Offene Fragen

Fragen an die Projektleitung, Lücken und Quellenbedarf. Erledigte Fragen werden
abgehakt und mit Datum und Ergebnis versehen, nicht gelöscht.

## 1. Grundsatzentscheidungen

- [ ] **Stichjahr 1700 oder 1710.** Vorläufig 1700 (`projekt.yaml`). Die Entscheidung
      soll fallen, sobald erste Karten und Stadtansichten vorliegen.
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
  - **Q0004:** Die Laterne stammt nach Q0007/Q0008 von 1731. Die Bezugszeit von Q0004
    kann auf „1731-1807“ eingegrenzt werden (Vorschlag, wartet auf Freigabe).
- Die PDFs der vier Digitalisate sind noch nicht unter `quellen/dateien/` abgelegt:
  zusammen etwa 900 MB. Entscheidung offen (Auszüge, Git LFS oder außerhalb von Git).
- Kirchenbücher (Nr. 6) sind bei Archion digitalisiert und kostenpflichtig (V-004).
- Bibliotheksliteratur zu Nr. 4, 7 und zu Hafen, Schule und Kloster: V-018, V-020,
  V-021 und V-025 bis V-044; Merkliste „Husum um 1700 – Quellenrecherche“ im Konto
  der Projektleitung bei der Stadtbibliothek Husum.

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

Hierher gehören Attribute, die sich zwischen den beiden Kandidaten nachweislich
unterscheiden. Bisher ist keines belegt. Hinweise aus CLAUDE.md, die noch eine Quelle
brauchen:

- [ ] Johann Melchior Krafft als Archidiakon in Husum (1710; und 1700?).
- [ ] Henning Friedrich von Bassewitz als Amtmann im Schloss (1710; wer ist es 1700?).
- [ ] Bauliche Veränderungen zwischen 1700 und 1710 (Brände, Neubauten, Deichbrüche,
      Sturmfluten)?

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
