from pathlib import Path
import zipfile,json,csv,re,wave,hashlib,sys
v=Path(__file__).resolve().parent
o=v.parent
source=(o/'Edit'/'Sources.md').read_text(encoding='utf8')
source=source.replace('Presenter.mp4, BackType.mov, FrontType.mov, eden.js • suspense','Approved Test 02 and base.js').replace('eden.js • thirdman','catch.js • third man').replace('eden.js • milestones','board.js • milestones').replace('eden.js • margin','book.js • margin').replace('eden.js •','base.js •').replace('Counter interpolation is illustrative.','Each change is a separate labelled statistic. [Century report](https://m.rediff.com/cricket/commentary/2014/nov/13/liveupdates.htm) and [record entry](https://guinnessworldrecords.de/world-records/64447-most-runs-scored-by-a-player-in-a-one-day-international-male).').replace('Widths 782 and 743.49 pixels before camera transforms.','Widths 778 and 739.69 units before scaling.').replace('in sound.py','in the original foley track and engine.py')
(v/'Sources.md').write_text(source,encoding='utf8')
# Cue chart for the source package
from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1600,930),'#081725')
d=ImageDraw.Draw(im)
def label(x,y,txt,size=24,cl='#edebda',bold=False,anchor='la'):
 d.text((x,y),txt,fill=cl,font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if bold else 'segoeui.ttf'),size),anchor=anchor)
label(76,44,'How he Became Hitman of Cricket',49,bold=True)
label(78,123,'V4     /     STORY & SOUND     •     57.324 s',23,'#9bbcd8',True)
label(79,192,'Story intensity',25,'#ffd464',True)
label(326,192,'Music energy',25,'#54d4cc',True)
x=lambda s:113+float(s)/57.324*1387
y=lambda n:540-float(n)*27
for n in [0,2,4,6,8,10]:
 label(88,y(n),str(n),19,'#a9bbce',anchor='rm')
 d.line((113,y(n),1500,y(n)),fill='#223c50',width=2)
for t in [0,10,20,30,40,50,57.324]:
 label(x(t),564,f'{t:.0f}s',20,'#a9bbce',anchor='ma')
rows=list(csv.reader((v/'Music-cues.csv').open(encoding='utf-8-sig')))[1:]
for j,col in [(2,'#ffd464'),(3,'#54d4cc')]:
 points=[]
 for a in rows:points.extend([(x(a[0]),y(a[j])),(x(a[1]),y(a[j]))])
 d.line(points,fill=col,width=5,joint='curve')
for t,txt in [(1.77,'Freeze'),(15.2,'Coins'),(27.73,'Drop'),(35.14,'264'),(42.85,'Record'),(52.12,'+13')]:
 d.line((x(t),259,x(t),547),fill='#7495ac',width=1)
 label(x(t),238,txt,19,'#f6f2de',True,'ma')
label(79,634,'Where to check viewer clarity',31,'#edebda',True)
for i,(a,b) in enumerate([('00:04','Nickname date'),('00:25','Catch replay'),('00:34','Boundary totals'),('00:52','Score difference')]):
 l=80+i*372
 label(l,706,a,24,'#ffd464',True)
 label(l,750,b,25,'#f4f5f3')
label(79,848,'Single-editor review    /    Cue intensities are creative choices. No audience retention data was collected.',22,'#a8c5d6')
im.save(v/'Story-and-sound.png')
md=json.loads((v/'QC.json').read_text())
assert md['sha256']==hashlib.sha256(next(v.glob('How*V4.mp4')).read_bytes()).hexdigest()
files='Readme.md Review.md Sources.md Storyboard.csv Music-cues.csv FX-cues.csv Dialogue.srt Story-and-sound.png QC.json index.html base.html motion.js base.js catch.js board.js book.js run.cjs graphics.py camera.py design.py letters.py switch.py curves.py plan.py engine.py presenter.py renderframe.py soundtrack.py assemble.py Hairline.npy optical.npy branalysis.npy edanalysis.npy Effects-V4.wav Mix-V4.wav p599.mp4 p848.mp4 p1118.mp4 p1606.mp4'.split()
items={f:v/f for f in files}
for f in ['Music.wav','SFX-Plus-2.2dB.wav','Dialogue.wav']:items[f]=o/'Score-V2'/f
items['Test-02.mp4']=o/'Motion-Study'/'Rohit-20s-Motion-Test-02.mp4'
items['Original-foley.csv']=o/'Edit'/'Sound-cues.csv'
for n,p in items.items():
 assert p.is_file() and p.stat().st_size>0
 if n.endswith('.py'):compile(p.read_bytes(),n,'exec')
 if n.endswith('.wav'):
  header=p.read_bytes()[:256];fmt=header.index(b'fmt ')+8;data=header.index(b'data')+4
  rate=int.from_bytes(header[fmt+4:fmt+8],'little')
  frame=int.from_bytes(header[fmt+12:fmt+14],'little')
  assert rate==48000 and int.from_bytes(header[data:data+4],'little')==2751549*frame
z=v/'Rohit-264-V4-Edit-Kit.zip'
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as zz:
 for name,p in items.items():zz.write(p,name,compress_type=zipfile.ZIP_STORED if name.endswith('.mp4') else zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(z) as zz:assert zz.testzip()==None and set(zz.namelist())==set(items)
print('validated',len(items),z.stat().st_size)
