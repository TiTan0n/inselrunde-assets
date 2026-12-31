# Inselrunde V3 · Asset-Wunschliste

Stand 31.12.2026 · 107 Assets · Inhaltsgleich mit [ASSET-REQUESTS.json](ASSET-REQUESTS.json) · Lieferstand: [ASSET-MANIFEST.json](ASSET-MANIFEST.json)

- Die Asset-IDs sind stabil und werden nicht neu vergeben.
- Bei Widerspruch gilt der Änderungswunsch vor der ursprünglichen Beschreibung.
- Dreieckszahlen und Texturgrößen sind geschätzte Obergrenzen und noch nicht je Asset im Spiel gemessen.
- Der Liefer- und Prüfstand steht verbindlich in ASSET-MANIFEST.json. "bestand" ist nur eine Momentaufnahme.
- "erstimport" nennt ältere Manifest-Einträge, die auf die ID passen. Sie sind oft unvollständig, bitte vor einer Neuproduktion prüfen.

## Zuerst ansehen: Änderungswünsche

Aus dem Einbau der drei Pilotlandschaften (Asset-Stand `b145ac7`).

| ID | Name | Wunsch | Bezug |
|---|---|---|---|
| HE-001 | Laub-Atlas Herbst | rundere, kompakte Zweigbüschel für Eiche und Ahorn in Gold, Braun, Gelbgrün | Bezieht sich auf die gelieferte Version 2.0.0. Bitte als neue Version liefern. |
| GE-012 | Gras-Atlas | niedrige, dichte Almpolster, trockene Halme weniger orange, feine Wiesenblumen | Bezieht sich auf die gelieferte Version 1.0.0. Bitte als neue Version liefern. |
| ST-002 | Kalkfels-Kachel | mehr Kontrast, senkrechte Klüfte | Bezieht sich auf die gelieferte Version 1.0.0. Bitte als neue Version liefern. |
| HE-010 | Alte Eiche, Stamm und Äste | Eichenstamm mit Wurzelanlauf, Astpunkte entlang der Äste | Bezieht sich auf den Erstimport. Version 2.0.0 kam danach (Commit 037b5ed) und ist im Spiel noch nicht beurteilt. |
| GE-010 | Fichte, Stamm und Äste | dichte Fichte in drei Formen für den Nahbereich | Vor der Lieferung von Version 1.0.0 (Commit 037b5ed) formuliert. Diese ist im Spiel noch nicht beurteilt. |
| ST-001 | Fernes Bergpanorama | klarere, schneebedeckte Gipfel | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| ST-003 | Felswand-Stücke | Felswand als lange Module, etwa 20 × 10 m, flache Rückseite für 45°-Hänge, Bänder und tiefe Klüfte. Dazu ein Wandfuß mit Schutt | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| HA-006 | Rundbogen-Durchgang | Ladenfront mit Innenraum und warmem Glas | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| HA-007 | Ladenfront mit Glas | Ladenfront mit Innenraum und warmem Glas | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| HA-008 | Markise | Markise in Blauweiß oder einfärbbar | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| HA-016 | Bordstein und Randstein | Bordstein | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HA-021 | Hafenmauer | Kaikante | Noch nicht geliefert. Ergänzt die Spezifikation. |
| ST-007 | Schutt- und Schotterboden | grauer Kalkschutt (Platzhalter: `rocky_trail`) | Noch nicht geliefert. Ergänzt die Spezifikation. |
| ST-020 | Latschenkiefer | buschige Latschenkiefer | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HA-030 | Olivenbaum | knorrige Stämme, dichtere Oliven- und Zitruskronen | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HA-032 | Zitrusbaum im Topf | knorrige Stämme, dichtere Oliven- und Zitruskronen | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HA-033 | Bougainvillea | dichte, hängende Bougainvillea | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HA-040 | Terrakottatopf mit Oleander | Oleander rund, mit echten Blüten | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| HA-046 | Sonnenschirm | gelber Sonnenschirm | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| HA-060 | Boote | Segelboot mit gewölbtem oder gerafftem Segel | Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen. |
| HE-020 | Farn | Farn und Strauch als räumliche Form statt Rosette | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HE-021 | Rotes Unterholz | Farn und Strauch als räumliche Form statt Rosette | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HE-022 | Waldboden mit Laub | Laubstreu als Atlas | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HE-024 | Laub am Straßenrand | Laubstreu als Atlas | Noch nicht geliefert. Ergänzt die Spezifikation. |
| ST-040 | Schneefelder | Schneeoberfläche | Noch nicht geliefert. Ergänzt die Spezifikation. |
| HA-017 | Baumscheibe und Pflasterdetails | Baumscheibe | Noch nicht geliefert. Ergänzt die Spezifikation. |

## Allgemeine Regeln

- Spiel: Browser, Three.js r160, WebGL 2. Stil semi-realistisch, leicht stilisiert. Kein Fotorealismus, kein klotziges Low-Poly.
- Maßstab 1 Einheit = 1 Meter, Y oben, Vorderseite +Z, Ursprung unten Mitte, Transformationen angewendet. Abweichungen stehen beim Asset.
- 3D: GLB (glTF 2.0) ohne Draco/Meshopt, je LOD eine Datei: id_name_v1_lod0.glb, _lod1, _lod2. Gleicher Ursprung und Umriss auf allen Stufen.
- Dreiecke sind Obergrenzen je Variante in der Reihenfolge LOD0 / LOD1 / LOD2.
- Texturen: PNG, Zweierpotenzen. Farbe sRGB, Normal OpenGL (Y+), Rauheit als Graustufen linear, Alpha im Farbbild. Metall nur, wo genannt.
- Maps-Kürzel: F = Farbe, N = Normal, R = Rauheit, A = Alpha, E = Leuchtmaske.
- Kein eingebackenes Sonnenlicht, keine Schlagschatten, keine Schrift, Logos, Wasserzeichen.
- Alpha-Karten: Blattfarbe unter durchsichtigen Pixeln fortsetzen, mindestens 16 px Abstand zwischen Feldern.
- Kacheln: nahtlos in beide Richtungen, ohne auffällige Einzelmotive.
- Höchstens 2 Materialien je Modell. Assets derselben Gruppe teilen sich den genannten Atlas.
- Rechte: nur selbst Erzeugtes oder CC0, je Asset eine Zeile in QUELLEN.txt. Das Repository ist öffentlich.
- Asset-IDs bleiben unverändert. GE = gemeinsam, ST = Stelvio, HA = Hafenstadt, HE = Herbstwald.
- Status: ALT-n = Nummer n der ersten Wunschliste, NEU = kommt hinzu. Bei ALT zuerst prüfen, ob es schon erstellt ist. Dann nur fehlende Teile ergänzen und die ID zuordnen.
- Gelingt ein 3D-Modell nicht überzeugend: Texturen plus Ansichten vorne, Seite, oben liefern und das im Manifest vermerken.

Gruppen:

- HA-001 bis HA-011 teilen sich den Atlas HA-012. Raster 1,5 m, Geschosshöhe 3,2 m.
- HA-040 bis HA-049 teilen sich einen Atlas 1024x1024 (F+A, N, R, E).

## Reihenfolge

1. P0-Texturen: HE-001, GE-001, GE-012, ST-002, HA-012 bis HA-015, HA-022
2. P0-Modelle: HA-020, HA-001 bis HA-011, HE-010 bis HE-013, GE-010, ST-003 bis ST-005
3. Rest von P0, danach P1, P2, P3

Nicht nötig: Fahrer, Fahrräder, Mitfahrer, Passanten, Fahrbahn mit Markierung, Himmel, Wasser, Nebel, Lichtstrahlen, Regen.

## Abgabe

- Ordner: gemeinsam/, stelvio/, hafenstadt/, herbstwald/, darin je Asset ein Ordner mit der Asset-ID
- previews/: je Asset ein Bild von schräg vorn vor neutralem Grau, bei 3D zusätzlich mit 1,8 m großer Figur als Größenvergleich
- ASSET-MANIFEST.json: je Asset ID, Version, Status (fertig, Entwurf, nur Textur), Dateien, echte Dreiecke je LOD, Maße, Texturgrößen, bekannte Mängel
- QUELLEN.txt: je Asset Herkunft, Werkzeug, Lizenz
- Änderungen an fertigen Assets als neue Version (v2), alte Datei nicht überschreiben

## P0 · Unverzichtbare Grundlagen

### P0 · Gemeinsam

#### GE-001 · Laub- und Nadel-Atlas Grün

- **Herkunft:** ALT-2
- **Beschreibung:** 2 Fichtenzweige, 2 Latschenkiefer, 1 Pinie, 1 Olive, 1 Zitrusbaum mit Früchten, 1 Bougainvillea pink
- **Zweck:** Kronen und Sträucher in allen drei Landschaften
- **Varianten:** 8 Felder
- **Maße:** je Zweig 0,6 bis 1,2 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 2048x2048, Raster 4x2
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** wie HE-001
- **Integration:** für GE-010, ST-020, HA-030 bis HA-034
- **Benötigt:** keine anderen Assets
- **Passt zu:** HE-001, GE-010, ST-020, HA-030, HA-031, HA-032, HA-033, HA-034
- **Bestand:** Version 2.0.0 geliefert (ready), Erstimport: `gemeinsam.green`

#### GE-010 · Fichte, Stamm und Äste

- **Herkunft:** NEU
- **Beschreibung:** schlanke, unregelmäßig gestufte Fichte, Äste leicht hängend, unten einzelne kahle Äste
- **Zweck:** Bergwald im Stelvio, dunkle Akzente im Herbstwald
- **Varianten:** 3 (jung 5 m, normal 14 m, alt 20 m)
- **Maße:** siehe Varianten
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 2.000 / 600 / 150
- **Textur:** Rinde 512x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Astpunkte in Etagen, keine Kegelform
- **Integration:** Nadeln aus GE-001
- **Benötigt:** GE-001
- **Bestand:** Version 1.0.0 geliefert (ready)
- **Änderungswunsch:** dichte Fichte in drei Formen für den Nahbereich. Vor der Lieferung von Version 1.0.0 (Commit 037b5ed) formuliert. Diese ist im Spiel noch nicht beurteilt.

#### GE-011 · Fernbilder der Bäume

- **Herkunft:** NEU
- **Beschreibung:** jeder Baum komplett belaubt, frontal, neutral beleuchtet: Eiche, Ahorn, Birke, Buche, Fichte, Pinie, Olive, Laubbaum grün
- **Zweck:** Bäume ab etwa 80 m Entfernung
- **Varianten:** 8 Arten zu je 2 Ansichten
- **Maße:** Feld entspricht 20 x 20 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 2048x2048, Raster 4x4
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Stammfuß unten Mitte, gleicher Maßstab in allen Feldern
- **Integration:** Farben müssen zu HE-001 und GE-001 passen, sonst springt das Bild beim Wechsel
- **Benötigt:** keine anderen Assets
- **Passt zu:** HE-001, GE-001
- **Bestand:** noch nicht unter dieser ID geliefert

#### GE-012 · Gras-Atlas

- **Herkunft:** NEU
- **Beschreibung:** weiche, feine Grasbüschel mit vielen dünnen Halmen: 4 sattgrün, 4 alpin kurz, 4 herbstlich trocken, 4 mit Samenständen. Keine großen, spitzen Dreiecke
- **Zweck:** Straßenrand und Wiesen in Stelvio und Herbstwald
- **Varianten:** 16 Felder
- **Maße:** 0,15 bis 0,6 m hoch
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 2048x2048, Raster 4x4
- **Maps:** F+A
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** frontal, Halme unten geschlossen, oben locker auslaufend
- **Integration:** wird tausendfach gezeichnet, deshalb wenig leere Fläche je Feld
- **Benötigt:** keine anderen Assets
- **Bestand:** Version 1.0.0 geliefert (ready)
- **Änderungswunsch:** niedrige, dichte Almpolster, trockene Halme weniger orange, feine Wiesenblumen. Bezieht sich auf die gelieferte Version 1.0.0. Bitte als neue Version liefern.

### P0 · Stelvio

#### ST-001 · Fernes Bergpanorama

- **Herkunft:** ALT-6
- **Beschreibung:** zerklüftete Kalkgipfel mit Schneeresten, bewaldete Täler, drei Tiefenebenen (nah, mittel, fern)
- **Zweck:** Hintergrundketten
- **Varianten:** 3 Ebenen
- **Maße:** Rundumbild
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** je 4096x1024
- **Maps:** F+A
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** links und rechts nahtlos, diffuse Beleuchtung, kein Himmel, kein Dunst
- **Integration:** Dunst und Tageszeit macht das Spiel
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `stelvio.panorama.stelvio_near`, `stelvio.panorama.stelvio_mid`, `stelvio.panorama.stelvio_far`
- **Änderungswunsch:** klarere, schneebedeckte Gipfel. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

#### ST-002 · Kalkfels-Kachel

- **Herkunft:** ALT-7
- **Beschreibung:** grau bis warmgrau, schräge Gesteinsschichten, Risse, Bruchkanten
- **Zweck:** gemeinsames Material aller Alpenfelsen und steilen Hänge
- **Varianten:** 1
- **Maße:** Bild = 4 x 4 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** ohne starke Einzelrisse, wird von drei Seiten projiziert
- **Integration:** für ST-003 bis ST-006
- **Benötigt:** keine anderen Assets
- **Passt zu:** ST-003, ST-004, ST-005, ST-006
- **Bestand:** Version 1.0.0 geliefert (ready)
- **Änderungswunsch:** mehr Kontrast, senkrechte Klüfte. Bezieht sich auf die gelieferte Version 1.0.0. Bitte als neue Version liefern.

#### ST-003 · Felswand-Stücke

- **Herkunft:** ALT-7
- **Beschreibung:** steile, gestufte Wände mit Bändern, Überhängen und Rissen
- **Zweck:** Hangseite der Passstraße
- **Varianten:** 3
- **Maße:** 8 bis 15 m breit, 6 bis 12 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 4.000 / 1.200 / 300
- **Textur:** ST-002
- **Maps:** Vertexfarbe für Bewuchs
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Rückseite offen, Ränder laufen unregelmäßig aus
- **Integration:** überlappend gesetzt, bis 30 Grad gedreht und 0,7 bis 1,6-fach skaliert
- **Benötigt:** ST-002
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `stelvio.rocks.cliff_1`, `stelvio.rocks.cliff_2`, `stelvio.rocks.cliff_3`
- **Änderungswunsch:** Felswand als lange Module, etwa 20 × 10 m, flache Rückseite für 45°-Hänge, Bänder und tiefe Klüfte. Dazu ein Wandfuß mit Schutt. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

#### ST-004 · Felsbrocken alpin

- **Herkunft:** ALT-7
- **Beschreibung:** kantige Kalkbrocken mit flachen Bruchflächen
- **Zweck:** Wiesen, Straßenrand, Fuß der Wände
- **Varianten:** 3
- **Maße:** 1 bis 3 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 800 / 250 / 60
- **Textur:** ST-002
- **Maps:** keine eigenen
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** von allen Seiten geschlossen, frei drehbar
- **Integration:** steckt 10 bis 30 % im Boden
- **Benötigt:** ST-002
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `stelvio.rocks.boulder_1`, `stelvio.rocks.boulder_2`, `stelvio.rocks.boulder_3`

#### ST-005 · Große Felstürme und Grate

- **Herkunft:** NEU
- **Beschreibung:** markante Gipfelformen wie in der Stelvio-Seitenansicht: senkrechte Türme, Scharten, breite Sockel
- **Zweck:** Berge in 200 bis 1.500 m Entfernung, ersetzt kegelförmige Gipfel
- **Varianten:** 4
- **Maße:** 80 bis 250 m breit, 60 bis 180 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 6.000 / 2.000 / 500
- **Textur:** Farbe und Normal je Variante 1024x1024
- **Maps:** F, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Sockel läuft flach aus, Rückseite einfach geschlossen
- **Integration:** sitzt auf dem vorhandenen Gelände, Strecke bleibt unverändert
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P0 · Hafenstadt

#### HA-001 · Fenster mit offenen Holzläden

- **Herkunft:** ALT-4
- **Beschreibung:** zurückgesetztes Sprossenfenster, Steinrahmen, Fensterbank, zwei aufgeklappte Lamellenläden
- **Zweck:** Standardfenster aller Häuser
- **Varianten:** 2 (dunkelgrün, blaugrau)
- **Maße:** Fenster 1,0 x 1,6 m, mit Läden 2,0 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 80 / 12
- **Textur:** HA-012
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** Laibung mindestens 0,15 m tief, Glas als eigener UV-Bereich
- **Integration:** Glas leuchtet nachts über die Maske E
- **Benötigt:** HA-012
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.window_open_green`, `hafenstadt.facade.window_open_blue`

#### HA-002 · Fenster mit geschlossenen Läden

- **Herkunft:** ALT-4
- **Beschreibung:** wie HA-001, Läden geschlossen, leicht verwittert
- **Zweck:** Abwechslung in der Fassade
- **Varianten:** 2
- **Maße:** 1,0 x 1,6 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 200 / 40 / 8
- **Textur:** HA-012
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** gleicher Rahmen wie HA-001
- **Integration:** tauscht 1:1 mit HA-001
- **Benötigt:** HA-012
- **Passt zu:** HA-001
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.window_closed_green`, `hafenstadt.facade.window_closed_blue`

#### HA-003 · Balkon mit Eisengeländer

- **Herkunft:** ALT-4
- **Beschreibung:** Steinplatte auf zwei Konsolen, feines schmiedeeisernes Geländer
- **Zweck:** Tiefe und Schatten an der Fassade
- **Varianten:** 2 (gerade Stäbe, verziert)
- **Maße:** 2,4 x 0,9 m, Geländer 1,0 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 900 / 150 / 30
- **Textur:** HA-012
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** ab LOD1 Geländer als Alpha-Fläche
- **Integration:** sitzt vor HA-004, Blumenkästen HA-041 passen auf das Geländer
- **Benötigt:** HA-012
- **Passt zu:** HA-004, HA-041
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.balcony_iron`

#### HA-004 · Balkontür

- **Herkunft:** NEU
- **Beschreibung:** hohe zweiflügelige Glastür mit Läden und Steinrahmen
- **Zweck:** Zugang hinter jedem Balkon
- **Varianten:** 2
- **Maße:** 1,2 x 2,4 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 80 / 12
- **Textur:** HA-012
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** wie HA-001
- **Integration:** zusammen mit HA-003
- **Benötigt:** HA-012
- **Passt zu:** HA-001, HA-003
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-005 · Haustür mit Steinrahmen

- **Herkunft:** ALT-4
- **Beschreibung:** alte Holztür mit Kassetten, Steinrahmen, eine Stufe
- **Zweck:** Eingänge im Erdgeschoss
- **Varianten:** 3 (Holz natur, grün, blau)
- **Maße:** 1,2 x 2,4 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 80 / 12
- **Textur:** HA-012
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** Laibung 0,25 m tief
- **Integration:** Erdgeschossraster
- **Benötigt:** HA-012
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.door_stone`

#### HA-006 · Rundbogen-Durchgang

- **Herkunft:** ALT-4
- **Beschreibung:** Naturstein-Bogen mit Schlussstein und sichtbarer Tiefe
- **Zweck:** Arkaden, Cafés, Gassen wie im Zielbild links
- **Varianten:** 2 (offen, mit Glastür)
- **Maße:** 3,0 x 3,2 m, 0,6 m tief
- **Format:** GLB
- **Max. Dreiecke je LOD:** 500 / 120 / 30
- **Textur:** HA-012
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** seitlich aneinanderreihbar
- **Integration:** Erdgeschoss, warmes Licht dahinter
- **Benötigt:** HA-012
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.arch`
- **Änderungswunsch:** Ladenfront mit Innenraum und warmem Glas. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

#### HA-007 · Ladenfront mit Glas

- **Herkunft:** ALT-4
- **Beschreibung:** hölzerne Schaufensterfront mit Tür, Sockel und Gesims, Schildfläche leer
- **Zweck:** kleine Geschäfte und Cafés
- **Varianten:** 3 (Café, Bäckerei, Boutique)
- **Maße:** 3,0 x 3,0 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 600 / 120 / 24
- **Textur:** HA-012
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** keine Schrift, Schildfläche als eigener UV-Bereich
- **Integration:** Innenraum zeichnet das Spiel per Shader
- **Benötigt:** HA-012
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.shop`
- **Änderungswunsch:** Ladenfront mit Innenraum und warmem Glas. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

#### HA-008 · Markise

- **Herkunft:** ALT-4
- **Beschreibung:** leicht durchhängender Stoff mit gewelltem Rand
- **Zweck:** Farbakzent und Schatten über Läden
- **Varianten:** 4 (creme, blau-weiß, rot-weiß, grün)
- **Maße:** 3,0 x 1,5 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 200 / 40 / 8
- **Textur:** HA-012
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** beidseitig sichtbar
- **Integration:** hängt über HA-007 auf 2,8 m
- **Benötigt:** HA-012
- **Passt zu:** HA-007
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.awning_plain`, `hafenstadt.facade.awning_striped`
- **Änderungswunsch:** Markise in Blauweiß oder einfärbbar. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

#### HA-009 · Dachrand mit Ziegelreihe

- **Herkunft:** ALT-4
- **Beschreibung:** überstehende Mönch-und-Nonne-Reihe mit schmalem Gesims und Dachrinne
- **Zweck:** plastische Dachkante, wichtigste Linie der Silhouette
- **Varianten:** 2 (Traufe, Ortgang)
- **Maße:** 1,5 m lang
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 40 / 8
- **Textur:** HA-012, HA-013
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** seitlich nahtlos aneinanderreihbar
- **Integration:** an Dachflächen mit HA-013
- **Benötigt:** HA-012, HA-013
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.eaves`

#### HA-010 · Dachfirst und Gratziegel

- **Herkunft:** NEU
- **Beschreibung:** Reihe halbrunder Firstziegel, leicht unregelmäßig
- **Zweck:** Abschluss der Dächer
- **Varianten:** 2 (First, Ende)
- **Maße:** 1,5 m lang
- **Format:** GLB
- **Max. Dreiecke je LOD:** 200 / 30 / 6
- **Textur:** HA-013
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** aneinanderreihbar
- **Integration:** Farbe wie HA-013
- **Benötigt:** HA-013
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-011 · Schornstein

- **Herkunft:** ALT-4
- **Beschreibung:** verputzter Schornstein mit Ziegelhaube
- **Zweck:** belebt die Dachlandschaft
- **Varianten:** 3
- **Maße:** 0,6 x 1,2 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 150 / 40 / 10
- **Textur:** HA-012
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Fuß 0,5 m länger zum Versenken
- **Integration:** 1 bis 3 je Dach
- **Benötigt:** HA-012
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.facade.chimney`

#### HA-012 · Fassaden-Atlas

- **Herkunft:** ALT-4
- **Beschreibung:** Holz, Eisen, Stein, Stoff, Glas für HA-001 bis HA-011
- **Zweck:** ein Material für alle Bauteile
- **Varianten:** 1
- **Maße:** 256 px je Meter
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 2048x2048
- **Maps:** F+A, N, R, E
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** 16 px Abstand
- **Integration:** UV-Plan als Bild mitliefern
- **Benötigt:** keine anderen Assets
- **Passt zu:** HA-001, HA-002, HA-003, HA-004, HA-005, HA-006, HA-007, HA-008, HA-009, HA-010, HA-011
- **Bestand:** Version 2.0.0 geliefert (experimental)

#### HA-013 · Terrakotta-Dachziegel

- **Herkunft:** ALT-5
- **Beschreibung:** Mönch und Nonne, warme Rottöne mit leichter Streuung, einzelne helle Ziegel
- **Zweck:** alle Dachflächen
- **Varianten:** 1
- **Maße:** Bild = 2 x 2 m, etwa 10 Reihen
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R (etwa 0,85)
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Ziegelreihen verlaufen senkrecht im Bild
- **Integration:** für HA-009, HA-010
- **Benötigt:** keine anderen Assets
- **Passt zu:** HA-009, HA-010
- **Bestand:** Version 1.0.0 geliefert (ready), Erstimport: `hafenstadt.roof`

#### HA-014 · Putz mediterran

- **Herkunft:** NEU
- **Beschreibung:** feiner, handgezogener Kalkputz, sanft wolkig, neutral hell
- **Zweck:** große Hauswände
- **Varianten:** 2 (glatt, leicht verwittert)
- **Maße:** Bild = 3 x 3 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Farbe fast weiß, wird im Spiel in Creme, Ocker, Rosa und Terrakotta eingefärbt
- **Integration:** keine harten Flecken, sonst fällt die Wiederholung auf
- **Benötigt:** keine anderen Assets
- **Bestand:** Version 1.0.0 geliefert (ready)

#### HA-015 · Kalkstein-Pflaster

- **Herkunft:** ALT-10
- **Beschreibung:** helle, warme Platten im unregelmäßigen Verband, dezente Fugen
- **Zweck:** Promenade und Plätze
- **Varianten:** 1
- **Maße:** Bild = 3 x 3 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Rauheit so, dass Regen glaubwürdig wirkt
- **Integration:** grenzt an HA-016
- **Benötigt:** keine anderen Assets
- **Passt zu:** HA-016
- **Bestand:** Version 1.0.0 geliefert (ready), Erstimport: `hafenstadt.paving`

#### HA-016 · Bordstein und Randstein

- **Herkunft:** NEU
- **Beschreibung:** abgerundeter Kalkstein-Bordstein mit Fugen
- **Zweck:** Kante zwischen Straße und Gehweg
- **Varianten:** 3 (gerade, abgesenkt, Ecke)
- **Maße:** 1,5 m lang, 0,25 m breit, 0,14 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 80 / 20
- **Textur:** HA-015
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** aneinanderreihbar, folgt leichten Kurven
- **Integration:** Straßenbreite bleibt gleich
- **Benötigt:** HA-015
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Bordstein. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HA-020 · Dattelpalme

- **Herkunft:** ALT-3
- **Beschreibung:** 24 bis 30 gebogene Wedel je 3 m, Stamm mit Rautenmuster, vertrocknete Wedelreste am Ansatz
- **Zweck:** Allee an der Promenade
- **Varianten:** 2
- **Maße:** 7 bis 9 m hoch, Stamm 0,45 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 6.000 / 2.000 / 400
- **Textur:** Rinde 512x1024, Wedel 1024x512
- **Maps:** F, N, R, Wedel F+A
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Wedel beidseitig, Vertexfarbe Rot = Windstärke (Ansatz 0, Spitze 1)
- **Integration:** alle 12 bis 15 m gesetzt
- **Benötigt:** keine anderen Assets
- **Bestand:** Version 2.0.0 geliefert (experimental), Erstimport: `hafenstadt.palm.palm_1`, `hafenstadt.palm.palm_2`

#### HA-021 · Hafenmauer

- **Herkunft:** NEU
- **Beschreibung:** niedrige Natursteinmauer mit flachen Decksteinen wie im Zielbild
- **Zweck:** Abschluss der Promenade zum Wasser
- **Varianten:** 4 (gerade, Ende, Öffnung mit Stufen, Ecke)
- **Maße:** 3,0 m lang, 0,5 m dick, 0,9 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 100 / 24
- **Textur:** HA-022
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** aneinanderreihbar
- **Integration:** steht auf HA-023
- **Benötigt:** HA-022
- **Passt zu:** HA-023
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Kaikante. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HA-022 · Bruchstein-Mauerwerk

- **Herkunft:** NEU
- **Beschreibung:** heller, unregelmäßiger Kalkbruchstein mit Mörtelfugen
- **Zweck:** Mauern, Haussockel, Hochbeete
- **Varianten:** 1
- **Maße:** Bild = 2 x 2 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** waagerechte Lagen
- **Integration:** für HA-021, HA-044
- **Benötigt:** keine anderen Assets
- **Passt zu:** HA-021, HA-044
- **Bestand:** Version 1.0.0 geliefert (ready)

#### HA-023 · Kaimauer zum Wasser

- **Herkunft:** NEU
- **Beschreibung:** große Steinquader, unten dunkel, feucht und mit Algenrand
- **Zweck:** glaubwürdiges Ufer unterhalb der Promenade
- **Varianten:** 3 (gerade, mit Treppe, mit Eisenleiter)
- **Maße:** 6 m lang, 3 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 600 / 150 / 30
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Wasserlinie bei 1,2 m unter Oberkante
- **Integration:** aneinanderreihbar
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P0 · Herbstwald

#### HE-001 · Laub-Atlas Herbst

- **Herkunft:** ALT-1
- **Beschreibung:** 8 einzelne belaubte Zweige, flach von vorn, locker mit Lücken: 3 Eiche/Ahorn orange-rot, 2 Birke gelb, 2 Buche kupfer, 1 grün-gelb. Einzelne Blätter erkennbar, natürliche Farbstreuung
- **Zweck:** Zweigkarten für organische Kronen
- **Varianten:** 8 Felder
- **Maße:** je Zweig 0,8 bis 1,2 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 2048x2048, Raster 4x2
- **Maps:** F+A, N, R (Rauheit etwa 0,8)
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Zweigansatz jeweils unten Mitte im Feld, Raster exakt einhalten
- **Integration:** wird auf die Astpunkte von HE-010 bis HE-013 gesetzt
- **Benötigt:** keine anderen Assets
- **Passt zu:** HE-010, HE-011, HE-012, HE-013
- **Bestand:** Version 2.0.0 geliefert (ready), Erstimport: `herbstwald.autumn`
- **Änderungswunsch:** rundere, kompakte Zweigbüschel für Eiche und Ahorn in Gold, Braun, Gelbgrün. Bezieht sich auf die gelieferte Version 2.0.0. Bitte als neue Version liefern.

#### HE-010 · Alte Eiche, Stamm und Äste

- **Herkunft:** ALT-8
- **Beschreibung:** knorriger, dicker Stamm mit Wurzelanlauf und weit ausladenden, fast waagerechten Ästen, moosiger Fuß
- **Zweck:** Blickfang direkt an der Straße, Krone ragt über die Fahrbahn
- **Varianten:** 2
- **Maße:** 14 m hoch, Stamm 1,3 m dick, Krone 14 m breit
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 3.000 / 900 / 200
- **Textur:** Rinde 512x1024, senkrecht nahtlos
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ohne Blätter. JSON mit 60 bis 120 Astpunkten (Position, Richtung, Größe)
- **Integration:** Laub aus HE-001. Unterste Äste mindestens 4,5 m über Boden
- **Benötigt:** HE-001
- **Bestand:** Version 2.0.0 geliefert (ready), Erstimport: `herbstwald.trees.oak.oak_1`, `herbstwald.trees.oak.oak_2`
- **Änderungswunsch:** Eichenstamm mit Wurzelanlauf, Astpunkte entlang der Äste. Bezieht sich auf den Erstimport. Version 2.0.0 kam danach (Commit 037b5ed) und ist im Spiel noch nicht beurteilt.

#### HE-011 · Ahorn, Stamm und Äste

- **Herkunft:** ALT-8
- **Beschreibung:** schlanker als die Eiche, runde, aufstrebende Krone, glattere Rinde
- **Zweck:** häufigster Laubbaum an Waldrand und Wiese
- **Varianten:** 2
- **Maße:** 11 m hoch, Stamm 0,45 m
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 3.000 / 900 / 200
- **Textur:** Rinde 512x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** wie HE-010
- **Integration:** Laub aus HE-001, orange-rot
- **Benötigt:** HE-001
- **Passt zu:** HE-010
- **Bestand:** Version 2.0.0 geliefert (ready), Erstimport: `herbstwald.trees.maple.maple_1`, `herbstwald.trees.maple.maple_2`

#### HE-012 · Birke, Stamm und Äste

- **Herkunft:** ALT-8
- **Beschreibung:** weiße Rinde mit dunklen Querrissen, schlank, leicht geneigt, feine hängende Zweige
- **Zweck:** helle Gruppen als Kontrast im Wald
- **Varianten:** 2, davon 1 mehrstämmig
- **Maße:** 13 m hoch, Stamm 0,28 m
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 3.000 / 900 / 200
- **Textur:** Rinde 512x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** wie HE-010. Rinde besonders sorgfältig, dafür gibt es keinen Ersatz
- **Integration:** Laub aus HE-001, gelb
- **Benötigt:** HE-001
- **Passt zu:** HE-010
- **Bestand:** Version 2.0.0 geliefert (ready), Erstimport: `herbstwald.trees.birch.birch_1`, `herbstwald.trees.birch.birch_2`

#### HE-013 · Buche, Stamm und Äste

- **Herkunft:** ALT-8
- **Beschreibung:** glatter grauer Stamm, hohe Säulenform, dichte Krone
- **Zweck:** dichter Hochwald, Stämme im Gegenlicht
- **Varianten:** 2
- **Maße:** 16 m hoch, Stamm 0,6 m
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 3.000 / 900 / 200
- **Textur:** Rinde 512x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** wie HE-010
- **Integration:** Laub aus HE-001, kupfer
- **Benötigt:** HE-001
- **Passt zu:** HE-010
- **Bestand:** Version 2.0.0 geliefert (ready), Erstimport: `herbstwald.trees.beech.beech_1`, `herbstwald.trees.beech.beech_2`

## P1 · Große visuelle Verbesserungen

### P1 · Stelvio

#### ST-006 · Geröllfeld

- **Herkunft:** NEU
- **Beschreibung:** flache Schuttfläche aus kantigen Steinen verschiedener Größe, unten gröber
- **Zweck:** Schutthänge unter den Felswänden
- **Varianten:** 3
- **Maße:** 6 x 4 m, bis 0,5 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.500 / 400 / 80
- **Textur:** ST-002, ST-007
- **Maps:** keine eigenen
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Rand läuft unregelmäßig aus
- **Integration:** folgt Hängen bis 40 Grad, überlappend
- **Benötigt:** ST-002, ST-007
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-007 · Schutt- und Schotterboden

- **Herkunft:** NEU
- **Beschreibung:** heller Kalkschutt, fein bis faustgroß
- **Zweck:** Boden der Schutthänge und Straßenbankett
- **Varianten:** 2 (fein, grob)
- **Maße:** Bild = 3 x 3 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Farbton wie ST-002
- **Integration:** blendet in ST-008 über
- **Benötigt:** keine anderen Assets
- **Passt zu:** ST-002, ST-008
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** grauer Kalkschutt (Platzhalter: `rocky_trail`). Noch nicht geliefert. Ergänzt die Spezifikation.

#### ST-008 · Alpenwiese

- **Herkunft:** NEU
- **Beschreibung:** kurzes, dichtes Berggras mit Kräutern, kleinen Steinen und erdigen Stellen
- **Zweck:** Hänge und Straßenränder
- **Varianten:** 2 (saftig, trocken und steinig)
- **Maße:** Bild = 4 x 4 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** gedecktes Grün, keine Blüten im Bild
- **Integration:** Gras GE-012 steht darauf
- **Benötigt:** keine anderen Assets
- **Passt zu:** GE-012
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-020 · Latschenkiefer

- **Herkunft:** NEU
- **Beschreibung:** niedriger, breiter, buschiger Kiefernstrauch mit aufstrebenden Trieben
- **Zweck:** typische Vegetation oberhalb der Waldgrenze, im Zielbild sehr präsent
- **Varianten:** 3
- **Maße:** 1,5 bis 4 m breit, 0,8 bis 1,6 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.200 / 350 / 60
- **Textur:** GE-001
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Zweigkarten strahlenförmig, Unterseite dunkler per Vertexfarbe
- **Integration:** Gruppen am Hang
- **Benötigt:** GE-001
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** buschige Latschenkiefer. Noch nicht geliefert. Ergänzt die Spezifikation.

#### ST-021 · Alpenblumen-Atlas

- **Herkunft:** ALT-11
- **Beschreibung:** Lupine violett, rosa Klee, weiße Doldenblüte, gelbe Arnika, Enzian blau, Alpenrose, Glockenblume, Margerite
- **Zweck:** Blumeninseln am Straßenrand
- **Varianten:** 8 Felder
- **Maße:** 0,2 bis 0,7 m hoch
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024, Raster 4x2
- **Maps:** F+A
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Pflanzen frontal mit Stiel und Blättern
- **Integration:** Teil von ALT-11, darf auch im bisherigen Atlas bleiben
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `gemeinsam.ground`

#### ST-030 · Leitplanke

- **Herkunft:** ALT-14
- **Beschreibung:** verzinkte Stahlplanke mit Doppelwelle auf Pfosten, leichte Gebrauchsspuren
- **Zweck:** Talseite der Passstraße
- **Varianten:** 3 (Mittelstück, Anfang, Ende)
- **Maße:** 4 m lang, Oberkante 0,75 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 60 / 12
- **Textur:** 512x512
- **Maps:** F, N, R (Metall 1, Rauheit 0,5)
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** aneinanderreihbar, kleine Lücke in Kurven erlaubt
- **Integration:** steht außerhalb der Fahrbahn
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `stelvio.rail.rail`

#### ST-031 · Leitpfosten

- **Herkunft:** ALT-14
- **Beschreibung:** weißer Pfosten mit schwarzem Band und Reflektor
- **Zweck:** Bergseite und Kurven
- **Varianten:** 2 (Reflektor links, rechts)
- **Maße:** 1,0 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 100 / 30
- **Textur:** Atlas von ST-030
- **Maps:** F, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Reflektor als eigener UV-Bereich
- **Integration:** alle 25 bis 50 m
- **Benötigt:** ST-030
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `stelvio.rail.post`

#### ST-032 · Stützmauer Naturstein

- **Herkunft:** NEU
- **Beschreibung:** talseitige Trockenmauer mit groben Quadern und Decksteinen
- **Zweck:** Kehren und Hangkanten
- **Varianten:** 4 (gerade, Kurve, Ende, niedrig)
- **Maße:** 4 m lang, 1 bis 3 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 600 / 150 / 30
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** aneinanderreihbar, Fuß 1 m verlängert
- **Integration:** entlang vorhandener Strecke
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P1 · Hafenstadt

#### HA-030 · Olivenbaum

- **Herkunft:** NEU
- **Beschreibung:** gedrehter, knorriger Stamm, lockere silbergrüne Krone
- **Zweck:** Blickfang auf kleinen Plätzen, im Zielbild im runden Beet
- **Varianten:** 2
- **Maße:** 5 m hoch, Krone 5 m
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 2.500 / 700 / 150
- **Textur:** Rinde 512x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Astpunkte wie HE-010
- **Integration:** Laub aus GE-001
- **Benötigt:** GE-001
- **Passt zu:** HE-010
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** knorrige Stämme, dichtere Oliven- und Zitruskronen. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HA-031 · Schirmpinie

- **Herkunft:** NEU
- **Beschreibung:** hoher Stamm, flache, breite Schirmkrone
- **Zweck:** Silhouette hinter Häusern und am Platz
- **Varianten:** 2
- **Maße:** 9 bis 12 m hoch, Krone 8 m
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 2.500 / 700 / 150
- **Textur:** Rinde 512x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** wie HA-030
- **Integration:** Nadeln aus GE-001
- **Benötigt:** GE-001
- **Passt zu:** HA-030
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-032 · Zitrusbaum im Topf

- **Herkunft:** NEU
- **Beschreibung:** runde Krone mit Orangen oder Zitronen im Terrakottatopf
- **Zweck:** vor Cafés und Eingängen
- **Varianten:** 2
- **Maße:** 2,2 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 900 / 250 / 50
- **Textur:** GE-001, HA-040
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Topf wie HA-040
- **Integration:** einzeln und paarweise
- **Benötigt:** GE-001, HA-040
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** knorrige Stämme, dichtere Oliven- und Zitruskronen. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HA-033 · Bougainvillea

- **Herkunft:** NEU
- **Beschreibung:** üppige pinke Ranke, die an der Wand hochwächst und über Bögen fällt
- **Zweck:** stärkster Farbakzent an den Fassaden
- **Varianten:** 3 (senkrecht, über Bogen, kleiner Busch)
- **Maße:** 2 bis 5 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.500 / 400 / 60
- **Textur:** GE-001
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Abweichend: Ursprung unten an der Wandebene. Y oben, Maßstab wie in den allgemeinen Regeln
- **Technik:** Ursprung unten an der Wandebene
- **Integration:** passt um HA-006
- **Benötigt:** GE-001
- **Passt zu:** HA-006
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** dichte, hängende Bougainvillea. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HA-034 · Junger Platanen-Straßenbaum

- **Herkunft:** NEU
- **Beschreibung:** gerader Stamm, runde grüne Krone, Baumscheibe mit Eisenrost
- **Zweck:** Schatten auf der Häuserseite
- **Varianten:** 2
- **Maße:** 6 m hoch
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 2.500 / 700 / 150
- **Textur:** Rinde 512x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Laub: grüne Felder aus GE-001
- **Integration:** alle 10 bis 14 m
- **Benötigt:** GE-001
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-040 · Terrakottatopf mit Oleander

- **Herkunft:** ALT-9
- **Beschreibung:** bauchiger Topf, dicht blühender Oleander in Rosa
- **Zweck:** Promenade und Cafés
- **Varianten:** 3 (Oleander, Geranie, Lavendel)
- **Maße:** 1,2 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 900 / 200 / 30
- **Textur:** Möbel-Atlas
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Topf auch ohne Pflanze verwendbar
- **Integration:** Gruppen von 1 bis 3
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.street.oleander`
- **Änderungswunsch:** Oleander rund, mit echten Blüten. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

#### HA-041 · Blumenkasten

- **Herkunft:** NEU
- **Beschreibung:** schmaler Kasten mit hängenden Geranien
- **Zweck:** Balkone und Fensterbänke
- **Varianten:** 3 Blütenfarben
- **Maße:** 1,0 x 0,25 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 60 / 12
- **Textur:** Möbel-Atlas
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Abweichend: Ursprung hinten Mitte. Y oben, Maßstab wie in den allgemeinen Regeln
- **Technik:** Ursprung hinten Mitte
- **Integration:** auf HA-001 und HA-003
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Passt zu:** HA-001, HA-003
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-042 · Laterne im alten Stil

- **Herkunft:** ALT-9
- **Beschreibung:** dunkelgrüner Gusseisenmast mit Laternenkopf
- **Zweck:** Reihe an der Promenade, wichtigste Lichtquelle nachts
- **Varianten:** 2 (einarmig, Wandlaterne)
- **Maße:** 4,5 m, Wandlaterne 0,7 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.200 / 300 / 50
- **Textur:** Möbel-Atlas
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Glas als eigenes Material
- **Integration:** Leuchtfarbe steuert das Spiel
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.street.lantern`

#### HA-043 · Holzbank

- **Herkunft:** ALT-9
- **Beschreibung:** Holzlatten auf geschwungenem Metallgestell
- **Zweck:** Promenade mit Blick aufs Wasser
- **Varianten:** 2 (mit und ohne Lehne)
- **Maße:** 1,8 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 800 / 200 / 30
- **Textur:** Möbel-Atlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Sitzhöhe 0,45 m
- **Integration:** alle 15 bis 25 m
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.street.bench`

#### HA-044 · Steinernes Hochbeet

- **Herkunft:** ALT-9
- **Beschreibung:** Natursteinbeet mit Deckplatten, bepflanzt mit Lavendel und Rosmarin
- **Zweck:** gliedert große Pflasterflächen
- **Varianten:** 3 (rechteckig, rund für Olive, lang)
- **Maße:** 2 x 1 x 0,6 m, rund 3 m, lang 4 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 60 / 20, Pflanzen zusätzlich 500
- **Textur:** HA-022, Möbel-Atlas
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Pflanzen als eigenes Netz
- **Integration:** HA-030 passt ins runde Beet
- **Benötigt:** HA-022
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Passt zu:** HA-030
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.street.planter`

#### HA-045 · Café-Tisch mit 2 Stühlen

- **Herkunft:** ALT-9
- **Beschreibung:** runder Bistrotisch, geflochtene Stühle
- **Zweck:** Außenbereich der Cafés
- **Varianten:** 3 (2 Stühle, 4 Stühle, gedeckt)
- **Maße:** Tisch 0,7 m, Höhe 0,75 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.200 / 250 / 40
- **Textur:** Möbel-Atlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Stuhl und Tisch auch einzeln
- **Integration:** Gruppen unter HA-046
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Passt zu:** HA-046
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.street.cafe_set`

#### HA-046 · Sonnenschirm

- **Herkunft:** ALT-9
- **Beschreibung:** großer eckiger Stoffschirm mit Holzmast
- **Zweck:** Café-Terrassen
- **Varianten:** 3 (creme, gelb, geschlossen)
- **Maße:** 3 x 3 m, 2,7 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 100 / 20
- **Textur:** Möbel-Atlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** beidseitig
- **Integration:** über HA-045
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Passt zu:** HA-045
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.street.parasol`
- **Änderungswunsch:** gelber Sonnenschirm. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

#### HA-047 · Hafenpoller

- **Herkunft:** ALT-9
- **Beschreibung:** gusseiserner Poller mit Gebrauchsspuren
- **Zweck:** Kaikante
- **Varianten:** 2 (leer, mit Tau)
- **Maße:** 0,5 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 250 / 60
- **Textur:** Möbel-Atlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Tau als eigenes Netz
- **Integration:** alle 8 bis 12 m
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.street.bollard`

#### HA-060 · Boote

- **Herkunft:** ALT-12
- **Beschreibung:** Holzfischerboot weiß-blau, Segelboot mit Mast, kleines Motorboot
- **Zweck:** Leben im Hafenbecken
- **Varianten:** 3 Typen zu je 2 Farben
- **Maße:** 6 m, 9 m, 5 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 2.500 / 700 / 150
- **Textur:** 1024x1024 gemeinsam
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Abweichend: Ursprung auf der Wasserlinie, Bug in Richtung +Z. Y oben, Maßstab wie in den allgemeinen Regeln
- **Technik:** Ursprung auf der Wasserlinie, Bug in Richtung +Z
- **Integration:** schaukelt im Spiel
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `hafenstadt.boats.fishing`, `hafenstadt.boats.sailing`, `hafenstadt.boats.motor`
- **Änderungswunsch:** Segelboot mit gewölbtem oder gerafftem Segel. Bezieht sich auf den Erstimport. Bitte in der neuen Fassung umsetzen.

### P1 · Herbstwald

#### HE-020 · Farn

- **Herkunft:** ALT-11, neu als 3D-Modell
- **Beschreibung:** ausladender Wurmfarn mit gebogenen Wedeln
- **Zweck:** Vordergrund am Waldrand
- **Varianten:** 3 (grün, gelbgrün, herbstbraun)
- **Maße:** 0,6 bis 1,0 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 80 / 12
- **Textur:** 1024x1024
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Wedel beidseitig, Windstärke in Vertexfarbe Rot
- **Integration:** Gruppen am Stammfuß
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Farn und Strauch als räumliche Form statt Rosette. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HE-021 · Rotes Unterholz

- **Herkunft:** NEU
- **Beschreibung:** lockere Sträucher in Rot und Orange: Heidelbeere, Hartriegel, junge Ahorne
- **Zweck:** füllt die Schicht zwischen Boden und Krone
- **Varianten:** 4
- **Maße:** 0,5 bis 1,8 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 700 / 200 / 40
- **Textur:** 1024x1024
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** unregelmäßiger Umriss, keine Kugeln
- **Integration:** dichter Waldrand
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Farn und Strauch als räumliche Form statt Rosette. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HE-022 · Waldboden mit Laub

- **Herkunft:** NEU
- **Beschreibung:** dichte Schicht aus Ahorn- und Eichenblättern in Orange, Braun, Gelb, dazwischen Erde und Moos
- **Zweck:** Boden unter den Bäumen
- **Varianten:** 2 (dicht, locker mit Moos)
- **Maße:** Bild = 3 x 3 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** keine auffälligen Einzelblätter
- **Integration:** Übergang in HE-023
- **Benötigt:** keine anderen Assets
- **Passt zu:** HE-023
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Laubstreu als Atlas. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HE-023 · Herbstwiese

- **Herkunft:** NEU
- **Beschreibung:** grün-gelbes Gras mit trockenen Halmen und einzelnen Blättern
- **Zweck:** Lichtungen und Straßenrand
- **Varianten:** 1
- **Maße:** Bild = 4 x 4 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** gedeckte Farben
- **Integration:** GE-012 steht darauf
- **Benötigt:** keine anderen Assets
- **Passt zu:** GE-012
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-024 · Laub am Straßenrand

- **Herkunft:** NEU
- **Beschreibung:** verstreute einzelne Blätter, zum Rand hin dichter
- **Zweck:** weicher Übergang zwischen Asphalt und Waldboden
- **Varianten:** 4 Streifen
- **Maße:** 3 x 0,8 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024, 4 Streifen
- **Maps:** F+A
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** links und rechts nahtlos
- **Integration:** liegt flach auf Bankett und Fahrbahnrand
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Laubstreu als Atlas. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HE-030 · Moosige Waldsteine

- **Herkunft:** ALT-13
- **Beschreibung:** runde graue Steine mit dichtem Moospolster oben
- **Zweck:** Vordergrund und Waldrand
- **Varianten:** 4
- **Maße:** 0,5 bis 1,5 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 600 / 150 / 30
- **Textur:** Waldatlas 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Moos nur auf der Oberseite
- **Integration:** zu einem Fünftel im Boden
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Waldatlas (1024x1024)
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `herbstwald.forest.moss_1`, `herbstwald.forest.moss_2`, `herbstwald.forest.moss_3`, `herbstwald.forest.moss_4`

#### HE-031 · Baumstumpf und liegender Stamm

- **Herkunft:** ALT-13
- **Beschreibung:** bemooster Stumpf mit Jahresringen, liegender Stamm mit abstehenden Ästen
- **Zweck:** Totholz als Blickpunkt
- **Varianten:** 2 Stümpfe, 2 Stämme
- **Maße:** Stumpf 0,7 m, Stamm 4 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 600 / 150 / 30
- **Textur:** Waldatlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Schnittfläche sichtbar
- **Integration:** Lichtungen, Waldrand
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Waldatlas (1024x1024)
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `herbstwald.forest.stump`, `herbstwald.forest.fallen_log`

## P2 · Zusätzliche Details und Atmosphäre

### P2 · Gemeinsam

#### GE-020 · Asphalt-Details

- **Herkunft:** NEU
- **Beschreibung:** feine Risse, geflickte Stellen, Teerfugen, dunkle Reifenspuren
- **Zweck:** Straße wirkt gelebt, ohne unruhig zu sein
- **Varianten:** 8 Felder
- **Maße:** 1 bis 4 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024, Raster 4x2
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** weich auslaufende Ränder
- **Integration:** flach auf der Fahrbahn, sparsam
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### GE-021 · Straßenbankett

- **Herkunft:** NEU
- **Beschreibung:** Übergang von Asphalt über Schotter und Erde zu Gras
- **Zweck:** weicher Straßenrand statt harter Linie
- **Varianten:** 3 (alpin, Wald, trocken)
- **Maße:** 4 m lang, 1,2 m breit
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x512 je Variante
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** in Längsrichtung nahtlos
- **Integration:** entlang jeder Straße außerorts
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### GE-022 · Kleine Steine und Kies

- **Herkunft:** NEU
- **Beschreibung:** lose Steinchen in Gruppen
- **Zweck:** Straßenrand und Wege
- **Varianten:** 4 Gruppen
- **Maße:** 0,5 bis 1 m, Steine 2 bis 15 cm
- **Format:** GLB
- **Max. Dreiecke je LOD:** 200 / 50
- **Textur:** ST-002
- **Maps:** keine eigenen
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** flache Unterseite
- **Integration:** wird eingefärbt
- **Benötigt:** ST-002
- **Bestand:** noch nicht unter dieser ID geliefert

#### GE-023 · Niedriger grüner Busch

- **Herkunft:** NEU
- **Beschreibung:** lockerer Laubstrauch mit sichtbaren Zweigen
- **Zweck:** Füllung in allen Landschaften
- **Varianten:** 3
- **Maße:** 0,8 bis 2 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 700 / 200 / 40
- **Textur:** GE-001
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** unregelmäßiger Umriss
- **Integration:** wird je Landschaft eingefärbt
- **Benötigt:** GE-001
- **Bestand:** noch nicht unter dieser ID geliefert

#### GE-024 · Vogelschwarm und Einzelvögel

- **Herkunft:** NEU
- **Beschreibung:** Möwe, Bergdohle, Bussard, jeweils mit ausgebreiteten Flügeln
- **Zweck:** Leben am Himmel
- **Varianten:** 3 Arten
- **Maße:** 0,8 bis 1,3 m Spannweite
- **Format:** GLB
- **Max. Dreiecke je LOD:** 200 / 40
- **Textur:** 256x256
- **Maps:** F
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Flügel als getrennte Netze mit Drehpunkt am Körper
- **Integration:** Bewegung macht das Spiel
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P2 · Stelvio

#### ST-040 · Schneefelder

- **Herkunft:** NEU
- **Beschreibung:** verharschte Altschneereste mit schmutzigem Rand
- **Zweck:** Rinnen und Nordhänge
- **Varianten:** 3
- **Maße:** 4 bis 15 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 80 / 20
- **Textur:** 512x512
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Rand transparent auslaufend
- **Integration:** folgt dem Hang
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Schneeoberfläche. Noch nicht geliefert. Ergänzt die Spezifikation.

#### ST-041 · Lärche

- **Herkunft:** NEU
- **Beschreibung:** lichte Krone mit hellgrünen, feinen Nadeln, knorriger Stamm
- **Zweck:** Bäume an der Waldgrenze
- **Varianten:** 2
- **Maße:** 8 bis 12 m
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 2.000 / 600 / 150
- **Textur:** Rinde 512x1024, Zweig 512x512
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** wie GE-010
- **Integration:** einzeln und in kleinen Gruppen
- **Benötigt:** keine anderen Assets
- **Passt zu:** GE-010
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-042 · Kehrentafel und Passschild

- **Herkunft:** NEU
- **Beschreibung:** weiße Steintafel am Kehrenscheitel, Holzpfosten-Wegweiser, Fläche leer
- **Zweck:** typisches Merkmal der Passstraße
- **Varianten:** 3
- **Maße:** 0,6 bis 2,2 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 80 / 12
- **Textur:** 512x512
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** keine Schrift, Schildfläche mit eigenem UV-Bereich
- **Integration:** Zahlen schreibt das Spiel
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-043 · Berghütte

- **Herkunft:** NEU
- **Beschreibung:** kleine Hütte mit Steinsockel, dunklem Holz und Schindeldach
- **Zweck:** Blickfang am Hang
- **Varianten:** 2 (Hütte, Heustadel)
- **Maße:** 8 x 6 m, 5 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 2.500 / 700 / 120
- **Textur:** 1024x1024
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Sockel 1 m verlängert
- **Integration:** 1 bis 3 entlang der Strecke
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-044 · Weidezaun aus Holz

- **Herkunft:** NEU
- **Beschreibung:** verwitterte Pfosten mit zwei Querlatten
- **Zweck:** gliedert Almwiesen
- **Varianten:** 3 (gerade, kaputt, Gatter)
- **Maße:** 3 m lang, 1,1 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 200 / 40 / 8
- **Textur:** 512x512
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** aneinanderreihbar
- **Integration:** folgt dem Hang
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-045 · Weidetiere

- **Herkunft:** NEU
- **Beschreibung:** braune Bergkuh stehend und liegend, Schaf
- **Zweck:** belebt Almwiesen
- **Varianten:** 3
- **Maße:** Kuh 2,2 m, Schaf 1,2 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.500 / 400 / 80
- **Textur:** 512x512
- **Maps:** F, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ruhige Haltung, keine Animation nötig
- **Integration:** nur abseits der Straße
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-046 · Bergbach

- **Herkunft:** NEU
- **Beschreibung:** schmales Bachbett mit runden Steinen und nassen Rändern
- **Zweck:** Rinnen und Durchlässe
- **Varianten:** 2 (Bett, kleine Stufe)
- **Maße:** 5 m lang, 2 m breit
- **Format:** GLB
- **Max. Dreiecke je LOD:** 800 / 200 / 40
- **Textur:** ST-002, ST-007
- **Maps:** keine eigenen
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ohne Wasserfläche
- **Integration:** Wasser macht das Spiel
- **Benötigt:** ST-002, ST-007
- **Bestand:** noch nicht unter dieser ID geliefert

### P2 · Hafenstadt

#### HA-017 · Baumscheibe und Pflasterdetails

- **Herkunft:** NEU
- **Beschreibung:** runder Pflasterkranz um Palmen, Eisenrost, Gullydeckel, Entwässerungsrinne
- **Zweck:** bricht große Pflasterflächen
- **Varianten:** 4 Felder
- **Maße:** 0,6 bis 2 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024, Raster 2x2
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Ränder passend zu HA-015
- **Integration:** um HA-020 und HA-034
- **Benötigt:** keine anderen Assets
- **Passt zu:** HA-015, HA-020, HA-034
- **Bestand:** noch nicht unter dieser ID geliefert
- **Änderungswunsch:** Baumscheibe. Noch nicht geliefert. Ergänzt die Spezifikation.

#### HA-018 · Holzsteg

- **Herkunft:** NEU
- **Beschreibung:** verwitterte Planken auf Pfählen
- **Zweck:** Bootsanleger
- **Varianten:** 3 (Stück, Ende, Pfahl)
- **Maße:** 4 m lang, 2 m breit
- **Format:** GLB
- **Max. Dreiecke je LOD:** 500 / 120 / 24
- **Textur:** 1024x512
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Abweichend: Ursprung auf der Wasserlinie. Y oben, Maßstab wie in den allgemeinen Regeln
- **Technik:** Ursprung auf der Wasserlinie
- **Integration:** aneinanderreihbar, mit HA-060
- **Benötigt:** keine anderen Assets
- **Passt zu:** HA-060
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-024 · Uferfelsen

- **Herkunft:** NEU
- **Beschreibung:** helle, abgerundete Küstensteine, unten dunkel und nass
- **Zweck:** natürlicher Rand am Ende der Kaimauer
- **Varianten:** 4
- **Maße:** 0,8 bis 3 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 600 / 150 / 30
- **Textur:** 512x512
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** frei drehbar
- **Integration:** halb im Wasser
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-035 · Zypresse

- **Herkunft:** NEU
- **Beschreibung:** schmale dunkle Säule mit fransigem Umriss
- **Zweck:** Akzent hinter Häusern und an Hängen
- **Varianten:** 2
- **Maße:** 6 bis 10 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.200 / 300 / 40
- **Textur:** 512x1024
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Zweigkarten rundum
- **Integration:** Gruppen von 2 bis 5
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-036 · Kletterpflanzen an der Wand

- **Herkunft:** NEU
- **Beschreibung:** Efeu und Wein, unregelmäßig wachsend
- **Zweck:** lockert glatte Wände auf
- **Varianten:** 4 Felder
- **Maße:** 1,5 x 3 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x1024, Raster 4x1
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** Wuchs von unten nach oben
- **Integration:** 3 cm vor der Wand
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-037 · Agave und Aloe

- **Herkunft:** NEU
- **Beschreibung:** fleischige, blaugrüne Rosetten
- **Zweck:** Beete und Felsen
- **Varianten:** 2
- **Maße:** 0,5 bis 1,2 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 100 / 20
- **Textur:** 512x512
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** echte Blattform statt Alpha
- **Integration:** in HA-044
- **Benötigt:** keine anderen Assets
- **Passt zu:** HA-044
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-048 · Restaurant-Details

- **Herkunft:** NEU
- **Beschreibung:** Menütafel leer, Pflanzkübel-Trennwand, Heizpilz, Servierwagen
- **Zweck:** Cafés wirken betrieben
- **Varianten:** 4 Teile
- **Maße:** 0,8 bis 2,2 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 100 / 16
- **Textur:** Möbel-Atlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** keine Schrift
- **Integration:** neben HA-045
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Passt zu:** HA-045
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-049 · Stadtmöbel klein

- **Herkunft:** NEU
- **Beschreibung:** Mülleimer, Fahrradständer, Trinkbrunnen, Absperrpfosten
- **Zweck:** Alltag auf Gehweg und Platz
- **Varianten:** 4 Teile
- **Maße:** 0,8 bis 1,3 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 100 / 16
- **Textur:** Möbel-Atlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Trinkbrunnen aus Stein
- **Integration:** sparsam
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-050 · Lichterkette

- **Herkunft:** NEU
- **Beschreibung:** durchhängendes Kabel mit warmen Glühbirnen
- **Zweck:** Abendstimmung über Terrassen und Gassen
- **Varianten:** 2 (6 m, 10 m)
- **Maße:** siehe Varianten
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 80 / 20
- **Textur:** Möbel-Atlas
- **Maps:** F, E
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Birnen als eigenes Material
- **Integration:** zwischen Fassaden und Masten
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Möbel-Atlas (1024x1024, F+A, N, R, E)
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-051 · Fassadendetails

- **Herkunft:** NEU
- **Beschreibung:** Regenrohr, Gesimsband, Eckquader, Lüftungsgitter, Hausnummernschild leer, Wäscheleine
- **Zweck:** macht Häuser individuell
- **Varianten:** 6 Teile
- **Maße:** 0,3 bis 3,2 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 150 / 30
- **Textur:** HA-012
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Ursprung unten Mitte an der Wandebene, Y oben, Vorderseite +Z, Rückseite zur Wand weglassen
- **Technik:** wie Gruppe Fassade
- **Integration:** zufällig je Haus
- **Benötigt:** HA-012
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-052 · Dachgaube und Dachterrasse

- **Herkunft:** NEU
- **Beschreibung:** kleine Gaube mit Fenster, Dachterrasse mit Geländer und Pergola
- **Zweck:** abwechslungsreiche Dächer
- **Varianten:** 2
- **Maße:** 1,8 m breit, Terrasse 4 x 3 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 700 / 180 / 40
- **Textur:** HA-012, HA-013
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Dachneigung 22 Grad
- **Integration:** höchstens 1 je Haus
- **Benötigt:** HA-012, HA-013
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-061 · Hafendetails

- **Herkunft:** NEU
- **Beschreibung:** Netzhaufen, Holzkisten, Taurolle, Boje, Rettungsring, Reusen
- **Zweck:** Arbeitshafen neben der Promenade
- **Varianten:** 6 Teile
- **Maße:** 0,4 bis 1,5 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 100 / 16
- **Textur:** 1024x1024 gemeinsam
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z. Nur die Boje hat den Ursprung auf der Wasserlinie
- **Technik:** Boje mit Ursprung auf der Wasserlinie
- **Integration:** kleine Gruppen am Kai
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P2 · Herbstwald

#### HE-014 · Junge Bäume

- **Herkunft:** NEU
- **Beschreibung:** dünne Jungbäume mit lichter Herbstkrone
- **Zweck:** natürlicher Höhenverlauf am Waldrand
- **Varianten:** 3
- **Maße:** 2,5 bis 5 m
- **Format:** GLB plus JSON
- **Max. Dreiecke je LOD:** 800 / 250 / 50
- **Textur:** Rinde von HE-011
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** 20 bis 40 Astpunkte
- **Integration:** Laub aus HE-001
- **Benötigt:** HE-011, HE-001
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-015 · Toter Baum

- **Herkunft:** NEU
- **Beschreibung:** kahler, verwitterter Stamm mit gebrochener Spitze
- **Zweck:** Abwechslung im Bestand
- **Varianten:** 2 (stehend, angelehnt)
- **Maße:** 6 bis 9 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.200 / 350 / 60
- **Textur:** Waldatlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ohne Laub
- **Integration:** selten
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Waldatlas (1024x1024)
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-025 · Heidekraut und Heidelbeere

- **Herkunft:** ALT-11
- **Beschreibung:** niedrige Polster in Violett und Rot
- **Zweck:** Lichtungen
- **Varianten:** 4 Felder
- **Maße:** 0,2 bis 0,5 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 1024x512, Raster 4x1
- **Maps:** F+A
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** frontal
- **Integration:** darf im bisherigen Atlas ALT-11 bleiben
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert, Erstimport: `gemeinsam.ground`

#### HE-026 · Moos-Kachel

- **Herkunft:** NEU
- **Beschreibung:** weiches, kräftiges Moospolster
- **Zweck:** Stammfüße, Steine, feuchte Stellen
- **Varianten:** 1
- **Maße:** Bild = 1 x 1 m
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 512x512
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** gleichmäßig
- **Integration:** wird von oben eingeblendet
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-027 · Laubhaufen

- **Herkunft:** NEU
- **Beschreibung:** flache Anhäufung am Stammfuß
- **Zweck:** Boden bekommt Relief
- **Varianten:** 3
- **Maße:** 1 bis 2,5 m, 0,2 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 80 / 16
- **Textur:** HE-022, HE-024
- **Maps:** F+A, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Einzelblätter am Rand als Alpha
- **Integration:** um HE-010 bis HE-013
- **Benötigt:** HE-022, HE-024
- **Passt zu:** HE-010, HE-011, HE-012, HE-013
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-028 · Wurzeln am Stammfuß

- **Herkunft:** NEU
- **Beschreibung:** freiliegende, bemooste Wurzeln
- **Zweck:** verbindet Stamm und Boden
- **Varianten:** 3
- **Maße:** 1,5 bis 3 m Durchmesser
- **Format:** GLB
- **Max. Dreiecke je LOD:** 500 / 120 / 24
- **Textur:** Waldatlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Mitte offen für den Stamm
- **Integration:** unter HE-010 und HE-013
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Waldatlas (1024x1024)
- **Passt zu:** HE-010, HE-013
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-032 · Reh und Hirsch

- **Herkunft:** NEU
- **Beschreibung:** stehendes Reh wie im Zielbild, äsendes Reh, Hirsch
- **Zweck:** seltener Blickpunkt auf Lichtungen
- **Varianten:** 3
- **Maße:** 1,1 bis 1,5 m Schulterhöhe
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.500 / 400 / 80
- **Textur:** 512x512
- **Maps:** F, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** natürliche Haltung, keine Animation nötig
- **Integration:** mindestens 15 m neben der Straße
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

## P3 · Optionaler Feinschliff

### P3 · Gemeinsam

#### GE-030 · Fallende Blätter und Pollen

- **Herkunft:** NEU
- **Beschreibung:** 6 einzelne Blätter, 1 Pollenkorn, 1 Blütenblatt
- **Zweck:** Bewegung in der Luft
- **Varianten:** 8 Felder
- **Maße:** 2 bis 10 cm
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 512x256, Raster 4x2
- **Maps:** F+A
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** von oben gesehen
- **Integration:** Partikel im Spiel
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### GE-031 · Schmetterlinge

- **Herkunft:** NEU
- **Beschreibung:** 4 Arten, Flügel offen
- **Zweck:** Wiesen aus der Nähe
- **Varianten:** 4 Felder
- **Maße:** 5 bis 8 cm
- **Format:** PNG
- **Max. Dreiecke je LOD:** keine
- **Textur:** 256x256, Raster 2x2
- **Maps:** F+A
- **Ursprung und Orientierung:** Entfällt (Textur), Lage im Bild siehe technik
- **Technik:** symmetrisch, Körper in der Feldmitte
- **Integration:** Flügelschlag macht das Spiel
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P3 · Stelvio

#### ST-050 · Kapelle am Pass

- **Herkunft:** NEU
- **Beschreibung:** kleine weiße Steinkapelle mit Glockenturm
- **Zweck:** einmaliger Blickfang
- **Varianten:** 1
- **Maße:** 5 x 7 m, 8 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 3.000 / 800 / 120
- **Textur:** 1024x1024
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Sockel 1 m verlängert
- **Integration:** ein fester Ort
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-051 · Steinmännchen und Wanderweg

- **Herkunft:** NEU
- **Beschreibung:** gestapelte Steine, Wegmarkierung ohne Schrift, einfache Holzbank
- **Zweck:** Aussichtspunkte
- **Varianten:** 3
- **Maße:** 0,5 bis 1,8 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 400 / 100 / 16
- **Textur:** ST-002, Atlas von ST-044
- **Maps:** keine eigenen
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** keine besonderen
- **Integration:** 1 bis 2 je Aussichtspunkt
- **Benötigt:** ST-002, ST-044
- **Bestand:** noch nicht unter dieser ID geliefert

#### ST-052 · Murmeltier und Gämse

- **Herkunft:** NEU
- **Beschreibung:** aufrecht stehendes Murmeltier, Gämse auf Fels
- **Zweck:** seltene Überraschung
- **Varianten:** 2
- **Maße:** 0,5 m, 1,1 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.000 / 300 / 60
- **Textur:** 512x512
- **Maps:** F, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ruhige Haltung
- **Integration:** selten und mit Abstand
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P3 · Hafenstadt

#### HA-053 · Marktstand

- **Herkunft:** NEU
- **Beschreibung:** Holzstand mit Stoffdach, Obst- und Blumenkisten
- **Zweck:** Mittelpunkt eines kleinen Platzes
- **Varianten:** 2 (Obst, Blumen)
- **Maße:** 2,5 x 1,8 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.500 / 400 / 60
- **Textur:** 1024x1024
- **Maps:** F+A, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** keine Schrift
- **Integration:** höchstens 3 je Platz
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-054 · Brunnen

- **Herkunft:** NEU
- **Beschreibung:** runder Steinbrunnen mit Mittelsäule
- **Zweck:** Zentrum des Hauptplatzes
- **Varianten:** 1
- **Maße:** 4 m Durchmesser, 2,5 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 2.000 / 500 / 80
- **Textur:** 1024x1024
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ohne Wasser
- **Integration:** Wasser macht das Spiel
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-055 · Abgestellte Fahrzeuge

- **Herkunft:** NEU
- **Beschreibung:** Motorroller, kleiner dreirädriger Lieferwagen, Stadtfahrrad, frei gestaltet ohne Markenbezug
- **Zweck:** Alltag in Seitenstraßen
- **Varianten:** 3
- **Maße:** 1,8 bis 3 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 2.000 / 500 / 80
- **Textur:** 1024x1024 gemeinsam
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** keine realen Modelle nachbauen
- **Integration:** nie auf der Fahrbahn
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-062 · Leuchtturm an der Mole

- **Herkunft:** NEU
- **Beschreibung:** schlanker weißer Turm mit Laterne und Steinsockel
- **Zweck:** Orientierungspunkt in der Ferne
- **Varianten:** 1
- **Maße:** 12 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 2.000 / 500 / 80
- **Textur:** 512x1024
- **Maps:** F, N, R, E
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Glas als eigenes Material
- **Integration:** ein fester Ort
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

#### HA-063 · Katze und Möwe sitzend

- **Herkunft:** NEU
- **Beschreibung:** schlafende Katze, sitzende Katze, stehende Möwe
- **Zweck:** kleine Entdeckungen
- **Varianten:** 3
- **Maße:** 0,3 bis 0,5 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 700 / 180 / 30
- **Textur:** 512x512
- **Maps:** F
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ruhige Haltung
- **Integration:** auf Mauern und Pollern
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert

### P3 · Herbstwald

#### HE-029 · Pilzgruppe

- **Herkunft:** ALT-11, neu als 3D-Modell
- **Beschreibung:** Steinpilze, Fliegenpilze, kleine Baumpilze
- **Zweck:** Details im Vordergrund
- **Varianten:** 3
- **Maße:** 0,1 bis 0,25 m
- **Format:** GLB
- **Max. Dreiecke je LOD:** 300 / 60
- **Textur:** 512x512
- **Maps:** F, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Gruppen von 3 bis 7
- **Integration:** am Stammfuß und an HE-031
- **Benötigt:** keine anderen Assets
- **Passt zu:** HE-031
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-033 · Holzstapel und Hochsitz

- **Herkunft:** NEU
- **Beschreibung:** gestapelte Stämme am Wegrand, einfacher Hochsitz aus Holz
- **Zweck:** Spuren von Waldarbeit
- **Varianten:** 2
- **Maße:** Stapel 4 m lang, Hochsitz 4 m hoch
- **Format:** GLB
- **Max. Dreiecke je LOD:** 1.200 / 300 / 50
- **Textur:** Waldatlas
- **Maps:** F, N, R
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** Stirnseiten mit Jahresringen
- **Integration:** 1 bis 2 je Strecke
- **Benötigt:** keine anderen Assets
- **Gemeinsamer Atlas:** Waldatlas (1024x1024)
- **Bestand:** noch nicht unter dieser ID geliefert

#### HE-034 · Eichhörnchen und Fuchs

- **Herkunft:** NEU
- **Beschreibung:** sitzendes Eichhörnchen, stehender Fuchs
- **Zweck:** seltene Überraschung
- **Varianten:** 2
- **Maße:** 0,25 m, 0,4 m Schulterhöhe
- **Format:** GLB
- **Max. Dreiecke je LOD:** 900 / 250 / 50
- **Textur:** 512x512
- **Maps:** F, N
- **Ursprung und Orientierung:** Allgemeine Regel: Ursprung unten Mitte, Y oben, Vorderseite +Z
- **Technik:** ruhige Haltung
- **Integration:** selten
- **Benötigt:** keine anderen Assets
- **Bestand:** noch nicht unter dieser ID geliefert
