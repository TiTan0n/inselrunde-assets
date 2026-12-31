# Werkzeug

Python-Skripte, aus denen alle Assets von Claude entstehen. Keine fremden Modelle oder Texturen.

Benötigt: `pip install numpy pillow scipy scikit-image bpy`. Blender (bpy) reduziert Netze und zeichnet Pflanzenkarten und Vorschauen.

| Skript | IDs |
|---|---|
| p0_fassade.py | HA-001 bis HA-011 |
| p0_mauer.py | HA-016, HA-021, HA-023, ST-032 |
| p0_fels.py | ST-003, ST-004 |
| p0_berge.py | ST-001, ST-005 |
| p0_boden.py | ST-002, ST-007, ST-008, GE-021, HE-022, HE-023, HE-024, HE-026 und Grundlage für HA-023 |
| p0_laub.py | HE-001, GE-012, ST-021, HE-025, HA-036, GE-030, GE-031 und Pflanzenkarten für andere IDs |
| p1_moebel.py | HA-040 bis HA-050 |
| p1_baeume.py | HA-030, HA-031, HA-032, HA-034, HA-035, HE-014, ST-041, GE-011 |
| p1_pflanzen.py | ST-020, HA-033, HA-037, HE-020, HE-021, HE-027, GE-023 |
| p1_wald.py | HE-015, HE-028 bis HE-031, HE-033 |
| p1_technik.py | ST-030, ST-031, ST-042, ST-044, ST-051, GE-020, HA-017, HA-018, HA-061 |
| p2_steine.py | ST-006, ST-040, ST-046, GE-022, HA-024 |
| p2_bauten.py | ST-043, ST-050, HA-051 bis HA-054, HA-062 |
| p2_fahrzeuge.py | HA-055, HA-060 |
| p2_tiere.py | GE-024, HE-032, HE-034, HA-063, ST-045, ST-052 |

Gemeinsames: `kit.py` (Netze, Rauschen, GLB-Ausgabe, Budgetprüfung), `stoffe.py` (gemalte Oberflächen, Atlas), `laub.py` und `blend.py` (Pflanzen, Blender).

Prüfen: `sicht.py ID` zeichnet eine Entwurfsvorschau, `-f` die endgültige, `-l` die LOD-Stufen nebeneinander. Falsch gedrehte Flächen erscheinen magenta. `texvorschau.py ID` zeichnet Vorschauen für reine Texturen. `listen.py` schreibt danach Manifest, Quellen, Wunschliste und Status fort.

Zwischenstände liegen in `/tmp/w`. Vor `p1_moebel.py atlas` einmal `p0_laub.py moebelpflanzen` und vor den Kaimauern `p0_boden.py ha023` ausführen.
