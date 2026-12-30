const {createCanvas,Path2D,GlobalFonts}=require('@napi-rs/canvas'),fs=require('fs'),path=require('path')
const can=createCanvas(1080,1920)
const render=require('./motion.js')(can,createCanvas,Path2D)
const args=process.argv.slice(2).map(Number)
if(args[0]<0){
 for(let i=-args[0];i<args[1];i++){
  render(i)
  let dat=can.data(),p=0
  while(p<dat.length)p+=fs.writeSync(1,dat,p,dat.length-p)
 }
}else{
 let t=performance.now(),w=args.length>4?254:335,h=Math.round(w*1920/1080),n=args.length>4?4:args.length
 let sheet=createCanvas(n*w,Math.ceil(args.length/n)*(h+22)),ct=sheet.getContext('2d')
 ct.imageSmoothingQuality='high'
 for(let [i,f] of args.entries()){
  render(f);let x=i%n*w,y=Math.floor(i/n)*(h+22)
  ct.drawImage(can,x,y,w,h);ct.fillStyle='#161b22';ct.fillRect(x,y+h,w,22);ct.fillStyle='white';ct.font='15px Arial';ct.fillText(String(f),x+6,y+h+17)
 }
 fs.writeFileSync(path.join(__dirname,'check'+args[0]+'.jpg'),sheet.toBuffer('image/jpeg',96))
 console.log('seconds',(performance.now()-t)*.001)
}
