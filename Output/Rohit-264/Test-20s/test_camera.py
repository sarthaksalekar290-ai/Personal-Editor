from pieces import *
import time
sys.path.insert(0,str(lab.parent/'Camera-V3'))
import smooth as sm
art=sm.art
ref=sm.ref
edit=lab.parent/'Edit'
rate=30000/1001
W=1080;H=1920
curves={k:np.load(lab/(k+'analysis.npy')) for k in ('ed','br')}
def sample(k,a,b):
 vals=np.cumprod(np.r_[1,curves[k][a+1:b+1,2]])
 return (vals-vals[0])/(vals[-1]-vals[0])
opening=sample('ed',0,33)
push=sample('ed',98,116)
reveal=sample('br',19,48)
accent=sample('br',105,125)
second=sample('ed',58,90)
last=sample('ed',194,221)
quick=sample('br',63,83)
def clip(x):return min(1.,max(0.,x))
def smooth(x):return sm.smooth(clip(x))
def lookup(vals,x):
 return float(np.interp(x,np.arange(len(vals)),vals))
def transform(z,x,y,pan=0):
 return np.array([[z,0,min(0,max((1-z)*W,x*(1-z)+pan))],[0,z,y*(1-z)]],float)
def view(i):
 # Preserve the approved A/B crossing down to the tracked eye position.
 if 151<=i<=169 or 399<=i<=407:return sm.view(i)
 if i<34:
  p=lookup(opening,i)
  z=1.465-.451*p
  return transform(z,485,163,25*(1-p)**2)
 if i<164:
  # Open the shot on the question and release as the 2013 lettering resolves.
  if i<102:
   p=lookup(push,(i-79)*18/22)
   z=1.069+.219*p
  elif i<111:z=1.288-.021*smooth((i-101)/10)
  elif i<142:
   z=1.267-.254*lookup(reveal,(i-111)*29/30)
  else:z=1.013-.008*smooth((i-141)/10)
  return transform(z,473,168,10*smooth((i-79)/22)*(1-smooth((i-111)/12)))
 if i<247:
  # Small camera catch, accelerated approach, then the second stack opens up.
  if i<191:
   p=lookup(accent,(i-169)*20/21)
   # Keep the initial acceleration tied to the previous switch.
   start=sm.view(169)
   return start*(1-p)+transform(1.302,568,165,-8)*p
  p=lookup(second,(i-190)*32/31)
  z=1.302-.285*p+.042*smooth((i-232)/17)
  return transform(z,568,165,-8*(1-p))
 if i<408:
  p=lookup(last,(i-327)*27/23)
  z=1.271-.247*p+.142*smooth((i-358)/33)
  m=transform(z,553,375,5*p)
  q=smooth((i-391)/8)
  return (1-q)*m+q*sm.view(399)
 if i<510:
  return transform(1.266-.242*lookup(quick,(i-497)*20/12),490,390)
 return transform(1.204-.145*lookup(last,(i-589)*27/13),487,365)
def hw(i):
 return (0,33) if i<34 else (79,163) if i<164 else (164,246) if i<247 else (327,406) if i<408 else (497,509) if i<510 else (589,598)
buf={}
def readraw(i):return buf[i]
sm.read=readraw
def project(p,m):
 mm=m.copy();mm[:,0]*=1080/608;mm[:,1]*=1920/1080
 return cv.warpAffine(p,mm,(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
def plate(i):
 if 152<=i<=169 or 399<=i<=407:return sm.motion(i)
 a,b=hw(i)
 m=view(i)
 m1=view(max(a,i-1));m2=view(min(b,i+1))
 vel=(m2-m1)/(1 if i in (a,b) else 2)
 if i==0:vel*=1.65
 shutter=.72
 travel=max(abs(vel[0,2]),abs(vel[0,0]*W+vel[0,2]),abs(vel[1,2]),abs(vel[1,1]*H+vel[1,2]))*shutter
 count=1 if travel<3.4 else (3 if travel<10 else (5 if travel<24 else 9))
 p=buf[i]
 if count==1:out=project(p,m)
 else:
  out=project(p,m)
  # Fractional exposure samples from the same instant preserve the mouth and hands.
  for j,q in enumerate([sg*x for x in range(1,count//2+1) for sg in [-1,1]],2):
   im=project(p,m+q*(shutter/count)*vel)
   out=cv.addWeighted(out,1-1/j,im,1/j,0)
 return ref.grade(out)
def frame(i):
 out=plate(i)
 if any(a<=i<b for a,b,*_ in art.background):
  lay=np.zeros((1920,1080,4),'uint8')
  art.matrix=view
  art.back(lay,i)
  sm.combine(out,lay)
 if 152<=i<181 or 399<=i<408 or i>=497:
  top=np.zeros((1920,1080,4),'uint8')
  art.front(top,i);art.caption(top,i)
  sm.combine(out,top)
 else:
  top=fg[i]
  sm.combine(out[880:1780],top)
 return out
fg={}
def rawframes(end=599):
 cmd=[ff,'-v','error','-threads','3','-i',str(sm.raw),'-an','-frames:v',str(end),'-filter_threads','2','-vf','crop=608:1080:656:0,scale=in_color_matrix=bt709:out_range=pc,format=bgr24','-f','rawvideo','-']
 return sp.Popen(cmd,stdout=sp.PIPE)
def topframes(end=599):
 cmd=[ff,'-v','error','-threads','2','-i',str(edit/'FrontType.mov'),'-an','-frames:v',str(end),'-filter_threads','1','-vf','crop=1080:900:0:880,format=bgra','-f','rawvideo','-']
 return sp.Popen(cmd,stdout=sp.PIPE)
def fill(rawp,topp,i,save):
 p=rawp.stdout.read(608*1080*3)
 t=topp.stdout.read(1080*900*4)
 if save:
  buf[i]=np.frombuffer(p,'uint8').reshape(1080,608,3)
  fg[i]=np.frombuffer(t,'uint8').reshape(900,1080,4)
def proof():
 ids=[0,6,13,17,19,23,26,32,79,87,101,111,117,120,126,149,162,164,168,175,182,190,197,199,202,207,211,218,231,233,245,327,333,346,371,387,399,407,497,502,508,590,594,598]
 rawp=rawframes();topp=topframes()
 for i in range(599):
  fill(rawp,topp,i,i in ids or i in (163,164))
 assert rawp.wait()==topp.wait()==0
 ims={i:cv.resize(frame(i),(180,320),interpolation=cv.INTER_AREA) for i in ids}
 for j,li in enumerate([ids[:24],ids[24:]]):
  q=np.zeros((math.ceil(len(li)/6)*338,1080,3),'uint8')
  for idx,i in enumerate(li):
   y=idx//6*338;x=idx%6*180
   q[y:y+320,x:x+180]=ims[i]
   cv.putText(q,'%03d  %.3f'%(i,view(i)[0,0]),(x+4,y+334),0,.425,(245,235,224))
  cv.imwrite(str(lab/f'pose{j}.jpg'),q)
if __name__=='__main__':proof()

