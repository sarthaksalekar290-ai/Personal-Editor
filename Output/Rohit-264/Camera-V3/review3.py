from build_v3 import *
import json
def decodeframes(path):
 p=sp.Popen([ff,'-nostdin','-v','error','-xerror','-threads','3','-i',str(path),'-map','0:v:0','-filter_threads','2','-vf','scale=w=234:h=416:in_color_matrix=bt709:flags=area,format=bgr24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
 z=np.empty((1718,416,234,3),np.uint8)
 for i in range(len(z)):
  n=p.stdout.readinto(memoryview(z[i]));assert n==234*416*3,(n,i)
 assert not p.stdout.read(1) and p.wait()==0
 return z
def diffs(x):
 return np.array([np.mean(cv.absdiff(a,b)) for a,b in zip(x[:-1],x[1:])])
def check():
 v2=decodeframes(src);v3=decodeframes(final)
 ids=[c+j for c in [164,674,912,1340] for j in [-5,-2,-1,0,1,4,8]]
 sheet(v3,ids,7,196,'checked',308)
 ids=[a+j for a in [407,497,589,848,1118,1398,1606] for j in [-1,0,3,7,10]]
 sheet(v3,ids,5,151,'checked-b',238)
 gfx=[i for _,a,b in art.gfx for i in range(a,b)]
 assert all(np.array_equal(v3[i],v2[i]) for i in gfx)
 data={'frames':len(v3),'illustration_frames_matching':len(gfx)}
 for c in [164,674,912,1340]:
  print('cut',c,flush=True)
  data[c]={}
  for tag,v in [('V2',v2),('V3',v3)]:
   m=diffs(v[c-6:c+6,:255])
   print(tag,np.round(m,2),flush=True)
   data[c][tag]=[float(x) for x in m]
 ring=np.array([np.mean(cv.absdiff(a,b)) for a,b in zip(v2,v3)])
 tops=sorted([(round(float(ring[i]),2),i) for i in range(1718) if i not in change],reverse=True)
 print('Max residual away from camera changes',tops[:5])
 print('Check abrupt jumps in changed shots:',[(i,round(float(v),2)) for i,v in enumerate(diffs(v3),start=1) if i in change and v>10])
 (base/'compare.json').write_text(json.dumps(data,indent=2))
if __name__=='__main__':check()

