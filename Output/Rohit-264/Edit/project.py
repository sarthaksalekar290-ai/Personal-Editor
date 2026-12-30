"""Build and inspect the 29.97 fps track list. Rerun after moving the folder."""
from plan import *
from xml.etree import ElementTree as ET
import cv2 as cv,sys,zipfile,wave
def sec(f):return f'{f*1001}/30000s' if f else '0s'
T=ET.SubElement
doc=ET.Element('fcpxml',version='1.8')
res=T(doc,'resources')
T(res,'format',id='r1',frameDuration=sec(1),width='1080',height='1920',colorSpace='1-1-1 (Rec. 709)')
T(res,'format',id='r8',name='FFVideoFormatRateUndefined')
media=['Presenter.mp4','Graphics.mp4','BackType.mov','FrontType.mov','Voice.wav','Effects.wav']
for j,m in enumerate(media):
 p=home/m
 length=sum(b-a for _,a,b in gfx) if j==1 else N
 a=dict(id='r'+str(j+2),name=m,src=p.as_uri(),start='0s',duration=sec(length))
 if j<4:
  v=cv.VideoCapture(str(p));assert v.isOpened() and int(v.get(3))==1080 and int(v.get(4))==1920 and abs(v.get(5)-fps)<.001 and v.get(7)==length,m
  for f in [0,length//2,length-1]:
   v.set(1,f);assert v.read()[0],m
  v.release()
  a.update(format='r1',hasVideo='1')
 else:
  with wave.open(str(p)) as wav:assert wav.getnframes()==round(N/fps*48000) and wav.getnchannels()==2 and wav.getframerate()==48000
  a.update(format='r8',hasAudio='1',audioChannels='2',audioSources='1',audioRate='48000')
 T(res,'asset',**a)
title='How he Became Hitman of Cricket'
project=T(T(T(doc,'library'),'event',name='Personal Editor'),'project',name=title)
seq=T(project,'sequence',format='r1',duration=sec(N),tcStart='0s',tcFormat='NDF',audioLayout='stereo',audioRate='48k')
sp=T(seq,'spine')
base=T(sp,'asset-clip',name='A + B | Sarthak',offset='0s',start='0s',duration=sec(N),ref='r2',format='r1')
k=0
for name,start,end in gfx:
 T(base,'asset-clip',ref='r3',name=name,lane='1',offset=sec(start),start=sec(k),duration=sec(end-start),format='r1')
 k+=end-start
for j,track in [(2,'2'),(3,'3'),(4,'-1'),(5,'-2')]:
 ext={'format':'r1'} if j<4 else dict(audioRole='dialogue' if j==4 else 'effects')
 layer=T(base,'asset-clip',ref='r'+str(j+2),name=media[j],offset='0s',start='0s',duration=sec(N),lane=track,**ext)
 if j>=4:T(layer,'adjust-volume',amount='-0.36dB' if j==4 else '5.44dB')
for frame,angle,what,*_ in story:
 T(base,'marker',start=sec(frame),duration=sec(1),value=angle+' | '+what)
ET.indent(doc)
dest=home.parent/'Rohit-264.fcpxml'
dest.write_bytes(b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n'+ET.tostring(doc,encoding='utf-8'))
test=ET.parse(dest)
assert len(test.findall('.//asset'))==6 and len(test.findall('.//marker'))==len(story)
print('Validated six media files,',k,'graphics frames and',len(story),'markers.')
if 'zip' in sys.argv:
 zpath=home.parent/'Rohit-264-Edit.zip'
 with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  z.write(dest,dest.name)
  for x in sorted(home.iterdir()):
   if x.is_file():z.write(x,'Edit/'+x.name,compress_type=zipfile.ZIP_STORED if x.suffix=='.mp4' else zipfile.ZIP_DEFLATED)
 with zipfile.ZipFile(zpath) as z:
  assert z.testzip() is None
  print(zpath.name,len(z.namelist()),zpath.stat().st_size,'bytes')
