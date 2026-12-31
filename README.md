# inselrunde-Assets
3D assets, textures and materials for Inselrunde

## Erstimport · 1.0.0

46 Modelle in 111 GLBs, drei Pflanzenatlanten mit 32 Karten, zwei Kachelmaterialien und drei Panoramaebenen. Die [Asset-Liste](ASSET-MANIFEST.json) enthält 54 Einträge. Alle Pfade sind relativ zum Stamm dieses Repositories.

| Paket | GLBs | Inhalt |
|---|---:|---|
| [P1](gemeinsam/dokumentation/info_p1.md) | 30 | Zweige, Palmen, Fassaden, Dachziegel, Alpenpanorama |
| [P2](gemeinsam/dokumentation/info_p2.md) | 56 | Felsen, Baumgerüste, Mobiliar, Pflaster |
| [P3](gemeinsam/dokumentation/info_p3.md) | 25 | Bodenpflanzen, Boote, Waldobjekte, Leitplanken |

[Stelvio](stelvio/) · [Hafenstadt](hafenstadt/) · [Herbstwald](herbstwald/) · [Gemeinsam](gemeinsam/) · [Vorschauen](previews/)

## Integration in Three.js r160

Die Ordner mit den Texturen zusammen ausliefern. GLTFLoader lädt die PNGs relativ zur GLB. Ein Meter pro Einheit, Y oben, +Z vorn. Die Stufen in `lods` separat laden und auf derselben Achse wechseln. Vertexfarben erhalten. Bei den Baumgerüsten die JSON-Anker mit den Karten aus dem Herbstatlas kombinieren.

Bei manueller Bindung Farbkarten als sRGB und Normalen sowie Rauheit linear verwenden. Für die Pflanzenkarten die UVs aus `uv.cards` von oben links lesen, flipY auf false setzen und die Karte mit der angegebenen Ausrichtung aufbauen. Das Feld `lods[].uvAccessors` verweist auf die exakten UVs der Modelle. Die Begrenzungsrechtecke sind keine alternativen UV-Inseln.

Die Software-Vorschauen zeigen Form und Farbe. Die Darstellung im Spiel, LOD-Abstände und mobile Performance sind noch zu testen. Das Manifest enthält Git-Blob-IDs und SHA-256 der Paketdateien sowie der Quellenliste. README und Manifest selbst sind ausgenommen.

## Prüfstatus

- ready bedeutet technisch und visuell für die Integration geprüft. Laufzeittests stehen aus.
- experimental markiert Palmen und Panoramen für Alpha-, Distanz- und Übergangstests.
- needs-review markiert Boote, Oleander und Baumgerüste für die gestalterische Abnahme und Prüfung der LOD-Wechsel.

Für die Abstimmung mit Claude dienen ASSET-REQUESTS.json und ASSET-REQUESTS.md, sobald vorhanden. Die ursprünglichen IDs bleiben als kompatible Altversionen verfügbar.

## Herkunft

[QUELLEN.txt](QUELLEN.txt) dokumentiert die KI-gestützte Eigenproduktion (ChatGPT/Codex, spezialisierte Subagenten und prozedurale Python-Generatoren). Es wird keine allgemeine Nutzungslizenz erteilt. Die interne Kennung LicenseRef-Inselrunde-No-General-Grant bezeichnet diesen Hinweis. Keine fremden Modelle oder Texturen. Die sechs Zielbilder dienten als Stilreferenz und sind nicht enthalten.

Die 92 Assets und drei Überarbeitungen vom 31.12.2026 mit Claude-ID stammen aus eigenen Python- und Blender-Skripten von Claude. Die Skripte liegen in [werkzeug/](werkzeug/README.md).

## Aktueller Produktionsstand · 2.0.0

Alle 107 Assets der [Wunschliste](ASSET-REQUESTS.md) sind geliefert. [STATUS.md](STATUS.md) enthält die Checkliste der fünf Teile und die Übergabe. Für die Integration die Einträge mit Claude-ID bevorzugen. Versionsnummer und Status je Asset beachten. Alle Vorschauen stehen in previews/.

Blattkarten von Claude bestehen aus zwei gegenläufigen Flächen mit gleicher Normale. Das Material bleibt einseitig, sonst werden die Rückseiten in Three.js dunkel.
