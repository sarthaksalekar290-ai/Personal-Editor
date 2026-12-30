from cues import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np
k=2
bg='#081925';pale='#f8f6ec';gold='#ffd04c';blue='#73dfd9';muted='#a8bfca'
im=Image.new('RGB',(1800*k,1110*k),bg)
d=ImageDraw.Draw(im)
def ft(sz,bold=False):return ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if bold else 'segoeui.ttf'),sz*k)
def tx(x,y,s,sz=24,col=pale,b=False,anchor='lm'):
 d.text((x*k,y*k),s,font=ft(sz,b),fill=col,anchor=anchor)
def ln(x,y,X,Y,col,w=1):d.line((x*k,y*k,X*k,Y*k),fill=col,width=round(w*k))
def dot(x,y,r,col):d.ellipse(((x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k),fill=col)
def X(t):return 113+t*1594/duration
def Y(v):return 735-v*42
tx(86,59,'SARTHAK SALEKAR     /     PERSONAL EDITOR                                   AUDIO V2',22,gold,True)
tx(85,134,'Ek catch se 264 tak',66,pale,True)
tx(88,206,'Story ka emotion aur scene ke saath badalta music',29,muted)
tx(1704,61,'ROHIT SHARMA     /     57.32 s',23,muted,True,'rm')
for i,(label,col) in enumerate([('Story intensity',gold),('Music energy',blue)]):
 x=1170+i*286
 ln(x,170,x+44,170,col,5);dot(x+22,170,6,col);tx(x+59,169,label,25,pale,True)
for a,b,t in [(0,5.47,'Hook'),(5.47,16.58,'Bachpan'),(16.58,22.49,'Wapsi'),(22.49,28.29,'Catch'),(28.29,37.30,'Century se 264'),(37.30,44.71,'Record'),(44.71,53.59,'Comparison'),(53.59,duration,'CTA')]:
 tx(X((a+b)/2),266,t,23,pale,True,'mm')
 ln(X(a),293,X(a),735,'#254356',1)
 ln(X(a)+2,290,X(b)-4,290,'#436676',2)
for v in [0,2,4,6,8,10]:
 y=Y(v);ln(113,y,1707,y,'#26414f');tx(88,y,str(v),22,muted,False,'rm')
for t in [0,5,10,15,20,25,30,35,40,45,50,55]:
 tx(X(t),769,f'{t}s',22,muted,False,'mm')
for idx,col in [(2,blue),(1,gold)]:
 line=[]
 for j,(a,b) in enumerate(zip(points,points[1:])):
  for t in np.linspace(a[0],b[0],max(6,round((b[0]-a[0])*30))):
   u=(t-a[0])/(b[0]-a[0]);v=a[idx]+(b[idx]-a[idx])*u*u*(3-2*u)
   line.append((X(t)*k,Y(v)*k))
 d.line(line,fill=col,width=5*k,joint='curve')
 for t in [1.77,12.9,26.35,27.73,35.135,37.304,42.84,52.12]:
  v=next(p[idx] for p in points if p[0]==t);x=X(t);y=Y(v);dot(x,y,9,bg);dot(x,y,6,col)
for t,v,l,dy in [(1.77,2,'Freeze',40),(12.9,2,'Tangi',40),(27.55,0,'Music pause',-54),(35.135,9.5,'264',120),(42.84,9,'Record',167),(52.12,8.4,'+13',178)]:
 x=X(t);y=Y(v)
 if v>8:ln(x,y+15,x,y+dy-24,'#638495',1.5)
 tx(x-100 if v==0 else x,y+dy,l,22,blue if v<3 else gold,True,'mm')
ln(87,819,1710,819,'#446070',1)
for i,(time,title,desc) in enumerate([('00.00 – 16.58','Suspense se bachpan','Piano, plucks aur soft strings'),('16.58 – 28.29','Catch ka intezaar','Bass pulse, phir music pause'),('28.29 – 44.71','Doosra chance','Strings ka rise, phir “Socho”'),('44.71 – 57.32','13 runs ka farak','Final chord aur soft piano')]):
 x=88+415*i;tx(x,867,time,23,gold,True);tx(x,914,title,29,pale,True);tx(x,960,desc,23,muted)
tx(88,1043,'0–10 scale creative direction dikhata hai. Music energy mein rhythm aur instruments bhi shaamil hain.',23,muted)
im=im.resize((1800,1110),Image.Resampling.LANCZOS);im.save(here/'Rohit-Emotion-Graph.png')
im.resize((1080,666),Image.Resampling.LANCZOS).save(here/'check.png')

