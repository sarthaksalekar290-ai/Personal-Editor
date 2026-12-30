/* Original paper theatre. HyperFrames hf-seek composition and local offline renderer use this same drawing function. */
(function(host){
 const TAU=Math.PI*2, PI=Math.PI, {sin,cos,pow,abs,sqrt}=Math, W=1080,H=1920;
 const clamp=x=>Math.max(0,Math.min(1,x)), S=t=>clamp(t)**2*(3-2*clamp(t)),out=t=>1-(1-clamp(t))**4;
 function rand(n){let a=sin(n*32.154+13.733)*37212.991;return a-Math.floor(a)}
 function make(canvas,create){
 let c=canvas.getContext('2d')
 const P=(points,col,line,width=1)=>{
   c.beginPath();points.forEach(([x,y],j)=>j?c.lineTo(x,y):c.moveTo(x,y));if(col){c.closePath();c.fillStyle=col;c.fill()}
   if(line){c.strokeStyle=line;c.lineWidth=width;c.stroke()}
 };
 function shape(s,col,line,w=1){let p=new host.Path2D(s);if(col){c.fillStyle=col;c.fill(p)}if(line){c.strokeStyle=line;c.lineWidth=w;c.stroke(p)}}
 function line(x1,y1,x2,y2,stroke,width=1){P([[x1,y1],[x2,y2]],null,stroke,width)}
 function rect(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
 function dot(x,y,rx,ry,col,border,th=1){c.beginPath();c.ellipse(x,y,rx,ry,0,0,TAU);if(col){c.fillStyle=col;c.fill()}if(border){c.strokeStyle=border;c.lineWidth=th;c.stroke()}}
 function stops(g,arr){arr.forEach((v,i)=>g.addColorStop(i/(arr.length-1),v));return g}
 function grad(y,h,...a){return stops(c.createLinearGradient(0,y,0,y+h),a)}
 function halo(x,y,r,cols,ratio=1){c.save();c.translate(x,y);c.scale(1,ratio);let g=stops(c.createRadialGradient(0,0,0,0,0,r),cols);rect(-r,-r,r*2,r*2,g);c.restore()}
 function bloom(x,y,r,a=1,ratio=1){c.save();c.globalCompositeOperation='screen';c.globalAlpha*=a;halo(x,y,r,['#ffce43ed','#ff79045b','#f4471019','#ff481000'],ratio);c.restore()}
 function layer(w,h,fn){let can=create(w,h),prev=c;c=can.getContext('2d');fn();c=prev;return can}
 function arch(x,y,w,h,col,rim){
  c.save();c.translate(x,y);c.scale(w/60,h/85);
  shape('M-30 0 L-30 -49 Q-28 -64 -17 -69 Q-12 -70 0 -85 Q11 -71 17 -69 Q29 -62 30 -49 L30 0 Z',col,rim,2.5);c.restore()
 }
 function shrine(x,y,s,seed,wall,shadow,light,tower=true){
  c.save();c.translate(x,y);c.scale(s,s);
  rect(-66,-108,132,108,wall);rect(28,-108,38,108,shadow);
  for(let i=-2;i<=2;i++){
   let k=seed*821+i*7;
   arch(i*25,-7,19,66,shadow,light);
   if(rand(k)>.35){arch(i*25,-10,11,56,rand(k+9)>.5?'#f49b40':'#b35426');line(i*25,-9,i*25,-61,wall,1.8)}
   rect(i*25-11,-86,21,4,light)
  }
  for(let i=0;i<4;i++)rect(-65-i*3,-93-i*6,130+i*6,6,i%2?shadow:light)
  if(tower){
   for(let i=0;i<15;i++){
    const b=53*(1-(i/15)**1.42)+3,h=-117-i*11
    rect(-b,h-10,b*2,11,wall);rect(b*.23,h-10,b*.77,11,shadow)
    for(let j=-2;j<=2;j++)rect(j*.34*b-2,h-9,5,8,j<0?light:wall)
    P([[-b-4,h-1],[-b,h-8],[b,h-8],[b+4,h-1]],null,light,1.8)
   }
   for(let j of [-1,1]){
    c.save();c.translate(j*52,-118);c.scale(.75,.81);P([[-25,0],[-13,-48],[0,-79],[13,-48],[25,0]],wall,light,2)
    for(let k=0;k<5;k++)line(-24+k*4,-k*13,24-k*4,-k*13,light,2);c.restore()
   }
  }else{
   let col=grad(-185,78,light,wall,shadow)
   shape('M-67 -115 C-73 -156 -28 -165 0 -199 C27 -165 72 -156 67 -115 Z',col,light,2)
   for(let k=-2;k<=2;k++)shape('M0 -198 Q'+k*33+' -161 '+k*24+' -117',null,light,1.5)
  }
  let apex=tower?-282:-197
  rect(-2,apex-73,4,81,light);dot(0,apex,10,7,light)
  for(let j=0;j<3;j++)dot(0,apex-10-j*6,8-j*2,4,light)
  P([[2,apex-72],[26,apex-64],[50,apex-68],[38,apex-57],[57,apex-48],[33,apex-50],[16,apex-46],[2,apex-50]],'#de5b24')
  c.restore()
 }
 const sky=layer(1600,1500,()=>{
  rect(0,0,1600,1500,grad(0,1300,'#071729','#11334c','#634357','#e47c43','#efae55'))
  halo(815,563,709,['#ffe39f99','#ffb74042','#ff996011','#ff780000'])
  for(let i=0;i<290;i++){let x=rand(i)*1600,y=rand(i+75)*695;dot(x,y,rand(322+i)*1.9+.4,1.2,'#ffe2a279')}
  bloom(811,548,502,.77)
  const lunar=grad(358,395,'#fff3ad','#ffdb78','#f89e3c')
  dot(811,548,188,188,lunar)
  for(let r of [200,207])dot(811,548,r,r,null,'#ffc76870',1.6)
  for(let k=0;k<108;k++){
   let a=TAU*k/108
   line(811+213*cos(a),548+213*sin(a),811+(k%3?218:225)*cos(a),548+(k%3?218:225)*sin(a),'#ffcb6c99',1.8)
  }
  for(let i=0;i<31;i++){
   let u=rand(899+i)*1600,v=rand(505+i)*456+392
   dot(u,v,rand(i+44)*285+88,rand(319+i)*8+1,'#ffc6a020')
  }
  for(let i=0;i<27;i++)shrine(i*62,868,rand(81+i)*.74+.26,i,'#794048','#713a43','#b45d44',i%3===1)
 })
 const middle=layer(1600,1200,()=>{
  for(let j=0;j<25;j++){
   let h=60+rand(84+j)*97
   rect(68*j,817-h,70,h+67,'#50263a')
   for(let i=0;i<3;i++)arch(j*68+i*19+12,799-h*.43,12,20,'#c76940')
  }
  for(let [x,s,d] of [[152,1.12,1],[291,.79,0],[433,1.19,1],[527,.79,0],[1039,.74,0],[1187,1.19,0],[1290,1.02,1],[1460,1.64,1]])shrine(x,844,s,x,'#5a2830','#3b2032','#cc7341',d)
  for(let [x,s,d] of [[620,.94,1],[978,1.08,1],[715,1.13,0],[883,1.13,0],[800,1.37,1]])shrine(x,808,s,x,'#652829','#391627','#f09e48',d)
  rect(0,820,1600,191,'#431d2b')
  for(let j=0;j<29;j++){
   let u=58*j;arch(u,911,49,84,'#261d30','#be6436');arch(u,909,33,72,j%3?'#eb8b39':'#733439')
   line(u,909,u,854,'#491f2b',2);line(u-15,878,u+15,878,'#491f2b',2)
   line(u-24,915,u-24,825,'#e48940',3)
  }
  for(let i=0;i<5;i++)rect(0,796+6*i,1600,6,['#a05331','#f4ad55','#51252f','#a4452e','#fcad53'][i])
  for(let i=0;i<140;i++)dot(i*12,796,3.8,4.4,'#ffd776')
  rect(0,914,1600,90,'#391b2e')
  for(let j=0;j<4;j++){rect(0,914+j*22,1600,5,'#ce6d36');rect(0,919+j*22,1600,5,'#7d3728')}
  for(let j=-5;j<=5;j++){
   let a=800+j*172
   P([[a-34,891],[a+35,891],[a+58,1000],[a-59,1000]],'#5d292e')
   for(let k=0;k<8;k++)rect(a-35-k*3,893+k*14,70+6*k,5,'#b45731')
  }
  for(let j=0;j<4;j++){
   for(let x=4;x<1610;x+=19)dot(x+j*14,911+j*22,4,2.2,'#ffe16a')
  }
  for(let x=0;x<1600;x+=10)dot(x,829+23*Math.sin(PI*(x%173)/173),5,6,'#c14d1b')
 })
 function flame(x,y,s,t,seed=0){
  if(s<=0)return
  c.save();c.translate(x,y);c.scale(s,s)
  let z=sin(t*10+seed),k=sin(t*6.1+seed*.54),l=(5*z+8*k)
  c.transform(1,0,l*.002,1+.048*z,0,0)
  bloom(0,-72,239,.91);bloom(0,-68,92,1,.95)
  shape('M0 1 C-61 -9 -21 -78 '+(l+13)+' -157 C5 -85 73 -12 0 1Z',grad(-153,157,'#fff49b','#fff6b9','#ffb52e','#fd4c0b'))
  shape('M0 0 Q-33 -8 5 -110 C2 -62 42 -15 0 0Z',grad(-95,95,'#ffffff','#fffad2','#ffee64','#f0691c'))
  dot(0,-3,6,5,'#ffcf65');c.restore()
 }
 function lamp(x,y,s,t,burn,detail){
  c.save();c.translate(x,y);c.scale(s,s)
  let y0=-38
  dot(0,85,163,14,'#130d19a0')
  dot(0,76,69,14,'#782e19','#ff9a36',3)
  shape('M-182 -28 Q-148 77 -17 79 Q134 88 180 -29 Q50 40 -182 -28Z',grad(-27,113,'#ff9742','#bc431c','#852818','#36111c'),'#ec7023',4)
  if(detail){
   for(let j=-6;j<=6;j++){
    let k=j/6;c.save();c.translate(143*k,31-33*k*k);c.rotate(-k*.51);c.scale(1-.29*abs(k),1-.12*abs(k))
    shape('M0 22 Q-17 5 0 -12 Q17 5 0 22 Z','#802416','#ffb337',2.6)
    dot(0,3,3,4,'#ffe07b');dot(11,-6,2,2,'#ffa62e');c.restore()
   }
   shape('M-155 -10 Q-9 51 156 -10',null,'#ffcf5c',3)
   shape('M-135 20 Q-12 104 135 19',null,'#efa03a',2)
  }
  dot(0,-31,182,37,'#ffd174','#ff9b35',3)
  dot(0,-31,172,32,grad(-60,60,'#7c2014','#40151b','#ca4c16'))
  dot(0,-28,149,24,grad(-52,45,'#591812','#933112','#f7891e'))
  dot(-24,-30,61,9,'#fdb34a9f')
  shape('M-9 -26 Q0 -27 0 -58',null,'#44201d',8)
  if(burn>.001){bloom(0,-36,161,burn*.72,.45);shape('M-7 -27 Q0 -30 0 -58',null,'#85220d',5);flame(0,-55,burn,t,x)}
  c.restore()
 }
 const foliage=layer(1200,730,()=>{
  for(let k=0;k<7;k++){
   let a=-148+k*220
   for(let j=0;j<=57;j++){
    let x=a+5*j,y=-33+(k%2?243:172)*Math.sin(PI*j/57)
    dot(x,y,8,10,'#86250f')
    for(let q=0;q<4;q++)dot(x+rand(x+q)*14-7,y+rand(x-q)*15-8,6.7,6.1,rand(j+q)>.56?'#fb9b24':'#ca490c')
   }
  }
  for(let [x,y] of [[66,324],[1119,303],[1198,172],[3,137]]){
   line(x,0,x,y,'#6c2b1c',3)
   for(let i=0;i<7;i++)dot(x,y-23*i,7,9,'#bd6323')
   shape('M'+x+' '+y+' q-22 8 -26 54 l-9 7 h70 l-10 -7 q-4 -46 -25 -54Z',grad(y,65,'#975024','#fe9c28','#5b221a'))
   dot(x,y+68,6,8,'#fab142')
  }
 })
 function render(t){
  let f=30*t,cam=S((f-1)/49),push=out((f-1)/38),dist=1+.30*cam;
  c.save();c.fillStyle='#101c2c';c.fillRect(0,0,W,H)
  c.translate(540,910);c.rotate(-.034*(1-push));c.translate(-540,-910)
  let horizon=971-195*cam;let shift=(1-cam)*89-19
  c.save();c.translate(540+shift*.36,horizon);c.scale(1.02+cam*.055,1.02+cam*.055);c.drawImage(sky,-800,-1000);c.restore()
  c.save();c.translate(540+shift,horizon);c.scale(dist,dist);c.drawImage(middle,-800,-1000)
  for(let i=-17;i<=17;i++){
   let q=S((f-abs(i)*.85)/6);if(q<.01)continue
   let x=i*47
   bloom(x,-88,50,q);flame(x,-84,q*.112,t,i)
   bloom(x-18,-25,41,q);flame(x-18,-20,q*.087,t,i*3)
  }
  c.restore()
  let water=grad(horizon,1920-horizon,'#82312a','#23233b','#0c2636','#101c2a','#070e18')
  rect(-70,horizon,1220,1300,water)
  halo(540,horizon+12,490,['#f49545af','#f0772a40','#de533400'],1.3)
  for(let i=0;i<1190;i++){
   let r=rand(i+.19),yy=pow(r,1.7)*1080,xx=rand(i+768)*1216-65
   let x=xx+sin(t*2.6+yy*.036)*14+shift*.45, y=horizon+yy+sin(t*4+i)*2.1
   let q=(.2+r*1.2),len=(3+rand(i+.71)*51)*q
   let hot=abs(x-530-shift*.5)<.4*yy+rand(i+108)*81
   c.globalAlpha=(.14+rand(3*i+.6)*.61)*(1-.82*r)
   dot(x,y,len,.6+2.1*r,hot?(i%3?'#ffad4a':'#ffdf86'):(i%4?'#162e43':'#d86932'))
  }
  c.globalAlpha=1
  function boat(x,y,k,turn,lag,z){
   let dx=540+(x-540)*dist+shift*1.5+(z?10:5)*sin(1.7*t+turn)
   let dy=horizon+y+(z?2:5)*sin(t*2.9+turn)
   let a=S((f-lag)/6)
   if(a>0){
    bloom(dx,dy+120*k,k*80,a*.6,2.35)
    for(let j=0;j<54;j++){
     c.globalAlpha=a*rand(j+.1)*.66*(1-j/55)
     dot(dx+k*(10*sin(t*3+j*.3)+9*cos(t+j)),dy+(103+4.3*j)*k,(28+22*sin(t*5+j*1.9))*k,1.9*k,j%3?'#fdb540':'#fff9a1')
    }
    c.globalAlpha=1
   }
   c.save();c.translate(dx,dy);c.rotate(turn*.01+.018*sin(t*2+turn))
   lamp(0,0,k,t+.53*turn,a,z);c.restore()
  }
  for(let j=0;j<4;j++)for(let k=-5;k<=5;k++){
   let x=498+k*(148+52*j)+(j%2?77:0)
   if(j>=2&&abs(x-540)<285)continue
   boat(x,57+61*j+sin(k*.8)*19,.133+j*.075,4*k+j,3+abs(k)*1.6+j*3,false)
  }
  boat(135,286+cam*28,.59+.12*cam,-2,13,false)
  boat(938,283+cam*26,.54+.13*cam,1,16,false)
  let near=1.07+1.00*cam
  boat(545,254+19*cam,near,0,20,true)
  for(let j=0;j<45;j++){
   let x=rand(j+.32)*1130-25+21*sin(t*1.7+j),y=rand(j+.59)*1180+321-69*t
   let a=rand(j+.215)*2.2
   bloom(x,y,7*a,.29);dot(x,y,1.2*a,1.7*a,'#ffdc7599')
  }
  c.drawImage(foliage,-67+shift*.58,-258*cam-4*push)
  c.restore()
  rect(0,1210,1080,710,grad(1210,710,'#07101d00','#0a111d68','#06101cc4','#040c14'))
  c.save();c.globalCompositeOperation='multiply'
  halo(540,908,988,['#ffffff','#fffefa','#f8ede8','#9a8a8c'],1.53);c.restore()
 }
 return render
 }
 if(typeof module!=='undefined')module.exports=make
 else{
  const draw=make(document.getElementById('ghat-canvas'),(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a})
  window.addEventListener('hf-seek',e=>draw(e.detail.time));draw(0)
 }
})(typeof window==='undefined'?require('@napi-rs/canvas'):window)

