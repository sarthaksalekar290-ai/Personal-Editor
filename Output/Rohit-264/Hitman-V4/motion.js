(function(){
const setup=function(can,create,Path){
 const W=1080,H=1920,pi=Math.PI,T=pi*2,{abs,sin,cos,min,max,sqrt,floor,round,exp,pow,atan2}=Math
 let c=can.getContext('2d'), seed=230,cache=new Map()
 const r=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)
 const sat=t=>min(1,max(0,t)),ease=t=>1-(1-sat(t))**3,sm=t=>sat(t)**2*(3-2*sat(t)),mix=(a,b,p)=>a+(b-a)*p
 const fill=(x,y,w,h,f)=>{c.fillStyle=f;c.fillRect(x,y,w,h)}
 function col(g,colors){colors.forEach((cl,i)=>g.addColorStop(i/(colors.length-1),cl));return g}
 const grad=(x,y,X,Y,...z)=>col(c.createLinearGradient(x,y,X,Y),z)
 const circle=(x,y,w,...z)=>col(c.createRadialGradient(x,y,0,x,y,w),z)
 function shape(f,b=0){if(b){c.lineWidth=b;c.strokeStyle=f;c.stroke()}else{c.fillStyle=f;c.fill()}}
 function oval(x,y,w,h,f,b=0){c.beginPath();c.ellipse(x,y,w,h,0,0,T);shape(f,b)}
 const dot=(x,y,w,f,b=0)=>oval(x,y,w,w,f,b)
 function line(x,y,X,Y,f,w=2){c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);shape(f,w)}
 function path(s,f,b=0){let p=new Path(s);if(b){c.strokeStyle=f;c.lineWidth=b;c.stroke(p)}else{c.fillStyle=f;c.fill(p)}}
 function poly(pts,f,b=0){c.beginPath();c.moveTo(pts[0],pts[1]);for(let j=2;j<pts.length;j+=2)c.lineTo(pts[j],pts[j+1]);c.closePath();shape(f,b)}
 function start(x=0,y=0,a=0,z=1,k=z){c.save();c.translate(x,y);if(a)c.rotate(a);if(z!=1||k!=1)c.scale(z,k)}
 function end(){c.restore()}
 function glow(x,y,w,f,k=1){start(x,y,0,1,k);fill(-w,-w,w*2,w*2,circle(0,0,w,f,f.slice(0,7)+'00'));end()}
 function word(s,x,y,h,f,mw=1000,font='Arial',weight=900,align='center'){
  c.save();c.textAlign=align;c.textBaseline='alphabetic';c.font=weight+' '+h+'px "'+font+'"';c.fillStyle=f;c.fillText(s,x,y,mw);c.restore()
 }
 function tag(s,x,y,h,f,gap=5,font='Arial'){
  start();c.font='bold '+h+'px "'+font+'"';c.fillStyle=f
  let ws=Array.from(s,v=>c.measureText(v).width);x-=(ws.reduce((a,b)=>a+b)+(s.length-1)*gap)/2
  for(let i=0;i<s.length;i++){c.fillText(s[i],x,y);x+=ws[i]+gap}end()
 }
 function sprite(n,w,h,p){
  if(cache.has(n))return cache.get(n)
  let key=seed,o=c,tmp=create(w,h);seed=323+n.length*47;c=tmp.getContext('2d');p(w,h);c=o;seed=key;cache.set(n,tmp);return tmp
 }
 function grit(w,h,p,rr=1){
  let t=c.getImageData(0,0,w,h),a=t.data
  for(let i=0;i<a.length;i+=4){if(a[i+3]==0)continue; let v=(r()+r()-1)*p;a[i]+=v*rr;a[i+1]+=v;a[i+2]+=v}c.putImageData(t,0,0)
 }
 const cream='#fff2ca',navy='#0b2234',red='#b43c25',gold='#ffd843'
 function particles(t,n,fx){
  seed=382
  for(let i=0;i<n;i++){
   let a=r()*W,b=r()*H,z=.17+r()**3*1.33,x=(a+t*143*z+30*sin(t+a)+W)%W,y=(b-t*236*z+H)%H
   c.globalAlpha=(.15+.64*r())*(.63+.37*sin(a+t*3.7))
   dot(x,y,z*2.83,fx)
   if(z>1)glow(x,y,z*13,fx+'76')
  }c.globalAlpha=1
 }
 function grain(){
  let pat=sprite('filmgrain',544,970,(w,h)=>{fill(0,0,w,h,'#808080');grit(w,h,202)})
  c.save();c.globalAlpha=.072;c.globalCompositeOperation='overlay';c.drawImage(pat,0,0,W,H);c.restore()
 }
 function finish(){
  fill(0,1150,W,770,grad(0,1150,0,1870,'#050e1900','#06101bb0','#020713dc'))
  let g=circle(530,827,1110,'#00000c00','#02051800','#0002145f')
  fill(0,0,W,H,g);grain()
 }
 function shade(amt,y,col='#000c19a3',x=0){c.shadowColor=col;c.shadowOffsetX=x;c.shadowOffsetY=y;c.shadowBlur=amt}
 const clean=()=>{c.shadowColor='transparent';c.shadowBlur=0;c.shadowOffsetX=c.shadowOffsetY=0}
 // A leather sphere in camera space. Rotate its equator and recessed stitching,
 // keeping the specular key and rim lights in world space.
 let ballCan,ballTex
 function ball(x,y,radius,az,tilt,roll,redBall=false,fade=1){
  let n=min(650,2*Math.ceil(radius+.4)),h=n/2
  if(!ballCan)ballCan=create(652,652)
  let ctx=ballCan.getContext('2d')
  if(!ballTex)ballTex=ctx.createImageData(652,652)
  let pix=ballTex.data,co=cos(az),si=sin(az),st=sin(tilt),ct=cos(tilt),cr=cos(roll),ss=sin(roll)
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   let u=(j+.5-h)/(h-.75),v=(i+.5-h)/(h-.75),d=1-u*u-v*v,ix=(i*652+j)*4
   if(d<=0){pix[ix+3]=0;continue}
   let z=sqrt(d),m=u*co+v*si,lat=(-u*si+v*co)*ct+z*st,q=-(-u*si+v*co)*st+z*ct
   let l=m*cr+q*ss,depth=q*cr-m*ss
   let chip=(Math.imul((l*143)|0,73856093)^Math.imul((lat*156)|0,19349663)^Math.imul((depth*139)|0,83492791))>>>0
   let noise=((chip^(chip>>>13))%254)/255-.5
   let e=abs(lat), rim=(1-z)**2, L= (-.55*u-.74*v+.395*z),light=.56+.45*L, key=max(0,-.38*u-.452*v+.806*z)**52
   let sp=38*key+104*max(0,.79*u-.53*v+.30*z)**73+87*max(0,-.74*u-.64*v+.19*z)**54
   let fleck=noise*(14+key*36)+noise*noise*12
   if(abs(depth)<.013&&e>.17)light-=.065
   let crv=0,thread=0, seam=e<.20
   if(seam){
    crv=(1-e*5);light-=crv*.12
    if(e<.016)light*=.42+.31*e/.016
    if(e<.023&&e>.014)light+=(lat>0?.22:-.16)
    let row=round((e-.052)/.054)
    if(row>=0&&row<=2){
     let k=(e-.052-row*.054)/.019
     let p=atan2(l,depth)*14.962+row*.3+(lat<0?.13:-.07)+.06*k
     let b=(p-round(p))/.439
     let dist=k*k+b*b
     if(dist<2.05){light-=.31*(1-dist/2.05);if(dist<1){thread=1;light+=.39-.18*(lat>0?k:-k)-.23*b*b+.06*sin(20*b)}}
    }
   }
   let A,B,C
   if(thread){
    if(redBall){A=249*light;B=213*light;C=152*light}
    else {A=172*light;B=126*light;C=86*light}
   }else if(redBall){
    A=194*light+16;B=26*light+6;C=26*light+10;sp*=1.8
   }else{A=244*light+8;B=233*light+13;C=191*light+33}
   sp+=fleck
   pix[ix]=A+sp+rim*93;pix[ix+1]=B+sp+rim*123;pix[ix+2]=C+sp+rim*(redBall?66:161)
   pix[ix+3]=min(255,d*h*162)
  }
  ctx.putImageData(ballTex,0,0,0,0,n,n)
  c.save();c.globalAlpha*=fade;c.drawImage(ballCan,0,0,n,n,x-radius,y-radius,2*radius,2*radius);c.restore()
 }
 function arena(){
  return sprite('arena',1440,2220,(w,h)=>{
   fill(0,0,w,h,grad(0,0,280,1650,'#01091e','#082242','#144776','#48788e','#0a2337'))
   glow(351,683,610,'#058ed472');glow(1288,533,461,'#35a3edb9')
   seed=432
   for(let j=0;j<85;j++){let x=r()*w,y=404+r()*577;glow(x,y,84+r()*318,r()<.5?'#4497bd0f':'#05214225',.23+r()*.35)}
   for(let [x,y,ag] of [[220,706,-.32],[1237,585,.28]]){
    start(x,y,ag,1.14)
    for(let dx of [-38,38])line(dx,15,dx,580,'#102335',12)
    for(let j=0;j<8;j++){
     line(-38,73*j,38,73*j+68,'#263347',9);line(38,73*j,-38,73*j+68,'#263347',6)
    }
    fill(-171,-68,342,143,'#15293b')
    for(let i=-5;i<=5;i++)for(let j=-2;j<=2;j++){
     let a=28*i,b=j*26;glow(a,b,35,'#95e5ff');dot(a,b,9+r()*4,'#fffdf0')
    }
    poly([-169,63,160,63,570,745,-396,712],grad(0,50,0,620,'#95eeff49','#e0f6ff00'))
    glow(0,6,408,'#61bcffa8');glow(0,0,246,'#c1ebffb2',.64);glow(0,1,224,'#fffdda9c',.23);end()
   }
   for(let j=0;j<3;j++){
    let y=961+j*122
    let curve=x=>y-((x-705)**2)*.00034
    for(let x=0;x<w;x+=2){
     let u=curve(x);fill(x,u,2.5,183,j==0?'#142a45':'#081b30')
     fill(x,u+1,2.5,3,'#d9ebff')
     fill(x,u+13,2.5,9,j==0?'#fd9420':'#2591d3')
     if(x%80==0)line(x,u+19,x+9,u+128,'#8990a7',5)
    }
    for(let k=0;k<8500;k++){
     let x=r()*w,u=curve(x)+30+83*r(),v=r()
     dot(x,u,r()*4+1,['#194573','#a03f26','#5391c8','#ffe097','#dd7648','#5395b6','#efdbcd','#19415e'][floor(r()*8)])
     if(v>.987){glow(x,u,24,'#fff4c488');dot(x,u,3.8,'white')}
    }
   }
   for(let i=0;i<57;i++){
    let x=r()*w,y=889+r()*348-.00032*(x-705)**2
    glow(x,y,74,'#ffc57444');dot(x,y,4+r()*10,r()>.4?'#ffbf78c8':'#98e2ffd1')
   }
   for(let x=0;x<w;x++){
    let y=1333-.00033*(x-707)**2
    fill(x,y,1.5,74,'#192333');fill(x,y+7,1.5,21,'#09bccd')
    fill(x,y+38,1.5,1000,grad(0,1270,0,1590,'#3c9c70','#103c31','#10262c'))
   }
   grit(w,h,13)
  })
 }
 function stadium(s,amount=0){
  const bg=arena()
  let blurred=sprite('defocus',1440,2220,()=>{c.filter='blur(11px)';c.drawImage(bg,0,0);c.filter='none'})
  start(540-38*s,958+60*s,-.048+.035*s,1+.115*s)
  c.drawImage(bg,-720,-1090)
  c.globalAlpha=amount;c.drawImage(blurred,-720,-1090);end()
  glow(955-66*s,480+45*s,627,'#7fcbff49',.035)
  glow(128,597,364,'#aadfff66',.045)
 }
 // Hands cup the ball from below. The palms stay apart at the freeze.
 function hands(side,progress){
  let img=sprite('cup',540,1220,()=>{
   let dark='#1b1524'
   let outline='M 12 835 L 63 689 Q 107 603 99 511 C 86 405 121 344 147 277 L 190 165 Q 199 144 216 157 Q 226 165 218 191 L 197 261 L 247 120 Q 260 79 283 95 Q 296 106 286 136 L 252 257 L 316 67 Q 330 26 354 45 Q 369 56 357 91 L 308 265 L 375 115 Q 391 79 415 92 Q 434 106 416 148 L 366 298 Q 329 384 347 426 Q 363 440 390 415 C 419 389 426 354 458 339 Q 488 329 491 352 Q 492 364 477 381 C 447 430 449 480 408 527 C 374 568 283 609 262 696 L 230 835 Z'
   path(outline,grad(170,62,303,583,'#ee9c53','#aa5236','#5a2c2f','#241727','#111325'))
   path('M 129 432 Q 175 356 243 369 C 202 421 229 500 291 519 Q 208 491 192 443 Q 191 403 129 432 M 194 306 L 216 194 L 199 264 L 169 318 M 242 301 L 288 132 L 253 253 L 229 297 M 281 333 L 353 100 L 310 260 L 268 346 M 332 527 Q 334 438 421 377 Q 390 431 399 466 Z','#36172861')
   path('M 330 360 Q 286 321 235 347 M 317 449 Q 304 373 185 387 M 261 445 Q 261 481 323 521','#3014208c',4)
   path(outline,'#ffc171a1',4)
   path('M 95 525 Q 157 634 294 621 L 215 1220 L -70 1220 Z',grad(70,604,262,685,'#152537','#125485','#062f60','#041731'))
   path('M 92 545 Q 176 636 294 641 L 288 671 Q 146 649 79 579 Z','#e9ae2e')
   grit(540,1220,17)
  })
  start(540+side*(631-progress*105),1060-123*progress,side*(.10-.052*progress),-side*.95,.95)
  c.drawImage(img,0,0);end()
 }
 function suspense(f){
  let t=f-34,u=sat(t/19),h=sm((t-19)/25),p=1-(1-u)**1.48,v=sm((t-12)/13)
  stadium(.75*p+.25*h,.19+.81*v)
  fill(0,0,1080,586,grad(0,0,0,586,'#020f27b8','#07243d7c','#02142500'))
  let get=a=>[62+473*a+136*sin(pi*a),1128-919*a+594*a*a]
  let [x,y]=get(p); y-=22*h
  let b=37+123*p*p+49*h
  start();c.lineCap='round'
  for(let i=0;i<42;i++){
   let a=p*i/42,b=p*(i+1)/42
   c.globalAlpha=.2+i/145
   line(...get(a),...get(b),'#f1a936',3+18*i/42)
   if(i%3!==0){c.globalAlpha=.57;line(...get(a),...get(b),'#fff7b9',2+i/14)}
  }end()
  glow(x,y,b*1.63,'#e2f8ff81')
  for(let j of [-1,1])hands(j,sm((t-2)/19)+.11*h)
  ball(x,y,b,-2.16+2.72*p-.16*h,.82*cos(p*5.7-1.16)-.054*h,p*6.88+.057*h)
  start(527,451,0,1+.096*(1-ease((t+1)/7)));shade(18,5,'#040d22')
  tag('INDIA  v  SRI LANKA',0,-142,35,'#fffdfa',6)
  word('Catch?',0,23,155,gold,834);end()
  particles(t/30,92,'#e8f9ff');finish()
 }

 // Cricket on a summer lane. Architecture is illustrative.
 function block(x,base,w,h,right,brt){
  start(x,base,0,right?-1:1,1)
  let roof=-h,shadow=brt?'#874533':'#372536',dark=brt?'#5f3131':'#231d2d',warm=brt?'#dc894a':'#925036'
  fill(0,roof,w,h,grad(0,0,w,0,shadow,dark,shadow))
  poly([w,roof,w+98,roof+45,w+98,0,w,0],grad(w,roof,w+105,roof,'#f3af58',warm))
  fill(-10,roof-18,w+22,20,dark);fill(-5,roof-18,w+20,4,'#f9b967')
  let high=h/(Math.max(2,round(h/130)))
  for(let j=0;j<h/high;j++){
   let y=roof+j*high
   for(let i=0;i<3;i++){
    let u=(i+.17)*w/3,ww=w*.217
    fill(u,y+16,ww,high*.67,'#bc7044')
    fill(u,y+18,ww-4,high*.67,dark)
    if(r()>.5)fill(u,y+18,ww*.5,high*.65,brt?'#b47342':'#724037')
    for(let a=1;a<6;a++)line(u,y+18+high*a*.1,u+ww,y+18+high*a*.1,shadow,1.6)
    if(r()<.28){fill(u+18,y+26,ww-8,high*.29,'#a3634c');for(let t=1;t<7;t++)line(u+21,y+26+t*4,u+ww+6,y+26+t*4,dark,1.5)}
    let yu=(y+35)*(1-.071*i)
    poly([w+6+i*31,yu,w+26+i*31,yu+6,w+26+i*31,yu+53,w+6+i*31,yu+45],shadow)
   }
   fill(-14,y+high*.73,w+32,high*.26,dark)
   fill(-17,y+high*.71,w+34,6,'#d3824d')
   for(let i=1;i<w+8;i+=11)line(i,y+high*.53,i,y+high*.74,dark,3)
   line(-5,y+high*.52,w+8,y+high*.52,dark,4)
   if(r()>.4)for(let i=0;i<2;i++){
    let u=10+r()*(w-78)
    fill(u,y+high*.43,25+r()*29,29+r()*42,r()>.48?'#a54228':'#c19670')
   }
  }
  let dx=w*.25
  fill(dx,roof-73,78,62,dark);oval(dx+39,roof-74,39,8,dark)
  for(let j=0;j<4;j++)line(dx,roof-68+j*12,dx+76,roof-68+j*12,shadow,3)
  for(let i=0;i<7;i++)line(i*w/7,roof-10,i*w/7,roof-44,dark,3)
  line(0,roof-44,w,roof-44,dark,4)
  line(w-36,roof-18,w-36,roof-113,dark,4)
  for(let i=0;i<4;i++)line(w-69,roof-109+i*9,w-10,roof-115+i*9,dark,2)
  end()
 }
 function palm(x,y,size,a){
  start(x,y,a,size)
  path('M -11 410 Q 17 241 0 0 Q 39 150 20 410Z','#32212a')
  for(let m=-6;m<=6;m++){
   let ag=m*.346+.12*r(),l=102+62*r()
   start(0,0,ag)
   for(let j=1;j<47;j++){
    let q=j/47,y=-l*q+96*q*q
    let xx=49*q*q
    line(xx,y,xx-21*sin(pi*q),y+13+21*q,'#211c24',1.8)
    line(xx,y,xx+15*sin(pi*q),y+5+28*q,'#211c24',1.7)
   }end()
  }end()
 }
 function lane(){
  return sprite('lane',1500,2130,(w,h)=>{
   seed=793
   fill(0,0,w,h,grad(0,80,90,1180,'#243545','#935c62','#de7a47','#ffc465','#ffed8c'))
   for(let j=0;j<220;j++){
    let x=r()*1500,y=150+r()*520
    glow(x,y,70+r()*410,r()>.44?'#ffe18324':'#7426381e',.065+r()*.094)
   }
   glow(923,786,656,'#ffb437');dot(923,793,187,'#fff3a5');glow(922,757,270,'#ffea81ca')
   for(let j=0;j<23;j++){
    let x=j*71,y=955+r()*124
    fill(x,y,125,275,'#d08541');fill(x+25,y-20,21,22,'#cc793b')
    for(let m=0;m<3;m++)for(let i=0;i<5;i++)fill(x+9+m*18,y+15+i*28,10,16,'#985330')
   }
   block(1229,1125,198,357,true,true)
   block(303,1129,203,420,false,true)
   block(1408,1139,220,496,true,true)
   block(8,1147,312,708,false,false)
   block(1496,1144,254,805,true,false)
   palm(528,825,.89,-.24);palm(1123,798,.91,.14)
   for(let j=0;j<14;j++){
    let x=1100+j*43,y=939+r()*105
    for(let k=0;k<92;k++)dot(x+r()*113,y+r()*160,8+r()*19,'#4b3128')
   }
   for(let j=0;j<4;j++){
    c.beginPath();c.moveTo(55,231+j*24);c.quadraticCurveTo(797,617+j*74,1493,164-j*35);shape('#241f2b',j==0?5:2)
   }
   for(let j=0;j<2;j++){
    c.beginPath();c.moveTo(-30,562+j*35);c.quadraticCurveTo(642,806+j*34,1177,601);shape('#39232d',2)
   }
   glow(885,977,673,'#ffd469b5');glow(960,960,622,'#ffaf52b3',.24)
   fill(0,1119,w,1040,grad(0,1119,90,1930,'#b96c38','#683527','#301c26','#130f1c'))
   glow(866,1125,444,'#ffd367cc',.39)
   for(let j=0;j<24600;j++){
    let x=r()*w,y=1119+r()*963
    let u=(y-1119)/908
    let n=.13+u*.93+r()*.21
    line(x,y,x+n*(8+r()*28),y-2*n,r()<.48?'#1c0f1d59':'#ffc66761',n*4.6)
   }
   for(let j=0;j<90;j++){
    let x=r()*w
    line(x,1389-.045*x+r()*9,x+12+r()*86,1386-.045*x+r()*12,'#ffda9792',2.5+r()*5)
   }
   poly([487,1240,583,1240,219,1900,0,1900,0,1780],'#1d172472')
   for(let k=0;k<3;k++){
    let x=351+k*32;line(x,1246,x-346,1786,'#29182692',17)
    fill(x,981,17,264,grad(x,0,x+17,0,'#211723','#552b25','#e68a3b'))
    fill(x,1020,17,35,'#302234')
   }
   fill(348,975,88,10,'#201b28')
   grit(w,h,19)
  })
 }
 function striker(u){
  // Two grounded legs, weight shifts to the front foot, then arms follow through.
  let follow=sm((u-.84)/2.22),t=ease(u)-.225*follow,drift=16*t
  start(355+drift,957)
  let black='#191422'
  start(-drift,0)
  path('M -19 -81 Q -62 -26 -75 17 L -118 129 L -162 135 L -155 151 L -86 151 L -66 98 L -14 33 L 19 -21 L 68 28 L 97 140 L 169 142 L 171 124 Q 127 119 122 102 L 110 13 Q 107 -6 55 -76Z',black)
  path('M -19 -71 L -74 24 L -132 121 L -95 125 L -44 65 L -19 32 L 21 -13 L 68 33 L 80 91 L 127 83 L 106 -6 L 47 -86Z','#241823')
  path('M 113 16 L 127 82 L 115 84 M -16 15 L -93 121 L -124 123','#a3582c',3)
  path('M 20 -62 L 100 10 L 109 41 L 98 3Z','#e7a543')
  end()
  start(0,-57,-.20+.28*t)
  path('M -38 -21 Q -59 -77 -35 -146 Q -63 -189 -18 -215 L 28 -220 L 87 -186 L 73 -136 L 52 -139 L 62 -58 L 74 -16 L 47 -4 L -49 1Z',grad(-31,-148,73,-109,'#201523','#3b2027','#773125'))
  path('M -28 -183 Q 0 -216 38 -191 L 48 -142 L 16 -116 L 62 -58 L 15 -75 L 47 -27 L -25 -22 Z','#2317229c')
  path('M 62 -135 L 62 -82 L 72 -33 L 65 -44 Q 56 -111 62 -135','#e8a142')
  path('M 3 -222 L 8 -245 L 47 -249 L 47 -207 Q 35 -191 3 -222Z',black)
  start(24,-257,.16-.37*t)
  path('M -34 3 Q -53 -36 -14 -53 Q 2 -64 30 -47 Q 42 -36 38 -18 L 45 -8 L 38 -5 Q 37 22 25 21 L 12 19 L -11 34 Z',black)
  for(let j=0;j<55;j++){let a=pi+j*.064;dot(39*cos(a),37*sin(a)-23,6+6*r(),black)}
  path('M 40 -21 L 47 -8 L 38 -5 L 33 18 L 19 23','#efac52',2.7)
  end()
  path('M 38 -205 Q 73 -196 88 -174 L 74 -149 L 31 -177Z','#402024')
  end()
  let x=110+50*sin(t*pi)-8*t,y=-110-170*t
  c.lineCap='round';c.lineJoin='round'
  for(let j=0;j<2;j++){
   let sx=j==0?50:-9,sy=-227,ex=sx+41+50*t+(j?8:0),ey=-167-t*78+(j?19:0)
   line(sx,sy,ex,ey,'#281823',34)
   line(ex,ey,x+8*j,y+6*j,'#271924',25)
   line(ex+7,ey+2,x+14*j,y+5*j,'#ba6335',3)
   line(sx,sy,sx*.36+ex*.64,sy*.36+ey*.64,j?'#321a24':'#401e23',43)
  }
  start(x,y,-.58-3.05*t+.105*follow)
  fill(-8,-44,17,139,'#271627')
  path('M -9 62 L -24 86 L -23 254 Q 0 264 24 253 L 25 84 L 7 61Z',grad(-24,80,27,80,'#ffc36d','#713325','#341d22','#18151f'))
  path('M -10 63 L -24 85 L -24 253','#ffce6a',3)
  fill(-18,104,34,23,'#863625');fill(-18,132,34,9,'#ea923f')
  dot(0,1,20,'#1d1520');end();end()
 }
 function practice(f){
  let t=f-247,p=t/79,h=sm((t-8)/64)
  start(532-62*h,895+27*h,-.029+.035*h,1.045+.107*h)
  c.translate(-720,-989)
  c.drawImage(lane(),0,0)
  let px=733+32*p
  for(let i=0;i<7;i++){
   start(px+i*46,330+66*sin(i*8)+24*p,0,.48+.5*i/6)
   let z=7+9*sin(p*14+i)
   c.beginPath();c.moveTo(-19,-z);c.quadraticCurveTo(-6,-11,0,0);c.quadraticCurveTo(6,-9,19,-z);c.quadraticCurveTo(7,0,0,4);shape('#291a25');end()
  }
  glow(626,1264,240,'#1b101be2',.12)
  for(let i of (t<15?[5,4,3,2,1,0]:[0])){
   seed=642
   if(i){c.globalAlpha=.10;start(253,160,0,1.025);striker((t-.2-i*.17)/24);end();c.globalAlpha=1}
   else{start(253,160,0,1.025);striker((t-.2)/24);end()}
  }
  glow(849,781,427,'#ff982e55');glow(921,794,472,'#ffc55548',.066);end()
  let z=sat((t-14)/65),d=1/(1-.868*z),b=t<14?19+t*.87:31*d
  let x=t<14?718+57*sin(pi*t/14)-t*.643:709-16*z*d
  let y=t<14?1060-6*t+1.005*t*t:1173+(220-899*z+665*z*z)*d-220
  glow(x,1175+z*433,93+.78*b,'#230f15a5',.196)
  if(t>=14){
   seed=489;let a=t-14
   for(let i=0;i<90;i++){
    let l=r()-.5
    c.globalAlpha=1-sm(a/17);dot(709+l*a*16,1190-a*(2+r()*17)+.86*a*a,r()*4+.7,'#ffdb89')
   }c.globalAlpha=1
  }
  ball(x,y,b,1.52-.069*t,-.43*cos(t*.157),t*.21,true)
  glow(1037,748,603,'#ff963d40')
  particles(t/30,150,'#ffd997');finish()
 }

 function timber(){
  return sprite('timber',1500,2290,(w,h)=>{
   fill(0,0,w,h,grad(0,0,1100,1970,'#341b22','#955131','#612916','#48241c','#1e1720'))
   seed=305
   for(let i=-1;i<=7;i++){
    let x=237*i
    for(let j=0;j<405;j++){
     let a=x+r()*239,b=r()*2600-550
     c.beginPath();c.moveTo(a,b);c.bezierCurveTo(a+12,b+550,a-46+r()*16,b+727,a+r()*7-2,b+1600)
     shape(r()>.6?'#f8a54f19':'#1d07181b',.6+3*r())
    }
    line(x,0,x,2289,'#1e1113',6);line(x+4,0,x+4,2289,'#e8914c66',3)
   }
   for(let i=0;i<3800;i++){
    let a=r()*w,b=r()*h
    line(a,b,a+8*r(),b+r()*41,'#fddd9c1d',r()*2)
   }
   grit(w,h,27)
  })
 }
 function papertexture(x,y,w,h,q=12){
  fill(x,y,w,h,grad(x,y,x+w,y+h,'#f1cb8f','#ffeeca','#f8e3b6','#e4b774'))
  for(let j=0;j<w*h/220;j++){
   let px=x+r()*w,py=y+r()*h
   line(px,py,px+r()*16-3,py+1+r()*4,r()>.44?'#53270f12':'#f2ca6a29',.4+1.2*r())
  }
 }
 function leaf(){
  return sprite('ledger',1010,1220,(w,h)=>{
   seed=839
   fill(16,20,969,1183,'#4a1f18');fill(16,20,969,1164,'#103235')
   fill(29,27,937,1150,'#b9813d');fill(35,33,925,1138,'#18393a')
   for(let j=0;j<12;j++){
    fill(70,79-j*3,854+r()*8,1088,grad(55,0,944,0,'#745235','#fff3c9','#b29971','#c69c5d'))
    line(71,1164-j*3,925,1164-j*3,'#512f2290',1.35)
   }
   start();c.beginPath();c.rect(71,44,855,1089);c.clip()
   papertexture(71,44,855,1089)
   for(let y=316;y<1141;y+=57)line(70,y,935,y,'#35616968',1.7)
   fill(70,41,88,1097,grad(70,0,158,0,'#6c421c75','#ba803420','#eacf9c00'))
   line(183,44,183,1138,'#c14f437f',3);line(177,44,177,1138,'#c14f4360',1.5)
   for(let j=0;j<5;j++){
    let y=154+j*190
    line(199,y,916,y+22,'#713d3011',1)
   }
   let b='#164334'
   star(534,158,8,37,32,b)
   dot(534,158,25,'#fae9b9')
   for(let j=-1;j<2;j++)line(534+j*8,143,534+j*8,172,b,4)
   line(521,142,547,142,b,3)
   for(let d of [-1,1]){line(534+65*d,158,534+251*d,158,b,2);line(534+65*d,164,534+247*d,164,b,1)}
   tag('CRICKET CAMP',536,257,42,'#8f3220',7)
   word('Training',524,448,134,navy,626)
   word('fees',524,576,145,navy,465)
   // Hand ruled bookkeeping and a small cricket practice vignette in indigo ink.
   for(let y=727;y<=1090;y+=113){
    for(let i=0;i<6;i++)line(241+62*i,y,277+62*i,y,'#32536640',2)
   }
   for(let j=0;j<3;j++){
    let x=237+j*28
    fill(x,777,12,208,'#57402c93')
    line(x,778,x,980,'#313b36',2)
    line(x,793,x+11,793,'#ead69e',2)
   }
   line(234,770,307,770,'#523421',6)
   start(317,990,.53,.94)
   fill(-8,-355,16,125,'#972f17')
   path('M -22 -239 L -6 -261 L 5 -261 L 24 -236 L 28 0 L -24 0Z','#1e4650')
   path('M -18 -233 L -5 -254 L 3 -254 L 18 -229 L 22 -6 L -18 -6Z','#d29650')
   fill(-18,-201,39,43,'#233d43')
   for(let i=0;i<12;i++)line(-8,-347+6*i,8,-344+6*i,'#ebd086',1.2)
   end()
   dot(279,988,25,'#af4934')
   path('M 261 975 Q 287 962 295 1002','#f3d28d',3)
   end()
   for(let i=0;i<16;i++){
    let y=99+i*65
    dot(108,y+5,13,'#ac8155');dot(107,y+1,13,'#221c14')
    fill(9,y-3,101,15,'#362415aa')
    fill(7,y-7,101,15,grad(0,y-7,0,y+8,'#d1b268','#fff6ca','#96652b','#261c19'))
   }
   grit(w,h,28)
  })
 }
 function star(x,y,n,r1,r2,col){
  let p=[]
  for(let i=0;i<n*2;i++){let a=i*pi/n,b=i%2?r1:r2;p.push(x+cos(a)*b,y+sin(a)*b)}poly(p,col)
 }
 function writeStroke(t){
  let v=sat(t/9),a=ease(v)
  if(v<=0)return
  start();c.beginPath();c.rect(267,566,509*a,113);c.clip()
  path('M275 627 Q 445 596 735 604 L 710 610 L 746 613 Q 497 611 294 641 L 313 634 L 284 636Z','#b23822')
  path('M 316 642 Q 538 614 706 620','#b238228c',3)
  path('M 429 653 Q 535 632 668 632','#b23822ee',5)
  end()
 }
 function coinFace(){
  return sprite('brass',370,370,(w,h)=>{
   let lit='#fff5b2',sh='#532809'
   dot(185,185,183,grad(10,320,316,0,'#6e3a10','#eeb45c','#fff2b1','#cb8333','#eeb658','#89501f'))
   for(let i=0;i<100;i++){
    let a=i*T/100
    start(185,185,a);line(0,-182,1,-169,sh,4);line(-2,-181,-1,-170,lit,2);end()
   }
   dot(185,185,163,'#824615',6);dot(184,183,163,lit,3)
   dot(185,185,156,grad(52,307,293,80,'#ae611f','#f5bd60','#bd7a31','#fff1a3'))
   for(let i=0;i<71;i++){
    let a=i*T/71
    dot(187+145*cos(a),187+145*sin(a),3,'#60320f')
    dot(185+145*cos(a),185+145*sin(a),3,lit)
   }
   for(let k of [-1,1]){
    for(let j=0;j<7;j++){
     start(185,185,k*(.23+j*.177))
     oval(4,126,7,13,'#844619');oval(2,124,6,12,lit);end()
    }
   }
   for(let [x,y,f] of [[189,260,sh],[181,249,lit],[185,254,grad(127,142,242,262,'#7c4418','#af621e','#fff697','#c48c3b','#966026')]]){
    word('₹',x,y,238,f,173,'Segoe UI',700)
   }
   dot(185,309,6,lit);dot(185,57,6,sh);dot(183,55,5,lit)
   grit(w,h,32)
  })
 }
 function coin(x,y,rad,phi,az,lean,sun){
  let a=abs(cos(phi)),side=abs(sin(phi)),r=rad/185,wid=side*32
  start(x,y,lean,r)
  for(let i=0;i<wid+1;i+=2.3)oval(0,i,181,max(1,181*a),'#5e3414')
  if(wid>1){
   for(let i=-177;i<179;i+=4){
    let yy=sqrt(181*181-i*i)*a
    let light=.4+.6*sin(i*.012+sun)
    fill(i,yy-1,3,wid,light>.77?'#b68039':'#774422')
    fill(i,yy-2,1.37,wid,light>.77?'#ffdf88':'#bf7e34')
   }
  }
  start(0,0,0,1,max(.002,a))
  start(0,0,az);c.drawImage(coinFace(),-185,-185);end()
  c.beginPath();c.arc(0,0,181,0,T);c.clip()
  let q=310*sin(phi+sun)
  fill(-190,-190,380,380,grad(q-167,-48,q+138,83,'#69340831','#e2952307','#fff8c589','#fff3b314','#49250e3d'))
  end();end()
 }
 function fees(f){
  let t=f-408,p=t/88,entry=.73*(1-ease((t+1)/11))-.062*exp(-Math.max(0,t-5)*.29)*Math.sin(Math.max(0,t-5)*.52),zoom=1.0+.104*sm((t-10)/77)
  start(523,873,.033-.11*p,zoom)
  start(-31,-96,.148)
  c.drawImage(timber(),-751,-1130);end()
  // The end of a cricket bat and a laced exercise book share the desk.
  start(-419,-689,-.23,.91)
  shade(32,32,'#0a0807af');fill(-93,-766,231,1017,'#9e6431');clean()
  fill(-94,-797,218,1032,grad(-94,71,137,83,'#b0733e','#fae3aa','#c49253'))
  for(let j=0;j<23;j++)line(-85+j*9,-706,-78+j*9,233,'#6039123f',1+r()*2)
  for(let j=0;j<4;j++){
   let y=-301+j*57;poly([-88,y,15,y+52,119,y,119,y+41,15,y+93,-88,y+41],j>1?'#243c43':'#8e3624')
  }
  fill(-100,203,235,29,'#653222');end()
  start(341+entry*520,-328-entry*167,.36+.4*entry,.77)
  shade(15,32);fill(-321,-282,598,420,'#e2ba76');clean()
  for(let x=-208;x<200;x+=13)line(x,-264,x,92,'#77542b33',1)
  end()
  let ex=entry*271,ey=entry*379
  start(-13+ex,-131+ey,-.09+.255*entry,.96-.043*p)
  shade(39,41,'#190f0dc9',16);c.drawImage(leaf(),-505,-610);clean()
  start(-505,-610);writeStroke(t-20);end()
  let events=[[453,70,222,.28],[460,257,249,-.18],[467,153,348,-.33]]
  for(let [k,[land,px,py,ag]] of events.entries()){
   let dt=f-land,q=sat(-dt/14)
   if(dt< -14)continue
   let z=dt>0?37*abs(sin(dt*.57))*exp(-dt*.205):q*q*660
   let u=px+q*456+150*sin(pi*q)+sin(min(dt,0)*.18)*52+17*exp(-max(0,dt)*.35)*sin(max(dt,0)*.61)
   let v=py-z-225*q
   let scale=102+z*.13
   glow(u+6+.11*z,v+z+27,scale*1.39,'#2b1106b7',.7)
   glow(u-1,v+z+13,scale*1.15,'#2b110699',.71)
   coin(u,v,scale,q*5.68+z*.006+max(0,1-q)*.25+sin(max(0,dt)*.62)*.42*exp(-max(dt,0)*.29),ag+q*4,-.08+.47*q,k*.82+p)
  }
  end()
  let q=ease(t/21),xx=-159-292*q,yy=251+106*q
  glow(xx+75,yy+81,264,'#140a07d3',.68)
  ball(xx,yy,186-.19*t,.45-1.7*q,-.17-.22*q,.23-q,true)
  end()
  glow(27,331,838,'#ffb6483b')
  start(-p*98,0,-.33)
  for(let j=0;j<3;j++){
   let y=87+359*j
   fill(-690,y,2360,192,grad(0,y,0,y+192,'#32161200','#27120d29','#32161223','#32161200'))
  }end()
  particles(p,31,'#ffe0a5');finish()
 }

 // Relief print of a floodlit oval, inked directly into the ticket.
 function engraving(){
  let blue='#12364d',ochre='#de692e'
  c.save();c.beginPath();c.rect(43,39,814,303);c.clip()
  fill(43,39,814,303,'#15344b')
  dot(453,300,156,ochre)
  for(let j=0;j<43;j++){
   let y=150+j*4
   line(44,y,864,y,'#f7c68892',.36+j*.029)
  }
  for(let j=0;j<97;j++){
   let x=r()*822+43,y=234+34*r()
   fill(x,y,6+r()*45,61,blue)
  }
  for(let j of [-1,1]){
   start(450+j*308,180,j*.28,.73)
   for(let u of [-30,30])line(u,9,u,199,cream,5)
   for(let i=0;i<7;i++)line(-29,i*27,30,27+i*27,cream,3)
   fill(-90,-40,180,81,cream)
   for(let y=-2;y<=2;y++)for(let x=-6;x<=6;x++)dot(x*13,y*15,5,blue)
   end()
  }
  path('M 32 170 Q 450 350 868 170 L 868 350 L 32 350Z',cream)
  function arc(h,cl,l){
   c.beginPath();c.moveTo(28,h);c.quadraticCurveTo(450,h+176,872,h);shape(cl,l)
  }
  for(let [y,col,b] of [[175,blue,5],[189,blue,9],[201,blue,2],[227,blue,35],[248,ochre,5],[262,blue,12]])arc(y,col,b)
  for(let j=0;j<1600;j++){
   let x=r()*860+20
   dot(x,298+r()*29-.00049*(x-450)**2,.43+r()*.82,cream)
  }
  for(let j=0;j<74;j++){
   let x=36+j*11.4,y=274-.00049*(x-450)**2
   line(x,y,x,y+19,blue,2)
  }
  for(let i of [-1,1])star(450+323*i,92,5,6,13,'#fca843')
  word('EDEN GARDENS',450,111,68,'#fff2cb',605)
  tag('KOLKATA',450,159,34,'#fff3ca',8)
  c.restore()
 }
 function paperTicket(){
  return sprite('admission',900,1080,(w,h)=>{
   seed=318
   papertexture(0,0,w,h)
   let deep='#102c3e'
   for(let j of [16,28]){
    c.strokeStyle=deep;c.lineWidth=j==16?4:1.7;c.strokeRect(j,j,900-j*2,1080-j*2)
   }
   engraving()
   for(let i=0;i<39;i++){
    c.beginPath()
    for(let x=41;x<=859;x+=4){
     let y=360+i*8+6*sin(x*.034+i*.12)
     if(x==41)c.moveTo(x,y)
     else c.lineTo(x,y)
    }
    shape('#c176443c',1.35)
   }
   line(43,357,857,357,deep,3)
   line(43,683,857,683,deep,3)
   line(462,386,462,654,deep,3)
   fill(43,698,814,129,deep)
   word('INDIA',217,789,82,cream,292)
   word('vs',414,782,53,'#ffb74b',68)
   word('SRI LANKA',647,785,71,cream,356)
   for(let i=0;i<3;i++)line(44,842+5*i,856,842+5*i,i==1?'#d9712e':deep,2)
   for(let i=0;i<3;i++)line(43,903+i*59,404,903+i*59,'#7c40283d',2)
   for(let x=445;x<827;){let d=r()>.6?7+6*r():2+3*r();fill(x,905,d,110,deep);x+=d+2+6*r()}
   line(418,888,418,1034,deep,2)
   c.globalCompositeOperation='destination-out'
   for(let j=0;j<=w;j+=24){
    dot(j,0,6.9,'black');dot(j,1080,7.8,'black')
    dot(j,864,3.0,'black')
   }
   for(let j=0;j<1080;j+=29){dot(0,j,6,'black');dot(w,j,6,'black')}
   for(let x of [0,900]){dot(x,864,35,'black');dot(x,347,17,'black')}
   c.globalCompositeOperation='source-over'
   grit(w,h,26)
  })
 }
 function seal(){
  return sprite('seal',392,173,(w,h)=>{
   let r1='#b53921'
   c.strokeStyle=r1;c.lineWidth=7;c.strokeRect(9,10,w-18,h-20)
   c.lineWidth=2;c.strokeRect(18,19,w-36,h-38)
   word('4th ODI',196,117,84,r1,317)
   for(let j=0;j<2;j++){
    let y=30+j*109
    line(32,y,349,y,r1,2)
   }
   c.globalCompositeOperation='destination-out'
   for(let j=0;j<2360;j++)dot(r()*392,r()*173,.37+r()*1.68,'#582914')
   c.globalCompositeOperation='source-over'
  })
 }
 function ticket(f){
  let t=f-510,p=t/78,drop=1-ease((t+2)/13),q=sm((t-14)/58),kick=t<10?0:exp(-(t-10)*.33)*sin((t-10)*.75),stamp=sm((t-23)/3)
  stadium(1-p*.82,.65)
  fill(0,0,W,H,'#02102675')
  let a=paperTicket(),mark=seal()
  let tmp=sprite('pass-layer',900,1080,()=>{})
  let dst=c
  c=tmp.getContext('2d');c.clearRect(0,0,900,1080);c.drawImage(a,0,0)
  for(let [j,s,x,y,h,col,w] of [[0,'13',250,638,344,navy,369],[1,'NOV',652,511,148,red,327],[2,'2014',652,638,137,red,329]]){
   let v=1-ease((t-j*2+2)/9)
   start();c.beginPath();c.rect(j==0?42:480,j==0?362:j==1?369:529,j==0?400:366,j==0?315:j==1?157:145);c.clip()
   c.globalAlpha=1-v
   word(s,x,y+v*h*.54,h,col,w)
   end()
  }
  if(stamp>0){
   start(231,961,-.10,.86+.37*(1-stamp)+.026*exp(-max(0,t-26)*.37)*sin((t-26)*.86))
   c.globalAlpha=stamp;c.drawImage(mark,-196,-86);end()
  }
  let sheen=1240-1780*sm((t-11)/43)
  c.globalCompositeOperation='source-atop'
  fill(0,0,900,1080,grad(sheen-143,367,sheen+231,553,'#ffbd3200','#fff5c946','#ffe88300'))
  c.globalCompositeOperation='source-over'
  c=dst
  let jig=t>26?9*sin((t-26)*1.6)*exp(-(t-26)*.41):0
  start(520+348*drop-18*q,803-169*drop-76*q+15*kick+jig,.218*drop-.097+.115*q-.017*kick,.89+.058*q+.246*drop-.018*kick)
  start(29+45*drop,47+61*drop)
  c.globalAlpha=.75;shade(56,10,'#020f20e3')
  fill(-437,-522,860,1032-204*sm((t-61)/7),'#091527');end()
  if(drop<.0001&&t<61)c.drawImage(tmp,-450,-540)
  else if(t>=61){
   let tear=sat((t-61)/17)**2
   c.drawImage(tmp,0,0,900,864,-450,-540,900,864)
   start(-450+1112*tear,324+42*sin(tear*pi*.75),-.09*tear)
   c.drawImage(tmp,0,864,900,216,0,0,900,216)
   end()
  }else {
   // A passing bend across the paper and a free lower stub.
   for(let i=0;i<1080;i+=4){
    let u=i/1080,d=drop*115*sin(u*pi)+max(0,u-.80)**2*316*sin((t-52)*.25)*sm((t-52)/10)
    let w=900*(1+drop*.36*(u-.5))
    c.drawImage(tmp,0,i,900,4,-w/2+d,i-540,w,4.42)
   }
  }
  end()
  if(t>25&&t<48){
   seed=214
   for(let i=0;i<75;i++){
    let dt=t-26,ag=r()*T,v=r()*14
    c.globalAlpha=1-sm(dt/12);dot(365+cos(ag)*(110+v*dt),1196+sin(ag)*(54+v*dt),.3+2.5*r(),'#c35236')
   }c.globalAlpha=1
  }
  glow(135,663,563,'#ffa84528');particles(p,68,'#fbe2a1');finish()
 }
 function plateBox(x,y,w,h,r,f,b=0){
  c.beginPath();c.roundRect(x,y,w,h,r);shape(f,b)
 }
 const ivory='#fff6db',sky='#9bdbfb',brass='#efbc62'
 function pitchView(){
  return sprite('grounds',1500,1800,(w,h)=>{
   fill(0,0,w,h,grad(0,0,0,h,'#030d21','#0a2844','#070e22'))
   start(750,895,0,1,.86)
   for(let k=0;k<8;k++){
    let n=741-k*18
    dot(0,0,n,'#1d3451',10)
    for(let j=0;j<2300;j++){
     let u=r()*T,rr=n+r()*14
     dot(rr*cos(u),rr*sin(u),.9+r()*3.4,['#5182af','#e9ad57','#eeeecd','#7fc5ca','#2d517e','#185289','#206697','#7b512c'][floor(8*r())])
    }
    if(k%3==1)dot(0,0,n-4,'#061329',7)
   }
   dot(0,0,607,'#ded8b0',5);dot(0,0,595,'#127fae',16)
   dot(0,0,586,circle(-60,40,770,'#59a868','#25765a','#0c4c47'))
   start()
   c.beginPath();c.arc(0,0,582,0,T);c.clip()
   for(let j=-9;j<=9;j++)fill(-660,j*85,1320,83,j%2?'#c5ed9720':'#093d3518')
   glow(-274,-214,610,'#dafc933b')
   for(let j=0;j<9000;j++){let x=r()*1200-600,y=r()*1200-600;fill(x,y,1.5,3,'#08282137')}
   end()
   dot(0,0,567,'#ecf3c8e2',4)
   c.setLineDash([12,11]);plateBox(-228,-321,456,642,225,'#f5f5de91',3.6);c.setLineDash([])
   fill(-43,-138,86,276,grad(0,-140,0,140,'#ce9a59','#efd18b','#daac74'))
   for(let i=0;i<145;i++)fill(r()*82-41,r()*268-134,1,3+r()*7,'#a75f3335')
   for(let k of [-1,1]){
    line(-62,k*95,62,k*95,ivory,3);line(-39,k*122,39,k*122,ivory,3)
    for(let l of [-1,1])line(l*33,k*94,l*33,k*145,ivory,3)
    for(let l=-1;l<2;l++)line(l*5,k*121,l*5+2,k*121-12,'#ffe6ad',3)
   }
   for(let u of [0.47,1.91,3.68,5.62]){
    let x=679*cos(u),y=679*sin(u)
    glow(x,y,287,'#9bdfffaf')
    start(x,y,u+pi/2);fill(-101,-18,202,36,'#153545')
    for(let j=-8;j<=8;j++)for(let k=-1;k<=1;k++)dot(j*11,k*10,4,'#fffce9')
    glow(0,0,159,'#cdfcffea',.45);end()
   }
   end();grit(w,h,19)
  })
 }
 function field(f){
  let t=f-695,u=sat((t+1)/53),p=1-(1-u)**1.54,zoom=1.066-.235*ease(t/19)+.206*sm((t-29)/36)
  let tx=527-105*sm((t-21)/38),ty=958+64*sm((t-21)/38)
  function spot(a){return [90*a+258*a*a, -88-248*a-202*sin(pi*.89*a)]}
  const [x,y]=spot(p), [ex,ey]=spot(1)
  let b=16+22*sin(u*pi)+9*p
  fill(0,0,W,H,'#06142b')
  start(tx,ty,.055-.081*sm(t/54),zoom)
  c.drawImage(pitchView(),-750,-895)
  dot(0,-88,21,'#082e52',6);dot(0,-88,17,'#53caff')
  let pulse=t%23/23
  dot(ex,ey,25+pulse*42,'rgba(255,225,121,'+(.85*(1-pulse))+')',4)
  dot(ex,ey,25,'#ffc837',4);dot(ex,ey,15,navy);dot(ex,ey,9,ivory)
  for(let j=0;j<82;j++){
   let v=p*j/82,w=p*(j+1)/82
   if(j%5!=0)line(...spot(v),...spot(w),'#edb644',6)
   if(j>58)line(...spot(v),...spot(w),'#ffec8b',3)
  }
  let height=sin(u*pi)
  glow(x,-88-316*p,58,'#072715af',.4)
  glow(x,y,b*2.2,'#ffda6787')
  if(f<749)ball(x,y,b,2.1+p*8,.35*sin(u*5),-p*6)
  end()
  fill(0,0,W,567,grad(0,0,0,568,'#02122b','#051a32cc','#0b294500'))
  let w=sm((t-18)/11)
  start(514,353)
  c.translate(0,-55);c.scale(1,max(.01,abs(cos(w*pi))));c.translate(0,55)
  if(w<.5){
   tag('ROHIT SHARMA',0,-95,32,ivory,8)
   word('4 RUNS',0,18,122,gold,670)
  }else{
   tag('THIRD MAN',0,-93,38,gold,8)
   word('Thisara Perera',0,12,90,ivory,830)
  }
  end()
  particles(t/60,41,'#f9ffc7');finish()
 }
 function chance(f){
  if(f<756)field(f)
  else dropShot(f)
  if(f>=749&&f<=755){
   let u=(f-749)/7
   const x=767-235*u*u,y=594+266*u*u
   const rad=27+949*u**3
   start()
   glow(x,y,rad*1.55,'#fff0c69a')
   ball(x,y,rad,10.10+1.15*u,-.34*cos(u*4),-6+u*3)
   end()
  }
 }
 function dropShot(f){
  let t=f-756,move=sm(t/32),drop=sat((t-58)/17),rebound=sat((t-75)/15),fall=drop**2
  let z=sm((t-43)/36)
  stadium(.79+.21*move,.38+.62*sm(t/22))
  fill(0,0,W,570,grad(0,0,0,570,'#020f27d8','#07243d7c','#02142500'))
  let a=sat(t/22),u=1-(1-a)**1.48,x=62+473*u+136*sin(pi*u),y=1128-919*u+594*u*u-22*move
  let b=37+123*u*u+49*move
  let t2=sm((t-58)/18)
  x+=6*sin(move*2)+102*drop+141*rebound
  y+=385*fall-128*sin(pi*rebound)+43*rebound
  b*=1-.62*sm((t-55)/21)-.11*rebound
  const wipe=1-ease(t/10)
  x=mix(x,532,wipe);y=mix(y,860,wipe);b=mix(b,976,wipe)
  let rb=sm((t-62)/11)
  if(rb>0){
   start();c.globalAlpha=rb
   let turf=sprite('catch-grass',1080,800,()=>{
    fill(0,0,1080,800,grad(0,0,0,570,'#14563a','#1f7141','#001512'))
    for(let i=0;i<16200;i++){
     let x=r()*1080,y=r()*796
     line(x,y+14,x-7+r()*13,y-6*r(),r()>.45?'#a2ca5f56':'#07322372',1+r()*2)
    }
   })
   c.drawImage(turf,0,1280-70*rb)
   glow(x,1231+45*rebound,151,'#000e08e0',.21)
   end()
  }
  start();c.lineCap='round';c.globalAlpha=1-sm((t-48)/9)
  for(let j=0;j<45;j++){
   let q=u*j/45,k=u*(j+1)/45,pt=d=>[62+473*d+136*sin(pi*d),1128-919*d+594*d*d]
   line(...pt(q),...pt(k),'#ffba56aa',3+j*.39)
   if(j%3)line(...pt(q),...pt(k),'#ffedb2ae',3)
  }end()
  for(let side of [-1,1]){
   start(side*167*t2,245*t2);hands(side,sm((t-2)/20)+.11*move+.18*sm((t-51)/8)-.20*t2);end()
  }
  glow(x,y,b*1.63,'#e2f8ff72')
  ball(x,y,b,mix(-2.16+2.72*u-.16*move+drop*2.6+rebound*1.4,11.25-T*2,wipe),mix(.82*cos(u*5.7-1.16)-.054*move+sin(drop*T)*.47,.222,wipe),u*6.88+.057*move+z*4.1-3*wipe)
  if(t>=75){
   seed=201;let k=t-75
   start();c.globalAlpha=1-sm(k/15)
   for(let i=0;i<39;i++){let vx=r()*29-14, vy=3+r()*21;line(640+k*vx,1230-k*vy+.98*k*k,642+k*vx,1222-k*vy+.98*k*k,'#b1db61ae',3)}
   end()
  }
  let ad=sm((t-63)/8)
  if(t>=5){
  start(527,451-24*(1-ease((t-5)/7)));shade(18,5,'#040d22');c.globalAlpha=ease((t-4)/7)
  tag('INDIA  v  SRI LANKA',0,-142,35,'#fffdfa',6)
  c.translate(0,-34);c.scale(1,max(.025,abs(cos(ad*pi))));c.translate(0,34)
  if(ad<.5)word('Catch?',0,23,155,gold,834)
  else word('DROPPED',0,22,132,gold,860)
  end()}
  particles((t+2)/30,92,'#e8f9ff');finish()
 }


 function rivet(x,y){
  start(x,y,.45)
  dot(0,1,10,'#050b12')
  dot(0,0,8,grad(-5,-7,4,6,'#ffeca4','#ad7c38','#775225'))
  line(-5.6,0,5.6,0,'#281d11',2.6);end()
 }
 function cabinet(){
  return sprite('flipboard',952,956,(w,h)=>{
   const trim=grad(50,120,760,940,'#694817','#fbe5a9','#9e7135','#e4b974','#86582a')
   plateBox(2,2,w-4,h-4,48,'#020e19')
   plateBox(5,6,w-10,h-13,46,trim,7)
   plateBox(14,14,w-28,h-28,38,grad(0,0,530,h,'#165168','#0b3546','#041e2b','#102c39'))
   for(let i=0;i<92;i++)line(25,30+i*9.8,w-25,30+i*9.8,'#91cec50a',3)
   plateBox(24,24,w-48,h-48,27,'#ffe59f97',2)
   for(let x of [47,905])for(let y of [49,907])rivet(x,y)
   tag('EDEN GARDENS',476,96,31,'#f8d28c',8)
   for(let s of [-1,1]){
    line(476+s*209,83,476+s*347,83,brass,2)
    star(476+s*369,83,5,11,5,brass)
   }
   word('ROHIT SHARMA',476,206,88,ivory,814)
   plateBox(48,250,856,386,25,'#020a10')
   plateBox(48,250,856,386,25,'#478398',3)
   line(65,767,887,767,'#d9ae63',2)
   line(476,794,476,893,'#dfbf79',2)
   grit(w,h,13)
  })
 }
 function leafDigit(s,col){
  return sprite('tile-'+s+col,266,346,()=>{
   plateBox(1,1,264,344,15,grad(0,0,0,347,'#324551','#172631','#0c1724','#22313c'))
   plateBox(1,2,263,342,14,'#658496',2)
   fill(4,169,257,7,'#03060c')
   word(s,133,282,307,col,228,'Arial Black')
   fill(3,3,258,166,grad(0,0,0,171,'#eaf8ff19','#aec5cc04','#060b1014'))
   fill(1,170,264,5,'#050a0d')
   line(3,176,263,176,'#ffffff48',2)
   grit(266,346,9)
  })
 }
 function flipper(x,y,oldval,val,p,tint){
  start(x,y)
  const ot=leafDigit(oldval,ivory),nt=leafDigit(val,tint)
  if(p<=0)c.drawImage(ot,0,0)
  else if(p>=1)c.drawImage(nt,0,0)
  else{
   c.drawImage(nt,0,0,266,173,0,0,266,173)
   c.drawImage(ot,0,173,266,173,0,173,266,173)
   let factor=abs(cos(pi*p)),upper=p<.5
   if(factor>.004){
    start(133,173,0,1+.035*sin(pi*p),factor)
    let yy=upper?-173:0
    c.drawImage(upper?ot:nt,0,upper?0:173,266,173,-133,yy,266,173)
    fill(-132,yy,264,173,'rgba(2,7,12,'+(.73*(1-factor))+')');end()
   }
   if(!upper)fill(1,173+173*factor,264,173*(1-factor),'rgba(3,4,12,'+(.6*(1-factor))+')')
  }
  for(let x of [0,254]){
   plateBox(x,157,12,33,3,grad(x,152,x,190,'#49351b','#ecce86','#6d4f2e','#f3d995'))
  }end()
 }
 function marquee(x,count,label,f,from,side){
  let p=ease((f-from)/8)
  if(!p)return
  start(x+side*(1-p)*73,386-21*(1-p));c.globalAlpha=p
  word(count,-91,2,92,gold,163,'Arial Black')
  word(label,75,-12,46,ivory,163)
  end()
 }
 function innings(f){
  let t=f-949,go=sm((t-46)/44),win=sm((t-97)/9),after=sm((t-106)/62)
  stadium(.52+.43*after,.34+.54*go-.14*win)
  glow(540,530,911,'#14253f86')
  let inx=1-ease((t+1)/12)
  let tilt=-.038+.047*sm(t/54)-.026*go+.029*after
  let bump=t<104?0:exp(-(t-104)/6)*sin((t-104)*.6)
  let z=.907+.066*sm(t/44)-.059*go+.111*win-.067*after+.128*inx+.024*bump
  start(531-23*go+13*win,799+.7*12*bump+67*inx-24*after,tilt-.049*inx,z)
  shade(35,32,'#000d19ed')
  c.drawImage(cabinet(),-476,-478);clean()
  let step=t<45?0:t<73?1:t<95?2:3
  let mark=['100',' 33',' 9 ','264'],names=['100 BALLS','FOURS','SIXES','173 BALLS']
  let st=[-2,45,73,95][step],span=step===0?10:step===3?7:6
  for(let j=0;j<3;j++){
   let delay=(step===0?3:1)*j
   flipper(-412+279*j,-207,(step===0?'   ':mark[step-1])[j],mark[step][j],sat((t-st-delay)/span),step===3?gold:ivory)
  }
  let vy=sm((t-st-1)/span)
  start()
  c.beginPath();c.rect(-436,166,872,111);c.clip()
  if(vy<1&&step>0)tag(names[step-1],0,247+123*vy,54,'#ffda82',7)
  if(vy>0)tag(names[step],0,247-119*(1-vy),54,step===3?ivory:'#ffda82',7)
  end()
  if(t<104){
   start();c.globalAlpha=1-sm((t-95)/8)
   fill(-3,311,6,106,'#0b2633')
   if(t<52){c.globalAlpha=1-sm((t-45)/7);tag('CENTURY',0,390,39,'#ffda82',10)}
   else{c.globalAlpha*=sm((t-52)/6);tag('BOUNDARIES',0,390,39,'#ffda82',10)}
   end()
  }
  marquee(-204,'33','FOURS',f,1050,-1)
  marquee(204,'9','SIXES',f,1053,1)
  let p=sm((t-89)/27)
  for(let side of [-1,1])for(let i=0;i<4;i++){
    let x=side*(215+i*45),y=225
    let on=sm((t-92-i*2)/4)
    dot(x,y,9,'#0c1b20')
    dot(x,y,6, on>.21?'#ffdc86':'#a5936c')
    if(on>.02){start();c.globalAlpha=on;glow(x,y,26,'#ffb038c1');end()}
  }
  end()
  if(win>0){
   start();c.globalAlpha=win*(1-.62*after)
   glow(162,430,440,'#ffbc495e')
   glow(932,915,285,'#ffcd6293',.18)
   seed=14
   for(let j=0;j<118;j++){
    let s=j%2==0?1:-1,ax=r()*224,k=r()*33,vt=r()*17,dt=t-99
    let x=540+s*(542+ax-k*dt*.38),y=1341-vt*dt*2.65+.275*dt*dt
    start(x,y,.16*dt+j,.4+r()*.92)
    fill(-7,-3,14,6,['#edb93c','#fff4cb','#31c2ee'][j%3]);end()
   }
   end()
  }
  function streak(a,b,side,high){
   if(f<a||f>b)return
   let p=(f-a)/(b-a),x=side>0?mix(-141,1235,p):mix(1220,-155,p),y=high-157*sin(pi*p)+97*p
   start(x,y,side>.1?-.08:.08,side,1)
   glow(-168,2,356,'#ffb54c9e',.18)
   for(let i=0;i<9;i++)line(-310-r()*240,26*r()-13,-29,5*r(),i%2?'#f6b453a3':'#fff0be82',2+r()*6)
   end()
   ball(x,y,74+45*p,.2+6*p,.5*cos(7*p),8*p)
  }
  streak(995,1006,1,1192);streak(1022,1034,-1,382)
  particles(t/41,124,'#ffe9a6')
  finish()
 }


 function scorecard(){
  return sprite('score-book',944,1110,(w,h)=>{
   start();c.beginPath();c.roundRect(2,2,940,1105,13);c.clip()
   papertexture(0,0,944,1110)
   for(let y=67;y<1110;y+=31)line(0,y,946,y,'#09517b13',1.7)
   for(let k of [17,27])plateBox(k,k,944-k*2,1110-k*2,5,navy,k==17?5:2)
   fill(32,32,880,222,grad(10,22,861,195,'#153c50','#0d283a','#11374b'))
   for(let x=0;x<59;x++){let a=40+x*15;line(a,39,a-6,245,'#91bbc00f',2)}
   tag('KOLKATA    /    13 NOV 2014',472,105,31,'#ffdb90',5.5)
   word('SCORECARD',472,220,106,cream,784,'Arial Black')
   for(let x of [109,835])star(x,95,5,14,6,'#efb960')
   for(let j=0;j<2;j++){
    let y=468+264*j
    fill(83,y,778,42,'#cfb481')
    fill(83,y,778,6,'#72532a48')
    for(let k=0;k<=24;k++)line(83+k*778/24,y+46,83+k*778/24,y+(k%4?51:58),'#5638268c',2)
   }
   for(let y of [566,842]){
    c.setLineDash([11,10]);line(72,y,872,y,'#704a25a3',2.5);c.setLineDash([])
   }
   line(75,1043,869,1043,navy,2)
   end();grit(w,h,24)
  })
 }
 function overlayStamp(message){
  return sprite('ink-'+message,338,93,(w,h)=>{
   let col='#aa2b1c'
   plateBox(4,5,330,83,6,col,6);plateBox(11,12,316,69,2,col,1.6)
   word(message,169,65,53,col,290,'Arial Black')
   c.globalCompositeOperation='destination-out'
   for(let i=0;i<1750;i++)dot(r()*w,r()*h,r()*1.9,'#000000ba')
   c.globalCompositeOperation='source-over'
  })
 }
 function margin(f){
  let t=f-1411,entry=(1-ease((t+2)/15)),pull=sm((t-53)/43),hold=sm((t-132)/41),exit=sm((t-185)/16)
  let z=.97+.069*(1-pull)+.028*hold-.08*exit
  let rz=-.061+.077*pull-.013*hold+.04*exit
  start(540,960,-.052,1.08+.055*pull)
  c.drawImage(timber(),-750,-1145);end()
  fill(0,0,W,H,grad(0,0,0,1670,'#03122685','#3012071e','#230e0a65'))
  start(706-176*pull,510+128*pull,.259-.13*pull,.87)
  shade(31,20);c.drawImage(paperTicket(),-430,-535);end()
  start(313-47*hold,838,.077-.14*pull,.91)
  shade(21,14);fill(-395,-624,941,1151,'#182937');clean()
  plateBox(-375,-604,906,1110,2,brass,5);end()
  start(502-197*entry+64*exit,742-84*entry+122*exit-26*pull,rz-.19*entry,z*.963)
  shade(46,28,'#0b0814da',4)
  c.drawImage(scorecard(),-472,-555);clean()
  c.translate(-472,-555)
  function row(y,label,num,col,begin,barsize){
   let a=ease((t-begin)/13)
   if(a==0)return
   start(-32*(1-a),y+14*(1-a));c.globalAlpha=a
   word(label,84,10,60,navy,456,'Arial',900,'left')
   c.globalAlpha*=sm((t-begin-5)/7)
   word(num,866,35,145,col,286,'Arial Black',900,'right')
   end()
   let u=ease((t-begin-4)/31)
   let len=u*barsize
   if(len>0){
    fill(83,y+62,len,42,col)
    fill(83,y+64,len,4,'#ffffcd61')
    start()
    c.beginPath();c.rect(83,y+62,len,42);c.clip()
    for(let j=0;j<50;j++)line(80+17*j,y+104,105+17*j,y+63,'#fffcdd20',5)
    end()
    if(u<1)glow(83+len,y+83,28,'#ffe8a98c')
   }
  }
  row(406,'SRI LANKA','251','#9b361f',1,778*251/264)
  if(t<142){
   start(472,942,-.056)
   c.globalAlpha=.51*(1-sm((t-114)/25))
   for(let side of [-1,1]){
    for(let k=0;k<3;k++)line(102*side,13*k-12,(299-k*46)*side,13*k-12,navy,2.8)
    star(326*side,-11,5,11,5,red)
    start(0,0,side*.82)
    plateBox(-6,-105,12,88,5,navy)
    plateBox(-16,-33,32,130,7,navy)
    line(0,-17,0,82,cream,2);end()
   }
   dot(0,49,18,red);line(-10,36,11,62,cream,3)
   end()
  }
  let st=1-ease((t-39)/4)
  if(t>39){
   start(258,317,-.076, .85+st*.41)
   c.globalAlpha=1-st
   c.drawImage(overlayStamp('ALL OUT'),-169,-46);end()
  }
  row(670,'ROHIT SHARMA','264','#074977',72,778)
  const a=83+778*251/264,b=861,mark=sm((t-115)/22),d=sm((t-140)/10)
  if(mark>0){
   start();c.globalAlpha=mark
   c.setLineDash([9,7]);line(a,510,a,815,'#99331391',2.6);c.setLineDash([])
   fill(a,732,b-a,42,'#f6b629')
   line(a,792,a,827,red,4);line(b,792,b,827,red,4);line(a,813,b,813,red,4)
   end()
  }
  if(d>0){
   start(470,945,-.031+.021*d,1+.28*(1-d));c.globalAlpha=d
   fill(-335,-51,690,107,'#eda82c91')
   for(let i=0;i<35;i++)line(-346-r()*14,-50+i*3,337+r()*32,-54+i*3,'#f4af2a66',3)
   word('+13',-133,56,160,red,304,'Arial Black')
   word('RUNS',149,42,89,navy,267,'Arial Black')
   end()
  }
  end()
  start(86-114*pull,1480+177*pull,-.26)
  shade(49,26,'#050913bf');dot(0,0,146,'#311f18');clean()
  ball(0,0,149,1.91+.22*pull,.3,3+pull,true);end()
  glow(106,482,587,'#ffbb5a27')
  particles(t/56,51,'#fae399')
  finish()
 }


 function draw(f){
  seed=127
  c.clearRect(0,0,W,H)
  if(f>=34&&f<79)suspense(f)
  if(f>=247&&f<327)practice(f)
  if(f>=408&&f<497)fees(f)
  if(f>=510&&f<589)ticket(f)
  if(f>=695&&f<848)chance(f)
  if(f>=949&&f<1118)innings(f)
  if(f>=1411&&f<1606)margin(f)
 }
 return draw
}
if(typeof module!=='undefined'&&module.exports)module.exports=setup
else{
 const surface=document.getElementById('graphic')
 const frame=setup(surface,(w,h)=>{let m=document.createElement('canvas');m.width=w;m.height=h;return m},Path2D)
 const seek=time=>frame(Math.floor(time*30000/1001+.00001))
 window.addEventListener('hf-seek',event=>seek(event.detail.time))
 window.__timelines=window.__timelines||{}
 window.__timelines['hitman-four']={duration:()=>57.32393333333333,totalDuration:()=>57.32393333333333,time:t=>seek(t),seek,paused:()=>true}
 seek(0)
}
})()

