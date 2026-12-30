from study import *
import wave
def audition(source,fn,d=8,side=False,start=0,speed=1):
 if source=='V3':p=v3
 elif type(source)==int:p=refs[source]
 else:p=lab/source
 filt='pan=mono|c0=0.5*c0-0.5*c1,volume=6dB' if side else 'pan=mono|c0=.5*c0+.5*c1'
 sp.run([ff,'-v','error','-y','-ss',str(start),'-t',str(d),'-i',str(p),'-vn','-af',filt+',aresample=24000,asetrate='+str(round(24000*speed)),'-ar','16000','-f','wav','-ac','1',str(lab/(fn+'.wav'))],check=True)
if __name__=='__main__':
 for i in [0,1]:
  audition(i,'mix'+str(i),7)
  audition(i,'side'+str(i),7,True)
 audition('V3','og',8)

