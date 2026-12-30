from plan import *
import numpy as np, cv2 as cv, math,functools,sys,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(3)
W,H=1080,1920
root=home.parents[2]
scratch=root/'RohitWork'
raw=next((root/'Raw Footage').glob('Rohit*.mp4'),None)
fontpath=Path('C:/Windows/Fonts')
def sat(p):return min(max(0.,p),1.)
def ease(p):return 1-(1-sat(p))**3
def sm(p):return sat(p)**2*(3-2*sat(p))
def source(i):return i
def camera(i):
 for a,b,z1,z2,x,y,start,end in keys:
  if a<=i<b:
   p=sm((i-start)/max(1,end-start))
   return z1+(z2-z1)*p,x,y,0
 return 1,540,960,0
keys=[
(0,79,1.19,1.018,404,135,5,26),(79,164,1.083,1.005,462,120,106,126),
(164,247,1.078,1.013,580,111,176,205),(327,407,1.045,1.117,605,567,329,403),
(407,497,1,1,540,520,410,475),(497,565,1.16,1.02,467,354,497,517),
(565,674,1.105,1.012,446,166,609,645),(674,695,1.105,1.015,612,273,674,692),
(848,912,1.133,1.012,451,237,858,885),(912,996,1.061,1.12,533,519,914,949),
(1118,1210,1.163,1.018,400,159,1136,1157),(1210,1340,1.019,1.075,421,208,1252,1326),
(1340,1398,1.12,1.005,607,116,1353,1378),(1398,1411,1.05,1.06,540,432,1398,1410),
(1606,1718,1.049,1.1,463,508,1640,1694)]
def matrix(i):
 z,x,y,r=camera(i)
 return cv.getRotationMatrix2D((x,y),r,z)
def maps():
 y,x=np.mgrid[0:H:4,0:W:4].astype('float32')
 light=1.035-.205*((x-516)/728)**2-.05*((y-611)/980)**2
 bottom=.44*np.exp(-((y-1380)/380)**2)+.17*np.clip((y-1380)/440,0,1)
 shadow=.33*np.exp(-((y-120)/222)**2)
 lum=light-bottom-shadow
 return cv.resize(lum,(W,H))[:,:,None].repeat(3,2)
shade=maps()
knots=[0,18,46,82,130,173,220,255]
lut=np.array([np.interp(np.arange(256),knots,v) for v in ([5,17,50,91,139,184,228,252],[3,13,39,76,123,166,214,250],[3,16,47,89,139,181,227,255])]).T.astype('uint8').reshape(256,1,3)
def grade(im):
 return cv.multiply(cv.LUT(im,lut),shade,dtype=cv.CV_8U)
def cam(im,i):
 z,x,y,r=camera(i)
 m=matrix(i)
 m[:,0]*=1080/608;m[:,1]*=1920/1080
 shot=cv.warpAffine(im,m,(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
 return grade(shot)
@functools.lru_cache(None)
def glyph(s,w,caption=False):
 size=222
 f=ImageFont.truetype(str(fontpath/('segoeuib.ttf' if caption else 'ariblk.ttf')),size)
 im=Image.new('L',(int(f.getlength(s)+2*size),int(size*1.9)))
 d=ImageDraw.Draw(im); x=40.
 for j,c in enumerate(s):
  d.text((x,255),c,font=f,anchor='ls',fill=255)
  kern=f.getlength(s[j:j+2])-f.getlength(s[j+1:j+2])-f.getlength(c)
  x+=f.getlength(c)+kern-size*(.036 if caption else .062)
 im=im.crop(im.getbbox())
 h=round(im.height*w/im.width*(1 if caption else 1.075))
 return cv.resize(np.asarray(im),(w,h),interpolation=cv.INTER_AREA if w<=im.width else cv.INTER_CUBIC)
def crown(im,i):
 # Camera A has a dark door to the left of the crown. Use the known arc to constrain edge search.
 front=i<164 or 497<=i<674 or 848<=i<912 or 1118<=i<1340 or i>=1606
 x0=470 if front else 552
 b,g,r=cv.split(cv.GaussianBlur(im[:305],(7,7),1.6))
 x=np.arange(608)
 win=np.arange(231,297) if front else np.arange(269,337)
 tests=g[50:190,win]<(42 if front else 76)
 y0=float(np.median(np.where(tests.any(0),tests.argmax(0)+50,137)))
 y0=np.clip(y0,77,155)
 dark=(g[int(y0)+61,:]<53).astype('uint8')
 if not front:
  u=np.where(dark[78:513])[0]+78
  if len(u)>80:x0=np.median(u)*1080/608
 else:
  u=np.where((r[int(y0)+61,:]<32)&(g[int(y0)+61,:]<35))[0]
  u=u[(u>260)&(u<471)]
  if len(u):x0=np.clip(np.percentile(u,93)-105,225,340)*1080/608
 c=x0*608/1080
 dx=abs(x-c)
 prior=y0+.0041*dx**2+.012*np.maximum(dx-92,0)**2
 y=np.clip(np.int32(prior[None,:])+np.arange(-38,39)[:,None],7,296)
 pix=np.float32(g)*.8+np.float32(r)*.48
 score=pix[y-4,x]-pix[y+4,x]-.56*abs(y-prior[None,:])-np.maximum(0,pix[y+4,x]-40)
 loc=cv.GaussianBlur(score,(7,5),1.2).argmax(0)
 quality=np.clip((score[loc,x]-1)/18,0,1)
 e=prior+(y[loc,x]-prior)*quality
 e=cv.GaussianBlur(np.float32(e)[None,:],(13,1),2)[0]
 return cv.resize(e[None,:],(W,1))[0]*(H/1080)
if __name__=='__main__':
 import time
 t=time.time()
 ff=sys.argv[1]
 p=sp.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','-','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-crf','14','-threads','5','-preset','veryfast','-movflags','+faststart','-g','30',str(home/'Presenter.mp4')],stdin=sp.PIPE)
 d=sp.Popen([ff,'-v','error','-threads','3','-i',str(raw),'-an','-filter_threads','2','-vf','crop=608:1080:656:0,scale=in_color_matrix=bt709:out_range=pc,format=bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
 heads=[]
 for i in range(N):
  im=np.frombuffer(d.stdout.read(608*1080*3),'uint8').reshape(1080,608,3)
  heads.append(crown(im,i))
  out=cam(im,i)
  p.stdin.write(memoryview(out))
  if i%100==0: print(i,round(time.time()-t,1),flush=True)
 p.stdin.close()
 assert d.wait()==p.wait()==0
 heads=np.array(heads)
 for a,b in zip(cuts,cuts[1:]):
  heads[a:b]=cv.GaussianBlur(heads[a:b],(3,5),.98)
 np.save(home/'Hairline.npy',np.int16(heads*4))
 print('Presenter and matte finished',round(time.time()-t,1),flush=True)
