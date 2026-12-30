from pathlib import Path
import sys,subprocess as sp,time,hashlib
import cv2 as cv,numpy as np
D=Path(__file__).resolve().parent
B=D.parent
V=B/'Hitman-V4'
sys.path.insert(0,str(B/'Test-20s'))
import test_camera as shot
from test_camera import sm,art,ref
ff=sys.argv[1]; cv.setNumThreads(3)
ref.grade=lambda im:im
art.matrix=shot.view
N0=79;N1=229; W,H=1080,1920;F=30000/1001
shape=(W,H);sml=(540,960)
def sat(t):
 return np.clip(t,0,1)
def smth(t):
 p=sat(t);return p*p*(3-2*p)
def curve(points):
 x,y=map(np.float32,zip(*points))
 slope=np.diff(y)/np.diff(x)
 ms=np.r_[slope[0],2*slope[1:]*slope[:-1]/(slope[1:]+slope[:-1]+1e-5),slope[-1]]
 l=np.arange(256,dtype=np.float32)
 i=np.clip(np.searchsorted(x,l)-1,0,len(x)-2)
 w=x[i+1]-x[i];p=(l-x[i])/w
 return np.float32(y[i]+(y[i+1]-y[i])*smth(p)+w*p*(1-p)*(ms[i]*(1-p)-ms[i+1]*p))
# Curve the scene through a gentle toe, full midtones and compressed highlights.
tone=curve([(0,5),(11,9),(28,21),(54,43),(84,78),(110,110),(139,144),(170,180),(205,212),(233,234),(255,249)])
shld=curve([(0,1),(24,24),(178,178),(220,218),(240,235),(255,246)])
yy,xx=np.mgrid[0:960,0:540].astype('float32')
xx=(xx+0.5)/540;yy=(yy+0.5)/960
r=((xx-.502)*1.51)**2+((yy-.425)*1.25)**2
vig=1-.213*smth((r-.128)/.84)
head=.78+.22*smth(yy/.235)
low=1-.235*np.exp(-((yy-.713)/.137)**2)-.155*smth((yy-.61)/.37)
key=np.exp(-((xx-.22)/.49)**2-((yy-.299)/.362)**2)
faceWindow=np.exp(-((xx-.515)/.307)**4-((yy-.396)/.212)**4)
cast=np.exp(-((xx-.011)/.28)**2-((yy-.20)/.358)**2)
def color(p,i):
 # Work on the colour layer under the original V4 tracked text.
 small=cv.resize(p,sml,interpolation=cv.INTER_AREA)
 b,g,r=cv.split(small.astype(np.float32))
 y0=cv.cvtColor(small,cv.COLOR_BGR2GRAY)
 y=cv.LUT(y0,tone)
 base=y0.astype('float32')
 light=smth((base-10)/58)
 face=smth((r-g-6)/29)*smth((r-b-8)/32)
 chroma=smth((g-b-24)/47)
 wall=smth((g-b-13)/40)*(1-smth((r-g-11)/27))*light
 green=smth((g-r-6)/37)
 cool=smth((b-r-1)/33)
 red=smth((r-g-19)/37)*(1-smth((g-b-2)/23))*(1-smth((base-45)/62))
 # The side wall is brighter than the front view. Keep the light source warm and let it fall off.
 lamp=smth((base-91)/139)
 wb=wall*(1-.80*faceWindow)
 coolLight=1-.58*cool-.28*green
 roll=smth((base-82)/134)
 rD=r-base;gD=g-base;bD=b-base
 sc=(.86+.1*face-.2*red)*coolLight
 R=y+rD*sc+light*(3.7+4*roll+3*face)
 G=y+gD*sc+light*(-3.1+1.9*roll-.7*face)
 Bc=y+bD*sc+light*(9-9.8*roll+3.2*face)
 # Keep red complexions neutral while letting neutrals take on cream highlights.
 skin=face*light
 R+=skin*(1.9-4*roll);G+=skin*(.6+2*roll);Bc+=skin*(.9+5*roll)
 R+=cool*17; G+=cool*4; Bc-=cool*6
 R+=green*9;G-=green*5;Bc-=green*6
 R+=red*4;G+=red*5;Bc-=red*6
 # Marigold light, mossy shadows. Smooth transitions by luminance in the lit plaster.
 u=smth((base-72)/143)
 wy=y*(.806+.164*u)
 amount=wb
 WR=wy+1+u*45+key*14
 WG=wy-3-u*1.8+key*5
 WB=wy-41-17*u+16*smth((base-195)/47)
 R=R+(WR-R)*amount;G=G+(WG-G)*amount;Bc=Bc+(WB-Bc)*amount
 # Local contrast in the eyes, small highlight diffusion and gentle corner falloff.
 lo=cv.GaussianBlur(base,(0,0),4)
 texture=(base-lo)*.095
 toe=1-smth((base-3)/57)
 R+=toe*6;G+=toe*4;Bc+=toe*1.4
 tint=smth((base-23)/55)*(1-.78*smth((base-167)/83))
 R+=1.8*tint;G+=2.4*tint;Bc-=4*tint
 rose=smth((base-41)/58)*smth((b-g+16)/25)*smth((r-g+12)/26)*(1-.9*wall)
 G+=rose*3;Bc-=rose*4
 high=sat((base-148)/79)**2
 diff=cv.resize(cv.GaussianBlur(cv.resize(high,(135,240),interpolation=cv.INTER_AREA),(0,0),7.1),sml)
 bloom=(diff*(13+15*key)+cast*10)*(.24+.76*light)
 exposure=vig*head*low*(1+.034*faceWindow-.041*smth((xx-.66)/.34))
 yfull=cv.cvtColor(p,cv.COLOR_BGR2GRAY).astype('float32')
 microdetail=yfull-cv.resize(base,shape)
 ch=[]
 for x,scale,con in [(Bc,.44,.98),(G,.825,1.0),(R,1.10,1.02)]:
  t=(x+texture)*exposure+bloom*scale
  t+=(1-t/255)*np.maximum(0,.06-t/255)*12
  t=cv.resize(t,shape,interpolation=cv.INTER_LINEAR)+microdetail*con
  t-=.77*np.maximum(0,t-231)**2/(np.maximum(0,t-231)+32)
  ch.append(np.clip(t+.5,0,255).astype('uint8'))
 return cv.merge(ch)
# Strengthen only the existing light spill. Keep the bright centre and hair matte.
original=art.bloom
def glow(a,gold,boost):
 extra=original(a,gold,boost*(1.24 if gold else 1.16))
 return extra
art.bloom=glow
def render(i):
 im=shot.plate(i)
 pic=color(im,i)
 if any(a<=i<b for a,b,*_ in art.background):
  back=np.zeros((H,W,4),'uint8')
  art.back(back,i);sm.combine(pic,back)
 front=np.zeros((H,W,4),'uint8')
 art.front(front,i);art.caption(front,i);sm.combine(pic,front)
 return pic
def load(ids):
 p=shot.rawframes(N1)
 for j in range(N1):
  dat=p.stdout.read(1080*608*3)
  if j in ids or j in [163,164]:shot.buf[j]=np.frombuffer(dat,'uint8').reshape(1080,608,3)
 assert p.wait()==0
def check():
 ids=[87,103,126,144,158,164,189,216]
 load(ids)
 sheet=np.zeros((2*450,4*254,3),'uint8')
 for k,i in enumerate(ids):
  img=render(i);x=k%4*254;y=k//4*450
  sheet[y:y+448,x:x+252]=cv.resize(img,(252,448),interpolation=cv.INTER_AREA)
  if i in (103,126,216):cv.imwrite(str(D/('check%d.jpg'%i)),img,[1,96])
 cv.imwrite(str(D/'tone.jpg'),sheet,[1,96])
if __name__=='__main__':check()

