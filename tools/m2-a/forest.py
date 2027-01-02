from new_models import *
def branchcard(m,a,b,width,roll,uv,c):
 a=np.array(a,float);b=np.array(b,float);axis=(b-a)/np.linalg.norm(b-a);u=np.cross(axis,[0,1,0]);u/=max(np.linalg.norm(u),1e-8);v=np.cross(axis,u);u=(u*math.cos(roll)+v*math.sin(roll))*width/2
 u0,v0,u1,v1=uv;m.face([a-u,a+u,b+u,b-u],1,c,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)])
def fir(var,lod):
 rng=random.Random(222+var);m=Mesh([mat('fir bark and moss'),mat('GE-001 conifer',tex=ext('GE-001','ge-001_branches_v2','gemeinsam'),alpha=True)])
 # three trunk sections with moss at base and continuous taper
 sides=[12,8,6][lod]
 for y0,y1,r0,r1,col in [(0,1.3,.45,.39,(.19,.25,.10)),(1.3,8,.39,.27,(.29,.26,.20)),(8,18,.27,.12,(.33,.29,.23)),(18,26,.12,.008,(.34,.30,.23))]:
  m.tube((0,y0,0),(0,y1,0),r0,r1,sides,c=col,cap=False)
 # individual long, flat, unevenly tiered sprays; narrower at apex
 tiers=[15,11,7][lod];rays=[9,7,5][lod]
 for j in range(tiers):
  t=j/(tiers-1);y=8.3+t*16.6
  R=(4.2*(1-t)**.70+.35)*(1+.11*math.sin(j*2.7+var))
  for k in range(rays):
   ang=k*math.tau/rays+j*2.399+var*.8+rng.uniform(-.22,.22);rr=R*rng.uniform(.78,1.05);xx=rr*math.cos(ang);zz=rr*math.sin(ang);yy=y+rng.uniform(-.45,.4)
   a=(0,yy,0);b=(xx,yy+.65-.8*(1-t),zz)
   if lod==0:m.tube(a,b,.055*(1-t)+.014,.012,4,c=(.28,.25,.18),cap=False)
   uv=(0,0,.25,.5) if (k+j)%2==0 else (.25,0,.5,.5)
   shade=rng.uniform(.85,1.0);c=(shade*.83,shade,shade*.86)
   if lod==2:
    # Upright outward-facing branch clusters preserve visible foliage at distance.
    m.card(xx*.55,yy-.5,zz*.55,rr*.95+.7,2.1,ang+math.pi/2,uv,c=c,tilt=.25)
   else:branchcard(m,a,b,rr*.6+.32,.35,uv,c)
   if lod<2:branchcard(m,a,b,rr*.53+.25,1.35,uv,c)
   if lod==0 and j<tiers-3:
    for side in [-1,1]:
     mid=(xx*.45,yy+.05,zz*.45);end=(xx*.8+side*zz*.22,yy+.35,zz*.8-side*xx*.22)
     branchcard(m,mid,end,rr*.36+.2,.85,uv,c)
 # small upright top twigs
 for k in range(3):m.card(0,24.3,0,.55,1.7,k*math.pi/3,(0,0,.25,.5),c=(.85,1,.86))
 # Clamp tiny top overshoot, keep trunk origin and diameter intact.
 for k,dd in enumerate(m.data):
  arr=np.array(dd);arr[:,1]=np.minimum(arr[:,1],26);m.data[k]=arr.tolist()
 return m
def blueberry(var,lod):
 rng=random.Random(45);m=Mesh([mat('bilberry stem'),mat('HE-025 bilberry',tex=ext('HE-025','he-025_heath_v1','herbstwald',False,False),alpha=True)])
 atlas=json.loads((ROOT/'herbstwald/HE-025/he-025_heath_v1.json').read_text())
 cards=[x['uv'] for x in atlas['cards'] if 'bilberry' in x['name']];uv=cards[-1]
 n=[26,18,6][lod]
 for i in range(n):
  a=i*2.399;rad=rng.uniform(.02,.23);x=rad*math.cos(a);z=rad*math.sin(a);h=.5-rad*.68+rng.uniform(-.06,.08);w=.36+rng.uniform(-.05,.08)
  m.card(x,0,z,w,h,a,uv,c=(.85,1,.83),tilt=rng.uniform(-.15,.15))
  if lod==0 and i%3==0:m.tube((0,0,0),(x,.35,z),.012,.003,4,c=(.27,.18,.10),cap=False)
 return fit(m,(.9,.6,.85))
if __name__=='__main__':
 if sys.argv[1]=='TA-001':build_model('TA-001','silverfir',['_a','_b'],[2500,700,150],fir)
 if sys.argv[1]=='TA-002':build_model('TA-002','blueberry',[''],[200,60,12],blueberry)
