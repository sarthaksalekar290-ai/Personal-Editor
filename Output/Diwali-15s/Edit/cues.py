# Frame numbers are inclusive at 30 fps. Lines are separate editable perspective planes.
# In, last, words, left X, top Y, ink width, slope, colour, entry direction, duration, depth.
# B sits behind the hair, M is the middle distance, N is furthest toward the camera.
lines = [
 (2,37,'Diwali',78,218,487,-.082,'gold','left',7,'B'),
 (12,37,'kyun',96,378,245,-.09,'white','left',6,'B'),
 (16,37,'manate',96,1115,583,-.128,'white','left',8,'N'),
 (24,37,'hain?',122,1252,407,-.128,'gold','down',7,'N'),
 (101,179,'Ram ji',78,308,343,-.085,'white','left',7,'B'),
 (116,179,'jab',95,435,190,-.085,'white','left',6,'B'),
 (124,179,'14',79,1124,300,-.075,'gold','down',9,'N'),
 (133,179,'saal ke',399,1127,329,-.075,'white','right',7,'M'),
 (141,179,'vanvaas',391,1214,493,-.075,'gold','right',8,'N'),
 (152,179,'mein gaye the',386,1324,462,-.075,'white','down',7,'M'),
 (185,252,'aur',93,194,185,-.065,'white','left',5,'B'),
 (195,252,'woh jo',82,289,349,-.065,'white','left',6,'B'),
 (203,252,'wapas',80,384,306,-.065,'white','left',6,'B'),
 (215,252,'Ayodhya',90,1153,771,-.105,'gold','left',10,'N'),
 (233,252,'laute',372,1343,391,-.105,'white','down',7,'M'),
 (396,449,'roshni',74,245,443,-.09,'gold','left',8,'B'),
 (411,449,'ka',95,382,126,-.09,'white','left',6,'B'),
 (417,449,'tyohar',98,1099,673,-.116,'gold','left',9,'N'),
 (427,449,'kaha',128,1335,277,-.116,'white','down',5,'M'),
 (434,449,'jaata hai.',436,1295,396,-.116,'white','right',6,'M'),
]
# Supporting captions. Words enter at their spoken frames and share a baseline.
subtitles=[
 (38,63,[(38,'Yeh toh'),(45,'aap'),(54,'sabko')]),
 (64,84,[(64,'pata hoga')]),
 (85,100,[(85,'ki')]),
 (258,298,[(258,'toh wahaan'),(276,'ki janta ne')]),
 (299,322,[(299,'unka swagat')]),
 (323,345,[(323,'diya'),(332,'jala ke')]),
 (346,357,[(346,'kiya tha.')]),
 (361,395,[(361,'Isiliye'),(373,'Diwali ko')])]
# Complete alternative SRT. Turn off the animated titles before enabling this track.
transcript=[
 (2,38,'Diwali kyun manate hain?'),(38,64,'Yeh toh aap sabko'),(64,85,'pata hoga'),(85,124,'ki Ram ji jab'),
 (124,180,'14 saal ke vanvaas mein gaye the,'),(185,215,'aur woh jo wapas'),(215,253,'Ayodhya laute,'),
 (258,299,'toh wahaan ki janta ne'),(299,323,'unka swagat'),(323,358,'diya jala ke kiya tha.'),
 (361,396,'Isiliye Diwali ko'),(396,450,'roshni ka tyohar kaha jaata hai.')]
def source(f):
 return f+4*(f>=180)+5*(f>=358)

