from curves import *
from renderframe import *
import letters as art,cv2 as cv,time,os
from pathlib import Path
v=Path(__file__).resolve().parent
root=v.parents[2]
raw=v/'Raw.mp4'
if not raw.exists():raw=next((root/'Raw Footage').glob('Rohit*.mp4'))
cv.setNumThreads(3)
def interp(i,seq):
 for (a,z0,s),(b,z1,_) in zip(seq,seq[1:]):
  if i<=b:
   k=clip((i-a)/(b-a))
   u=smooth(k) if s is None else lookup(s,k*(len(s)-1))
   return z0+(z1-z0)*u
 return seq[-1][1]
def view(i):
 if i<603:return original(i)
 if (663<=i<695) or (899<=i<928) or (1328<=i<1378) or (1392<=i<1411):return sm.view(i)
 if i<663:
  z=interp(i,[(602,1.059,None),(609,1.057,push),(630,1.243,reveal),(660,1.017,None)])
  m=transform(z,487,365-186*smooth((i-610)/21))
  w=smooth((i-650)/13)
  return (1-w)*m+w*sm.view(i)
 if i<899:
  z=interp(i,[(848,1.146,accent),(862,1.252,second),(894,1.024,None)])
  m=transform(z,480,245,-6*smooth((i-848)/16))
  w=smooth((i-886)/13)
  return (1-w)*m+w*sm.view(i)
 if i<949:
  z=interp(i,[(927,1.088,push),(948,1.195,None)])
  m=transform(z,556,387)
  w=smooth((i-927)/9)
  return w*m+(1-w)*sm.view(i)
 if i<1328:
  z=interp(i,[(1118,1.24,push),(1130,1.305,opening),(1164,1.024,None),(1194,1.04,None),(1209,1.097,None),(1220,1.091,push),(1243,1.257,reveal),(1277,1.018,None),(1300,1.034,None),(1328,1.074,None)])
  y=243+103*smooth((i-1160)/32)-178*smooth((i-1210)/32)
  m=transform(z,455,y,-9*smooth((i-1219)/28)*(1-smooth((i-1255)/23)))
  w=smooth((i-1313)/15)
  return (1-w)*m+w*sm.view(i)
 if i<1411:return sm.view(i)
 z=interp(i,[(1606,1.128,second),(1637,1.027,None),(1661,1.037,push),(1693,1.158,None),(1717,1.15,None)])
 return transform(z,465,425)
art.matrix=view
def compose(i,a,b):
 if i in range(663,695) or i in range(899,928) or i in range(1328,1411):im=sm.motion(i)
 else:
  m=view(i)
  v0=view(max(a,i-1));v1=view(min(b-1,i+1))
  vel=(v1-v0)/(1 if i in [a,b-1] else 2)
  travel=max(abs(vel[0,2]),abs(vel[0,0]*W+vel[0,2]),abs(vel[1,2]),abs(vel[1,1]*H+vel[1,2]))*.72
  n=1 if travel<3.4 else 3 if travel<10 else 5 if travel<24 else 9
  def project(q):
   p=m+vel*(.72*q/n);p[:,0]*=1080/608;p[:,1]*=1920/1080
   return cv.warpAffine(sm.images[i],p,(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
  im=project(0)
  for j,q in enumerate([x*sg for x in range(1,n//2+1) for sg in (-1,1)],2):
   cv.addWeighted(im,1-1/j,project(q),1/j,0,dst=im)
  if a in (848,1118,1606) and i-a<3:im=sm.directional(im,[10,6,3][i-a])
  im=sm.ref.grade(im)
 if any(aa<=i<bb for aa,bb,*args in art.background):
  lr=np.zeros((H,W,4),'uint8')
  art.back(lr,i);sm.combine(im,lr)
 lr=np.zeros((H,W,4),'uint8')
 art.front(lr,i);art.caption(lr,i);sm.combine(im,lr)
 return im
def shoot(a,b):
 start=time.time()
 p=sp.Popen([ff,'-v','error','-threads','3','-i',str(raw),'-an','-filter_threads','2','-vf',f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,crop=608:1080:656:0,scale=in_color_matrix=bt709:out_range=pc,format=bgr24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=sp.PIPE)
 out=writer(v/f'p{a}.mp4')
 for i in range(a,b):
  buf=p.stdout.read(608*1080*3)
  sm.images[i]=np.frombuffer(buf,'uint8').reshape(1080,608,3)
  if i in [671,672,673,909,910,911,1337,1338,1339]:continue
  for k in (range(i-3,i+1) if i in (674,912,1340) else [i]):
   im=compose(k,a,b)
   out.stdin.write(memoryview(im))
   if k-6 in sm.images:del sm.images[k-6]
   if k%50==0:print(k,round(time.time()-start,1),flush=True)
 out.stdin.close()
 sm.images.clear()
 assert not p.stdout.read() and p.wait()==0 and out.wait()==0
 print('done camera',a,b,time.time()-start,flush=True)
if __name__=='__main__':
 for a,b in [(599,695),(848,949),(1118,1411),(1606,1718)]:
  if len(sys.argv)<3 or str(a) in sys.argv[2:]:shoot(a,b)

