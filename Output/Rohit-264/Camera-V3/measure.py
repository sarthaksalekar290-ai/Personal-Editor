from inspectcuts import *
import subprocess as sp
ids=[c+i for c in [164,674,912,1340,1398,407] for i in (-1,0)]
img=np.zeros((len(ids)//2*186,1216,3),'uint8')
for j,i in enumerate(ids):
 p=cv.imread(str(d/f'src{i}.png'))[240:426].copy()
 for x in range(50,599,50):
  cv.line(p,(x,0),(x,185),(98,104,90),1)
  cv.putText(p,str(x),(x,15),0,.37,(240,240,240),1,cv.LINE_AA)
 for y in [275,300,325,350,375]:
  cv.line(p,(0,y-240),(607,y-240),(80,106,79),1)
  cv.putText(p,str(y),(0,y-240),0,.42,(225,230,240),1,cv.LINE_AA)
 cv.putText(p,str(i),(30,166),0,.74,(240,243,255),1,cv.LINE_AA)
 img[j//2*186:j//2*186+186,j%2*608:j%2*608+608]=p
cv.imwrite(str(base/'eyeline.jpg'),img,[1,96])
p=sp.run([sys.argv[1],'-hide_banner','-skip_frame','nokey','-i',str(src),'-an','-vf','showinfo','-f','null','NUL'],capture_output=True)
import re
keys=[int(x)//1001 for x in re.findall(r'pts:\s*(\d+)',p.stderr.decode(errors='replace'))]
print('keys:',keys)
print('spans:',[b-a for a,b in zip(keys,keys[1:])])
