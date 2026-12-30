from pathlib import Path
import numpy as np, cv2 as cv
from PIL import Image,ImageDraw
cv.setNumThreads(2)
d=Path(__file__).parent
def sheet(path, moments, cols, w, name):
 v=cv.VideoCapture(str(path))
 fps=v.get(5)
 print(path, 'opened',v.isOpened(),fps,'frames',v.get(7),'resolution',v.get(3),v.get(4),flush=True)
 h=round(w*16/9)
 sheet=Image.new('RGB',(w*cols,(h+21)*((len(moments)+cols-1)//cols)),'#191919'); draw=ImageDraw.Draw(sheet)
 n=0
 for j,f in enumerate(moments):
  if f-n>55: v.set(1,f);n=f
  while n<f: v.grab();n+=1
  ok,frame=v.read();n+=1
  if not ok: print('skip',f);continue
  x,y=j%cols*w,j//cols*(h+21)
  draw.text((x+4,y+4),f'{f}  |  {f/fps:.2f}s',fill='white')
  sheet.paste(Image.fromarray(cv.resize(frame,(w,h),interpolation=cv.INTER_AREA)[:,:,::-1]),(x,y+21))
 sheet.save(d/(name+'.jpg'),quality=92)
 v.release()
for i,p in enumerate(sorted(Path('References/insta videos').glob('*.mp4'))):
 sheet(p, [0,6,12,18,22,27,32,39,48,56,62,78] if i==0 else [0,7,15,20,27,35,41,52,67,86,98,120,143,158,174,187], 6 if i==0 else 8, 190, 'ref'+str(i))
p=Path('Raw Footage/Reel 1.mp4')
sheet(p,[0,6,16,26,37,46,63,81,101,123,138,150,166,179,195,212,227,244,258,276,300,318,338,356,372,392,412,430,450,457],6,194,'take')
sheet(p,list(range(458,930,22)),6,183,'more')

