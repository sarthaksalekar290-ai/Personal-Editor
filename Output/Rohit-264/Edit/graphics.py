from plan import *
import subprocess as sp,sys
p=sp.Popen(['node',str(home/'capture.cjs'),'--render'],stdout=sp.PIPE)
q=sp.Popen([sys.argv[1],'-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30000/1001','-i','-','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-threads','5','-g','30','-preset','veryfast','-crf','14','-movflags','+faststart',str(home/'Graphics.mp4')],stdin=p.stdout)
p.stdout.close()
assert q.wait()==p.wait()==0
