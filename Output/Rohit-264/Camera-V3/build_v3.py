from smooth import *
from splices import spans,f,ff,sp,concat,packet
import time
final=base/'How-he-Became-Hitman-of-Cricket-V3.mp4'
def hdr(fn):
 return sp.check_output([ff,'-v','error','-i',str(fn),'-map','0:v:0','-c:v','copy','-f','framehash','-hash','sha256','-']).decode().split('#extradata 0,')[1].splitlines()[0]
def render(j):
 a,b=spans[j:j+2]
 source=f/('original%02d.mp4'%j)
 target=f/('new%02d.mp4'%j)
 dec=sp.Popen([ff,'-v','error','-threads','2','-i',str(source),'-an','-filter_threads','1','-vf','scale=in_color_matrix=bt709:out_range=pc,format=bgr24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
 enc=sp.Popen([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','pipe:0','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-c:v','libx264','-crf','16','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g','45','-video_track_timescale','30000',str(target)],stdin=sp.PIPE)
 for i in range(a,b):
  data=dec.stdout.read(1080*1920*3);assert len(data)==1080*1920*3
  if i in change:
   frame=proof(i)
   data=memoryview(frame)
  enc.stdin.write(data)
 enc.stdin.close()
 assert dec.wait()==enc.wait()==0
 assert hdr(source)==hdr(target),(hdr(source),hdr(target))
 print('angle segment',j,a,b,'finished',round(time.time()-start,1),flush=True)
def verify():
 aa,bb=packet(src),packet(final)
 assert len(aa)==len(bb)==1718
 assert packet(src,True)==packet(final,True)
 def bytime(lines):
  return {int(e.split(',')[2]):(int(e.split(',')[3]),e.split(',')[-1].strip()) for e in lines}
 s,t=bytime(aa),bytime(bb)
 assert len(t)==1718 and s.keys()==t.keys()
 assert all(t[k][0]==1001 for k in t)
 same={k//1001 for k in t if s[k]==t[k]}
 graphics=set(i for _,a,b in art.gfx for i in range(a,b))
 assert graphics<=same
 assert all(i in same for j in range(0,len(spans)-1,2) for i in range(spans[j],spans[j+1]))
 print('Original camera and graphics packets',len(same),'of which graphics',len(graphics),flush=True)
 data=final.read_bytes()
 assert data.index(b'moov')<data.index(b'mdat')
 print('File size',len(data),flush=True)
if __name__=='__main__':
 start=time.time()
 for j in range(1,len(spans)-1,2):
  if len(sys.argv)==2 or str(j) in sys.argv[2:]:render(j)
 concat(final)
 verify()


