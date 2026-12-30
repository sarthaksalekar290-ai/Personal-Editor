from letters import *
import time
def writer(n,h):
 return sp.Popen([sys.argv[1],'-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s','1080x'+str(h),'-r','30000/1001','-i','-','-an','-filter_threads','1','-pix_fmt','argb','-c:v','qtrle','-g','120',str(home/n)],stdin=sp.PIPE)
if __name__=='__main__':
 mode=sys.argv[2]
 p=writer('BackType.mov' if mode=='back' else 'FrontType.mov',1920)
 t=time.time()
 empty=np.zeros((1920,1080,4),'uint8')
 prev=None
 for i in range(N):
  if mode=='back':
   if any(a<=i<b for a,b,*_ in background):
    im=empty.copy()
    back(im,i)
   else:im=empty
  else:
   if any(a<=i<b for a,b,*_ in planes):
    im=empty.copy()
    front(im,i)
    caption(im,i)
    prev=None
   elif visible(i):
    key=tuple((s,min(i-at,6)) for a,b,ws in captions if a<=i<b for at,s,c in ws if i>=at)
    if key!=prev:
     im=empty.copy()
     caption(im,i)
     prev=key
   else:im=empty;prev=None
  p.stdin.write(memoryview(im))
  if i%200==0:print(i,round(time.time()-t,1),flush=True)
 p.stdin.close()
 assert p.wait()==0
 print('Finished',mode,round(time.time()-t,1))
