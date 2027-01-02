from buildings import *
def auv(cell):
 x=cell%2*.5;y=cell//2*.5;return [(x+.006,y+.494),(x+.494,y+.494),(x+.494,y+.006),(x+.006,y+.006)]
def patch(m,pp,cell,step=2,col=(1,1,1)):
 p=np.array(pp);u=max(np.linalg.norm(p[1]-p[0]),np.linalg.norm(p[2]-p[3]));v=max(np.linalg.norm(p[3]-p[0]),np.linalg.norm(p[2]-p[1]));nx=max(1,math.ceil(u/step));ny=max(1,math.ceil(v/step))
 def point(s,t):return (1-t)*((1-s)*p[0]+s*p[1])+t*((1-s)*p[3]+s*p[2])
 for i in range(nx):
  for j in range(ny):
   pts=[point(i/nx,j/ny),point((i+1)/nx,j/ny),point((i+1)/nx,(j+1)/ny),point(i/nx,(j+1)/ny)];uv=auv(cell);keep=[]
   for k in range(4):
    if not any(np.linalg.norm(pts[k]-pts[q])<1e-8 for q in keep):keep.append(k)
   if len(keep)>2:m.face([pts[k] for k in keep],1,col,[uv[k] for k in keep])
def woodbox(m,x,y,z,w,h,d,cell=2,step=99,col=(1,1,1)):
 a=x-w/2;b=x+w/2;e=z-d/2;f=z+d/2;t=y+h
 for pp in [[(a,y,f),(b,y,f),(b,t,f),(a,t,f)],[(b,y,e),(a,y,e),(a,t,e),(b,t,e)],[(b,y,f),(b,y,e),(b,t,e),(b,t,f)],[(a,y,e),(a,y,f),(a,t,f),(a,t,e)],[(a,t,f),(b,t,f),(b,t,e),(a,t,e)],[(a,y,e),(b,y,e),(b,y,f),(a,y,f)]]:patch(m,pp,cell,step,col)
def farm(var,lod):
 m=Mesh([mat('plaster, windows, shutters',tex=ext('HA-014','ha-014_smooth_v1')),mat('TA-003 timber atlas',tex=ext('TA-003','ta-003_wood_v1','tannicht'))])
 w=14;d=10;e=5.1;peak=11
 m.box(0,0,0,w,2.85,d,c=(.94,.92,.82))
 woodbox(m,0,2.85,0,w,2.25,d,0,[2,4,99][lod])
 # Deep hipped roof, with large overhang defining dimensions.
 a=8;b=6;r=3.9
 for side in [-1,1]:
  pp=[(-a,e,side*b),(a,e,side*b),(r,peak,0),(-r,peak,0)]
  if side<0:pp=pp[::-1]
  patch(m,pp,1,[2,4,99][lod])
 for side in [-1,1]:
  pp=[(side*a,e,-b),(side*a,e,b),(side*r,peak,0),(side*r,peak,0)]
  if side>0:pp=pp[::-1]
  patch(m,pp,1,[2,4,99][lod])
 if lod<2:
  for side in [-1,1]:
   woodbox(m,0,e-.15,side*b,16,.22,.13,2,4)
   woodbox(m,side*a,e-.15,0,.13,.22,12,2,4)
 # lower plaster windows, upper wood windows with balcony.
 for side in [-1,1]:
  z=side*(d/2+.015)
  for x in [-4.6,-2.3,2.3,4.6]:
   window(m,x,.87,z,.95,1.35,lod,side)
  for x in [-3.9,0,3.9]:
   window(m,x,3.22,z,.88,1.40,1 if lod==0 else lod,side)
 # doors
 for side in [-1,1]:frontrect(m,0,0,side*(d/2+.045),1.4,2.35,(.18,.12,.08),side)
 # full-width balcony under the eave.
 if lod<2:
  woodbox(m,0,2.75,5.46,12.4,.22,1.0,2,2 if lod==0 else 6)
  woodbox(m,0,3.77,5.93,12.4,.12,.12,2,4)
  woodbox(m,0,3.00,5.93,12.4,.12,.10,2,4)
  n=24 if lod==0 else 7
  for i in range(n):woodbox(m,-6.05+12.1*i/(n-1),2.95,5.93,.085,.85,.085)
  if lod==0:
   for x in [-5.7,-2.8,0,2.8,5.7]:
    woodbox(m,x,3.68,6.00,.85,.25,.35,2)
    for k in range(5):
     xx=x+(k-2)*.14;m.box(xx,3.91,6.02,.14,.12,.18,c=(.23,.40,.12))
     m.box(xx,4.01,6.04,.095,.075,.09,c=(.79,.12 if k%2 else .23,.17))
 else:
  woodbox(m,0,2.75,5.5,12.4,.23,1.0,2)
  # single plank-like railing silhouette
  patch(m,[(-6.2,3.0,6),(6.2,3.0,6),(6.2,3.8,6),(-6.2,3.8,6)],0,99)
 if lod<2:
  for x in [-6,-3,3,6]:
   woodbox(m,x,0,5.03,.15,2.85,.13,2)
 return fit(m,(16,11,12))
def woodshed(var,lod):
 m=Mesh([mat('plaster and small elements',tex=ext('HA-014','ha-014_smooth_v1')),mat('TA-003 timber atlas',tex=ext('TA-003','ta-003_wood_v1','tannicht'))])
 if lod==2:
  for x in [-4.25,4.25]:
   woodbox(m,x,0,2.25,.25,2.8,.25,2)
  patch(m,[(-4.3,0,-2.25),(4.3,0,-2.25),(4.3,2.8,-2.25),(-4.3,2.8,-2.25)],0,99)
  for side in [-1,1]:
   pp=[(-4.5,2.8,side*2.5),(4.5,2.8,side*2.5),(4.5,4,0),(-4.5,4,0)]
   if side<0:pp=pp[::-1]
   patch(m,pp,1,99)
  woodbox(m,0,0,-1.3,8.15,1.7,1.25,3,99)
  return fit(m,(9,4,5))
 # front opening, back and sides timber-clad, gabled low shingle roof.
 for x in [-4.25,4.25]:
  for z in [-2.25,2.25]:woodbox(m,x,0,z,.23,2.8,.23,2)
 if lod<2:
  for z in [-2.25,2.25]:woodbox(m,0,0,z,.21,2.8,.21,2)
 woodbox(m,0,0,-2.26,8.5,2.55,.14,0,[2,5,99][lod])
 for side in [-1,1]:
  if lod<2:woodbox(m,side*4.25,0,-.8,.13,2.55,2.9,0,[2,5,99][lod])
  woodbox(m,0,2.65,side*2.25,8.7,.25,.18,2,4)
  pp=[(-4.5,2.8,side*2.5),(4.5,2.8,side*2.5),(4.5,4,0),(-4.5,4,0)]
  if side<0:pp=pp[::-1]
  patch(m,pp,1,[2,5,99][lod])
 if lod==0:
  rng=random.Random(22)
  # logs, visible cut ends; stacked along the back half, front remains open
  for row in range(4):
   for j in range(14):
    x=-3.86+j*.56+(row%2)*.16;y=.26+row*.47;rr=rng.uniform(.23,.29);z=-1.38+rng.uniform(-.12,.12)
    start=(x,y,z-.56);end=(x,y,z+.62)
    n=6;A=[];B=[]
    for k in range(n):
     a=k*math.tau/n;A.append((x+rr*math.cos(a),y+rr*math.sin(a),start[2]));B.append((x+rr*math.cos(a),y+rr*math.sin(a),end[2]))
    for k in range(n):q=(k+1)%n;patch(m,[A[q],A[k],B[k],B[q]],2,99,(1,1,1))
    # polygon mapped to end grain
    uv=[(.75+.235*math.cos(k*math.tau/n),.75-.235*math.sin(k*math.tau/n)) for k in range(n)]
    m.face(B,1,(1,1,1),uv)
 else:
  woodbox(m,0,0,-1.3,8.15,1.7,1.25,3,99)
 return fit(m,(9,4,5))
if __name__=='__main__':
 if sys.argv[1]=='TA-004':build_model('TA-004','farmhouse',[''],[3500,900,140],farm)
 if sys.argv[1]=='TA-005':build_model('TA-005','woodshed',[''],[1200,300,60],woodshed)
