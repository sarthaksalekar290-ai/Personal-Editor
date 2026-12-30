/* How he Became Hitman of Cricket. Deterministic HyperFrames canvas.
   One clock is used for both hf-seek and standalone frame capture. */
(function(){
function make(can,create){
let c=can.getContext('2d'),W=1080,H=1920,white='#fffcf6',gold='#ffd843',ink='#092438',seed=22
const pi=Math.PI,T=2*pi, sin=Math.sin,cos=Math.cos, R=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)
function cl(t){return Math.max(0,Math.min(t,1))}
function e(t){return 1-(1-cl(t))**3}
function s(t){t=cl(t);return t*t*(3-2*t)}
function grad(x,y,x2,y2,...colors){const g=c.createLinearGradient(x,y,x2,y2);colors.forEach((v,i)=>g.addColorStop(i/(colors.length-1),v));return g}
function rect(x,y,w,h,f){c.fillStyle=f;c.fillRect(x,y,w,h)}
function ellipse(x,y,rx,ry,f,lw=0){c.beginPath();c.ellipse(x,y,rx,ry,0,0,T);if(lw){c.lineWidth=lw;c.strokeStyle=f;c.stroke()}else{c.fillStyle=f;c.fill()}}
function dot(x,y,r,f){ellipse(x,y,r,r,f)}
function line(x,y,X,Y,f,w=2){c.strokeStyle=f;c.lineWidth=w;c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.stroke()}
function poly(pts,f,w=0){c.beginPath();for(let i=0;i<pts.length;i+=2){if(!i)c.moveTo(pts[i],pts[i+1]);else c.lineTo(pts[i],pts[i+1])}c.closePath();if(w){c.strokeStyle=f;c.lineWidth=w;c.stroke()}else{c.fillStyle=f;c.fill()}}
function glow(x,y,r,col,ratio=1){c.save();c.translate(x,y);c.scale(1,ratio);const g=c.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');rect(-r,-r,2*r,2*r,g);c.restore()}
function text(txt,x,y,size,color=white,align='center',bold=true,mw=1000,face='Arial'){c.save();c.textAlign=align;c.textBaseline='alphabetic';c.font=(bold?'900 ':'700 ')+size+'px "'+face+'"';c.fillStyle=color;c.fillText(txt,x,y,mw);c.restore()}
function tag(txt,x,y,size,color,spacing){
 c.save();c.font='bold '+size+'px Arial';let p=[...txt].map(a=>c.measureText(a).width+spacing);let z=x-(p.reduce((a,b)=>a+b)-spacing)/2
 for(let i=0;i<txt.length;i++){text(txt[i],z,y,size,color,'left',false);z+=p[i]}c.restore()
}
function shadow(amt,y=8,col='#020d1c94'){c.shadowColor=col;c.shadowBlur=amt;c.shadowOffsetY=y}
function local(x,y,a=0,z=1){c.save();c.translate(x,y);c.rotate(a);c.scale(z,z)}
const memo={}
function sprite(key,w,h,paint){
 if(!memo[key]){let parent=c;let img=create(w,h);c=img.getContext('2d');let old=seed;seed=44;paint();seed=old;c=parent;memo[key]=img}
 return memo[key]
}
function grit(w,h,q=12){let d=c.getImageData(0,0,w,h),a=d.data;for(let j=0;j<a.length;j+=4){if(!a[j+3])continue;let k=(R()-.5)*q;for(let b=0;b<3;b++)a[j+b]+=k}c.putImageData(d,0,0)}
function ball(x,y,r,roll,red=false){
 let im=sprite('ball'+red,640,640,()=>{
  let f=c.createRadialGradient(213,149,25,301,264,362)
  let colors=red?['#fe826b','#d32f35','#9b0516','#590e1d','#250b16']:['#ffffff','#fffdf0','#ebe2c7','#b6b3a4','#45586b']
  colors.forEach((co,i)=>f.addColorStop(i/4,co));dot(320,320,310,f)
  for(let i=0;i<23000;i++){let a=R()*T,d=Math.sqrt(R())*308;rect(320+cos(a)*d,320+sin(a)*d,1+R()*3,R()*2, R()<.5?'#61331223':'#fffce92d')}
  for(let i=0;i<400;i++){let px=R()*620,py=R()*630;if(Math.hypot(px-320,py-320)<290)line(px,py,px+R()*7,py-5,'#5d3f2722',1.5)}
  ellipse(320,320,309,309,'#fff1cd7a',2);grit(640,640,7)
 })
 local(x,y,0,r/310);c.drawImage(im,-320,-320)
 c.rotate(roll);c.beginPath();c.arc(0,0,309,0,T);c.clip()
 let hue=red?'#fff3d2':'#3a464f'
 const seam=(off,u)=>[off+92*(1-u*u),u*310]
 for(let off of [-46,-4,4,46]){
  c.beginPath();for(let k=-100;k<=100;k++)c.lineTo(...seam(off,k/100))
  c.lineWidth=off===4?7:3;c.strokeStyle=off<0?'#30140f99':'#fff3cda8';c.stroke()
 }
 for(let k=-16;k<=16;k++)for(let sign of [1,-1])for(let j=0;j<3;j++){
  const t=k/16.6,off=sign*(12+j*12)
  let [a,b]=seam(off,t),[p,q]=seam(off+sign*2.5,t+.034)
  line(a+2,b+1,p+2,q+1,'#251c195f',7);line(a,b,p,q,hue,5)
 }
 c.restore()
}
function stadium(){
 return sprite('night',1250,2110,()=>{
 rect(0,0,1250,2110,grad(0,0,0,1610,'#020f1f','#113459','#377395','#174058','#0b2333'))
 glow(386,723,789,'#4fc5e35d')
 for(let i=0;i<350;i++)dot(R()*1250,R()*800,.6+R()*1.3,'#b3edfa5a')
 for(let sx of [157,1093]){
  local(sx,532,sx<600?-.19:.19)
  for(let i=-1;i<=1;i+=2)line(i*12,0,i*18,514,'#174560',9)
  for(let i=0;i<16;i++)line(-14,i*30,14,i*30+18,'#a4c2be55',3)
  rect(-99,-49,198,98,'#387396')
  for(let i=-4;i<=4;i++)for(let j=-2;j<=2;j++){dot(i*21,j*19,8,'#fffdef');glow(i*21,j*19,22,'#b3edffd5')}
  glow(0,0,334,'#beefffb8',.91);glow(0,0,160,'#e6fbffdb',.45)
  poly([-89,24,87,24,478,801,-260,801],grad(0,20,0,797,'#b6eeff36','#b8e6ee00'))
  c.restore()
 }
 for(let j=0;j<3;j++){
  let y=835+j*99
  ellipse(625,y+347,1102,382,'#09233b')
  ellipse(625,y+361,1102,382,j===0?'#96c1c9':'#e7a549',6)
  for(let i=0;i<3850;i++){let a=R()*1.44-.72,px=625+1096*sin(a),py=y+370-382*cos(a)+R()*77
   let col=['#7598ae','#346994','#dfa060','#fcdcb6','#9bacc5','#4ac1e9','#eef8ff'][Math.floor(R()*7)]
   c.globalAlpha=.19+R()*.64;dot(px,py,1.1+R()*2.4,col);c.globalAlpha=1
   if(R()<.009)glow(px,py,17,'#ffeabb85')
  }
 }
 ellipse(625,1658,1333,607,'#c0cfac')
 ellipse(625,1673,1333,612,grad(0,1050,0,1867,'#347871','#10504b','#082c39','#071727'))
 for(let i=-17;i<=17;i+=2)poly([625+i*65,1058,690+i*65,1058,690+(i+1)*195,1800,625+i*195,1800],'#052f362d')
 ellipse(625,1698,1266,601,'#e8ffff72',3)
 for(let i=0;i<27000;i++){let px=R()*1250,py=1075+R()*742;line(px,py,px+R()*6,py-2,'#91c48623',1.5)}
 rect(0,1230,1250,880,grad(0,1230,0,2075,'#06192d00','#031326f5','#030d18'));grit(1250,2110,14)
 })
}
function night(p){
 local(540,845,0,1+.055*p);c.drawImage(stadium(),-625,-938);c.restore()
}
function dust(t,n=86,col='#ffe5a3'){
 seed=480
 for(let i=0;i<n;i++){
  let x=R()*1160,y=R()*2020,r=.75+R()*2.5
  c.globalAlpha=.14+.38*R()
  dot(x+t*(18+r*9),y-t*(26+r*20),r,col)
 }c.globalAlpha=1
}
function finish(){
 rect(0,1220,1080,700,grad(0,1220,0,1890,'#000b1900','#000d21a6','#010917ca'))
}
function catchShot(f,hook){
 let u=hook?cl((f-34)/18):cl((f-695)/69),hold=hook?s((f-52)/26):s((f-764)/24)
 let drop=hook?0:cl((f-805)/26)
 let zoom=1+.056*hold
 night(u+hold*.8)
 local(540,920,0,zoom);c.translate(-540,-920)
 // Path is symbolic. A landing marker represents the fielder without a likeness.
 let fx=695,fy=1070
 ellipse(fx,fy+12,138,33,'#061d3078')
 ellipse(fx,fy,107,25,'#ffc6404f')
 ellipse(fx,fy,113,30,'#ffdb56',4)
 ellipse(fx,fy,130+20*hold,36+5*hold,'#ffdf756e',2)
 let g=(a)=>[110+556*a,1092-1190*a+883*a*a]
 for(let i=0;i<90*u-1;i++){
  let l=i/90,b=(i+1)/90;c.globalAlpha=.24+.68*l
  line(...g(l),...g(b),'#ffdc64',3.4+l*4.3)
 }c.globalAlpha=1
 for(let j=0;j<8;j++)if(j/8<u)dot(...g(j/8),4,'#fff8b7')
 let [x,y]=g(u)
 let r=21+92*e(u)+6*hold
 if(drop>0){
  if(drop<=.275){x+=42*drop/.275;y+=130*drop/.275;r-=20*drop/.275}
  else{let a=(drop-.275)/.725;x+=42+99*a;y+=130-87*a+180*a*a;r=93-37*a}
 }
 if(f>=831&&!hook){let k=(f-831)/17;x+=k*66;y-=70*sin(k*pi)}
 glow(x,y,241,'#ffe79934')
 glow(x,fy,108,'#000d1caa',.21)
 ball(x,y,r,-1.9+u*3.55+drop*3+Math.max(0,f-831)*.074)
 c.restore()
 rect(0,96,1080,556,grad(0,96,0,652,'#00142600','#00142668','#0014269f','#00142600'))
 c.save();shadow(17,5,'#011220bc')
 if(hook){
  tag('INDIA  v  SRI LANKA',529,304,35,white,6)
  text('Catch?',527,473,155,gold,'center',true,834)
 }else{
  tag('EDEN GARDENS',540,290,36,white,7)
  if(f<738){
   text('4 runs',540,469,158,gold)
  }else{
   let p=e((f-738)/10)
   c.globalAlpha=p
   text('Thisara Perera',540,449+(1-p)*49,98,white,'center',true,829)
   tag('THIRD MAN',540,529+(1-p)*49,35,gold,6);c.globalAlpha=1
  }
  if(f>=823){let p=e((f-823)/7);c.globalAlpha=p;text('DROP',529,1249+41*(1-p),99,gold);c.globalAlpha=1}
 }
 c.restore();dust(hook?(f-34)/30:(f-695)/30,46);finish()
}
function bat(x,y,angle,scale){
 let b=sprite('willow',350,1760,()=>{
  rect(139,18,72,832,grad(139,0,211,0,'#511f1b','#c24d30','#ea5f41','#852620','#40111a'))
  for(let i=32;i<620;i+=9){
   line(140,i,210,i+6,'#f1a37399',2);line(140,i+3,210,i+9,'#4b1309ba',3)
  }
  rect(143,617,63,180,'#8e5f47')
  for(let i=622;i<705;i+=4)line(142,i,206,i+2,'#ecd8ae',2)
  poly([39,772,144,677,204,677,311,770,311,1708,298,1730,50,1730,39,1708],'#a5663f')
  c.beginPath();c.moveTo(43,770);c.lineTo(147,685);c.lineTo(201,685);c.lineTo(295,766);c.lineTo(295,1690);c.quadraticCurveTo(292,1711,276,1711);c.lineTo(57,1711);c.quadraticCurveTo(37,1708,37,1690);c.closePath();c.clip()
  rect(0,664,350,1096,grad(33,0,302,0,'#9d5527','#fad895','#ffe29e','#fbd494','#cf874e'))
  rect(47,725,240,1025,grad(0,720,0,1730,'#80411e45','#fffad441','#6b2b1e7b'))
  for(let i=0;i<285;i++){
   let x=R()*293+21
   line(x,701,x+R()*23-6,1750,'#8d43252a',.5+R()*1.1)
  }
  for(let j=0;j<10;j++)line(55+24*j,700,62+24*j,1733,'#8b502265',2.4)
  poly([138,680,207,680,176,958],'#81472786')
  poly([145,680,202,680,176,922],'#f8e0ae')
  for(let j=0;j<3;j++){let y=860+j*64;poly([50,y,169,y+82,284,y,284,y+48,169,y+132,50,y+48],j===0?'#8d291d':j===1?'#e69035':'#183447')}
  poly([50,1051,169,1136,285,1051,285,1148,169,1228,50,1148],'#102d3d')
  for(let i=0;i<62;i++)line(62+R()*204,1364+R()*305,81+R()*172,1390+R()*311,'#401a130c',R()*3)
  rect(30,1676,300,44,'#471b16');rect(30,1671,300,7,'#cc5331')
  grit(350,1760,17)
 })
 local(x,y,angle,scale);c.drawImage(b,-175,-1711);c.restore()
}
function practice(f){
 let p=(f-247)/80
 let scene=sprite('gully',1280,2030,()=>{
  rect(0,0,1280,2030,grad(0,0,0,1540,'#345668','#c78562','#ffca7a','#e69b52','#77442b','#25171c'))
  glow(934,639,725,'#ffbd69cf')
  for(let n=0;n<2;n++){
   let x=-20
   while(x<1280){let w=126+R()*175,y=525+R()*315+n*87
    if(x>620&&x<1023)y+=126
    rect(x,y,w,1100-y,n===0?'#95625188':'#5a4140aa')
    rect(x-6,y,w+12,11,'#553a36ac')
    rect(x+31,y-42,55,42,'#654239b5')
    for(let j=0;j<8;j++)for(let i=0;i<Math.floor(w/43);i++){
     rect(x+12+i*43,y+29+j*52,22,33,R()<.25?'#ffcf877b':'#2c2f37aa')
    }x+=w+7
   }
  }
  for(let i=0;i<3;i++){
   c.beginPath();c.moveTo(-40,430+i*25);c.quadraticCurveTo(650,780+i*17,1330,455+26*i);c.lineWidth=4;c.strokeStyle='#3c2d2ba6';c.stroke()
  }
  rect(0,1010,1280,1020,grad(0,1010,0,1700,'#e69d4f','#a65b2f','#743a28','#341d20','#11141c'))
  for(let j=0;j<25000;j++){let y=1015+R()*812,x=R()*1280;line(x,y,x+R()*(2+.015*(y-1010)),y-1,R()<.49?'#421e1366':'#ffe4983b',.4+R()*4)}
  for(let i=-7;i<18;i++){line(0,i*106,1280,i*106-410,'#26343643',3);line(i*90,-8,i*90+122,1013,'#26343659',3)}
  for(let j=0;j<3;j++){
   let x=728+j*53
   rect(x,691,33,367,grad(x,0,x+33,0,'#5c2b22','#e3a567','#ffe2a3','#63361d'))
   rect(x,758,33,79,'#491c25');rect(x,776,33,8,'#ffb543')
  }
  rect(720,676,160,16,'#7d3923')
  for(let dx of [0,54])rect(741+dx,673,51,19,'#e8a056')
  line(-75,1091,1378,1068,'#ffecd676',17)
  glow(930,618,350,'#ffac51c9');dot(930,618,62,'#fff9cf');glow(930,618,174,'#fffca699');glow(917,624,592,'#ffce7099',.16)
  grit(1280,2030,14)
 })
 local(540,960,0,1+.053*p);c.drawImage(scene,-594-69*p,-1007);c.restore()
 let st=e((f-247)/31)
 let bx=325-48*p
 glow(bx+24,1204,304,'#130b0ac9',.14)
 bat(bx,1208,-.4+.18*st,.95)
 let roll=e((f-249)/69),x=100+610*roll,y=1123-147*Math.abs(sin(roll*pi*2))*(1-roll)
 glow(x,1204,167,'#11090efb',.18)
 ball(x,y,86+17*roll,roll*6.6,true)
 dust(f/30-8,126);glow(888,558,410,'#ffd88530')
 finish()
}
function coin(x,y,r,angle){
 local(x,y,angle,r/96)
 shadow(16,13)
 dot(1,9,96,'#654223');c.shadowColor='transparent'
 dot(0,0,96,grad(-84,-88,59,91,'#94612b','#ffe9a5','#d99841','#ffdc75','#78471c'))
 ellipse(0,0,85,85,'#8c541e',4);ellipse(0,1,80,80,'#fff3b0',2)
 for(let j=0;j<57;j++)dot(89*cos(j*T/57),89*sin(j*T/57),2.4,'#714514')
 text('₹',-2,41,120,'#fff2a1','center',false,128,'Segoe UI')
 text('₹',1,44,120,'#86521d','center',false,128,'Segoe UI')
 c.restore()
}
function fees(f){
 let p=(f-408)/89
 let bg=sprite('oak',1320,2190,()=>{
  rect(0,0,1320,2190,grad(0,0,1100,2010,'#2c1720','#9c5537','#603326','#311d20','#140e15'))
  for(let j=0;j<9;j++){
   let y=j*270;line(0,y,1320,y+14,'#20141a',7);line(0,y+5,1320,y+19,'#ce936e',2)
   for(let k=0;k<222;k++){
    let t=y+R()*270,x=R()*380-255
    c.beginPath();c.moveTo(x,t);c.bezierCurveTo(x+630,t+15*R(),x+950,t-18*R(),x+1800,t+16);c.lineWidth=.25+R()*3;c.strokeStyle=R()<.6?'#1c0f111d':'#f4c38518';c.stroke()
   }
  }
  grit(1320,2190,19)
 })
 local(540,890,.052-.083*p,.99+.073*p);c.drawImage(bg,-670,-1090)
 local(-45,-83,-.163,.97)
 shadow(58,25,'#180b0bca');rect(-391,-354,786,858,'#101f2b');c.shadowColor='transparent'
 for(let j=0;j<4;j++)rect(-380-j*3,-352-j*3,751+j*5,834,'#a38867')
 rect(-395,-383,760,836,grad(-395,-382,316,522,'#efc48b','#fff2cd','#e6c492'))
 for(let i=0;i<17;i++)line(-347,-290+i*43,339,-290+i*43,'#4a677935',2)
 line(-290,-382,-290,453,'#983d3656',3)
 for(let j=0;j<16;j++){
  let y=-344+50*j
  dot(-357,y,11,'#503928');rect(-411,y-6,53,11,grad(0,y-6,0,y+5,'#141b21','#fff3c4','#312620'))
 }
 tag('CRICKET CAMP',32,-193,42,'#893e23',6)
 text('Training',27,-39,128,ink,'center',true,565);text('fees',33,77,132,ink)
 let under=e((f-425)/13);line(-117,122,-117+327*under,115,'#ab442e',10)
 c.restore()
 bat(449,595,.19,.91)
 glow(-312,387,190,'#20100bd7',.72);ball(-337,338,127,-.62,true)
 for(let j=0;j<3;j++){
  let u=cl((f-442-7*j)/19),q=(1-u)**3
  if(u>0)coin(124-j*114+589*q,179+j*55-423*q-29*sin(u*pi),95+12*q,.3-.37*j+q*2.8)
 }
 c.restore()
 glow(24,390,832,'#ffbf773d');dust(p,30);finish()
}
function ticket(f){
 let p=(f-510)/79,v=e((f-509)/15),close=s((f-575)/14)
 night(1-p)
 rect(0,0,1080,1920,'#0412234f')
 let pass=sprite('ticket',905,900,()=>{
  let paper=grad(0,0,830,940,'#fff6db','#ffedbb','#f5c88b')
  rect(4,4,897,892,paper)
  rect(25,24,855,852,ink);rect(30,29,845,842,paper)
  rect(50,49,805,148,ink)
  tag('EDEN GARDENS',453,121,52,white,7)
  tag('KOLKATA',453,169,31,gold,8)
  for(let i=0;i<29;i++)line(50,236+i*14,851,236+i*14,'#94572616',2)
  text('13',270,529,326,ink,'center',true,386)
  text('NOV',654,378,126,'#9b311f','center',true,318)
  text('2014',654,529,126,'#9b311f','center',true,318)
  line(53,572,852,572,ink,4)
  text('INDIA',240,665,73,ink)
  text('vs',394,660,41,'#ae5224')
  text('SRI LANKA',638,664,68,ink,'center',true,353)
  c.setLineDash([13,13]);line(22,717,883,717,ink,3);c.setLineDash([])
  tag('4th ODI',224,816,54,ink,4)
  for(let x=432;x<828;){let w=3+8*R();rect(x,751,w,89,ink);x+=w+3+6*R()}
  c.globalCompositeOperation='destination-out';for(let x of [0,905]){dot(x,717,39,'black');for(let y=24;y<899;y+=33)dot(x,y,8,'black')}c.globalCompositeOperation='source-over'
  grit(905,900,23)
 })
 local(526+458*(1-v)-67*close,812+303*(1-v)-64*close,-.09+.24*(1-v)+p*.062,.898+.025*p+.16*(1-v)+.041*close)
 shadow(50,45,'#020812d8');c.drawImage(pass,-453,-450);c.restore()
 glow(121,302,355,'#ffe1ac3c')
 dust(p,54);finish()
}
function digit(ch,x,y,h,col,roll=0){
 local(x,y)
 let w=h*.73
 rect(-w/2,-h/2,w,h,grad(0,-h/2,0,h/2,'#30455a','#192b3c','#152535','#0b1c2a'))
 line(-w/2+1,-h/2,w/2-1,-h/2,'#d6e9ed67',3)
 c.beginPath();c.rect(-w/2,-h/2,w,h);c.clip()
 for(let k=0;k<(roll===0?1:2);k++){
  let num=(+ch+k)%10
  text(String(num),0,h*(.333+k-roll),h*.94,col,'center',true,w*.9)
 }
 rect(-w/2,-.7,w,5,'#010915c9')
 rect(-w/2,-11,9,21,'#4c5e67');rect(w/2-9,-11,9,21,'#4c5e67')
 c.restore()
}
function bigNumber(num,x,y,h,col,rolling=false){
 let str=Math.floor(num).toString().padStart(3,'0')
 for(let j=0;j<3;j++){
  let scale=10**(2-j),val=num%scale
  digit(str[j],x+(j-1)*h*.78,y,h,col,rolling?s(cl((val-scale+.68)/.68)):0)
 }
}
function runs(f){
 let p=(f-949)/169
 let rise=e((f-948)/15),b=s((f-992)/61),end=e((f-1052)/18)
 let v=f<961?100-9*(1-e((f-949)/12)):100+164*b
 night(p)
 rect(0,0,1080,1920,'#0314275a')
 dust(p,72)
 let z=.91+.07*rise+.041*end+.022*p
 local(528,831+(1-rise)*86,0,z)
 shadow(52,37);rect(-455,-474,910,899,'#091828')
 c.shadowColor='transparent'
 rect(-450,-469,900,889,grad(-437,-450,430,430,'#b1b3a3','#3b626f','#b48a50','#344459'))
 rect(-443,-462,886,875,grad(0,-460,0,415,'#1e3c51','#061826','#0b1f2e','#092131'))
 for(let j=-454;j<412;j+=8)line(-442,j,442,j,'#1d303d52',2)
 for(let x of [-421,421])for(let y of [-442,391]){dot(x,y,8,'#818680');line(x-4,y+5,x+4,y-5,ink,3)}
 tag('INDIA',0,-376,35,gold,9)
 text('ROHIT SHARMA',0,-276,87,white,'center',true,790)
 line(-394,-224,394,-224,'#ffffff45',2)
 if(end>0)glow(0,-7,500,'#fbb43133',.74)
 bigNumber(v,0,-18,337,f<1053?white:gold,f<1053)
 if(f<996){
  let a=e((f-962)/10);c.globalAlpha=a;text('100 balls',0,276,78,white);c.globalAlpha=1
 }else if(f<1053){
  let a=e((f-996)/9);c.globalAlpha=a
  tag('BOUNDARIES',0,268,52,gold,7)
  c.globalAlpha=1
 }else{
  let a=e((f-1053)/9);c.globalAlpha=a
  text('173 balls',0,266,76,white)
  tag('33 FOURS   /   9 SIXES',0,355,36,gold,3);c.globalAlpha=1
 }
 c.restore()
 if(f>=992&&f<1053){
  let k=cl((f-992)/59)
  for(let j=0;j<9;j++){
   let w=cl(k*2.33-j*.137)
   if(!w)continue
   let x0=522,dx=(j%2?1:-1)*(510+37*(j%4))
   let dy=106+j*5
   c.globalAlpha=.58*(1-s((w-.69)*3.22))
   if(c.globalAlpha<.01)continue
   for(let i=0;i<36*w;i++){
    let a=i/36,b=(i+1)/36
    line(x0+dx*a,1210-dy*(2*a-a*a),x0+dx*b,1210-dy*(2*b-b*b),gold,3)
   }
   dot(x0+dx*w,1210-dy*(2*w-w*w),10,white)
  }c.globalAlpha=1
 }
 if(f>1051)glow(524,520,670,'#ffbc4224',.21)
 finish()
}
function compare(f){
 let p=(f-1411)/195
 night(.35+p);rect(0,0,1080,1920,'#041527bb')
 let a=e((f-1410)/15),b=e((f-1482)/17),reveal=e((f-1551)/15)
 let end=s((f-1597)/10)
 c.save();c.translate(-90*end,16*end)
 tag('EDEN GARDENS',510,317,37,'#ffe3a7',6)
 text('13 NOV 2014',510,399,67,white)
 line(114,459,920,459,'#f2e0b65f',3)
 let by=698+147*(1-b),L=782,short=L*251/264
 let row=(y,name,col,value,progress,amt)=>{
  local(124,y+(1-amt)*65)
  c.globalAlpha=amt
  text(name,0,-51,72,white,'left',true,486)
  text(value,778,-45,113,col,'right')
  rect(0,0,L,54,'#38516a');rect(0,0,progress,54,col)
  rect(0,0,progress,7,'#fffef287');rect(0,49,progress,5,'#1408204f')
  c.restore()
 }
 row(by,'Sri Lanka','#8bdfff','251',Math.min(L*e((f-1421)/36),short),a)
 if(f<1482){
  c.globalAlpha=e((f-1441)/10)*(1-s((f-1474)/8))
  tag('ALL OUT',510,by+192,65,'#9de2fb',6);c.globalAlpha=1
 }
 if(b>0)row(993,'Rohit Sharma',gold,'264',short*e((f-1485)/55)+(L-short)*reveal,b)
 let marker=124+short
 if(f>1535){
  c.globalAlpha=e((f-1535)/9)
  c.setLineDash([7,8]);line(marker,by+57,marker,1077,white,2);c.setLineDash([]);c.globalAlpha=1
 }
 if(reveal>0){
  c.save();c.globalAlpha=reveal
  let q=marker+reveal*(L-short)
  glow((marker+q)/2,1021,108,'#ffce4a76')
  rect(marker,993,q-marker,54,white)
  line(q,1054,q,1097,white,3);line(marker,1054,marker,1097,white,3);line(marker,1095,q,1095,white,3)
  text('+13 runs',510,1244+(1-reveal)*32,147,gold,'center',true,713)
  c.restore()
 }
 c.restore();finish()
}
function draw(t){
 let f=Math.round(t*30000/1001)
 c.save();c.clearRect(0,0,W,H);seed=43
 if(f>=34&&f<79)catchShot(f,true)
 else if(f>=247&&f<327)practice(f)
 else if(f>=408&&f<497)fees(f)
 else if(f>=510&&f<589)ticket(f)
 else if(f>=695&&f<848)catchShot(f,false)
 else if(f>=949&&f<1118)runs(f)
 else if(f>=1411&&f<1606)compare(f)
 c.restore()
}
return draw
}
if(typeof module!=='undefined')module.exports=make
else{
 const draw=make(document.getElementById('eden'),(w,h)=>{let a=document.createElement('canvas');a.width=w;a.height=h;return a})
 window.addEventListener('hf-seek',e=>draw(e.detail.time));draw(0)
}
})()


