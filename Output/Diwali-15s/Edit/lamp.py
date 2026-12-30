"""Macro lighting insert. A turned clay bowl, oil, cotton wick and a moving flame."""
import math,functools
import cv2 as cv
import numpy as np
cv.setNumThreads(3)
W,H=1080,1920
def sat(x):return np.clip(x,0,1)
def soft(z):
 q=sat(z)
 return q*q*(3-2*q)
def gauss(z):return np.exp(-z*z)
def noise(rng,w,h,k):
 return cv.resize(rng.normal(size=(max(2,h//k),max(2,w//k))).astype('float32'),(w,h),interpolation=cv.INTER_CUBIC)
def glow(image,x,y,r,c,stretch=1):
 u0=max(0,int(x-r*3));u1=min(W,int(x+r*3));v0=max(0,int(y-r*stretch*3));v1=min(H,int(y+r*stretch*3))
 if u0>=u1 or v0>=v1:return
 yy,xx=np.mgrid[v0:v1,u0:u1].astype('float32')
 a=gauss((xx-x)/r)*gauss((yy-y)/(r*stretch))
 for j,m in enumerate(c):image[v0:v1,u0:u1,j]+=a*m
def bokeh(rng,d,x,y,r,c):
 u0=max(0,int(x-r*2));u1=min(W,int(x+r*2));v0=max(0,int(y-r*2));v1=min(H,int(y+r*2))
 if u0>=u1 or v0>=v1:return
 yy,xx=np.mgrid[v0:v1,u0:u1].astype('float32')
 s=np.hypot((xx-x)/(r*.91),(yy-y)/r)
 a=(.84+gauss((s-.937)*22)*.18+.13*s**2)*soft((1.1-s)*7)+gauss(s/1.8)*.23
 for j,m in enumerate(c):d[v0:v1,u0:u1,j]+=a*m
@functools.lru_cache(1)
def world():
 rng=np.random.default_rng(1976)
 y,x=np.mgrid[:H,:W].astype('float32')
 base=np.zeros((H,W,3),'float32')
 # Distant out-of-focus lights and warm pillars.
 n=noise(rng,W,H,108)
 level=gauss((y-695)/545)*(.69+.09*n+.15*np.cos(x*.014)+.21*np.cos(x*.033))
 for j,c in enumerate([41,13,5]):base[:,:,j]=c*level+[12,6,5][j]
 for i in range(55):
  px=rng.uniform(-80,W+80);py=rng.uniform(-50,930)
  if 185<px<720 and 290<py<880:continue
  r=rng.uniform(13,67);l=rng.uniform(.18,.90)*(.35 if i%3 else 1)
  bokeh(rng,base,px,py,r,(232*l,118*l,30*l))
 for px,py,sz in [(24,640,1.5),(996,703,1.8),(791,505,.7),(162,357,.61)]:
  glow(base,px,py,112*sz,(125,39,4))
  bokeh(rng,base,px,py,42*sz,(246,169,54))
  bokeh(rng,base,px-5,py-32*sz,29*sz,(118,84,31))
  glow(base,px,py+140*sz,111*sz,(174,80,16),.10)
  glow(base,px,py+110*sz,60*sz,(143,46,8),.46)
 # Light reflected by a dark stone floor and an out-of-focus dusting of rangoli.
 grain=noise(rng,W,H,3)*.08+noise(rng,W,H,14)*.048+noise(rng,W,H,97)*.083
 pool=gauss((y-1180)/350)*gauss((x-431)/626)
 rr=np.hypot(x-547,(y-1203)*2.8)
 petal=np.cos(20*np.arctan2((y-1203)*2.8,x-547))
 sindoor=gauss((rr-(590+30*petal))/38)+gauss((rr-681)/13)+gauss((rr-716)/5)
 light=(pool*(.95+.41*sindoor)*(1+grain))
 for j,c in enumerate([141,50,11]):base[:,:,j]+=c*light
 base*=1-(gauss((y-1191)/128)*gauss((x-585)/392)*.95)[:,:,None]
 for i in range(36):
  xx=rng.uniform(-85,1140); yy=rng.uniform(1230,1795)
  glow(base,xx,yy,rng.uniform(1,8),(98,52,20),.46)
 back=cv.GaussianBlur(base,(0,0),4.5)
 # A lathed earthen vessel. The perspective ellipse contracts towards its base.
 patch=np.s_[730:1330,:]
 xx=x[patch];yy=y[patch]
 u=(xx-539)/447;v=yy-937
 grit=noise(rng,W,600,1);pore=noise(rng,W,600,3);coarse=noise(rng,W,600,20)
 mud=.048*grit+.043*pore+.026*coarse
 radius=np.hypot(u,(v+7)/103)
 theta=np.arctan2((v+7)/103,u)
 edge=1+.006*np.sin(15*theta)+.003*np.sin(27*theta)+.0018*pore
 r=radius/edge
 bottom=306-245*u*u-47*u**8
 front=103*np.sqrt(sat(1-u*u))
 inside=sat((v-front)/(np.maximum(bottom-front,1)))
 face=soft((1-np.abs(u))*130)*soft((v+.5)/2)*soft((bottom-v+.6*pore)/2.6)
 side=(.25+.72*gauss((u+.30)/.62))*(.8-.68*inside**.42)*(.88+.14*np.cos(104*u*u+16*u))*(1+mud*2.5)
 ridge=gauss((v-front-17)/5)*.44+gauss((v-front-26)/2.8)*.16+gauss((v-front-9)/3)*.37
 relief=(.28*gauss((v-front-58-13*np.sin(28*np.arcsin(np.clip(u,-1,1))))/4.2)+.34*gauss((v-front-58+13*np.sin(28*np.arcsin(np.clip(u,-1,1))))/4.2))*(1-inside)
 side+=((ridge+relief)*(.66+.23*np.cos(u*7)))*(1+3*mud)
 rgb=np.zeros_like(base[patch])
 for j,m in enumerate((175,54,15)):rgb[:,:,j]=m*side+[22,8,5][j]
 rgb+=((gauss((v-front-12)/3)*gauss((u+.32)/.4))*(1+mud))[:,:,None]*np.float32([108,66,28])
 def paint(a,col):
  layer=base[patch];layer[:]=layer+(col-layer)*a[:,:,None]
 paint(face,rgb)
 # Inner rim and oil catch the flame in different specular bands.
 band=(.40+.46*gauss((u+.33)/.58)+.13*np.sin(theta*17))*(.78+.28*gauss((r-.96)/.067))*(1+mud*1.5)
 rim=band[:,:,None]*np.float32([238,99,31])
 rim+=((.4*gauss((r-.979)/.014)+.71*gauss((r-.912)/.016))*gauss((u+.31)/.57))[:,:,None]*np.float32([201,165,88])
 rim+=((.28*gauss((r-.991)/.01))*(1+grit*.14))[:,:,None]*np.float32([213,124,52])
 paint(soft((1.005-r)/.013),rim)
 oil=gauss((u+.28)/.32)*(.42+.35*gauss((v+9)/47))+.37*gauss((r-.852)/.037)
 oilrgb=oil[:,:,None]*np.float32([175,78,7])+np.float32([42,11,2])
 paint(soft((.883-r)*64),oilrgb)
 # A charred twisted cotton wick leaning out from the oil.
 sx=xx-416
 curve=930+.002*sx*sx+.065*sx
 t=yy-curve
 rope=soft((13+.5*pore-np.abs(t))/2)*soft((sx+4)/3)*soft((128-sx)/28)
 fibre=(.38+.37*gauss((t+4)/5)+.08*np.cos(sx*.46+t*.62)+.08*grit)*gauss((sx-33)/81)
 wick=fibre[:,:,None]*np.float32([202,115,38])+np.float32([31,10,2])
 paint(rope,wick)
 glow(base,417,936,19,(232,80,6),.48)
 # Defocus the lip facing away from the camera.
 mix=soft((909-yy)/112)+soft((yy-1097)/195)*.92
 a=cv.GaussianBlur(base[patch],(0,0),6)
 base[patch]+=(a-base[patch])*mix[:,:,None]
 base[:760]=back[:760]
 return base

def shot(i):
 t=i/30
 # Camera advances through the near and far planes at different rates.
 a=world().copy()
 rise=.69+.32*soft((i-18)/9)
 f=math.sin(8*t)+.4*math.sin(19*t+.51)+.19*math.sin(35*t)
 q=rise*(1+.042*f)
 height=(310+14*f)*q
 dx=12*math.sin(5*t+.7)+7*math.sin(12*t)+15
 glow(a,418,834,283,(120*q,42*q,4*q),1.12)
 glow(a,418,817,92,(138*q,54*q,3*q),1.4)
 glow(a,407,982,29,(250*q,168*q,72*q),1.28)
 glow(a,408,978,55,(115*q,60*q,17*q),.5)
 glow(a,410,1052,146,(70*q,26*q,1*q),.29)
 sl=np.s_[462:956,230:610]
 y,x=np.mgrid[462:956,230:610].astype(np.float32)
 h=(931-y)/height
 wind=dx*(h**2)+5*np.sin(7*h+6*t)*h+4*np.sin(4*h-3*t)
 d=(x-417-wind)
 w=58*sat(1-h)**.8*sat(h*8)**.48*(1+.08*np.sin(t*11+h*4))
 edge=soft((w-np.abs(d)+6)/11)*soft((1-h)*30)*soft(33*h)
 core=gauss(d/(w*.67+1))*(.53+.47*gauss((h-.36)/.38))
 hole=gauss((d+1)/21)*gauss(h/.132)
 variation=core*soft(h*11)*soft((1-h)*6)
 hot=edge*(1-.91*hole)
 for j,k in enumerate([305,191,66]):
  br=[255,170,20][j]+[100,95,198][j]*variation
  zone=a[sl][:,:,j]
  zone[:]=zone*(1-hot*.82)+hot*br
  zone+=hole*edge*[0,28,154][j]+gauss(d/48)*gauss((h-.26)/.49)*[52,27,3][j]
 glow(a,415,927,9,(214,134,66),.52)
 # Specular glints on the rim and a filmic shoulder.
 for l in range(32):
  px=405+math.sin(l*78.923)*159
  glow(a,px,1028-((px-534)/60)**2+6*math.cos(l*51),1+l%4,(103*q,62*q,19*q),.49)
 tr=cv.getRotationMatrix2D((487,971),-2.2+1.0*t,1.055+.058*t)
 tr[0,2]+=30-33*t;tr[1,2]+=22-14*t
 img=cv.warpAffine(a,tr,(W,H),borderMode=cv.BORDER_REFLECT101)
 img=np.clip(img,0,255).astype('uint8')
 return cv.cvtColor(img,cv.COLOR_RGB2BGR)


