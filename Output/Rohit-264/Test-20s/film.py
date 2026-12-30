from test_camera import *
def head(fn):
 return sp.check_output([ff,'-v','error','-i',str(fn),'-map','0:v:0','-c:v','copy','-f','framehash','-hash','sha256','-']).decode().split('#extradata 0,')[1].splitlines()[0]
def writer(name):
 return sp.Popen([ff,'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','pipe:0','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-c:v','libx264','-crf','16','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g','45','-video_track_timescale','30000',str(name)],stdin=sp.PIPE)
def movie():
 start=time.time()
 inp=rawframes();tp=topframes()
 lines=['ffconcat version 1.0']
 key=head(lab/'orig01.mp4')
 for j,(a,b) in enumerate(zip(spans,spans[1:])):
  use=j%2==0
  filename=lab/(('test%02d' if use else 'orig%02d')%j+'.mp4')
  if use:wr=writer(filename)
  for i in range(a,b):
   fill(inp,tp,i,use)
   if use:
    if i in (161,162,163):continue
    for k in ([161,162,163,164] if i==164 else [i]):
     fr=frame(k)
     wr.stdin.write(memoryview(fr))
     if k%50==0:print(k,round(time.time()-start,1),flush=True)
     if k not in (163,164):del buf[k],fg[k]
  if use:
   wr.stdin.close();assert wr.wait()==0
  assert head(filename)==key
  lines+=["file '%s'"%filename.name,'duration %.9f'%((b-a)*1001/30000)]
  print(j,filename.name,round(time.time()-start,1),flush=True)
 assert inp.wait()==tp.wait()==0
 (lab/'shots.txt').write_text('\n'.join(lines)+'\n')
 sp.run([ff,'-nostdin','-y','-v','error','-f','concat','-safe','0','-auto_convert','0','-i',str(lab/'shots.txt'),'-map','0:v:0','-c','copy','-video_track_timescale','30000','-movflags','+faststart',str(lab/'picture.mp4')],check=True)
if __name__=='__main__':movie()

