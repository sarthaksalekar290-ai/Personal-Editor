from matte import *
import math,functools,sys,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(2)
W,H=1080,1920
fontpath=Path("C:/Windows/Fonts")
def sat(p):return min(max(0.,p),1.)
def ease(p):return 1-(1-sat(p))**3
def sm(p):return sat(p)**2*(3-2*sat(p))
def camera(i):
 # Magnification, optical pivot and cant, with a short pull back on each key phrase.
 if i<38:
  k=sm((i-9)/17)
  return 1.282-.253*k+.02*(1-ease(i/5)),245+70*k,140,-1.15+1.1*k
 if i<97:return 1.15+.032*sm((i-38)/58),628,637,.3
 if i<180:
  k=sm((i-119)/19)
  return 1.225-.207*k,215,80,-.8+.8*k
 if i<253:
  k=sm((i-208)/18)
  return 1.235-.21*k,210,175,-1.05+1.05*k
 if i<299:return 1.13-.022*sm((i-253)/45),648,710,.25
 if i<358:return 1,540,960,0
 k=sm((i-393)/21)
 return 1.205-.18*k,240,185,.9-.9*k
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

