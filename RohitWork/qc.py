import sys
from pathlib import Path
sys.path.insert(0,'Output/Rohit-264/Edit')
from plan import *
import numpy as np,cv2 as cv,wave,subprocess as sp
d=Path('RohitWork')
path=next(home.parent.glob('How-*.mp4'))
v=cv.VideoCapture(str(path))
print([v.get(i) for i in [3,4,5,7]],flush=True)
assert v.get(7)==N and abs(v.get(5)-fps)<1e-4
small=[];diffs=[];prev=None
focus=sorted(set(cuts[:-1]+[a for name,a,b in gfx]+[b for name,a,b in gfx]+[52,115,119,135,197,450,761,822,831,961,1053,1241,1565,1717]))
for i in range(N):
 ok,im=v.read()
 assert ok
 shot=cv.resize(im,(198,352),interpolation=cv.INTER_AREA)
 if i:diffs.append([i,cv.absdiff(prev,shot).mean()])
 small.append(shot);prev=shot
 if i in [30,60,135,222,650,880,1059,1289,1548,1573,1717]:cv.imwrite(str(d/f'qa{i}.jpg'),cv.resize(im,(540,960),interpolation=cv.INTER_AREA),[1,94])
assert not v.read()[0]
v.release()
x=np.array(small);np.save(d/'phone.npy',x)
print('Range',x.mean((1,2,3)).min(),x.mean((1,2,3)).max())
print('Max differences',[(j,round(float(v),1)) for j,v in sorted(diffs,key=lambda x:-x[1])[:20]])
print('Adjacent identical frames',sum([v==0 for _,v in diffs]))
def sheet(name,ids,cols=7,w=180):
 h=round(w*16/9)
 out=np.zeros((((len(ids)+cols-1)//cols)*(h+18),cols*w,3),'uint8')
 for j,i in enumerate(ids):
  l=j%cols*w;y=j//cols*(h+18)
  out[y+18:y+18+h,l:l+w]=cv.resize(small[i],(w,h),interpolation=cv.INTER_AREA)
  cv.putText(out,f'{i}   {i/fps:.2f}',(l+3,y+14),0,.38,(240,240,240),1,cv.LINE_AA)
 cv.imwrite(str(d/(name+'.jpg')),out,[1,93])
for k in [0,1]:
 sheet('qc'+str(k),list(range(7+840*k,840*(1+k),24)) + ([1694,1716] if k else []),7,177)
for j in range(0,len(focus),14):
 ids=[i+k for i in focus[j:j+14] for k in [-2,-1,0,1,3] if i+k>=0 and i+k<N]
 sheet('joins'+str(j),ids,10,113)
print('verified',N)

