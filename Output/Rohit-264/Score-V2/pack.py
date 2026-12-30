from cues import *
from xml.etree import ElementTree as ET
import zipfile, wave, sys, subprocess as sp
ff=sys.argv[1]
def packets(path):
 z=sp.check_output([ff,'-v','error','-i',str(path),'-map','0:v:0','-c:v','copy','-f','framehash','-hash','sha256','-'])
 return [l for l in z.splitlines() if l and not l.startswith(b'#')]
a=packets(next(here.parent.glob('*-V1.mp4')))
b=packets(next(here.glob('*-V2.mp4')))
assert a==b and len(a)==1718
print('Verified timestamps and hashes for all',len(a),'video packets',flush=True)
D='1719718/30000s'
audio=['Dialogue.wav','SFX-Plus-2.2dB.wav','Music.wav']
for n in audio+['Master.wav']:
 with wave.open(str(here/n)) as f:
  assert (f.getnframes(),f.getframerate(),f.getnchannels(),f.getsampwidth())==(2751549,48000,2,3)
doc=ET.parse(here.parent/'Rohit-264.fcpxml')
doc.find('.//project').set('name','How he Became Hitman of Cricket • Music V2')
res=doc.find('resources')
base=doc.find('.//spine/asset-clip')
for i,n in enumerate(audio):
 ref='r'+str(6+i)
 if i==2:
  child=ET.SubElement(res,'asset',id=ref+'a',name=n,src=(here/n).as_uri(),start='0s',duration=D,format='r8',hasAudio='1',audioChannels='2',audioSources='1',audioRate='48000')
  ac=ET.Element('asset-clip',ref=ref+'a',name=n,offset='0s',start='0s',duration=D,lane='-3',audioRole='music')
  base.insert(list(base).index(base.find('marker')),ac)
 else:
  asset=res.find(f"asset[@id='{ref}']")
  asset.set('name',n);asset.set('src',(here/n).as_uri())
  layer=base.find(f"asset-clip[@ref='{ref}']")
  layer.set('name',n);layer.remove(layer.find('adjust-volume'))
ET.indent(doc)
xml=here/'Rohit-264-Music-V2.fcpxml'
xml.write_bytes(b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n'+ET.tostring(doc.getroot(),encoding='utf-8'))
verify=ET.parse(xml)
ids={r.get('id') for r in verify.findall('resources/asset')}
assert len(ids)==7 and all(v.get('ref') in ids for v in verify.findall('.//asset-clip'))
assert len(verify.findall('.//marker'))==20
files=audio+['Master.wav','Scene-cues.csv','Rohit-Emotion-Graph.png','Measurements.json','README.md','cues.py','compose.py','mix.py','graph.py','pack.py',xml.name]
zp=here/'Rohit-264-Audio-V2.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
 for f in files:z.write(here/f,'Score-V2/'+f)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 print('ZIP passed',len(z.namelist()),'files',zp.stat().st_size,'bytes')
