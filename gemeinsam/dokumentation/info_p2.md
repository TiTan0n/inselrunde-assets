# Inselrunde V3 · Priorität 2

21 Modelle · 56 GLB-Dateien · Maße in Metern · Y oben · +Z vorn

GLB mit relativen PNG-Pfaden. Ordnerstruktur beibehalten und per HTTP mit GLTFLoader laden. Farbtexturen sRGB, Normalen OpenGL +Y und Rauheit linear. Für lose Karten beidseitiges Material und Alpha-Test verwenden. Vorschauen dienen zur Form- und Farbkontrolle. Kein Laufzeittest in Three.js oder auf dem iPhone. Die GLBs wurden direkt generiert, ohne Blender-Zwischendatei.

Pflaster 3 × 3 m. Stammgerüste ohne Laub. Pro Baum 120 lokale Anker für die Blattkarten in der gleichnamigen JSON-Datei. LOD1/2 reduzieren Außenäste, daher kann der Kronenrand zurückspringen. Beim Wechsel die Blattkarten beibehalten. Die separate Rauheitskarte der Kalkfelsen bei Bedarf manuell zuweisen. Laternenlicht im Spiel ergänzen.

## Geometrie

Modell | LOD0 X × Y × Z (m) | Dreiecke ab LOD0
---|---|---
hafenstadt/street/bench | 1.8 × 0.914 × 0.605 | 444 / 156
hafenstadt/street/bollard | 0.405 × 0.5 × 0.412 | 242 / 56
hafenstadt/street/cafe_set | 2.098 × 0.935 × 0.792 | 696 / 248
hafenstadt/street/lantern | 0.616 × 4.5 × 0.536 | 1020 / 240
hafenstadt/street/oleander | 0.713 × 1.2 × 0.861 | 878 / 184
hafenstadt/street/parasol | 3.004 × 2.928 × 3.004 | 332 / 60
hafenstadt/street/planter | 2.0 × 0.6 × 1.0 | 264 / 60
herbstwald/trees/beech/beech_1 | 11.728 × 16.0 × 12.809 | 2964 / 844 / 196
herbstwald/trees/beech/beech_2 | 11.256 × 16.0 × 13.64 | 2964 / 844 / 196
herbstwald/trees/birch/birch_1 | 7.312 × 13.0 × 6.238 | 2964 / 844 / 196
herbstwald/trees/birch/birch_2 | 6.128 × 13.0 × 7.463 | 2964 / 844 / 196
herbstwald/trees/maple/maple_1 | 8.221 × 11.0 × 7.721 | 2964 / 844 / 196
herbstwald/trees/maple/maple_2 | 7.236 × 11.0 × 5.553 | 2964 / 844 / 196
herbstwald/trees/oak/oak_1 | 10.119 × 14.0 × 13.826 | 2964 / 844 / 196
herbstwald/trees/oak/oak_2 | 10.999 × 14.0 × 16.147 | 2964 / 844 / 196
stelvio/rocks/boulder_1 | 1.28 × 0.92 × 1.06 | 768 / 192 / 48
stelvio/rocks/boulder_2 | 2.87 × 1.53 × 1.85 | 768 / 192 / 48
stelvio/rocks/boulder_3 | 1.88 × 1.74 × 1.41 | 768 / 192 / 48
stelvio/rocks/cliff_1 | 10.4 × 6.8 × 4.4 | 3888 / 1200 / 192
stelvio/rocks/cliff_2 | 14.6 × 8.8 × 5.1 | 3888 / 1200 / 192
stelvio/rocks/cliff_3 | 8.2 × 5.9 × 3.8 | 3888 / 1200 / 192

## Texturen

Datei | Pixel | Kanäle
---|---|---
hafenstadt/paving/limestone_basecolor.png | 1024 × 1024 | RGB
hafenstadt/paving/limestone_normal_gl.png | 1024 × 1024 | RGB
hafenstadt/paving/limestone_roughness.png | 1024 × 1024 | L
hafenstadt/street/street_basecolor.png | 1024 × 1024 | RGB
hafenstadt/street/street_normal.png | 1024 × 1024 | RGB
hafenstadt/street/street_roughness.png | 1024 × 1024 | L
herbstwald/trees/beech/bark.png | 512 × 1024 | RGB
herbstwald/trees/beech/bark_normal.png | 512 × 1024 | RGB
herbstwald/trees/birch/bark.png | 512 × 1024 | RGB
herbstwald/trees/birch/bark_normal.png | 512 × 1024 | RGB
herbstwald/trees/maple/bark.png | 512 × 1024 | RGB
herbstwald/trees/maple/bark_normal.png | 512 × 1024 | RGB
herbstwald/trees/oak/bark.png | 512 × 1024 | RGB
herbstwald/trees/oak/bark_normal.png | 512 × 1024 | RGB
stelvio/rocks/strata.png | 1024 × 1024 | RGB
stelvio/rocks/strata_normal_gl.png | 1024 × 1024 | RGB
stelvio/rocks/strata_roughness.png | 1024 × 1024 | L
