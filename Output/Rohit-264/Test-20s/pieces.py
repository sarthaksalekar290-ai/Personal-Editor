from study import *
fps=30000/1001
spans=[0,34,79,247,327,408,497,510,589,599]
def split():
 sp.run([ff,'-v','error','-y','-i',str(v3),'-frames:v','640','-an','-c:v','copy','-f','segment','-segment_frames',','.join(map(str,spans[1:-1])),'-reset_timestamps','1','-segment_format_options','video_track_timescale=30000','-segment_list',str(lab/'times.csv'),'-segment_list_type','csv',str(lab/'orig%02d.mp4')],check=True)
 for j,(a,b) in enumerate(zip(spans,spans[1:])):
  v=cv.VideoCapture(str(lab/('orig%02d.mp4'%j)))
  print(a,b,b-a,int(v.get(7)))
  v.release()
if __name__=='__main__': split()

