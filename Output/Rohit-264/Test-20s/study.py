from pathlib import Path
import os,sys
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,cv2 as cv, subprocess as sp, math, csv, json
cv.setNumThreads(2)
lab=Path(__file__).resolve().parent
work=lab.parents[2]
ff=sys.argv[1]
sr=48000
refs=sorted((work/'References'/'insta videos').glob('*.mp4'))
v3=lab.parent/'Camera-V3'/'How-he-Became-Hitman-of-Cricket-V3.mp4'
def pcm(p,sec=200):
 return np.frombuffer(sp.check_output([ff,'-loglevel','error','-i',str(p),'-t',str(sec),'-vn','-ac','2','-ar','48000','-f','f32le','-']),'<f4').reshape(-1,2).astype(float)
def db(x):return 10*np.log10(np.maximum(1e-11,x))
def study_audio(x,k):
 chans=[x.mean(1), (x[:,0]-x[:,1])*.5]
 print(k,'audio',len(x)/sr,db(np.mean(np.square(chans),axis=1)),flush=True)
 rows=[]
 win=1920;hop=240
 hz=np.fft.rfftfreq(win,1/sr)
 masks=[(hz>=a)&(hz<b) for a,b in [(25,125),(125,320),(320,1150),(1150,3900),(3900,9000),(9000,16000)]]
 for s in chans:
  parts=[]
  for start in range(0,len(s)-win,hop*100):
   frames=np.lib.stride_tricks.sliding_window_view(s[start:start+hop*100+win-1],win)[::hop]
   energy=abs(np.fft.rfft(frames*np.hanning(win),axis=1))**2*(2.666*2/win**2)
   parts.append(np.stack([np.sum(energy[:,mask],1) for mask in masks],1))
  rows.append(db(np.vstack(parts)))
 a=np.hstack(rows)
 np.save(lab/(k+'bands.npy'),a)
 return a
def proc(clip,k,limit):
 v=cv.VideoCapture(str(clip));fps=v.get(5);N=int(v.get(7))
 print(k,'fps',fps,N,'size',v.get(3),v.get(4),flush=True)
 au=study_audio(pcm(clip,limit/fps+.05),k)
 frame=[];prev=None; listshots=[];listfine=[]
 for i in range(min(N,limit)):
  ok,p=v.read();assert ok
  rgb=cv.resize(p,(324,576),interpolation=cv.INTER_AREA)
  if i%30==0:listshots.append((i,rgb))
  if i<216 and i%5==0:listfine.append((i,rgb))
  cur=cv.cvtColor(rgb,cv.COLOR_BGR2GRAY)
  hsv=cv.cvtColor(rgb,cv.COLOR_BGR2HSV)
  yellow=cv.inRange(hsv,(11,119,151),(38,255,255))
  if prev is None:prev=cur
  err=cv.absdiff(prev,cur).mean()
  sc=1.;dx=dy=quality=0.
  features=cv.goodFeaturesToTrack(prev,320,.009,7,blockSize=5)
  if features is not None:
   nj,good,loss=cv.calcOpticalFlowPyrLK(prev,cur,features,None,winSize=(19,19),maxLevel=3)
   select=(good[:,0]==1)&(loss[:,0]<29)
   if select.sum()>8:
    a=features[select].reshape(-1,2);b=nj[select].reshape(-1,2)
    m,valid=cv.estimateAffinePartial2D(a,b,method=cv.RANSAC,ransacReprojThreshold=1.7)
    if m is not None and valid.sum()>6:
     sc=np.linalg.norm(m[0,:2]);dx,dy=m@[162,240,1]-[162,240];quality=valid.mean()
  sl=au[round(i/fps*200):round((i+1)/fps*200)]
  if not len(sl):sl=au[-1:]
  frame.append([i,round(i/fps,4),sc,dx,dy,quality,err,cv.Laplacian(cur,cv.CV_32F).var(),yellow.mean()/255,*sl.max(0)])
  prev=cur
 v.release()
 ar=np.array(frame)
 np.save(lab/(k+'analysis.npy'),ar)
 head='Frame,Time,Scale ratio,Pan x,Pan y,Consensus,Difference,Edge detail,Gold,Low,Body,LowMid,UpperMid,Presence,High,SideLow,SideBody,SideLowMid,SideUpperMid,SidePresence,SideHigh'
 np.savetxt(lab/(k+'analysis.csv'),ar,delimiter=',',header=head,comments='',fmt='%.6f')
 print(k,'processed',len(frame),'cuts',np.where(ar[:,6]>30)[0][:55],flush=True)
 for name,items,n,w in [('sheet',listshots,8,112),('intro',listfine,9,117)]:
  h=round(w*16/9); img=np.zeros(((h+16)*math.ceil(len(items)/n),w*n,3),'uint8')
  for j,(i,mini) in enumerate(items):
   y=j//n*(h+16);xx=j%n*w
   img[y:y+h,xx:xx+w]=cv.resize(mini,(w,h),interpolation=cv.INTER_AREA)
   cv.putText(img,str(i),(xx+3,y+h+12),0,.39,(220,220,220))
  cv.imwrite(str(lab/(k+name+'.jpg')),img)
if __name__=='__main__':
 for clip,k,ll in [(refs[0],'br',9000),(refs[1],'ed',9000),(v3,'v3',599)]:
  proc(clip,k,ll)

