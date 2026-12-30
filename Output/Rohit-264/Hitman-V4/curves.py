import numpy as np,switch as sm
W,H=1080,1920
lab=sm.base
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
def original(i):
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
