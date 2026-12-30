import subprocess as sp,sys
ff=sys.argv[1]

def head(fn):
 return sp.check_output([ff,'-v','error','-i',str(fn),'-map','0:v:0','-c:v','copy','-f','framehash','-hash','sha256','-']).decode().split('#extradata 0,')[1].splitlines()[0]
def writer(name):
 return sp.Popen([ff,'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','pipe:0','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-c:v','libx264','-crf','16','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g','45','-video_track_timescale','30000',str(name)],stdin=sp.PIPE)
