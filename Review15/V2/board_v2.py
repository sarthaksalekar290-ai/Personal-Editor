from pathlib import Path
import cv2 as cv, sys, json, base64, html
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parents[2];out=root/'Output'/'Diwali-V2'
out.mkdir(exist_ok=True); (out/'Edit').mkdir(exist_ok=True);work=Path(__file__).parent
plan=[
(0,30,8,22,"Diwali kyun manate…","Pehle hi gesture se hook","Close-up se shuru. Diwali ka gold glow baalon ki outline ke peechhe rukega. Camera khulte hi sawaal ka doosra hissa neeche se aayega.","Head matte + short pullback"),
(30,60,38,56,"…hain? Yeh toh aap sabko","Sawaal se seedhi baat","Pehle sawaal ko poora padhne ka waqt. Phir close crop aur chhote white words ke beech ek handwritten accent.","F38 pe cut"),
(60,90,64,78,"pata hoga ki…","Speech ke liye jagah","Pata handwritten hai. Hoga aur ki usi line par rahenge, taaki ki akela mic par na aaye. “Ki” par agle beat ki taiyaari.","Soft caption change"),
(90,120,105,115,"Ram ji jab","Baalon ke peechhe title","Nazar upar aate hi Ram ji background mein settle hoga. Hairline ke saath matte move karega aur jab face ke paas aayega.","Back layer + tracked matte"),
(120,150,132,146,"14 saal ke vanvaas","14 saamne, words andar ki taraf","Haath ke gesture par camera khulega. Bada 14 paas rahega aur saal ke aur vanvaas face ki taraf chhote hote jayenge.","F132 pe soft tap"),
(150,180,159,170,"mein gaye the","Padhne ke liye hold","Teenon lines ko ek hi perspective mein align karo. Neeche ke chhote words ke liye saaf baseline rakho. Last syllable tak hold.","Stable hold"),
(180,210,194,209,"aur woh jo wapas","Wapsi ka setup","Close crop pe aur woh jo left mein. Wapas right mein upar rakha hai, taaki p ka neeche wala hissa hairline se saaf dikhe.","F180 pe cut"),
(210,240,223,237,"Ayodhya laute","Shehar ka naam","Ayodhya foreground mein sharp ho. Camera peeche jaaye aur laute neeche settle ho. Agla shot shuru hone se pehle naam padhne do.","F223 pe soft tap"),
(240,270,258,267,"toh wahaan…","Presenter par focus","Naam ko hold karke F253 par clean cut. Phir ek chhota mixed-font caption, bina kisi box ke.","Close crop"),
(270,300,279,289,"…ki janta ne","Gesture se ghat tak","Haath ki direction ko follow karo. Ek handwritten word ko speech ke saath lao. Line khatam hote hi ghaat ka vista khulega.","F299 pe match cut"),
(300,330,323,317,"unka swagat diya…","Ek se kai diye","Mandir aur chhaton ki silhouette ke neeche ghaat par roshni phailti hai. Camera paani ke paas aata hai. Diya bolte hi saamne ki baati jalti hai.","F323 pe chime + ignition"),
(330,360,339,345,"…jala ke kiya tha.","Lau aur reflection","Mitti ke diye ke paas camera dheere rukta hai. Lau ke saath paani par reflection hilta hai. Neeche short mixed caption aur F358 par presenter.","Layered movement"),
(360,390,374,384,"Isiliye Diwali ko","Face par wapsi","Halka warm spill settle ho. “Isiliye” aur “ko” simple type mein, “Diwali” readable cursive mein. Mic aur aankhen clear.","Natural voice"),
(390,420,405,414,"roshni ka…","Glow ka return","Diye ke rang ki roshni baalon ke peechhe dikhe. Camera peeche jaaye, word sharp rahe aur glow face par na pade.","Head matte + pullback"),
(420,450,423,445,"…tyohar kaha jaata hai.","Last line ka payoff","Tyohar ko face ki taraf depth do. Neeche poori line ko jagah do. Aakhri hai tak image aur awaaz dono hold karo.","F423 pe soft accent")]
beats=[dict(id='second-%02d'%i,start_frame=a,end_frame=b,cue_frame=c,hit_frame=c,spoken=s,direction=n,action=fx) for i,(a,b,c,fr,s,t,n,fx) in enumerate(plan)]
(out/'Edit'/'beat-plan.json').write_text(json.dumps(dict(fps='30/1',duration_frames=450,beats=beats),ensure_ascii=False,indent=2),encoding='utf8')
def readframes(file):
 v=cv.VideoCapture(str(file));frames=[];pos=0
 for *_,fr,s,t,n,fx in plan:
  while pos<fr:v.grab();pos+=1
  ok,x=v.read();pos+=1;assert ok
  frames.append('data:image/jpeg;base64,'+base64.b64encode(cv.imencode('.jpg',cv.resize(x,(324,576),interpolation=cv.INTER_AREA),[1,91])[1]).decode())
 v.release();return frames
v1=readframes(root/'Output/Diwali-15s/Diwali-15s.mp4')
v2=readframes(out/'Diwali-V2.mp4') if 'final' in sys.argv else v1
page="""<!doctype html><html lang="hi-Latn"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Diwali • 15-second storyboard</title>
<style>*{box-sizing:border-box}body{margin:0 auto;max-width:1190px;background:#101418;color:#f4f2ea;padding:40px 4vw;font-family:'Segoe UI',Arial,sans-serif}header,nav,footer{display:flex;flex-wrap:wrap;gap:15px;align-items:center;justify-content:space-between}header,small,nav,footer{font:600 12px/1.6 Consolas,monospace;text-transform:uppercase;letter-spacing:.08em}header,small,em{color:#ffc650;font-style:normal}h1{font:900 clamp(34px,6vw,76px)/1.03 Arial;letter-spacing:-.06em;margin:30px 0 15px}p{color:#c1c5c9;font-size:15px;max-width:72ch;line-height:1.55;margin:.7em 0}nav{position:sticky;top:0;padding:14px 0;margin-top:25px;background:#101418;z-index:1;border-block:1px solid #464541}button{background:transparent;border:1px solid #967741;color:#ffcf6a;font:600 13px 'Segoe UI';padding:7px 17px;cursor:pointer;border-radius:99px}button[aria-pressed=true]{background:#ffcf6a;color:#171310}main{display:grid;grid-template-columns:1fr 1fr;column-gap:36px}article{display:grid;grid-template-columns:36% 1fr;align-items:center;gap:21px;padding:24px 0;border-bottom:1px solid #393e43}img{display:block;width:100%}h2{font-size:21px;letter-spacing:-.03em;line-height:1.15;margin:9px 0 10px}h3{color:#f6cf80;font-size:14px;line-height:1.2;font-weight:600;margin:0}article p{font-size:14px}aside{font:12px/1.5 Consolas;color:#b6bbc2}footer{padding:24px 0;color:#c7cdd2}@media(max-width:950px){main{grid-template-columns:1fr}article{grid-template-columns:min(38%,204px) 1fr}}@media(max-width:480px){body{padding:25px 4vw}article{gap:13px}h2{font-size:18px}article p{font-size:13px}small,aside,nav{font-size:11px}nav{gap:7px}}</style>
<header><span>Personal Editor &nbsp; / &nbsp; Diwali</span><span>V2 &nbsp; • &nbsp; 15.00 s &nbsp; • &nbsp; 30 fps</span></header>
<h1>Diwali kyun <em>manate hain?</em></h1><p>Story aur awaaz wahi hain. Hero words presenter ke peechhe jaate hain, foreground text face ki taraf mudta hai aur diye ki roshni aakhri line mein lautti hai.</p>
<nav><span>Storyboard &nbsp; / &nbsp; 15 seconds</span><div><button aria-pressed="false" onclick="swap(0)">V1</button> <button aria-pressed="true" onclick="swap(1)">V2</button></div></nav><main>"""
for j,(a,b,c,fr,s,t,n,fx) in enumerate(plan):
 page+=f'<article><img src="{v2[j]}" data-old="{v1[j]}" alt="{t}"><div><small>{a//30:02}–{b//30:02} s &nbsp; • &nbsp; F{a:03}–{b-1:03}</small><h2>“{s}”</h2><h3>{t}</h3><p>{n}</p><aside>{fx}</aside></div></article>'
page+='''</main><footer><span>Reel 1 • 1080 × 1920</span><span>Review cut • 450 frames</span></footer><script>const images=[...document.images],current=images.map(i=>i.src);function swap(k){images.forEach((im,i)=>im.src=k?current[i]:im.dataset.old);document.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===k)))}</script></html>'''
(out/'Diwali-V2-Storyboard.html').write_text(page,encoding='utf8');print('15-second plan ready')

