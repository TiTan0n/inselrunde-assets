from pathlib import Path
import json,struct,hashlib
import numpy as np
from PIL import Image,ImageDraw
from build import ROOT
budgets={'RE-002':[600,150,24],'RE-003':[500,120,24],'RE-004':[2000,600,120],'RE-006':[3000,800,120],'RE-007':[1800,500,80],'TA-001':[2500,700,150],'TA-002':[200,60,12],'TA-004':[3500,900,140],'TA-005':[1200,300,60]}
rows=[];num=0
for region in ['rebenland','tannicht']:
 for p in sorted((ROOT/region).glob('*')):
  if not p.is_dir():continue
  if (p/'metrics.json').exists():
   metrics=json.loads((p/'metrics.json').read_text())
   for v in metrics:
    f=ROOT/v['path'];data=f.read_bytes();magic,version,length=struct.unpack_from('<III',data);assert magic==0x46546c67 and version==2 and length==len(data)
    l,typ=struct.unpack_from('<II',data,12);g=json.loads(data[20:20+l]);assert len(g['materials'])<=2 and not g.get('extensionsRequired')
    bo=20+l+8;buf=data[bo:]
    def readacc(ix):
     a=g['accessors'][ix];b=g['bufferViews'][a['bufferView']];dt={5126:'<f4',5123:'<u2'}[a['componentType']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
     return np.frombuffer(buf,dtype=dt,count=a['count']*n,offset=b.get('byteOffset',0)+a.get('byteOffset',0)).reshape((-1,n))
    tri=0;pp=[]
    for pr in g['meshes'][0]['primitives']:
     a=pr['attributes'];pos=readacc(a['POSITION']);nor=readacc(a['NORMAL']);uv=readacc(a['TEXCOORD_0']);idx=readacc(pr['indices']).ravel();assert np.isfinite(pos).all() and np.isfinite(uv).all() and np.isfinite(nor).all();assert idx.max()<len(pos) and len(idx)%3==0
     assert np.allclose(np.linalg.norm(nor,axis=1),1,atol=.002);t=pos[idx].reshape(-1,3,3);assert np.all(np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)>1e-8),(f,'degenerate')
     pp.append(pos);tri+=len(idx)//3
    pp=np.concatenate(pp);assert abs(pp[:,1].min())<.001 and tri==v['triangles']<=budgets[p.name][v['level']]
    assert np.allclose(np.ptp(pp,axis=0),v['dimensionsXYZ'],atol=.0002);assert all((f.parent/i['uri']).is_file() for i in g.get('images',[]));num+=1
   for i in range(0,len(metrics),3):
    batch=metrics[i:i+3];d=batch[0]['dimensionsXYZ'];rows.append((p.name,Path(batch[0]['path']).stem.replace('_v1_lod0',''),'/'.join(str(v['triangles']) for v in batch),' × '.join(f'{x:.2f}' for x in d)))
  else:
   files=list(p.glob('*.png'));assert files
   for f in files:
    im=Image.open(f);assert im.size==(1024,1024);im.verify()
   rows.append((p.name,'Textur','–','1024 × 1024 px'))
 # Package sheet: visual overview, LOD0 frames for each asset/variant, texture atlas thumbs.
 cells=[]
 for p in sorted((ROOT/region).glob('*')):
  if (p/'metrics.json').exists():
   for f in sorted((ROOT/'renders'/p.name).glob('*lod0.jpg')):
    cells.append((f.stem.replace('_v1_lod0',''),Image.open(f).convert('RGB')))
  else:cells.append((p.name+' | F-Map',Image.open(ROOT/'previews'/region/p.name/'preview.jpg').convert('RGB')))
 W=600;H=360;cols=3;rowsn=(len(cells)+cols-1)//cols
 sheet=Image.new('RGB',(W*cols,H*rowsn+55),(33,38,33));dr=ImageDraw.Draw(sheet);dr.text((20,18),'INSELRUNDE  M2-A  /  '+region.upper(),fill=(238,239,222),font_size=23)
 for i,(name,im) in enumerate(cells):
  x=i%cols*W;y=i//cols*H+55;im.thumbnail((W-14,H-32));sheet.paste(im,(x+(W-im.width)//2,y+(H-32-im.height)//2));dr.text((x+12,y+H-29),name,fill='white',font_size=15)
 out=ROOT/'previews'/region/'m2-a_overview.jpg';sheet.save(out,quality=88)
report=['# M2-A – Rebenland und Tannicht','',f'12 Asset-IDs; {num} GLBs strukturell validiert. Kein In-Game-Test.','', '| ID | Datei-Gruppe | Dreiecke LOD0 / 1 / 2 | Maße LOD0 (X × Y × Z m) |','|---|---|---:|---|']
for row in rows:report.append('| '+' | '.join(row)+' |')
report+=['','## Hinweise','- Externe relative Texturpfade; beim Import die bestehende Ordnerstruktur erhalten. Materialwiederverwendung: RE-001, RE-005, TA-003, GE-001, HA-014, HA-022, HE-025. HA-012 wurde zugunsten passender Eigengeometrie nicht verwendet.','- Die Tannen nutzen Fichtenzweige als Näherung; Pappeln Zitruslaub. Die Tannenkronen sind pro LOD etwas unterschiedlich breit. Kein visueller LOD-Übergang im Spiel geprüft.','- Gebäude: die Abmessungen beschreiben die Gesamt-Hüllbox inklusive Dachüberstand. Fenster und Türen sind opak; Scheunentor geschlossen.','- Texturen sind prozedural, Holzatlas hat vier UV-Felder. Fernansichten zeigen tatsächlich 40/120 m; Gebäude-Kameraabstand zusätzlich um halbe Tiefe versetzt.','- Technische Prüfung: GLB-Header, Puffer, Indexgrenzen, UVs, Normalen, nicht degenerierte Dreiecke, Budgets, Maße, relative Texturpfade und PNG-Größe. Keine Kollisions- oder Performanceprüfung im Game.','- Produktionsmodell: aktueller Chat, gemäß Sol-Arbeitsweise; keine Subagents. Astra-Endkontrolle ausstehend.','- main unverändert; PR3 bleibt unangetastet.']
(ROOT/'M2-A-REPORT.md').write_text('\n'.join(report)+'\n')
print(f'{num} GLBs OK')
