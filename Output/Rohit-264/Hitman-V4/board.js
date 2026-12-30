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

