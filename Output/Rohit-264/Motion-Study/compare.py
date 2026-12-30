from export import *
from PIL import Image,ImageFont,ImageDraw
import time
comp=root/'Rohit-Motion-Before-After.mp4'
def label(d,x,y,txt,sz,col,al='lm',face='segoeuib.ttf'):
 f=ImageFont.truetype(str(Path('C:/Windows/Fonts')/face),sz)
 d.text((x,y),txt,col,font=f,anchor=al)
def canvas(i,part):
 base=Image.new('RGB',(1152,1160),'#071523')
 d=ImageDraw.Draw(base)
 ivory='#fff9ee';gold='#ffd843';blue='#a3b6c6'
 for x,txt,col in [(24,'Before',blue),(588,'After',gold)]:
  label(d,x,41,txt,39,col)
  d.rectangle((x,80,x+539,83),fill=col)
 label(d,24,1094,f'0{i+1}   /   04',30,blue)
 label(d,205,1092,['The catch','Gully cricket','Training fees','Eden Gardens'][i],35,ivory)
 label(d,1127,1093,'%05.2f s'%(N[part]*1001/30000),31,blue,'rm','segoeui.ttf')
 for k in range(4):
  a=24+k*278
  d.rectangle((a,1140,a+269,1145),fill=gold if k<i else '#254055')
 return np.ascontiguousarray(np.asarray(base)[:,:,::-1])
def read(p):
 return sp.Popen([ff,'-nostdin','-v','error','-threads','2','-i',str(p),'-an','-filter_threads','2','-vf','scale=540:960:flags=area:in_color_matrix=bt709,format=bgr24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
proc=sp.Popen([ff,'-nostdin','-y','-v','error','-f','rawvideo','-s','1152x1160','-pix_fmt','bgr24','-r','30000/1001','-i','-','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','16','-threads','4','-preset','veryfast','-g','30','-movflags','+faststart',str(comp)],stdin=sp.PIPE)
for i,k in enumerate([1,3,5,7]):
 src1=read(root/f'base{k}.mp4');src2=read(root/f'gfx{k}.mp4')
 a,b=N[k:k+2];fr=canvas(i,k)
 for j in range(b-a):
  for x,p in [(24,src1),(588,src2)]:
   fr[84:1044,x:x+540]=np.frombuffer(p.stdout.read(540*960*3),'uint8').reshape(960,540,3)
  xx=24+278*i
  fr[1140:1146,xx:xx+round((j+1)/(b-a)*270)]=[67,216,255]
  proc.stdin.write(memoryview(fr))
 assert src1.wait()==src2.wait()==0
proc.stdin.close();assert proc.wait()==0
sp.run([ff,'-v','error','-xerror','-i',str(comp),'-f','null','-'],check=True)
assert len(hashes(comp)[1])==293
m=cv.VideoCapture(str(comp))
m.set(1,82);ok,p=m.read();assert ok
cv.imwrite(str(root/'versus.jpg'),cv.resize(p,(576,580),interpolation=cv.INTER_AREA))
m.release()
sheet('7',[563,579,584,588])
print('Checked comparison',comp.stat().st_size)

