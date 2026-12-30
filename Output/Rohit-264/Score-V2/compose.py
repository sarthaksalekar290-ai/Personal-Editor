"""Second Chance. Original, deterministic synthesized score for Sarthak's Rohit Short.
All note events, instruments and space are created here, with no outside audio samples.
"""
from cues import *
from math import pi
import sys, wave, subprocess as sp, numpy as np
sr=24000
N=int(round(duration*sr)); tau=2*pi
A=np.zeros((N,2)); room=np.zeros_like(A)
rng=np.random.default_rng(26413)
def seq(d):return np.arange(max(1,round(sr*d)))/sr
def env(t,x,y):return np.interp(t,x,y)
def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def note(n):return 440*2**((n-69)/12)
def noise(t,f,low=100):
 freq=np.fft.rfftfreq(len(t),1/sr)
 shape=np.exp(-(freq/f)**2)*(1-np.exp(-(freq/low)**2))
 z=np.fft.irfft(np.fft.rfft(rng.normal(size=len(t)))*shape,n=len(t))
 return z/(z.std()+1e-8)
def put(start,x,level,pan=0,send=.23):
 j=round(start*sr);k=max(0,-j);j=max(0,j);x=x[k:k+N-j]
 if len(x)<3:return
 x=x*level
 n=min(100,len(x));x[-n:]*=np.linspace(1,0,n)
 v=np.array([np.sqrt(1-pan),np.sqrt(1+pan)])
 y=x[:,None]*v
 A[j:j+len(x)]+=y
 if send:room[j:j+len(x)]+=y*send
def keys(st,n,d=.95,a=.7,p=0,pluck=False):
 # Modal struck string. Inharmonic partials and two subtly detuned unisons.
 t=seq(d+.29);f=note(n);base=t*tau*f
 damp=1.48*(f/280)**.35*(2.82 if pluck else 1)
 x=np.zeros(len(t))
 for j,g in enumerate(([1,.64,.29,.26,.11,.08,.05,.035] if pluck else [1,.52,.24,.132,.063,.038,.026,.012,.008,.004]),1):
  phase=base*j*(1+(.000055 if pluck else .00009)*j*j)
  vel=g*np.exp(-t*(damp*(1+(j-1)*.22)+.16*(j-1)**1.37))
  phi=rng.uniform(-.33,.33)
  x+=vel*(.63*np.sin(phase+phi)+.37*np.sin(phase*(1.00098 if not pluck else .99885)-phi*.67))
 x*= (1-np.exp(-t*(330 if pluck else 164)))*np.exp(-np.maximum(t-d,0)*20)
 # Soft hammer and key action
 x+=.08*noise(t,2050,230)*np.exp(-t*54)*smooth(t/.003)
 put(st,x,a,p,.30 if not pluck else .21)
def pl(st,n,a=.6,p=0,d=.24):keys(st,n,d,a,p,True)
def bow(st,n,d,a=.4,p=0,attack=.29,rel=.35,short=False,horn=False):
 # Pitched harmonic model. Slightly different vibrato and bow speed per player.
 t=seq(d+rel);f=note(n)
 partials=[1,.65,.58,.29,.22,.14,.09,.044,.029,.022,.015] if not horn else [.8,1,.69,.32,.12,.05,.03]
 if short:partials=[1,.75,.47,.26,.11,.09,.045]
 players=2 if short else 4
 for j in range(players):
  th=rng.random()*tau;rate=4.5+rng.uniform(-.45,.8)
  ph=tau*f*(1+(j-(players-1)*.5)*.0025+rng.normal()*.00034)*t+.00052*f*np.sin(tau*rate*t+th)+.0015*f*np.sin(tau*.52*t+th)
  ph+=th
  x=np.zeros(len(t))
  for k,g in enumerate(partials,1):
   val=g*np.exp(-((f*k)/2900)**2)
   x+=val*np.sin(ph*k+rng.uniform(-.48,.48))*(1+.043*np.sin(t*(4+k)+th))
  amp=smooth(t/(attack*(1+rng.uniform(-.15,.15))))*(1-smooth((t-d)/rel))
  if short:amp*=np.exp(-t*4.1)
  else:amp*=.81+.16*smooth(t/d)+.06*np.sin(t*3.24+th)
  x=x*amp
  put(st+rng.uniform(0,.008),x,a/np.sqrt(players),np.clip(p+(-1 if j%2 else 1)*.25,-.82,.82),.28)
def strings(s,d,nn,g=.31,attack=.29,rel=.34):
 for j,n in enumerate(nn):
  bow(s+j*.014,n,d,g*(1-.068*j),[-.24,.19,-.34,.34,.08][j%5],attack,rel)
def bass(st,n,d=.64,a=.75):
 t=seq(d+.14);ph=tau*note(n)*t+.24*(1-np.exp(-t*53))
 x=np.sin(ph)+.43*np.sin(2*ph+.07)+.20*np.sin(3*ph+.32)+.11*np.sin(4*ph)*np.exp(-t*4)
 put(st,x*(1-np.exp(-t*77))*(.56+.44*np.exp(-t*3.6))*(1-smooth((t-d)/.14)),a,0,.035)
def drum(st,a=.65,p=0,ty='kick'):
 t=seq(.64)
 if ty=='kick':
  x=np.sin(tau*(51*t+1.87*(1-np.exp(-t*51))+.85*(1-np.exp(-t*16))))*np.exp(-t*10.8)
  x+=.24*np.sin(tau*(106*t+1.41*(1-np.exp(-t*43))))*np.exp(-t*15)
  x+=.13*noise(t,2730,350)*np.exp(-t*97)
  put(st,x*smooth(t/.0016),a*1.55,p,.08)
 elif ty=='tom':
  ph=tau*(85*t+.68*(1-np.exp(-t*29)))
  x=(np.sin(ph)+.54*np.sin(1.47*ph)+.31*np.sin(2.11*ph+.5)+.1*np.sin(3.31*ph))*np.exp(-t*9.4)
  x+=.27*noise(t,1700,120)*np.exp(-t*57)
  put(st,x*smooth(t/.0018),a,p,.36)
 elif ty=='brush':
  x=noise(t,8500,4400)*np.exp(-t*32)+.51*noise(t,6000,2070)*np.exp(-t*64)
  put(st,x*smooth(t/.004),a*.34,p,.16)
 elif ty=='rim':
  x=noise(t,4450,890)*np.exp(-t*21)*.31+.5*np.sin(tau*219*t)*np.exp(-t*19)+.2*np.sin(tau*338*t)*np.exp(-t*34)
  put(st,x*smooth(t/.001),a*.82,p,.34)
def swell(st,d,a=.12,p=.08,rev=False):
 t=seq(d);x=.72*noise(t,2200,260)+.25*noise(t,8500,3000)
 z=t/d if not rev else 1-t/d
 x*=smooth(z)**2.6*(1-smooth((z-.95)/.05))
 put(st,x,a,p,.27)
def figure(st,step,nn,level=.6):
 for i,n in enumerate(nn):
  if n:
   k=level*(1,.54,.72,.41,.92,.56,.68,.62)[i%8]
   pl(st+step*i+rng.uniform(0,.009),n,k,.18 if i%2 else -.25,step*.82)
def groove(st,beat,count,drive=.7,busy=False):
 for i in range(count):
  s=st+i*beat
  if i%4==0:drum(s,drive)
  elif i%4==2:drum(s,drive*.85,-.14,'tom');drum(s+.012,drive*.5,.11,'rim')
  elif busy:drum(s,drive*.45,.18,'tom')
  if busy and i%4==1:drum(s+beat*.5,drive*.54)
  drum(s+beat*.5+rng.uniform(-.007,.008),drive*(.39 if busy else .27),.26,'brush')
  if busy:drum(s+beat*.75,drive*.145,-.35,'brush')
def phrase(events):
 for i,(st,n,d,g) in enumerate(events):keys(st,n,d,g,-.14 if i%2 else .19)
# I. A question, a freeze and the childhood theme. 88 BPM
b=60/88
bass(.015,38,1.34,.72);drum(0,1.08);strings(.02,1.45,[50,57,65],.19,.28,.62)
phrase([(.04,62,.89,.81),(.71,57,.54,.52),(1.42,64,1.35,.45)])
swell(.35,.74,.084);pl(.37,50,.39,-.19);drum(.72,.51,.13,'tom')
strings(1.42,1.19,[57,64],.14,.22,.39)
bass(2.63,34,1.21,.58);strings(2.63,1.22,[50,57,60],.245,.2,.45)
phrase([(2.68,62,.89,.62),(3.34,69,.88,.41),(4.02,65,1.12,.72),(4.74,64,.85,.43)])
drum(2.64,.66);pl(3.68,53,.45,.31);bass(4,36,.92,.54);drum(4.03,.64,-.23,'tom')
strings(3.95,1.25,[48,55,64],.23,.2,.45);swell(4.59,.89,.081)
# Family score, conversational piano and a two-part pizzicato answer.
for st,nn in [(5.47,[46,53,57,62]),(8.21,[41,48,57,60]),(10.91,[50,57,60,64]),(13.62,[43,50,58,65]),(15.01,[45,52,57,62])]:
 d=2.52 if st<13 else 1.28
 strings(st,d,nn,.178 if st!=10.91 else .13,.31,.52)
 keys(st,nn[0],d,.43,-.12);keys(st+.055,nn[1],1.07,.33,.18)
phrase([(5.53,65,1.32,.84),(6.18,62,.91,.43),(6.89,57,1.34,.62),(7.91,60,.54,.41),(8.31,62,.9,.64),(8.95,60,.63,.54),(9.63,57,1.28,.62),(10.33,55,.7,.4),(10.98,53,1.82,.73),(11.62,57,1.22,.41),(12.3,52,1.38,.54),(13.68,50,.79,.48),(14.01,62,.85,.72),(14.39,64,1,.43),(14.76,65,1.32,.63),(15.92,69,1.14,.53)])
figure(8.54,.34,[53,60,57,65,53,60,55],.37)
drum(9.62,.26,.17,'tom')
swell(15.75,.845,.12);bass(15.77,33,.7,.46)
# II. Return and the dropped catch. Twelve beats to the second chance.
q=(28.295-22.489)/12
for j,(nn,bs,ar) in enumerate([([50,57,64,65],38,[50,57,62,64,50,None,62,57]),([46,53,57,62],34,[46,53,57,62,53,57,65,62]),([43,50,58,62],31,[43,50,55,62,50,58,62,65])]):
 st=22.489-q*(12-j*4)
 strings(st,q*3.82,nn,.235+.025*j,.22,.39)
 figure(st,q/2,ar,.43+.036*j)
 bass(st,bs,q*1.46,.64);bass(st+2*q,bs+12,q*.73,.39);bass(st+q*3.5,bs,q*.35,.39)
 groove(st,q,4,.63+.07*j)
 for k in [0,1.5,3]:bow(st+k*q,bs+12,q*.43,.36,-.14,.042,.15,True)
phrase([(16.6,62,1,.73),(17.58,64,1,.44),(18.61,65,1.04,.47),(19.99,69,.88,.42),(20.61,67,.88,.53),(21.56,65,.81,.49),(21.97,64,.66,.47)])
swell(21.57,.89,.115,-.3)
for i in range(8):
 st=22.489+i*q
 drum(st,.73 if i%2==0 else .57)
 drum(st+q*.34,.39,-.16,'tom')
 pl(st+q*.5,[57,62,57,65,58,62,65,69][i],.46,.21 if i%2 else -.21,.16)
 bow(st,[50,50,53,53,55,55,57,57][i],q*.47,.39,-.14,.037,.16,True)
 if i%2==1:drum(st+.75*q,.24,.28,'brush')
bass(22.49,33,1.75,.73);bass(24.424,31,1.77,.71)
strings(22.46,1.85,[45,53,57,62],.237,.22,.3)
strings(24.404,1.82,[43,50,58,65],.286,.16,.4)
bow(23.32,64,2.89,.16,.31,1.07,.22)
bow(24.37,69,2.45,.17,-.3,.95,.48)
bow(25.42,74,1.49,.13,-.09,.94,.37)
swell(24.62,1.77,.146);strings(26.32,.83,[45,52,62,64],.208,.13,.17)
keys(26.36,64,.91,.49,.13)
swell(27.89,.41,.07,-.16)
# III. Second chance, century, 264. F major lifts out of the minor motif.
swell(28.29,1.07,.12,.2,True);drum(28.3,.91)
bass(28.295,29,1.56,.72);strings(28.27,1.99,[48,53,57,67],.251,.18,.45)
phrase([(28.304,65,1,.75),(28.82,69,.84,.46),(29.36,72,.88,.43),(29.88,67,.67,.49)])
q=(35.135-30.43)/8
for k,(n,nn,ar) in enumerate([(38,[50,57,60,64],[50,57,62,64]),(34,[46,53,57,62],[46,53,57,65]),(31,[43,50,58,62],[43,50,58,65]),(36,[48,55,60,65],[48,55,60,64])]):
 st=30.43+q*2*k
 bass(st,n,q*1.57,.59+.039*k)
 strings(st,q*1.8,nn,.18+.034*k,.23,.29)
 figure(st,q/2,ar,.51)
 for j in range(4):
  bow(st+j*q/2,n+12 if j%2==0 else n+19,q*.29,.32,-.22,.03,.13,True)
  if k>1:pl(st+.25*q+j*q/2,ar[j]+12,.26,.29,.12)
groove(30.43,q,4,.63);groove(30.43+4*q,q,4,.77,True)
for i in [0,.5,1,1.5,1.75]:drum(35.135-(2-i)*q,.42+i*.084,.08,'tom')
swell(33.27,1.87,.137,-.05)
def openF(st,d,drive):
 drum(st,drive);bass(st,29,d-.21,.84*drive)
 strings(st,d-.18,[41,48,57,60,67],.34*drive,.125,.27)
 bow(st+.02,53,d-.29,.25*drive,-.19,.17,.37,False,True)
 bow(st+.04,60,d-.32,.16*drive,.23,.19,.35,False,True)
 swell(st,d*.78,.177*drive,.07,True)
 keys(st,65,d*.79,.81*drive,-.15);keys(st+.024,72,d*.77,.44*drive,.22)
openF(35.135,2.1,1.02)
for i,n in enumerate([53,60,65,69,60,67,65]):pl(35.15+i*.274,n,.51,-.27 if i%2 else .18,.21)
drum(36.25,.58,-.12,'tom');drum(36.67,.42,.25,'rim')
# IV. Recall before the record. Reintroduce the opening music, now with resolution.
phrase([(37.61,62,1.52,.82),(38.38,57,1.22,.64),(39.17,64,1.31,.51),(40.43,65,1,.69),(41.27,69,1.02,.57),(41.98,67,.86,.54),(42.39,64,.59,.42)])
strings(38.06,2.14,[50,57,64],.157,.5,.42)
strings(40.374,1.33,[46,53,57,62],.22,.21,.36)
strings(41.72,1.04,[48,55,60,64],.265,.18,.38)
bass(40.39,34,1.16,.59);bass(41.75,36,.96,.65)
figure(40.42,.302,[46,53,57,62,48,55,60,64],.52)
drum(40.43,.46);drum(41.35,.54,.17,'tom');drum(41.80,.58);drum(42.4,.51,-.22,'tom')
swell(41.12,1.73,.12)
openF(42.84,1.84,.945)
groove(42.84,.469,4,.54)
keys(43.72,69,.92,.47,.21)
# V. Team comparison, final lift, question on camera.
q=(49.45-44.711)/8
for j,(n,nn,ar) in enumerate([(38,[50,57,60,65],[50,57,62,None,53,57,65,62]),(31,[43,50,58,65],[43,50,58,None,50,58,62,None])]):
 st=44.711+4*q*j
 strings(st,4*q-.07,nn,.196,.3,.46)
 bass(st,n,q*1.5,.6);bass(st+2*q,n,q*1.35,.51)
 figure(st,q/2,ar,.51);groove(st,q,4,.56)
phrase([(44.84,62,1.2,.52),(45.88,60,1,.43),(47.15,58,1.08,.63),(48.58,62,1.32,.61)])
bow(48.23,65,1.51,.183,-.06,.32,.31)
q=(52.12-49.45)/6
for j,(n,nn,ar) in enumerate([(34,[46,53,57,62],[46,53,57,62,65,69]),(36,[48,55,60,65],[48,55,60,67,65,64])]):
 st=49.45+q*3*j
 strings(st,q*2.8,nn,.22+.05*j,.18,.29)
 bass(st,n,q*2.65,.67);figure(st,q/2,ar,.54)
 for i in range(3):bow(st+i*q,n+12,q*.43,.32,-.18,.05,.18,True)
groove(49.45,q,6,.64,True);swell(50.99,1.13,.127,.22)
openF(52.12,1.54,.90);pl(52.6,69,.47,.24);pl(53.05,67,.4,-.15)
strings(53.6,2.67,[48,53,57,60],.136,.44,.72)
phrase([(53.66,65,1.43,.72),(54.34,60,1.1,.55),(55.01,57,1.27,.63),(55.73,60,.89,.39),(56.01,53,1.07,.62),(56.08,65,.93,.42)])
# Stereo early reflections and an original generated plate tail
def conv(x,h):
 L=1<<int(np.ceil(np.log2(len(x)+len(h)-1)))
 return np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L)[:len(x)]
for i in range(2):
 t=seq(1.8)
 ir=noise(t,4600,165)*np.exp(-t*4.7)*smooth((t-.019)/.052)
 ir=ir/np.linalg.norm(ir)*.83
 for dt,val in zip([.021,.037,.063,.078,.119,.183,.264,.392],[.35,.25,.18,-.17,.16,.14,.1,.08]):
  ir[round((dt+rng.uniform(-.004,.004))*sr)]=val
 A[:,i]+=conv(room[:,i]*.88+room[:,1-i]*.37,ir)
# Level control follows the scene map. Intensity is also expressed in density, register and duration.
t=np.arange(N)/sr
energy=np.interp(t,[x[0] for x in points],[x[2] for x in points])
def gate(a,b,c,d):
 return 1-smooth((t-a)/(b-a))*(1-smooth((t-c)/(d-c)))
cuts=gate(26.92,27.36,27.89,28.29)*gate(37.10,37.30,37.5,37.76)
cuts*=smooth(t/.015)*(1-smooth((t-56.52)/.78))
g=10**((energy-5)*.59/20)
m=np.mean(A**2,1);w=round(.67*sr)
sums=np.cumsum(np.pad(m,(w,w+1),'reflect'))
rms=np.sqrt(np.maximum(1e-6,(sums[2*w:2*w+N]-sums[:N])/(2*w)))
amp=g*cuts*(.56/np.maximum(.23,rms))**.66
A*=amp[:,None]
def save(name,a):
 with wave.open(str(here/name),'wb') as out:
  out.setnchannels(2);out.setsampwidth(3);out.setframerate(sr)
  x=np.int32(np.clip(a,-1,1)*8388607).astype('<i4');out.writeframes(x.view('uint8').reshape(-1,4)[:,:3].tobytes())
A=A/np.max(abs(A))*.855
save('Composition.wav',A)
print('Original score ready',round(len(A)/sr,4),round(20*np.log10(np.std(A)),1),'dBFS RMS')

