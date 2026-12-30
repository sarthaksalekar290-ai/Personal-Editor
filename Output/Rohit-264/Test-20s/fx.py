from pieces import *
import wave, re
rng=np.random.default_rng(15132014)
score=lab.parent/'Score-V2'
N=20*sr
tm=np.arange(N)/sr
bus=np.zeros((N,2))
events=[]
pi=np.pi
def at(d):
 return np.arange(round(sr*d))/sr
def g(d):
 return 10**(d/20)
def nz(t,lo,hi,slope=2):
 n=len(t)
 freq=np.fft.rfftfreq(n,1/sr)
 h=np.exp(-(freq/hi)**slope)*(1-np.exp(-(freq/lo)**slope))
 x=np.fft.irfft(np.fft.rfft(rng.normal(size=n))*h,n)
 return x/(np.std(x)+1e-9)
def band(t,hz,bw):
 xx=rng.normal(size=len(t))
 mask=np.exp(-.5*((np.fft.rfftfreq(len(t),1/sr)-hz)/bw)**2)
 u=np.fft.irfft(np.fft.rfft(xx)*mask,len(t))
 return u/max(.00001,u.std())
def lay(fr,x,level,p,what,offset=0,sweep=0,depth=0.05):
 if what in ('mechanical key','ratchet','shutter body','card flick'):
  level+= (5.9 if what=='mechanical key' else 5.1 if what=='ratchet' else 3.2)
  p*=1.58
  depth=.325
  # Press the short peaks, then add a quiet, bright room reflection to the mechanism.
  x=np.tanh(x/(np.std(x)*4.3))
  h=np.diff(x,prepend=0)
  x=x+.26*h+.14*np.roll(h,round(.0131*sr))+.108*np.roll(h,round(.022*sr))
 if what=='short bass cushion':
  level+=2.3
 if what=='pull-back swish' or what=='rising swish':
  level-=2.55 if 17<fr<200 else 1.2
  depth=.24
 if what=='thin metallic tail':level+=1.35
 x=x/max(1e-7,np.max(abs(x)))
 m=len(x)
 x=x*np.minimum(1,at(m/sr)*2200)*np.minimum(1,np.arange(m)[::-1]/160)
 pans=p+sweep*(np.linspace(-1,1,m))
 pan=np.clip(pans,-.88,.88)
 pair=np.array([x*np.sqrt(1-pan),x*np.sqrt(1+pan)]).T
 pair[:,1]+=depth*np.roll(x,219)*np.minimum(1,np.arange(m)/240)
 pair[:,0]+=depth*np.roll(x,337)*np.minimum(1,np.arange(m)/340)
 j=round(sr*(fr/fps+offset))
 a=max(j,0);b=min(j+m,N)
 bus[a:b]+=pair[a-j:b-j]*g(level)
 events.append((round(fr,2),round(a/sr,4),round(b/sr,4),what,level,round(p,3)))
def knock(f,level=-15,base=84,tail=.23,pan=0):
 t=at(tail*1.35)
 phase=2*pi*(t*base*.8+base*.003*(1-np.exp(-105*t))+base*.028*(1-np.exp(-19*t)))
 body=(np.sin(phase)+.29*np.sin(phase*2+.5)+.115*np.sin(phase*3))*np.exp(-t*4/tail)
 low=.58*np.sin(2*pi*t*(base*.74))*np.exp(-t*4.4/tail)
 vel=.11*nz(t,185,810)*np.exp(-t*55)
 x=np.tanh(1.35*(body+low+vel))*np.minimum(1,t*450)
 lay(f,x,level,pan,'short bass cushion',depth=.014)
def click(f,db=-19,k=1,p=0,rel=.033,rattle=1):
 # A switch travels down, the spring follows, and the casing answers.
 t=at(.158)
 x=np.zeros_like(t)
 for j,(dt,v) in enumerate([(0,1),(.0038,.36),(rel,.52*rattle),(rel+.0091,.14*rattle)]):
  s=t-dt;u=s.clip(min=0)
  r=k*(1 if j==0 else 1.18 if j==2 else .87)
  edge=nz(t,2800*r,13050)*np.exp(-u*515)*1.12
  snap=(band(t,3500*r,910)*.61+band(t,1210*r,425)*.78)*np.exp(-u*191)
  box=sum(w*np.sin(2*pi*u*hz*r+.15)*np.exp(-u*dec) for hz,w,dec in [(427,.68,81),(737,.43,117),(1133,.56,169),(2060,.34,152),(5645,.29,201)])
  x+=v*(edge+snap+box)*np.minimum(1,u*12600)
 x+=.04*nz(t,150,5500)*np.exp(-t*24)
 lay(f,x,db,p,'mechanical key',depth=.18)
def shutter(f,level,p=0,high=1):
 click(f,level,high*.90,p,.046,1.15)
 click(f+1.65,level-4,high*1.33,p+.11,.016,.9)
 t=at(.14)
 x=(nz(t,640,4920)+band(t,620,175)*1.64)*np.exp(-t*24)*(np.cos(t*72)**4)
 lay(f+.23,x,level-2,p,'shutter body',depth=.13)
def whoosh(f,db=-16,up=False,d=.27,p=0,w=.36,sharp=1):
 # Air velocity crests on the chosen frame with a short, asymmetric release.
 t=at(d);u=t/d
 c=.61 if up else .405
 env=np.exp(-.5*((u-c)/np.where(u<c,.194,.127 if up else .211))**2)*np.sin(pi*u)**.66
 v=u if up else 1-u
 n1=nz(t,130,630*sharp)
 n2=nz(t,680,2850*sharp)
 n3=nz(t,3800,9800)
 reeds=np.zeros_like(t)
 for hz in [106,154,253,415,731,1170,1630]:
  q=hz*(1.6 if up else 1)*sharp
  u0=np.log2(hz/106)/4.0
  reeds+=band(t,q,.22*q)*np.exp(-.5*((v-u0)/.165)**2)*(.82-.45*u0)
 chirp=np.sin(2*pi*np.cumsum((87+187*v**1.9)*sharp)/sr)
 layer=.58*n1+.32*n2*(v+.27)+.074*n3+1.10*reeds+.20*chirp
 x=np.tanh((layer+.155*n3+.08*nz(t,1900,6150))*.76)*env
 lay(f,x,db,p,'rising swish' if up else 'pull-back swish',-c*d,w,.17)
def pop(f,db=-20,p=0,k=1):
 t=at(.12)
 h=2*pi*(t*347+2.33*(1-np.exp(-162*t)))*k
 x=(np.sin(h)+.3*np.sin(1.94*h)+.43*nz(t,1040,5000)*np.exp(-110*t))*np.exp(-t*84)*np.minimum(1,t*1300)
 lay(f,x,db,p,'compact pop',depth=.14)
def ticks(f,lev,speed=1,pan=0):
 t=at(.124/speed);x=np.zeros_like(t)
 for j,at0 in enumerate([.001,.018,.0305,.039,.061,.089]):
  u=(t-at0/speed).clip(min=0)
  x+=(.78**j)*(band(t,2200+220*j,1000)+.7*nz(t,340,7400)+.74*band(t,650,175))*np.exp(-u*410)*(u>0)
 lay(f,x,lev,pan,'ratchet',0,.23,.19)
def paper(f,level,p=0):
 t=at(.257)
 env=np.sin(np.pi*t/.257)**1.36
 skin=nz(t,750,7900)*(.58+.3*np.sin(115*t)+.18*np.sin(451*t))
 dry=nz(t,163,2400)
 x=(dry+.62*skin)*env
 for dt in [.067,.091,.114,.126,.135,.158,.19]:
  s=np.maximum(t-dt,0)
  x+=1.4*nz(t,3200,12700)*np.exp(-s*536)*(s>0)
 lay(f,x,level,p,'card flick',-.11,.34,.14)
def ping(f,db=-22,hz=1397,p=.09):
 t=at(.53)
 x=0
 for freq,w,r in [(1,1,11),(2.013,.28,16),(3.19,.15,21),(4.58,.12,36),(6.22,.066,45)]:
  x+=w*np.sin(2*pi*hz*freq*t)*np.exp(-r*t)
 x+=.19*nz(t,1530,9600)*np.exp(-230*t)
 lay(f,x*np.minimum(1,t*1800),db,p,'thin metallic tail',depth=.20)
def build():
 # The opening's grouped keystrokes have different intervals, intensity and stereo positions.
 knock(.18,-14.6,76,.325)
 whoosh(1.15,-17.6,False,.15,-.11,.29,.91)
 click(2.45,-19.4,.94,-.18,.024)
 click(5.63,-21.1,1.19,.17,.026)
 ticks(8.63,-23.1,1,.14)
 whoosh(18.4,-15.9,False,.274,.015,-.49,.97)
 knock(19.45,-18.8,89,.155)
 click(20.2,-20.3,.81,-.29)
 ticks(22.7,-22.3,.8,-.18)
 click(25.13,-18.6,1.06,-.07,.021)
 pop(26.55,-22,-.09,.91)
 whoosh(33.4,-20,True,.157,.04,.38,1.25)
 # Graphic freeze and the return to face cam.
 knock(34.15,-16.4,74,.21)
 ticks(48.8,-22.2,.92,.25)
 shutter(52.94,-18.5,.08,.96)
 whoosh(77.8,-16.5,True,.294,-.05,-.34,.88)
 knock(79.0,-16.6,83,.235)
 click(81.5,-23.4,.86,-.19,.024)
 click(90.9,-20.4,.91,-.14,.018,.75)
 click(101.4,-22.9,1.05,.12)
 whoosh(119.02,-16.5,False,.284,-.09,.42,.95)
 click(115.43,-18.5,.84,-.18,.026)
 ticks(118.3,-21.7,.98,-.12)
 click(121.03,-18.7,1.15,.16,.019)
 ping(122.63,-24.3,1318.51,.13)
 click(123.9,-22.2,.94,.07,.022,.68)
 # The A/B transition already has its own directional blur. Pan the texture along that arc.
 whoosh(163.58,-16.6,False,.222,0,.54,1.25)
 knock(164.04,-17.8,77,.219)
 whoosh(173.25,-22.7,True,.167,-.05,-.28,1.03)
 click(177.6,-18.7,.76,-.27,.025)
 click(180.7,-22.0,.98,-.14,.036)
 click(187.25,-20.5,1.21,.32,.026)
 ticks(190.1,-23.6,1.37,.12)
 click(198.8,-21.3,.9,-.2)
 whoosh(205.3,-16.7,False,.285,.02,.41,.90)
 knock(207.1,-18.6,88,.161)
 click(210.7,-20.1,1.0,.05,.021)
 ticks(213.26,-23.2,.86,.23)
 # The cricket inserts retain the bat contact, with a shorter prepared breath before it.
 whoosh(246.4,-17.9,True,.24,.03,.43,.92)
 knock(248,-17.7,86,.18)
 whoosh(260.8,-23.4,False,.163,.08,.44,1.26)
 click(276.33,-25.2,.78,-.18)
 ticks(316.7,-25.8,1.16,.16)
 # Pull the soundstage back for the quieter family section.
 whoosh(327.4,-18.8,False,.237,-.04,-.38,.82)
 knock(328.2,-18.5,71,.224)
 click(346.2,-24.3,.77,-.16,.027)
 whoosh(376,-25.1,True,.338,-.02,.19,.84)
 click(388.5,-24.1,.78,.23,.031,.45)
 paper(409,-18.7,-.1)
 knock(412.5,-18.1,94,.179)
 click(426.6,-24.5,.92,-.17,.035)
 for f,db,pan,k in [(453,-23,.29,1.18),(460,-24,.0,.99),(467,-22.8,-.21,.88)]:
  pop(f,db,pan,k)
  click(f+.68,db-2,k,pan,.022,.67)
 whoosh(497.9,-16.8,False,.244,-.045,.38,.86)
 knock(498.15,-16,76,.22)
 whoosh(509.9,-19.5,True,.182,.07,-.29,1.1)
 paper(513,-20,.11)
 shutter(519.82,-18.5,-.08,.93)
 ping(522,-24.2,1567.98,.1)
 click(535.9,-23.3,1.1,.11)
 whoosh(588.9,-18.3,False,.21,-.06,.47,.95)
 knock(589.37,-18,82,.19)
def write(name,x):
 if np.max(abs(x))>=1:raise ValueError(np.max(abs(x)))
 with wave.open(str(lab/name),'wb') as w:
  w.setparams((2,3,sr,len(x),'NONE','NONE'))
  w.writeframes(np.rint(x*8388607).astype('<i4').view('uint8').reshape(-1,4)[:,:3].tobytes())
def mix():
 build()
 # Use all the existing cricket foley and match the original dialogue and score stems at unity.
 old=pcm(score/'SFX-Plus-2.2dB.wav',20)
 old*=np.interp(tm,[0,.29,.36,.68,.75,1.1,3,8,13.5,13.65,14.2,14.9,15.7,16.83,16.95,17.29,17.46,18,20],[1,1,.18,.18,1,1,1,1,1,.44,.48,.87,.90,1,.52,.56,.68,1,1])[:,None]
 out=old+bus
 out[-384:]*=np.linspace(1,0,384)[:,None]
 print('Peak FX',np.abs(out).max())
 write('TestFX.wav',out)
 with (lab/'cues.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['reference frame','start','finish','effect','peak','balance']);w.writerows(sorted(events))
 graph='amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.768:attack=4:release=70:level=0:latency=1,atrim=end_sample=960000,afade=t=out:st=19.996:d=0.004'
 args=[ff,'-nostdin','-v','error','-y']
 for k in [score/'Dialogue.wav',lab/'TestFX.wav',score/'Music.wav']:args+=['-t','20','-i',str(k)]
 sp.run(args+['-filter_complex',graph,'-ar','48000','-c:a','pcm_s24le',str(lab/'testMix.wav')],check=True)
def meter(path):
 msg=sp.run([ff,'-nostdin','-hide_banner','-nostats','-t','20','-i',str(path),'-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace').split('Summary:')[-1]
 fn=lambda name:float(re.search(name+r':\s+([-0-9.]+)',msg).group(1))
 print(path.name,fn('I'),'LUFS',fn('Peak'),'dBTP',flush=True)
if __name__=='__main__':
 mix()
 for p in [v3,score/'SFX-Plus-2.2dB.wav',score/'Music.wav',lab/'TestFX.wav',lab/'testMix.wav']:meter(p)
 from listen import make
 make('listenA',[(lab/'testMix.wav',0,20,0)])
 make('listenFX',[(lab/'TestFX.wav',0,20,0)])

