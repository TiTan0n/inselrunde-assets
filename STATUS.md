# Inselrunde V3 · Produktionsstand

Stand 31.12.2026 · Nur TiTan0n/inselrunde-assets auf main bearbeiten. Spielcode, Integration und Laufzeittests bleiben bei Claude.

## Erstimport

| Paket | Commit | Umfang |
|---|---|---|
| P1 | 17210e90810a19a91891ad670716cb2d935ff481 | 30 GLBs und Materialien |
| P2 | 1e232a4dec238de5f981ae273ff99f985b24f1fe | 56 GLBs und Materialien |
| P3 | 1abd784c1a7243da5b084a7b5171c7372cc9b1ca | 25 GLBs und Materialien |
| Katalog | 359333b680fb8cbb4fc96387328440f963f8a71f | 54 Einträge, 46 Modelle, 111 GLBs, 40 Texturen, 54 Vorschauen |

Die ursprünglichen Prioritäten sind Paketnamen. Die neue fünfteilige Wunschliste vom 31.12.2026 hat eine eigene Reihenfolge. Alte Assets erhalten, Änderungen als v2 und neue Assets als v1 in Regionenordnern mit Claude-ID ablegen. Keine allgemeine Lizenz für Eigenproduktionen. Frühere ZIP-Lizenzvermerke nicht übernehmen.

## Nächste Schritte

1. Neue Anfragen in ASSET-REQUESTS.json und ASSET-REQUESTS.md prüfen. Bei fehlenden Dateien gelten die fünf Teile aus dem Asset-Studio-Chat. Keine neuen IDs für vorhandene Anfragen erfinden.
2. P0 Texturen. HE-001 und GE-001 um R ergänzen, GE-012 neu, ST-002 aus strata, HA-012 erweitern, HA-013 aus roof, HA-014 neu, HA-015 aus paving, HA-022 neu.
3. P0 Modelle. HA-020, HA-001 bis HA-011 und HE-010 bis HE-013 ergänzen. GE-010 und ST-005 neu. ST-003 und ST-004 abgleichen.
4. P0 Rest. GE-011, ST-001, HA-016, HA-021 und HA-023. Dann neue P1, P2 und P3 in Listenreihenfolge.
5. Abnahme je Paket. Maße, UVs, LOD-Grenzen, Texturpfade, Normalen, Alpha, Herkunft und visuelle Vorschau inklusive 1,8-m-Figur prüfen. Status, Quellen, Manifest und diese Datei aktualisieren. Git-Baum gegen lokale Git-Objekt-IDs prüfen. Nur Fast-Forward, fremde Änderungen erhalten.

## Übergabe

[Manifest](ASSET-MANIFEST.json) und [Quellen](QUELLEN.txt). GLTFLoader r160 mit relativen PNG-Pfaden. Achsen Y oben und +Z vorn. Einheiten Meter. Nur ready für die reguläre Integration verwenden. Die 5 experimentellen und 12 zu prüfenden Einträge des Erstimports separat testen. Kein Live-Test auf Mobilgeräten.
