import sys,subprocess as sp,math,base64,json
from pathlib import Path
import numpy as np, cv2 as cv
from PIL import Image,ImageDraw,ImageFont
root=Path('Output/Diwali-15s')
work=Path('Review15')
med=root/'Edit'
sys.path.insert(0,str(med))
from cues import lines,subtitles,source
import xml.etree.ElementTree as T
xml=T.parse(root/'Diwali-15s.fcpxml')
cuts=[int(i.get('offset').split('/')[0]) for i in xml.findall('.//spine/asset-clip')]+[450]
ff=str(next((Path.home()/'AppData/Local/uv/cache/archive-v0/EGyeqm1gwqcZD5RV/imageio_ffmpeg/binaries').glob('*.exe')))
def wave(clip):
 a=np.frombuffer(sp.check_output([ff,'-v','error','-i',str(med/clip),'-ac','1','-ar','48000','-f','s16le','-']),np.int16)
 assert len(a)==720000
 a=np.abs(a.astype('float32').reshape(900,-1)).max(1)
 return np.int32((a/max(a))**.67*100).tolist()
wavs=[wave(n) for n in ['Voice.wav','Accents.wav']]
gold=[m[2] for m in lines if m[8]=='gold']
layers=[[[a,b+1,s] for a,b,s,*z in lines if z[-1]=='B'],sorted([[a,b+1,s] for a,b,s,*z in lines if z[-1]!='B']+[[a,b+1,' '.join(t for f,t in spans)]for a,b,spans in subtitles])]
frames=[32,59,166,245,283,339,386,446]
labels=['Hook','Context','14 saal','Ayodhya','Janta','Diya','Return','Roshni']
actions=['Close se wide','Tight crop','Number reveal','Pullback','Hand gesture','Diya animation','Close-up','Final pullback']
if __name__=='__main__':
 cap=cv.VideoCapture(str(root/'Diwali-15s.mp4'))
 clips=[];still=[]
 for i in range(450):
  ok,f=cap.read();assert ok
  if i in frames:
   cv.imwrite(str(work/f'cut{i}.jpg'),cv.resize(f,(216,384),interpolation=cv.INTER_AREA),[1,95])
  if i%3==0:
   clips.append(cv.resize(f,(108,192),interpolation=cv.INTER_AREA))
 cap.release()
 sprite=np.vstack([np.hstack(clips[i:i+15]) for i in range(0,150,15)])
 for quality in [65,58,53,47,41,36]:
  result=cv.imencode('.webp',sprite,[cv.IMWRITE_WEBP_QUALITY,quality])[1]
  if len(result)<615000:break
 (work/'diwali-grid.webp').write_bytes(result.tobytes())
 data=dict(cuts=cuts,frames=frames,wavs=wavs,layers=layers,labels=labels,actions=actions,gold=gold)
 (work/'time-data.json').write_text(json.dumps(data,separators=(',',':')),encoding='utf8')
 print(cuts,quality,len(result),layers)

