# Hafenstadt | Mobiliar

Alle Modelle verwenden Meter, +Y oben und +Z vorn. Ursprung am Boden auf der Stellachse. Bank zum Betrachter ausrichten. Schirm und Cafégruppe sind separate Objekte mit eigenem Fuß. Nicht deckungsgleich setzen. Oleander und Steinbeet sind eigenständige Pflanzgefäße. Die Blüten und Blätter sind stilisierte, opake Geometrie.

GLB und die drei gemeinsamen PNG-Dateien im gleichen Ordner belassen. UV0 verwendet wiederkehrende, überlappende Felder des 1024er Atlas, keine Lightmap. Grundfarbe sRGB, Normale OpenGL +Y und Rauheit linear. Die Graustufen-PNG belegt in glTF den Grünkanal für Rauheit, Metallanteil per Faktor null. Bei Handbindung flipY=false und Vertexfarben erhalten. Für viele Instanzen Material und Texturen gemeinsam cachen.

Die Laterne hat zusätzlich das Material lantern_glass mit opaker, warm leuchtender Lichtfläche. Beim Wechsel der Tageszeit den Emissionsfaktor anpassen. Keine dynamische Lichtquelle eingebettet.

manifest.json enthält Grenzen, Dreieckszahl, Budget, Vertexzahl und Dateigröße je LOD. Beide LODs separat laden und auf derselben Achse austauschen. Geometrie und Texturen wurden für Inselrunde prozedural erstellt. Keine fremden Modelle, Fotos, Schriften oder Texturen.
