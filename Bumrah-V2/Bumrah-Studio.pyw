#! python3.11
"""Bumrah — two-angle portrait edit and review. Local media only."""
import os,sys,time,threading,queue,traceback,importlib,csv
from pathlib import Path
sys.dont_write_bytecode=True
import tkinter as tk
from tkinter import ttk
here=Path(__file__).resolve().parent
review=here/'Review-V5'
review.mkdir(exist_ok=True)
root=here.parent
project=root/'Output'/'Rohit-264'/'Hitman-V4'
hitman=project/'How-he-Became-Hitman-of-Cricket-V4.mp4'
raw=root/'Raw Footage'/'Bumrah Video.mov'
prior=here/'Bumrah-Yorker-V4.mp4'
win=tk.Tk()
win.title('Bumrah   |   Portrait edit   •   05')
win.configure(bg='#10151b')
win.geometry('770x635')
win.minsize(730,550)
q=queue.Queue()
ink='#fffaf2'
gold='#ffda63'
def label(master,s,size,c=ink):
    return tk.Label(master,text=s,bg='#10151b',fg=c,font=('Segoe UI',size,'bold'),justify='left')
label(win,'BUMRAH     /     THE YORKER                                   05',17,gold).pack(anchor='w',padx=22,pady=(15,0))
label(win,'1080 × 1920     •     29.97 fps     •     Original angles and sound recording',10).pack(anchor='w',padx=22,pady=(0,6))
body=tk.Frame(win,bg='#10151b')
body.pack(fill='both',expand=True,padx=20)
monitor=tk.Label(body,bg='#080b0f',fg=gold,font=('Segoe UI',12,'bold'),text='HITMAN   /   BUMRAH',justify='center')
monitor.pack(side='left',fill='both',expand=True)
right=tk.Frame(body,bg='#10151b',width=223)
right.pack(side='right',fill='y',padx=(15,0))
right.pack_propagate(False)
label(right,'TIMELINE',11,gold).pack(anchor='w',pady=6)
for s in ['01   Hook & question','02   Childhood','03   Bowling at home','04   Wall and floor','05   World Cup figures','06   Closing thought']:
    label(right,s,10).pack(anchor='w',pady=2)
label(right,'PREVIEW FRAME',10,gold).pack(anchor='w',pady=(14,4))
num=tk.StringVar(value='31')
tk.Spinbox(right,from_=0,to=1789,textvariable=num,font=('Segoe UI',12),width=13).pack(anchor='w')
state=label(win,'Ready   /   Local project',10)
state.pack(anchor='w',padx=22,pady=(8,3))
bar=ttk.Progressbar(win,maximum=100)
bar.pack(fill='x',padx=22,pady=(1,14))
def say(txt,p=None,picture=None):
    q.put((txt,p,picture))
    (review/'State.txt').write_text(txt,encoding='utf8')
def sheet(frames,cols,w=150):
    from PIL import Image, ImageDraw, ImageFont
    h=round(w*16/9)
    out=Image.new('RGB',(w*cols,((len(frames)+cols-1)//cols)*(h+23)),'#10151b')
    f=ImageFont.truetype('segoeuib.ttf',13)
    for j,(key,im) in enumerate(frames):
        x=(j%cols)*w;y=(j//cols)*(h+23)
        out.paste(Image.fromarray(im[:,:,::-1]).resize((w,h),Image.Resampling.LANCZOS),(x,y))
        ImageDraw.Draw(out).text((x+4,y+h+1),str(key),font=f,fill=gold)
    return out
def scan():
    import cv2 as cv,numpy as np
    cv.setNumThreads(3)
    from PIL import Image, ImageDraw, ImageFont
    peaks=[]
    for j,(name,path,count,frames) in enumerate([
        ('Hitman',hitman,1718,[0,6,16,21,26,32,86,106,121,142,165,193,221,407,524,659,681,879,911,931,1158,1200,1306,1391,1636,1703]),
        ('Bumrah',raw,1790,[0,14,29,45,72,96,105,106,142,241,268,272,294,351,443,444,499,595,605,620,675,733,779,827,892,976,1031,1161,1229,1282,1373,1397,1430,1489,1628,1660,1725,1782]),
        ('V4',prior,1790,[149,150,151,152,153,180,183,232,233,234,235,524,525,594,595,1044,1045,1046,1160,1161,1308,1309,1372,1373,1497,1498,1627,1628])]):
        cap=cv.VideoCapture(str(path))
        if not cap.isOpened():raise ValueError('Missing video '+str(path))
        last=None;shots=[];hits=[]
        with (review/(name+'-scan.csv')).open('w',newline='') as out:
            notes=csv.writer(out)
            notes.writerow(['frame','cut delta','median interframe travel px','zoom factor','white type','gold type','top type'])
            for n in range(count):
                ok,p=cap.read()
                if not ok:raise ValueError(name+' frame '+str(n))
                if p.shape[1]==1920:p=p[:,658:1262]
                small=cv.resize(p,(144,256),interpolation=cv.INTER_AREA)
                gray=cv.cvtColor(small,cv.COLOR_BGR2GRAY)
                change=motion=0.;scale=1.
                if last is not None:
                    change=float(cv.absdiff(last[:150],gray[:150]).mean())
                    hits.append((round(change,1),n))
                    if name=='Hitman':
                        pts=cv.goodFeaturesToTrack(last[34:157],65,.018,7)
                        if pts is not None and len(pts)>5:
                            pts[:,0,1]+=34
                            pts2,v,_=cv.calcOpticalFlowPyrLK(last,gray,pts,None,winSize=(13,13),maxLevel=2)
                            good=v[:,0]>0
                            if good.sum()>=5:
                                a,b=pts[good,0],pts2[good,0]
                                motion=float(np.median(np.linalg.norm(a-b,axis=1))*7.5)
                                m,_=cv.estimateAffinePartial2D(a,b,ransacReprojThreshold=1.9)
                                if m is not None:scale=float(np.linalg.norm(m[0,:2]))
                last=gray
                mask=cv.inRange(small,(0,157,217),(145,255,255))
                wh=cv.inRange(small,(195,202,212),(255,255,255))
                notes.writerow([n,round(change,2),round(motion,2),round(scale,6),cv.countNonZero(wh[150:212]),cv.countNonZero(mask[150:212]),cv.countNonZero(mask[:50])])
                if n in frames:
                    shots.append((name+'  '+str(n),cv.resize(p,(234,416),interpolation=cv.INTER_AREA)))
                if n%125==0:
                    say('%s    /    Analysing frame %d of %d'%(name,n,count),100*(j+n/count)/3, sheet(shots[-2:],2,238) if len(shots)>1 else None)
        if cap.grab():raise ValueError('Unexpected extra picture in '+name)
        cap.release()
        sheet(shots,7,151).save(review/(name+'.jpg'),quality=95)
        peaks.append(name+'  '+', '.join('%d (%d)'%(n,d) for d,n in sorted(sorted(hits,reverse=True)[:19],key=lambda t:t[1])))
    import textwrap
    note=Image.new('RGB',(1050,410),'#10151b')
    ImageDraw.Draw(note).multiline_text((12,10),'\n\n'.join('\n'.join(textwrap.wrap(t,100)) for t in peaks),font=ImageFont.truetype('segoeuib.ttf',18),fill=ink,spacing=6)
    note.save(review/'Change.png')
    say('Comparison ready    /    1,718 + 1,790 + 1,790 frames',100,Image.open(review/'Hitman.jpg'))
def worker(action,n):
    try:
        if action==0:scan()
        else:
            import portrait_v5 as movie
            importlib.reload(movie)
            if action==1:movie.preview(n,say)
            elif action==2:movie.export(say)
    except Exception:
        err=traceback.format_exc()
        (review/'Diagnostic.txt').write_text(err,encoding='utf8')
        msg=err.strip().splitlines()[-1]
        try:
            from PIL import Image,ImageDraw,ImageFont
            im=Image.new('RGB',(1240,680),'#10151b')
            ImageDraw.Draw(im).multiline_text((16,12),err[-1950:],font=ImageFont.truetype('consola.ttf',16),fill=ink,spacing=6)
            im.save(review/'Diagnostic.png')
            say(msg[:96],0,im)
        except Exception:say(msg[:96],0)
    finally:q.put((None,None,None))
busy=False
def start(a):
    global busy
    if busy:return
    n=max(0,min(1789,int(num.get())))
    busy=True
    for b in buttons:b.configure(state='disabled')
    state.config(text='Opening local media…')
    threading.Thread(target=worker,args=(a,n),daemon=True).start()
def update():
    global busy
    while not q.empty():
        txt,p,pic=q.get()
        if txt is None:
            busy=False
            for b in buttons:b.configure(state='normal')
            continue
        state.config(text=txt.replace('\n','  •  ')[:100])
        if p is not None:bar['value']=p
        if pic is not None:
            from PIL import Image, ImageTk
            pic=pic.copy()
            pic.thumbnail((max(200,monitor.winfo_width()-5),max(300,monitor.winfo_height()-5)),Image.Resampling.LANCZOS)
            monitor.pic=ImageTk.PhotoImage(pic)
            monitor.config(image=monitor.pic,text='')
    win.after(120,update)
buttons=[]
for j,t in enumerate(('Compare source frames','Preview this frame','Export and check MP4')):
    b=tk.Button(right,text=t,font=('Segoe UI',10,'bold'),bg=gold if j==2 else '#25323e',fg='#10151b' if j==2 else ink,relief='flat',pady=8,command=lambda a=j:start(a))
    b.pack(fill='x',pady=(11,0))
    buttons.append(b)
win.protocol('WM_DELETE_WINDOW',lambda:None if busy else win.destroy())
win.after(120,update)
win.mainloop()
