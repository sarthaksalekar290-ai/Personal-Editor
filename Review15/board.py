from pathlib import Path
import base64,cv2 as cv,sys
root=Path(__file__).resolve().parents[1]
out=root/'Output'/'Diwali-15s'
out.mkdir(exist_ok=True)
p=out/'Diwali-Storyboard.html'
raw=root/'Raw Footage'/'Reel 1.mp4'
beats=[
(0,37,31, 'Diwali kyun manate hain?', 'Question','1.28× se 1.02×','F02 pe “Diwali” left mein aaye. F12 se camera khule. “Kyun” ke baad “manate hain?” saamne ki plane par aaye. F30 se question hold karo.'),
(38,96,65, 'Yeh toh aap sabko pata hoga ki…','Seedhi baat','1.15× close','F38 par fresh close shot. “Yeh toh aap sabko” aur “pata hoga” ko ek hi jagah rakho. F85 pe “ki” aate hi nazar ko follow karo.'),
(97,179,166, 'Ram ji jab chaudah saal ke vanvaas mein gaye the,','14 saal','1.21× se 1.01×','F101 par “Ram ji”, phir “jab”. F125 pe frame khule. “14” pe soft tap aaye. “Saal ke” ke neeche “vanvaas” F146 ke aas-paas land kare. F166 se hold.'),
(180,252,240, 'aur woh jo wapas Ayodhya laute,','Ghar wapsi','1.23× se 1.04×','F185 par “aur”, phir “woh jo wapas”. F215 se doosri plane par “Ayodhya” aaye. “Laute” ko F236 se gesture ke paas hold karo.'),
(253,298,278, 'toh wahaan ki janta ne','Swagat','1.13× medium close','F260 par chhota white caption. “Janta ne” par haath dikhne do. F299 par gesture se diya wale shot mein cut karo.'),
(299,357,333, 'unka swagat diya jala ke kiya tha.','Diya','Macro insert','F299 par mitti ke diye ka close-up. “Diya” par lau tez ho. F323 se “diya jala ke” aur F345 par “kiya tha” ko neeche hold karo.'),
(358,392,384, 'Isiliye Diwali ko','Wapas camera par','1.19× close','F358 pe presenter par laut aao. Haath ki movement ke saath “Isiliye” se “Diwali ko” tak ek hi caption banao. F393 pe caption hatao.'),
(393,449,441, 'roshni ka tyohar kaha jaata hai.','Roshni ka tyohar','1.19× se 1.01×','F396 se frame khule. “Roshni” ko warm yellow mein lao. “Ka tyohar” doosri plane par settle ho. F427 se last words add karo aur F449 tak frame hold karo.')]
def stills(fn,frames):
 v=cv.VideoCapture(str(fn));i=0;ans=[]
 for fr in frames:
  while i<fr:v.grab();i+=1
  ok,f=v.read();i+=1
  assert ok
  im=cv.resize(f,(342,608),interpolation=cv.INTER_AREA)
  ans.append('data:image/jpeg;base64,'+base64.b64encode(cv.imencode('.jpg',im,[1,90])[1]).decode())
 v.release();return ans
pre=stills(raw,[a[2]+4*(a[2]>=180)+5*(a[2]>=358) for a in beats])
after=stills(out/'Diwali-15s.mp4',[a[2] for a in beats]) if 'review' in sys.argv else None
html="""<!DOCTYPE html><html lang="hi-Latn"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Diwali • 15-second storyboard</title>
<style>*{box-sizing:border-box}body{background:#171613;color:#f8f5ed;margin:0 auto;padding:34px 5vw 42px;max-width:1310px;font:16px/1.46 'Segoe UI',Arial,sans-serif}header,footer,.bar{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}header,.bar,footer,.cut{font:600 12px/1.5 Consolas,monospace;letter-spacing:1.2px;text-transform:uppercase}header{color:#ffce55}h1{font:900 clamp(38px,6.1vw,88px)/1.03 Arial,sans-serif;letter-spacing:-.065em;margin:30px 0 14px}em{font-style:normal;color:#ffc52e}h2{font-size:23px;line-height:1.12;margin:0 0 12px;letter-spacing:-.8px}p{color:#c7c3b9;margin:8px 0 0;max-width:75ch}.bar{border-top:1px solid #545048;padding:20px 0 4px;margin:25px 0 0;color:#e6e0d6}main{display:grid;grid-template-columns:1fr 1fr;gap:0 34px}article{display:grid;grid-template-columns:39% 1fr;gap:18px;border-bottom:1px solid #504c43;padding:22px 0;align-items:center}img{display:block;width:100%;aspect-ratio:9/16;background:#282622}article p{font-size:14px;line-height:1.48}.cut{color:#ffcf5b;font-size:11.5px;letter-spacing:.5px;margin-bottom:12px}small{font:12px/1.4 Consolas,monospace;color:#d2cec3;display:block;margin-top:14px}button{border:1px solid #ffca42;border-radius:99px;font:600 13px 'Segoe UI';background:transparent;color:#ffca42;cursor:pointer;padding:7px 16px}button[aria-pressed=true]{background:#ffca42;color:#221d0e}footer{padding-top:23px;font-size:11px;color:#c9c1af;letter-spacing:.5px}@media(max-width:910px){main{grid-template-columns:1fr}article{grid-template-columns:min(40%,208px) 1fr}}@media(max-width:445px){body{padding:24px 4vw}article{gap:13px}article p{font-size:13px}h2{font-size:19px}.cut{font-size:10px}}@media print{body{background:white;color:black;padding:0}main{grid-template-columns:1fr 1fr}p,small,.cut,header,footer,.bar{color:#333!important}article{break-inside:avoid}button{display:none}}</style>
<header><span>Personal Editor &nbsp; / &nbsp; Reel 01</span><span>15.00 s &nbsp; • &nbsp; 9:16 &nbsp; • &nbsp; 30 fps</span></header>
<h1>Diwali <em>kyun</em> manate hain?</h1>
<p>Pehle sawaal, phir Ram ji ki Ayodhya wapsi aur aakhir mein jalta hua diya. Aakhri line mein “roshni” ka rang usi lau se milta hai.</p>
<div class="bar"><span>Storyboard &nbsp; / &nbsp; 08 shots</span>"""
if after:html+='''<div><button onclick="setview(0)" aria-pressed="false">Raw footage</button> <button onclick="setview(1)" aria-pressed="true">Final edit</button></div>'''
else:html+='<span>Raw footage</span>'
html+='</div><main>'
for j,(a,b,fr,line,label,crop,note) in enumerate(beats):
 img=after[j] if after else pre[j]
 html+=f'<article><img alt="{label}" src="{img}" data-raw="{pre[j]}"><div><div class="cut">{j+1:02} &nbsp; {a/30:05.2f} – {(b+1)/30:05.2f} s</div><h2>“{line}”</h2><p>{note}</p><small>{crop}<br>F{a:03} – F{b:03}</small></div></article>'
html+='''</main><footer><span>Reel 1.mp4 &nbsp; / &nbsp; Original voice &nbsp; + &nbsp; soft accents</span><span>1080 × 1920 &nbsp; / &nbsp; 450 frames</span></footer><script>const pics=[...document.images],fin=pics.map(i=>i.src);function setview(n){pics.forEach((im,i)=>im.src=n?fin[i]:im.dataset.raw);document.querySelectorAll("button").forEach((b,i)=>b.setAttribute("aria-pressed",String(i==n)))}</script></html>'''
p.write_text(html,encoding='utf-8')
print('Storyboard ready',p.stat().st_size)

