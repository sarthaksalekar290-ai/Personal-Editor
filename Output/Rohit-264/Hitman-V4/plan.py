# -*- coding: utf-8 -*-
from pathlib import Path
import csv,json
home=Path(__file__).resolve().parent
fps=30000/1001
N=1718
cuts=[0,164,327,407,497,565,674,848,912,996,1118,1340,1398,1482,1606,N]
# All intervals half-open. Colour key * is for the handwritten word.
# First word onset in each new row closes the previous group.
lines=[
(0,'Agar *Sri_Lanka ne',[.35,.91]),
(1.04,'woh *catch',[1.28]),
(1.59,'*pakad liya hota',[1.85,2.03]),
(2.39,'toh *aaj',[2.69]),
(3.02,'*Rohit Sharma',[3.43]),
(3.93,'*Hitman nahi kehlate',[4.58,4.88]),
(5.24,'*Rohit Sharma',[5.53]),
(5.83,'ek *middle-class',[6]),
(6.68,'*parivaar se aate the',[7.08,7.23,7.47]),
(7.75,'jahaan unko',[8.08]),
(8.4,'*bachpan se hi',[8.84,8.99]),
(9.18,'*cricket ka',[9.72]),
(10.02,'bahut bada *shauk tha',[10.29,10.58,10.84]),
(10.91,'Lekin unke',[11.18]),
(11.55,'*family mein thodi',[11.94,12.14]),
(12.52,'paison ki *tangi thi',[12.95,13.06,13.38]),
(13.59,'Isliye unke *chacha ne',[13.94,14.23,14.68]),
(15.08,'paise *udhaar liye the',[15.5,15.99,16.24]),
(16.42,'Phir *aaya',[16.63]),
(17.00,'13 November 2014', [17.35,17.91]),
(18.31,'ka *match',[18.45]),
(18.85,'jahaan *Rohit',[19.12]),
(19.73,'*Sri_Lanka ke against',[20.42,20.60]),
(21.21,'khelne *wapas aa gaye',[21.65,22,22.16]),
(22.37,'*4 run par',[22.68,23]),
(23.27,'ball *hawa mein uthi',[23.62,23.94,24.09]),
(24.49,'ek *player ke paas',[24.83,25.21,25.43]),
(25.79,'*pahunchi',[]),
(26.46,'but woh *catch',[26.94,27.13]),
(27.46,'*nahi pakad paaya',[27.65,27.96]),
(28.19,'*Rohit ko',[28.58]),
(28.83,'aur ek *chance',[29.15,29.57]),
(30.00,'mil gaya',[30.2]),
(30.34,'Pehle unhone',[30.58]),
(30.98,'*time lekar',[31.35]),
(31.71,'*century poori ki',[32.42,32.89]),
(33.22,'Aur phir *boundaries',[33.43,33.7]),
(34.31,'lagate *lagate',[34.74]),
(35.15,'264 runs tak',[35.96,36.39]),
(36.58,'*pahunch gaye',[37]),
(37.29,'*Socho',[]),
(38.03,'*4 runs par',[38.36,38.68]),
(38.89,'woh *out ho sakte the',[39.14,39.47,39.62,39.91]),
(40.36,'lekin *unhone',[40.74]),
(41.32,'ek *ODI ka',[41.51,42.31]),
(42.49,'*world record',[42.86]),
(43.48,'*set kar diya',[43.69,43.91]),
(44.68,'Aur jab',[45.08]),
(45.44,'*Sri_Lanka ki baari aayi',[45.97,46.11,46.33]),
(46.72,'toh *woh',[47]),
(47.51,'251 par hi',[48.28,48.47]),
(48.62,'*all_out',[]),
(49.48,'Matlab *Rohit',[49.92]),
(50.23,'Sharma ji ne',[50.55,50.77]),
(51.26,'unke poore *team se bhi',[51.55,51.98,52.22,52.35]),
(52.5,'*zyada runs banaye the',[52.85,53.09,53.41]),
(53.54,'Tumhari *favourite',[54.04]),
(54.52,'*Rohit inning',[54.86]),
(55.1,'kaunsi *hai?',[55.53]),
(55.69,'Mujhe *comment mein',[56,56.36]),
(56.53,'zaroor *batana.',[56.94])]
F=lambda t:round(t*fps)
captions=[(F(a),F(lines[k+1][0]) if k+1<len(lines) else N,[(F(t),s.strip('*').replace('_',' '),int(s.startswith('*'))) for s,t in zip(txt.split(),[a]+ticks)]) for k,(a,txt,ticks) in enumerate(lines)]
assert all(len(s.split())==len(t)+1 for _,s,t in lines)
gfx=[('suspense',34,79),('practice',247,327),('fees',408,497),('ticket',510,589),('thirdman',695,848),('milestones',949,1118),('margin',1411,1606)]
story=[
(0,'A','Hook • pull 1.18 to 1.02','Sri Lanka behind hair, near Agar / ne','Air at first tilt','No context yet. First phrase begins immediately.'),
(34,'A / suspense','Aerial ball • hold at f52','Unfinished arc and a white seam, no score','Wood, then air stops','Keep the catch unresolved.'),
(79,'A','Question • shallow push','Hitman? and a 2013 context line from f115','Muted weight','Voice speculates. Separate earlier nickname from 2014 record.'),
(164,'B','Family • calm','Middle class and parivaar on a fresh axis','Room','Let the new angle carry the setup.'),
(247,'B / practice','Childhood • roll','Bat, ball and net in late sun','Bounce','Give the childhood line a physical object.'),
(327,'B','Family finances • slow drift','Hold white and gold mixed lines','Room','Pause on the difficulty before showing help.'),
(408,'B / fees','Help • overhead','Bat edge, training page, rupee coins settle at f454','Paper and small metal tick','No amount or false family image.'),
(497,'A','Return • match cut','Phir aaya','Room','A brief look to the lens.'),
(510,'A / ticket','Date • match pass lands at f524','Eden Gardens, 13 November 2014, India vs Sri Lanka','Card','Date and opponent on one object.'),
(589,'A','Comeback • push in','Mixed line, wapas on the near plane','Room','Keep face above gesture.'),
(674,'B','4 runs • hold','Number on jersey area','Light hit','Do not reveal final score.'),
(695,'B / thirdman','Catch • lift, slow near f767, fall at f823','Abstract field marker, third man, Thisara Perera, same frozen ball','Bat, intake, grass','Name shown as context. Voice says ek player.'),
(848,'A','Second chance • release','Chance snaps into the pullback','Room','Return to presenter at the change of fortune.'),
(912,'B','Pace resets • steady','Pehle unhone time lekar','Room','Hold for century cue.'),
(949,'B / milestones','Acceleration • changing scoreboard','100 in 100, boundaries build, 264 in 173 at f1067','Scoreboard, cut of bat, low crowd','Only established milestones. No fictional ball log.'),
(1118,'A','Recall • push and pause','Socho, 4 runs and out?','Room','Let question sit before celebrating.'),
(1210,'A','Record • widen for hand','ODI and World record in two planes','Low impact resolves','Rebuild the meaning on the face.'),
(1340,'B','Opponent • measured','Sri Lanka returns on B','Room','Give the opposing team its own introduction.'),
(1411,'B / margin','Comparison • shared scale','251 stops before 264. Gap highlights at f1568','Latch, one soft pulse','13 runs is a comparison with Rohit alone.'),
(1606,'A','CTA • steady eye contact','Favourite inning, then comment. Stable last word.','Room','One question, no competing animation.')]
def clock(i):
 ms=round(i/fps*1000)
 return f'00:00:{ms//1000:02},{ms%1000:03}'
def plain(ws):return ' '.join(s for _,s,c in ws)
if __name__=='__main__':
 with (home/'Dialogue.srt').open('w',encoding='utf-8') as f:
  for j,(a,b,ws) in enumerate(captions):
   print(f'{j+1}\n{clock(a)} --> {clock(b)}\n{plain(ws)}\n',file=f)
 with (home/'Storyboard.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['Second','First frame','Last frame','Spoken group','Source and graphic','Camera and pace','Design','Sound','Risk and decision'])
  marks=set([F(i) for i in range(58)]+[e[0] for e in story]+cuts+[N])
  for a,b in zip(sorted(marks),sorted(marks)[1:]):
   st=[s for s in story if s[0]<=a][-1]
   w.writerow([round(a/fps,3),a,b-1,' / '.join(plain(words) for start,end,words in captions if end>a and start<b),*st[1:]])
 print(len(captions),N,N/fps)

