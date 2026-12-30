from pathlib import Path
import sys,cv2 as cv, numpy as np, base64, re,hashlib,subprocess as sp
cv.setNumThreads(2)
p=Path('Output/Diwali-V2/Diwali-V2.mp4');d=Path(__file__).parent
ids=[0,7,15,24,32,57,79,105,123,139,168,196,217,243,293,301,318,325,343,355,373,388,405,425,447]
seams=[j+k for j in [38,97,180,253,299,358,393] for k in [-2,-1,0,1,2]]
sheets=[(ids,5,220,'review'),(seams,5,132,'joints')]
arr=[]
for frames,cols,w,name in sheets:
 h=round(w*16/9);arr.append(np.full(((h+19)*(len(frames)//cols),w*cols,3),12,np.uint8))
v=cv.VideoCapture(str(p));assert [int(v.get(i)) for i in [3,4,5,7]]==[1080,1920,30,450]
last=None;diffs=[];av=[]
for i in range(450):
 ok,img=v.read();assert ok,i
 sm=cv.resize(img,(162,288),interpolation=cv.INTER_AREA)
 av.append(sm.mean())
 if last is not None:diffs.append(np.mean(cv.absdiff(sm,last)))
 last=sm
 for sheet,(frames,cols,w,name) in zip(arr,sheets):
  if i not in frames:continue
  h=round(w*16/9);j=frames.index(i);x=j%cols*w;y=j//cols*(h+19)
  sheet[y+19:y+19+h,x:x+w]=cv.resize(img,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(sheet,'%03d / %.2fs'%(i,i/30),(x+3,y+14),0,.4,(227,227,227),1,cv.LINE_AA)
 if i in [22,32,108,114,155,167,227,342,443]:
  cv.imwrite(str(d/f'check{i}.jpg'),cv.resize(img,(360,640),interpolation=cv.INTER_AREA),[1,97])
assert not v.read()[0]
print('full decode',len(av),'min/max',min(av),max(av),'max changes',np.argsort(diffs)[-12:]+1,'min change',min(diffs))
for sheet,(_,_,_,name) in zip(arr,sheets):cv.imwrite(str(d/(name+'.jpg')),sheet,[1,96])
print('MD unchanged',hashlib.sha256(Path('Editor.md').read_bytes()).hexdigest()=='32ca262a420849964eb9752ede85c2c880fdb5e5ec1c4b8b6fa0cc63d386717f')
page=(p.parent/'Diwali-V2-Storyboard.html').read_text(encoding='utf8')
assert page.count('<article>')==15 and page.count('data:image/jpeg;base64,')==30
blobs=re.findall('base64,([A-Za-z0-9/+=]+)',page)
assert len(set(blobs))==30
for entry in blobs:
 assert cv.imdecode(np.frombuffer(base64.b64decode(entry),'uint8'),1).shape==(576,324,3)
print('V1 and V2, 15 paired frames',flush=True)
ff=sys.argv[1]
def audio(f):return sp.check_output([ff,'-v','error','-i',str(f),'-vn','-ar','16000','-ac','1','-f','s16le','-'])
a=audio(p);b=audio('Output/Diwali-15s/Diwali-15s.mp4');print('Same decoded audio?',a==b,len(a),len(b))
print('Correlation',np.corrcoef(np.frombuffer(a,'int16'),np.frombuffer(b,'int16'))[0,1])

