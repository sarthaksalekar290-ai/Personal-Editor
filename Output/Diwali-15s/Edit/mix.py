"""Voice edit, designed transients and final print. Run after render.py."""
import sys,subprocess as sp,math,wave
from pathlib import Path
import numpy as np
from cues import transcript
from render import ff,home,out,raw,tmp
sr=48000
def execute(*a):
 sp.run([ff,'-hide_banner','-nostdin','-loglevel','error','-y',*map(str,a)],check=True)
def write(path,x):
 with wave.open(str(path),'wb') as w:
  w.setnchannels(2); w.setsampwidth(2);w.setframerate(sr)
  w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def srtlabel(f):
 ms=round(f*1000/30)
 return '00:00:%02d,%03d'%(ms//1000,ms%1000)
(home/'Dialogue.srt').write_text(''.join(f'{i}\n{srtlabel(a)} --> {srtlabel(b)}\n{t}\n\n' for i,(a,b,t) in enumerate(transcript,1)),encoding='utf-8')
def sound():
 voice=sp.check_output([ff,'-v','error','-i',str(raw),'-t','15.3','-vn','-ar','48000','-ac','2','-f','f32le','-'])
 x=np.frombuffer(voice,'<f4').reshape(-1,2).copy()
 tracks=[]
 for a,b in [(0,180),(184,362),(367,459)]:
  block=x[a*1600:b*1600];r=240
  block[:r]*=np.linspace(0,1,r)[:,None];block[-r:]*=np.linspace(1,0,r)[:,None]
  tracks.append(block)
 x=np.vstack(tracks);assert len(x)==sr*15
 write(tmp/'voice-cut.wav',x)
 execute('-i',tmp/'voice-cut.wav','-af','highpass=f=78,equalizer=f=265:t=q:w=1.1:g=-1.65,equalizer=f=3100:t=q:w=0.95:g=1.3,acompressor=threshold=0.117:ratio=2.20:attack=5:release=113:makeup=2.24:knee=3,alimiter=limit=0.835:attack=5:release=80:level=false:latency=1,apad=whole_len=720000,atrim=end_sample=720000','-c:a','pcm_s24le',home/'Voice.wav')
 fx=np.zeros((sr*15,2),'float32')
 rng=np.random.default_rng(24)
 def add(f,s,pan=0):
  start=round(f*sr/30);n=min(len(s),len(fx)-start)
  fx[start:start+n]+=s[:n,None]*np.float32([1-pan,1+pan])
 def tap(f,hz,amp,pan):
  t=np.arange(round(sr*.38))/sr
  thump=np.sin(2*np.pi*(hz*t+1.45*(1-np.exp(-t*67))))*np.exp(-t*23)
  wood=sum(np.sin(2*np.pi*hz*m*t)*np.exp(-t*k) for m,k in [(3.07,52),(6.2,83),(8.42,126)])*.15
  add(f,(1-np.exp(-t*1200))*(thump+wood)*amp,pan)
 def chime(f,fr,g):
  t=np.arange(sr)/sr
  sig=sum(w*np.sin(2*np.pi*fr*ratio*t)*np.exp(-t*d) for ratio,w,d in [(1.,1,4.6),(2.68,.37,8.5),(4.13,.12,10.1)])
  add(f,g*sig*(1-np.exp(-t*230)),.10)
 def breath(f,g):
  t=np.arange(12480)/sr
  signal=np.convolve(rng.normal(size=len(t)),np.hanning(42)/7,'same')
  env=np.sin(np.pi*t/.26)**2
  add(f,(signal-np.convolve(signal,np.ones(180)/180,'same'))*g*env,-.05)
 tap(7,143,.046,-.09);breath(24,.010);tap(29,92,.067,.04)
 tap(132,87,.070,-.08);tap(223,104,.053,.04)
 chime(322.5,737,.010);tap(323,148,.029,.025)
 breath(416,.009);tap(423,105,.044,-.03);chime(423,552,.008)
 write(home/'Accents.wav',fx)
 execute('-i',home/'Voice.wav','-i',home/'Accents.wav','-filter_complex','[0:a][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.863:level=0:latency=1,apad=whole_len=720000,atrim=end_sample=720000','-c:a','pcm_s24le',tmp/'mix.wav')
def printmaster():
 graph='[0:v]format=yuv444p[base];[1:v]format=yuva444p[far];[2:v]format=yuva444p[near];[base][far]overlay=format=yuv444:alpha=straight[bg];[bg][near]overlay=format=yuv444:alpha=straight,format=yuv420p[v]'
 execute('-threads',3,'-i',home/'Picture.mp4','-threads',2,'-i',home/'Background.mov','-threads',2,'-i',home/'Foreground.mov','-i',tmp/'mix.wav','-filter_complex_threads',3,'-filter_complex',graph,'-map','[v]','-map','3:a','-c:v','libx264','-preset','fast','-crf','16','-threads',5,'-g',60,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','224k','-ar',48000,'-t','15','-movflags','+faststart','-metadata','title=Diwali kyun manate hain?',out/'Diwali-15s.mp4')
if __name__=='__main__':
 if 'print' not in sys.argv:sound()
 if 'audio' not in sys.argv:printmaster()

