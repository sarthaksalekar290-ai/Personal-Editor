from timeline_data import *
from functools import lru_cache
from PIL import ImageFont
W,H=1600,900
desktop='#10141b';ink='#f3f4f5';dim='#abb4c1';rule='#333b47';gold='#ffcc57';plum='#d1baff';sea='#80daca';blue='#8dbef6';pink='#ffb19c'
@lru_cache(None)
def font(size,style='r'):
 return ImageFont.truetype('C:/Windows/Fonts/'+{'m':'consola','b':'segoeuib','r':'segoeui','s':'seguisb'}[style]+'.ttf',size)
def label(x,y,s,size=20,color=ink,style='r',anchor='lm'):
 d.text((x,y),s,font=font(size,style),fill=color,anchor=anchor)
def line(x,y,u,v,c=rule,w=1):d.line((x,y,u,v),fill=c,width=w)
def box(x,y,u,v,fill,r=6):
 if u-x>2*r:d.rounded_rectangle((x,y,u,v),r,fill=fill)
 else:d.rectangle((x,y,u,v),fill)
def tx(f):return 580+round(f*981/450)
art=Image.new('RGB',(W,H),desktop);d=ImageDraw.Draw(art)
label(31,37,'PERSONAL EDITOR',18,gold,'b')
label(215,37,'/   DIWALI',18,dim,'s')
label(441,37,'9:16',18,dim,'m','rm')
line(463,29,463,870)
labels=['Intro','Context','14 saal','Ayodhya','Janta','Diya','Return','Roshni']
for t in range(16):
 x=tx(t*30)
 line(x,282,x,805,'#262f3a',1)
 line(x,270,x,278,dim)
 label(x,252,str(t)+'s',16,dim,'m','mm')
for y,v,role,c in [(331,'V3','Main text',gold),(415,'V2','Back text',plum),(531,'V1','Picture',blue),(662,'A1','Voice',sea),(756,'A2','Effects',pink)]:
 label(490,y-12,v,20,c,'b');label(490,y+13,role,16,dim,'s')
for y in [294,378,462,618,712]:box(tx(0),y,tx(450),y+(143 if y==462 else 80),'#1a222e',5)
for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
 x=tx(a);e=tx(b)-3;wid=e-x;yy=462
 thumb=Image.open(work/f'cut{frames[i]}.jpg')
 box(x,yy,e,yy+143,'#244668',4)
 label((e+x)//2,yy+123,labels[i],16,ink,'s','mm')
 n=max(round(wid/61),1)
 for k in range(n):
  l=x+round((wid+1)*k/n);r=x+round((wid+1)*(k+1)/n)
  u=thumb.resize((r-l,104),Image.Resampling.LANCZOS)
  art.paste(u,(l,yy))
 if i>0:line(x-2,282,x-2,607,'#4b5564')
def textclip(a,b,title,track):
 x=tx(a);u=tx(b)-3
 yy=294 if track==3 else 378
 box(x,yy,u,yy+80,'#5b4727' if track==3 else '#423357',4)
 tint=gold if track==3 else plum
 for i,t in enumerate(title):label(x+6,yy+26+24*i,t,15,ink,'s')
 for start,end,s in layers[0 if track==2 else 1]:
  if a<=start<b:line(tx(start)+1,yy+3,tx(start)+1,yy+10,tint,2)
for r in [(16,38,['manate','hain?']), (38,85,['Yeh toh…','pata hoga']),(85,101,['ki']),(124,180,['14 saal ke','vanvaas…']),(215,253,['Ayodhya','laute']),(258,299,['toh…','janta ne']),(299,358,['unka swagat','diya jala ke…']),(361,396,['Isiliye','Diwali…']),(417,450,['tyohar','kaha…'])]:
 if r[0]==16:r=(16,38,['hain?'])
 textclip(*r,3)
for r in [(2,38,['Diwali','kyun']),(101,180,['Ram ji','jab']),(185,253,['aur woh jo','wapas']),(396,450,['roshni ka'])]:textclip(*r,2)
for k,v in enumerate(wavs):
 y=658 if k==0 else 752
 box(tx(0),y-40,tx(450),y+40,'#143932' if k==0 else '#412c2a',4)
 for j,amp in enumerate(v):
  x=tx(j*.5);ht=max(0,round(amp*.36))
  line(x,y-ht,x,y+ht,sea if k==0 else pink,1)
for f in [180,358]:
 x=tx(f);line(x,618,x,698,ink,2)
 d.polygon([(x-5,618),(x+5,618),(x,624)],fill=ink)
label(488,849,'A1',18,sea,'b')
label(531,849,'Pause trims',18,dim,'s')
label(664,849,'06.00s   −4 frames',18,ink,'m')
label(895,849,'11.93s   −5 frames',18,ink,'m')
label(1562,849,'30 FPS    /    450 FRAMES',17,dim,'m','rm')
line(489,816,1561,816);line(489,213,1561,213)
headline=['Diwali kyun manate hain?','Yeh toh aap sabko pata hoga','14 saal ke vanvaas','Ayodhya laute','Wahaan ki janta','Diya jala ke','Isiliye Diwali ko','Roshni ka tyohar']
camera=['Close-up se pullback','Tighter crop','Pullback + number reveal','Pullback + text reveal','Gesture ke saath reframe','Animated cutaway','Presenter par cut','Final pullback']
desc=['“Diwali” aur “kyun” peechhe, “manate hain?” saamne.','White captions ko voice ke saath sync kiya.','“14” aur “vanvaas” alag beats par aate hain.','“Ayodhya” ke baad “laute” neeche aata hai.','Haath ka gesture dikhane ke liye chhota caption.','“Diya” par lau tez hoti hai aur halki chime aati hai.','Wahi voice chalti rehti hai, shot wapas tum par aata hai.','“Roshni” upar aur “tyohar” saamne settle hota hai.']
cap=cv.VideoCapture(str(root/'Diwali-15s.mp4'))
fn=root/'Diwali-Timeline.mp4'
p=sp.Popen([ff,'-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','30','-i','pipe:0','-i',str(root/'Diwali-15s.mp4'),'-map','0:v','-map','1:a','-filter_threads','2','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-c:v','libx264','-crf','16','-threads','4','-preset','veryfast','-movflags','+faststart','-c:a','copy','-t','15',str(fn)],stdin=sp.PIPE)
cv.setNumThreads(2)
for f in range(450):
 ok,fr=cap.read();assert ok
 i=np.searchsorted(cuts,f,side='right')-1
 a,b=cuts[i:i+2]
 im=art.copy();d=ImageDraw.Draw(im)
 im.paste(Image.fromarray(cv.resize(fr,(414,736),interpolation=cv.INTER_AREA)[:,:,::-1]),(27,73))
 label(27,848,'FINAL EDIT',17,dim,'s')
 label(440,848,f'{f/30:05.2f}s   /   15.00s',20,ink,'m','rm')
 label(489,43,f'SHOT  0{i+1}  /  08',18,gold,'b')
 label(669,43,f'{a/30:05.2f} – {b/30:05.2f} s',18,dim,'m')
 label(489,104,headline[i],40,ink,'b')
 label(489,168,desc[i],21,dim,'r')
 label(1562,43,f'00:00:{f//30:02d}:{f%30:02d}',25,ink,'m','rm')
 label(1562,105,camera[i],19,blue,'s','rm')
 label(1562,167,f'F{f:03d}',18,dim,'m','rm')
 x=tx(f+.5)
 line(tx(a),607,tx(b)-3,607,gold,4)
 line(x+1,283,x+1,800,desktop,3)
 line(x,283,x,800,gold,2)
 d.polygon([(x-7,272),(x+7,272),(x+7,279),(x,287),(x-7,279)],fill=gold)
 if f in (31,165,340):im.resize((1200,675)).save(work/f'timeline{f}.jpg',quality=94)
 p.stdin.write(im.tobytes())
p.stdin.close();assert p.wait()==0
print(fn.stat().st_size)
