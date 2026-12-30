from pathlib import Path
import csv
here=Path(__file__).resolve().parent
duration=1718*1001/30000
# Seconds, story intensity, musical energy, story cue, orchestration
points=[
(0,6,5,'Hook','D pedal, first felt-piano note'),
(1.134,8,6,'Catch ki taraf','Short bass gesture, pocket for the bat'),
(1.77,8.3,2,'Freeze','E hangs above the suspended ball'),
(2.636,7,4,'Agar pakad liya hota','D pulse returns'),
(4.04,7.4,6,'Hitman?','F over D minor'),
(5.472,4,3,'Parivaar','Warm Bbmaj7 and Fadd9'),
(8.242,4.5,4,'Bachpan','Pizzicato and felt keys'),
(9.93,5,5,'Practice','Answering phrase on two strings'),
(10.911,3.6,3,'Paise ki tangi','Leave the bass out'),
(12.9,3,2,'Mushkil','Quiet Dm9, slow bowed texture'),
(13.614,4,3,'Chacha ki madad','Gm7, upward piano phrase'),
(15.115,5.5,3.2,'Training fees','Coin sounds above A suspended'),
(16.583,6.4,5.8,'Match ki shuruaat','Low string ostinato, soft tom'),
(17.017,6.7,6,'Match ticket','Air around the ticket sound'),
(19.653,6.3,5.4,'Wapsi','Layered Bb and G minor'),
(22.489,7.4,7,'4 runs','D minor over A, heartbeat'),
(23.19,8,7.7,'Ball hawa mein','Brief space for the willow contact'),
(24.5,8.8,8.1,'Third man','High strings over Gm9'),
(26.35,9.5,8.7,'Catch ka intezaar','Suspended tension, remove drums'),
(27.36,9,0,'Drop se pehle','Musical rest, keep the voice'),
(27.73,7.3,0,'Catch drop','Let the contact sound through'),
(28.295,6.3,5.7,'Ek aur chance','Fadd9 opens up'),
(30.43,5.5,4.9,'Time lekar','Muted piano and cello pulse'),
(31.665,6.8,6.5,'Century','Bbmaj7, restrained toms'),
(33.22,7.7,7.8,'Boundaries','Short rising strings and a low pulse'),
(35.135,10,9.5,'264 runs','F major release and wide strings'),
(36.82,8.9,7.3,'173 balls','Chord tail with crowd'),
(37.304,4,0.2,'Socho','Percussion cuts out'),
(38.05,4.8,2.5,'4 runs par','Opening piano returns'),
(40.374,5.8,4.4,'Lekin','Soft crescendo'),
(41.32,7.2,6,'ODI','Bb to C'),
(42.84,9.5,9,'World record','F, warm brass and strings'),
(44.711,6.1,5,'Sri Lanka ki baari','Dm7 and muted pluck'),
(47.08,6.6,5.7,'251','Gm7, low pulse'),
(49.15,6.9,5,'All out','Sustain across the existing cut'),
(49.45,7.4,6,'Akele Rohit','Bass comes forward'),
(51.31,8.1,7.3,'Poori team se','C sus4, top line rising'),
(52.12,9.2,8.4,'13 run zyada','F major payoff'),
(53.587,4.5,3.5,'Favourite inning','Return to soft keys'),
(55.75,3.8,2.7,'Comment','Warm final chord'),
(56.7,3.1,2.1,'Zaroor batana','Let the last note decay'),
(duration,2,0,'End','Complete fade')]
if __name__=='__main__':
 with (here/'Scene-cues.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['Start (seconds)','End (seconds)','Story intensity / 10','Music energy / 10','Scene','Score direction'])
  for j,t in enumerate(points[:-1]):w.writerow([t[0],round(points[j+1][0],3),*t[1:]])

