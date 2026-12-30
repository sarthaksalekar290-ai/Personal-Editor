from palette import *
def pitch(m):return 440*2**((m-69)/12)
def lead(note,d,pluck=.75,meend=0):
 t=clock(d);f=pitch(note)
 p=TAU*f*(t+.003*.022*(1-np.exp(-t/.022))-.065*meend*.058*(1-np.exp(-t/.058)))+.033*np.sin(TAU*t*4.78)*(1-np.exp(-t/.22))
 signal=np.zeros_like(t)
 # Soft paired strings. Attacks decay much faster than the body of the note.
 for i in range(1,max(4,min(18,int(8400/f)))):
  phase=(i+.000041*i**3)*p
  a=(.9/i**1.03)*np.sin(i*pi*.22)*(.67+.33*np.cos(f*i*.010))
  signal+=a*(np.cos(phase+.0026*i)+.48*np.cos(phase*1.0020+.31))*np.exp(-t*(1.7+(.39/float(pluck))*i**1.28))
 signal+=.022*air(t,1500,6200)*np.exp(-t/.011)+.07*air(t,350,900)*np.exp(-t/.022)
 return signal*smooth(t/.0028)*smooth((d-t)/.155)
def ensemble(note,d):
 t=clock(d);w=np.zeros((len(t),2));f=pitch(note)
 for j in range(4):
  det=[-.0052,-.0014,.0026,.0060][j]
  vib=rng.uniform(.0019,.0030)
  p=TAU*f*(t*(1+det)+vib*np.sin(TAU*rng.uniform(4.5,5.1)*t+rng.uniform(-3,3))/30+.000124*np.sin(TAU*.59*t+j))+rng.uniform(-3,3)
  z=np.zeros_like(t)
  for k in range(1,9):
   z+=np.sin(p*k+rng.uniform(-.38,.38))*[0,1,.54,.34,.185,.081,.049,.036,.015][k]*min(1.,(1240/(k*f))**2)*(1+.058*np.sin(TAU*rng.uniform(.6,1.3)*t+k))
  z=z*(.85+.15*np.sin(TAU*.57*t+j))+air(t,460,2640)*.008
  w+=both(z,[-.72,.45,-.21,.77][j])
 return w*(smooth(t/.46)*smooth((d-t)/.88)*(.84+.15*np.sin(pi*t/d)))[:,None]
def resonance(n,span):
 t=clock(span);f=pitch(n);a=2*pi*f*t
 return (np.sin(a)+.55*np.sin(2*a+.02)+.23*np.sin(a*3-.65)+.1*np.sin(4*a+.24))*smooth(t/.045)*np.exp(-t*.83)*smooth((span-t)/.51)
def score():
 p=np.zeros((N,2));s=np.zeros_like(p);b=np.zeros_like(p)
 # 96 BPM. Answer the first phrase in the upper register as the lamps come on.
 grid=.625
 for k,(root,chord) in enumerate([(38,[50,57,64,66]),(35,[50,57,62,66]),(31,[50,55,59,66]),(33,[52,57,62,64]),(31,[50,57,59,62]),(38,[50,57,62,66])]):
  start=2.5*k
  for i,n in enumerate(chord):
   x=ensemble(n,3.61+.044*i)
   add(s,x,start-.405+i*.032,[-15.25,-14.8,-16.0,-16.3][i]+[0,-.65,-.6,-.4,1,0][k])
  add(b,resonance(root,2.96),start+.021,-12)
  add(b,resonance(root+12,2.35),start+.046,-19)
  if k<5:
   add(b,resonance(root+7,1.46),start+1.869,-19.4)
 # Start, pitch, relative strength, slide
 line=[(0,57,-3,0),(.51,62,-2,0),(1,64,-3,0),(1.55,66,0,.36),(2.56,69,-3,.15),(3.08,66,-5,0),
 (4,59,-2,0),(4.51,62,-4,0),(5,66,-5,.15),(6,62,-5,0),(7.02,57,-4,0),(7.53,59,-5,0),
 (8,62,-1,0),(8.54,66,-3,.18),(9.06,69,-2,.45),(10.05,71,-4,0),(10.56,69,-4,0),(11.03,66,-3,0),
 (12,64,-1,-.13),(12.51,62,-2,0),(13.06,57,-4,0),(14.05,59,-3,0),(14.52,62,-3,0),(15.05,64,-3,0),
 (16.03,67,-1,.26),(16.52,71,-3,.23),(17.05,74,-3,0),(18,71,-4,0),(18.55,69,-4,0),(19.06,66,-4,.13),
 (20,64,-2,0),(20.49,66,-4,0),(21.04,69,-3,.18),(21.55,64,-1,0),(22.07,62,-1.5,-.22),(22.1,50,-5,0)]
 for i,(q,n,v,slide) in enumerate(line):
  pos=.064+q*grid+rng.uniform(-.009,.009)
  add(p,lead(n,1.78,rng.uniform(.73,1.05),slide),pos,-10+v,.22*np.sin(i*1.45))
  if q%4<.12:add(p,lead(n-12,2.01,.63,0),pos+.018,-16,.17)
 for bar in (1,2,3,4):
  for beat,velocity in [(0,-19),(1.61,-24),(2,-21.3),(3.5,-25.4)]:
   add(b,hit(108 if beat==0 else 155,.254,.21),bar*2.5+beat*grid+.033,velocity,.11)
 # Separate reflections on instrumental and bowed strings.
 p=p+.48*room(p,2.32,.029,4400)
 s=s+.32*room(s,1.76,.039,3700)
 def setr(x,r):return x*db(r)/rms(x)
 z=setr(p,-4.55)+setr(s,-4.85)+setr(b,-5.6)
 v=np.fromfile(D/'voice.raw',dtype='<f4').reshape(-1,2)
 e=np.sqrt((v.reshape(-1,480,2)**2).mean((1,2)))
 active=np.clip((level(e)+38)/19,0,1)
 w=np.hanning(44);w/=w.sum()
 duck=np.interp(np.arange(N)/480+.75,np.arange(len(e)),np.convolve(active,w,mode='same'))
 t=clock(15)
 lift=np.interp(t,[0,1.35,2.98,3.4,4.3,6,7.5,8.2,9.45,9.99,11.74,12.25,13.83,15],[-.6,-.5,-.65,-1.75,-.4,0,.25,1.,.38,-.8,1.15,.1,.77,-.4])
 z=z*(db(lift-3.25*duck)*smooth(t/.15)*smooth((15.-t)/.815))[:,None]
 return setr(z,-31.3)
if __name__=='__main__':
 m=score()
 print('BGM',level(rms(m)),level(np.max(abs(m))))
 m.astype('<f4').tofile(D/'music.raw')
 np.clip((m+np.fromfile(D/'voice.raw','<f4').reshape(-1,2)+np.fromfile(D/'fx.raw','<f4').reshape(-1,2))*32767,-32767,32767).astype('<i2').tofile(D/'trialB.pcm')
