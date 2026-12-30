from build_v3 import *
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
r=30000/1001
w,h=1152,1216
cuts=[164,674,912,1340]
def take(p):
 ids=[i for c in cuts for i in range(c-38,c+22)]
 v=cv.VideoCapture(str(p));out={}
 for c in cuts:
  v.set(1,c-38)
  for i in range(c-38,c+22):
   ok,pic=v.read();assert ok
   out[i]=cv.resize(pic,(540,960),interpolation=cv.INTER_AREA)
 v.release();return out
@lru_cache(None)
def font(size,b):return ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if b else 'segoeui.ttf'),size)
white='#fffaf2';muted='#becdd6';gold='#ffda47'
def screen(j,c,replay):
 im=Image.new('RGB',(w,h),'#07141e')
 pen=ImageDraw.Draw(im)
 def text(x,y,s,sz,color,b=True,pos='lm'):
  pen.text((x,y),s,font=font(sz,b),anchor=pos,fill=color)
 for x,txt,col in [(24,'V2',muted),(588,'V3',gold)]:
  text(x,54,txt,45,col)
  text(x+85,57,'Original' if x==24 else 'Smooth switch',33,white,False)
  pen.rectangle((x,104,x+539,107),fill=col)
 text(24,1130,'%02d  /  04'%(j+1),31,muted)
 text(218,1130,'00:%05.2f'%(c/r),35,white)
 text(w-25,1130,'0.5×    Replay' if replay else '1×    Normal speed',32,gold,True,'rm')
 return np.ascontiguousarray(np.asarray(im)[:,:,::-1])
def render():
 a=take(src);b=take(final)
 cmd=[ff,'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30000/1001','-i','-','-an','-filter_threads','2','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-threads','4','-crf','16','-g','30','-movflags','+faststart',str(base/'Rohit-Camera-V2-vs-V3.mp4')]
 proc=sp.Popen(cmd,stdin=sp.PIPE)
 for j,c in enumerate(cuts):
  for replay in [False,True]:
   bg=screen(j,c,replay)
   lo,hi=(-15,15) if replay else (-38,22)
   for t in range(lo,hi):
    i=c+t
    bg[108:1068,24:564]=a[i];bg[108:1068,588:1128]=b[i]
    bg[1180:1185,24:1128]=(65,53,40)
    end=24+int(1104*(t+1-lo)/(hi-lo))
    bg[1180:1185,24:end]=(71,218,255)
    x=24+round(1104*(-lo)/(hi-lo))
    bg[1174:1191,x-2:x+2]=(248,250,255)
    proc.stdin.write(memoryview(bg))
    if replay:proc.stdin.write(memoryview(bg))
 proc.stdin.close();assert proc.wait()==0
 vid=cv.VideoCapture(str(base/'Rohit-Camera-V2-vs-V3.mp4'));assert vid.get(7)==480
 vid.set(1,277);ok,p=vid.read();assert ok
 cv.imwrite(str(base/'vs.jpg'),cv.resize(p,(576,608),interpolation=cv.INTER_AREA));vid.release()
if __name__=='__main__':render()
