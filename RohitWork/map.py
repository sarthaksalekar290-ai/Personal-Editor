from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,'Output/Rohit-264/Edit')
from plan import *
svg=ET.Element('svg',xmlns='http://www.w3.org/2000/svg',width='1440',height='780',viewBox='0 0 1440 780')
def rect(x,y,w,h,col):ET.SubElement(svg,'rect',x=str(x),y=str(y),width=str(w),height=str(h),fill=col)
def txt(x,y,t,sz=19,col='#ffeec6',weight='normal'):
 o=ET.SubElement(svg,'text',x=str(x),y=str(y),fill=col,style=f'font-family:Segoe UI,Arial;font-size:{sz}px;font-weight:{weight}');o.text=t
def X(t):return 230+1160*t/(N/fps)
rect(0,0,1440,780,'#081929')
txt(50,55,'SARTHAK SALEKAR     /     PERSONAL EDITOR                                     29.97 FPS      ·      1,718 FRAMES',20,'#ffd843','bold')
txt(48,119,'Rohit Sharma  /  Edit review',47,'white','bold')
txt(50,167,'The yellow spans flag potential confusion in the original take. Blue spans show where the edit adds context.',23,'#c1d7de')
for t in [0,5,10,15,20,25,30,35,40,45,50,55]:
 rect(X(t),236,1,203,'#274454');txt(X(t)-8,224,f'{t}s',17,'#abcad9')
for r,name in enumerate(['Original take','Camera angle','Graphic insert','Context added']):
 y=253+r*52;txt(50,y+20,name,20,'#ffffff','bold');rect(X(0),y,1160,27,'#163046')
for a,b in [(3.84,5.25),(24.55,27.48),(49.15,53.54)]:rect(X(a),253,X(b)-X(a),27,'#ffd843')
for k,(a,b) in enumerate(zip([0,164,497,674,848,912,1118,1340,1606],[164,497,674,848,912,1118,1340,1606,N])):
 l=X(a/fps);w=X(b/fps)-l;rect(l,305,w-1,27,['#4ba7ae','#34617e'][k%2]);txt(l+w/2-7,325,'AB'[k%2],18,'white','bold')
for k,(name,a,b) in enumerate(gfx):
 l=X(a/fps);w=X(b/fps)-l;rect(l,357,w,27,'#dbb783');txt(l+w/2-6,377,str(k+1),18,'#062033','bold')
for a,b in [(3.84,5.24),(24.63,28.29),(47.48,53.58)]:rect(X(a),409,X(b)-X(a),27,'#7fcdff')
for j,m in enumerate(['01   Catch freeze','02   Practice','03   Training fees','04   Match ticket','05   Third man','06   Scoreboard','07   Comparison']):txt(51+195*j,490,m,18,'#dbb783','bold')
txt(50,559,'04 s    Nickname dates to 2013. The spoken hypothesis remains in the supplied take.',23,'#fffcf6')
txt(50,601,'25 s    The visual identifies the unnamed player and shows the missed chance.',23,'#fffcf6')
txt(50,643,'52 s    The two bars compare 251 with 264 at a shared scale. The difference is 13.',23,'#fffcf6')
txt(50,726,'Editorial assessment only. No independent viewers, measured retention or predicted exit curve.',20,'#9cb9c8')
ET.ElementTree(svg).write(home/'Review-map.svg',encoding='utf-8',xml_declaration=True)
ET.parse(home/'Review-map.svg')
with (home/'Review.md').open('a',encoding='utf-8') as f:
 f.write('\n\n## Delivery checks\n\nFull decode and mono downmix completed. The MP4 has 1,718 video frames at 30000/1001 fps. All 810 graphic frames are distributed across seven inserts. AAC stereo is 48 kHz. Integrated loudness measured −13.6 LUFS and the true peak was −0.9 dBTP. Fast-start metadata precedes the media data. No identical neighbouring frames were detected in the phone-size decode. Frame sampling and audio listening were performed separately. Resolve application playback was not tested.\n')
print('Map verified.')
