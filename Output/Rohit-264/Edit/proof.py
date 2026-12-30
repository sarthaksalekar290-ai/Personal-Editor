from letters import *
def sheet(ids,file='type',w=229,n=5):
 v=cv.VideoCapture(str(home/'Presenter.mp4'))
 h=round(w*16/9)
 sheet=np.zeros(((len(ids)+n-1)//n*(h+20),w*n,3),'uint8')
 at=0
 for j,i in enumerate(ids):
  if i-at>48 or at>i:v.set(1,i);at=i
  while at<i:v.grab();at+=1
  status,im=v.read();at+=1
  if insert(i) and (scratch/f'{i}.jpg').exists():im=cv.imread(str(scratch/f'{i}.jpg'))
  for layer in layers(i):composite(im,layer)
  x=j%n*w;y=j//n*(h+20)
  sheet[y+20:y+20+h,x:x+w]=cv.resize(im,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(sheet,str(i),(x+6,y+15),0,.49,(210,210,210),1,cv.LINE_AA)
 cv.imwrite(str(scratch/(file+'.jpg')),sheet,[1,94])
if __name__=='__main__':sheet([0,13,31,100,126,145,194,223,242,384,648,665,691,870,896,1163,1192,1271,1297,1327,1393,1408,1627,1697,1717])
