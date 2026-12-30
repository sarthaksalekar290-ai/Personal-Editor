from palette import *
import sys, subprocess as sp, hashlib, re, json
ff=sys.argv[1]
project=D.parents[1]
source=project/'Output/Diwali-V2/Diwali-V2.mp4'
out=project/'Output/Diwali-Sound'
v,f,m=[np.fromfile(D/(x+'.raw'),dtype='<f4').reshape(-1,2).astype(float) for x in ('voice','fx','music')]
assert v.shape==f.shape==m.shape==(720000,2)
t=clock(15)
def pocket(a,b,r):return smooth((t-a+r)/r)*smooth((b+r-t)/r)
m*=db(-1.35-2.1*pocket(4.04,4.58,.18)-1.85*pocket(9.93,10.98,.31)-1.15*pocket(12.04,12.69,.16)-1.2*pocket(13.16,13.55,.16))[:,None]
def run(*args):
 cp=sp.run([ff,'-nostdin','-hide_banner',*map(str,args)],capture_output=True)
 if cp.returncode:
  print(cp.stderr.decode(errors='replace')[-1400:]);raise RuntimeError(args)
 return cp
def fingerprint(file):
 return run('-v','error','-i',file,'-map','0:v:0','-c:v','copy','-f','framehash','-hash','sha256','-').stdout
ref=fingerprint(source)
assert len([l for l in ref.splitlines() if not l.startswith(b'#')])==450
decoded=[]
for title,audio,stem in [('Diwali V2 | A | SFX',v+f,'Diwali-V2-SFX'),('Diwali V2 | B | SFX + Music',v+f+m,'Diwali-V2-SFX-Music')]:
 assert np.max(abs(audio))<.89
 raw=D/(stem+'.raw')
 audio.astype('<f4').tofile(raw)
 file=out/(stem+'.mp4')
 run('-y','-v','error','-i',source,'-f','f32le','-ar',48000,'-ac',2,'-i',raw,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','288k','-metadata','title='+title,'-movflags','+faststart',file)
 h=fingerprint(file)
 assert h==ref
 dec=run('-v','error','-xerror','-i',file,'-map','0:a','-f','f32le','-').stdout
 z=np.frombuffer(dec,'<f4').reshape(-1,2)
 assert len(z)>=720000 and len(z)<721024
 z=z[:720000].astype(float)
 decoded.append(z)
 c=np.corrcoef(z.flatten(),audio.flatten())[0,1]
 assert c>.998
 report=run('-i',file,'-af','loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json','-vn','-f','null','-').stderr.decode(errors='ignore')
 info=json.loads(report[report.rfind('{'):report.rfind('}')+1])
 print(file.name,file.stat().st_size,'bytes. 450 identical video packets and timestamps.',re.search('Duration: ([^,]*)',report)[1],'corr',round(c,6),'LUFS',info['input_i'],'true peak',info['input_tp'],'LRA',info['input_lra'],flush=True)
 assert float(info['input_tp'])<=-1
 print('Check decoded voice, stereo and mono',level(rms(z)),level(rms(z.mean(axis=1))),np.corrcoef(v.ravel(),z.ravel())[0,1],flush=True)
print('AB difference is music',np.corrcoef((decoded[1]-decoded[0]).ravel(),m.ravel())[0,1])
print('Original Editor.md intact',hashlib.sha256((project/'Editor.md').read_bytes()).hexdigest().upper()=='32CA262A420849964EB9752EDE85C2C880FDB5E5EC1C4B8B6FA0CC63D386717F')
