# M2-A – Rebenland und Tannicht

12 Asset-IDs; 39 GLBs strukturell validiert. Kein In-Game-Test.

| ID | Datei-Gruppe | Dreiecke LOD0 / 1 / 2 | Maße LOD0 (X × Y × Z m) |
|---|---|---:|---|
| RE-001 | Textur | – | 1024 × 1024 px |
| RE-002 | re-002_vine_a | 188/90/24 | 4.00 × 1.90 × 0.60 |
| RE-002 | re-002_vine_b | 188/90/24 | 4.00 × 1.90 × 0.60 |
| RE-003 | re-003_wall_segment | 472/96/24 | 4.00 × 1.00 × 0.50 |
| RE-003 | re-003_wall_end | 196/48/24 | 0.65 × 1.00 × 0.50 |
| RE-004 | re-004_poplar_a | 786/150/60 | 3.40 × 16.00 × 3.20 |
| RE-004 | re-004_poplar_b | 786/150/60 | 3.40 × 16.00 × 3.20 |
| RE-005 | Textur | – | 1024 × 1024 px |
| RE-006 | re-006_winery | 2928/416/102 | 16.00 × 10.00 × 9.00 |
| RE-007 | re-007_barn | 614/128/56 | 14.00 × 8.00 × 9.00 |
| TA-001 | ta-001_silverfir_a | 2154/378/124 | 9.18 × 26.00 × 9.62 |
| TA-001 | ta-001_silverfir_b | 2154/378/124 | 9.73 × 26.00 × 10.28 |
| TA-002 | ta-002_blueberry | 124/36/12 | 0.90 × 0.60 × 0.85 |
| TA-003 | Textur | – | 1024 × 1024 px |
| TA-004 | ta-004_farmhouse | 2984/698/76 | 16.00 × 11.00 × 12.00 |
| TA-005 | ta-005_woodshed | 1196/192/42 | 9.00 × 4.00 × 5.00 |

## Hinweise
- Externe relative Texturpfade; beim Import die bestehende Ordnerstruktur erhalten. Materialwiederverwendung: RE-001, RE-005, TA-003, GE-001, HA-014, HA-022, HE-025. HA-012 wurde zugunsten passender Eigengeometrie nicht verwendet.
- Die Tannen nutzen Fichtenzweige als Näherung; Pappeln Zitruslaub. Die Tannenkronen sind pro LOD etwas unterschiedlich breit. Kein visueller LOD-Übergang im Spiel geprüft.
- Gebäude: die Abmessungen beschreiben die Gesamt-Hüllbox inklusive Dachüberstand. Fenster und Türen sind opak; Scheunentor geschlossen.
- Texturen sind prozedural, Holzatlas hat vier UV-Felder. Fernansichten zeigen tatsächlich 40/120 m; Gebäude-Kameraabstand zusätzlich um halbe Tiefe versetzt.
- Technische Prüfung: GLB-Header, Puffer, Indexgrenzen, UVs, Normalen, nicht degenerierte Dreiecke, Budgets, Maße, relative Texturpfade und PNG-Größe. Keine Kollisions- oder Performanceprüfung im Game.
- Produktionsmodell: aktueller Chat, gemäß Sol-Arbeitsweise; keine Subagents. Astra-Endkontrolle ausstehend.
- main unverändert; PR3 bleibt unangetastet.
