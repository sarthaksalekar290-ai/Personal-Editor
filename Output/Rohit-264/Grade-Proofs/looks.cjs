// Rec.709 display-referred grade. RGB in 8-bit display units, evaluated over a 3D lattice.
const fs=require('fs');
const mix=(a,b,t)=>a+(b-a)*t, clamp=x=>Math.min(1,Math.max(0,x)),s=(a,b,t)=>{let z=clamp((t-a)/(b-a));return z*z*(3-2*z)};
const looks=[
 ['01-Daylight',[5,17,47,88,133,170,205,234,250],[4,6,9],[-1,2,4],[2,1,-1],.96,[145,135,118],[.87,1.0,.99],[.83,.82,.98],1.04],
 ['02-Teal-Copper',[2,10,33,75,117,154,198,235,249],[2,9,13],[-14,5,7],[11,4,-6],1.09,[26,97,101],[.44,.84,1],[.77,.8,.91],.93],
 ['03-Golden-Hour',[7,17,45,84,128,163,203,231,249],[13,8,7],[11,1,-7],[16,6,-11],1.04,[181,123,62],[1,.68,.63],[1.11,.82,.64],1.08],
 ['04-Blue-Steel',[1,10,35,75,116,157,198,232,250],[4,8,14],[-10,2,13],[-2,3,9],.91,[73,95,113],[.73,.85,1.2],[.70,.78,1.06],.90],
 ['05-Olive-Film',[13,25,51,88,126,164,201,226,244],[14,17,12],[1,3,-4],[10,6,-6],.89,[91,103,67],[.88,.97,.83],[.78,.91,.74],.92],
 ['06-Burgundy',[4,12,34,71,110,152,197,232,248],[11,5,13],[10,-3,4],[13,2,4],.98,[125,65,79],[1.02,.68,.89],[1.05,.76,1.12],.86]
]
function curve(x,y){
 let a=[0,16,40,72,108,142,180,220,255],i=1;while(x>a[i]&&i<8)i++
 const slope=k=>k===0?(y[1]-y[0])/16:k===8?(y[8]-y[7])/35:(y[k+1]-y[k-1])/(a[k+1]-a[k-1])
 let dx=a[i]-a[i-1],t=clamp((x-a[i-1])/dx),p=t*t*(3-2*t)
 return mix(y[i-1],y[i],p)+dx*t*(1-t)*((1-t)*slope(i-1)-t*slope(i))
}
function grade(x,opt,env){
 const [nm,tone,bl,sh,hi,sat,target,low,redmix,lumwall]=opt,id=+nm.slice(0,2)
 let [r,g,b]=x,Y=.2126*r+.7152*g+.0722*b,yl=curve(Y,tone),ch=Math.max(...x)-Math.min(...x)
 let yellow=s(0.20,.52,(g-b)/(Math.abs(r-b)+3))*s(9,43,r-b)*s(12,55,Y)
 let warm=s(4,44,r-b)*s(4,31,r-g)*s(7,65,Y)
 let blue=s(3,40,Math.max(b,g)-r)
 let skin=warm*(1-s(.35,.68,(g-b)/Math.max(8,r-b)))
 let fade=s(2,72,Y)*(1-s(180,252,Y)),white=(1-s(12,49,ch))*s(40,114,Y)
 let hair=s(2,38,Y)
 let yy=yl+white*7-skin*3
 let value=x.map((v,i)=>{
   let split=sh[i]*(1-s(36,166,Y))+hi[i]*s(64,188,Y)
   let delta=(v-Y)*sat*(1-.58*blue)*(1-.34*white)*(1-.033*skin)
   let fg=yy+delta+(bl[i]-tone[0])*(1-hair)+split*s(0,34,Y)
   fg+=white*[-3,0,4][i]
   fg+=skin*([[0,0,1],[1,1.5,-1],[0,0,1],[2,1,0],[1,0,-1],[1,0,0]][id-1][i]-split*.65)
   let rosy=s(3,17,r-g)*s(-11,6,b-g)*s(28,70,Y)*(1-s(130,160,Y))
   fg+=rosy*([9,1,-7][i]-split*.55)
   let cool=s(0,13,b-r)*s(46,104,Y)*(1-s(18,43,ch))
   fg+=cool*[7,1,-7][i]
   if(env){
    let weight=s(3,24,Y)*s(1,16,r-b)*s(.075,.32,(g-b)/(Math.abs(r-b)+2))*(1-s(190,242,Y))
    let ywall=curve(Y,[0,12,39,74,108,142,176,211,247])
    let yc=.2126*target[0]+.7152*target[1]+.0722*target[2]
    let mult=[1,.83,1,.87,.95,.84][id-1]
    let y2=yc+(ywall-124)*mult-5
    let wa=y2+(target[i]-yc)*(.68+.32*s(48,126,Y))
    wa=wa*.96+(.04*v)
    let rr=s(8,29,r-g)*s(0,18,r-b)*(1-s(42,104,Y))
    let sky=yy*lumwall+(v-Y)*.56*redmix[i]+(1-hair)*(bl[i]-tone[0])+sh[i]*.72*hair
    let redwall=Y*lumwall*1.02+redmix[i]*(v-Y)*.84+sh[i]*.75+([5,2,0,4,3,5][id-1])
    let bg=mix(sky,redwall,rr)
    let screen=s(16,48,Y)*s(4,23,g-r)
    bg=mix(bg,.77*Y+.22*(v-Y)+sh[i]*.53,screen)
    bg=mix(bg,wa,weight)
    fg=mix(fg,bg,(1-.79*white)*s(4,22,Y))
   }
   return fg<5?Math.max(1,5*Math.exp((fg-5)/6)):fg>236?236+18*(1-Math.exp((236-fg)/19)):fg
 })
 return value
}
const n=49
for(let opt of looks){
 let a=['LUT_3D_SIZE '+n],b=['LUT_3D_SIZE '+n]
 for(let k=0;k<n;k++)for(let j=0;j<n;j++)for(let i=0;i<n;i++){
  const x=[i*255/(n-1),j*255/(n-1),k*255/(n-1)]
  for(let id=0;id<2;id++)(id===0?a:b).push(grade(x,opt,id).map(q=>(q/255).toFixed(6)).join(' '))
 }
 let no=opt[0].slice(0,2)
 fs.writeFileSync(no+'-face.cube',a.join('\n')+'\n')
 fs.writeFileSync(no+'-room.cube',b.join('\n')+'\n')
}

