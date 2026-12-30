from renderframe import *
from soundtrack import meter,pcm
from pathlib import Path
import numpy as np,cv2 as cv,hashlib,json
v=Path(__file__).resolve().parent
film=v/'How-he-Became-Hitman-of-Cricket-V4.mp4'
approved=v/'Test-02.mp4'
if not approved.exists():approved=v.parent/'Motion-Study'/'Rohit-20s-Motion-Test-02.mp4'
parts=[(0,599,'opening.mp4'),(599,695,'p599.mp4'),(695,848,'g695.mp4'),(848,949,'p848.mp4'),(949,1118,'g949.mp4'),(1118,1411,'p1118.mp4'),(1411,1606,'g1411.mp4'),(1606,1718,'p1606.mp4')]
def packets(fn):
 read=sp.check_output([ff,'-v','error','-i',str(fn),'-an','-map','0:v:0','-c:v','copy','-f','framehash','-hash','sha256','-']).decode().splitlines()
 pts={int(a.split(',')[2]):a.split(',')[-1].strip() for a in read if a.startswith('0,')}
 return pts
def render():
 sp.run([ff,'-y','-v','error','-i',str(approved),'-map','0:v:0','-an','-c','copy','-video_track_timescale','30000',str(v/'opening.mp4')],check=True)
 lines=['ffconcat version 1.0'];code=head(approved)
 for a,b,n in parts:
  assert head(v/n)==code,n
  track=cv.VideoCapture(str(v/n));count=track.get(7);track.release()
  assert int(count)==b-a,(n,count)
  lines+=["file '"+n+"'","duration %.9f"%((b-a)*1001/30000)]
 (v/'assembly.txt').write_text('\n'.join(lines)+'\n')
 sp.run([ff,'-y','-v','error','-f','concat','-safe','0','-auto_convert','0','-i',str(v/'assembly.txt'),'-i',str(v/'Mix-V4.wav'),'-map','0:v','-map','1:a','-c:v','copy','-video_track_timescale','30000','-movflags','+faststart','-c:a','aac','-b:a','288k','-ar','48000','-metadata','title=How he Became Hitman of Cricket','-metadata','artist=Sarthak Salekar','-metadata','comment=Personal Editor • V4',str(film)],check=True)
 print(film,film.stat().st_size,flush=True)
def validation():
 a=packets(approved);b=packets(film)
 print('packets',len(a),len(b),len(set(b)^set(range(0,1718*1001,1001))),flush=True)
 assert len(a)==599 and set(b)==set(range(0,1718*1001,1001))
 assert all(b[i]==a[i] for i in a)
 msg=sp.run([ff,'-nostdin','-v','info','-nostats','-hide_banner','-xerror','-i',str(film),'-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
 print('\n'.join(l[:175] for l in msg.splitlines() if 'Duration:' in l or 'Stream #0:' in l or 'frame=' in l),flush=True)
 x=pcm(film);y=pcm(v/'Mix-V4.wav');print(x.shape,y.shape)
 assert len(x)==len(y)
 d={'picture_frames':len(b),'duration_seconds':1718*1001/30000,'fps':'30000/1001','opening_identical_packets':len(a),'sound_samples':len(x),'audio_correlation':float(np.corrcoef(x.mean(1),y.mean(1))[0,1]),'stereo_correlation':float(np.corrcoef(x.T)[0,1]),'AAC LUFS and dBTP':meter(film),'sha256':hashlib.sha256(film.read_bytes()).hexdigest()}
 print(d,flush=True)
 assert d['audio_correlation']>.99 and d['AAC LUFS and dBTP'][1]<-.5
 (v/'QC.json').write_text(json.dumps(d,indent=2))
if __name__=='__main__':
 render();validation()

