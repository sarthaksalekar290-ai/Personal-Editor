from hear import *
import wave
def make(name,clips):
 x=[]
 for p,st,end,sid in clips:
  if isinstance(p,int):p=refs[p]
  src=pcm(p,end+.02)[round(st*sr):round(end*sr)]
  m=(src[:,0]-src[:,1])*.5 if sid else src.mean(1)
  if sid:m*=1.75
  x.extend([m,np.zeros(2400)])
 data=np.concatenate(x)
 buf=sp.check_output([ff,'-nostdin','-v','error','-f','f32le','-ac','1','-ar','48000','-i','-','-ar','16000','-f','s16le','-'],input=data.astype('float32').tobytes())
 with wave.open(str(lab/(name+'.wav')),'wb') as w:
  w.setparams((1,2,16000,len(buf)//2,'NONE','NONE'));w.writeframes(buf)
if __name__=='__main__':
 make('cutfocus',[(1,7,10.7,0),(1,13,15.7,0),(0,8.8,12.2,0),(0,16.7,20.6,0)])
 make('room',[(v3,7.7,20.5,0)])
 make('isol',[(lab.parent/'Score-V2'/'SFX-Plus-2.2dB.wav',0,2,0),(lab.parent/'Score-V2'/'SFX-Plus-2.2dB.wav',7.9,9.15,0),(lab.parent/'Score-V2'/'SFX-Plus-2.2dB.wav',13.52,19.8,0)])

