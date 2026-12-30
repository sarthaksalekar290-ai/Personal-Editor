from pathlib import Path
import numpy as np,cv2 as cv
import subprocess as sp,sys
root=Path('Output/Diwali-V2')
folder=Path(__file__).parent
sys.path.insert(0,str(root/'Edit'))
from letters import matte,edges,back,front,caption,background,planes
cap=cv.VideoCapture(str(root/'Diwali-V2.mp4'))
if not cap.isOpened():raise SystemExit('Cannot decode')
old=cv.VideoCapture(str(folder/'V2-pass1.mp4'))
arr=np.zeros((3*403,5*216,3),np.uint8)
seq=[0,18,34,83,95,107,135,166,206,224,232,243,318,342,444]
checks=[]
for f in range(450):
 a,frame=cap.read();b,orig=old.read()
 assert a and b
 if f in [60,96,225,340,400,443]:print(f,'Diff to previous pass',round(float(cv.absdiff(frame,orig).mean()),3))
 if f in seq:
  j=seq.index(f);x,y=j%5*216,j//5*403
  arr[y+19:y+403,x:x+216]=cv.resize(frame,(216,384),interpolation=cv.INTER_AREA)
  cv.putText(arr,str(f),(x+3,y+14),0,.45,(222,222,222),1,cv.LINE_AA)
 if f in [210,228,241,34,166,439]:
  cv.imwrite(str(folder/f'detail-{f}.jpg'),cv.resize(frame[:900],(540,450),interpolation=cv.INTER_AREA),[1,94])
 if 299<=f<358:
  source=cv.imread(str(folder/'ghat'/('%03d.png'%(f-299))))
  def gray(a):return cv.resize(cv.cvtColor(a[:1260],cv.COLOR_BGR2GRAY),(162,189),interpolation=cv.INTER_AREA)
  checks.append(float(cv.absdiff(gray(frame),gray(source)).mean()))
cv.imwrite(str(folder/'verified.jpg'),arr,[1,95])
print(len(checks),'ghat frames, luma MAE',np.mean(checks),max(checks))
assert len(checks)==59 and max(checks)<12
matte_pass=0
for f in [0,8,12,19,25,33,37,109,111,119,125,136,144,155,168,174,211,228,241,407,413,420,425,439,446,449]:
 bg=np.zeros((1920,1080,4),np.uint8)
 back(bg,f)
 visible=matte(f)
 assert np.all(bg[:740,:,3][visible==0]==0)
 matte_pass+=1
print('Hair / halo isolation checks passed',matte_pass)
ff=sys.argv[1]
def aud(path):
 return sp.check_output([ff,'-v','error','-i',str(path),'-vn','-ar','48000','-ac','2','-f','s16le','-'])
s=aud(root/'Diwali-V2.mp4')
print('Full-rate decoded audio retention',s==aud('Output/Diwali-15s/Diwali-15s.mp4'),len(s))

