import math,random,struct,json,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from build import ROOT,paths
def mat(name,color=(1,1,1),tex=None,alpha=False,rough=.84):
 return dict(name=name,color=color,tex=tex,alpha=alpha,rough=rough)
class Mesh:
 def __init__(self,mats):self.mats=mats;self.data=[[] for _ in mats]
 def face(self,points,m=0,c=(1,1,1),uv=None):
  p=np.array(points,float);n=np.cross(p[1]-p[0],p[2]-p[0]);l=np.linalg.norm(n)
  if l<1e-8:return
  n/=l
  if uv is None:
   a=np.argmax(abs(n));uv=p[:,[2,1] if a==0 else [0,2] if a==1 else [0,1]]*.5
  for i in range(1,len(p)-1):
   for j in [0,i,i+1]:self.data[m].append(tuple(p[j])+tuple(n)+tuple(uv[j])+tuple(c))
 def box(self,x,y,z,w,h,d,m=0,c=(1,1,1)):
  a=x-w/2;b=x+w/2;e=z-d/2;f=z+d/2;t=y+h
  for pp in [[(a,y,f),(b,y,f),(b,t,f),(a,t,f)],[(b,y,e),(a,y,e),(a,t,e),(b,t,e)],[(b,y,f),(b,y,e),(b,t,e),(b,t,f)],[(a,y,e),(a,y,f),(a,t,f),(a,t,e)],[(a,t,f),(b,t,f),(b,t,e),(a,t,e)],[(a,y,e),(b,y,e),(b,y,f),(a,y,f)]]:self.face(pp,m,c)
 def tube(self,a,b,r1,r2,sides=6,m=0,c=(1,1,1),cap=True):
  a=np.array(a,float);b=np.array(b,float);axis=(b-a)/np.linalg.norm(b-a);u=np.cross(axis,[0,0,1] if abs(axis[2])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(axis,u)
  ring=lambda p,r:[p+r*(math.cos(k*math.tau/sides)*u+math.sin(k*math.tau/sides)*v) for k in range(sides)]
  A=ring(a,r1);B=ring(b,r2)
  for k in range(sides):j=(k+1)%sides;self.face([A[k],A[j],B[j],B[k]],m,c)
  if cap:self.face(A[::-1],m,c);self.face(B,m,c)
 def card(self,x,y,z,w,h,ang,uv,m=1,c=(1,1,1),tilt=0):
  a=np.array([math.cos(ang),0,math.sin(ang)])*w/2;v=np.array([-math.sin(ang)*tilt,h,math.cos(ang)*tilt]);p=np.array([x,y,z]);u0,v0,u1,v1=uv
  self.face([p-a,p+a,p+a+v,p-a+v],m,c,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)])
 def save(self,path):
  chunks=[];views=[];acc=[];prim=[];images=[];textures=[];materials=[]
  def add(a,t,ct,target):
   offset=sum(map(len,chunks));b=a.tobytes();chunks.append(b+b'\0'*((-len(b))%4));views.append(dict(buffer=0,byteOffset=offset,byteLength=len(b),target=target));v=dict(bufferView=len(views)-1,componentType=ct,count=len(a),type=t)
   if t=='VEC3' and target==34962:v.update(min=a.min(0).tolist(),max=a.max(0).tolist())
   acc.append(v);return len(acc)-1
  def tex(url):
   if url not in images:images.append(url);textures.append({'source':len(images)-1,'sampler':0})
   return images.index(url)
  for mt in self.mats:
   pbr=dict(baseColorFactor=[*mt['color'],1],metallicFactor=0,roughnessFactor=mt['rough']);m=dict(name=mt['name'],pbrMetallicRoughness=pbr)
   if mt['alpha']:m.update(alphaMode='MASK',alphaCutoff=.45,doubleSided=True)
   if mt['tex']:
    f,n,r=mt['tex']
    if f:pbr['baseColorTexture']={'index':tex(f)}
    if n:m['normalTexture']={'index':tex(n)}
    if r:pbr['metallicRoughnessTexture']={'index':tex(r)}
   materials.append(m)
  allp=[];tris=0
  for mi,data in enumerate(self.data):
   if not data:continue
   arr=np.array(data,dtype='<f4');packed,ix=np.unique(arr,axis=0,return_inverse=True);tris+=len(ix)//3;allp.append(packed[:,:3]);attrs={}
   for k,s,t in [('POSITION',slice(0,3),'VEC3'),('NORMAL',slice(3,6),'VEC3'),('TEXCOORD_0',slice(6,8),'VEC2'),('COLOR_0',slice(8,11),'VEC3')]:attrs[k]=add(np.ascontiguousarray(packed[:,s]),t,5126,34962)
   i=add(ix.astype('<u2'),'SCALAR',5123,34963);prim.append(dict(attributes=attrs,indices=i,material=mi))
  pp=np.concatenate(allp);binary=b''.join(chunks);g=dict(asset={'version':'2.0','generator':'Inselrunde M2 procedural'},scene=0,scenes=[{'nodes':[0]}],nodes=[{'mesh':0}],meshes=[{'primitives':prim}],buffers=[{'byteLength':len(binary)}],bufferViews=views,accessors=acc,materials=materials)
  if images:g.update(images=[{'uri':u} for u in images],textures=textures,samplers=[{'magFilter':9729,'minFilter':9987,'wrapS':10497,'wrapT':10497}])
  js=json.dumps(g,separators=(',',':')).encode();js+=b' '*((-len(js))%4)
  path.write_bytes(struct.pack('<III',0x46546c67,2,12+8+len(js)+8+len(binary))+struct.pack('<II',len(js),0x4e4f534a)+js+struct.pack('<II',len(binary),0x004e4942)+binary)
  return dict(path=str(path.relative_to(ROOT)),triangles=tris,dimensionsXYZ=np.round(np.ptp(pp,axis=0),4).tolist(),boundsMin=np.round(pp.min(0),4).tolist())
def uvcard(i):return (i%2*.5,i//2*.5,i%2*.5+.5,i//2*.5+.5)
def vine(variant,lod):
 rng=random.Random(44+variant);m=Mesh([mat('wood and wire'),mat('vine leaves',tex=('../../rebenland/RE-001/re-001_vine_v1_f.png','../../rebenland/RE-001/re-001_vine_v1_n.png',None),alpha=True)])
 # End post entirely inside segment; row center and endpoints stay fixed.
 m.box(-1.94,0,0,.12,1.9,.12,c=(.28,.19,.09))
 for y in (.78,1.28):
  if lod==0:m.tube((-2,y,0),(2,y,0),.009,.009,3,c=(.25,.25,.24),cap=False)
  else:m.face([(-2,y,0),(2,y,0),(2,y+.012,0),(-2,y+.012,0)],0,(.25,.25,.24))
 if lod<2:
  for i in range(6 if lod==0 else 4):
   x=-1.65+i*(3.3/(5 if lod==0 else 3));m.tube((x,0,0),(x+.06,.84,0),.037,.018,5 if lod==0 else 3,c=(.23,.14,.07),cap=False)
  n=52 if lod==0 else 25
  for i in range(n):
   x=-1.68+3.36*i/(n-1)+rng.uniform(-.10,.10);y=rng.uniform(.64,1.02);w=min(rng.uniform(.33,.64),2*(2-abs(x)));h=min(rng.uniform(.62,.85),1.87-y)
   a=rng.uniform(-.75,.75);z=rng.uniform(-.13,.13);m.card(x,y,z,w,h,a,uvcard(3 if i%13==0 else i%2),c=(.86+rng.random()*.14,)*3,tilt=rng.uniform(-.06,.06))
 else:
  for i in range(4):m.card(-1.5+i,.62,0,1,1.20,(-1)**i*.5,uvcard(i%2))
 # Fit all LODs to identical envelope, without changing topology.
 pp=np.array([v[:3] for d in m.data for v in d]);lo=pp.min(0);hi=pp.max(0);fac=np.array([4,1.9,.6])/(hi-lo);mid=(lo+hi)/2;mid[1]=lo[1]
 for k,dd in enumerate(m.data):
  arr=np.array(dd);arr[:,:3]=(arr[:,:3]-mid)*fac;arr[:,3:6]/=fac;arr[:,3:6]/=np.linalg.norm(arr[:,3:6],axis=1)[:,None];m.data[k]=arr.tolist()
 return m
def build_model(id,name,variants,budgets,fn):
 p,v=paths(id);lods=[]
 for k,var in enumerate(variants):
  for level,limit in enumerate(budgets):
   path=p/f'{id.lower()}_{name}{var}_v1_lod{level}.glb';m=fn(k,level);d=m.save(path);d['level']=level;assert d['triangles']<=limit,(id,d,limit);lods.append(d)
 (p/'metrics.json').write_text(json.dumps(lods,indent=2));print(json.dumps(lods))
if __name__=='__main__':
 if sys.argv[1]=='RE-002':build_model('RE-002','vine',['_a','_b'],[600,150,24],vine)
