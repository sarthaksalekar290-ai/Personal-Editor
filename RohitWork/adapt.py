from pathlib import Path
p=Path('Output/Rohit-264/Edit')
t=Path('Output/Diwali-V2/Edit/letters.py').read_text()
t='from design import *\nedges=np.load(home/"Hairline.npy").astype("float32")/4\n'+t[t.index('def matte'):t.index('def picture')]
t=t[:t.index(' e=edges')]+''' e=edges[i].copy()
'''+t[t.index(' m=matrix(i)'):]
t=t.replace("if str(i) in edges.files:","if any(a<=i<b for a,b,*_ in background):")
t=t.replace('def caption(dst,i):','def caption(dst,i):\n if not visible(i):return')
t=t.replace('line=1388 if i<299 or i>=358 else 1424','line=1424 if insert(i) else 1388')
t=t.replace('shade=np.minimum(.95,shadow*.0039+cloud*.0027)','shade=np.minimum(.975,shadow*.0063+cloud*.0044+soft*.002)')
t=t.replace('(.93,(cloud*.92+mid*.69+soft*.47)','(.93,(cloud*.75+mid*.56+soft*.39)')
t=t.replace("if p<.8:","if p<.8:")
(p/'letters.py').write_text(t)

