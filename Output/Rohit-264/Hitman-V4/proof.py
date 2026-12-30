from pathlib import Path
import cv2 as cv, numpy as np
v=Path(__file__).resolve().parent
cap=cv.VideoCapture(str(next(v.glob('How*V4.mp4'))))
pages=[
[592,598,599,603,628,648,662,673,674,687,694,696,715,719,728,749,755,756,770,789,804,815,822,831,840,847,848,862,880,896],
[911,912,917,948,949,966,985,1001,1018,1029,1037,1045,1053,1067,1100,1117,1118,1130,1153,1181,1209,1227,1259,1289,1319,1339,1340,1368,1386,1409],
[1411,1424,1441,1453,1469,1483,1509,1529,1548,1562,1588,1603,1605,1606,1627,1640,1664,1679,1700,1717]]
w=185;h=329
k=0
for j,page in enumerate(pages):
 n=6 if j<2 else 5
 a=np.zeros((len(page)//n*(h+18),n*w,3),'uint8')
 for u,i in enumerate(page):
  if i-k>120:cap.set(1,i);k=i
  while k<i:cap.grab();k+=1
  ok,z=cap.read();assert ok;k+=1
  y=(u//n)*(h+18);x=(u%n)*w
  a[y:y+h,x:x+w]=cv.resize(z,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(a,str(i),(x+4,y+h+15),0,.45,(250,250,250))
 cv.imwrite(str(v/f'final{j}.jpg'),a,[1,95])
 print(j,'done',flush=True)

