from models import *
def ext(id,stem,region='hafenstadt',normal=True,rough=True):
 base=f'../../{region}/{id}/{stem}'
 return (base+'_f.png',base+'_n.png' if normal else None,base+'_r.png' if rough else None)
def fit(m,dims):
 pp=np.array([v[:3] for d in m.data for v in d]);lo=pp.min(0);hi=pp.max(0);fac=np.array(dims)/(hi-lo);mid=(lo+hi)/2;mid[1]=lo[1]
 for k,dd in enumerate(m.data):
  if not dd:continue
  arr=np.array(dd);arr[:,:3]=(arr[:,:3]-mid)*fac;arr[:,3:6]/=fac;arr[:,3:6]/=np.linalg.norm(arr[:,3:6],axis=1)[:,None];m.data[k]=arr.tolist()
 return m
def stonewall(var,lod):
 rng=random.Random(44);m=Mesh([mat('rubble limestone',tex=ext('HA-022','ha-022_rubble_v1'))])
 W=4 if var==0 else .65
 m.box(0,0,0,W,.95,.42,c=(.83,.80,.74))
 if lod<2:
  rows=4 if lod==0 else 3
  for side in [-1,1]:
   for row in range(rows):
    n=(5 if lod==0 else 6) if var==0 else 2
    cuts=np.linspace(-W/2,W/2,n+1);cuts[1:-1]+=np.array([rng.uniform(-.13,.13) for _ in range(n-1)])*min(1,W)
    for i in range(n):
     x1,x2=cuts[i]+.012,cuts[i+1]-.012;y1=row/rows+.018;y2=(row+1)/rows-.017
     z=side*(.235+rng.uniform(-.008,.008));c=rng.uniform(.85,1.05);col=(c,c*.97,c*.91)
     pp=[(x1,y1,z),(x2,y1+rng.uniform(-.012,.025),z),(x2-.03,y2,z),(x1+.03,y2+rng.uniform(-.015,.008),z)]
     if side<0:pp=pp[::-1]
     m.face(pp,0,col)
     if lod==0:
      q=[(x,y,side*.206) for x,y,z in pp]
      for k in range(4):j=(k+1)%4;m.face([pp[j],pp[k],q[k],q[j]],0,col)
 if lod==0:
  n=5 if var==0 else 2
  for k in range(n):
   w=W/n;m.box(-W/2+(k+.5)*w,.94,0,w-.014,.06,.5,c=(.92,.88,.81))
 else:m.box(0,.94,0,W,.06,.5,c=(.92,.88,.81))
 return fit(m,(W,1,.5))
def poplar(var,lod):
 rng=random.Random(202+var);m=Mesh([mat('bark'),mat('GE-001 leaves',tex=ext('GE-001','ge-001_branches_v2','gemeinsam'),alpha=True)])
 uv=(.5,.5,.75,1)
 m.tube((0,0,0),(.02,15.7,.02),.23,.035,[10,6,4][lod],c=(.25,.25,.16))
 n=[140,65,24][lod]
 for i in range(n):
  t=(i+.5)/n;y=3.0+12.6*t;ang=i*2.399+var*.8;rad=1.48*(math.sin(math.pi*t)**.48)*(1-.18*t);x=rad*math.cos(ang)*rng.uniform(.5,1);z=rad*math.sin(ang)*rng.uniform(.5,1)
  if lod==0 and i%3==0:
   m.tube((0,y-.8,0),(x,y+.4,z),.055,.013,5,c=(.25,.23,.15),cap=False)
  w=(.95 if lod==0 else 1.2 if lod==1 else 1.6)*rng.uniform(.75,1.15);h=(1.65 if lod==0 else 2 if lod==1 else 2.8)*rng.uniform(.8,1.1);h=min(h,16-y)
  m.card(x,y,z,w,h,ang+math.pi/2,uv,c=(.96,1,.77),tilt=rng.uniform(-.25,.25))
 return fit(m,(3.4,16,3.2))
if __name__=='__main__':
 if sys.argv[1]=='RE-003':build_model('RE-003','wall',['_segment','_end'],[500,120,24],stonewall)
 if sys.argv[1]=='RE-004':build_model('RE-004','poplar',['_a','_b'],[2000,600,120],poplar)
