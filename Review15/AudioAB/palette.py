from pathlib import Path
import numpy as np
from math import pi
D=Path(__file__).resolve().parent
sr=48000; N=sr*15; TAU=pi*2
rng=np.random.default_rng(62683)
def db(x):return 10**(np.array(x)/20)
def level(x):return 20*np.log10(np.maximum(x,1e-9))
def rms(x):return np.mean(x*x)**.5
def clock(duration):return np.arange(round(duration*sr))/sr
def smooth(x):
 x=np.clip(x,0.,1.);return x*x*(3-2*x)
def gain(x,v):return x*(db(v)/(np.max(abs(x))+1e-10))
def both(x,p):
 a=(np.clip(p,-1,1)+1)*pi/4
 return np.column_stack((np.cos(a)*x,np.sin(a)*x))*2**.5
def add(tr,x,at,peak=None,p=0):
 if peak is not None:x=gain(x,peak)
 if x.ndim==1:x=both(x,p)
 a=round(at*sr);lo=max(-a,0);hi=min(len(x),len(tr)-a)
 if hi>lo:tr[max(0,a):a+hi]+=x[lo:hi]
def band(x,lo=60,hi=8000,slope=3.):
 f=np.fft.rfftfreq(len(x),1/sr)+1.e-6
 k=1/np.sqrt((1+(lo/f)**(2*slope))*(1+(f/hi)**(2*slope)))
 return np.fft.irfft(np.fft.rfft(x)*k,len(x))
def air(t,lo,hi,slope=3.):
 x=band(rng.normal(size=len(t)),lo,hi,slope);return x/rms(x)
def convolve(x,y):
 n=1<<(len(x)+len(y)-1).bit_length()
 return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(y,n),n)[:len(x)]
def room(s,duration,pre=.022,high=5800):
 wet=np.zeros_like(s)
 for c in range(2):
  t=clock(duration+pre)
  h=(.9*air(t,240,high)*np.exp(-9*t/duration)+.65*air(t,150,2500)*np.exp(-6*t/duration))*smooth((t-pre)/.035)
  h/=np.linalg.norm(h)
  for lag,a in [(.014,.52),(.031,.44),(.047,-.33),(.069,.3),(.106,-.18),(.135,.09)]:
   h[int((pre+lag+rng.uniform(-.004,.004))*sr)]+=a
  wet[:,c]=convolve(.68*s[:,c]+.32*s[:,1-c],h)
 return wet*rms(s)/max(1.e-8,rms(wet))
def hit(f=98,tail=.26,edge=1):
 t=clock(tail*3.5)
 ph=TAU*f*(t+.012*1.32*(1-np.exp(-t/.012))+.08*.08*(1-np.exp(-t/.08)))
 a=(np.sin(ph)+.52*np.sin(1.989*ph+.18)*np.exp(-t/.076)+.28*np.sin(ph*3.04)*np.exp(-t/.05))
 a=a*np.exp(-t/(tail*.36))*smooth(t/.004)
 b=.17*air(t,550,2300)*np.exp(-t/.012)+.32*np.sin(TAU*f*5.18*t)*np.exp(-t/.019)
 return a+edge*b*smooth(t/.00085)
def sweep(d,mid=.61,top=1.,direction=1,breath=1):
 t=clock(d);x=t/d;u=smooth(x/mid);v=smooth((x-mid)/(1-mid))
 env=np.sin((u+v)*pi/2)**1.25
 q=1.-abs(2*x-1)
 s=air(t,120*top,390*top)*.75+air(t,480*top,1160*top)*(.3+.52*u)*(1-v)**2+air(t,1700*top,6500*top)*(.07+.36*u)*(1-v)*breath
 y=s*env*(1+.1*np.sin(TAU*11*x))
 stereo=both(y,direction*(-.71+1.42*smooth(x)))
 return stereo+both(air(t,230*top,3200*top)*env*.18,-direction*.58)
def gong(f,d,kind=0):
 t=clock(d)
 a=np.zeros_like(t)
 if kind==0: modes=[(1.,.80,.33),(1.004,.32,.32),(1.49,.22,.30),(2.015,.56,.18),(2.68,.44,.155),(3.74,.19,.20),(4.13,.16,.19),(5.35,.155,.105),(6.79,.085,.085),(8.47,.065,.11),(10.6,.062,.052)]
 elif kind==1:modes=[(1.,.83,.22),(1.003,.26,.21),(2.011,.25,.112),(2.712,.15,.085),(4.15,.12,.094),(5.33,.054,.03)]
 else:modes=[(1.,.8,.19),(1.94,.4,.08),(2.65,.34,.08),(3.41,.22,.05),(5.55,.12,.03)]
 for m,a0,b in modes:
  a+=a0*np.sin(TAU*(f*m*t+.0003*f*m*(1-np.exp(-t/.013)))+rng.uniform(-pi,pi))*np.exp(-t/(d*b))
 return (a+.12*air(t,1300,6800)*np.exp(-t/.006))*smooth(t/.0016)*smooth((d-t)/.14)
def dazzle(f):return gong(f,.72,1)
def fire():
 t=clock(1.06);y=np.zeros_like(t)
 for i in range(29):
  u=t-rng.uniform(.00,.82)**1.35
  fr=rng.uniform(420,4800)
  y+=(u>0)*np.sin(TAU*fr*u)*np.exp(-np.maximum(u,0)/rng.uniform(.0005,.0033))*rng.uniform(.12,.82)
 z=air(t,320,4300)*.46*np.exp(-t/.058)+.51*air(t,130,540)*np.exp(-t/.088)
 return y*.68+z*smooth(t/.004)
def river():
 t=clock(2.34); y=np.zeros((len(t),2))
 for c in range(2):
  y[:,c]=(.24*air(t,170,610)+.12*air(t,760,2250)+.095*air(t,1700,7900))*(.65+.25*np.sin(TAU*.83*t+c*2)+.14*np.sin(TAU*1.7*t+c*1.3))
 for j in range(465):
  u=clock(.062);fr=rng.uniform(480,1850)
  wave=np.sin(TAU*fr*(u+u*u*4))*np.exp(-u/.009)*smooth(u/.0027)
  loc=rng.uniform(0,2.30)
  add(y,wave*rng.uniform(.009,.092),loc,None,rng.uniform(-.94,.94))
 return y*(smooth(t/.32)*smooth((2.34-t)/.38))[:,None]
def sound():
 fx=np.zeros((N,2));ring=np.zeros_like(fx)
 # Pull the audience into the first word. Leave the middle of the question unpunctuated.
 add(fx,hit(122,.275,.85),.029,-13.2)
 add(fx,sweep(.34,.22,1.2,1),0,-20.4)
 add(ring,dazzle(1174.66),.056,-22,.17)
 add(fx,sweep(.40,.56,1.12,-1,.74),.399,-18.2)
 add(fx,gong(438,.173,2),.855,-24.5,.11)
 # A quiet gap for the storyteller, then bronze over a soft reverse wash.
 add(fx,sweep(.457,.75,.72,1,.52),2.972,-23)
 add(ring,gong(585.72,1.94),3.292,-18.9,-.14)
 add(ring,gong(291.6,1.27),3.301,-24,.04)
 add(fx,sweep(.332,.71,.82,-1,.66),3.975,-19.3)
 add(fx,hit(94,.37,1.43),4.224,-12.6)
 add(fx,gong(293,.217,2),4.233,-22,-.17)
 # Return and reveal, shift from foreground to the far plane.
 add(fx,sweep(.55,.62,1.44,1,.8),6.858,-17)
 add(fx,hit(148,.252,1.1),7.227,-15)
 # Match the cut at f299, lamps on the water, then principal wick f319-325.
 add(fx,sweep(.706,.59,.72,-1,1.5),9.559,-16.8)
 add(fx,hit(84,.53,.38),9.961,-14.45)
 add(fx,river(),9.791,-28)
 add(fx,fire(),10.642,-16.1,.11)
 add(fx,sweep(.383,.39,.77,1,.61),10.576,-19.2)
 add(ring,gong(1174.5,1.19,1),10.729,-19.5,-.16)
 add(ring,gong(1760,.86,1),10.824,-26.1,.36)
 add(fx,sweep(.35,.52,1.13,1,.76),11.759,-22.5)
 # Final word catches the same colour of light.
 add(fx,sweep(.552,.58,.88,-1,1.25),12.845,-20.5)
 add(ring,gong(880.4,1.35,1),13.185,-21.2,-.18)
 add(ring,gong(1319.6,.92,1),13.269,-24.8,.22)
 add(fx,hit(127,.235,.47),13.908,-16.7)
 s=fx+room(fx,.57,.01)*.148+ring+room(ring,1.53,.022)*.36
 s*=smooth((15-clock(15))/.205)[:,None]
 return s
if __name__=='__main__':
 fx=sound()
 print('SFX',level(rms(fx)),level(np.max(abs(fx))))
 fx.astype('<f4').tofile(D/'fx.raw')
 np.clip((fx+np.fromfile(D/'voice.raw','<f4').reshape(-1,2))*32767,-32767,32767).astype('<i2').tofile(D/'trial.pcm')
