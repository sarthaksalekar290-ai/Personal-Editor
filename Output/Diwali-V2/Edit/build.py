from letters import *
import time,sys,shutil
ff=sys.argv[1]
mode=sys.argv[2]
def call(*args,**kwargs):
 return sp.Popen([ff,'-nostdin','-y','-v','error',*map(str,args)],**kwargs)
def writer(name,alpha=False):
 flags=['-c:v','prores_ks','-profile:v','4','-alpha_bits','16','-threads','2','-vendor','apl0'] if alpha else ['-c:v','libx264','-crf','14','-preset','veryfast','-threads','4','-movflags','+faststart','-g','30']
 fmt='yuva444p10le' if alpha else 'yuv420p'
 return call('-f','rawvideo','-pix_fmt','bgra' if alpha else 'bgr24','-video_size','1080x1920','-framerate','30','-i','pipe:0','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format='+fmt,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',*flags,home/name,stdin=sp.PIPE)
def tracks():
 t=time.time()
 bg=writer('BackType.mov',True) if mode!='front' else None
 fg=writer('FrontType.mov',True) if mode!='back' else None
 with (scratch/(mode+'.log')).open('w') as l:
  for i in range(450):
   if bg:
    layer=np.zeros((H,W,4),'uint8');back(layer,i)
    bg.stdin.write(memoryview(layer))
   if fg:
    layer=np.zeros((H,W,4),'uint8');front(layer,i);caption(layer,i)
    fg.stdin.write(memoryview(layer))
   if i%25==0 or i==449:print(i,round(time.time()-t,1),file=l,flush=True)
 for p in (bg,fg):
  if p:p.stdin.close();assert p.wait()==0
def footage():
 p=writer('Presenter.mp4');n=0
 dec=call('-threads',3,'-i',raw,'-an','-frames:v','459','-filter_threads',2,'-vf','scale=in_color_matrix=bt709:out_range=pc,format=bgr24','-f','rawvideo','pipe:1',stdout=sp.PIPE)
 for i in range(450):
  while n<=source(i):
   x=dec.stdout.read(W*H*3);n+=1
  im=np.frombuffer(x,dtype='uint8').reshape(H,W,3)
  z=cv.warpAffine(im,matrix(i),(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
  z=grade(z)
  if i<3:z=cv.blur(z,((3-i)*4+1,2))
  if 358<=i<366:z=cv.convertScaleAbs(z,alpha=1+.064*(1-sm((i-358)/8)),beta=3*(1-sm((i-358)/8)))
  p.stdin.write(memoryview(z))
 p.stdin.close();assert dec.wait()==0 and p.wait()==0
def finish():
 fn=home.parent/'Diwali-V2.mp4'
 # Render the 59-frame insert separately so a change never touches the presenter.
 assert call('-framerate',30,'-i',scratch/'ghat'/'%03d.png','-frames:v',59,'-filter_threads',2,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-threads',4,'-crf','13',home/'Ghat.mp4').wait()==0
 graph="[1:v]setpts=PTS-STARTPTS+299/30/TB[ins];[0:v][ins]overlay=enable='between(n,299,357)':eof_action=pass[plate];[plate]format=yuv444p[base];[2:v]format=yuva444p[far];[3:v]format=yuva444p[near];[base][far]overlay=format=yuv444:alpha=straight[bg];[bg][near]overlay=format=yuv444:alpha=straight,format=yuv420p[v];[4:a][5:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.863:level=0:latency=1,apad=whole_len=720000,atrim=end_sample=720000[a]"
 inputs=[]
 for name in ['Presenter.mp4','Ghat.mp4','BackType.mov','FrontType.mov','Voice.wav','Accents.wav']:
  inputs.extend(['-threads',2,'-i',home/name])
 assert call(*inputs,'-filter_complex_threads',3,'-filter_complex',graph,'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','16','-threads',5,'-g',45,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','224k','-ar',48000,'-t','15','-movflags','+faststart','-metadata','title=Diwali kyun manate hain? | V2',fn).wait()==0
 print(fn.stat().st_size)
if mode in ['tracks','all','back','front']:tracks()
if mode in ['footage','all']:footage()
if mode in ['finish','all']:finish()

