from sample import *
tmp=D/'image-track.mp4'
final=D/'Rohit-V4-Golden-Hour-5s.mp4'
n0=round(N0*1001/30000*48000)
def run():
 start=time.time(); load(range(N0,N1))
 args=[ff,'-y','-v','error','-nostdin','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','pipe:0','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-c:v','libx264','-crf','15','-preset','veryfast','-threads','5','-bf','0','-g','50','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','30000',str(tmp)]
 wr=sp.Popen(args,stdin=sp.PIPE)
 try:
  for i in range(N0,N1):
   im=render(i);wr.stdin.write(memoryview(im))
   if (i-N0+1)%25==0:print(i-N0+1,round(time.time()-start,1),flush=True)
 finally:
  wr.stdin.close();assert wr.wait()==0
def mux():
 sp.run([ff,'-nostdin','-v','error','-y','-i',str(tmp),'-i',str(V/'Mix-V4.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-bsf:v',"setts=duration='if(eq(N,149),851,1001)'",'-video_track_timescale','30000','-af',f'atrim=start_sample={n0}:end_sample={n0+240000},asetpts=PTS-STARTPTS,afade=t=in:d=0.004,afade=t=out:st=4.988:d=0.012','-ar','48000','-c:a','aac','-b:a','256k','-movflags','+faststart','-metadata','title=Rohit Sharma | Golden Hour | 5s grade test',str(final)],check=True)
if __name__=='__main__':
 if 'encode' in sys.argv:run()
 mux()
