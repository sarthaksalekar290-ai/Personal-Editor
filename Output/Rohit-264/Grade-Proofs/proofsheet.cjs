const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('fs');
const names=['01-Daylight','02-Teal-Copper','03-Golden-Hour','04-Blue-Steel','05-Olive-Film','06-Burgundy'];
const colors=[['#5d4939','#c7ab95','#f3ebdd'],['#0f3942','#207f81','#d19368'],['#562513','#c78944','#f3cd93'],['#17263d','#507990','#d6e4ef'],['#283120','#808753','#d7c895'],['#411926','#974754','#e1a28c']];
const file='Rohit-V4-Six-Cinematic-Grades.png';
(async()=>{
const w=648,h=1152,sep=21,pad=30,W=w*3+sep*2+2*pad,H=2*(h+94)+pad*2,canvas=createCanvas(W,H),ctx=canvas.getContext('2d')
ctx.fillStyle='#0d1012';ctx.fillRect(0,0,W,H);ctx.imageSmoothingQuality='high'
const src=await loadImage('V4-103.png');let proof=createCanvas(1080,1920),d=proof.getContext('2d');d.drawImage(src,0,0);let rgb=d.getImageData(0,0,1080,1920).data;
for (let [i,s] of names.entries()) {
 let path=s+'.png',im=await loadImage(path)
 if(im.width!==1080||im.height!==1920)throw Error('size')
 d.drawImage(im,0,0)
 let pixels=d.getImageData(0,0,1080,1920).data,eligible=0,delta=0
 for(let y=1307;y<1397;y++)for(let x=185;x<835;x++){let k=4*(x+1080*y);if(rgb[k]>243&&rgb[k+1]>192){eligible++;delta+=Math.abs(rgb[k]-pixels[k])+Math.abs(rgb[k+1]-pixels[k+1])+Math.abs(rgb[k+2]-pixels[k+2])}}
 console.log(s,'mean bright-caption deviation',(delta/(3*eligible)).toFixed(3))
 let x=pad+(i%3)*(w+sep),y=pad+Math.floor(i/3)*(h+94)
 ctx.drawImage(im,x,y,w,h)
 ctx.font='bold 32px "Segoe UI"';ctx.fillStyle='#efc96c';ctx.fillText(s.slice(0,2),x+3,y+h+54);
 ctx.fillStyle='#efece6';ctx.fillText(s.slice(3).replaceAll('-',' '),x+78,y+h+54)
 for(let c=0;c<3;c++){ctx.fillStyle=colors[i][c];ctx.fillRect(x+w-108+36*c,y+h+29,32,24)}
}
fs.writeFileSync(file,canvas.toBuffer('image/png'));console.log(W,H)
})().catch(e=>{console.error(e);process.exitCode=1})

