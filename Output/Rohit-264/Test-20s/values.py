from study import *
import wave
for f in ['mix0','mix1','side0','side1','og']:
 with wave.open(str(lab/(f+'.wav')),'rb') as read:
  ss=read.readframes(read.getnframes())
 with wave.open(str(lab/(f+'p.wav')),'wb') as w:
  w.setparams((1,2,16000,len(ss)//2,'NONE','NONE'));w.writeframes(ss)
for k in ['br','ed','v3']:
 a=np.load(lab/(k+'analysis.npy'));au=np.load(lab/(k+'bands.npy'))
 print(k,'levels per band: quiet, median, 9th decile')
 print(np.round(np.percentile(au,[25,50,90],axis=0)).astype(int))
 for l,r in ({'ed':[(0,37),(42,95),(98,188),(194,225)],'br':[(0,62),(63,104),(105,169),(170,212)],'v3':[(0,33),(79,163),(164,246),(327,407),(497,509),(589,598)]}[k]):
  ratio=a[l:r+1,2].copy();ratio[0]=1
  scale=np.cumprod(ratio)
  print(l,'to',r,'relative zoom % every 3 frames:',np.round(100*scale[::3]).astype(int))
  print('fast frames',[(j+l,round(y*100-100,1)) for j,y in enumerate(ratio) if abs(y-1)>.025])
  print('SFX cues',end=' ')
  for ia,ib,lab1 in [(6,8,'lo'),(8,10,'mid'),(10,12,'hi')]:
   vals=10*np.log10(np.sum(10**(au[:,ia:ib]/10),axis=1))
   peaks=[]
   for i in range(max(22,round(l*200/30)),min(len(vals)-22,round((r+1)*200/30))):
    if vals[i]==max(vals[i-22:i+23]) and vals[i]>max(-50,np.percentile(vals,58)):
     peaks.append('%d/%d'%(round(i*30/200),round(vals[i])))
   print(lab1,','.join(peaks),end=' ')
  print()

