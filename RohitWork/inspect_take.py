from pathlib import Path
import numpy as np, cv2 as cv,sys
cv.setNumThreads(2)
v=cv.VideoCapture(sys.argv[1])
n=int(v.get(7));fps=v.get(5)
small=[]
for i in range(n):
 ok,x=v.read()
 if not ok: print('stopped',i);break
 x=cv.resize(x,(320,180),interpolation=cv.INTER_AREA)
 small.append(x)
x=np.array(small);np.save('RohitWork/tiny',x)
d=np.abs(np.diff(x[:,::3,::3].astype('int16'),axis=0)).mean((1,2,3))
print('top cuts:',[(int(i+1),round((i+1)/fps,2),round(d[i],1)) for i in sorted(np.argsort(d)[-28:])])
ids=list(range(0,len(x),35))+[len(x)-1]
def sheet(src,ids,w,h,c,file):
 b=np.zeros(((h+20)*((len(ids)+c-1)//c),w*c,3),'uint8')
 for j,i in enumerate(ids):
  l=j%c*w;t=j//c*(h+20)
  b[t+20:t+20+h,l:l+w]=cv.resize(src[i],(w,h),interpolation=cv.INTER_AREA)
  cv.putText(b,'%d  %.2fs'%(i,i/fps),(l+4,t+15),0,.42,(255,255,255),1,cv.LINE_AA)
 cv.imwrite('RohitWork/'+file+'.jpg',b,[1,90])
sheet(x,ids,248,140,6,'raw')
