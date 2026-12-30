import numpy as np,cv2 as cv,math, camera as ref, letters as art
base=art.home
images={}
def combine(dst,overlay):
 x,y,w,h=cv.boundingRect(overlay[:,:,3])
 if w*h>0:art.composite(dst[y:y+h,x:x+w],overlay[y:y+h,x:x+w])
anchors={
# cut frame: original eye centre at cut (608x1080), lens magnification left/right,
#              end positions on either side of cut, transition duration in frames
164: ([277,345.5],[296,328.5],1.037,1.077,(506,628),(516,628),11,17),
674: ([279,344],[289,342.3],1.047,1.022,(505,616),(512,616),11,21),
912: ([274,348.5],[317.5,338.5],1.066,1.069,(517,621),(531,621),13,16),
1340:([270.5,347.8],[319,344.5],1.079,1.075,(516,624),(530,624),12,38),
1398:([331,345],[330,339],1.019,1.012,(589,609),(589,609),6,13),
407:([282,318.5],[293,325],1.083,1.064,(501,571),(502,572),8,1)}
spans_in=[(124,209),(372,408),(497,510),(589,695),(848,949),(1118,1163),(1298,1411),(1606,1651)]
change={i for c in anchors for i in range(c-anchors[c][-2],c+anchors[c][-1])}
landings=[(497,510,1.074,1.023,480,384,1),(589,645,1.036,1.012,467,406,1),(848,885,1.049,1.023,448,390,1),(1118,1162,1.058,1.044,461,366,1),(1606,1632,1.025,1.047,462,538,1)]
for a,b,*_ in landings:change.update(range(a,b))
def smooth(x):
 q=max(0,min(1,x));return q*q*q*(10-15*q+6*q*q)

track=np.load(base/'optical.npy')
def view(i):
 # The two shots share an eye line at the join. Blend framing, not two faces.
 z,x,y,r=ref.camera(i)
 tx,ty=(1-z)*x,(1-z)*y
 for a,b,z0,zend,px,py,_ in landings:
  if a<=i<b:
   u=(i-a)/(b-a)
   if a==497:
    z=z0+(zend-z0)*(1-(1-u)**2);tx=(1-z)*px;ty=(1-z)*py
   elif a==589:
    z=z0+.028*smooth(u/.41)-.052*smooth((u-.41)/.59);tx=(1-z)*px;ty=(1-z)*(406-240*smooth(u))
   elif a==848:
    z=z0+.019*smooth(min(1,u*2.2));tx=(1-z)*px;ty=(1-z)*py
   elif a==1118:
    z=z0+.013*smooth(min(1,u*2.5));tx=(1-z)*px;ty=(1-z)*py
   else:
    z=z0+(zend-z0)*smooth(u);tx=(1-z)*px;ty=(1-z)*py
   if a not in (497,589):
    w=smooth((u-.47)/.53)
    zo,xo,yo,_=ref.camera(i)
    if a in (848,1118):
     # Gradually reconnect with the existing zoom after the old punch-in has eased.
     zo=z0+(.014 if a==848 else .009)
     target=ref.camera(b)
     zo=zo+(target[0]-zo)*smooth((u-.49)/.51)
    tx+=( (1-zo)*xo-tx)*w;ty+=((1-zo)*yo-ty)*w;z+=(zo-z)*w
   break
 for c,(pre,post,z1,z2,outpos,inpos,L,R) in anchors.items():
  if not c-L<=i<c+R:continue
  left=i<c
  dt=c-1-i if left else i-c
  length=L if left else R
  q=dt/length
  eye=np.array(pre if left else post,float)
  scale=np.array([1080/608,1920/1080])
  x0,y0=eye*scale
  ex,ey=(eye+track[i])*scale
  ax,ay=outpos if left else inpos
  if not left and c==674:
   z=1.022-.007*smooth(dt/17)
   tx=(1-z)*530;ty=(1-z)*330
  if not left and c==1340:
   z=1.075-.07*smooth(dt/38)
   tx=(1-z)*590;ty=(1-z)*236
  if not left and c==1398:
   z=1.012+.015*smooth(dt/13)
   tx=(1-z)*548;ty=(1-z)*345
  if not left and c==912:
   z=1.069+.051*smooth(dt/37)
   tx=(1-z)*533;ty=(1-z)*519
  xx=ex*z+tx;yy=ey*z+ty
  targetZ=z1 if left else z2
  w=1-smooth(q)
  z=z+(targetZ-z)*w
  # Move at peak velocity at the edit, tapering to match the original hand-held movement.
  speed={164:.69,674:.8,912:.417,1340:.403,1398:.105,407:.14}[c]
  dx=math.exp(-dt*speed)*w
  aimx=xx+(ax-xx)*dx
  aimy=yy+(ay-yy)*w+.34*(ey-y0)*w
  tx=aimx-z*ex;ty=aimy-z*ey
  break
 tx=min(0,max(tx,1080*(1-z)))
 ty=min(0,max(ty,1920*(1-z)))
 return np.array([[z,0,tx],[0,z,ty]],float)
def eye_xy(i,c):
 eye=anchors[c][0 if i<c else 1]
 return view(i)@np.array([*((np.array(eye)+track[i])*np.array([1080/608,1920/1080])),1])
def pivot(i):
 return next((c for c in anchors if c-anchors[c][-2]<=i<c+anchors[c][-1]),None)
def read(i):return images[i]
def plate(i):
 m=view(i);m[:,0]*=1080/608;m[:,1]*=1920/1080
 return cv.warpAffine(read(i),m,(1080,1920),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
def feather(ax,ay,t):
 y,x=np.mgrid[:1920:8,:1080:8].astype('float32')
 dx=x-ax;dy=y-ay
 # A soft periphery matte puts the strongest blur on the passing wall, away from glasses.
 u=np.sqrt((dx/265)**2+((dy+62)/363)**2)
 alpha=np.clip((u-.58)/.68,0,1)
 alpha=alpha*alpha*(3-2*alpha)
 shoulders=np.clip((dy-190)/380,0,1)*np.clip((570-np.abs(dx))/272,0,1)
 alpha*=1-.79*shoulders
 return alpha
def mix(a,b,m):
 m=cv.resize(m.astype('float32'),(a.shape[1],a.shape[0]),interpolation=cv.INTER_LINEAR)
 m=cv.merge([m]*3)
 return cv.add(cv.multiply(a,1-m,dtype=cv.CV_8U),cv.multiply(b,m,dtype=cv.CV_8U))
def directional(img,dim):
 k=max(1,2*round(dim/2)+1)
 if k<3:return img
 return cv.blur(cv.blur(img,(k,1)),(max(1,(k//5)*2+1),1))
def motion(i):
 im=plate(i);c=pivot(i)
 if c in [164,674,912,1340] and abs(i+.5-c)<5:
  x,y=eye_xy(i,c)
  u=i+.5-c
  side=-1 if u<0 else 1
  depth=feather(x,y,u)
  peak={164:1.,674:.85,912:1.09,1340:1.04}[c]
  follow=math.exp(-.5*(u/1.43)**2)*peak
  stretch=math.exp(-.5*(u/1.18)**2)*peak
  # Central camera shutter follows the measured movement through the join.
  sharp=directional(im,15*follow)
  bg=directional(im,98*stretch)
  # Pre-lap only the defocused outer area. Avoid a facial dissolve.
  if abs(u)<3.2:
   j=c if i<c else c-1
   a,b=eye_xy(j,c)
   other=cv.warpAffine(plate(j),np.array([[1.,0,x-a],[0,1.,y-b]]),(1080,1920),borderMode=cv.BORDER_REFLECT_101)
   other=directional(other,122*peak)
   blend=.50*math.erfc(abs(u)/1.85)
   bg=mix(bg,other,blend*np.clip(depth*1.55,0,1))
  im=mix(sharp,bg,depth)
 elif c in (407,1398):
  w=math.exp(-.5*((i+.5-c)/1.12)**2)
  im=directional(im,7*w)
 else:
  for a,b,*_ in landings:
   if a<=i<a+4:
    v=[11,6,3,1][i-a]
    if a==1606:v=v*.63
    im=directional(im,v);break
 return ref.grade(im)
