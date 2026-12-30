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

