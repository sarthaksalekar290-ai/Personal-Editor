const {createCanvas}=require('@napi-rs/canvas'),fs=require('fs'),path=require('path')
const root=path.resolve(__dirname,'../../../Review15/V2/ghat')
fs.mkdirSync(root,{recursive:true})
const can=createCanvas(1080,1920),draw=require('./ghat.js')(can,createCanvas)
const frames=process.argv.includes('test')?[0,6,12,19,24,32,41,51,58]:Array.from({length:59},(_,i)=>i)
for(const j of frames){draw(j/30);fs.writeFileSync(path.join(root,String(j).padStart(3,'0')+'.png'),can.toBuffer('image/png'))}
console.log(frames.length,'frames, ready')
