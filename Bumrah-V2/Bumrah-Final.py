"""Bumrah | 59.726 s, native 30000/1001 edit. Local render. No uploads."""
import os, sys, shutil, traceback, subprocess as sp, tempfile, wave, time, math, pathlib, csv, textwrap, functools, threading
from pathlib import Path
D=Path(__file__).resolve().parent
ROOT=D.parent
REVIEW=D/'Review-V4'
REVIEW.mkdir(exist_ok=True)
RAW=ROOT/'Raw Footage'/'Bumrah Video.mov'
OLD=D/'How-Bumrah-Became-a-Bowler.mp4'
RATE=30000/1001
N=1790
L=N/RATE
SR=48000
W,H=1080,1920
FONT=Path(os.environ['WINDIR'])/'Fonts'
UI=FONT/'arialbd.ttf'
TITLE=FONT/'arialbd.ttf'
runopts={'creationflags':getattr(sp,'CREATE_NO_WINDOW',0)}
def status(line):
    print(line,flush=True)
    (REVIEW/'Status.txt').write_text(line,encoding='utf8')
    try:
        from PIL import Image,ImageDraw,ImageFont
        screen=Image.new('RGB',(1000,450),'#101512')
        draw=ImageDraw.Draw(screen)
        draw.text((32,24),'BUMRAH   /   LOCAL EDIT      1080 x 1920',fill='#ffde00',font=ImageFont.truetype(str(UI),24))
        draw.multiline_text((32,78),'\n'.join(textwrap.fill(s,80) for s in line.splitlines())[:900],fill='white',font=ImageFont.truetype(str(UI),20),spacing=6)
        screen.save(REVIEW/'Status.png')
    except Exception: pass

def find_ffmpeg():
    app=Path(os.environ['LOCALAPPDATA'])
    candidates=[shutil.which('ffmpeg'),D/'ffmpeg.exe',ROOT/'ffmpeg.exe',Path('C:/ffmpeg/bin/ffmpeg.exe'),Path('C:/Program Files/ffmpeg/bin/ffmpeg.exe'),app/'Microsoft/WinGet/Links/ffmpeg.exe']
    try:
        import imageio_ffmpeg
        candidates.insert(0,imageio_ffmpeg.get_ffmpeg_exe())
    except Exception: pass
    for x in candidates:
        if x and Path(x).is_file(): return str(x)
    for p in [app/'Microsoft/WinGet/Packages',app/'Programs',ROOT,Path(os.environ['APPDATA'])/'Python',Path('C:/Program Files/Blackmagic Design'),Path('C:/Program Files/obs-studio'),Path('C:/Program Files/Shotcut')]:
        if p.is_dir():
            for f in p.rglob('ffmpeg*.exe'):
                if f.name.lower()=='ffmpeg.exe' or f.name.startswith('ffmpeg-win'): return str(f)
    return None
def clamp(x): return min(1.,max(0.,x))
def ease(x):
    x=clamp(x)
    return x*x*(3-2*x)
def fr(t): return round(t*RATE)
def clock(n):return n/RATE
def samples(t): return round(t*SR)

# Entries are timed to the recorded take. A vertical bar is a line break.
# Gold words use a separate face and a blurred alpha pass. R/L groups grow
# from the inside edge into the shoulder. C cues stay level.
groups=[]
def cue(a,b,side,lines,onsets=None,y=1280,size=100):
    words=lines.split('|')
    stamps=onsets or [a]
    assert len(stamps)==len(words),lines
    groups.append((fr(a),fr(b),side,words,[fr(t) for t in stamps],y,size))
def mid(a,b,s):cue(a,b,'C',s,y=1340,size=87)
def stack(a,b,side,s,stamps,y=1255,size=113):cue(a,b,side,s,stamps,y,size)

stack(0,1.43,'R','*Bumrah|aakhirkar|world ka',[0,.38,.89],1255,119)
stack(1.43,3.26,'L','fastest|*bowler|kaise bana?',[1.43,1.94,2.46],1258,119)
stack(3.26,5.04,'R','Aur woh|itne achhe se|*yorker ball',[3.26,3.72,4.22],1260,107)
mid(8.01,8.67,'Sunna zaroor.')
stack(8.67,10.52,'L','*Bachpan|mein hi|Jasprit ke papa',[8.67,9.07,9.50],1250,102)
mid(10.52,11.69,'dehant ho chuka tha.')
mid(11.69,12.77,'Unki mummy ne hi')
mid(12.77,13.56,'dono bachchon ki')
mid(13.56,14.52,'parvarish ki.')
mid(14.52,15.89,'Aur unki family ke paas')
stack(15.89,17.47,'R','paise itne|*kam the',[15.89,16.37],1250,116)
stack(20,21.96,'L','Unko bachpan|se hi|*bowling ka',[20,20.54,21.08],1245,109)
mid(21.96,23.05,'bahut zyada shauk tha.')
mid(23.05,24.42,'Isiliye woh ghar par hi')
stack(24.42,25.88,'R','*practice|karte rehte the.',[24.42,25.01],1240,112)
mid(25.88,26.66,'Lekin unki maa')
mid(26.66,27.33,'jab subah')
mid(27.33,28.19,'kaam karke aati thi,')
mid(28.19,29.05,'toh dopahar ko')
mid(29.05,29.57,'thodi si')
stack(29.57,30.64,'L','*neend|lag jaati thi.',[29.57,29.94],1260,115)
mid(30.64,31.42,'Bumrah ko lagta tha')
mid(31.42,32.02,'ki yaar,')
mid(32.02,32.78,'main ball ki')
mid(32.78,33.42,'practice karunga')
stack(33.42,34.90,'R','toh unki neend|*na toot jaaye.',[33.42,33.98],1260,101)
# The room sequence already captions the start of "Isiliye woh".
# Hold the previous line until the graphic instead of repeating its first words.
mid(38.99,40.12,'Lekin unko kya pata tha')
mid(40.12,41.04,'ki woh sach mein toh')
stack(41.04,43.07,'L','*yorker|bowling ki|practice kar rahe hain.',[41.04,41.47,42.01],1254,118)
mid(43.07,43.68,'Kyunki ismein')
mid(46.04,47.50,'Jab unka selection')
stack(47.50,48.84,'R','T20|*World Cup|mein hua,',[47.5,47.81,48.32],1245,117)
mid(48.84,49.39,'toh unhone')
mid(49.39,49.95,'saamne waali team ke')
mid(54.32,55.07,'Sach mein,')
stack(55.07,56.92,'L','agar hum log|kisi ka|*achha sochte,',[55.07,55.57,55.99],1258,106)
stack(56.92,58.27,'R','toh hamara bhi|*achha hi|hota hai',[56.92,57.35,57.80],1256,112)
mid(58.27,58.96,'end mein jaakar.')
mid(58.96,L,'Thank you for watching.')


def audiotrack(ff,work):
    total=samples(L)
    def extract(path,filters):
        pcm=sp.check_output([ff,'-loglevel','error','-i',str(path),'-map','0:a:0','-vn','-ac','1','-ar',str(SR),'-af',filters,'-f','f32le','pipe:1'],**runopts)
        sig=np.frombuffer(pcm,dtype='<f4').copy()
        if abs(len(sig)-total)>SR*.15: raise ValueError('Unexpected voice duration %.3f'%(len(sig)/SR))
        return np.pad(sig[:total],(0,max(0,total-len(sig))))
    voice=extract(RAW,'highpass=f=68,acompressor=threshold=0.12:ratio=2.4:attack=6:release=85:makeup=1.25')
    voice*=min(8,.132/(float(np.sqrt(np.mean(voice**2)))+1e-7))
    fx=np.zeros((total,2),dtype='f')
    rng=np.random.default_rng(264)
    hits=[]
    def place(t,v,level,pan,kind):
        start=samples(t)
        end=min(total,start+len(v))
        if end<=max(0,start): return
        sig=v[max(0,-start):end-start]
        fx[max(start,0):end]+=sig[:,None]*(level/max(np.max(np.abs(v)),.001))*np.array([math.sqrt(1-pan),math.sqrt(1+pan)])
        hits.append((kind,fr(t),round(t,5),round(level,4)))
    def axis(d):return np.arange(samples(d))/SR
    def tone(t,f):return np.sin(t*(math.tau*f))
    def noise(t,width):
        n=rng.normal(0,1,len(t))
        return np.convolve(n,np.ones(width)/width,'same')
    def wheel(when,level,pan):
        t=axis(.082)
        for k,d in enumerate([-.112,-.087,-.059,-.024,.014]):
            p=1950-95*k+rng.uniform(-90,90)
            s=(tone(t,p)+.7*tone(t,p*1.52)+1.6*noise(t,2))*np.exp(-t*250)+.2*tone(t,670+40*k)*np.exp(-t*74)
            place(when+d,s,level*(.5+.12*k),pan,'ratchet')
    def air(when,dur,gain,pan):
        t=axis(dur)
        x=t/dur
        s=(noise(t,16)*1.7+noise(t,4)*.43)*np.sin(np.pi*x)**2
        place(when-dur*.63,s,gain,pan,'air')
    def beat(when,gain,pitch=65):
        t=axis(.38)
        s=np.sin(math.tau*(pitch*t+2.08*(1-np.exp(-t*38))))*np.exp(-t*15)*(1-np.exp(-t*1000))
        s+=noise(t,6)*np.exp(-t*115)*.76
        place(when,s,gain,0,'impact')
    def ball(when,gain,pitch,pan):
        t=axis(.19)
        s=(tone(t,pitch)+.44*tone(t,pitch*1.7)+.23*tone(t,4.8*pitch))*np.exp(-t*46)+noise(t,3)*np.exp(-t*260)*2.4
        place(when,s,gain,pan,'ball')
        place(when+.049,s,gain*.12,-pan,'room')
    def chime(when,gain,pitch):
        t=axis(.65)
        s=(tone(t,pitch)+.52*tone(t,pitch*2.01)+.15*tone(t,pitch*3.97))*np.exp(-t*8)*(1-np.exp(-t*980))
        place(when,s,gain,.1,'bell')
    for start,end,side,words,at,y,size in groups:
        if side=='C':continue
        pan=.25 if side=='R' else -.25
        quiet=8*RATE<start<20*RATE or 26*RATE<start<35*RATE
        weight=.36 if quiet else (.63 if start>=54*RATE else 1)
        for word,f in zip(words,at):
            when=clock(f)
            if word.startswith('*'):
                air(when+.06,.25,.095*weight,pan)
                wheel(when+.149,.115*weight,pan)
                beat(when+.166,.133*weight,76 if side=='L' else 63)
            elif not quiet:
                ball(when+.055,.037*weight,690 if side=='L' else 840,pan)
    for cut in (3.52,5.04,6.1,7.98,14.53,17.47,20,25.88,35.25,38.99,43.6,46.04,49.51,54.32):
        air(cut,.276,.079 if cut<8 or cut>35 else .043,0)
    for t,g,p,pan in [(5.58,.18,152,-.24),(6.88,.125,283,-.18),(7.36,.113,350,.21),(38.21,.135,260,-.22),(44.76,.203,167,.13)]:
        ball(t,g,p,pan)
    air(17.75,.55,.052,-.2)
    for t,f in [(50.76,480),(51.57,620),(52.83,850)]:
        wheel(t,.072,-.08)
        beat(t,.125)
        chime(t,.058,f)
    chime(57.52,.042,733)
    # Retain the previous instrumental only when an aligned dialogue + effects
    # stem is present. No sound from the social reference clips is sampled.
    nomusic=D/'How-Bumrah-Became-a-Bowler-No-Music.mp4'
    bed='Voice and original Foley'
    if nomusic.is_file():
        a,b=extract(OLD,'anull'),extract(nomusic,'anull')
        residual=a-b
        if np.std(residual)<.25*np.std(b) and abs(np.corrcoef(residual,b)[0,1])<.19:
            fx+=residual[:,None]*.83
            bed='Matched instrumental from aligned local mixes'
    mix=voice[:,None]+fx
    mix=.78*np.tanh(mix/.94)
    mix[:480]*=np.linspace(0,1,480)[:,None]
    mix[-960:]*=np.linspace(1,0,960)[:,None]
    path=work/'Voice-Foley.wav'
    with wave.open(str(path),'wb') as out:
        out.setparams((2,2,SR,0,'NONE','not compressed'))
        out.writeframes((mix*32767).round().astype('<i2').tobytes())
    with (REVIEW/'Audio-cues.csv').open('w',newline='') as fd:
        w=csv.writer(fd)
        w.writerow(['cue','frame','seconds','peak_before_mix'])
        w.writerows(sorted(hits,key=lambda x:x[2]))
    return path,bed


@functools.lru_cache(None)
def letters(word,px,role,limit):
    factor=2
    font=ImageFont.truetype(str(TITLE if role!='small' else UI),px*factor)
    track=-px*factor*({'small':.018,'caption':.018,'white':.031,'yellow':.031}[role])
    stroke=round(px*factor*({'small':.002,'caption':.004,'white':.008,'yellow':.011}[role]))
    width=int(font.getlength(word)*1.42+px*factor)
    im=Image.new('L',(width,px*factor*2))
    draw=ImageDraw.Draw(im)
    x=px*.35*factor
    edge=None
    min_gap=round(px*factor*.016)
    for ch in word:
        bitmap,offset=font.getmask2(ch,anchor='ls',stroke_width=stroke)
        ink=bitmap.getbbox()
        bounds=(offset[0]+ink[0],0,offset[0]+ink[2]) if ink else (0,0,0)
        if ch!=' ' and edge is not None:
            x=max(x,edge+min_gap-bounds[0])
        edge=None if ch==' ' else x+bounds[2]
        draw.text((x,px*factor*1.13),ch,font=font,anchor='ls',stroke_width=stroke,fill=255,stroke_fill=255)
        x+=float(font.getlength(ch))+track
    m=np.asarray(im.crop(im.getbbox()))
    scale=min(1.,limit*factor/m.shape[1])
    w,h=[max(1,round(k*scale/factor)) for k in m.shape[::-1]]
    return cv2.resize(m,(w*2,h*2),interpolation=cv2.INTER_AREA),w,h

@functools.lru_cache(None)
def group_layout(i):
    a,b,side,words,stamps,y,size=groups[i]
    plan=[]
    for word,t in zip(words,stamps):
        gold=word.startswith('*')
        style='caption' if side=='C' else 'yellow' if gold else 'white'
        m,w,h=letters(word.lstrip('*'),round(size*(1.40 if gold else 1)),style,880 if side=='C' else 833 if gold else 786)
        plan.append((t,m,w,h,gold))
    gap=14
    height=sum(k[3] for k in plan)+gap*(len(plan)-1)
    top=y-height/2
    placements=[]
    for t,m,w,h,gold in plan:
        xx=540 if side=='C' else 93+w/2 if side=='L' else 943-w/2
        placements.append((t,m,w,h,gold,xx,top+h/2))
        top+=h+gap
    return placements
def blur(a,r):
    k=max(1,int(r/2))
    h,w=a.shape
    b=cv2.resize(a,(max(2,w//k),max(2,h//k)),interpolation=cv2.INTER_AREA)
    b=cv2.GaussianBlur(b,(0,0),r/k,borderType=cv2.BORDER_CONSTANT)
    return cv2.resize(b,(w,h))
def layers(out,alpha,x,y,gold,strength):
    x0,y0=max(0,x),max(0,y)
    x1,y1=min(W,x+alpha.shape[1]),min(H,y+alpha.shape[0])
    if x0>=x1 or y0>=y1:return
    alpha=alpha.astype('f')*(strength/255)
    shadow=np.roll(blur(alpha,8),6,axis=0)*.89
    wide=blur(alpha,22)
    # Feather the outside of the kernel to zero. No reflected halo at ROI edges.
    for arr in (shadow,wide):
        edge=np.linspace(0.,1.,18,dtype='f')
        arr[:18]*=edge[:,None]
        arr[-18:]*=edge[::-1,None]
        arr[:,:18]*=edge
        arr[:,-18:]*=edge[::-1]
    shadow=np.minimum(1,shadow+wide*.51)
    region=np.s_[y0-y:y1-y,x0-x:x1-x]
    view=out[y0:y1,x0:x1]
    mask=alpha[region][...,None]
    base=view.astype('f')*(1-shadow[region][...,None]*.9)
    if gold:
        halo=wide*.98+blur(alpha,5)*.38
        base+=halo[region][...,None]*np.array([4,118,221],dtype='f')
        color=np.array([0,223,255],dtype='f')
    else: color=255.
    view[:]=np.minimum(255,base*(1-mask)+color*mask+.5).astype('uint8')
def turn(u):
    u=clamp(u)
    return 1-(1-u)**3+0.054*math.sin(u*math.pi)**2
def coords(w,h,cx,cy,side,dt,gold):
    # Scale, perspective and swing about the short inner edge.
    sign={'C':0,'L':-1,'R':1}[side]
    travel=(1-turn((dt+.45)/(6.6 if gold else 4.5 if sign else 3.4)))
    sc=1-travel*(.18 if gold else .094 if sign else .036)
    dy=travel*(92 if gold else 56 if sign else 22)
    dx=sign*travel*(84 if gold else 35)
    ang=sign*(.109+travel*(.235 if gold else .14))
    if not sign:ang=0
    co,si=math.cos(ang),math.sin(ang)
    ax=540 if sign==0 else (155 if sign==-1 else 902)
    ay=1260 if sign else cy
    pts=[]
    for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        xx=(cx+u*w/2-ax)*sc
        yy=(cy+v*h/2-ay)*sc*(1+.048*u*sign)
        pts.append([ax+xx*co-yy*si+dx,ay+xx*si+yy*co+dy])
    return np.float32(pts)
def letter_pass(out,n,i):
    start,stop,side,words,ts,_,_=groups[i]
    count=0
    for onset,m,w,h,gold,cx,cy in group_layout(i):
        dt=n-onset
        if dt<0:continue
        count+=1
        src=np.float32([[0,0],[w*2-1,0],[w*2-1,h*2-1],[0,h*2-1]])
        dest=coords(w,h,cx,cy,side,dt,gold)
        if dt>=7 and (dest[:,0].min()<14 or dest[:,0].max()>1067 or dest[:,1].max()>1602 or dest[:,1].min()<900):
            raise ValueError('Unsafe placement: '+str(words))
        pad=94 if gold else 77
        x,y=np.floor(np.min(dest,axis=0)-pad).astype(int)
        right,bot=np.ceil(np.max(dest,axis=0)+pad).astype(int)
        size=(int(right-x),int(bot-y))
        offsets=[-.34,-.17,0,.17,.34] if dt<6 and side!='C' else [0]
        total=None
        for sample in offsets:
            pt=coords(w,h,cx,cy,side,dt+sample,gold)
            pt-=np.float32([x,y])
            matrix=cv2.getPerspectiveTransform(src,pt)
            warped=cv2.warpPerspective(m,matrix,size,flags=cv2.INTER_LINEAR)
            if total is None:total=warped.astype('f')
            else:total+=warped
        alpha=total/len(offsets)
        strength=min(1,.52+.26*dt)
        if stop<N and n>=stop-2:strength*=(.67 if n==stop-1 else .92)
        layers(out,alpha,x,y,gold,strength)
    return count
def record_note(out,n):
    if fr(1.18)<=n<fr(3.51):
        strength=min(1,(n-fr(1.18)+1)/4,(fr(3.51)-n)/3)
        for line,y,px,gold in [('Fastest ball record',96,42,False),('Shoaib Akhtar  161.3 km/h',147,52,True)]:
            a,w,h=letters(line,px,'small',870)
            layers(out,np.pad(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),92),540-w//2-92,y-92,gold,strength)
# Shot-matched crop splines. Short fast pushes settle into a slow reset.
keys=[(0,1.018,0),(.35,1.127,-52),(.96,1.123,-51),(1.56,1.016,6),(2.42,1.043,17),(3.34,1.089,37),(3.61,1.021,-7),(4.47,1.092,-37),(5.02,1.072,-31),
(7.98,1.034,11),(8.61,1.077,31),(9.14,1.017,5),(10.65,1.048,11),(11.65,1.078,19),(12.42,1.062,13),(14.34,1.021,3),(14.72,1.045,-13),(15.84,1.026,-7),(16.69,1.093,-39),(17.48,1.061,-22),
(19.92,1.036,15),(20.87,1.078,32),(21.6,1.02,6),(22.86,1.073,19),(23.55,1.018,-6),(24.68,1.084,-34),(25.72,1.065,-23),(26.09,1.02,0),(27.47,1.054,12),(28.63,1.012,1),(29.96,1.061,18),(30.69,1.035,4),(31.92,1.073,13),(32.44,1.016,4),(33.49,1.068,-26),(34.46,1.089,-33),(35.25,1.023,0),
(38.9,1.015,4),(40.32,1.069,20),(40.91,1.03,9),(41.46,1.105,44),(42.61,1.021,7),(43.7,1.044,8),(46,1.025,5),(47.37,1.064,-23),(47.82,1.096,-39),(48.73,1.018,-4),(49.55,1.055,7),(54.26,1.02,2),(55.27,1.067,24),(56.61,1.021,5),(57.47,1.078,-28),(58.61,1.021,0),(59.73,1.035,2)]
def anim(t):
    for (s,a,x),(e,b,y) in zip(keys,keys[1:]):
        if s<=t<=e:
            u=ease((t-s)/(e-s))
            return a+(b-a)*u,x+(y-x)*u
    return 1.03,0
def camera(frame,n):
    h,w=frame.shape[:2]
    block=frame[:,(w-604)//2:(w+604)//2] if w==1920 else frame
    bh,bw=block.shape[:2]
    def affine(t):
        z,x=anim(t)
        mul=max(W/bw,H/bh)*z
        return np.float32([[mul,0,(W-bw*mul)*.5+x],[0,mul,(H-bh*mul)*.355]])
    t=clock(n)
    m=affine(t)
    out=cv2.warpAffine(block,m,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if abs(anim(t+.016)[0]-anim(t-.016)[0])>.007:
        for amount,weight in [(-.009,.25),(.009,.20)]:
            ghost=cv2.warpAffine(block,affine(t+amount),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            cv2.addWeighted(out,1-weight,ghost,weight,0,dst=out)
    return cv2.LUT(out,grade)


# Cut boundaries from the existing render. For soft blends, stop where
# the old title would return. Refine against the local edit in a small window.
def findcuts(old):
    points=[(151,1),(237,-1),(524,1),(599,-1),(1056,1),(1169,-1),(1306,1),(1380,-1),(1483,1),(1628,-1)]
    cutlist=[]
    for expected,direction in points:
        first=expected-14
        old.set(cv2.CAP_PROP_POS_FRAMES,first)
        prev=None
        nearby=[]
        for idx in range(first,expected+16):
            ok,pic=old.read()
            if not ok:raise ValueError('Graphic source ended at %d'%idx)
            small=cv2.resize(pic,(90,160),interpolation=cv2.INTER_AREA)[:103]
            if prev is not None:nearby.append((float(cv2.absdiff(small,prev).mean()),idx))
            prev=small
        d,best=max(nearby)
        if d<10:best=expected
        elif d<33:
            best+=2*direction
        if expected==151:best=152
        if expected==599:best=595
        if expected==1056:best=1046
        if expected==1628:best=1628
        cutlist.append(best)
    old.set(cv2.CAP_PROP_POS_FRAMES,0)
    return list(zip(cutlist[::2],cutlist[1::2]))
def fitgroups(cuts):
    for j,(left,right) in enumerate(cuts):
        # Use the nearest gap in the original plan, keeping the whole frame covered.
        prev_idx=min(range(len(groups)),key=lambda k:abs(groups[k][1]-left))
        next_idx=min(range(len(groups)),key=lambda k:abs(groups[k][0]-right))
        p=groups[prev_idx]
        q=groups[next_idx]
        groups[prev_idx]=(p[0],left,*p[2:])
        groups[next_idx]=(right,q[1],q[2],q[3],[right]+q[4][1:],q[5],q[6])
    for i in range(len(groups)-1):
        p,q=groups[i],groups[i+1]
        if abs(p[1]-q[0])<15 and p[1]!=q[0]:
            groups[i]=(p[0],q[0],*p[2:])
    plan=[]
    for n in range(N):
        if any(a<=n<b for a,b in cuts): plan.append(-1)
        else:
            active=[i for i,g in enumerate(groups) if g[0]<=n<g[1]]
            if len(active)!=1:raise ValueError('Caption coverage issue at '+str(n))
            plan.append(active[0])
    return plan

def verify(ff,tmp,plan,cuts,bed,source_grid,original_audio):
    status('Checking the exported MP4 | 0 / 1790')
    cap=cv2.VideoCapture(str(tmp))
    if not cap.isOpened() or abs(cap.get(cv2.CAP_PROP_FPS)-RATE)>.002:raise RuntimeError('Frame rate check failed')
    stamps=[.28,1,1.88,2.87,4.7,5.48,7.25,8.45,9.74,11.15,13.4,16.7,18.73,21.55,23.66,25.35,27.7,30.34,32.49,34.53,37.2,40.58,42.75,44.75,46.9,48.48,51.68,53.46,56.63,57.87,58.52,59.53]
    contact=Image.new('RGB',(8*198,4*376),'#101012')
    picks=[fr(t) for t in stamps]
    previous=None
    alerts=[]
    mae=[]
    xcorr=[]
    transitions=Image.new('RGB',(10*144,8*256),'#151515')
    starts=[0,43,58,126,491,1230,1433,1719]
    checkcuts=[106,151,183,234,272,444,525,595,605,779,1046,1161,1309,1373,1397,1498,1632]
    edges=Image.new('RGB',(17*90,6*160),'black')
    detail=Image.new('RGB',(4*360,2*500),'black')
    moments=[29,82,145,655,758,1267,1448,1739]
    with (REVIEW/'Frame-check.csv').open('w',newline='') as fd:
        writer=csv.writer(fd)
        writer.writerow(['frame','time','layer','mean_change','highlights_caption_roi','mean_luma'])
        n=0
        while True:
            ok,p=cap.read()
            if not ok: break
            if p.shape[:2]!=(H,W) or n>=N:raise ValueError('Check dimensions / extra samples')
            i=plan[n]
            sm=cv2.resize(p,(135,240),interpolation=cv2.INTER_AREA)
            diff=0 if previous is None else np.mean(cv2.absdiff(sm,previous))
            if n and diff==0 and i!=-1:alerts.append(('repeat',n))
            if n and diff>36 and plan[n-1]==i and i!=-1 and n not in [106,272,444,605,779,1397]:alerts.append(('jump',n))
            previous=sm
            roi=sm[120:201,:,1]
            bright=np.count_nonzero(roi>184)
            # Round-trip comparison for every decoded frame, including graphics.
            error=cv2.absdiff(sm,source_grid[n])
            loss=float(error.mean())
            mae.append(loss)
            if loss>9 or error[120:200].mean()>11:alerts.append(('roundtrip',n))
            for row,st in enumerate(starts):
                if 0<=n-st<10:
                    transitions.paste(Image.fromarray(cv2.resize(p,(144,256),interpolation=cv2.INTER_AREA)[:,:,::-1]),((n-st)*144,row*256))
            for column,cpoint in enumerate(checkcuts):
                if -3<=n-cpoint<=2:
                    edges.paste(Image.fromarray(cv2.resize(p,(90,160),interpolation=cv2.INTER_AREA)[:,:,::-1]),(column*90,(n-cpoint+3)*160))
            if n in moments:
                k=moments.index(n)
                crop=p[0:500,180:900] if n==82 else p[965:1465,30:1050]
                crop=cv2.resize(crop,(360,round(360*crop.shape[0]/crop.shape[1])),interpolation=cv2.INTER_AREA)
                detail.paste(Image.fromarray(crop[:,:,::-1]),(k%4*360,k//4*500))
                label=Image.fromarray(cv2.resize(p,(157,279),interpolation=cv2.INTER_AREA)[:,:,::-1])
                detail.paste(label,(k%4*360+101,k//4*500+212))
            if sm.mean()<5:raise ValueError('Black frame '+str(n))
            if i!=-1 and n>groups[i][0]+2 and bright<3:alerts.append(('text',n))
            writer.writerow([n,round(clock(n),4),'original graphics' if i<0 else ' / '.join(groups[i][3]),round(float(diff),3),bright,round(sm.mean(),2)])
            if n in picks:
                col=picks.index(n)%8
                row=picks.index(n)//8
                contact.paste(Image.fromarray(cv2.resize(p,(198,352),interpolation=cv2.INTER_AREA)[:,:,::-1]),(col*198,row*376))
                ImageDraw.Draw(contact).text((col*198+10,row*376+353),'%04d   %.2f s'%(n,clock(n)),font=ImageFont.truetype(str(UI),16),fill='white')
            n+=1
            if n%360==0:status('Checking frames | %d / %d'%(n,N))
    cap.release()
    if n!=N:raise ValueError('Decoded %d / %d frames'%(n,N))
    contact.save(REVIEW/'Review.jpg',quality=94)
    transitions.save(REVIEW/'Motion.jpg',quality=93)
    detail.save(REVIEW/'Type.jpg',quality=95)
    edges.save(REVIEW/'Cuts.jpg',quality=93)
    pcm=sp.check_output([ff,'-v','error','-i',str(tmp),'-vn','-ar','48000','-ac','1','-f','f32le','pipe:1'],**runopts)
    data=np.frombuffer(pcm,dtype='<f4')
    if abs(len(data)/SR-L)>.044 or np.std(data)<.015:raise ValueError('Audio check failed')
    with wave.open(str(original_audio),'rb') as af:
        src=np.frombuffer(af.readframes(af.getnframes()),'<i2').reshape(-1,2).mean(axis=1)/32768.
    for sec in [0,4,6,17,25,32,38,41,44,50,52,55,57]:
        part=samples(sec+.23)
        sample=src[part:part+SR]
        result=data[part-2400:part+SR+2400]
        shift=cv2.minMaxLoc(cv2.matchTemplate(np.float32(result[None,:]),np.float32(sample[None,:]),cv2.TM_CCORR_NORMED))[3][0]-2400
        xcorr.append(shift)
        if abs(shift)>800:alerts.append(('sound shift',sec,shift))
    report='1790 frames decoded / 1080 x 1920 / %.5f fps\nAudio %.4f s / video %.4f s / peak %.2f dBFS\n%s\nGraphic frames %s\nReview flags %s'%(RATE,len(data)/SR,L,20*math.log10(float(np.max(np.abs(data)))),bed,cuts,alerts[:30])
    report+='\nMax frame delta %.2f / 255, mean %.2f, max audio offset %.3f ms'%(max(mae),np.mean(mae),max(abs(x) for x in xcorr)/48.)
    (REVIEW/'QC.txt').write_text(report,encoding='utf8')
    return report

def main():
    global cv2, np, Image, ImageDraw, ImageFont, grade
    status('Reading the original recording and motion graphics.')
    import cv2,numpy as np
    from PIL import Image,ImageDraw,ImageFont
    cv2.setNumThreads(3)
    if not RAW.is_file(): raise FileNotFoundError(str(RAW))
    if not OLD.is_file(): raise FileNotFoundError(str(OLD))
    ff=find_ffmpeg()
    if not ff:
        status('FFmpeg is missing. A local copy of the video encoder is required.')
        print('The optional imageio-ffmpeg package contains a free offline encoder. Only the package downloads from PyPI. No footage is sent.')
        if input('Install imageio-ffmpeg in this project? [Y/N] ').strip().lower()!='y':raise RuntimeError('No FFmpeg binary found.')
        lib=D/'Encoder'
        sp.check_call([sys.executable,'-m','pip','install','--only-binary=:all:','--no-deps','--disable-pip-version-check','--target',str(lib),'imageio-ffmpeg==0.6.0'])
        sys.path.insert(0,str(lib))
        ff=find_ffmpeg()
        if not ff:raise RuntimeError('FFmpeg not found')
    status('Checking transitions and caption positions.')
    raw=cv2.VideoCapture(str(RAW))
    old=cv2.VideoCapture(str(OLD))
    for source in [raw,old]:
        if not source.isOpened() or abs(source.get(cv2.CAP_PROP_FPS)-RATE)>.08:
            raise ValueError('Please check the source video and frame rate')
    cuts=findcuts(old)
    plan=fitgroups(cuts)
    grade=np.clip((np.arange(256,dtype='f')[:,None]*np.array([1.036,1.035,1.026])-[3,4,4]),0,255).astype('uint8').reshape(256,1,3)
    dest=D/'Bumrah-Yorker-V4.mp4'
    if dest.exists():dest=D/('Bumrah-Yorker-V4-'+time.strftime('%H%M%S')+'.mp4')
    for i,g in enumerate(groups):
        for t,m,w,h,gold,x,y in group_layout(i):
            dst=coords(w,h,x,y,g[2],9,gold)
            if dst[:,1].max()>1602 or dst[:,1].min()<900 or dst[:,0].max()>1067 or dst[:,0].min()<14:
                raise ValueError('Bad letter geometry '+str(g[3]))
    status('Mixing voice, mechanical ticks, ball impacts and room sound.')
    with tempfile.TemporaryDirectory(dir=D,prefix='Mix-') as folder:
        work=Path(folder)
        wav,bed=audiotrack(ff,work)
        tmp=work/'Export.mp4'
        cmd=[ff,'-loglevel','error','-nostdin','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','pipe:0','-i',str(wav),'-c:v','libx264','-preset','veryfast','-crf','16','-threads','5','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','224k','-movflags','+faststart','-t','%.8f'%L,str(tmp)]
        source_grid=np.empty((N,240,135,3),dtype=np.uint8)
        with (REVIEW/'Encoder.log').open('wb') as logfile:
            proc=sp.Popen(cmd,stdin=sp.PIPE,stderr=logfile,**runopts)
            try:
                for n,i in enumerate(plan):
                    if not raw.grab() or not old.grab(): raise ValueError('Source stopped at %d'%n)
                    if i==-1:
                        ok,out=old.retrieve()
                        if not ok or out.shape[:2]!=(H,W):raise ValueError('Graphic decode error at %d'%n)
                    else:
                        ok,p=raw.retrieve()
                        if not ok:raise ValueError('Camera decode error at %d'%n)
                        out=camera(p,n)
                        count=letter_pass(out,n,i)
                        if count<1:raise ValueError('Missing caption at %d'%n)
                        record_note(out,n)
                    if n in [27,79,141,297,494,649,757,910,1275,1448,1700]:
                        cv2.imwrite(str(REVIEW/('Frame-%04d.jpg'%n)),out,[cv2.IMWRITE_JPEG_QUALITY,95])
                    source_grid[n]=cv2.resize(out,(135,240),interpolation=cv2.INTER_AREA)
                    proc.stdin.write(memoryview(np.ascontiguousarray(out)))
                    if n%90==0:status('Rendering  |  %d / %d frames  |  %d%%'%(n,N,n*100/N))
            finally:
                raw.release()
                old.release()
                proc.stdin.close()
                proc.wait()
        if proc.returncode!=0:raise RuntimeError((REVIEW/'Encoder.log').read_text(errors='replace')[-500:])
        report=verify(ff,tmp,plan,cuts,bed,source_grid,wav)
        tmp.rename(dest)
        status(dest.name+'\n'+report)
if __name__=='__main__':
    try:
        sys.path.insert(0,str(D/'Encoder'))
        main()
    except Exception:
        trace=traceback.format_exc()
        status(trace[-825:])
        (REVIEW/'Error.txt').write_text(trace,encoding='utf8')
        sys.exit(1)
