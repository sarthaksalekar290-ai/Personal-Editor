from pathlib import Path
import cv2 as cv, numpy as np, sys
cv.setNumThreads(2);work=Path(__file__).parent
def sheet(p,n,rows,cols,ww,name,aspect=.5625,f0=0):
 v=cv.VideoCapture(str(p));fps=v.get(5);total=v.get(7);print(p.name[:26],fps,total,v.get(3),v.get(4),flush=True)
 h=round(ww/aspect);out=np.zeros((rows*(h+19),cols*ww,3),'uint8')
 for j,fr in enumerate(n):
  if fr<0:fr=int(total*-fr)
  v.set(1,fr);ok,f=v.read()
  if not ok:continue
  y,x=j//cols*(h+19),j%cols*ww
  size=min(ww/f.shape[1],h/f.shape[0]);w,hh=round(size*f.shape[1]),round(size*f.shape[0])
  out[y+18:y+18+hh,x:x+w]=cv.resize(f,(w,hh),interpolation=cv.INTER_AREA)
  cv.putText(out,f'{fr} / {fr/fps:.2f}',(x+3,y+13),0,.43,(255,255,255),1,cv.LINE_AA)
 cv.imwrite(str(work/(name+'.jpg')),out,[1,93]);v.release()
if __name__=='__main__':
 sheet(Path('Output/Diwali-15s/Diwali-15s.mp4'),[8,22,34,61,114,137,165,212,243,281,308,334,372,410,445],3,5,221,'v1')
 for i,p in enumerate(sorted((Path.home()/'Downloads'/'motion Grafhics').glob('*.mp4'))):
  sheet(p,[0,16,32,58,-.34,-.67],1,6,200,'ref%d'%i,1.15)

