from pathlib import Path
import functools, math, subprocess, sys, wave
import numpy as np
import cv2 as cv
from PIL import Image, ImageDraw, ImageFont, ImageFilter

work=Path(sys.argv[1])
media=Path('Output/Reel 1 - Editing Media')
ff=sys.argv[2]
W,H=720,1280
COUNT=4291
WHITE=(255,255,255)
YELLOW=(255,197,46)
FONT=Path('C:/Windows/Fonts')
cv.setNumThreads(1)

# Times follow the spoken anchors. Each line has its own plane and cue.
hero=[
 (1.37,[(0,'Diwali',335,125,133,306,-.095,1),(0.46,'kyun',67,733,124,330,-.11,0),(.63,'manate',63,823,142,478,-.11,0),(1.06,'hain?',68,936,127,338,-.11,0)]),
 (8.51,[(7.43,'Ayodhya',76,799,144,555,-.11,1)]),
 (18.77,[(17.50,'roshni',432,171,103,218,.09,1),(18.08,'ka tyohaar',345,265,75,309,.09,0)]),
 (22.12,[(20.73,'Patakhe',68,786,151,552,-.12,1),(21.30,'kyun',347,933,94,242,.065,0),(21.49,'phodte hain?',189,1011,85,437,.065,0)]),
 (29.37,[(27.90,'Shuru hui',74,737,78,300,-.09,0),(28.59,'China se',68,810,151,512,-.09,1)]),
 (44.23,[(41.41,'Abdur',67,741,94,335,-.08,0),(41.68,'Razzaq',65,812,121,470,-.08,1),(43.34,'Vijayanagara',155,922,101,495,-.08,0)]),
 (49.16,[(47.38,'Mahanavami',73,809,122,573,-.07,1),(48.20,'ke parv par',100,904,77,440,-.07,0)]),
 (66.98,[(64.37,'Diwali',456,162,94,201,.08,0),(65,'nahi',494,241,84,160,.08,0),(65.62,'Mahanavami',67,814,144,589,-.11,1),(66.35,'ka utsav',169,975,74,354,-.1,0)]),
 (77.50,[(76.18,'Peshwayanchi',68,801,112,570,-.1,0),(76.72,'Bakhar',75,912,118,387,-.1,1)]),
 (82.13,[(80.50,'Mahadji',67,794,116,499,-.1,0),(81.39,'Shinde',72,913,126,478,-.1,1)]),
 (85.45,[(83.81,'Kota',79,809,149,343,-.1,1),(84.38,'ka ek raja',89,922,85,370,-.1,0)]),
 (94.69,[(92.69,'Daruchi',69,745,123,500,-.1,0),(93.51,'Lanka',69,850,155,496,-.1,1)]),
 (115.12,[(112.64,'Pune',69,778,147,535,-.115,1)]),
 (121.97,[(121.07,'Kolkata',72,811,136,550,-.105,1)]),
 (125.96,[(123.18,'Sivakasi',70,808,147,557,-.105,1)]),
 (136.55,[(135.22,'Comments',64,799,124,569,-.1,1),(135.61,'mein bataana',83,887,88,492,-.1,0)]),
 (143.00,[(142.07,'Happy',80,716,110,370,-.12,0),(142.51,'Diwali',78,809,151,500,-.12,1)])
]
inserts=[(10.28,12.04,'lamps'),(51.98,54.56,'record'),(85.45,88.18,'lamps'),(94.87,96.93,'display')]

def ease(t):
 return 1-(1-max(0,min(t,1)))**3

@functools.lru_cache(maxsize=350)
def glyph(text, size, width, family='ariblk.ttf', spacing=-.055):
 f=ImageFont.truetype(str(FONT/family),size)
 lengths=[f.getlength(c)+size*spacing for c in text]
 im=Image.new('L',(math.ceil(sum(lengths)+size*.4),size*2))
 draw=ImageDraw.Draw(im); x=size*.09
 for c,n in zip(text,lengths):
  draw.text((x,size*.9),c,font=f,fill=255,anchor='ls')
  x+=n
 box=im.getbbox()
 if not box:
  return np.zeros((1,1),np.uint8)
 im=im.crop(box)
 if im.width>width:
  im=im.resize((width,im.height),Image.Resampling.LANCZOS)
 return np.asarray(im)

def alpha_over(frame,x,y,mask,color,opacity=1):
 h,w=mask.shape
 left,top=max(0,x),max(0,y)
 right,bottom=min(W,x+w),min(H,y+h)
 if right<=left or bottom<=top:return
 a=mask[top-y:bottom-y,left-x:right-x].astype('float32')*(opacity/255)
 slab=frame[top:bottom,left:right]
 old=slab[:,:,3].astype('float32')/255
 remainder=old*(1-a)
 total=a+remainder
 slab[:,:,:3]=((slab[:,:,:3]*remainder[:,:,None]+np.asarray(color,dtype='float32')*a[:,:,None])/np.maximum(total[:,:,None],0.000001)).astype(np.uint8)
 slab[:,:,3]=np.round(total*255).astype(np.uint8)

def set_line(frame,mask,x,y,slant,color,opacity,glow=False,progress=1):
 h,w=mask.shape
 padding=25
 sx=12*(1-progress)
 rise=slant*w
 dst=np.float32([[padding+sx,padding+max(0,-rise)],[padding+w,padding+max(0,rise)+max(0,-rise) if rise>0 else padding],[padding+w,padding+h+rise+max(0,-rise)+8],[padding,padding+h+max(0,-rise)]])
 warped=cv.warpPerspective(mask,cv.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),dst),(w+padding*2,h+math.ceil(abs(rise))+padding*2),flags=cv.INTER_LINEAR)
 if progress<.8:
  warped=cv.GaussianBlur(warped,(0,0),.45+1.85*(1-progress))
 shadow=cv.GaussianBlur(warped,(0,0),13 if glow else 4)
 alpha_over(frame,x-padding,y-padding+5,shadow,(228,145,3) if glow else (6,5,4),opacity*(.62 if glow else .82))
 alpha_over(frame,x-padding,y-padding,warped,color,opacity)

@functools.lru_cache(maxsize=None)
def illustration(kind):
 yy,xx=np.mgrid[0:H,0:W]
 cx,cy=(360,630)
 glow=np.exp(-(((xx-cx)/300)**2+((yy-cy)/365)**2))
 rng=np.random.default_rng(40)
 grit=rng.normal(0,1.25,(H,W))
 base=np.stack([18+96*glow+grit,13+52*glow+grit,12+21*glow+grit],axis=2)
 im=Image.fromarray(base.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
 d.rounded_rectangle((54,222,666,1004),radius=4,outline=(145,98,55),width=2)
 d.line((83,263,637,263),fill=(128,88,51),width=1)
 d.line((83,956,637,956),fill=(128,88,51),width=1)
 if kind=='record':
  for k in range(19):
   y=404+k*23
   for x in range(150,550,32):
    n=int(rng.integers(4,30))
    d.line((x,y,x+n,y),fill=(146,100,52),width=2)
  d.arc((283,479,437,633),10,342,fill=YELLOW,width=3)
  d.line((424,618,494,699),fill=YELLOW,width=5)
  d.text((360,795),'Safarnama',font=ImageFont.truetype(str(FONT/'ariblk.ttf'),62),anchor='mt',fill=WHITE)
 elif kind=='lamps':
  for x,y,s in [(175,762,.67),(360,669,1.16),(546,762,.67)]:
   d.ellipse((x-65*s,y-11*s,x+65*s,y+45*s),fill=(61,30,15),outline=(199,116,48),width=3)
   d.arc((x-65*s,y-24*s,x+65*s,y+18*s),0,180,fill=(239,147,65),width=3)
   d.polygon([(x,y-91*s),(x+17*s,y-44*s),(x+12*s,y-23*s),(x,y-17*s),(x-13*s,y-27*s),(x-18*s,y-44*s)],fill=(255,178,44))
   d.ellipse((x-5*s,y-47*s,x+5*s,y-24*s),fill=(255,240,184))
 else:
  for k in range(44):
   x=int(rng.integers(112,608));y=int(rng.integers(326,662))
   r=int(rng.integers(1,4))
   d.ellipse((x-r,y-r,x+r,y+r),fill=(230,155,61))
  for x,top,width in [(136,692,115),(249,641,87),(331,577,58),(385,640,85),(467,690,118)]:
   d.rectangle((x,top,x+width,873),fill=(27,16,13),outline=(107,67,36))
   d.polygon([(x-11,top),(x+width*.5,top-73),(x+width+11,top)],fill=(30,19,15),outline=(127,83,46))
  for x in range(153,574,27):d.rectangle((x,818,x+3,827),fill=(218,135,54))
 return np.asarray(im)

def read_captions():
 result=[]
 for name in ('captions-first.tsv','captions-last.tsv'):
  for row in (work/name).read_text(encoding='utf-8-sig').splitlines():
   if not row.strip() or row.startswith('#'):continue
   a,b,s=row.split('\t',2)
   result.append((float(a),float(b),s))
 return result

def stamp(t):
 a=round(t*1000);h,a=divmod(a,3600000);m,a=divmod(a,60000);s,a=divmod(a,1000)
 return f'{h:02}:{m:02}:{s:02},{a:03}'

def render(captions,preview=False):
 preview_frames={0,12,23,36,47,322,350,615,641,706,863,1307,1464,1590,1978,2300,2449,2542,2796,2870,3648,3739,4075,4288}
 first,last,path=(int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]) if len(sys.argv)==6 else (0,COUNT,str(media/'Typography.mov'))
 cmd=[ff,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgba','-video_size',f'{W}x{H}','-framerate','30','-i','-','-vf','scale=1080:1920:flags=bicubic,format=yuva444p10le','-c:v','prores_ks','-profile:v','4444','-alpha_bits','16','-threads','6',path]
 enc=None if preview else subprocess.Popen(cmd,stdin=subprocess.PIPE)
 source=cv.VideoCapture('Raw Footage/Reel 1.mp4') if preview else None
 for i in sorted(preview_frames) if preview else range(first,last):
  t=i/30
  frame=np.zeros((H,W,4),np.uint8)
  for a,b,kind in inserts:
   if a<=t<b:
    plate=illustration(kind)
    zoom=1+.055*ease((t-a)/(b-a))
    frame[:,:,:3]=cv.warpAffine(plate,cv.getRotationMatrix2D((W/2,H/2),0,zoom),(W,H))
    frame[:,:,3]=round(255*min(ease((t-a)/.20),ease((b-t)/.17)))
  covered=False
  for end,lines in hero:
   start=lines[0][0]
   if not start<=t<end:continue
   covered=True
   for at,txt,x,y,size,width,slant,yellow in lines:
    if t<at:continue
    move=ease((t-at)/.28)
    exit_amount=ease((end-t)/.13)
    drift=ease((t-start)/1.1)
    depth=1 if size>110 else .47
    local_x=round(x+(1-drift)*34*depth*(1 if x<250 else -1)+(1-move)*15)
    local_y=round(y+(1-move)*31*depth-(1-exit_amount)*11)
    mask=glyph(txt,size,width)
    set_line(frame,mask,local_x,local_y,slant,YELLOW if yellow else WHITE,min(1,move*1.4)*exit_amount,bool(yellow),move)
  if not covered or 112.60<=t<115.12:
   for a,b,caption in captions:
    if a<=t<b:
     words=caption.split()
     parts=[caption]
     if len(words)>4 and glyph(caption,48,1200,'arialbd.ttf',-.025).shape[1]>557:
      cut=min(range(2,len(words)-1),key=lambda k:abs(len(' '.join(words[:k]))-len(' '.join(words[k:]))))
      parts=[' '.join(words[:cut]),' '.join(words[cut:])]
     for j,line in enumerate(parts):
      mask=glyph(line,48,557,'arialbd.ttf',-.025)
      set_line(frame,mask,(W-mask.shape[1])//2,978+j*53,0,WHITE,min(1,.55+ease((t-a)/.07)))
     break
  if preview:
   source.set(cv.CAP_PROP_POS_FRAMES,i)
   ok,src=source.read()
   if not ok:continue
   src=cv.resize(src,(W,H))
   a=frame[:,:,3,None].astype(np.float32)/255
   out=(src*(1-a)+frame[:,:,:3][:,:,::-1]*a).astype(np.uint8)
   cv.imwrite(str(work/f'check-{i:04}.jpg'),cv.resize(out,(216,384)))
  else:
   enc.stdin.write(frame.tobytes())
   if i%600==0:print(i,flush=True)
 if enc:
  enc.stdin.close()
  if enc.wait():raise RuntimeError('Typography encoding failed')

def effects():
 rng=np.random.default_rng(722)
 signal=np.zeros(math.ceil(COUNT/30*48000))
 for at,amp in [(.18,.022),(20.73,.021),(41.41,.014),(65.62,.013),(92.69,.015),(121.07,.013)]:
  n=12480
  phase=np.linspace(0,1,n)
  data=np.convolve(rng.normal(0,1,n),np.hanning(33)/16,'same')
  event=((data+.09*np.sin(phase*math.tau*(24-8*phase)))*np.sin(np.pi*phase)**2)*amp
  i=round(at*48000)
  signal[i:i+n]+=event
 with wave.open(str(media/'Accents.wav'),'wb') as out:
  out.setparams((2,2,48000,0,'NONE','not compressed'))
  out.writeframes(np.tile((signal*32767).astype('<i2')[:,None],(1,2)).tobytes())

if __name__=='__main__':
 captions=read_captions()
 if len(sys.argv)==3:
  (media/'Captions.srt').write_text(''.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{s}\n\n' for i,(a,b,s) in enumerate(captions,1)),encoding='utf-8-sig')
  effects()
 render(captions,'preview' in sys.argv)

