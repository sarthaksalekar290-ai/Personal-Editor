"""Hairline matte. Coordinates are in the camera original before reframing."""
import numpy as np,cv2 as cv
from pathlib import Path
home=Path(__file__).resolve().parent
root=home.parents[2]
scratch=root/'Review15'/'V2'
scratch.mkdir(exist_ok=True,parents=True)
raw=root/'Raw Footage'/'Reel 1.mp4'
spans=[(0,38),(97,180),(180,253),(393,450)]
def source(f):return f+(f>=180)*4+(f>=358)*5
def crown(image):
 # Seed a reference arc at the crossing of the light wall and the hair.
 crop=cv.GaussianBlur(image[:670],(7,7),2.0)
 b,g,r=cv.split(crop)
 dark=g[173:450,505:654]<61
 yy=np.argmax(dark,axis=0)+173
 yy=cv.medianBlur(yy.astype('uint16')[None,:],5).ravel()
 x=np.arange(505,654)
 coef=np.polyfit(x-570,yy,2)
 ymid=np.polyval(coef,0)
 steep=np.clip(coef[1],-.62,.62)
 x0=np.clip(570-steep*125,489,655)
 y0=ymid-(570-x0)**2*.0037
 u=np.arange(1060)
 r0=np.clip(.5*(coef[0]+.004),.00255,.00475)
 prior=y0+(u-x0)**2*r0
 prior[505:654]=yy
 prior[:505]+= (yy[0]-prior[505])*np.exp((u[:505]-505)/75)
 prior[654:]+= (yy[-1]-prior[653])*np.exp((653-u[654:])/75)
 prior+=np.maximum(0,abs(u-x0)-151)**2*.012
 # Search for the strongest local colour falloff normal to the silhouette.
 y=np.rint(prior).astype(int)[None,:]+np.arange(-53,54)[:,None]
 y=np.clip(y,12,652)
 a=crop.astype(np.float32)
 before=a[y-7,u,:];after=a[y+7,u,:]
 red=(before[:,:,2]-after[:,:,2])*1.15
 grn=(before[:,:,1]-after[:,:,1])*1.5
 val=np.maximum(red,grn)-np.abs(np.arange(-53,54)[:,None])*.43
 val-=np.clip(after[:,:,1]-41,0,80)
 val=cv.GaussianBlur(val,(9,5),1.8)
 loc=np.argmax(val,axis=0);edge=y[loc,u]
 fall=np.clip((val[loc,u]-2)/16,0,1)
 edge=prior+(edge-prior)*fall
 edge[505:654]=yy
 edge=cv.GaussianBlur(edge.astype(np.float32)[None,:],(17,1),3.4)[0]
 return edge,round(y0),round(x0)
def build():
 cv.setNumThreads(2)
 v=cv.VideoCapture(str(raw));data={};n=0
 sel=[2,12,23,35,101,109,118,123,130,141,155,173,185,195,205,220,235,246,397,405,412,423,437,448];sheet=np.zeros((6*160,4*282,3),np.uint8)
 for a,b in spans:
  for f in range(a,b):
   while n<source(f):v.grab();n+=1
   ok,im=v.read();n+=1;assert ok
   edge,y,x=crown(im);data[str(f)]=edge
   if f in sel:
    print(f,x,y,round(float(edge[505:654].min())),flush=True)
    pic=im[:670].copy();cv.polylines(pic,[np.stack((np.arange(len(edge)),edge),axis=1).astype('int32')],False,(70,170,252),4,cv.LINE_AA)
    j=sel.index(f);l=(j%4)*282;t=j//4*160
    sheet[t:t+158,l:l+281]=cv.resize(pic[130:605,65:908],(281,158),interpolation=cv.INTER_AREA);cv.putText(sheet,str(f),(l+4,t+19),0,.5,(255,255,255),1,cv.LINE_AA)
 v.release()
 for a,b in spans:
  orig=np.stack([data[str(f)] for f in range(a,b)])
  smooth=cv.GaussianBlur(orig,(3,5),.8)
  for j,f in enumerate(range(a,b)):data[str(f)]=orig[j]*.77+smooth[j]*.23
 np.savez_compressed(home/'Hairline.npz',**data)
 cv.imwrite(str(scratch/'edges-v2.jpg'),sheet,[1,94])
if __name__=='__main__':build()

