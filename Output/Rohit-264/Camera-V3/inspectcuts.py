from pathlib import Path
import numpy as np,cv2 as cv,sys
cv.setNumThreads(3)
base=Path(__file__).resolve().parent
edit=base.parent/'Edit'
raw=next((base.parents[2]/'Raw Footage').glob('Rohit*mp4'))
src=next((base.parent/'Score-V2').glob('*V2.mp4'))
d=base.parents[2]/'RohitWork'/'Transitions';d.mkdir(exist_ok=True,parents=True)
cuts=[164,674,912,1340,1398]
cutsAll=[164,327,407,497,565,674,848,912,996,1118,1340,1398,1482,1606]
def get(src,ids,cut=False):
 v=cv.VideoCapture(str(src));at=0;data={}
 for i in sorted(set(ids)):
  if i-at>45:v.set(1,i);at=i
  while at<i:v.grab();at+=1
  ok,pic=v.read();assert ok;at=i+1
  if cut:pic=pic[:,656:1264].copy()
  data[i]=pic
 v.release()
 return data
def sheet(ims,ids,n,w,name,h=0,y=0):
 h=h or round(w*16/9)
 img=np.zeros(((h+19)*((len(ids)+n-1)//n),n*w,3),np.uint8)
 for j,i in enumerate(ids):
  p=ims[i];x=j%n*w;t=j//n*(h+19)
  z=cv.resize(p,(w,round(w*16/9)),interpolation=cv.INTER_AREA)
  img[t+19:t+19+h,x:x+w]=z[y:y+h]
  cv.putText(img,str(i),(x+6,t+15),0,.45,(233,233,233),1,cv.LINE_AA)
 cv.imwrite(str(base/(name+'.jpg')),img,[1,95])
if __name__=='__main__':
 ids=[c+i for c in cuts for i in (-10,-4,-1,0,3,10)]
 z=get(src,ids)
 sheet(z,ids,6,198,'switches',265,0)
 ids=[c+i for c in [164,407,674,912,1340,1398] for i in (-1,0)]
 r=get(raw,ids,True)
 sheet(r,ids,4,325,'anchor',299,5)
 for i in ids:cv.imwrite(str(d/('src%d.png'%i)),r[i])
 ids=[c+i for c in [327,407,497,589,848,1118,1606] for i in (-2,-1,0,3)]
 sheet(get(src,ids),ids,8,149,'other')
