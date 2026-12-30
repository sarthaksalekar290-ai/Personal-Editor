import cv2 as cv,sys,numpy as np,subprocess as sp
from pathlib import Path
import re,base64,time
p=Path('Output/Diwali-15s/Diwali-15s.mp4')
doc=p.with_name('Diwali-Storyboard.html').read_text(encoding='utf8')
print('Storyboard:',doc.count('<article>'),doc.count('data:image/jpeg'),len(doc))
assert doc.count('<article>')==8 and doc.count('data:image/jpeg')==16 and 'setview(1)' in doc
for src in re.findall('base64,([A-Za-z0-9/+=]+)',doc):
 assert cv.imdecode(np.frombuffer(base64.b64decode(src),'uint8'),1).shape[:2]==(608,342)
v=cv.VideoCapture(str(p))
print('file',p.stat().st_size, 'width, height, fps, frames',[v.get(i) for i in [3,4,5,7]],flush=True)
assert [int(v.get(i)) for i in [3,4,5,7]]==[1080,1920,30,450]
check=[3,10,15,20,26,33,38,58,78,87,101,122,129,140,160,179,180,201,216,234,247,258,276,298,299,319,333,350,357,358,387,401,416,424,437,449]
sheet=np.full((6*343,6*182,3),19,'uint8')
edge=[i+j for i in [38,97,180,253,299,358,393] for j in [-2,-1,0,1,2]]
strip=np.full((7*274,5*145,3),15,'uint8')
levels=[];diffs=[];count=0;prev=None
while True:
 ok,fr=v.read()
 if not ok:break
 mini=cv.resize(fr,(182,324),interpolation=cv.INTER_AREA)
 levels.append(np.mean(mini))
 if prev is not None:diffs.append(np.mean(cv.absdiff(mini,prev)))
 prev=mini
 for indices,target,cols,w,h in [(check,sheet,6,182,324),(edge,strip,5,145,255)]:
  if count not in indices:continue
  j=indices.index(count);x=j%cols*w;y=j//cols*(h+19)
  target[y+19:y+19+h,x:x+w]=cv.resize(fr,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(target,str(count),(x+8,y+15),0,.47,(195,195,195),1,cv.LINE_AA)
 count+=1
v.release()
print('count',count,'luma range',min(levels),max(levels),'peak changes',np.argsort(diffs)[-12:]+1,'min change',min(diffs),flush=True)
assert count==450 and min(levels)>10
for name,img in [('qc',sheet),('edges',strip)]:cv.imwrite('Review15/'+name+'.jpg',img,[1,95])
sp.run([sys.argv[1],'-y','-loglevel','error','-i',str(p),'-ac','1','-ar','16000','Review15/listen.wav'],check=True)
print(Path('Review15/listen.wav').stat().st_size)
