import os,sys,math,json,struct,random
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import distance_transform_edt, gaussian_filter
ROOT=Path(__file__).resolve().parents[2]
def paths(id):
 region='rebenland' if id.startswith('RE') else 'tannicht'
 p=ROOT/region/id;p.mkdir(parents=True,exist_ok=True)
 v=ROOT/'previews'/region/id;v.mkdir(parents=True,exist_ok=True)
 return p,v
def normal(h,scale=3,tile=False):
 h=h.astype(float)
 dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5
 dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5
 n=np.stack((-dx*scale,dy*scale,np.ones_like(h)),axis=-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
 return Image.fromarray(np.uint8(np.clip(n*.5+.5,0,1)*255),'RGB')
def vine():
 p,v=paths('RE-001'); rng=random.Random(137)
 im=Image.new('RGBA',(1024,1024));d=ImageDraw.Draw(im);h=Image.new('L',im.size);hd=ImageDraw.Draw(h)
 def line(pts,col,w):d.line(pts,fill=col,width=w,joint='curve');hd.line(pts,fill=115,width=w,joint='curve')
 def leaf(x,y,s,a):
  # five lobes with fine serrations, deep petiole notch
  angles=np.linspace(0,math.tau,76,endpoint=False)
  rad=1+0.22*np.cos(5*angles)+.05*np.cos(31*angles)
  rad*=1-.56*np.exp(-((np.arctan2(np.sin(angles+math.pi/2),np.cos(angles+math.pi/2)))/.30)**2)
  xx=rad*np.cos(angles)*s*.83;yy=rad*np.sin(angles)*s
  pts=[(x+u*math.cos(a)-w*math.sin(a),y+u*math.sin(a)+w*math.cos(a)) for u,w in zip(xx,yy)]
  c=(rng.randrange(111,175),rng.randrange(132,182),rng.randrange(43,83),255)
  d.polygon(pts,fill=c);hd.polygon(pts,fill=rng.randrange(150,205))
  base=(x+math.sin(a)*s*.65,y-math.cos(a)*s*.65)
  for t in [.14,1.05,1.57,2.1,3.0]:
   ex=x+math.cos(t+a)*s*.81;ey=y+math.sin(t+a)*s*.81
   d.line([base,(x,y),(ex,ey)],fill=tuple(min(255,k+23) for k in c[:3])+(255,),width=max(1,int(s*.035)))
   hd.line([base,(x,y),(ex,ey)],fill=225,width=max(1,int(s*.035)))
   for f in [.36,.63]:
    u=x+(ex-x)*f;w=y+(ey-y)*f
    d.line([(u,w),(u+(ex-x)*.18-(ey-y)*.17,w+(ey-y)*.18+(ex-x)*.17)],fill=tuple(min(255,k+12) for k in c[:3])+(255,),width=1)
 for i in range(4):
  ox=i%2*512;oy=i//2*512
  stem=[(ox+256,oy+475),(ox+245,oy+360),(ox+266,oy+240),(ox+235,oy+115),(ox+257,oy+35)]
  line(stem,(105,86,40,255),7)
  if i==2:
   for side in [-1,1]:
    pts=[(ox+256+side*(45+95*t)*math.sin(t*math.tau*1.35),oy+400-320*t) for t in np.linspace(0,1,80)]
    line(pts,(139,144,61,255),4)
  n=[36,17,8,15][i]
  for k in range(n):
   y=oy+65+(k+.5)*345/n+rng.uniform(-15,15);side=(-1)**k
   x=ox+250+side*rng.uniform(40,154)
   s=rng.uniform(34,68) if i!=0 else rng.uniform(36,59)
   x=max(ox+s+20,min(ox+492-s,x));y=max(oy+s+20,min(oy+492-s,y))
   line([(ox+250,y+22),(x,y)],(120,116,53,255),3);leaf(x,y,s,rng.uniform(-2.5,2.5))
  if i==3:
   for row,count in enumerate([5,6,5,4,3,2,1]):
    for k in range(count):
     x=ox+265+(k-(count-1)/2)*25+rng.uniform(-5,5);y=oy+230+row*23+rng.uniform(-4,4);r=rng.randint(12,16)
     col=(rng.randint(49,83),rng.randint(56,81),rng.randint(90,127),255)
     d.ellipse((x-r,y-r,x+r,y+r),fill=col);hd.ellipse((x-r,y-r,x+r,y+r),fill=185)
     d.ellipse((x-r*.43,y-r*.48,x+r*.23,y+r*.17),fill=tuple(min(255,c+18) for c in col[:3])+(255,))
 a=np.array(im);mask=a[:,:,3]>0; inds=distance_transform_edt(~mask,return_distances=False,return_indices=True);a[:,:,:3]=a[inds[0],inds[1],:3]
 # fine diffuse leaf variation
 noise=np.random.default_rng(42).normal(0,2,(1024,1024,1));a[:,:,:3]=np.clip(a[:,:,:3].astype(float)+noise,0,255)
 im=Image.fromarray(a);im.save(p/'re-001_vine_v1_f.png',optimize=True)
 hh=gaussian_filter(np.asarray(h).astype(float)/255,.9);normal(hh,4).save(p/'re-001_vine_v1_n.png',optimize=True)
 uv={'origin':'top-left','cards':[{'name':name,'uv':[i%2*.5,i//2*.5,i%2*.5+.5,i//2*.5+.5]} for i,name in enumerate(['dense','loose','tendril','grapes'])]}
 (p/'re-001_vine_v1.json').write_text(json.dumps(uv,indent=2))
 bg=Image.new('RGB',(1024,1024),(197,197,186));bg.paste(im,mask=im.getchannel('A'));bg.resize((768,768)).save(v/'preview.jpg',quality=90)
if __name__=='__main__':vine()
