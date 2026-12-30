from inspectcuts import *
import subprocess as sp
ff=sys.argv[1]
f=d/'reels'
f.mkdir(exist_ok=True)
spans=[0,124,209,372,408,497,510,589,695,848,949,1118,1163,1298,1411,1606,1651,1718]
def packet(path,audio=False):
 val=sp.check_output([ff,'-v','error','-i',str(path),'-map','0:a:0' if audio else '0:v:0','-c','copy','-f','framehash','-hash','sha256','-']).decode().splitlines()
 return [x for x in val if x.startswith('0,')]
def split():
 sp.run([ff,'-v','error','-y','-i',str(src),'-map','0:v:0','-c:v','copy','-an','-f','segment','-segment_frames',','.join(map(str,spans[1:-1])),'-reset_timestamps','1','-segment_format_options','video_track_timescale=30000','-segment_list',str(f/'times.csv'),'-segment_list_type','csv',str(f/'original%02d.mp4')],check=True)
 for j,(a,b) in enumerate(zip(spans,spans[1:])):
  v=cv.VideoCapture(str(f/('original%02d.mp4'%j)))
  assert int(v.get(7))==b-a,(a,b,v.get(7))
  v.release()
def concat(result,trial=False):
 ls=['ffconcat version 1.0']
 for j,(a,b) in enumerate(zip(spans,spans[1:])):
  part='original' if trial or j%2==0 else 'new'
  ls.append("file '%s%02d.mp4'"%(part,j))
  ls.append('duration %.9f'%((b-a)*1001/30000))
 (f/'join.txt').write_text('\n'.join(ls)+'\n')
 sp.run([ff,'-y','-v','error','-f','concat','-safe','0','-auto_convert','0','-i',str(f/'join.txt'),'-i',str(src),'-map','0:v:0','-map','1:a:0','-map_metadata','1','-c','copy','-video_track_timescale','30000','-movflags','+faststart',str(result)],check=True)
 aa,bb=packet(src),packet(result)
 print('Original vs export',len(aa),len(bb))
 print('Changed packets',sum(x!=y for x,y in zip(aa,bb)))
 print('First DTS/PTS',aa[0][:45],bb[0][:45],'last',aa[-1][:45],bb[-1][:45])
 print('Audio packets identical',packet(src,True)==packet(result,True))
 if trial:assert aa==bb
if __name__=='__main__':
 split()
 concat(f/'test.mp4',True)

