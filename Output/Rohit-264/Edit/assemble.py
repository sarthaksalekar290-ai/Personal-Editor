from plan import *
import sys,subprocess as sp,time
ff=sys.argv[1];begin=time.time()
def decode(name):
 return sp.Popen([ff,'-v','error','-threads','3','-i',str(home/name),'-an','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=sp.PIPE)
def finish():
 args=[ff,'-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1080x1920','-r','30000/1001','-i','-']
 for n in ['BackType.mov','FrontType.mov','Voice.wav','Effects.wav']:
  args+=['-threads','2','-i',str(home/n)]
 graph="[0:v]format=yuv444p[b];[1:v]scale=out_color_matrix=bt709,format=yuva444p[rear];[2:v]scale=out_color_matrix=bt709,format=yuva444p[front];[b][rear]overlay=format=yuv444:alpha=straight[half];[half][front]overlay=format=yuv444:alpha=straight,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[video];[3:a]highpass=f=70,equalizer=f=3150:width_type=o:width=1.3:g=1.1[voice];[4:a]volume=1.95[fx];[voice][fx]amix=inputs=2:normalize=0:duration=first,volume=0.959,alimiter=limit=0.835:level=0:latency=1,apad=whole_len=2751549,atrim=end_sample=2751549[a]"
 out=home.parent/'How-he-Became-Hitman-of-Cricket-V1.mp4'
 args+=['-filter_complex_threads','4','-filter_complex',graph,'-map','[video]','-map','[a]','-c:v','libx264','-crf','16','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g','45','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-metadata','title=How he Became Hitman of Cricket','-metadata','artist=Sarthak Salekar',str(out)]
 enc=sp.Popen(args,stdin=sp.PIPE)
 p=decode('Presenter.mp4');g=decode('Graphics.mp4')
 size=1080*1920*3//2
 for i in range(N):
  data=p.stdout.read(size)
  if any(a<=i<b for name,a,b in gfx):data=g.stdout.read(size)
  assert len(data)==size,i
  enc.stdin.write(data)
  if i%200==0:print(i,round(time.time()-begin,1),flush=True)
 enc.stdin.close()
 assert p.wait()==g.wait()==enc.wait()==0
 print(out.name,out.stat().st_size,round(time.time()-begin,1))
if __name__=='__main__':finish()
