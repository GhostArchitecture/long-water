"""Very rares: all twenty (21-22, 43-44, 70-72, 96-97, 115-116, 133-134, 146-147, 160-164).
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr,brimhat,skirt
from set2 import hip
from set_w1 import cape,PEWTER,BRASS,CANAL

GOLD=['#3A2608','#8A6418','#C89A30','#F2D272','#FFF6C8']
STEEL=['#14181C','#5A626C','#8A929C','#C6CCD4','#FFFFFF']
NICKEL=['#22262A','#7A8088','#A8AEB6','#D6DCE2','#FFFFFF']
WALNUT=['#1A0E06','#4A2C14','#66401E','#865A2C']
SPRUCE=['#4A3418','#B8925A','#D6B278','#F0D29C']
MUSLIN=['#5A5444','#D8D0B8','#ECE6D0','#FAF6E8']
VERD=['#0A2A20','#2A6E54','#46967A','#7CC4A6']
def pendant(g,f=(10,3),s=(14,3)):return {'f':[f[0],f[1],g,'o'],'b':[f[0],f[1],g,'u'],'s':[s[0],s[1],g,'o']}

# 21 The First Blaze: a slab of bark with three axe cuts, wired to hang at the chest
p=Piece().mat('b',['#140C06','#3E2814','#56381C','#704A26'],'grain').mat('c',['#6A5232','#D8BE8A','#ECD6A6','#FFF0C8']).mat('i',IRON)
add({'id':'c21','cat':21,'n':'The First Blaze','slot':'trinket','tier':3,'pal':p.pal,'layers':pendant(p.grid("..i..",".i.i.","bbbbb","bcCcb","bbbbb","bcCcb","bbbbb","bcCcb","bbbbb"))})

# 22 Pathfinder's cloak: wool in autumn ground colours, leaf-shaped patches across the back
p=Piece().mat('a',['#2A1A0A','#6A4A22','#86602E','#A6783C'],'wool').mat('r',['#3A0E06','#8E3416','#B24A1E','#D2683A']).mat('o',['#1E2410','#4E5A26','#667434','#828E46']).mat('y',['#4A3606','#B08A26','#CEA83C','#E8C25A'])
L=cape(p,'a',16)
LB=["........................","..rr.............oo.....",".rrrr...........oooo....","..rr.....yy......oo.....","........yyyy............","....oo...yy.........rr..","...oooo............rrrr.","....oo.......rr.....rr..","............rrrr........","...yy.........rr........","..yyyy...........yy.....","...yy...........yyyy....",".................yy.....","......rr................",".....rrrr...............","......rr................"]
L['b']=[L['b'],[0,2,p.grid(*LB),'o']]
add({'id':'c22','cat':22,'n':"Pathfinder's cloak",'slot':'cloak','tier':3,'pal':p.pal,'layers':L})

# 43 Upriver Pole of the Order: a long pole bound in brass, a landing engraved on every band
p=Piece().mat('w',ASH,'grain').mat('b',BRASS).mat('i',IRON)
cv=canvas(5,50)
for yy in range(0,46):put(cv,1,yy,'w');put(cv,2,yy,'w')
for yy in range(2,44,5):
    for xx in (0,1,2,3):put(cv,xx,yy,'b')
stamp(cv,["iiii",".ii.",".ii.",".#.."],0,46)
pf=p.grid(*rows(cv))
cs=canvas(30,44);pole(cs,28,0,4,38,'w')
for (x,y) in bres(28,0,4,38)[2::6]:put(cs,x,y,'b');put(cs,x+1,y,'b');put(cs,x-1,y,'b')
stamp(cs,["ii.","i..","#.."],1,39)
ps=p.grid(*rows(cs))
add({'id':'c43','cat':43,'n':'Upriver Pole of the Order','slot':'weapon','tier':3,'pal':p.pal,'layers':{'f':[-3,-32,pf,'h'],'b':[-3,-32,pf,'u'],'s':[-4,-30,ps,'h']}})

# 44 Walnut-cased compass: brass in a walnut case, two needles, one red for north, one blue for home
p=Piece().mat('w',WALNUT,'grain').mat('b',BRASS).mat('f',['#5A5444','#E8E0CC','#F4EEDE','#FFFFFF']).mat('r',['#3A0606','#9E1E1A','#C8322A','#E8564A']).mat('u',['#06142A','#1E4482','#2E5EA8','#4A7CCA'])
cp=p.grid("wwwwwww","wbbbbbw","wbffrbw","wbfrffw","wbuffbw","wbbbbbw","wwwwwww")
add({'id':'c44','cat':44,'n':'Walnut-cased compass','slot':'trinket','tier':3,'pal':p.pal,'layers':hip(cp,(15,7),(2,7),(12,7))})

# 70 Key to the Held Gate: an iron key furred with green, on a chain
p=Piece().mat('i',IRON).mat('g',VERD)
ky=p.grid("..i..","..i..",".iii.","igggi","ig.gi","igggi",".iii.","..g..","..i..","..g..","..ii.","..ig.","..ii.")
add({'id':'c70','cat':70,'n':'Key to the Held Gate','slot':'trinket','tier':3,'pal':p.pal,'layers':hip(ky,(16,4),(2,4),(13,4))})

# 71 Boots of the Twelve-Mile Level: dark boots, a thin waterline stitched round each
p=Piece().mat('l',['#04060A','#10141E','#1A202C','#283040']).mat('w',['#163E54','#2E6A8A','#5AA0C4','#7CC0E0'])
lo,ls,lb,ll=p.mats['l'][0][:4];wo,ws,wb,wl=p.mats['w'][0][:4]
add({'id':'c71','cat':71,'n':'Boots of the Twelve-Mile Level','slot':'boots','tier':3,'pal':p.pal,'remap':remap(
 (17,20,{'Y':lo,'T':lb+ll+lb,'t':ls}),(21,21,{'Y':wo,'T':wl,'t':wb}),(22,24,{'Z':lo,'B':lb+ll+lb,'b':ls}))})

# 72 Greatcoat of the Upper Level: long grey coat, its cape lined with water-blue silk
p=Piece().mat('g',['#202226','#50545A','#686C74','#888C94'],'wool').mat('l',['#12364A','#3A86A8','#5AA6C6','#8ACAE4'],'sheen')
L=cape(p,'g',17)
CF=["..gggggg........gggggg..",".lgggggggl....lgggggggl.",".gggggggg......gggggggg.",".llllllll......llllllll."]
CB=["...gggggggggggggggggg...",".lggggggggggggggggggggl.",".gggggggggggggggggggggg.",".llllllllllllllllllllll."]
CS=["......gggggg....","....lggggggggl..","...gggggggggggg.","...llllllllllll."]
L['f']=L['f']+[[0,0,p.grid(*CF),'o']];L['b']=[L['b'],[0,0,p.grid(*CB),'o']];L['s']=[L['s'],[2,0,p.grid(*CS),'o']]
add({'id':'c72','cat':72,'n':'Greatcoat of the Upper Level','slot':'cloak','tier':3,'pal':p.pal,'layers':L})

# 96 Muslin wing cloak: unbleached muslin stretched on spruce ribs, spread from the shoulders like wings
p=Piece().mat('m',MUSLIN,'grain').mat('w',SPRUCE)
cv=canvas(40,15)
for r in range(15):
    L=max(0,8-3*r) if r<3 else (0 if r<7 else min(20,(r-6)*3))
    for c in range(L,20):put(cv,c,r,'m');put(cv,39-c,r,'m')
for (x1,y1) in ((0,3),(1,7),(4,10),(10,13),(16,14)):
    for (x,y) in bres(17,1,x1,y1):put(cv,x,y,'w');put(cv,39-x,y,'w')
WB=[''.join(r) for r in cv]
for r in (0,1):
    for c in range(14,26):cv[r][c]='.'
WB=[''.join(r) for r in cv]
WS=[('m'*min(12,3+r) if r<9 else 'm'*max(2,12-(r-8))).rjust(12,'.').ljust(16,'.') for r in range(16)]
add({'id':'c96','cat':96,'n':'Muslin wing cloak','slot':'cloak','tier':3,'anchor':'head','pal':p.pal,'layers':{'f':[[-10,18,p.grid(*WB),'u']],'b':[-10,18,p.grid(*WB),'o'],'s':[-2,18,p.grid(*WS),'u']}})

# 97 Register bell: a brass bell from a cash drawer, on its bracket
p=Piece().mat('b',BRASS).mat('i',IRON)
rb=p.grid("iiii...","...i...","..bbb..",".bbBbb.",".bbbbb.","bbbbbbb","...#...")
add({'id':'c97','cat':97,'n':'Register bell','slot':'trinket','tier':3,'pal':p.pal,'layers':hip(rb,(15,7),(2,7),(12,7))})

# 115 Regimental drum: painted blue, a gold eagle and laurel, rope tensioned, carried by its sling
p=Piece().mat('d',['#06122A','#16306A','#20428C','#3058AE']).mat('g',GOLD).mat('r',['#3A2C14','#C8B48A','#DCCAA2','#F0E2C0']).mat('h',['#2A0606','#7A1414','#A0201E','#C63A30']).mat('l',LEATHER)
dr=p.grid("..l......",".l.......","hhhhhhhhh","hHhhhhhhh","rdrdrdrdr","drgggdrdr","rdrgrdrdr","drdrdrdrd","hhhhhhhhh","hhhhhhhhh")
add({'id':'c115','cat':115,'n':'Regimental drum','slot':'weapon','tier':3,'pal':p.pal,'layers':held(dr,1,0,dr,1,0)})

# 116 Dress hat: black felt, one side of the brim pinned up, a black plume
p=Piece().mat('f',['#040404','#141416','#1E1E22','#2E2E34'],'sheen').mat('b',['#020202','#0A0A0C','#121214','#1C1C20']).mat('u',['#040404','#101012','#18181C','#222228']).mat('p',['#020204','#0E0E14','#1A1A24','#2A2A38']).mat('g',GOLD)
L=brimhat(p,12,6,24,sag=0,band=True,crease=True,low=0)
dx,dy=L['f'][0],L['f'][1]
L['f']=[L['f'],[dx+17,dy+1,p.grid("..pp","pppp","pppp","fff.","fgf.","fff."),'h'],[dx-1,dy-3,p.grid(".pp..","ppppp","pppPp",".pppp","..ppp"),'h']]
add({'id':'c116','cat':116,'n':'Dress hat','slot':'head','tier':3,'pal':p.pal,'layers':L})

# 133 Engraved exhibition rifle: nickel plate over every inch, scrollwork cut into it
p=Piece().mat('n',NICKEL).mat('w',WALNUT,'grain').mat('k',['#3A4048','#5A6068','#6E747C','#868C94'])
cv=canvas(5,46)
for yy in range(0,28):put(cv,2,yy,'n')
for yy in range(28,46):
    for xx in ([2] if yy<31 else [1,2] if yy<36 else [1,2,3]):put(cv,xx,yy,'w')
for yy in (28,29,30):put(cv,1,yy,'n');put(cv,3,yy,'n')
put(cv,2,29,'k');put(cv,1,40,'n');put(cv,2,41,'n')
rf_=p.grid(*rows(cv))
cs=canvas(32,44);pole(cs,28,0,13,28,'n',1);pole(cs,13,28,4,43,'w',2);pole(cs,12,30,5,42,'w',2);stamp(cs,["nn","nk"],12,27)
rs_=p.grid(*rows(cs))
add({'id':'c133','cat':133,'n':'Engraved exhibition rifle','slot':'weapon','tier':3,'pal':p.pal,'layers':{'f':[-4,-26,rf_,'h'],'b':[-4,-26,rf_,'u'],'s':[-6,-30,rs_,'h']}})

# 134 Shot playing card: a card in a small frame, a hole through every pip
p=Piece().mat('w',WALNUT).mat('c',['#5A5850','#E4E0D6','#F2EEE6','#FFFFFF']).mat('r',['#3A0606','#A01E1A','#C8322A','#E8564A']).mat('k',['#020202','#0A0A0A','#121212','#1A1A1A'])
pc=p.grid("wwwwwww","wcrccrw","wckccrw","wcccccw","wcrcckw","wckccrw","wwwwwww")
add({'id':'c134','cat':134,'n':'Shot playing card','slot':'trinket','tier':3,'pal':p.pal,'layers':hip(pc,(15,7),(2,7),(12,7))})

# 146 Levee walker's cloak: grey, a quilted lining, an iron hook at the shoulder for a lantern
p=Piece().mat('g',['#1E2024','#4C5056','#62666E','#7E828A'],'wool').mat('q',['#2A2E34','#5E646C','#747A84','#9096A0']).mat('i',IRON)
L=cape(p,'g',16,hem=[''.join('q' if (i%4) in (0,1) else 'g' for i in range(24)),''.join('g' if (i%4) in (0,1) else 'q' for i in range(24))])
L['f']=L['f']+[[19,-1,p.grid("ii.","..i","..i",".ii"),'o']];L['b']=[L['b'],[2,-1,p.grid(".ii","i..","i..","ii."),'o']]
add({'id':'c146','cat':146,'n':"Levee walker's cloak",'slot':'cloak','tier':3,'pal':p.pal,'layers':L})

# 147 Dam engineer's transit: a brass surveying transit on top of a tripod staff
p=Piece().mat('w',HICK,'grain').mat('b',BRASS).mat('k',['#06080A','#1A2026','#2A323A','#56606C','#C8D4E0'])
top=["bbbbbbbbb","bkbbBbbkb","..bbbbb..","...bbb...","...bbb..."]
cv=canvas(9,40);stamp(cv,top,0,0);pole(cv,3,5,3,39,'w');put(cv,2,39,'#');put(cv,6,39,'#');pole(cv,4,20,6,39,'w',1);pole(cv,3,20,1,39,'w',1)
tf=p.grid(*rows(cv))
cs=canvas(14,40);stamp(cs,top,2,0);pole(cs,5,5,5,39,'w');pole(cs,6,20,9,39,'w',1)
ts=p.grid(*rows(cs))
add({'id':'c147','cat':147,'n':"Dam engineer's transit",'slot':'weapon','tier':3,'pal':p.pal,'layers':{'f':[-5,-26,tf,'h'],'b':[-5,-26,tf,'u'],'s':[-4,-26,ts,'h']}})

# 160 Crown of the Level: a thin brass circlet, a spirit-level vial set at the brow
p=Piece().mat('b',BRASS).mat('g',['#0E3A1C','#2F9A4E','#86E0A0','#E8FFF0'])
add({'id':'c160','cat':160,'n':'Crown of the Level','slot':'head','tier':3,'pal':p.pal,'layers':{
 'f':[0,2,p.grid("bbbbbbbbbbbbbbbbbbbb","bbbbbbbbbggGgbbbbbbb","bbbbbbbbbbbbbbbbbbbb"),'h'],'b':[0,3,p.grid("bbbbbbbbbbbbbbbbbbbb","bbbbbbbbbbbbbbbbbbbb"),'h'],'s':[0,2,p.grid("bbbbbbbbbbbbbbbbbbbb","bbbbbbbbbbbbbbbbbggG","bbbbbbbbbbbbbbbbbbbb"),'h']}})

# 161 Cloak of Still Water: mirror-dark, the sky held in a pale band across it, a few points of light
p=Piece().mat('k',['#02040A','#081020','#0E1A30','#162640'],'sheen').mat('s',['#1A2C44','#4A6E96','#6A90B8','#9CBCDC','#FFFFFF'])
L=cape(p,'k',16,hem=['kkkkkkkkkkkkkkkkkkkkkkkk','ssssssssssssssssssssssss','SsSSsSSSsSSSsSSsSSSsSSsS','ssssssssssssssssssssssss'][::-1])
L['b']=[L['b'],[0,3,p.grid(*["........................",".....!..................","..................!.....","........................","..........!............."]),'o']]
add({'id':'c161','cat':161,'n':'Cloak of Still Water','slot':'cloak','tier':3,'pal':p.pal,'layers':L})

# 162 The Second Razor: a long single-edged blade, its steel blued like canal water
p=Piece().mat('s',['#06101C','#1E4466','#2E6690','#5A9CC8','#D8F0FF']).mat('b',['#4A4234','#BCB09A','#D6CCB6','#EEE6D2']).mat('g',BRASS)
sw=p.grid(".bb.",".bb.",".bb.","gggg",".ss.",".sS.",".ss.",".sS.",".ss.",".sS.",".ss.",".sS.",".ss.",".sS.",".ss.","..s.","..s.")
sws=p.grid("bb.........","bbb........",".ggg.......","..sss......","...sSs.....","....sss....",".....sSs...","......sss..",".......sSs.","........ss.",".........s.")
add({'id':'c162','cat':162,'n':'The Second Razor','slot':'weapon','tier':3,'pal':p.pal,'layers':held(sw,1,1,sws,1,1)})

# 163 Boots of the Towpath Wardens: grey boots, silver thread tracing a towpath up each side
p=Piece().mat('l',['#14161A','#3A3E44','#4C5058','#626870']).mat('s',['#5A626C','#A8B0BA','#D8DEE6','#FFFFFF'])
lo,ls,lb,ll=p.mats['l'][0][:4];sv=p.mats['s'][0][2]
add({'id':'c163','cat':163,'n':'Boots of the Towpath Wardens','slot':'boots','tier':3,'pal':p.pal,'remap':remap(
 (16,21,{'Y':lo,'T':''.join(sv if c in (7,16) else lb for c in range(24)),'t':''.join(sv if c in (7,16) else ls for c in range(24))},24),(22,24,{'Z':lo,'B':''.join(sv if c in (7,16) else lb for c in range(24)),'b':ls},24))})

# 164 Small mask on a cord: thumb-sized, carved from lock-gate oak
p=Piece().mat('o',['#1E1208','#5A3A1C','#765026','#946834'],'grain').mat('c',['#3A2C14','#8A7044','#B09264','#D2B886'])
add({'id':'c164','cat':164,'n':'Small mask on a cord','slot':'trinket','tier':3,'pal':p.pal,'layers':pendant(p.grid("c...c",".c.c.","ooooo","o.o.o","ooooo",".ooo."),(10,2),(14,2))})
