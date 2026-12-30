import os, sys, traceback, subprocess as sp, tempfile, wave, time, math, csv, textwrap, functools
from pathlib import Path
import numpy as np,cv2 as cv
cv2=cv
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
ROOT=D.parent
REVIEW=D/'Review-V5'
REVIEW.mkdir(exist_ok=True)
RAW=ROOT/'Raw Footage'/'Bumrah Video.mov'
OLD=D/'How-Bumrah-Became-a-Bowler.mp4'
A=ROOT/'Output'/'Rohit-264'/'Hitman-V4'
MASTER=A/'How-he-Became-Hitman-of-Cricket-V4.mp4'
W,H=1080,1920
RATE=30000/1001
N=1790
L=N/RATE
SR=48000
UI=Path('C:/Windows/Fonts/segoeuib.ttf')
runopts={'creationflags':getattr(sp,'CREATE_NO_WINDOW',0)}
def fr(t):return round(t*RATE)
def clock(n):return n/RATE
def samples(t):return round(t*SR)
if str(A) not in sys.path:sys.path.insert(0,str(A))
import letters as art
import camera as ref
from importlib import import_module
def sfx_module():
    # The local Hitman Foley module accepts the encoder's filename at import.
    saved=sys.argv
    try:
        sys.argv=[saved[0],ffmpeg()]
        return import_module("engine")
    finally:sys.argv=saved
def ffmpeg():
    f=next((D/'Encoder').rglob('ffmpeg-win*.exe'),None)
    if f is None:raise ValueError('Local encoder missing')
    return str(f)
cv.setNumThreads(3)
def sat(p):return min(1,max(0,p))
def smooth(p):p=sat(p);return p*p*(3-2*p)
def status(s,pc=None,pic=None):
    report(s,pc,pic)
    stamp=Image.new('RGB',(1110,490),'#0f151b')
    draw=ImageDraw.Draw(stamp)
    draw.text((30,25),'BUMRAH     /     PICTURE & SOUND      05',font=ImageFont.truetype(str(UI),24),fill='#ffda63')
    draw.multiline_text((30,84),'\n'.join('\n'.join(textwrap.wrap(x,94)) for x in s.splitlines())[:1250],font=ImageFont.truetype(str(UI),19),fill='#fffaf2',spacing=7)
    stamp.save(REVIEW/'Status.png')
# Keep the interior of the existing designed graphics at original source time.
cuts=[(154,234),(525,594),(1046,1158),(1309,1373),(1498,1625)]
switches=[106,272,444,605,779,1046,1397,1632]
def gfx(i):return any(a<=i<b for a,b in cuts)
# All positions, projections, original core colours, strokes and glow use
# the Hitman V4 renderer on the laptop. Only the text and cue times change.
background=[
 (-5,43,'Bumrah',99,133,828,187,1,0,9),
 (124,154,'Yorker?',107,67,821,169,1,0,9),
 (260,315,'Bachpan',95,103,851,185,1,0,9),
 (475,525,'Paise',140,86,736,178,1,0,9),
 (637,690,'Bowling',104,108,814,177,1,0,9),
 (881,917,'Neend',133,75,752,173,1,0,9),
 (1224,1291,'Yorker',103,124,815,185,1,0,9),
 (1418,1466,'T20',140,82,647,198,1,0,9)]
planes=[
 (0,43,(161,1257,26,-7,-3),[(9,'aakhirkar',0,0,682,110,0,7),(23,'world ka',0,120,779,162,1,9)]),
 (43,97,(156,1180,24,-7,-3),[(43,'fastest',0,0,609,126,0,7),(56,'bowler',0,133,735,169,1,8),(71,'kaise bana?',82,317,716,99,0,6)]),
 (124,154,(165,1240,26,-7,-3),[(138,'ball',0,0,467,156,0,7)]),
 (260,315,(166,1240,27,-8,-1),[(270,'mein hi',0,0,538,106,0,7),(281,'Jasprit',0,119,610,147,1,8),(295,'ke papa ka',88,277,699,93,0,7)]),
 (475,511,(138,1234,28,-8,-1),[(486,'itne',0,0,385,116,0,7),(495,'kam the',42,132,739,150,1,7)]),
 (637,690,(151,1215,26,-7,-3),[(648,'ka bahut',0,0,633,117,0,7),(659,'zyada',0,127,550,155,1,8),(673,'shauk tha',55,297,635,109,0,6)]),
 (730,775,(143,1200,27,-8,-2),[(730,'practice',0,0,785,162,1,8),(748,'karte rehte',70,172,722,108,0,7),(761,'the',102,292,285,100,0,6)]),
 (881,917,(166,1240,27,-8,-1),[(897,'lag jaati thi.',0,0,784,117,0,7)]),
 (994,1036,(142,1191,28,-7,-2),[(994,'toh unki',0,0,568,107,0,7),(1002,'neend',0,117,636,158,1,8),(1013,'na toot jaaye.',45,283,778,100,0,7)]),
 (1224,1291,(155,1183,29,-8,-2.3),[(1239,'bowling ki',0,0,765,119,0,8),(1254,'practice',6,130,786,166,1,9),(1270,'kar rahe hain.',86,305,718,93,0,7)]),
 (1418,1466,(154,1236,22,-4,-4),[(1425,'World',0,0,519,126,0,7),(1433,'Cup',0,136,463,170,1,8),(1448,'mein hua,',222,318,542,78,0,6)])]
# Captions are in source frames. Later words pre-roll 2 frames inside art.caption.
lines=[]
def c(start,end,body,*times):
    tokens=body.split(' ')
    assert len(tokens)==1+len(times),body
    lines.append((start,end,[(f,w.strip('*').replace('_',' '),w.startswith('*')) for f,w in zip((start,)+times,tokens)]))
c(97,111,'Aur woh',103)
c(111,124,'itne *achhe se',114,120)
c(234,260,'Sunna *zaroor.',245)
c(315,333,'*dehant ho',327)
c(333,350,'chuka tha.',341)
c(350,381,'Unki *mummy ne hi',357,369,374)
c(381,406,'dono *bachchon ki',390,401)
c(406,435,'*parvarish ki.',424)
c(435,453,'Aur unki',441)
c(453,475,'*family ke paas',463,468)
c(511,525,'ki Jasprit',515)
c(594,600,'pehente the.',595)
c(600,622,'Unko *bachpan',605)
c(622,637,'se hi',627)
c(690,709,'Isiliye woh',702)
c(709,730,'*ghar par hi',716,722)
c(775,800,'Lekin unki *maa',782,790)
c(800,819,'jab *subah',806)
c(819,845,'kaam karke aati thi,',825,832,839)
c(845,867,'toh *dopahar ko',850,862)
c(867,881,'thodi si',874)
c(917,943,'*Bumrah ko lagta tha',925,930,937)
c(943,956,'ki *yaar,',947)
c(956,979,'main *ball ki',963,972)
c(979,994,'practice karunga',987)
c(1036,1046,'Isliye')
c(1158,1180,'Lekin unko',1170)
c(1180,1199,'kya *pata tha',1185,1192)
c(1199,1224,'ki woh *sach mein toh',1202,1208,1214,1219)
c(1291,1309,'Kyunki ismein',1300)
c(1373,1380,'hoti hai.',1374)
c(1380,1391,'Jab unka',1385)
c(1391,1418,'*selection')
c(1466,1485,'toh unhone',1472)
c(1485,1498,'saamne wali',1495)
c(1625,1650,'*Sach mein,',1632)
c(1650,1673,'agar hum log',1656,1664)
c(1673,1702,'kisi ka *achha sochte,',1678,1683,1694)
c(1702,1723,'toh hamara bhi',1707,1717)
c(1723,1746,'*achha hi hota hai',1729,1735,1741)
c(1746,1767,'end mein *jaakar.',1751,1756)
c(1767,1790,'Thank you for *watching.',1771,1775,1781)
# One continuous caption through the existing cut at the T-shirt exit.
# The donor's existing "pehente the." stays fully formed through the handoff.
background[3]=(475,511,*background[3][2:])
art.background=background
art.planes=planes
art.captions=lines
art.visible=lambda i:True
art.insert=lambda i:511<=i<525 or 594<=i<600 or 1036<=i<1046 or 1291<=i<1309 or 1373<=i<1380 or 1485<=i<1498
groups=[(a,b,0,[s for _,s,c in words]) for a,b,words in lines]+[(a,b,1,[s for _,s,*_ in ws]) for a,b,_,ws in planes]
plan=[]
for n in range(N):
    found=[k for k,g in enumerate(groups) if g[0]<=n<g[1]]
    if len(found)!=int(not gfx(n)):raise ValueError('Coverage at '+str(n))
    plan.append(found[0] if found else -1)

# The exact measured curves used for the 57.32-second Hitman master.
def shape(k,a,b):
    d=np.load(A/(k+'analysis.npy'),allow_pickle=False)
    vals=np.cumprod(np.r_[1,d[a+1:b+1,2]])
    return (vals-vals[0])/(vals[-1]-vals[0])
curves={key:shape(*args) for key,args in {'open':('ed',0,33),'push':('ed',98,116),'release':('br',19,48),'catch':('br',105,125),'second':('ed',58,90),'last':('ed',194,221),'quick':('br',63,83)}.items()}
# The outgoing easing type sits on the first key of each span.
paths=[
 (0,1.465,'open'),(33,1.014,''),(48,1.035,'push'),(70,1.288,''),(79,1.267,'release'),(106,1.015,'catch'),
 (120,1.215,'second'),(148,1.017,''),(154,1.027,''),
 (234,1.162,'quick'),(254,1.031,''),(271,1.024,''),(272,1.086,'catch'),(282,1.238,'second'),(313,1.021,''),
 (335,1.043,'push'),(358,1.193,'release'),(389,1.025,''),(418,1.049,''),(443,1.086,''),(444,1.018,''),
 (454,1.042,'push'),(475,1.249,'release'),(506,1.014,''),(525,1.081,''),
 (594,1.108,''),(604,1.047,''),(605,1.112,''),(613,1.074,'push'),(636,1.289,'open'),(669,1.017,''),
 (695,1.059,'push'),(720,1.244,'release'),(751,1.021,''),(778,1.092,''),(779,1.028,''),
 (807,1.079,''),(826,1.164,'last'),(851,1.027,'push'),(876,1.235,'second'),(907,1.012,''),
 (921,1.038,'push'),(947,1.233,'release'),(974,1.047,'push'),(994,1.218,'second'),(1026,1.025,''),
 (1045,1.055,''),(1046,1.142,''),(1050,1.15,''),
 (1159,1.24,'push'),(1172,1.305,'open'),(1205,1.024,'push'),(1227,1.257,'release'),(1261,1.018,''),
 (1284,1.053,''),(1309,1.128,''),(1373,1.20,'last'),(1396,1.10,''),(1397,1.04,'push'),(1419,1.249,'release'),
 (1450,1.016,''),(1465,1.053,'push'),(1498,1.187,''),(1626,1.061,''),(1631,1.034,''),(1632,1.128,'second'),
 (1663,1.027,''),(1687,1.037,'push'),(1719,1.158,'release'),(1749,1.029,''),(1789,1.122,'')]
def zoom(i):
    for (a,z,curve),(b,z2,_) in zip(paths,paths[1:]):
        if a<=i<=b:
            k=(i-a)/(b-a)
            if curve:
                seq=curves[curve]
                p=np.interp(k*(len(seq)-1),np.arange(len(seq)),seq)
            else:p=smooth(k)
            return z+(z2-z)*p
    return paths[-1][1]
def view(i):
    z=zoom(i)
    angle=(106<=i<272 or 444<=i<605 or 779<=i<1046 or 1397<=i<1632)
    x=555 if angle else 482
    y=212 if angle else 248
    if i<43:x,y=485,163
    if 43<=i<106:y=336
    if 1159<=i<1224:y=340
    if 1632<=i:y=425
    # Correct individual raw eyeline variations for each A/B join.
    pan=25*((z-1.014)/.451)**2 if i<=33 else 0
    x0=(1-z)*x+pan
    y0=(1-z)*y
    for k,dx0,dx1,dy0,dy1 in [(106,5,-10,-7,7),(272,-12,23,0,0),(444,15,-5,-4,4),(605,-21,30,0,-5),(779,24,-9,-5,5),(1046,-15,38,-4,0),(1397,37,-15,0,3),(1632,-17,34,-4,5)]:
        q=smooth(1-abs(i+.5-k)/11)
        x0+=q*(dx0 if i<k else dx1)
        y0+=q*(dy0 if i<k else dy1)
    return np.array([[z,0,min(0,max(W*(1-z),x0))],[0,z,min(0,max(H*(1-z),y0))]],float)
M=[view(i) for i in range(N)]
art.camera=lambda i:(float(M[i][0,0]),0,0,0)
# Use exactly the same colour transform, focal falloff and 0.72-frame shutter.
def plate(p,i):
    im=p[:,658:1262] if p.shape[1]==1920 else p
    m=M[i]
    a=i if i==0 or i in switches or gfx(i-1) else i-1
    b=i if i==N-1 or i+1 in switches or gfx(i+1) else i+1
    vel=(M[b]-M[a])/max(1,b-a)
    travel=max(abs(vel[0,2]),abs(vel[0,0]*W+vel[0,2]),abs(vel[1,2]),abs(vel[1,1]*H+vel[1,2]))*.72
    taps=1 if travel<3.4 else 3 if travel<10 else 5 if travel<24 else 9
    def project(q):
        mat=m+vel*(.72*q/taps)
        mat[:,0]*=W/im.shape[1];mat[:,1]*=H/im.shape[0]
        return cv.warpAffine(im,mat,(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
    out=project(0)
    for j,q in enumerate([x*sign for x in range(1,taps//2+1) for sign in (-1,1)],2):
        cv.addWeighted(out,1-1/j,project(q),1/j,0,dst=out)
    return out
def feather(ax,ay):
    y,x=np.mgrid[:1920:8,:1080:8].astype('float32')
    dx=x-ax;dy=y-ay
    u=np.sqrt((dx/265)**2+((dy+62)/363)**2)
    alpha=np.clip((u-.58)/.68,0,1)
    alpha=alpha*alpha*(3-2*alpha)
    shoulders=np.clip((dy-190)/380,0,1)*np.clip((570-np.abs(dx))/272,0,1)
    return alpha*(1-.79*shoulders)
def mix(a,b,m):
    m=cv.resize(m.astype('float32'),(a.shape[1],a.shape[0]),interpolation=cv.INTER_LINEAR)
    m=cv.merge([m]*3)
    return cv.add(cv.multiply(a,1-m,dtype=cv.CV_8U),cv.multiply(b,m,dtype=cv.CV_8U))
def directional(img,dim):
    k=max(1,2*round(dim/2)+1)
    if k<3:return img
    return cv.blur(cv.blur(img,(k,1)),(max(1,(k//5)*2+1),1))
def movement(im,i,opposite):
    k=min(switches,key=lambda c:abs(i+.5-c))
    u=i+.5-k
    if abs(u)<5:
        peak={106:1.,272:.88,444:1.04,605:1.,779:.95,1046:.84,1397:1.08,1632:.95}[k]
        depth=feather(510,657)
        sharp=directional(im,15*math.exp(-.5*(u/1.43)**2)*peak)
        bg=directional(im,98*math.exp(-.5*(u/1.18)**2)*peak)
        if abs(u)<3.2 and opposite is not None:
            other=directional(opposite,122*peak)
            blend=.50*math.erfc(abs(u)/1.85)
            bg=mix(bg,other,blend*np.clip(depth*1.55,0,1))
        im=mix(sharp,bg,depth)
    for a,b in cuts:
        if 0<=i-b<3:im=directional(im,[10,6,3][i-b])
        if 0<a-i<=3:im=directional(im,[13,7,3][a-i-1])
    return ref.grade(im)
# A moving crown matte from this frame, measured before grading. The black
# hair is isolated from the curtain by its size, centre and vertical extent.
def crown(im):
    rgb=im[:740]
    gray=cv.cvtColor(rgb,cv.COLOR_BGR2GRAY)
    dark=cv.inRange(cv.GaussianBlur(gray,(7,7),0),0,51)
    dark[:110]=0
    dark[:,0:132]=0;dark[:,934:]=0

    # Tighten the travel of the hairline. A dark vertical wall hook in the
    # front angle is narrower than the crown even at the closest framing.
    dark[:206,:]=0
    dark=cv.morphologyEx(dark,cv.MORPH_OPEN,cv.getStructuringElement(cv.MORPH_ELLIPSE,(89,63)))
    dark=cv.morphologyEx(dark,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(33,23)))
    _,labels,stats,_=cv.connectedComponentsWithStats(dark)
    ranked=[]
    for j,(x,y,w,h,area) in enumerate(stats[1:],1):
        if w>175 and h>125 and 110<=y<510 and area>27000:
            ranked.append((area-100*abs(x+w/2-518),j))
    if not ranked:return np.full((740,W),255,'uint8')
    main=np.uint8(labels==max(ranked)[1])*255
    main=cv.morphologyEx(main,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(29,29)))
    main=cv.dilate(main,cv.getStructuringElement(cv.MORPH_ELLIPSE,(5,5)))
    silhouette=np.maximum.accumulate(main,axis=0)
    return cv.bitwise_not(cv.GaussianBlur(silhouette,(13,13),2.05))
def combine(im,overlay):
    x,y,w,h=cv.boundingRect(overlay[:,:,3])
    if w*h:art.composite(im[y:y+h,x:x+w],overlay[y:y+h,x:x+w])
# Render a fully settled caption mask once, preserving the reference subpixel entrance.
@functools.lru_cache(150)
def caplayer(n):
    a,b,words=next(x for x in lines if x[0]<=n<x[1])
    if a in [594,1373]:n=b-1
    lr=np.zeros((H,W,4),'uint8')
    art.caption(lr,n)
    return lr[1210:1550].copy()
def settled_key(i):
    a,b,words=lines[plan[i]]
    if a in [594,1373]:return b-1
    return min(i,max(max(a,min(t-2 if k else t,b-9))+(5 if g else 3) for k,(t,s,g) in enumerate(words)))
def context(lr,i):
    # Retain the V4 on-screen qualification for the spoken hook.
    if not 43<=i<97:return
    for t,s,sz,col,y in [(43,'Fastest ball record',41,0,119),(46,'Shoaib Akhtar  161.3 km/h',54,1,188)]:
        if i<t:continue
        m,dy=art.caption_mask(s,False,sz)
        h,w=m.shape;z=sat((i-t+1)/6)
        x=(W-w)//2;top=y+dy+round(27*(1-z)**3)
        art.cast(lr,m,[[x,top],[x+w,top],[x+w,top+h],[x,top+h]],col,z,'y',.77 if col else .47)
def compose(im,i,opposite=None):
    rear=any(a<=i<b for a,b,*_ in background)
    if rear:
        hair=crown(im)
        art.matte=lambda n:hair
    out=movement(im,i,opposite)
    if rear or plan[i]>=len(lines):
        lr=np.zeros((H,W,4),'uint8')
        if rear:art.back(lr,i)
        context(lr,i)
        art.front(lr,i)
        combine(out,lr)
    else:
        combine(out[1210:1550],caplayer(settled_key(i)))
    return out
def grab(path,n):
    c=cv.VideoCapture(str(path))
    c.set(cv.CAP_PROP_POS_FRAMES,n)
    ok,p=c.read()
    c.release()
    if not ok:raise ValueError(str(path))
    return p
def as_pic(p,w):
    return Image.fromarray(cv.resize(p,(w,round(w*16/9)),interpolation=cv.INTER_AREA)[:,:,::-1])
def preview(n,say):
    global report
    report=say
    final=D/'Bumrah-Yorker-V5-Final.mp4'
    if final.exists():
        out=grab(final,n)
        compare_edit(final)
        say('Verified the exported picture  /  frame '+str(n),100,as_pic(out,288))
        return
    status('Preview   /   Matching reference typography',10)
    orig=grab(MASTER,31)
    out=grab(OLD,n) if gfx(n) else compose(plate(grab(RAW,n),n),n)
    pair=Image.new('RGB',(1080,960))
    pair.paste(as_pic(orig,540));pair.paste(as_pic(out,540),(540,0))
    pair.save(REVIEW/'Compare.jpg',quality=96)
    status('Hitman    /    Bumrah frame %d'%n,100,pair)

def mixdown(ff,work):
    status('Mixing original Hitman cues with the uncut Bumrah voice',2)
    E=sfx_module()
    total=samples(L)
    E.N=total
    E.bus=np.zeros((total,2))
    E.events=[]
    E.rng=np.random.default_rng(15132014)
    E.tm=np.arange(total)/SR
    E.knock(.18,-14.6,76,.325)
    E.whoosh(1.15,-17.6,False,.15,-.11,.29,.91)
    E.click(2.45,-19.4,.94,-.18,.024)
    E.click(5.63,-21.1,1.19,.17,.026)
    E.ticks(8.63,-23.1,1,.14)
    E.whoosh(18.4,-15.9,False,.274,.015,-.49,.97)
    E.knock(19.45,-18.8,89,.155)
    E.click(20.2,-20.3,.81,-.29)
    E.ticks(22.7,-22.3,.8,-.18)
    E.click(25.13,-18.6,1.06,-.07,.021)
    E.pop(26.55,-22,-.09,.91)
    # Original Foley palette. Offset all subsequent cues to this performance.
    def restraint(k):
        return 5 if 259<k<442 or 780<k<1046 else 2 if 1620<k else 0
    for j,k in enumerate([43,56,71,124,138,260,270,281,295,475,486,495,637,648,659,673,730,748,761,881,897,994,1002,1013,1224,1239,1254,1270,1418,1425,1433,1448]):
        E.click(k+.85,-20.4-restraint(k)-.7*(j%3),[.89,1.06,1.18,.94][j%4],[-.2,.17,.025][j%3],.025)
        if k in [56,124,281,475,637,730,881,1002,1224,1254,1418,1433]:
            E.ticks(k+2.8,-23.4-restraint(k),.88+.06*(j%5),-.13 if j%2 else .16)
            E.knock(k+1.5,-19.4-restraint(k),75+j%16,.19)
    for j,(a,b,w) in enumerate(lines):
        for t,s,g in w:
            if g and t not in [1626,1781]:
                E.click(t+.45,-25.9-restraint(t),.9+(j%5)*.078,.099*(-1)**j,.019,.55)
    for j,k in enumerate(switches):
        if k==1046:continue
        E.whoosh(k-.45,-17.8-restraint(k),False,.234,.02,.45*(-1)**j,.93)
    for j,k in enumerate([67,88,133,244,296,352,368,469,487,627,655,712,733,839,869,890,940,965,986,1011,1189,1219,1242,1384,1412,1436,1491,1647,1711,1734]):
        E.whoosh(k,-20.7-restraint(k),j%2==0,.26+.03*(j%3),.01,.3*(-1)**j,.94)
    for j,k in enumerate([154,183,234,525,594,1046,1158,1309,1373,1498,1625]):
        E.whoosh(k-.4,-18.3-restraint(k),j%2==1,.211,.03,.41*(-1)**j,1.05)
        if k not in [183,594,1373]:E.knock(k+.6,-18.1-restraint(k),76+j%11,.24)
    for j,k in enumerate([167,206,220,1151,1341]):
        E.knock(k,-16.7 if j in [0,4] else -20.7,135+38*(j%3),.125,.11*(-1)**j)
        E.click(k+.16,-23.5,.8+.08*j,.16*(-1)**j,.019,.29)
    E.paper(532,-23,-.19)
    E.click(555,-24.7,1.12,.1,.027)
    E.shutter(1499,-22,-.08,.93)
    for j,k in enumerate([1520,1544,1583]):
        E.ticks(k-.45,-23.1,.96,.08)
        E.knock(k+.1,-17,75+j*6,.21)
        E.click(k+.42,-19.8,1+j*.08,.24*(j-1),.026)
        E.ping(k+1,-26.4,988*2**(j/6),.15)
    E.ping(1724,-29.1,1174.66,.08)
    E.click(1780,-26,1.14,.07,.021,.5)
    with (REVIEW/'Audio-cues.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['sync frame','start','end','cue','level','pan'])
        writer.writerows(sorted(E.events))
    def decode(path,filters,ch):
        cmd=[ff,'-v','error','-nostdin','-i',str(path),'-vn','-map','0:a:0','-af',filters,'-ar',str(SR),'-ac',str(ch),'-f','f32le','pipe:1']
        pcm=sp.check_output(cmd,**runopts)
        return np.frombuffer(pcm,dtype='<f4').reshape(-1,ch).copy()
    voice=decode(RAW,'highpass=f=68,acompressor=threshold=0.125:ratio=2.35:attack=6:release=85:makeup=1.25',1)
    if abs(len(voice)-total)>SR*.13:raise ValueError('Voice duration')
    voice=np.pad(voice[:total],((0,max(0,total-len(voice))),(0,0)))
    voice*=min(8,.157/(np.std(voice)+1e-7))
    music=decode(A.parent/'Score-V2'/'Music.wav','atempo=%.8f'%(1718/1790),2)
    music=np.pad(music[:total],((0,max(0,total-len(music))),(0,0)))
    music*=min(2,.014/(np.std(music)+1.e-7))
    music*=np.interp(E.tm,[0,7.8,9.4,18.7,20,25.9,28.8,34.55,36,40.6,46,52.8,54.1,54.75,57.2,59,59.71],[.97,.93,.73,.77,.95,.74,.46,.48,.78,1.13,1.02,1.08,.35,.17,.89,.72,0])[:,None]
    fx=E.bus
    fx*=min(1.35,.030/(np.std(fx)+.000001),.60/max(.01,np.max(np.abs(fx))))
    bed='Hitman V4 engine  /  %d synced Foley events  /  Score V2 instrumental'%len(E.events)
    mix=voice+music+fx
    mix[:240]*=np.linspace(0,1,240)[:,None];mix[-960:]*=np.linspace(1,0,960)[:,None]
    target=work/'Mix.wav'
    sp.run([ff,'-v','error','-nostdin','-f','f32le','-ar','48000','-ac','2','-i','pipe:0','-af','aresample=192000,alimiter=limit=0.736:attack=4:release=70:level=0:latency=1,aresample=48000,atrim=end_sample=%d'%total,'-c:a','pcm_s16le',str(target)],input=mix.astype('<f4').tobytes(),check=True,**runopts)
    return target,bed

def verify(ff,tmp,plan,cuts,bed,source_grid,original_audio):
    status("Checking the exported MP4  /  0 of 1,790",86)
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
    starts=[0,22,54,122,277,1222,1431,1721]
    checkcuts=[106,154,183,234,272,444,525,594,605,779,1046,1158,1309,1373,1397,1498,1632]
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
            if n and diff>36 and plan[n-1]==i and i!=-1 and n not in switches:alerts.append(('jump',n))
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
            if 0<=i<len(lines) and n>groups[i][0]+2 and bright<3:alerts.append(('text',n))
            writer.writerow([n,round(clock(n),4),'original graphics' if i<0 else ' / '.join(groups[i][3]),round(float(diff),3),bright,round(sm.mean(),2)])
            if n in picks:
                col=picks.index(n)%8
                row=picks.index(n)//8
                contact.paste(Image.fromarray(cv2.resize(p,(198,352),interpolation=cv2.INTER_AREA)[:,:,::-1]),(col*198,row*376))
                ImageDraw.Draw(contact).text((col*198+10,row*376+353),'%04d   %.2f s'%(n,clock(n)),font=ImageFont.truetype(str(UI),16),fill='white')
            n+=1
            if n%360==0:status("Checking frames | %d / %d"%(n,N),86+13*n/N)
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
    report='1790 frames decoded / 1080 x 1920 / %.5f fps\nAudio %.4f s / video %.4f s / peak %.2f dBFS\n%s\nGraphic frames %s\nReview flags %s'%(RATE,len(data)/SR,L,20*math.log10(float(np.max(np.abs(data)))),bed,cuts,alerts[:18])
    report+='\nMax frame delta %.2f / 255, mean %.2f, max audio offset %.3f ms'%(max(mae),np.mean(mae),max(abs(x) for x in xcorr)/48.)

    # Measure the channel peaks and true peak at 4x oversampling after AAC.
    loud=sp.run([ff,'-loglevel','info','-nostats','-nostdin','-i',str(tmp),'-map','0:a:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stderr=sp.PIPE,stdout=sp.DEVNULL,**runopts).stderr.decode('utf-8','ignore').split('Summary:')[-1]
    import re
    true=float(re.search(r'Peak:\s+(-?[\d.]+)',loud).group(1))
    lufs=float(re.search(r'I:\s+(-?[\d.]+)',loud).group(1))
    report+='\nAAC stereo    /    %.1f LUFS    /    %.1f dBTP'%(lufs,true)
    (REVIEW/'Audio-measurement.txt').write_text(loud,encoding='utf8')
    if true>-.5: raise ValueError('Check true peak %.2f'%true)
    (REVIEW/'QC.txt').write_text(report,encoding='utf8')
    return report



def export(say):
    global report
    report=say
    ff=ffmpeg()
    dest=D/'Bumrah-Yorker-V5-Final.mp4'
    if dest.exists():dest=D/('Bumrah-Yorker-V5-Final-'+time.strftime('%H%M%S')+'.mp4')
    status('Reading original camera switches',1)
    alt={}
    cap=cv.VideoCapture(str(RAW))
    for k in switches:
        cap.set(cv.CAP_PROP_POS_FRAMES,k-1)
        for i in (k-1,k):
            ok,p=cap.read()
            if not ok:raise ValueError('Cut '+str(k))
            alt[i]=plate(p,i)
    cap.release()
    with tempfile.TemporaryDirectory(dir=D,prefix='Picture-') as folder:
        work=Path(folder)
        wav,bed=mixdown(ff,work)
        status('Compositing  /  1,790 frames  /  '+bed,4)
        tmp=work/'NewPortrait.mp4'
        cmd=[ff,'-loglevel','error','-nostdin','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','pipe:0','-i',str(wav),'-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-c:v','libx264','-crf','16','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g','45','-video_track_timescale','30000','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','%.8f'%L,str(tmp)]
        source_grid=np.empty((N,240,135,3),dtype=np.uint8)
        raw=cv.VideoCapture(str(RAW));old=cv.VideoCapture(str(OLD))
        for source in (raw,old):
            if not source.isOpened() or abs(source.get(cv.CAP_PROP_FPS)-RATE)>.01:raise ValueError('Source error')
        checks=[0,8,26,33,54,74,94,106,119,131,149,158,226,250,264,279,308,328,375,398,443,478,505,522,588,595,620,645,686,761,796,872,902,945,1028,1048,1091,1168,1229,1283,1343,1404,1460,1483,1501,1555,1615,1633,1689,1738,1763,1788]
        board=Image.new('RGB',(8*144,7*273),'#10151b')
        label=ImageDraw.Draw(board)
        font=ImageFont.truetype(str(UI),11)
        with (REVIEW/'Encoder.log').open('wb') as logfile:
            proc=sp.Popen(cmd,stdin=sp.PIPE,stderr=logfile,**runopts)
            try:
                # Start the wall graphic at the original A/B switch. Use the
                # fully opaque frames of the insert instead of the baked transition.
                wall=[]
                wallsource=cv.VideoCapture(str(OLD))
                wallsource.set(cv.CAP_PROP_POS_FRAMES,1051)
                for _ in range(13):
                    ok,wt=wallsource.read()
                    if not ok:raise ValueError("Wall insert")
                    wall.append(wt)
                wallsource.release()
                for n,i in enumerate(plan):
                    if not raw.grab() or not old.grab():raise ValueError('Source stopped at '+str(n))
                    if i==-1:
                        ok,out=old.retrieve()
                        if not ok or out.shape[:2]!=(H,W):raise ValueError('Graphic '+str(n))
                        if 1046<=n<1063:
                            x=(n-1046)*12/17
                            q=math.floor(x)
                            out=cv.addWeighted(wall[q],1-(x-q),wall[q+1],x-q,0)
                        if n==1157:
                            out=cv.warpAffine(last_wall,cv.getRotationMatrix2D((540,840),0,1.005),(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
                        if n==1156:last_wall=out.copy()
                    else:
                        ok,p=raw.retrieve()
                        if not ok:raise ValueError('Camera '+str(n))
                        k=min(switches,key=lambda c:abs(n+.5-c))
                        out=compose(plate(p,n),n,alt[k if n<k else k-1] if abs(n+.5-k)<4 else None)
                    if n in checks:
                        j=checks.index(n)
                        x=(j%8)*144;y=(j//8)*273
                        board.paste(as_pic(out,144),(x,y))
                        label.text((x+6,y+256),'F %04d     %.2f s'%(n,n/RATE),fill='#ffda63',font=font)
                        if j%8==7 or n==checks[-1]:board.save(REVIEW/'Board.jpg',quality=95)
                        if n in (33,375,645,902,1283,1460,1689,1788):
                            cv.imwrite(str(REVIEW/('Frame-%04d.jpg'%n)),out,[cv.IMWRITE_JPEG_QUALITY,96])
                    source_grid[n]=cv.resize(out,(135,240),interpolation=cv.INTER_AREA)
                    proc.stdin.write(memoryview(np.ascontiguousarray(out)))
                    if n%75==0:status('Rendering  /  %d of %d frames  /  %d%%'%(n,N,n*100/N),4+82*n/N,as_pic(out,320))
            finally:
                raw.release();old.release()
                proc.stdin.close()
                proc.wait()
        if proc.returncode!=0:raise RuntimeError((REVIEW/'Encoder.log').read_text(errors='replace')[-500:])
        qc=verify(ff,tmp,plan,cuts,bed,source_grid,wav)
        if dest.exists():raise FileExistsError(dest.name)
        tmp.rename(dest)
        status(dest.name+'\n'+qc,100,Image.open(REVIEW/'Review.jpg'))

def compare_edit(movie):
    pairs=[(6,6,'Opening'),(32,33,'Typography'),(164,106,'Motion blur'),(106,254,'Captions'),(222,310,'Perspective'),(1306,1284,'Payoff')]
    doc=Image.new('RGB',(2*6*149,360),'#10151b')
    draw=ImageDraw.Draw(doc)
    small=ImageFont.truetype(str(UI),15)
    large=ImageFont.truetype(str(UI),18)
    for j,(a,b,title) in enumerate(pairs):
        for row,(c,path) in enumerate(((a,MASTER),(b,movie))):
            x=14+296*j
            y=20
            if row==0:
                draw.text((x,y-7),title.upper(),font=small,fill='#ffd843')
                draw.text((x,314),'HITMAN',font=small,fill='#b5c0c8')
                draw.text((x+143,314),'BUMRAH',font=small,fill='#ffd843')
            shot=as_pic(grab(path,c),140)
            doc.paste(shot,(x+row*143,46))
    doc=doc.crop((0,0,doc.width,355))
    doc.save(REVIEW/'Style-match.jpg',quality=96)
    # Audio comparison of the measured reference, dialogue and delivery.
    ff=ffmpeg()
    def tone(path):
        pcm=sp.check_output([ff,'-nostdin','-v','error','-i',str(path),'-map','0:a:0','-ac','1','-ar','24000','-f','f32le','-'],**runopts)
        return np.frombuffer(pcm,'<f4')
    clean=tone(RAW)
    target=tone(movie)
    reference=tone(MASTER)
    dur=min(len(target),len(clean))
    import csv
    table=[]
    for t in range(0,dur-9600,9600):
        pad=1600
        start=t+pad
        s=clean[start:t+9600-pad]
        v=target[t:t+9600]
        r=cv.matchTemplate(v[None,:],s[None,:],cv.TM_CCOEFF_NORMED)
        shift=(np.argmax(r)-pad)/24
        table.append([round(start/24000,3),round(shift,3),round(float(np.max(r)),4)])
    with (REVIEW/'Voice-alignment.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['second','delay_ms','similarity']);w.writerows(table)
    def db(z):return round(20*np.log10(max(1e-8,float(np.sqrt(np.mean(z*z))))),1)
    lines2=['Voice sync    /    raw recording against the final MP4',str(len(table))+' windows    /    maximum absolute lag   '+str(max(abs(i[1]) for i in table if i[2]>.5))+' ms','Minimum voice correlation    '+str(min(i[2] for i in table)),'Reference mono RMS   '+str(db(reference))+' dBFS      •      Export mono RMS    '+str(db(target))+' dBFS']
    art2=Image.new('RGB',(880,215),'#10151b')
    ImageDraw.Draw(art2).multiline_text((23,22),'\n'.join(lines2),fill='#ffda63',font=large,spacing=13)
    art2.save(REVIEW/'Voice.png')
