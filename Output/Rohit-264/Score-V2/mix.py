from cues import *
import sys,subprocess as sp,numpy as np,wave,json,hashlib,re
ff=sys.argv[1]
sr=48000; n=round(duration*sr)
edit=here.parent/'Edit'
base=here.parent/'How-he-Became-Hitman-of-Cricket-V1.mp4'
out=here/'How-he-Became-Hitman-of-Cricket-V2.mp4'
def pcm(src,fx='anull'):
 return np.frombuffer(sp.check_output([ff,'-v','error','-i',str(src),'-vn','-ac','2','-ar',str(sr),'-af',fx,'-f','f32le','-']),'<f4').reshape(-1,2)[:n].astype('float64')
def export(path,x):
 assert np.max(np.abs(x))<1.0
 with wave.open(str(here/path),'wb') as w:
  w.setnchannels(2);w.setsampwidth(3);w.setframerate(sr)
  w.writeframes((x*8388607).round().astype('<i4').view('uint8').reshape(-1,4)[:,:3].tobytes())
def vol(db):return 10**(db/20)
voice=pcm(edit/'Voice.wav','highpass=f=70,equalizer=f=3150:width_type=o:width=1.3:g=1.1')
fx=pcm(edit/'Effects.wav')*1.95*vol(2.2)
score=pcm(here/'Composition.wav','aresample=48000,highpass=f=40,equalizer=f=2500:width_type=o:width=1.5:g=-2.2')
# Preserve dialogue colour and envelope. Keep the score out of the 2-4 kHz presence band.
t=np.arange(n)/sr
step=480
v=voice[:len(voice)//step*step,0].reshape(-1,step)
level=10*np.log10(np.mean(v**2,axis=1)+1e-11)
def blur(x,size):
 a=np.hanning(size);a/=a.sum()
 return np.convolve(x,a,'same')
duck=blur(np.clip((level+35)/19,0,1),34)
gain=-10.85-2.2*np.interp(t,np.arange(len(duck))*.01,duck)
# Give the score-changing cues room and keep soft dialogue intelligible.
pockets=[(1.134,3,.082),(8.28,2.6,.082),(15.34,3,.32),(17.35,2,.13),(23.19,3.5,.115),(31.98,1.6,.18),(33.37,2,.09),(34.36,2,.08),(35.135,1.75,.13),(42.84,1.2,.13),(48.38,2,.11),(52.12,1.4,.12)]
for q,g,h in pockets:
 idx=slice(max(0,round(sr*(q-4*h))),min(n,round(sr*(q+4*h))))
 gain[idx]-=g*np.exp(-.5*((t[idx]-q)/h)**2)
gain+=np.interp(t,[0,1.74,5.15,5.48,10.91,13.6,16.58,22.49,25.97,28.29,30.43,33.2,35.3,36.85,37.55,40.4,42.84,44.7,48.8,49.6,52.2,53.5,53.82,57.324],[.65,.2,0,-.6,-1.4,-1,.15,.2,.6,.45,.2,.58,.95,.67,-1,-.2,.77,.05,-.55,-.08,.71,.3,-1.6,-1.8])
assert 0<=n-len(score)<=1
score=np.pad(score,((0,n-len(score)),(0,0)))
music=score*vol(gain)[:,None]
trim=.917
export('Music.wav',music*trim)
export('SFX-Plus-2.2dB.wav',fx*trim)
export('Dialogue.wav',voice*trim)
args=[ff,'-v','error','-y']
for stem in ['Dialogue.wav','SFX-Plus-2.2dB.wav','Music.wav']:args+=['-i',str(here/stem)]
graph=f'amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.768:attack=4:release=70:level=0:latency=1,apad=whole_len={n},atrim=end_sample={n}'
sp.run(args+['-filter_complex',graph,'-ar','48000','-c:a','pcm_s24le',str(here/'Master.wav')],check=True)
sp.run([ff,'-v','error','-y','-i',str(base),'-i',str(here/'Master.wav'),'-map','0:v:0','-map','1:a:0','-map_metadata','0','-c:v','copy','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart',str(out)],check=True)
def meter(path):
 z=sp.run([ff,'-hide_banner','-nostats','-i',str(path),'-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
 s=z.split('Summary:')[-1]
 val=lambda name:float(re.search(name+r':\s+([-0-9.]+)',s).group(1))
 return dict(lufs=val('I'),peak_dbtp=val('Peak'),range_LU=val('LRA'))
def videohash(path):
 return sp.check_output([ff,'-v','error','-i',str(path),'-an','-map','0:v','-c:v','copy','-f','hash','-hash','sha256','-']).decode().strip()
original=videohash(base)
check=videohash(out);assert original==check
print('Identical video payload',check,flush=True)
details={'Original video':original,'Remuxed video':check,'samples':n,'duration':duration,'relative_fx_change_db':2.2}
for fn in ['Dialogue.wav','SFX-Plus-2.2dB.wav','Music.wav',out.name]:
 details[fn]=meter(here/fn)
 print(fn,details[fn],flush=True)
print('post-AAC stereo correlation',np.corrcoef(pcm(out).T)[0,1])
(here/'Measurements.json').write_text(json.dumps(details,indent=2))


