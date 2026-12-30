from fx import meter
from pieces import *
import hashlib
target=lab/'Rohit-20s-Zoom-SFX-Test.mp4'
def export():
 sp.run([ff,'-nostdin','-y','-v','error','-i',str(lab/'picture.mp4'),'-i',str(lab/'testMix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-video_track_timescale','30000','-c:a','aac','-ar','48000','-b:a','256k','-t','20','-movflags','+faststart','-metadata','title=How he Became Hitman of Cricket | 20s Zoom & SFX Test','-metadata','artist=Sarthak Salekar',str(target)],check=True)
def pkt(p):
 lines=sp.check_output([ff,'-v','error','-i',str(p),'-map','0:v','-an','-c','copy','-f','framehash','-hash','sha256','-']).decode().splitlines()
 return {int(r.split(',')[2]):(int(r.split(',')[3]),r.split(',')[-1].strip()) for r in lines if r.startswith('0,')}
def checks():
 print('protected files',flush=True)
 for path in [work/'Editor.md',work/'system.md',v3,work/'Output'/v3.name]:
  print(path.name,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
 a=pkt(v3);b=pkt(target)
 print('Frame count',len(b),'all timestamps aligned',set(b)==set(range(0,599*1001,1001)),'file length',target.stat().st_size)
 assert len(b)==599 and set(b)==set(range(0,599*1001,1001))
 same=[k//1001 for k in b if a[k]==b[k]]
 art=[i for j,(u,v) in enumerate(zip(spans,spans[1:])) if j%2==1 for i in range(u,v)]
 print('identical graphic frames',len(same),len(art),set(art)==set(same),flush=True)
 assert set(art)<=set(same)
 out=sp.run([ff,'-nostdin','-hide_banner','-xerror','-nostats','-threads','4','-i',str(target),'-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
 print('\n'.join(s for s in out.splitlines() if 'Duration:' in s or 'Stream #0:' in s or 'frame=' in s))
 meter(target)
 x=pcm(lab/'testMix.wav',20);y=pcm(target,20)
 print('audio samples',len(x),len(y),'correlation AAC to mix',np.corrcoef(x[:,0],y[:,0])[0,1],flush=True)
 assert len(y)==len(x) and np.corrcoef(x[:,0],y[:,0])[0,1]>.992
 print('mix mono compatibility',np.corrcoef(y.T)[0,1],flush=True)
 video=cv.VideoCapture(str(target))
 a=cv.VideoCapture(str(v3));v2=[];v1=[]
 ids=[6,18,26,33,34,101,121,135,163,164,186,206,225,246,247,327,377,407,408,497,504,510,589,598]
 previous=None;err=[]
 for i in range(599):
  assert video.grab() and a.grab()
  if i in ids or i not in art:
   ok,q=video.retrieve();assert ok
   mini=cv.resize(q,(216,384),interpolation=cv.INTER_AREA)
   if previous is not None and i not in spans:
    err.append((float(cv.absdiff(mini,previous).mean()),i))
   previous=mini
   if i in ids:
    ok,r=a.retrieve();assert ok
    v2.append(mini);v1.append(cv.resize(r,(216,384),interpolation=cv.INTER_AREA))
  else:previous=None
 print('largest mean camera frame deltas',sorted(err,reverse=True)[:7])
 assert not video.grab()
 a.release();video.release()
 for j in range(2):
  grid=np.zeros((4*330,930,3),'uint8')
  for k in range(12):
   x=(k%3)*310;y=k//3*330;ii=j*12+k
   grid[y+22:y+289,x:x+300]=cv.resize(np.hstack((v1[ii],v2[ii])),(300,267),interpolation=cv.INTER_AREA)
   cv.putText(grid,str(ids[ii])+'   V3                 Test',(x+4,y+15),0,.45,(230,230,230))
  cv.imwrite(str(lab/('review%d.jpg'%j)),grid)
 print('playback verified',flush=True)
if __name__=='__main__':
 export()
 checks()

