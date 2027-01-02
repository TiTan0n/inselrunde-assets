from build import *
def write_maps(id,name,c,h,r):
 p,v=paths(id);Image.fromarray(np.uint8(np.clip(c,0,255)),'RGB').save(p/f'{id.lower()}_{name}_v1_f.png',optimize=True);normal(h,5).save(p/f'{id.lower()}_{name}_v1_n.png',optimize=True);Image.fromarray(np.uint8(np.clip(r,0,255)),'L').save(p/f'{id.lower()}_{name}_v1_r.png',optimize=True)
 Image.fromarray(np.uint8(np.clip(c,0,255)),'RGB').resize((768,768)).save(v/'preview.jpg',quality=90)
def slate():
 rng=np.random.default_rng(42);n=1024;y,x=np.mgrid[:n,:n];rows=12;cols=8
 row=(y*rows//n);yy=(y*rows/n)%1;xx=(x*cols/n+(row%2)*.5)%1;col=((x*cols/n+(row%2)*.5).astype(int))%cols
 tile=rng.uniform(-12,10,(rows,cols))[row,col]
 # layered slate: narrow staggered seams and crisp lower edges, mineral grain
 seam=np.minimum(xx,1-xx);edge=np.clip(seam/.028,0,1)*np.clip(yy/.055,0,1)
 noise=gaussian_filter(rng.normal(size=(n,n)),2,mode='wrap');noise/=noise.std()
 fine=gaussian_filter(rng.normal(size=(n,n)),.65,mode='wrap')
 c=np.array([87,93,96])[None,None,:]+(tile+noise*2.7+fine*3.4-(1-edge)*27)[...,None]
 h=.55*edge+.2*yy+noise*.025+fine*.01
 r=216+noise*2+tile*.1
 write_maps('RE-005','slate',c,h,r)
def wood():
 rng=np.random.default_rng(124);n=512;c=np.zeros((1024,1024,3));h=np.zeros((1024,1024));r=np.zeros((1024,1024));y,x=np.mgrid[:n,:n]
 for i in range(4):
  grain=gaussian_filter(rng.normal(size=(n,n)),(8,.8),mode='wrap');grain/=grain.std()
  detail=gaussian_filter(rng.normal(size=(n,n)),.8,mode='wrap');detail/=detail.std()
  if i==0:
   base=np.array([81,57,38]);u=(x*8/n)%1;edge=np.clip(np.minimum(u,1-u)/.035,0,1);variation=rng.uniform(-14,14,8)[x*8//n];height=.5*edge+.06*grain;val=variation+grain*5+detail*2-(1-edge)*24
  elif i==1:
   base=np.array([78,66,54]);row=y*12//n;u=(x*8/n+(row%2)*.5)%1;v=(y*12/n)%1;edge=np.clip(np.minimum(u,1-u)/.05,0,1)*np.clip(v/.07,0,1);variation=rng.uniform(-10,10,(12,8))[row,((x*8/n+(row%2)*.5).astype(int))%8];height=.5*edge+.25*v+.045*grain;val=variation+grain*4+detail*2-(1-edge)*22
  elif i==2:
   base=np.array([79,53,35]);height=.5+.09*grain+.015*detail;val=grain*8+detail*2
  else:
   base=np.array([163,122,75]);rr=np.hypot(x-256,y-256);rings=np.sin(rr*.22+np.sin(x/47)*.5+np.sin(y/36)*.4);height=.45+.075*rings+.02*detail;val=rings*10+grain*3+detail*2
  ox=i%2*n;oy=i//2*n;c[oy:oy+n,ox:ox+n]=base+val[...,None];h[oy:oy+n,ox:ox+n]=height;r[oy:oy+n,ox:ox+n]=218+grain*2
 write_maps('TA-003','wood',c,h,r)
 (paths('TA-003')[0]/'ta-003_wood_v1.json').write_text(json.dumps({'origin':'top-left','cards':[{'name':name,'uv':[i%2*.5,i//2*.5,i%2*.5+.5,i//2*.5+.5]} for i,name in enumerate(['boards','shingles','beams','endgrain'])]},indent=2))
if __name__=='__main__': {'RE-005':slate,'TA-003':wood}[sys.argv[1]]()
