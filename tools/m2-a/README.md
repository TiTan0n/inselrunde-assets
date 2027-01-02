# M2-A source
Run from the repo with Python 3, numpy, scipy and Pillow:
- python tools/m2-a/build.py (RE-001)
- python tools/m2-a/models.py RE-002
- python tools/m2-a/new_models.py RE-003 or RE-004
- python tools/m2-a/materials.py RE-005 or TA-003
- python tools/m2-a/buildings.py RE-006 or RE-007
- python tools/m2-a/forest.py TA-001 or TA-002
- python tools/m2-a/farm.py TA-004 or TA-005
Preview: blender -b -t 8 -P tools/m2-a/preview.py -- "$(pwd)" ASSET-ID.
Scripts write into the existing asset directories; use a scratch clone to regenerate. metrics.json and renders/ are intermediate local data, not distributed.
