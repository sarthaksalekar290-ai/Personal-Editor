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

