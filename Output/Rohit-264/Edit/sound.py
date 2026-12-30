from plan import *
import numpy as np, subprocess as sp,sys,wave,math
sr=48000
ff=sys.argv[1]
raw=next((home.parents[2]/'Raw Footage').glob('Rohit*.mp4'))
n=round(sr*N/fps)
src=np.frombuffer(sp.check_output([ff,'-loglevel','error','-i',str(raw),'-vn','-ac','1','-ar','48000','-f','f32le','-']),'<f4')[:n]
def write(name,x):
 with wave.open(str(home/name),'wb') as f:
  f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr)
  f.writeframes(np.int16(np.clip(x,-1,1)*32765).tobytes())
# Slow clip gain, centered over existing edits. Keep all sync points and room pauses.
cues=[(0,1.6),(3,2.4),(6.2,2.45),(10.4,3.35),(11.7,5),(14,6.25),(17.2,4.85),(20.8,6.1),(22.13,4.28),(22.37,0.25),(23.85,1.27),(24.54,5.3),(27.64,5.5),(28.3,2.83),(30.3,3.65),(31.45,4.8),(32.81,3.41),(34.7,5.8),(37.26,4.9),(38.63,2.65),(39.99,3.54),(40.56,6.65),(41.6,5.9),(42.52,3.83),(44.7,3),(47.47,4.4),(49.6,4.87),(51.51,5.88),(53.6,4.01),(55.1,4.22),(56.5,3.93)]
a,b=zip(*cues)
gain=10**(np.interp(np.arange(n)/sr,a,b)/20)
voice=src*gain
# Soft knee on the very highest excursions, followed by a lookahead limiter on the mix.
def soft(a,k,ceil):
 return np.sign(a)*(np.minimum(k,abs(a))+(ceil-k)*np.tanh(np.maximum(abs(a)-k,0)/(ceil-k)))
voice=soft(voice,.59,.85)
write('Voice.wav',np.column_stack((voice,voice)))
sfx=np.zeros((n,2));rng=np.random.default_rng(13264);twopi=2*np.pi
events=[]
def timebase(d):return np.arange(round(d*sr))/sr
def noise(t,hz,low=0):
 m=len(t);f=np.fft.rfftfreq(m,1/sr)
 spectrum=np.fft.rfft(rng.standard_normal(m))*np.exp(-np.power(f/hz,2))*(1-np.exp(-np.power(f/max(1,low),2)))
 x=np.fft.irfft(spectrum,n=m);return x/max(np.std(x),1e-9)
def place(f,x,db,pan,name):
 start=round(f*sr/fps);count=min(len(x),n-start)
 y=x[:count]/np.max(np.abs(x))*10**(db/20)
 y[-128:]*=np.linspace(1,0,128)
 sfx[start:start+count,0]+=y*math.sqrt(1-pan);sfx[start:start+count,1]+=y*math.sqrt(1+pan)
 events.append((f,round(f/fps,3),name,db))
def tap(i,db=-21,k=1,pan=0):
 t=timebase(.43)
 x=noise(t,6900,1900)*np.exp(-t*196)+noise(t,1700,320)*np.exp(-t*63)*.46
 for h,v,m in [(183,.71,30),(429,.98,48),(772,.51,60),(1637,.38,99),(2554,.36,114)]:
  x+=v*np.sin(twopi*h*t*k)*np.exp(-t*m)
 x*=np.minimum(1,t*4200)
 for dt in [.034,.063,.089]:x+=np.roll(x,round(dt*sr))*.074
 place(i,x,db,pan,'Willow contact')
def air(i,d,db,pan=0):
 t=timebase(d)
 x=(noise(t,1120,180)*.54+noise(t,332,80))*np.sin(t*np.pi/d)**2
 place(i,x,db,pan,'Air')
def weight(i,db=-22):
 t=timebase(.44)
 x=np.sin(twopi*(66*t+1.85*(1-np.exp(-64*t))))*np.exp(-12*t)+noise(t,270,55)*.18*np.exp(-24*t)
 place(i,x*np.minimum(t*600,1),db,0,'Soft landing')
def coin(i,p):
 t=timebase(.34);x=noise(t,3400)*np.exp(-t*180)
 for f in [1307,2281,3303,5033]:x+=np.sin(t*twopi*f*(1.04+p*.28))*np.exp(-t*28)*.31
 place(i,x*np.minimum(1,t*3700),-26,p,'Coin')
def paper(i):
 t=timebase(.35)
 x=noise(t,4110,480)*np.sin(np.pi*t/.35)**1.4*(.46+.45*np.sin(t*103)+.24*np.sin(t*219))
 place(i,x,-30,-.23,'Paper')
def crowd(i,d,db):
 t=timebase(d)
 for side in [-1,1]:
  x=(noise(t,1440,315)+.52*noise(t,3220,1040))*(1+.14*np.cos(t*13.24))
  for j in range(44):
   fr=rng.uniform(250,1150);x+=.19*np.sin(twopi*t*(fr+rng.uniform(-1,1)*8*np.sin(t*6.17+fr)))
  x*=np.minimum(1,t*4)*np.minimum(1,(d-t)*1.58)*np.exp(-t*.28)
  place(i,x,db,side*.84,'Stadium wash')
def click(i,db):
 t=timebase(.125)
 x=(noise(t,3330,1200)*.3+np.sin(2*np.pi*t*671)+.4*np.sin(2*np.pi*t*344))*np.exp(-75*t)
 place(i,x,db,0,'Score flap')
air(11,.31,-31);tap(34,-18,1.06);air(35,.59,-30,.24);weight(53,-25)
weight(121,-24)
tap(248,-23,.78,-.23);tap(261,-28,.59,.26)
paper(411);coin(453,.27);coin(460,-.05);coin(467,-.19)
paper(509);weight(520,-23);crowd(523,2.2,-36)
tap(695,-19,1.06);air(709,.61,-29,.2);air(804,.26,-32,.23)
tap(831,-24,.53,.32);weight(888,-25)
for i in [957,963,1004,1012,1020,1027,1033,1038,1042,1046,1050]:click(i,-31 if i<1050 else -24)
tap(1000,-23,1.01);tap(1030,-23,1.23,.2)
weight(1053,-19);crowd(1048,2.49,-29.5)
weight(1284,-22);air(1410,.36,-32);click(1450,-25);click(1492,-26);weight(1562,-22)
write('Effects.wav',sfx)
with (home/'Sound-cues.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Frame','Time','Sound','Peak before panning dBFS']);w.writerows(sorted(events))
print(n,'samples',round(np.max(abs(sfx)),3),'effects peak')
