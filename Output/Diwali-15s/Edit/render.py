"""Personal Editor • Diwali 15s. Run with py -3.11 render.py <ffmpeg path> [test|render|full]."""
import sys,subprocess as sp,math,functools,os,time,json
from pathlib import Path
import cv2 as cv,numpy as np
from PIL import Image,ImageDraw,ImageFont
from cues import lines,subtitles,transcript,source
cv.setNumThreads(3)
W,H=1080,1920
home=Path(__file__).resolve().parent
out=home.parent
root=Path(os.environ.get('REEL_ROOT',out.parents[1]))
raw=root/'Raw Footage'/'Reel 1.mp4'
tmp=Path(os.environ.get('REEL_TEMP',root/'Review15'));tmp.mkdir(exist_ok=True)
ff=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'render'
fontpath=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
YELLOW=(41,199,255); WHITE=(250,253,255)
def sat(p):return min(max(0.,p),1.)
def ease(p):return 1-(1-sat(p))**3
def sm(p):return sat(p)**2*(3-2*sat(p))
def camera(i):
 # Magnification, optical pivot and cant, with a short pull back on each key phrase.
 if i<38:
  k=sm((i-11)/13)
  return 1.282-.262*k+.02*(1-ease(i/5)),214+80*k,665,-1.15+1.1*k
 if i<97:return 1.15+.032*sm((i-38)/58),628,637,.3
 if i<180:
  k=sm((i-119)/18)
  return 1.21-.20*k,200,537,-.8+.8*k
 if i<253:
  k=sm((i-208)/18)
  return 1.23-.19*k,183,580,-1.05+1.05*k
 if i<299:return 1.13-.022*sm((i-253)/45),648,710,.25
 if i<358:return 1,540,960,0
 k=sm((i-393)/21)
 return 1.19-.18*k,251,590,.9-.9*k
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
 box=im.getbbox();im=im.crop(box)
 h=round(im.height*w/im.width*(1 if caption else 1.075))
 return cv.resize(np.asarray(im),(w,h),interpolation=cv.INTER_AREA if w<=im.width else cv.INTER_CUBIC)
def over(img,mask,x,y,colour,opacity=1):
 h,w=mask.shape
 l,t,r,b=max(x,0),max(y,0),min(W,x+w),min(H,y+h)
 if l>=r or t>=b or opacity<=0:return
 a=mask[t-y:b-y,l-x:r-x].astype('float32')*(opacity/255)
 region=img[t:b,l:r]
 if region.shape[-1]==4:
  rem=region[:,:,3].astype('float32')*((1.-a)/255)
  total=a+rem
  region[:,:,:3]=((rem[:,:,None]*region[:,:,:3]+a[:,:,None]*np.array(colour,np.float32))/np.maximum(total[:,:,None],.000001)).clip(0,255).astype(np.uint8)
  region[:,:,3]=np.rint(total*255).clip(0,255).astype(np.uint8)
 else:
  for j,c in enumerate(colour):
   f=region[:,:,j]
   f[:]=(f*(1-a)+a*c+.5).astype('uint8')
def blur(mask,sigma):
 h,w=mask.shape
 if sigma>5:
  z=4 if sigma<13 else 6
  a=cv.resize(mask,(max(1,w//z),max(1,h//z)),interpolation=cv.INTER_AREA)
  return cv.resize(cv.GaussianBlur(a,(0,0),sigma/z),(w,h))
 return cv.GaussianBlur(mask,(0,0),sigma)
def write_ink(img,mask,x,y,gold,opacity,cutout=None):
 if cutout is not None:
  l,t,r,b=max(0,x),max(0,y),min(W,x+mask.shape[1]),min(H,y+mask.shape[0])
  if l<r and t<b:
   mask=mask.copy();u=mask[t-y:b-y,l-x:r-x]
   u[:]=cv.multiply(u,cutout[t:b,l:r],scale=1/255)
 over(img,blur(mask,17),x+2,y+9,(9,6,3),opacity*.8)
 over(img,blur(mask,4.),x+1,y+5,(9,6,4),opacity*.74)
 if gold:
  over(img,blur(mask,25),x,y+3,(9,144,255),opacity*.47)
  over(img,blur(mask,9),x,y,(14,176,255),opacity*.27)
 over(img,mask,x,y,YELLOW if gold else WHITE,opacity)
def title(img,i,cue,matte):
 a,b,s,x,y,w,slope,c,dr,dur,z=cue
 p=sat((i-a+.5)/dur); q=(1-p)**3
 zoom,cx,cy,rot=camera(i)
 near=z=='N';far=z=='B'
 # Different parallax on the distant wall and the foreground planes.
 depth=.34 if far else (.91 if near else .62)
 scale=1+depth*(zoom-1.)
 x=(x-350)*scale+350+((zoom-1)*(-22 if far else 27));y=(y-684)*scale+684
 ink=glyph(s,w);h=ink.shape[0]
 stretch=scale*(1+q*(.66 if near else .28))
 travel=(.46*w+110 if near else .25*w+63)*q
 x+=(-travel if dr=='left' else travel if dr=='right' else -w*q*.16)
 y+=q*(149 if dr=='down' else (50 if near else -12))
 ww,hh=stretch*w,stretch*h
 # Project a planar word from a slightly skewed angle.
 slope+=q*(-.105 if dr=='left' else .083)
 delta=ww*slope
 skew=(.055+.16*q) if near else (.032+.093*q)
 skew*=1 if slope<0 else -1
 pts=np.float32([[x,y+max(0,-delta)],[x+ww,y+max(0,delta)+hh*skew*.5],
                 [x+ww+hh*.024,y+max(0,delta)+hh*(1-skew*.5)],
                 [x+hh*.024,y+max(0,-delta)+hh]])
 l,t=np.floor(pts.min(0)-57).astype(int);r,bm=np.ceil(pts.max(0)+58).astype(int)
 l=max(-75,l);r=min(r,W+75);t=max(-75,t);bm=min(H+75,bm)
 if l>=r or t>=bm:return
 mat=cv.getPerspectiveTransform(np.float32([[0,0],[w-1,0],[w-1,h-1],[0,h-1]]),pts-np.float32([l,t]))
 mask=cv.warpPerspective(ink,mat,(int(r-l),int(bm-t)),flags=cv.INTER_LINEAR)
 if q>.009:
  sigma=max(.28,(1.-p)**2*10)
  dx=int(q*(29 if near else 19))
  if dx>2:
   kernel=np.ones((dx,1) if dr=='down' else (1,dx),np.float32)/dx
   mask=cv.filter2D(mask,-1,kernel)
  mask=blur(mask,sigma)
 write_ink(img,mask,l,t,c=='gold',ease(p*2.2),matte if far else None)
def supporting(img,i):
 for a,b,parts in subtitles:
  if not a<=i<=b:continue
  words=' '.join(s for f,s in parts if f<=i)
  if not words:continue
  f=ImageFont.truetype(str(fontpath/'segoeuib.ttf'),76)
  w=min(round(f.getlength(words)-len(words)*2.5),842)
  mask=glyph(words,w,True)
  upper=sm((i-a+1)/4)
  mask=cv.copyMakeBorder(mask,36,36,36,36,cv.BORDER_CONSTANT)
  x=(W-mask.shape[1])//2-24
  h=1415 if 299<=i<=357 else 1365
  y=h-mask.shape[0]//2+round(15*(1-upper))
  write_ink(img,mask,x,y,False,.34+.66*upper)
def grading_map():
 # Contrast and green spill correction are applied separately from the edge falloff.
 y,x=np.mgrid[:H:4,:W:4].astype('float32')
 center=np.exp(-((x-552)/475)**2-((y-686)/763)**2)
 lower=np.clip((y-780)/840,0,1)
 v=.773+.271*center-.15*lower-.09*((x-540)/540)**2
 v+=.028*np.exp(-((x-157)/340)**2-((y-501)/410)**2)
 return cv.resize(v,(W,H))[:,:,None].repeat(3,2)
shade=grading_map()
knots=[0,18,46,82,130,173,220,255]
lut=np.array([np.interp(np.arange(256),knots,v) for v in ([3,12,36,77,134,177,223,251],[2,10,33,73,129,172,221,251],[3,13,41,88,144,185,232,255])]).T.astype('uint8').reshape(256,1,3)
def grade(frame):
 frame=cv.LUT(frame,lut)
 frame=cv.multiply(frame,shade,dtype=cv.CV_8U)
 return frame
def speaker_mask(plate):
 # Isolate the dark, contiguous hair crown within the upper face zone.
 s=cv.resize(plate,(360,640),interpolation=cv.INTER_AREA)
 l=cv.cvtColor(s,cv.COLOR_BGR2GRAY)
 skin=cv.cvtColor(s,cv.COLOR_BGR2YCrCb)
 m=np.zeros_like(l)
 window=l[55:211,75:326]
 cand=(window<44).astype('uint8')
 cand=cv.morphologyEx(cand,cv.MORPH_OPEN,np.ones((8,10),'uint8'))
 n,labels,stats,cent=cv.connectedComponentsWithStats(cand,8)
 cyc=[]
 for j in range(1,n):
  x,y,w,h,ar=stats[j]
  if w>=56 and h>=21 and ar>800 and cent[j][0]>63 and y>0:
   cyc.append((ar,j))
 if cyc:
  best=max(cyc)[1];m[55:211,75:326][labels==best]=255
  m=cv.dilate(m,np.ones((4,4),'uint8'))
  m=cv.GaussianBlur(m,(0,0),.97)
 return 255-cv.resize(m,(W,H))
def base(frame,i):
 if 299<=i<358:
  from lamp import shot
  return shot(i-299)
 z,x,y,r=camera(i)
 tr=cv.getRotationMatrix2D((x,y),r,z)
 plate=cv.warpAffine(frame,tr,(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT101)
 plate=grade(plate)
 if i<4:plate=cv.blur(plate,((4-i)*5+1,3))
 return plate
def compose(frame,i,sep=False):
 plate=base(frame,i)
 active=[x for x in lines if x[0]<=i<=x[1]]
 matte=speaker_mask(plate) if any(c[-1]=='B' for c in active) else None
 if sep:
  bg=np.zeros((H,W,4),np.uint8);fg=np.zeros_like(bg)
 else:bg=fg=plate
 for c in active:
  title(bg if c[-1]=='B' else fg,i,c,matte)
 supporting(fg,i)
 if sep:return plate,bg,fg
 return plate
def test(ids,name,cols,width=273):
 v=cv.VideoCapture(str(raw))
 h=round(width*16/9)
 sheet=np.full((math.ceil(len(ids)/cols)*(h+22),cols*width,3),18,np.uint8)
 n=0
 for j,i in enumerate(ids):
  if source(i)-n>50:v.set(1,source(i));n=source(i)
  while n<source(i):v.grab();n+=1
  ok,f=v.read();n+=1
  assert ok
  vis=compose(f,i)
  x,y=j%cols*width,j//cols*(h+22)
  cv.putText(sheet,'f%03d'%i,(x+2,y+16),cv.FONT_HERSHEY_SIMPLEX,.48,(220,220,220),1,cv.LINE_AA)
  sheet[y+22:y+22+h,x:x+width]=cv.resize(vis,(width,h),interpolation=cv.INTER_AREA)
 cv.imwrite(str(tmp/(name+'.jpg')),sheet,[1,94]);v.release()
if __name__=='__main__' and mode=='test':
 test([2,7,14,19,24,33,48,89,112,123,133,140,152,167,198,212,225,244,280,387,410,419,430,447],'proof',6,225)

def call(*args,**kwargs):
 return sp.Popen([ff,'-nostdin','-y','-v','error',*map(str,args)],**kwargs)
def writer(name,alpha=False):
 flags=['-c:v','prores_ks','-profile:v','4','-alpha_bits','16','-threads','3','-vendor','apl0'] if alpha else ['-c:v','libx264','-crf','13','-preset','veryfast','-threads','4','-movflags','+faststart','-g','30']
 fmt='yuva444p10le' if alpha else 'yuv420p'
 return call('-f','rawvideo','-pix_fmt','bgra' if alpha else 'bgr24','-video_size','1080x1920','-framerate','30','-i','pipe:0','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format='+fmt,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',*flags,home/name,stdin=sp.PIPE)
def render():
 dec=call('-threads',3,'-i',raw,'-an','-frames:v','459','-filter_threads',2,'-vf','scale=in_color_matrix=bt709:out_range=pc,format=bgr24','-f','rawvideo','pipe:1',stdout=sp.PIPE)
 outputs=[writer('Picture.mp4'),writer('Background.mov',True),writer('Foreground.mov',True)]
 t=time.time();k=0
 with (tmp/'progress.txt').open('w') as f:
  for i in range(450):
   while k<=source(i):
    frame=dec.stdout.read(W*H*3);k+=1
   assert len(frame)==W*H*3,(i,len(frame))
   frame=np.frombuffer(frame,np.uint8).reshape(H,W,3)
   pic=compose(frame,i,True)
   for encoder,img in zip(outputs,pic):
    encoder.stdin.write(memoryview(img))
   if i%20==0 or i==449:
    msg='frame %03d  %.1f s'%(i,time.time()-t);print(msg,file=f,flush=True);print(msg,flush=True)
  for enc in outputs:enc.stdin.close()
  assert all([enc.wait()==0 for enc in outputs])
  assert dec.wait()==0
if __name__=='__main__' and mode=='render': render()


