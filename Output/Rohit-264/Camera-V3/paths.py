from inspectcuts import *
sys.path.insert(0,str(edit))
import camera as ref
import letters as art
import math
anchors={
# cut frame: original eye centre at cut (608x1080), lens magnification left/right,
#              end positions on either side of cut, transition duration in frames
164: ([277,345.5],[296,328.5],1.037,1.077,(506,628),(516,628),11,17),
674: ([279,344],[289,342.3],1.047,1.022,(505,616),(512,616),11,21),
912: ([274,348.5],[317.5,338.5],1.066,1.069,(517,621),(531,621),13,16),
1340:([270.5,347.8],[319,344.5],1.079,1.075,(516,624),(530,624),12,38),
1398:([331,345],[330,339],1.019,1.012,(589,609),(589,609),6,13),
407:([282,318.5],[293,325],1.083,1.064,(501,571),(502,572),8,1)}
spans_in=[(124,209),(372,408),(497,510),(589,695),(848,949),(1118,1163),(1298,1411),(1606,1651)]
change={i for c in anchors for i in range(c-anchors[c][-2],c+anchors[c][-1])}
landings=[(497,510,1.074,1.023,480,384,1),(589,645,1.036,1.012,467,406,1),(848,885,1.049,1.023,448,390,1),(1118,1162,1.058,1.044,461,366,1),(1606,1632,1.025,1.047,462,538,1)]
for a,b,*_ in landings:change.update(range(a,b))
def smooth(x):
 q=max(0,min(1,x));return q*q*q*(10-15*q+6*q*q)
def location(im,eye):
 x,y=map(int,eye)
 return im[y-62:y+64,x-118:x+118]
def build():
 # Follow the glasses on a short arc to avoid correcting the presenter's own gesture.
 v=cv.VideoCapture(str(raw));at=0;xx={}
 for i in sorted(change):
  if i-at>45:v.set(1,i);at=i
  while at<i:v.grab();at+=1
  ok,p=v.read();at+=1;assert ok
  p=p[:,656:1264].copy()
  if any(c-anchors[c][-2]<=i<c+anchors[c][-1] for c in anchors):
   xx[i]=cv.cvtColor(p,cv.COLOR_BGR2GRAY)
  cv.imwrite(str(d/f'raw{i}.png'),p,[cv.IMWRITE_PNG_COMPRESSION,1])
 v.release()
 track=np.zeros((1718,2),'float32')
 for c,(bef,aft,z1,z2,o,u,ld,rd) in anchors.items():
  for j,i0,l in [(0,c-1,ld),(1,c,rd)]:
   eye=(bef,aft)[j]
   win=np.zeros_like(xx[i0]);location(win,eye)[:]=255
   v0=cv.goodFeaturesToTrack(xx[i0],85,.008,7,mask=win,blockSize=5)
   v=v0.copy();last=i0
   for i in (range(c-1,c-ld-1,-1) if j==0 else range(c,c+rd)):
    if i!=i0:
     v,valid,err=cv.calcOpticalFlowPyrLK(xx[last],xx[i],v,None,winSize=(24,24),maxLevel=2)
     delta=(v-v0).reshape((-1,2));track[i]=np.median(delta[valid.ravel()>0],axis=0)
    last=i
   samples=track[c-ld:c] if not j else track[c:c+rd]
   print(c,j,'around cut',samples[-4:] if not j else samples[:4], 'extent',samples.min(0),samples.max(0))
 np.save(base/'optical.npy',track)
if __name__=='__main__':build()



