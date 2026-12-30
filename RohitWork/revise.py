from pathlib import Path
p=Path('Output/Rohit-264/Edit')
def patch(n,pairs):
 file=p/n
 s=file.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 file.write_text(s)
patch('design.py',[('(510,565)','(509,565)'),('(634,695)','(634,697)'),('(1137,1209),','(1137,1210),'),('(1241,1339),','(1238,1339),'),('(1360,1398),','(1360,1400),'),('(1423,1482)','(1423,1483)'),('(1051,1096)','(1053,1096)')])
patch('letters.py',[('   mask,dy=ms[j]','   at=max(a,min(at-2 if j else at,b-9))\n   mask,dy=ms[j]')])
patch('assemble.py',[('format=yuv420p[video]','format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[video]'),('[voice][4:a]amix','[4:a]volume=1.95[fx];[voice][fx]amix'),('volume=1.12','volume=0.959')])

