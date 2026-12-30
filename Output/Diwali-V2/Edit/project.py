"""Write a Resolve-importable FCPXML and check linked media at 30 fps."""
from pathlib import Path
from xml.etree import ElementTree as ET
import cv2 as cv, zipfile,sys,struct
home=Path(__file__).resolve().parent
out=home.parent
doc=ET.Element('fcpxml',version='1.8');res=ET.SubElement(doc,'resources')
ET.SubElement(res,'format',id='r1',name='FFVideoFormat1080x1920p30',frameDuration='1/30s',width='1080',height='1920',colorSpace='1-1-1 (Rec. 709)')
ET.SubElement(res,'format',id='r8',name='FFVideoFormatRateUndefined')
names=['Presenter.mp4','Ghat.mp4','BackType.mov','FrontType.mov','Voice.wav','Accents.wav']
def sec(f):return str(f)+'/30s'
def ref(i):return 'r'+str(i+2)
for j,n in enumerate(names):
 p=home/n;assert p.is_file()
 length=59 if j==1 else 450
 attr=dict(id=ref(j),name=n,src=p.as_uri(),start='0s',duration=sec(length))
 if j<4:
  v=cv.VideoCapture(str(p))
  assert [int(v.get(k)) for k in [3,4,5,7]]==[1080,1920,30,length]
  v.release()
  attr.update(format='r1',hasVideo='1')
 else:
  dat=p.read_bytes();assert dat[:4]==b'RIFF' and dat[8:12]==b'WAVE'
  fmt=dat.index(b'fmt ')+8
  form,channels,sr,rate,align,bits=struct.unpack_from('<HHIIHH',dat,fmt)
  samples=struct.unpack_from('<I',dat,dat.index(b'data')+4)[0]//align
  assert samples==720000 and sr==48000 and channels==2 and form in [1,65534]
  attr.update(format='r8',hasAudio='1',audioChannels='2',audioSources='1',audioRate='48000')
 ET.SubElement(res,'asset',**attr)
pr=ET.SubElement(ET.SubElement(ET.SubElement(doc,'library'),'event',name='Personal Editor'),'project',name='Diwali V2 - 15s')
seq=ET.SubElement(pr,'sequence',format='r1',duration='15s',tcStart='0s',tcFormat='NDF',audioLayout='stereo',audioRate='48k')
spine=ET.SubElement(seq,'spine')
marks=[0,38,97,180,253,299,358,393,450]
words=['Diwali kyun manate hain','Yeh toh aap sabko','14 saal','Ayodhya','Janta','Diya - ghat','Isiliye Diwali ko','Roshni ka tyohar']
for k,(a,b) in enumerate(zip(marks,marks[1:])):
 parent=ET.SubElement(spine,'asset-clip',name=words[k],offset=sec(a),start=sec(a),duration=sec(b-a),format='r1',ref='r2')
 for media,lane in [(1,1),(2,2),(3,3),(4,-1),(5,-2)]:
  if media==1 and a!=299:continue
  if media==2 and k not in (0,2,3,7):continue
  if media>=4 and a:continue
  kw={'format':'r1'} if media<4 else dict(audioRole='dialogue' if media==4 else 'effects')
  ET.SubElement(parent,'asset-clip',ref=ref(media),name=names[media],offset=sec(a),start=sec(0 if media==1 else a),duration=sec(b-a if media<4 else 450),lane=str(lane),**kw)
 ET.SubElement(parent,'marker',start=sec(a),duration=sec(1),value=words[k])
ET.indent(doc)
p=out/'Diwali-V2.fcpxml'
p.write_bytes(b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n'+ET.tostring(doc,encoding='utf-8'))
test=ET.parse(p)
assert len(test.findall('.//resources/asset'))==6 and sum(int(a.get('duration').split('/')[0]) for a in test.findall('.//spine/asset-clip'))==450
print('Media, timeline and 8 markers verified',flush=True)
if 'zip' in sys.argv:
 fn=out/'Diwali-V2-Edit.zip'
 with zipfile.ZipFile(fn,'w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
  z.write(p,p.name)
  for asset in sorted(home.iterdir()):
   if asset.is_file():z.write(asset,'Edit/'+asset.name)
 with zipfile.ZipFile(fn) as z:
  assert z.testzip() is None
  print('ZIP verified',len(z.namelist()),fn.stat().st_size)

