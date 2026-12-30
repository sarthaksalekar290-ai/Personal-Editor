"""Create the local Resolve interchange timeline. All times are integral frames."""
import xml.etree.ElementTree as T
from pathlib import Path
from urllib.parse import urlsplit,unquote
import re,zipfile,sys
home=Path(__file__).resolve().parent;out=home.parent
names=['Picture.mp4','Background.mov','Foreground.mov','Voice.wav','Accents.wav']
doc=T.Element('fcpxml',version='1.8')
res=T.SubElement(doc,'resources')
T.SubElement(res,'format',id='r1',name='FFVideoFormat1080x1920p30',frameDuration='1/30s',width='1080',height='1920',colorSpace='1-1-1 (Rec. 709)')
T.SubElement(res,'format',id='r7',name='FFVideoFormatRateUndefined')
def asset(n):return 'r'+str(n+2)
def sec(f):return str(f)+'/30s'
for k,name in enumerate(names):
 props=dict(id=asset(k),name=name,src=(home/name).as_uri(),duration='15s',start='0s')
 if k<3:props.update(hasVideo='1',format='r1')
 else:props.update(hasAudio='1',audioSources='1',audioChannels='2',audioRate='48000',format='r7')
 T.SubElement(res,'asset',**props)
project=T.SubElement(T.SubElement(T.SubElement(doc,'library'),'event',name='Personal Editor'),'project',name='Diwali • 15s • Perspective')
seq=T.SubElement(project,'sequence',format='r1',duration='15s',tcStart='0s',tcFormat='NDF',audioLayout='stereo',audioRate='48k')
spine=T.SubElement(seq,'spine')
labels=['Opening question','Yeh toh aap sabko','14 saal','Ayodhya','Janta','Diya','Isiliye','Roshni']
cuts=[0,38,97,180,253,299,358,393,450]
for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
 clip=T.SubElement(spine,'asset-clip',name=labels[i],ref='r2',offset=sec(a),duration=sec(b-a),start=sec(a),format='r1')
 for k,ln in [(1,1),(2,2),(3,-1),(4,-2)]:
  if k==1 and i not in [0,2,3,7]:continue
  if k>=3 and i>0:continue
  opt={'format':'r1'} if k<3 else {'audioRole':'dialogue' if k==3 else 'effects'}
  T.SubElement(clip,'asset-clip',name=names[k],lane=str(ln),offset=sec(a),duration=sec(b-a) if k<3 else '15s',start=sec(a),ref=asset(k),**opt)
 T.SubElement(clip,'marker',start=sec(a),duration='1/30s',value=labels[i])
T.indent(doc)
xml=out/'Diwali-15s.fcpxml'
xml.write_bytes(b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n'+T.tostring(doc,encoding='utf-8'))
v=T.parse(xml)
assert sum(int(k.attrib['duration'].split('/')[0]) for k in v.findall('.//spine/asset-clip'))==450
assert len(v.findall('.//resources/asset'))==5
if 'pack' in sys.argv:
 for n in names:assert (home/n).stat().st_size>120000
 with zipfile.ZipFile(out/'Diwali-Edit.zip','w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  z.write(xml,xml.name)
  for f in sorted(home.iterdir()):
   if f.is_file() and (f.name in names or f.suffix in ('.md','.srt','.py')):
    z.write(f,'Edit/'+f.name)
 with zipfile.ZipFile(out/'Diwali-Edit.zip') as z:
  assert z.testzip() is None
  print(len(z.namelist()),'files',(out/'Diwali-Edit.zip').stat().st_size,flush=True)

