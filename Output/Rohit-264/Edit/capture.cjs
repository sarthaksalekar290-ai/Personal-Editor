const {createCanvas, GlobalFonts}=require('@napi-rs/canvas'),fs=require('fs'),path=require('path'),cp=require('child_process')
const dir=path.join(__dirname,'../../../RohitWork')
const cv=createCanvas(1080,1920),render=require('./eden.js')(cv,createCanvas)
const ranges=[[34,79],[247,327],[408,497],[510,589],[695,848],[949,1118],[1411,1606]]
const ids=process.argv.slice(2).map(Number)
if(ids.length&&!ids.includes(NaN)){
for(let f of ids){render(f*1001/30000);fs.writeFileSync(path.join(dir,f+'.jpg'),cv.toBuffer('image/jpeg',96))}
}else{
for(const [a,b] of ranges) {
 for(let i=a;i<b;i++){
  render(i*1001/30000)
  let x=cv.data(),k=0
  while(k<x.length)k+=fs.writeSync(1,x,k,x.length-k)
 }
 console.error(a,b)
}
}
