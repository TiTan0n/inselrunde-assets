# M2-A – gezielte Nachbesserung v2
Astra-Endkontrolle vom 02.01.2027, danach Sol-Umsetzung der drei auffälligen Assets.

| ID | Änderung | Dreiecke LOD0 / LOD1 / LOD2 |
|---|---|---:|
| RE-002 | Überlappende Laubgruppen, variierte Stammabstände, zusammenhängende Blattbänder; beide Varianten | 252 / 108 / 24 |
| TA-001 | Dichte Zweiggruppen und gemeinsame Kronensilhouette in allen LODs, zwei Varianten | 2298 / 406 / 54 |
| TA-005 | Variierende Durchmesser, unregelmäßige Scheitformen, versetzte Schnittflächen und dichterer Holzstapel | 1125 / 297 / 42 |

15 neue GLBs strukturell validiert, alle Budgets eingehalten. V1 bleibt erhalten, Manifest weist auf V2. Je eine neue 1024² RGBA-Textur für RE-002 und TA-001, aus RE-001 bzw. GE-001 zusammengesetzt, ohne eingebackene Beleuchtung. Texturpfade relativ zum GLB. Blattkarten nutzen Alpha-Maskierung und Farbkarten ohne separate Normal- und Roughnessmaps. Tannengrafik nutzt weiterhin Fichtenzweige als botanische Näherung. Die LOD2-Krone besteht aus gekreuzten Karten, keine kontinuierliche LOD-Überblendung im Asset. V2-Schuppendach übernimmt die vereinfachte Struktur von V1 LOD1; Holzstapel hat mehr Variation. Das Modell ist aus Fahrerhöhe geprüft, aber keine Fahrt oder Hardwaremessung durchgeführt. Mehr Blattfläche kann höhere Alpha-Overdraw-Kosten verursachen; Game Lead soll GPU-Zeit, VRAM, LOD-Wechsel und Schatten prüfen. Die restlichen neun Assets bleiben unverändert.

Vorschauen: `previews/rebenland/RE-002/preview_v2.jpg`, `previews/tannicht/TA-001/preview_v2.jpg`, `previews/tannicht/TA-005/preview_v2.jpg`. V1-Vorschauen und die Paketübersichten bleiben als ursprüngliche Referenz erhalten. Generator: `tools/m2-a/revise.py` mit Asset-ID als Argument.
