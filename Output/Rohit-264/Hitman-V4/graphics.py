from renderframe import *
import letters as art,cv2 as cv,numpy as np,time
from pathlib import Path
v=Path(__file__).resolve().parent
def make():
 js=(v/'base.js').read_text(encoding='utf8')
 js=js.replace(" function draw(f){","\n".join((v/name).read_text(encoding='utf8') for name in ['catch.js','board.js','book.js'] if (v/name).exists())+"\n function draw(f){")
 js=js.replace("if(f>=510&&f<589)ticket(f)","""if(f>=510&&f<589)ticket(f)
  if(f>=695&&f<848)chance(f)
  if(f>=949&&f<1118)innings(f)
  if(f>=1411&&f<1606)margin(f)""").replace("cricket-study","hitman-four").replace("()=>20","()=>57.32393333333333")
 (v/'motion.js').write_text(js,encoding='utf8')
 html=(v/'base.html').read_text(encoding='utf8')
 lines=''.join(f'  <div id="{name}" class="clip" data-track-index="0" data-track-kind="graphics" data-start="{a*1001/30000}" data-duration="{(b-a)*1001/30000}"></div>\n' for name,a,b in art.gfx[4:])
 (v/'index.html').write_text(html.replace('20s motion test','V4 • graphic layers').replace("cricket-study","hitman-four").replace('duration="20"','duration="57.32393333333333"').replace('Four cricket','Seven cricket').replace('  <canvas',lines+'  <canvas'),encoding='utf8')
def render(a,b):
 t=time.time()
 p=sp.Popen(['node',str(v/'run.cjs'),str(-a),str(b)],stdout=sp.PIPE)
 wr=writer(v/f'g{a}.mp4')
 prev=None
 for i in range(a,b):
  data=p.stdout.read(1080*1920*4)
  assert len(data)==1080*1920*4
  pic=cv.cvtColor(np.frombuffer(data,'uint8').reshape((1920,1080,4)),cv.COLOR_RGBA2BGR)
  if art.visible(i):
   pixels=tuple((s,min(7,i-f)) for x,y,z in art.captions if x<=i<y for f,s,j in z)
   if prev!=pixels:
    layer=np.zeros((1920,1080,4),'uint8')
    art.caption(layer,i)
    prev=pixels
   art.composite(pic[1160:1680],layer[1160:1680])
  wr.stdin.write(memoryview(pic))
  if i%50==0:print('frame',i,round(time.time()-t,1),flush=True)
 wr.stdin.close()
 assert not p.stdout.read() and p.wait()==0 and wr.wait()==0
 print('scene finished',a,b,round(time.time()-t,1),flush=True)
if __name__=='__main__':
 make()
 for name,a,b in art.gfx:
  if str(a) in sys.argv[2:]:render(a,b)
