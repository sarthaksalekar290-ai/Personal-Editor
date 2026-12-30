from pathlib import Path
import cv2 as cv,sys
typ=Path(__file__).resolve().parent
with (typ/'frame-status.txt').open('w') as log:
 cap=cv.VideoCapture('Output/Diwali-Sound/Diwali-V2-SFX.mp4')
 print(cap.isOpened(),cap.get(cv.CAP_PROP_FRAME_COUNT),file=log,flush=True)
 for k in range(343):
  ok=cap.grab()
  if k in [34,86,166,342]:
   assert ok
   ret,im=cap.retrieve()
   assert ret
   cv.imwrite(str(typ/f'v2_{k}.png'),im)
   print(k,im.shape,file=log,flush=True)
 cap.release()
