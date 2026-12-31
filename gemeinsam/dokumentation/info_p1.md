# Inselrunde V3 · Priorität 1

14 Modelle · 30 GLB-Dateien · Maße in Metern · Y oben · +Z vorn

GLB mit relativen PNG-Pfaden. Ordnerstruktur beibehalten und per HTTP mit GLTFLoader laden. Farbtexturen sRGB, Normalen OpenGL +Y und Rauheit linear. Für lose Karten beidseitiges Material und Alpha-Test verwenden. Vorschauen dienen zur Form- und Farbkontrolle. Kein Laufzeittest in Three.js oder auf dem iPhone. Die GLBs wurden direkt generiert, ohne Blender-Zwischendatei.

Zweige 0,8–1,2 m, 4 × 2, Positionen und UVs in atlas.json. Rauheit 0,8. Palmen mit 27 Wedeln, Bogenlänge ca. 3 m, Stamm Ø ca. 0,45 m außer am Fuß und an der Krone. Fenstermaß bezieht sich auf die Öffnung, aufgeklappte Läden ragen seitlich darüber hinaus. Fassadenteile mit Wandanschluss an Z=0, auf 1,5 m Raster und 3,2 m Geschosshöhe setzen. Dachziegel 2 × 2 m. Panoramen horizontal wiederholen, vertikal klemmen, Distanznebel im Spiel ergänzen. Dünne Wedel können in der Ferne bei starkem Alpha-Test ausdünnen.

## Geometrie

Modell | LOD0 X × Y × Z (m) | Dreiecke ab LOD0
---|---|---
hafenstadt/facade/arch | 3.0 × 3.2 × 0.483 | 482 / 86
hafenstadt/facade/awning_plain | 3.0 × 0.813 × 1.5 | 130 / 20
hafenstadt/facade/awning_striped | 3.0 × 0.813 × 1.5 | 130 / 20
hafenstadt/facade/balcony_iron | 2.4 × 1.1 × 0.9 | 888 / 116
hafenstadt/facade/chimney | 0.6 × 1.2 × 0.6 | 120 / 36
hafenstadt/facade/door_stone | 1.2 × 2.4 × 0.194 | 286 / 60
hafenstadt/facade/eaves | 1.5 × 0.34 × 0.46 | 266 / 40
hafenstadt/facade/shop | 3.0 × 3.0 × 0.256 | 352 / 68
hafenstadt/facade/window_closed_blue | 1.14 × 1.6 × 0.2 | 188 / 24
hafenstadt/facade/window_closed_green | 1.14 × 1.6 × 0.2 | 188 / 24
hafenstadt/facade/window_open_blue | 1.86 × 1.6 × 0.2 | 320 / 48
hafenstadt/facade/window_open_green | 1.86 × 1.6 × 0.2 | 320 / 48
hafenstadt/palm/palm_1 | 5.482 × 8.331 × 5.441 | 3932 / 1736 / 392
hafenstadt/palm/palm_2 | 5.38 × 8.677 × 5.413 | 3932 / 1736 / 392

## Texturen

Datei | Pixel | Kanäle
---|---|---
gemeinsam/green/basecolor.png | 2048 × 2048 | RGBA
gemeinsam/green/normal.png | 2048 × 2048 | RGB
hafenstadt/facade/facade_basecolor.png | 2048 × 2048 | RGB
hafenstadt/facade/facade_normal.png | 2048 × 2048 | RGB
hafenstadt/facade/facade_roughness.png | 2048 × 2048 | L
hafenstadt/palm/bark.png | 512 × 1024 | RGB
hafenstadt/palm/bark_normal.png | 512 × 1024 | RGB
hafenstadt/palm/frond.png | 1024 × 512 | RGBA
hafenstadt/roof/terracotta_basecolor.png | 1024 × 1024 | RGB
hafenstadt/roof/terracotta_normal_gl.png | 1024 × 1024 | RGB
hafenstadt/roof/terracotta_roughness.png | 1024 × 1024 | L
herbstwald/autumn/basecolor.png | 2048 × 2048 | RGBA
herbstwald/autumn/normal.png | 2048 × 2048 | RGB
stelvio/panorama/stelvio_far.png | 4096 × 1024 | RGBA
stelvio/panorama/stelvio_mid.png | 4096 × 1024 | RGBA
stelvio/panorama/stelvio_near.png | 4096 × 1024 | RGBA
