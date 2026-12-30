const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const fs=require('fs'), path=require('path')
for(const [font,n] of [['segoeui','Text'],['seguisb','Medium'],['segoeuib','Bold'],['seguibl','Heavy'],['consolab','Tag'],['segoescb','Cursive']]){
 if(!GlobalFonts.registerFromPath('C:/Windows/Fonts/'+font+'.ttf','PE'+n))throw Error(n)
}
const W=1360,H=2500,k=1.6
const canvas=createCanvas(W*k,H*k),c=canvas.getContext('2d')
c.scale(k,k)
const bg='#0B1019',card='#151E2B',bright='#202E40',white='#F8F6ED',muted='#CBD6E2',dim='#A8BDCF',mint='#77E6CB',gold='#FFD843',line='#354559',coral='#FFAC89',lead='#7990A5'
const root=path.resolve(__dirname,'../../Output/Workflow')
let warnings=[]
function box(x,y,w,h,r,fill,stroke=null,lw=1.55){
 c.beginPath();c.roundRect(x,y,w,h,r)
 if(fill){c.fillStyle=fill;c.fill()}
 if(stroke){c.lineWidth=lw;c.strokeStyle=stroke;c.stroke()}
}
function font(face,sz){c.font=sz+'px "PE'+face+'"'}
function txt(x,y,str,sz,face='Text',col=white,limit=1230,align='left'){
 font(face,sz)
 let wid=c.measureText(str).width
 if(wid>limit+1)warnings.push([str,wid.toFixed(1),limit])
 c.fillStyle=col;c.textAlign=align;c.textBaseline='alphabetic';c.fillText(str,x,y);return wid
}
function rule(x,y,end,color=line){c.lineWidth=1.7;c.strokeStyle=color;c.beginPath();c.moveTo(x,y);c.lineTo(end,y);c.stroke()}
function pts(a,col,lw=3,arr=false,dash=[]){
 c.save();c.lineJoin=c.lineCap='round';c.lineWidth=lw;c.strokeStyle=col;c.setLineDash(dash)
 c.beginPath();a.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.stroke()
 if(arr){
 const [u,v]=a[a.length-2],[x,y]=a.at(-1)
 c.translate(x,y);c.rotate(Math.atan2(y-v,x-u));c.beginPath();c.moveTo(0,0);c.lineTo(-14,-8.5);c.lineTo(-14,8.5);c.closePath();c.fillStyle=col;c.fill()
 }
 c.restore()
}
function down(x,y,y2,col=lead){pts([[x,y],[x,y2-3]],col,3.3,true)}
function tag(x,y,label,bcol,fg,s=22,pad=15){
 font('Tag',s);const w=c.measureText(label).width+2*pad
 box(x,y,w,39,10,bcol)
 txt(x+pad,y+27,label,s,'Tag',fg,w)
 return w
}
function section(y,n,title){
 txt(99,y,n,23,'Tag',gold,80)
 let w=txt(161,y,title,23,'Bold',dim,900)
 if(n==='01')rule(183+w,y-9,1260)
 if(n==='02')rule(1029,y-9,1260)
 if(n==='03')rule(705,y-9,1260)
}
function num(x,y,n,clr=gold){
 box(x,y,64,49,12,clr)
 txt(x+32,y+34,n,26,'Tag',bg,60,'center')
}
function span(x,y,items,sz,limit){
 let o=x
 for(const [s,f,cl] of items)o+=txt(o,y,s,sz,f,cl,1300)
 if(o-x>limit)warnings.push(['span '+items[0][0],o-x,limit])
}
function textlines(x,y,items,sz=28,lh=40,w=1010,color=muted,face='Text'){
 items.forEach((s,j)=>txt(x,y+j*lh,s,sz,face,color,w))
}
function pane(y,h,id,t,clr=gold){
 box(99,y,1161,h,24,card,line)
 num(127,y+24,id,clr)
 txt(214,y+61,t,36,'Bold',white,1010)
}
function flag(x,y,s){tag(x,y,s,'#412D2A',coral,22)}
function loopLabel(x,y,s){
 c.save();c.translate(x,y);c.rotate(-Math.PI/2)
 font('Tag',21);const w=c.measureText(s).width+36
 box(-w/2,-19,w,38,8,bg)
 txt(0,7,s,21,'Tag',coral,w,'center')
 c.restore()
}
async function main(){
 box(0,0,W,H,0,bg)
 box(98,55,32,10,4,gold);box(98,71,20,10,4,gold)
 txt(150,77,'PERSONAL EDITOR    /    SARTHAK SALEKAR',24,'Tag',white)
 tag(1030,46,'REVIEW  •  DRAFT','#3B321E',gold,23,19)
 span(94,165,[['Raw footage se ','Heavy',white],['final Short','Heavy',gold],[' tak','Heavy',white]],73,1170)
 box(98,210,1163,383,25,'#161E29','#45515B')
 tag(129,241,'APPROVED   /   DIWALI V2','#193D39',mint,22)
 txt(130,342,'Ye style rahega',42,'Bold',white,490)
 textlines(130,395,['Arial Black mein perspective text','Segoe UI Bold + Segoe Script Bold','Gold glow aur asli background','Har angle par nayi alignment'],25.6,38,468)
 txt(130,557,'Tumhari voice + SFX',29,'Bold',gold,311)
 txt(423,557,'Music tum lagaoge.',22,'Medium',white,226)
 const frames=[34,86,166,342],labs=['DEPTH','CAPTION','ANGLE','MOTION']
 const thumbW=137,thumbH=thumbW*16/9
 for(let j=0;j<4;j++){
  let x=641+149*j,y=270
  let im=await loadImage(path.join(__dirname,'v2_'+frames[j]+'.png'))
  c.save();c.beginPath();c.roundRect(x,y,thumbW,thumbH,12);c.clip()
  c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'
  c.drawImage(im,x,y,thumbW,thumbH)
  c.restore();box(x,y,thumbW,thumbH,12,null,'#4F5660',1.3)
  txt(x+thumbW/2,552,labs[j],20,'Tag',dim,thumbW,'center')
 }
 section(654,'01','PEHLE KAHANI SAMJHO')
 pane(685,165,'01','Footage, title, notebook aur B-roll')
 textlines(214,790,['Poora audio transcribe karo. Script se naam, facts aur hook milao.','Har frame mein angle, gesture, pause aur CTA ki timing dekho.'],28.5,39,1010)
 down(677,850,887)
 pane(887,183,'02','Har second ka storyboard')
 textlines(214,990,['Suspense, emotional drop, rise aur payoff ko mark karo.','Har line ke liye angle, zoom, text, B-roll, graphic aur SFX chuno.'],28.5,42,1005)
 down(677,1070,1107)
 pane(1107,166,'03','Pehla review',mint)
 tag(879,1134,'12 VIEWER PERSPECTIVES','#193D39',mint,23,20)
 textlines(214,1211,['Hook se CTA tak, kahaan scroll ho sakta hai aur kyun?','Har risk ke saath time aur fix likho. 9.6 se kam ho toh phir se plan banao.'],27.5,39,1018)
 pts([[98,1190],[60,1190],[60,978],[96,978]],coral,3,true,[8,7])
 section(1338,'02','EDIT + GRAPHICS')
 pts([[680,1273],[680,1307],[1005,1307],[1005,1372]],lead,3,true)
 pts([[680,1307],[411,1307],[411,1372]],lead,3,true)
 box(99,1375,563,266,23,card,line)
 num(126,1402,'04A')
 txt(208,1438,'Main edit',35,'Bold',white,430)
 textlines(128,1490,['A/B angle aur voice sync karo.','Face ke hisaab se text aur mask set','karo. Captions, zoom, B-roll aur','balanced SFX ko speech se milao.'],26.7,39,515)
 box(697,1375,563,266,23,card,line)
 num(723,1402,'04B')
 txt(807,1438,'Motion graphics',35,'Bold',white,430)
 textlines(726,1490,['Har graphic ke liye alag agent.','Usko line, timing, visual ka maksad','aur colour reference do. Har zaroori','idea ko ek nazar mein samjhao.'],26.4,39,514)
 pts([[380,1641],[380,1660],[671,1660]],lead,3)
 pts([[980,1641],[980,1660],[671,1660],[671,1684]],lead,3,true)
 pane(1687,205,'05','Har graphic ke 3 checks',mint)
 tag(827,1715,'HAR CHECK  9.5+   /   AIM  9.7','#193D39',mint,21,16)
 rule(129,1774,1230)
 textlines(135,1816,['01   Motion smooth hai?','Jhatka ya drift toh nahi?'],24.5,38,335,muted,'Medium')
 textlines(482,1816,['02   Baat samajh aayi?','Emotion bhi feel hua?'],24.5,38,334,muted,'Medium')
 textlines(838,1816,['03   Colours match hue?','Shot mein natural laga?'],24.5,38,367,muted,'Medium')
 pts([[1259,1790],[1300,1790],[1300,1511],[1263,1511]],coral,3,true,[8,7])
 loopLabel(1300,1653,'< 9.5  •  REDO')
 down(671,1892,1969,mint)
 section(1941,'03','FINAL CUT KA TEST')
 pane(1972,176,'06','Wahi 12 nazariye, ab poora edit',mint)
 tag(866,1999,'MIN  9.6   /   AIM  9.8','#193D39',mint,22,16)
 textlines(214,2075,['Har second ka simulated graph banao. Pehla exit, skip aur replay dekho.','Score kam ho toh transcript se poora storyboard dobara banao aur edit karo.'],26.8,41,1018)
 pts([[99,2065],[27,2065],[27,770],[96,770]],coral,3,true,[8,7])
 loopLabel(27,1466,'< 9.6  •  STEP 01 SE DOBARA')
 down(671,2148,2186,mint)
 box(99,2186,1161,174,23,'#122E2C','#367065')
 num(127,2211,'07',mint)
 txt(214,2248,'Phone par check aur export',36,'Bold',white,650)
 tag(878,2214,'FINAL EDIT   9.7+ / 10','#215046',mint,22,15)
 textlines(214,2293,['Sound on, mute aur mono mein dekho. Text, cuts, glow aur voice check karo.','Kami ho toh fix karke phir dekho. Pass hone par MP4 aur review report do.'],26,39,1014,white)
 txt(105,2418,'Score /10 sirf editing review hai. Asli retention publish hone ke baad YouTube Studio mein milegi.',25,'Medium',dim,1160)
 rule(99,2450,1260)
 txt(101,2481,'HANS   /   PERSONAL EDITOR',18,'Tag',dim)
 txt(1259,2481,'13 DEC 2026    •    WORKFLOW APPROVAL PENDING',18,'Tag',dim,720,'right')
 console.log('Text budget warnings',warnings)
 fs.writeFileSync(path.join(root,'Personal-Editor-Workflow.png'),canvas.toBuffer('image/png'))
 let small=createCanvas(900,Math.round(H/W*900)),ctx=small.getContext('2d')
 ctx.imageSmoothingQuality='high';ctx.drawImage(canvas,0,0,small.width,small.height)
 fs.writeFileSync(path.join(__dirname,'proof.png'),small.toBuffer('image/png'))
}
main().catch(err=>{console.error(err);process.exit(1)})
