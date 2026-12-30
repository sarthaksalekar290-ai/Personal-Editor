from pathlib import Path
import hashlib,re
d=Path(__file__).resolve().parent
root=d.parents[1]
old=d/'Editor.before.txt'
md=root/'Editor.md'
s=old.read_text('utf8')
assert hashlib.sha256(old.read_bytes()).hexdigest().upper()=='32CA262A420849964EB9752EDE85C2C880FDB5E5EC1C4B8B6FA0CC63D386717F'
tail=s[s.index('## Default style'):]
tail=tail.replace('## Default style','## Camera and reference notes').replace('Aparna','Sarthak')
tail=re.sub('Use \\*\\*two font families.+?starting pair\\.', 'Use the three approved V2 typefaces above. Keep each in its assigned role and use a supplied project reference for any intentional variation.',tail)
tail=tail.replace('**#FFFFFF**','**#FFFCF6**').replace('**#FFC52E**','**#FFD843**')
tail=tail.replace('Use clean, short, speech-synced white phrases.', 'Use clean, short, speech-synced white phrases with a single legible gold script accent.')
tail=tail.replace('Leave music to Sarthak unless she asks for it in the edit.', 'Leave music to Sarthak unless Sarthak explicitly requests it.')
tail=tail.replace('The primary motion references are','The supplementary motion references are')
tail=tail.replace('exact typefaces, and easing curves cannot be confirmed from the exported files.', 'exact typefaces, and easing curves of those external references cannot be confirmed from their exports. The V2 fonts above were checked in the project source.')
tail=tail.replace('When there is a camera-annotated script, follow its camera cues.', 'Follow the camera cues in the supplied script.')
tail=tail.replace('**Use depth where it is visible.**','**Use depth where it is visible.**')
intro=(d/'approved.txt').read_text('utf8').strip()
prop=(d/'proposal.txt').read_text('utf8').strip()
replace=(intro+'\n\n'+tail.strip()+'\n\n---\n\n'+prop+'\n').encode('utf8')
assert md.read_bytes() in (old.read_bytes(),replace)
assert not any(b in replace for b in [b'Aparna',b'Inter Tight',b'DM Sans',b' she asks',b'#FFC52E'])
assert len(replace)>len(old.read_bytes())
if md.read_bytes()!=replace:md.write_bytes(replace)
print('updated',len(replace),'bytes')
for a in md.read_text(encoding='utf8').splitlines():
 if a.startswith('#'):print(a)
