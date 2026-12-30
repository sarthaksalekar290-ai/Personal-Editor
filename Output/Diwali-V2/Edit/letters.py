from optics import *
from design import *
cv.setNumThreads(2)
edges=np.load(home/'Hairline.npz')
def matrix(i):
 z,x,y,r=camera(i)
 return cv.getRotationMatrix2D((x,y),r,z)
def matte(i):
 e=edges[str(i)].copy()
 # The doorframe can become a false hair detail at the far right edge.
 right=cv.GaussianBlur(e[614:854][None,:],(55,1),11)[0]
 mix=np.clip((np.arange(240)-10)/35,0,1).astype('float32')
 e[614:854]=(1-mix)*e[614:854]+mix*right
 m=matrix(i)
 u=np.arange(e.size,dtype='float32')
 xx=m[0,0]*u+m[0,1]*e+m[0,2]
 yy=m[1,0]*u+m[1,1]*e+m[1,2]
 boundary=np.interp(np.arange(W),xx,yy).astype('float32')
 v=boundary[None,:]-np.arange(740,dtype='float32')[:,None]
 return np.uint8(np.clip(v*.17+.41,0,1)*255)
def haze(a,r):
 h,w=a.shape
 n=max(1,round(r/2.35))
 if n==1:return cv.GaussianBlur(a,(0,0),r)
 return cv.resize(cv.GaussianBlur(cv.resize(a,(max(1,w//n),max(1,h//n)),interpolation=cv.INTER_AREA),(0,0),r/n),(w,h))
def bloom(a,gold,boost):
 # Alpha and colour separately preserve the rim light after compositing.
 h,w=a.shape
 soft=haze(a,5)
 mid=haze(a,17)
 cloud=haze(a,40)
 shadow=np.roll(haze(a,10),7,axis=0)
 a1=a.astype('float32')/255
 halo=np.minimum(.93,(cloud*.92+mid*.69+soft*.47)*(boost/255)) if gold else np.minimum(.72,(cloud*.33+mid*.40+soft*.33)*(boost/255))
 shade=np.minimum(.95,shadow*.0039+cloud*.0027)
 halo=halo*(1-a1)
 shade=shade*(1-a1-halo)
 alpha=a1+halo+shade
 inv=1/np.maximum(alpha,.0005)
 layer=np.empty((h,w,4),np.uint8)
 for c,(a2,b2) in enumerate(zip((67,216,255) if gold else (246,252,255),(9,146,255) if gold else (220,239,255))):
  layer[:,:,c]=np.clip((a1*a2+halo*b2+shade*4)*inv+.5,0,255).astype('uint8')
 layer[:,:,3]=np.rint(alpha*255).astype('uint8')
 return layer
def over(dst,src,l,t):
 x0=max(0,l);x1=min(W,l+src.shape[1]);y0=max(0,t);y1=min(dst.shape[0],t+src.shape[0])
 if x1<=x0 or y1<=y0:return
 dst=dst[y0:y1,x0:x1];src=src[y0-t:y1-t,x0-l:x1-l]
 if cv.countNonZero(dst[:,:,3])==0:dst[:]=src;return
 a=src[:,:,3].astype('float32')/255
 rem=dst[:,:,3].astype('float32')*((1-a)/255)
 total=a+rem;inv=1/np.maximum(total,.0001)
 for k in range(3):dst[:,:,k]=np.clip((src[:,:,k]*a+dst[:,:,k]*rem)*inv+.5,0,255)
 dst[:,:,3]=np.rint(total*255)
def composite(dst,src):
 a=src[:,:,3].astype('float32')/255
 for j in range(3):
  val=dst[:,:,j]
  val[:]=(val*(1-a)+src[:,:,j]*a+.5).astype('uint8')
@functools.lru_cache(80)
def ink(s,w,h):
 # Build the words before placing the entire plane in camera space.
 m=glyph(s,w)
 return cv.resize(m,(w,h),interpolation=cv.INTER_LANCZOS4)
def cast(dst,mask,quad,colour,p,dr='x',shine=1.):
 if p<=0:return
 h,w=mask.shape;quad=np.float32(quad)
 l,t=np.floor(quad.min(0)-78).astype(int);r,b=np.ceil(quad.max(0)+78).astype(int)
 l=max(-78,l);t=max(-78,t);r=min(W+78,r);b=min(H+78,b)
 if r<=l or b<=t:return
 m=cv.getPerspectiveTransform(np.float32([[0,0],[w-1,0],[w-1,h-1],[0,h-1]]),quad-[np.float32([l,t])])
 rendered=cv.warpPerspective(mask,m,(r-l,b-t),flags=cv.INTER_LINEAR)
 if p<.8:
  length=int((1-p)**2*36)
  if length>1:rendered=cv.blur(rendered,(length,1) if dr=='x' else (1,length))
  rendered=haze(rendered,.32+7*(1-p)**2)
 pix=bloom(rendered,colour,shine)
 if p<.4:pix[:,:,3]=cv.convertScaleAbs(pix[:,:,3],alpha=ease(p/.4))
 over(dst,pix,l,t)
def back(dst,i):
 for a,b,s,x,y,w,h,c,roll,d in background:
  if not a<=i<b:continue
  p=sat((i-a+1)/d);q=(1-p)**4
  z=camera(i)[0];k=1+.19*(z-1)
  x=(x-535)*k+535;y=(y-346)*k+346
  if w>400:
   # Travel up from the silhouette and hold long enough to read.
   y+=122*q;x+=q*29
   h=h*k;w=w*k
   quad=[[x,y+10],[x+w,y],[x+w-7,y+h-2],[x+7,y+h+12]]
  else:
   x-=q*98;y+=q*27;tilt=w*math.tan(math.radians(roll))
   quad=[[x,y],[x+w,y+tilt],[x+w,y+tilt+h*.83],[x-2,y+h]]
  cast(dst,ink(s,int(w),int(h)),quad,c,p,'y' if w>400 else 'x',.91 if c else .67)
 if str(i) in edges.files:
  m=matte(i)
  dst[:740,:,3]=cv.multiply(dst[:740,:,3],m,scale=1/255)
  dst[740:,:,3]=0
def front(dst,i):
 for a,b,pose,events in planes:
  if not a<=i<b:continue
  px,py,yaw,pitch,bank=pose
  for j,(at,s,x,y,w,h,col,d) in enumerate(events):
   if i<at:continue
   p=sat((i-at+1)/d);q=(1-p)**3.4
   ry,rx,rz=[math.radians(w) for w in [yaw+q*12,pitch-4*q,bank-2*q]]
   cy=math.cos(ry);sy=math.sin(ry);cx=math.cos(rx);sx=math.sin(rx)
   cr=math.cos(rz);sr=math.sin(rz)
   enter=-213 if j==0 else 62 if j%2 else -70
   def proj(u,v):
    # Inward yaw sends the far edge back toward the face. Pitch and parallax
    # share a vanishing point, even on a multiline phrase.
    uu=u*cy-v*sx*sy;vv=v*cx;zz=sy*u+cy*sx*v
    vx=uu*cr-vv*sr;vy=uu*sr+vv*cr
    z=(1+(camera(i)[0]-1)*.71)*1470/(1470+zz-210*q)
    return (544+(px-544+vx+q*enter)*z,661+(py-661+vy+q*(104 if j else 0))*z)
   quad=[proj(x,y),proj(x+w,y),proj(x+w,y+h),proj(x,y+h)]
   cast(dst,ink(s,w,h),quad,col,p,'x' if j==0 else 'y',.88 if col else .65)
@functools.lru_cache(70)
def caption_mask(s,script,sz):
 font=ImageFont.truetype(str(fontpath/('segoescb.ttf' if script else 'segoeuib.ttf')),sz*2)
 m=Image.new('L',(math.ceil(font.getlength(s))+sz*2,sz*4))
 draw=ImageDraw.Draw(m);draw.text((sz,sz*2),s,font=font,fill=255,anchor='ls',stroke_width=1 if script else 0,stroke_fill=255)
 box=m.getbbox();m=m.crop(box)
 a=cv.resize(np.asarray(m),(round(m.width/2),round(m.height/2)),interpolation=cv.INTER_AREA)
 return a,round(box[1]/2-sz)
def caption(dst,i):
 for a,b,words in captions:
  if not a<=i<b:continue
  k=1.0
  while True:
   ms=[caption_mask(s,c,round((103 if c else 82)*k)) for at,s,c in words]
   total=sum(u.shape[1] for u,dy in ms)+(len(ms)-1)*19
   if total<=844:break
   k-=.04
  left=510-total//2;line=1388 if i<299 or i>=358 else 1424
  for j,(at,s,c) in enumerate(words):
   mask,dy=ms[j]
   h,w=mask.shape
   if i>=at:
    p=sat((i-at+1)/(6 if c else 4));q=(1-p)**3
    x=left;y=line+dy+round(q*27)-(1 if c else 0)
    quad=np.float32([[x,y],[x+w,y],[x+w,y+h],[x,y+h]])
    cast(dst,mask,quad,c,p,'y',.77 if c else .47)
   left+=w+19
def layers(i):
 top=np.zeros((H,W,4),np.uint8);bottom=np.zeros_like(top)
 back(top,i);front(bottom,i);caption(bottom,i)
 return top,bottom
def picture(im,i):
 if 299<=i<358:
  f=cv.imread(str(scratch/'ghat'/('%03d.png'%(i-299))))
  return f
 plate=cv.warpAffine(im,matrix(i),(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
 plate=grade(plate)
 if i<3:plate=cv.blur(plate,((3-i)*4+1,2))
 return plate
def preview(ids,cols=5,w=235,name='contacts'):
 v=cv.VideoCapture(str(raw));h=round(w*16/9);n=0
 sheet=np.full((math.ceil(len(ids)/cols)*(h+20),cols*w,3),15,np.uint8)
 for j,i in enumerate(ids):
  if source(i)-n>50:v.set(1,source(i));n=source(i)
  while n<source(i):v.grab();n+=1
  ok,frame=v.read();n+=1;assert ok
  pic=picture(frame,i)
  assert pic is not None,i
  for layer in layers(i):composite(pic,layer)
  x=j%cols*w;y=j//cols*(h+20)
  sheet[y+20:y+20+h,x:x+w]=cv.resize(pic,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(sheet,'f%03d'%i,(x+6,y+14),0,.44,(223,223,223),1,cv.LINE_AA)
 cv.imwrite(str(scratch/(name+'.jpg')),sheet,[1,94])
if __name__=='__main__':preview([6,15,27,35,60,81,107,119,135,147,168,200,215,231,249,295,387,411,425,447])

