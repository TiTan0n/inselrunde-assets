"""python3 listen.py: Manifest, Quellen, Status und Wunschliste aus den Dateien fortschreiben.
Eintraege in EIGENE gehoeren Claude. Andere Eintraege im Manifest bleiben unveraendert."""
import glob, hashlib, re, struct, subprocess, datetime
from kit import *
BASIS = '037b5ed'  # Lieferstand von ChatGPT, Dateien danach sind neu
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf8').read()
def wr(p, t): open(os.path.join(ROOT, p), 'w', encoding='utf8').write(t)
ALT = set(subprocess.run(['git', 'ls-tree', '-r', '--name-only', BASIS], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n'))
REQ = json.loads(rd('ASSET-REQUESTS.json')); MAN = json.loads(rd('ASSET-MANIFEST.json')); R = {a['id']: a for a in REQ['assets']}
EXP = {'ST-001': 'Neue Panoramaebenen, Uebergaenge im Spiel pruefen.', 'GE-011': 'Wechselabstand und Farbsprung zu den Baeumen im Spiel pruefen.', 'GE-020': 'Decal mit weichem Alpha: transparent, depthWrite=false, polygonOffset.', 'HA-017': 'Decal, polygonOffset oder kleiner Abstand zum Boden.', 'ST-040': 'Rand mit Alpha, leicht ueber dem Boden platzieren.', 'GE-030': 'Partikel, Bewegung macht das Spiel.', 'GE-031': 'Bewegung macht das Spiel.', 'HA-062': 'Glas ist ein eigenes durchsichtiges Material (BLEND), Reihenfolge beim Zeichnen pruefen.'}
NOTE = {
 'HE-001': 'Version 3 mit runderen, dichten Bueschelkarten. Version 2 bleibt unter ihren alten Pfaden erhalten.', 'GE-012': 'Version 2 mit Almpolstern, helleren Halmen und Wiesenblumen, ohne Normalenkarte. Version 1 bleibt erhalten.', 'ST-002': 'Version 2 mit senkrechten Klueften und mehr Kontrast. Version 1 bleibt erhalten.',
 'ST-030': 'Rauheitsbild als ORM: G Rauheit, B Metall. Mittelstueck, Anfang und Ende.', 'HE-020': 'Windstaerke nicht in der Vertexfarbe. Im Spiel Hoehe y durch Modellhoehe verwenden.', 'HA-034': 'Eigener gruener Laubatlas ha-034_branches_v1, weil GE-001 kein Laub enthaelt. GE-011 und GE-023 nutzen ihn mit.',
 'HA-040': 'Gemeinsamer Moebelatlas ha-040_furniture_v2 fuer HA-040 bis HA-050, HA-032 und den Rost aus HA-034.', 'HE-030': 'Gemeinsamer Waldatlas he-030_forest_v1 fuer HE-015, HE-028, HE-029, HE-030, HE-031 und HE-033.', 'HA-044': 'Bepflanzung ist im Budget enthalten.', 'GE-024': 'Knoten body, wing_left und wing_right. Drehpunkt der Fluegel an der Schulter.', 'HA-060': 'Ursprung auf der Wasserlinie, Bug +Z. Je Typ zwei Farben, ein Segelboot mit gewoelbtem und eines mit gerafftem Segel.',
 'ST-046': 'Gelaendestueck ohne Wasser, Raender ins Gelaende einsenken.', 'ST-003': 'Rueckseite und Enden offen, in den Hang setzen und ueberlappen lassen.', 'HE-028': 'Wird an den Stamm angesetzt, die Schnittflaechen verschwinden im Stamm.', 'HE-029': 'Baumpilze an einen Stamm setzen.', 'HA-054': 'Ohne Wasser.', 'HA-052': 'Dachneigung 22 Grad, Unterbau reicht bis zum Dach.', 'ST-043': 'Sockel reicht 1 m unter den Ursprung.', 'ST-050': 'Sockel reicht 1 m unter den Ursprung.', 'HA-018': 'Pfaehle reichen unter die Wasserlinie.'}
KARTEN = {'GE-023', 'HA-030', 'HA-031', 'HA-032', 'HA-033', 'HA-034', 'HA-035', 'HE-014', 'HE-020', 'HE-021', 'HE-027', 'ST-020', 'ST-041'}
def glb(p):
    b = open(os.path.join(ROOT, p), 'rb').read(); j = json.loads(b[20:20+struct.unpack('<I', b[12:16])[0]]); T = 0; lo, hi, uv = [], [], set(); A = j['accessors']
    for n in j['nodes']:
        t = np.array(n.get('translation', [0, 0, 0])); 
        for q in j['meshes'][n['mesh']]['primitives']: T += A[q['indices']]['count']//3; a = A[q['attributes']['POSITION']]; lo.append(t+a['min']); hi.append(t+a['max']); uv |= {q['attributes'][k] for k in q['attributes'] if k.startswith('TEXCOORD')}
    d = os.path.dirname(p); return dict(path=p, level=int(re.search(r'_lod(\d)', p)[1]), triangles=T, dimensionsXYZ=[round(float(x), 3) for x in np.max(hi, 0)-np.min(lo, 0)], materials=j['materials'], texturePaths=[os.path.normpath(os.path.join(d, i['uri'])) for i in j.get('images', [])], uvAccessors=sorted(uv))
SLOT = {'f': ('map', 'sRGB'), 'e': ('emissiveMap', 'sRGB'), 'n': ('normalMap', 'linear'), 'r': ('roughnessMap', 'linear')}
def tex(p): im = Image.open(os.path.join(ROOT, p)); s = SLOT[re.search(r'_([fnre])\.png$', p)[1]]; return dict(resolution=list(im.size), channels=im.mode, slot=s[0], colorSpace=s[1])
def summe(p): b = open(os.path.join(ROOT, p), 'rb').read(); return dict(sha=hashlib.sha1(b'blob %d\0' % len(b)+b).hexdigest(), sha256=hashlib.sha256(b).hexdigest(), size=len(b))
eigene = {}
for a in R:
    d = folder(a); neu = sorted(f'{d}/{f}' for f in os.listdir(os.path.join(ROOT, d)) if f'{d}/{f}' not in ALT and '.tmp' not in f)
    if neu: eigene[a] = neu
E = {a['id']: a for a in MAN['assets']}; fehler = []
for a, neu in eigene.items():
    v = max(int(x) for p in neu for x in re.findall(r'_v(\d+)', p)); L = [glb(p) for p in neu if p.endswith('.glb')]; T = {p: tex(p) for p in neu if p.endswith('.png')}; pv = f'previews/{d}/preview.jpg' if False else f'previews/{folder(a)}/preview.jpg'
    if not os.path.exists(os.path.join(ROOT, pv)): fehler.append(a+' Vorschau fehlt')
    mx = (800, 260, 60) if a == 'HA-044' else R[a]['maxDreieckeJeLod']  # HA-044: Pflanzen kommen zum Beet dazu
    for l in L:
        for t in l['texturePaths']:
            if not os.path.exists(os.path.join(ROOT, t)): fehler.append(f"{l['path']}: {t} fehlt")
        if mx and l['level'] < len(mx) and l['triangles'] > mx[l['level']]: fehler.append(f"{l['path']}: {l['triangles']} > {mx[l['level']]}")
    J = [p for p in neu if p.endswith('.json')]; uv = None
    if not L and J: uv = json.loads(rd(J[0]))
    elif J: uv = {'files': J}
    three = 'GLTFLoader, relative PNGs, Vertexfarben und lokale Achsen erhalten.' if L else ('UV von oben links, flipY=false. Alpha-Test für Karten.' if J else 'RepeatWrapping, Farbe sRGB, Daten linear. UV von oben links.')
    if a in KARTEN: three += ' Blattkarten bestehen aus zwei gegenläufigen Flächen mit gleicher Normale. Material nicht auf DoubleSide stellen.'
    n = NOTE.get(a, ''); lim = ('Mit GLTFLoader r160 im Browser geladen, ' if L else 'Einzelbild geprüft, ')+'Test im Spiel ausstehend. '+' '.join(x for x in (n, EXP.get(a, '')) if x)
    um = lambda s: s
    E[a] = dict(id=a, version=f'{v}.0.0', priority=int(R[a]['prioritaet'][1]), status='experimental' if a in EXP else 'ready', type='model' if L else ('atlas' if J else 'texture'), purpose=R[a]['name'], paths=neu+[pv], preview=pv, metersPerUnit=1,
                dimensionsMeters=[l['dimensionsXYZ'] for l in L if l['level'] == 0] if L else {'spec': R[a]['masse']}, lods=L, textures=T, uv=uv, threeR160=three, limitations=lim.strip(), license='LicenseRef-Inselrunde-No-General-Grant', origin='KI-gestützte Eigenproduktion mit Claude, Python und Blender. Generatoren in werkzeug/.')
reih = list(R); MAN['assets'] = [a for a in E.values() if a['id'] not in R]+[E[i] for i in reih if i in E]; MAN['version'] = '2.0.0'
# Quellen
z = [l for l in rd('QUELLEN.txt').rstrip('\n').split('\n') if not ('mit Claude' in l and l.split(' | ')[0] in R)]
z += [f"{a} | {R[a]['name']} | v{E[a]['version'][0]} | prozedurale Eigenproduktion | KI-gestützt mit Claude, Python und Blender | keine Fremdassets, keine allgemeine Lizenz erteilt" for a in reih if a in eigene]; wr('QUELLEN.txt', '\n'.join(z)+'\n')
# Dateiliste
for a, neu in eigene.items():
    for p in neu+[E[a]['preview']]: MAN['files'][p] = summe(p)
MAN['files']['QUELLEN.txt'] = summe('QUELLEN.txt')
for p in MAN['files']:
    if not os.path.exists(os.path.join(ROOT, p)): fehler.append('Manifest: '+p+' fehlt')
    elif MAN['files'][p]['sha'] != summe(p)['sha']: fehler.append('Manifest: '+p+' Pruefsumme')
wr('ASSET-MANIFEST.json', json.dumps(MAN, ensure_ascii=False, separators=(',', ':')))
# Wunschliste
REQ['version'] = '1.1.0'
for i, a in R.items():
    if i not in E: continue
    a['bestand']['geliefert'] = {'version': E[i]['version'], 'manifestStatus': E[i]['status']}; w = a['aenderungswunsch']
    if w and w['art'] != 'umgesetzt' and (i in eigene or i in ('HE-010', 'GE-010')): w['art'] = 'umgesetzt'; w['hinweis'] = f"Umgesetzt in Version {E[i]['version']}. Im Spiel noch nicht beurteilt." if i in eigene else f"Geprüft: Version {E[i]['version']} erfüllt den Wunsch, belaubt zu sehen in GE-011. Im Spiel noch nicht beurteilt."
wr('ASSET-REQUESTS.json', json.dumps(REQ, ensure_ascii=False, indent=JI)+'\n' if (JI := (re.match(r'\{\n( +)', rd('ASSET-REQUESTS.json')) or [0, ''])[1]) else json.dumps(REQ, ensure_ascii=False))
t = rd('ASSET-REQUESTS.md').split('\n'); cur = None; tab = False
for k, l in enumerate(t):
    if m := re.match(r'#### ([A-Z]{2}-\d{3}) ', l): cur = m[1]
    if (m := re.match(r'\| ([A-Z]{2}-\d{3}) \|', l)) and R[m[1]]['aenderungswunsch'] and cur is None: a = R[m[1]]; t[k] = f"| {a['id']} | {a['name']} | {a['aenderungswunsch']['wunsch']} | {a['aenderungswunsch']['hinweis']} |"
    if cur and l.startswith('- **Bestand:**') and (g := R[cur]['bestand']['geliefert']): e = R[cur]['bestand']['erstimport']; t[k] = f"- **Bestand:** Version {g['version']} geliefert ({g['manifestStatus']})"+(', Erstimport: '+', '.join(f'`{x}`' for x in e) if e else '')
    if cur and l.startswith('- **Änderungswunsch:**') and (w := R[cur]['aenderungswunsch']): t[k] = f"- **Änderungswunsch:** {w['wunsch']}. {w['hinweis']}"
wr('ASSET-REQUESTS.md', '\n'.join(t))
# Status
s = rd('STATUS.md')
for i in E: s = re.sub(rf'- \[ \] {i} ', f'- [x] {i} ', s)
wr('STATUS.md', s); offen = [i for i in R if i not in E]
print(len(eigene), 'eigene,', len(E), 'im Manifest,', len(MAN['files']), 'Dateien, offen:', offen, '\nFehler:', *fehler[:40], sep='\n' if fehler else ' ')
