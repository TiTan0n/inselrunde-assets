"""Generate closed, textured, metre-scale limestone reliefs. Requires numpy.
Use: python generate_st003_v3.py output-root slopes|walls|all"""
import numpy as np, struct,json,sys
from pathlib import Path
DIMS={'slope_a':(12,5,1.5),'slope_b':(12,5,1.5),'wall_a':(20.009,10.424,7.410),'wall_b':(20.013,10.938,8.703),'wall_c':(14.004,7.859,7.011),'foot':(18.027,6.680,9.330)}
DIR='stelvio/ST-003'
TEX=['../ST-002/st-002_limestone_v2_'+s+'.png' for s in 'frn']
def build(part,level):
    w,h,d=DIMS[part]; slope=part.startswith('slope'); seed=list(DIMS).index(part)+1
    nx,ny=([(24,16),(12,8),(6,4)] if slope else [(40,32),(20,16),(10,8)])[level]
    u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1))
    # Nested sampling of the same continuous surface. Slanted faults and beds
    # are deterministically shared by all three resolutions.
    phase=seed*1.77
    crest=0.91+0.07*np.cos(2*np.pi*u+phase)+0.04*np.sin(6*np.pi*u+phase)
    if slope: crest=0.94+0.045*np.cos(2*np.pi*u+phase)
    y=v*crest
    x=u-.5
    bed=v*6.4+u*(0.6+0.16*seed)+0.12*np.sin(u*19+phase)
    strata=0.5+0.5*np.tanh(2.8*np.sin(bed*2*np.pi))
    fissure=np.abs(np.sin((u*5.2+v*.63+phase)*np.pi))
    broad=0.5+0.22*np.sin(u*11+phase)+0.18*np.cos(u*24-v*4+phase)
    z=0.34+0.29*broad+0.21*strata-0.18*np.exp(-fissure*9)+0.055*np.sin(47*u+21*v+phase)*np.cos(21*u-35*v)
    if slope:
        envelope=np.minimum(1,np.minimum(u,1-u)*7)*np.minimum(1,np.minimum(v,1-v)*7)
        z=.018+envelope*(z+.05)
    else:
        bed2=v*(3.25+seed*.29)+u*(.42+.18*seed)+.26*np.sin(u*9+phase)+.17*np.sin(v*10+u*7)
        ledge=.5+.5*np.tanh(2.2*np.sin(bed2*2*np.pi))
        blocks=.15*np.sin(u*13+v*5+phase)+.11*np.cos(u*22-v*13+phase)+.09*np.sin(u*31+v*17)
        z=.57+blocks+.10*ledge*(.45+.55*np.sin(u*14+v*6+phase)**2)-.08*np.exp(-fissure*10)+.026*np.sin(u*61+v*29)
        z*=0.9+0.1*np.cos(v*np.pi)
        # the foot variant leans back, retaining a broad talus base
        if part=='foot': z*=1-.52*v
        else: z*=1-.16*v
        z*=.65+.35*np.sin(np.pi*u)**.45
    z=z/z.max()
    front=np.stack([x*w,y*h/crest.max(),(z-.5)*d],axis=-1).reshape(-1,3)
    # Back is a closed planar cap. A continuous front rim retains a narrow
    # thickness at all four edges even on relief modules.
    ring=[i for i in range(nx+1)]+[j*(nx+1)+nx for j in range(1,ny+1)]+[ny*(nx+1)+i for i in range(nx-1,-1,-1)]+[j*(nx+1) for j in range(ny-1,0,-1)]
    rear=front[ring].copy();rear[:,2]=-d/2
    pts=np.vstack([front,rear,[0,h*.4,-d/2]])
    f=[]; types=[]
    def add(a,b,c,kind): f.append((a,b,c));types.append(kind)
    for j in range(ny):
      for i in range(nx):
        a=j*(nx+1)+i;b=a+1;c=a+nx+1;e=c+1
        if (i+j)%2: add(a,b,c,0);add(b,e,c,0)
        else: add(a,b,e,0);add(a,e,c,0)
    n=len(front)
    for k,i in enumerate(ring):
      q=(k+1)%len(ring); j=ring[q]
      add(i,n+k,n+q,1);add(i,n+q,j,1);add(n+q,n+k,len(pts)-1,2)
    f=np.array(f);types=np.array(types)
    # validate exact welded topology and normal winding
    edges={}
    for tri in f:
      for a,b in zip(tri,np.roll(tri,-1)):
        key=tuple(sorted((int(a),int(b))));edges.setdefault(key,[]).append(a<b)
    assert all(len(e)==2 and e[0]!=e[1] for e in edges.values())
    cross=np.cross(pts[f[:,1]]-pts[f[:,0]],pts[f[:,2]]-pts[f[:,0]])
    assert np.min(np.linalg.norm(cross,axis=1))>1e-10
    volume=np.einsum('ij,ij->i',pts[f[:,0]],cross).sum()/6
    assert volume>0
    normals=cross/np.linalg.norm(cross,axis=1)[:,None]
    smooth=np.zeros_like(pts)
    for k in range(3):np.add.at(smooth,f[types==0,k],cross[types==0])
    smooth/=np.maximum(np.linalg.norm(smooth,axis=1)[:,None],1e-9)
    # front has partially smoothed ridges; preserve crisp seams and edge faces
    outp=pts[f].reshape(-1,3)
    outn=np.repeat(normals[:,None,:],3,1)
    outn[types==0]=smooth[f[types==0]]
    outn=outn.reshape(-1,3);outn/=np.linalg.norm(outn,axis=1)[:,None]
    uv=np.empty((len(f),3,2))
    for k,t in enumerate(f):
      a=pts[t];axis=2 if types[k]==0 else np.argmax(abs(normals[k]))
      uv[k]=a[:,[2,1] if axis==0 else [0,2] if axis==1 else [0,1]]/4
    # Moss tones comparable to the established v2 COLOR_0; concentrated on shelves/base.
    yy=outp[:,1]/h; xx=outp[:,0]/w+.5
    moss=np.clip((.38-yy)*2.8,0,.7)*(.5+.5*np.sin(xx*19+phase)**2)
    moss+=.28*np.maximum(outn[:,1],0)**2*(.5+.5*np.sin(xx*31+phase))
    moss=np.clip(moss,0,.75)
    base=.91+.06*np.sin(xx*41+yy*19+phase)
    color=np.column_stack([base*(1-.46*moss),base*(1-.34*moss),base*(1-.67*moss),np.ones(len(base))])
    packed=np.column_stack([outp,outn,uv.reshape(-1,2),color]).astype('<f4'); packed,idx=np.unique(packed,axis=0,return_inverse=True)
    data=[];views=[];acc=[];offset=0
    def push(arr,typ,component,target):
      nonlocal offset
      arr=np.ascontiguousarray(arr);b=arr.tobytes(); pad=(-len(b))%4
      views.append(dict(buffer=0,byteOffset=offset,byteLength=len(b),target=target))
      a=dict(bufferView=len(views)-1,componentType=component,count=len(arr),type=typ)
      if len(acc)==0:a.update(min=arr.min(0).tolist(),max=arr.max(0).tolist())
      acc.append(a);data.append(b+b'\0'*pad);offset+=len(b)+pad
    push(packed[:,:3],'VEC3',5126,34962)
    push(packed[:,3:6],'VEC3',5126,34962)
    push(packed[:,6:8],'VEC2',5126,34962)
    push(packed[:,8:12],'VEC4',5126,34962)
    push(idx.astype('<u2'),'SCALAR',5123,34963)
    name=f'st-003_{part}_v3_lod{level}'
    j=dict(asset={'version':'2.0','generator':'Inselrunde ST-003 v3'},scene=0,scenes=[{'nodes':[0]}],nodes=[{'name':name,'mesh':0}],meshes=[{'name':name,'primitives':[{'attributes':{'POSITION':0,'NORMAL':1,'TEXCOORD_0':2,'COLOR_0':3},'indices':4,'material':0}]}],materials=[{'name':'st002_limestone','pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':1,'baseColorTexture':{'index':0},'metallicRoughnessTexture':{'index':1}},'doubleSided':False,'normalTexture':{'index':2}}],accessors=acc,bufferViews=views,buffers=[{'byteLength':offset}],images=[{'uri':s} for s in TEX],textures=[{'source':i,'sampler':0} for i in range(3)],samplers=[{'wrapS':10497,'wrapT':10497,'magFilter':9729,'minFilter':9987}])
    b=json.dumps(j,separators=(',',':')).encode();b+=b' '*((-len(b))%4);bin=b''.join(data)
    result=struct.pack('<4sII',b'glTF',2,28+len(b)+len(bin))+struct.pack('<I4s',len(b),b'JSON')+b+struct.pack('<I4s',len(bin),b'BIN\0')+bin
    return name,result,len(f),np.ptp(pts,axis=0).round(6).tolist()
if __name__=='__main__':
    root=Path(sys.argv[1]);out=root/DIR;out.mkdir(parents=True,exist_ok=True)
    for part in DIMS:
      if len(sys.argv)>2 and sys.argv[2] not in ('all','slopes' if part.startswith('slope') else 'walls'):continue
      for level in range(3):
        name,result,tri,dims=build(part,level);(out/(name+'.glb')).write_bytes(result);print(name,tri,dims)
