from pathlib import Path
import base64,re,cv2
out=Path('Output/Diwali-15s')
part=out/'diwali-timeline.html'
w=Path('Review15')
s=part.read_text(encoding='utf-8')
s=s.replace('SPRITE_HERE',base64.b64encode((w/'diwali-grid.webp').read_bytes()).decode()).replace('DATA_HERE',(w/'time-data.json').read_text()).replace("'City'","'Naam'").replace('min-width:570px','min-width:640px').replace("const txt=d.layers.flat()", "const txt=d.layers.flat()").replace("el('#pe-words').textContent=txt?", "el('#pe-words').textContent=(f===38||f===39)?'“Yeh toh”':(f>=45&&f<54)?'“Yeh toh aap”':(f>=40&&f<45)?'“Yeh toh”':(f>=258&&f<276)?'“toh wahaan”':(f>=323&&f<332)?'“diya”':(f>=361&&f<373)?'“Isiliye”':txt?")
part.write_text(s,encoding='utf8')
s=part.read_text(encoding='utf8')
assert 'SPRITE_HERE' not in s and 'DATA_HERE' not in s and len(s)<1000000 and chr(92)+'n' not in s and chr(92)+'"' not in s
script=s.split('<script>')[1].split('</script>')[0]
assert set(re.findall(r"el\('#([\w-]+)'\)",script))<=set(re.findall('id="([\\w-]+)"',s))
(w/'timecheck.js').write_text(script,encoding='utf8')
v=cv2.VideoCapture(str(out/'Diwali-Timeline.mp4'))
print(part.stat().st_size,[v.get(n) for n in (3,4,5,7)])
assert v.get(7)==450 and v.get(5)==30
n=0
while v.grab():n+=1
assert n==450
print('Timeline video OK',n)
