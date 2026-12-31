# Hafenstadt | Fassaden

Meter, Y oben, Front +Z. Ansatzpunkt unten mittig an der Wand (z=0), Schornstein mittig auf dem Dach. Raster 1,5 m, Geschosshöhe 3,2 m. Varianten einzeln tauschen. Der Bogen benötigt eine echte Wandöffnung. Die Module sind für die Außenansicht optimiert und nicht als geschlossene Kollisionskörper gedacht.

- Fenster haben ein 1 × 1,6 m Nennmaß. Der Sims steht über. Bei offenen Läden beträgt die Gesamtbreite 1,86 m. Dafür zwei Rasterfelder vorsehen.
- Balkon 2,4 × 0,9 m Grundfläche. Markisen 3 × 1,5 m Grundfläche. Die gestreifte und die helle Variante sind identisch verankert.
- Ziegelreihe alle 1,5 m auf X setzen. Die 6 Ziegel pro Abschnitt fluchten. Schornstein frei platzierbar.
- Farben sind Teil des Atlas. Die Scheiben nutzen eine opake, stilisierte Reflexion, ohne Transparenzsortierung.
- Je GLB ein Material, externe PNGs im selben Ordner lassen. UV0 nutzt wiederverwendete, überlappende Materialfelder im Bereich 0 bis 1. Keine Lightmap. Basecolor sRGB, Normale OpenGL +Y und Rauheit linear. Die Graustufen-PNG belegt in glTF den Grünkanal für Rauheit, Metallanteil per Faktor null. Bei Handbindung flipY=false und Vertexfarben erhalten. Für viele Module Texturen und Material gemeinsam cachen.
- manifest.json enthält Grenzen, Dreieckszahl, Budget, Vertexzahl und Dateigröße je LOD. PNG-Vorschauen sind orthografische Software-Renderings der LOD0-Geometrie mit Grundfarbe und einfachem Licht.
- Geometrie und Texturen wurden für Inselrunde prozedural erstellt. Keine fremden Modelle, Fotos, Schriften oder Texturen. Keine Lizenzen Dritter für den Asset-Inhalt.
