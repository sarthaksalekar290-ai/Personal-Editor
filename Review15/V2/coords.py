import numpy as np,cv2 as cv
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
p=Path(__file__).parent
v=cv.VideoCapture('Raw Footage/Reel 1.mp4')
dest=Image.new("RGB",(4*350,6*232));d=ImageDraw.Draw(dest)
ids=[0,10,18,26,33,101,110,120,127,136,150,172,185,194,203,212,225,245,396,403,411,420,436,447]
k=0
for n in range(459):
 i=n if n<180 else n-4 if n>=184 and n<358 else n-9 if n>=367 else -1
 ok=v.grab()
 if i in ids:
  x=350*(k%4);y=232*(k//4);_,f=v.retrieve();vis=cv.resize(f[:660],(324,198),interpolation=cv.INTER_AREA)
  dest.paste(Image.fromarray(vis[:,:,::-1]),(x,y+14))
  d.text((x+5,y+2),'F%03d'%i,fill='white')
  for j in range(1,11):
   d.line([x+j*30,y+14,x+j*30,y+212],(74,81,84),1);d.text((x+j*30-9,y+214),str(j*100))
  for j in range(1,7):
   d.line([x,y+14+j*30,x+324,y+14+j*30],(72,70,75),1);d.text((x+325,y+9+30*j),str(j*100))
  k+=1
dest.save(p/'raw-head.jpg',quality=94)
fonts=['segoescb.ttf','BRUSHSCI.TTF','HARLOWSI.TTF','LHANDW.TTF','segoeprb.ttf','palabi.ttf','GARAIT.TTF']
im=Image.new("RGB",(940,675),(29,26,23));d=ImageDraw.Draw(im)
for j,f in enumerate(fonts):
 d.text((15,j*95+40),f,fill='white')
 d.text((149,j*95+74),'aap   Diwali   swagat   janta',font=ImageFont.truetype('C:/Windows/Fonts/'+f,53),anchor='ls',fill=(255,211,87))
im.save(p/'font.jpg',quality=93)


