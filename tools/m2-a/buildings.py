from new_models import *
def gable(m,w,d,eave,peak,roofmat=1,wallmat=0,wallcol=(1,1,1),roofcol=(1,1,1),over=.22):
 a=w/2;b=d/2;z=b+over;x=a+over
 # gables front/back? ridge along X, gables on ends
 m.face([(a,eave,-b),(a,eave,b),(a,peak,0)][::-1],wallmat,wallcol)
 m.face([(-a,eave,b),(-a,eave,-b),(-a,peak,0)][::-1],wallmat,wallcol)
 for s in [-1,1]:
  pp=[(-x,eave,s*z),(x,eave,s*z),(x,peak,0),(-x,peak,0)]
  if s<0:pp=pp[::-1]
  uv=[(p[0]/2, math.hypot(p[2],peak-p[1])/2) for p in pp]
  m.face(pp,roofmat,roofcol,uv)
  q=[(a,b-.14,c) for a,b,c in pp]
  for k in range(4):j=(k+1)%4;m.face([pp[j],pp[k],q[k],q[j]],roofmat,roofcol,[(0,0),(1,0),(1,.1),(0,.1)])
def frontrect(m,x,y,z,w,h,col,side=1,material=0):
 p=[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y+h,z),(x-w/2,y+h,z)]
 if side<0:p=p[::-1]
 m.face(p,material,col)
def window(m,x,y,z,w,h,lod,side=1,shutters=True):
 # recessed blue-gray panes framed by cream stone and muted sage-green.
 gg=(.10,.17,.19);frame=(.64,.63,.54);green=(.23,.36,.25)
 if lod==0:
  m.box(x,y-.07,z,w+.15,h+.14,.12,c=frame)
  frontrect(m,x,y,z+side*.065,w,h,gg,side)
  for off in [-w*.49,0,w*.49]:m.box(x+off,y,z+side*.076,.043,h,.045,c=(.78,.74,.62))
  for off in [0,h*.5,h-.05]:m.box(x,y+off,z+side*.076,w,.045,.045,c=(.78,.74,.62))
  if shutters:
   for s in [-1,1]:
    xx=x+s*(w*.76);m.box(xx,y,z+side*.055,w*.47,h,.075,c=green)
    for k in range(5):frontrect(m,xx,y+.075+k*(h-.15)/5,z+side*.095,w*.41,.022,(.13,.23,.15),side)
  m.box(x,y-.11,z+side*.1,w+.17,.10,.26,c=frame)
 elif lod==1:
  frontrect(m,x,y-.045,z,w+.13,h+.09,frame,side);frontrect(m,x,y,z+side*.016,w,h,gg,side)
  frontrect(m,x,y,z+side*.022,.045,h,frame,side);frontrect(m,x,y+h*.51,z+side*.022,w,.045,frame,side)
  if shutters:
   for s in [-1,1]:frontrect(m,x+s*w*.73,y,z+side*.02,w*.44,h,green,side)
 else:
  frontrect(m,x,y,z,w,h,gg,side)
def winery(var,lod):
 m=Mesh([mat('warm plaster and facade details',tex=ext('HA-014','ha-014_smooth_v1')),mat('slate',tex=ext('RE-005','re-005_slate_v1','rebenland'))])
 w=15.56;d=8.56;e=6.9;h=9.9
 cream=(.99,.89,.73);m.box(0,0,0,w,e,d,c=cream);gable(m,w,d,e,h,wallcol=cream)
 for side in [-1,1]:
  z=side*(d/2+.011)
  for y in [1.05,4.0]:
   for x in [-5.7,-2.85,0,2.85,5.7]:
    if side==1 and y==1.05 and x==0:continue
    window(m,x,y,z,1.05,1.72,lod,side)
  if lod<2:
   m.box(0,.01,side*d/2,w,.36,.10,c=(.56,.54,.48))
   m.box(0,3.38,side*d/2,w,.10,.14,c=(.78,.72,.59))
 # Two windows on each gable end.
 for side in [-1,1]:
  x=side*(w/2+.015)
  for yy in [1.2,4.0]:
   for zz in [-1.6,1.6]:
    def face_end(z0,y0,ww,hh,col,off):
     pp=[(x+side*off,y0,z0-ww/2),(x+side*off,y0,z0+ww/2),(x+side*off,y0+hh,z0+ww/2),(x+side*off,y0+hh,z0-ww/2)]
     if side>0:pp=pp[::-1]
     m.face(pp,0,col)
    if lod<2:face_end(zz,yy-.05,1.15,1.55,(.65,.63,.54),0)
    face_end(zz,yy,.92,1.4,(.13,.19,.20),.015)
    if lod<2:
     face_end(zz,yy,.04,1.4,(.7,.67,.55),.022)
     for ss in [-1,1]:face_end(zz+ss*.72,yy,.4,1.4,(.23,.36,.25),.025)
 # centered stone portal
 z=d/2+.02
 if lod==0:
  m.box(0,0,z,1.85,2.62,.24,c=(.66,.61,.49))
  m.box(0,.04,z+.14,1.52,2.35,.04,c=(.25,.17,.10))
  for k in range(4):frontrect(m,-.55+k*.36,.12,z+.166,.021,2.18,(.12,.08,.05))
  m.box(0,2.58,z+.08,2.05,.14,.29,c=(.64,.61,.52))
 else:frontrect(m,0,0,z+.04,1.7,2.5,(.22,.15,.10))
 m.box(5.1,8.35,0,.68,1.65,.62,c=(.73,.65,.52)); 
 if lod<2:m.box(5.1,9.87,0,.84,.13,.8,c=(.47,.40,.34))
 return fit(m,(16,10,9))
def arched_door(m,x,y,z,width,height,lod,col=(.21,.13,.075)):
 r=width/2;spring=y+height-r;N=[14,8,6][lod]
 for k in range(N):
  a=k*math.pi/N;b=(k+1)*math.pi/N
  p=(x+r*math.cos(a),spring+r*math.sin(a),z);q=(x+r*math.cos(b),spring+r*math.sin(b),z)
  m.face([(x,spring,z),p,q],0,col)
  if lod<2:
   R=r+.22 ;A=(x+R*math.cos(a+.009),spring+R*math.sin(a+.009),z+.025);B=(x+R*math.cos(b-.009),spring+R*math.sin(b-.009),z+.025)
   m.face([p,A,B,q],0,(.94,.88,.77))
 frontrect(m,x,y,z,width,spring-y,col)
 for side in [-1,1]:frontrect(m,x+side*(r+.10),y,z+.035,.21,spring-y,(.94,.88,.77))
 if lod==0:
  for k in range(8):frontrect(m,x-width*.44+k*width*.125,y+.04,z+.01,.025,spring-y-.05,(.10,.065,.035))
  frontrect(m,x,y+.9,z+.015,width,.09,(.12,.08,.045))
def barn(var,lod):
 m=Mesh([mat('rubble stone and tinted details',tex=ext('HA-022','ha-022_rubble_v1')),mat('slate',tex=ext('RE-005','re-005_slate_v1','rebenland'))])
 w=13.56;d=8.56;e=4.8;h=8
 m.box(0,0,0,w,e,d,c=(.96,.94,.87));gable(m,w,d,e,h,wallcol=(.96,.94,.87))
 arched_door(m,0,0,d/2+.02,3.7,4.2,lod)
 for x in [-4.7,4.7]:window(m,x,2.0,d/2+.015,.8,1.15,lod,shutters=False)
 for x in [-4.7,0,4.7]:window(m,x,2,-d/2-.015,.7,.9,lod,side=-1,shutters=False)
 if lod<2:
  for x in [-5.8,5.8]:m.box(x,.02,d/2+.01,.25,4.65,.16,c=(.91,.87,.79))
 # Avoid stone joints on wooden doors and glazing: map tinted detail to
 # a tiny neutral stone sample while keeping the main rubble on metre UVs.
 arr=np.array(m.data[0]);sel=(arr[:,8]<.7)&(abs(arr[:,2])>4.27);arr[sel,6]=.31+arr[sel,0]*.00015;arr[sel,7]=.34+arr[sel,1]*.00015;m.data[0]=arr.tolist()
 return fit(m,(14,8,9))
if __name__=='__main__':
 if sys.argv[1]=='RE-006':build_model('RE-006','winery',[''],[3000,800,120],winery)
 if sys.argv[1]=='RE-007':build_model('RE-007','barn',[''],[1800,500,80],barn)
