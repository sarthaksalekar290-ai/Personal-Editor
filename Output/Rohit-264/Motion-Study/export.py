import subprocess as sp,sys,math,time,hashlib
from pathlib import Path
import cv2 as cv, numpy as np
root=Path(__file__).resolve().parent
ff=sys.argv[1]
base=root.parent
work=root.parents[2]
src=base/'Test-20s'/'Rohit-20s-Zoom-SFX-Test.mp4'
fg=base/'Edit'/'FrontType.mov'
N=[0,34,79,247,327,408,497,510,589,599]
out=root/'Rohit-20s-Motion-Test-02.mp4'
def parts():
 sp.run([ff,'-y','-v','error','-i',str(src),'-map','0:v:0','-c','copy','-an','-f','segment','-segment_frames',','.join(map(str,N[1:-1])),'-reset_timestamps','1','-segment_format_options','video_track_timescale=30000',str(root/'base%d.mp4')],check=True)
 for j,(a,b) in enumerate(zip(N,N[1:])):
  v=cv.VideoCapture(str(root/f'base{j}.mp4'))
  print(a,b,b-a,int(v.get(7)),flush=True);assert v.get(7)==b-a
  v.release()
def hashes(path,aud=False):
 v=sp.check_output([ff,'-v','error','-i',str(path),'-map','0:a:0' if aud else '0:v:0','-c','copy','-f','framehash','-hash','sha256','-']).decode().splitlines()
 return [l for l in v if l.startswith('#extradata')], {int(l.split(',')[2]):(int(l.split(',')[3]),l.split(',')[-1].strip()) for l in v if l.startswith('0,')}
def shot(k):
 a,b=N[k:k+2]
 outp=root/f'gfx{k}.mp4'
 st=time.time()
 p=sp.Popen(['node',str(root/'run.cjs'),str(-a),str(b)],stdout=sp.PIPE)
 graph=f'[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv444p[sc];[1:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,scale=out_color_matrix=bt709,format=yuva444p[overlay];[sc][overlay]overlay=format=yuv444:alpha=straight,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[final]'
 args=[ff,'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30000/1001','-i','pipe:0','-threads','1','-i',str(fg),'-filter_complex_threads','3','-filter_complex',graph,'-map','[final]','-an','-frames:v',str(b-a),'-c:v','libx264','-crf','16','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g','45','-video_track_timescale','30000',str(outp)]
 enc=sp.Popen(args,stdin=p.stdout);p.stdout.close()
 assert p.wait()==enc.wait()==0
 h,meta=hashes(outp)
 print('Rendered',a,b,len(meta),round(time.time()-st,2),'s',flush=True)
 assert len(meta)==b-a
 assert h==hashes(root/'base0.mp4')[0],h
def join():
 fl=['ffconcat version 1.0']
 for j,(a,b) in enumerate(zip(N,N[1:])):
  nm='gfx' if j%2 else 'base'
  fl+=["file '%s%d.mp4'"%(nm,j),'duration %.9f'%((b-a)*1001/30000)]
 (root/'assembly.txt').write_text('\n'.join(fl)+'\n')
 sp.run([ff,'-y','-v','error','-f','concat','-safe','0','-auto_convert','0','-i',str(root/'assembly.txt'),'-i',str(src),'-map','0:v:0','-map','1:a:0','-map_metadata','1','-c','copy','-video_track_timescale','30000','-movflags','+faststart','-metadata','title=How he Became Hitman of Cricket | Motion Study 02',str(out)],check=True)
def check():
 a=hashes(src)[1];b=hashes(out)[1]
 original=[i for j,(u,v) in enumerate(zip(N,N[1:])) if j%2==0 for i in range(u,v)]
 assert a.keys()==b.keys() and len(a)==599
 keep=[i//1001 for i in sorted(a) if a[i]==b[i]]
 assert original==keep
 assert hashes(src,True)==hashes(out,True)
 print('audio exactly copied;',len(keep),'untouched frames;',len(a)-len(keep),'new')
 msg=sp.run([ff,'-nostats','-hide_banner','-xerror','-threads','4','-i',str(out),'-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
 print('\n'.join(l for l in msg.splitlines() if 'Duration:' in l or 'Stream #0:' in l or 'frame=' in l)[:880])
 print('Output',out.stat().st_size,flush=True)
 for f in [src,work/'Editor.md',work/'system.md',base/'Camera-V3'/'How-he-Became-Hitman-of-Cricket-V3.mp4']:print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
def sheet(kk,ids,w=234,n=4):
 v=cv.VideoCapture(str(out if kk=='review' else root/('gfx'+kk+'.mp4')))
 h=round(w*1920/1080)
 q=np.zeros(((h+19)*math.ceil(len(ids)/n),w*n,3),'uint8')
 for j,i in enumerate(ids):
  v.set(1,i if kk=='review' else i-N[int(kk)])
  ok,p=v.read();assert ok
  x=w*(j%n);y=(h+19)*(j//n)
  q[y:y+h,x:x+w]=cv.resize(p,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(q,str(i),(x+7,y+h+14),0,.45,(225,225,225))
 v.release();cv.imwrite(str(root/(kk+'.jpg')),q,[1,96])
if __name__=='__main__':
 for k in sys.argv[2:]:
  if k=='split':parts()
  elif k=='finish':join();check();sheet('review',[34,44,53,76,247,261,286,318,410,436,459,491,511,525,546,582],217)
  else:
   shot(int(k));a,b=N[int(k):int(k)+2];sheet(k,[a,(2*a+b)//3,(a+2*b)//3,b-1])

