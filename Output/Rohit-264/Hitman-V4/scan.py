import cv2 as cv,numpy as np,sys,hashlib,subprocess as sp,os
from pathlib import Path
p=Path(__file__).resolve().parent
root=p.parents[2]
video=next((root/'Raw Footage').glob('Rohit*.mp4')) if len(sys.argv)<3 else p/sys.argv[2]
raw=len(sys.argv)<3
key='raw' if raw else 'final'
cap=cv.VideoCapture(str(video));cv.setNumThreads(2)
print(video,cap.get(7),cap.get(5),cap.get(3),cap.get(4))
a=np.zeros((6*253,10*136,3),'uint8')
changes=[]
last=None
for i in range(1718):
 ok,b=cap.read()
 assert ok
 if raw:b=b[:,656:1264]
 z=cv.resize(b,(135,240),interpolation=cv.INTER_AREA)
 if last is not None:changes.append((float(cv.absdiff(last,z).mean()),i))
 last=z
 if i%30==8:
  j=i//30
  y=j//10*253;x=j%10*136;a[y:y+240,x:x+135]=z
  cv.putText(a,str(i),(x+3,y+252),0,.41,(245,245,245))
assert not cap.grab()
print('jumps',sorted(changes,reverse=True)[:18])
cv.imwrite(str(p/(key+'.jpg')),a,[1,93])
sp.run([sys.argv[1],'-nostdin','-y','-v','error','-i',str(video),'-vn','-ac','1','-ar','16000','-c:a','libmp3lame','-b:a','48k',str(p/(key+'.mp3'))],check=True)
print('all 1718 frames decoded',flush=True)
