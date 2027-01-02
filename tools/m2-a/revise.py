"""M2-A targeted revisions. Keeps v1 GLBs; only generates v2 assets."""
from forest import *
from farm import woodshed,woodbox,patch
from PIL import Image,ImageEnhance
from scipy.ndimage import distance_transform_edt
RES=1024
def cut(im,box):
 a=im.crop(box);return a.crop(a.getchannel('A').getbbox())
def stamp(dst,src,x,y,w,h,ang=0):
 a=src.resize((max(2,int(w)),max(2,int(h))),Image.Resampling.LANCZOS)
 if ang:a=a.rotate(ang,Image.Resampling.BICUBIC,expand=True)
 dst.alpha_composite(a,(int(x-a.width/2),int(y-a.height/2)))
def pad_rgb(im):
 a=np.array(im);mask=a[:,:,3]>32
 iy,ix=distance_transform_edt(~mask,return_distances=False,return_indices=True)
 a[:,:,:3][~mask]=a[iy[~mask],ix[~mask],:3];return Image.fromarray(a)
def vine_atlas():
 src=Image.open(ROOT/'rebenland/RE-001/re-001_vine_v1_f.png').convert('RGBA')
 leaves=[cut(src,(i%2*512,i//2*512,(i%2+1)*512,(i//2+1)*512)) for i in [0,1,3]]
 rng=random.Random(926)
 atlas=Image.new('RGBA',(1024,1024))
 for v in range(2):
  band=Image.new('RGBA',(1024,256))
  for j in range(155):
   x=19+j*986/154+rng.uniform(-18,18);u=x/1024;crest=65+16*math.sin(13*u+v)+11*math.sin(31*u+v)
   y=crest+rng.uniform(30,132);h=rng.uniform(73,134);w=h*rng.uniform(.64,1.12)
   stamp(band,leaves[0 if j%5 else 1],x,y,w,h,rng.uniform(-65,75))
  # a few small bunches at the lower edge
  for x in [125,366,694,881]:
   stamp(band,leaves[2],x+rng.uniform(-30,30),177,66,100,rng.uniform(-22,22))
  atlas.alpha_composite(band,(0,v*256))
 for v in range(2):
  patchim=Image.new('RGBA',(512,512))
  for j in range(48):
   a=j*2.399;r=math.sqrt(rng.random())*155
   stamp(patchim,leaves[0 if j%6 else 1],256+r*math.cos(a),256+r*.77*math.sin(a),rng.uniform(87,156),rng.uniform(105,175),rng.uniform(-65,65))
  atlas.alpha_composite(patchim,(v*512,512))
 out=ROOT/'rebenland/RE-002/re-002_canopy_v2_f.png';pad_rgb(atlas).save(out,optimize=True)
def fir_atlas():
 src=Image.open(ROOT/'gemeinsam/GE-001/ge-001_branches_v2_f.png').convert('RGBA')
 a=[cut(src,(0,0,512,1024)),cut(src,(512,0,1024,1024))]
 atlas=Image.new('RGBA',(1024,1024));rng=random.Random(587)
 for variant in range(2):
  crown=Image.new('RGBA',(512,1024))
  # tier arrangement, narrow top, uneven sides, visible gaps between sprays
  for tier in range(19):
   t=tier/18;y=950-t*886;radius=235*(1-t)**.70+8
   for side in (-1,1):
    for k in range(9):
     f=(k+.5)/9;xx=256+side*radius*f+rng.uniform(-6,6)
     yy=y+f*10+rng.uniform(-20,17);hh=max(28,(113-72*t)*rng.uniform(.8,1.16));ww=hh*rng.uniform(.53,.86)
     stamp(crown,a[(k+tier+variant)%2],xx,yy,ww,hh,side*(-55+f*12)+rng.uniform(-25,25))
   for k in range(4):stamp(crown,a[k%2],256+rng.uniform(-24,24)*(1-t),y,49*(1-t)+20,110-69*t,rng.uniform(-30,30))
  # tip
  stamp(crown,a[0],256,42,38,81,0)
  # leave transparent gutters between crown fields and twig tiles
  crown=crown.resize((488,748),Image.Resampling.LANCZOS)
  atlas.alpha_composite(crown,(variant*512+12,10))
 for k in range(4):
  fan=Image.new('RGBA',(256,256))
  for j in range(11):
   t=j/10;yy=221-t*168;xx=128+math.sin(j*2.39+k)*47*(1-t*.65)
   stamp(fan,a[(j+k)%2],xx,yy,58+29*(1-t),100-36*t,math.sin(j*2.39+k)*47)
  fan=fan.resize((238,238),Image.Resampling.LANCZOS);atlas.alpha_composite(fan,(k*256+9,777))
 # keep underlying needle detail, slightly reduce the blue cast
 ar=np.array(atlas);ar[:,:,:3]=np.clip(ar[:,:,:3].astype(float)*[1.08,1.04,.89],0,255).astype('uint8');atlas=Image.fromarray(ar)

 out=ROOT/'tannicht/TA-001/ta-001_canopy_v2_f.png';pad_rgb(atlas).save(out,optimize=True)
def vine2(var,lod):
 r=random.Random(880+var);m=Mesh([mat('wood and wire'),mat('vine composite canopy',tex=('re-002_canopy_v2_f.png',None,None),alpha=True)])
 m.box(-1.94,0,0,.12,1.9,.12,c=(.28,.19,.09))
 for y in (.78,1.28):
  if lod==0:m.tube((-2,y,0),(2,y,0),.009,.009,3,c=(.25,.25,.24),cap=False)
  else:m.face([(-2,y,0),(2,y,0),(2,y+.012,0),(-2,y+.012,0)],0,(.25,.25,.24))
 band=(0,var*.25,1,(var+1)*.25)
 for z,tilt in [(-.20,.17),(.20,-.17)]:
  m.card(0,.63,z,4,1.23,0,band,c=(.94,1,.91),tilt=tilt)
 if lod==2:
  for x in [-1,1]:m.card(x,.67,0,2,1.13,.22,band,c=(.95,1,.91))
 else:
  # non-uniform spacing shared by lod0 and lod1
  for x in [-1.57,-.77,.16,1.19]:
   x+=r.uniform(-.13,.13);lean=r.uniform(-.12,.12);m.tube((x,0,0),(x+lean,.96,0),.047,.022,5 if lod==0 else 3,c=(.24,.15,.07),cap=False)
  for i in range(92 if lod==0 else 32):
   t=(i+.5)/(92 if lod==0 else 32);x=-1.85+3.7*t+r.uniform(-.10,.10);y=.7+.11*math.sin(t*13+var)+r.uniform(-.06,.17);w=min(r.uniform(.48,.83),2*(2-abs(x)));h=min(r.uniform(.74,1.1),1.9-y);ang=r.uniform(-1.2,1.2);z=r.uniform(-.23,.23)
   u=(i%2*.5,.5,(i%2+1)*.5,1)
   shade=r.uniform(.87,1);m.card(x,y,z,w,h,ang,u,c=(shade,shade,.93*shade),tilt=r.uniform(-.11,.11))
 return fit(m,(4,1.9,.6))
def fir2(var,lod):
 r=random.Random(524+var);m=Mesh([mat('fir bark and moss'),mat('fir composite crown',tex=('ta-001_canopy_v2_f.png',None,None),alpha=True)])
 sides=[12,8,6][lod]
 for y0,y1,r0,r1,col in [(0,1.3,.45,.39,(.19,.25,.10)),(1.3,8,.39,.27,(.29,.26,.20)),(8,18,.27,.12,(.33,.29,.23)),(18,26,.12,.008,(.34,.30,.23))]:
  m.tube((0,y0,0),(0,y1,0),r0,r1,sides,c=col,cap=False)
 uv=(var*.5,0,(var+1)*.5,.75)
 width=[9.18,9.73][var];dep=[9.62,10.28][var]
 # Same core silhouette at every LOD; more intersecting planes near, three at far.
 for k in range([3,3,3][lod]):
  ang=k*math.pi/3;m.card(0,7.9,0,width*(.67 if lod==0 else .88 if lod==1 else 1),18.1,ang,uv,c=(.96,1,.95))
 if lod<2:
  # Actual radial branches add depth; dense fan clusters are sampled from the
  # bottom half of the same crown atlas, preserving needle shape and colour.
  tiers=16 if lod==0 else 12;rays=9 if lod==0 else 7
  for j in range(tiers):
   t=j/(tiers-1);y=8.5+t*16.1;R=(width*.47)*(1-t)**.72+.2
   for k in range(rays):
    ang=k*math.tau/rays+j*2.399+var*.8+r.uniform(-.18,.18);rad=R*r.uniform(.74,1.02);x=rad*math.cos(ang);z=rad*math.sin(ang);yy=y+r.uniform(-.30,.3)
    a=(0,yy,0);b=(x,yy+.40-.32*(1-t),z)
    if lod==0:m.tube(a,b,.055*(1-t)+.014,.012,4,c=(.28,.25,.18),cap=False)
    # Isolate a horizontal band of dense branch sprays.
    u0=((k+j+var)%4)*.25;carduv=(u0,.75,u0+.25,1)
    branchcard(m,a,b,rad*.83+.30,.56,carduv,(.91,1,.94))
    if lod<2:branchcard(m,a,b,rad*.72+.25,1.45,carduv,(.95,1,.95))
    if lod==0 and j<tiers-3:
     for side in (-1,1):
      aa=(x*.48,yy,z*.48);bb=(x*.91+side*z*.19,yy+.27,z*.91-side*x*.19);branchcard(m,aa,bb,rad*.35+.19,1.12,carduv,(.91,1,.93))
 # Scale only foliage footprint about the tree axis; trunk diameter remains .9.
 pts=np.array(m.data[1]);dims=np.ptp(pts[:,:3],axis=0);fac=np.array([width/dims[0],1,dep/dims[2]])
 pts[:,:3]*=fac;pts[:,1]=np.clip(pts[:,1],7.9,26);pts[:,3:6]/=fac;pts[:,3:6]/=np.linalg.norm(pts[:,3:6],axis=1)[:,None];m.data[1]=pts.tolist()
 return m
def shed2(var,lod):
 if lod==2:return woodshed(var,lod)
 m=woodshed(var,1)
 # remove the old solid stack: 12 triangles, 36 face vertices.
 del m.data[1][-36:]
 r=random.Random(223);logs=[]
 for row in range(4):
  x=-3.96+(row%2)*.10
  while x<3.82:
   rr=r.uniform(.19,.34);cx=x+rr
   if cx+rr>4.03:break
   y=.26+row*.43+r.uniform(-.04,.04);z=-.85+r.uniform(-.18,.16);logs.append((cx,y,z,rr,r.uniform(.75,1.15),r.uniform(0,math.tau)))
   x+=2*rr-r.uniform(.025,.075)
 if lod==0:
  for k,(x,y,z,rr,ln,rot) in enumerate(logs):
   n=5 if k%3==0 else 6;A=[];B=[];rad=[rr*r.uniform(.82,1.12) for _ in range(n)]
   for j in range(n):
    a=j*math.tau/n+rot;q=rad[j];A.append((x+q*math.cos(a),max(0,y+q*math.sin(a)) ,z-ln));B.append((x+q*math.cos(a),max(0,y+q*math.sin(a)),z+r.uniform(-.025,.025)))
   shade=r.uniform(.74,1);col=(shade,shade*.95,shade*.88)
   for j in range(n):q=(j+1)%n;patch(m,[A[q],A[j],B[j],B[q]],2,99,col)
   uv=[(.75+.19*math.cos(j*math.tau/n+rot),.75-.19*math.sin(j*math.tau/n+rot)) for j in range(n)]
   m.face(B,1,(shade,min(1,shade+.05),shade*.91),uv)
 else:
  # Backing coloured like timber, plus representative natural cut faces.
  woodbox(m,0,.03,-1.60,8.05,1.68,.90,0,99,col=(.75,.65,.52))
  for i,(x,y,z,rr,ln,rot) in enumerate(logs):
   if i%2 and i%15!=1:continue
   n=5;B=[(x+rr*math.cos(j*math.tau/n+rot),max(.01,y+rr*math.sin(j*math.tau/n+rot)),z+.06) for j in range(n)];uv=[(.75+.19*math.cos(j*math.tau/n+rot),.75-.19*math.sin(j*math.tau/n+rot)) for j in range(n)]
   shade=.78+r.random()*.22;m.face(B,1,(shade,shade,shade*.92),uv)
 return fit(m,(9,4,5))
def save_v2(id,name,variants,budgets,fn):
 p,v=paths(id);lods=[]
 for k,var in enumerate(variants):
  for level,limit in enumerate(budgets):
   path=p/f'{id.lower()}_{name}{var}_v2_lod{level}.glb';d=fn(k,level).save(path);d['level']=level;assert d['triangles']<=limit,(id,d,limit);lods.append(d)
 (p/'metrics_v2.json').write_text(json.dumps(lods,indent=2));print(json.dumps(lods))
if __name__=='__main__':
 id=sys.argv[1]
 if id=='RE-002':vine_atlas();save_v2(id,'vine',['_a','_b'],[600,150,24],vine2)
 elif id=='TA-001':fir_atlas();save_v2(id,'silverfir',['_a','_b'],[2500,700,150],fir2)
 elif id=='TA-005':save_v2(id,'woodshed',[''],[1200,300,60],shed2)
