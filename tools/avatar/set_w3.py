"""Water sets, batch 3: the Counted Water (212-217), the Walled Water (218-223) and the Northward Water (224-229).
Original work, drawn for the 48 px walker."""
from wkit import *
from set5 import coat,coatL

# ============================== THE COUNTED WATER: Lock-Counters ==============================
# 212 Lockmaster's cap: grey-green, black peak, a brass tally at the brow
p=Piece().mat('a',['#14180E','#3A4230','#4C563E','#667254'],'wool').mat('v',['#020204','#0C0C10','#16161C','#26262E'],'sheen').mat('b',BRASS)
piece(212,"Lockmaster's cap",'head',p,layers=peakcap(p,'a','v',band='v',badge=["b!b!b"]))

# 213 Deckhand's canvas jacket: tan duck to the hip, two patch pockets, a dark collar
p=Piece().mat('c',['#3A3020','#8A7A56','#AA9A72','#C8BA92'],'grain').mat('k',['#1A140A','#3A2E1C','#4C3E28','#625036'])
S=skirt(p,['c']*5);PK=["...kkkk..........kkkk...","...kccc..........kcck...","...kccc..........kcck..."]
S['f']=[S['f'],[0,10,p.grid(*PK),'o'],[0,0,p.grid(ctr('kkkk....kkkk',24),ctr('kk........kk',24)),'o']]
co,cs,cb,cl=M(p,'c')[:4]
piece(213,"Deckhand's canvas jacket",'body',p,remap=remap(shirt(p,'c')),layers=S,sleeve={'X':co,'C':cb,'c':cs,'D':cl})

# 214 Headwaters wading cloak: short river-blue cape, darkened where the water reached it
p=Piece().mat('w',['#0A1A2A','#1E4664','#2A5C80','#4278A0'],'wool').mat('d',['#060E18','#122A40','#1A3854','#244A6C']).mat('m',PEWTER)
piece(214,'Headwaters wading cloak','cloak',p,layers=cape(p,'w',9,hem=['dddwdddddwddddddwdddddwd','dddddddddddddddddddddddd'],clasp=["....","mM!m","mmmm"],short=True))

# 215 Wading boots: brown rubber to the thigh, a strap at the top
p=Piece().mat('r',['#0A0E0A','#222A22','#2E382E','#424E42'],'sheen').mat('k',['#060402','#1A120A','#241A10','#322418'])
ko=M(p,'k')[0];kb=M(p,'k')[2]
piece(215,'Wading boots','boots',p,remap=boots(p,'r',top=13,extra=[(13,13,{'T':kb,'t':kb,'Y':ko})]))

# 216 Pole notched for every lock: a long ash pole, its notches cut down alternate sides, a brass cap
p=Piece().mat('w',ASH,'grain').mat('b',BRASS)
def notch(cv,x,y0):
    for i in range(28):cv[y0+1+i][x+(i%2)]='#'
piece(216,'Pole notched for every lock','weapon',p,layers=staff(p,[".bbbb.","bbBbbb",".bbbb.","..bb.."],'w',paint=notch))

# 217 Tally badge: the badge of the Counted Water, four strokes and one across them, struck in tin
p=Piece().mat('t',TIN)
piece(217,'Tally badge','trinket',p,layers=badge(p.grid(".ttttttt.","tt#t#t#tt","tt#t##ttt","tt#!#t#tt","tt##t#ttt","tt#t#t#tt",".ttttttt.")))

# ============================== THE WALLED WATER: Old-Channel Pilots ==============================
# 218 River pilot's cap: a white crown, a black band and peak
p=Piece().mat('w',['#5A5A56','#CACAC0','#E4E4DA','#FAFAF2']).mat('v',['#020204','#0C0C10','#16161C','#26262E'],'sheen')
piece(218,"River pilot's cap",'head',p,layers=peakcap(p,'w','v',band='v',flat=True,h=4))

# 219 Pilot's coat: long, bottle-black, a high collar for the fog off the batture
p=Piece().mat('c',['#04080A','#0E1A1A','#162626','#223838'],'wool').mat('b',BRASS)
L=longcoat(p,'c',20,vent=True)
L['f']=[L['f'],[0,0,p.grid(ctr('cc..........cc',24),ctr('cc............cc',24)),'o']]
piece(219,"Pilot's coat",'body',p,layers=L,sleeve=p.sleeve)

# 220 Bottomland mist cloak: pale wool the colour of the fog, wisps drifting across the back
p=Piece().mat('m',['#4A5056','#9CA4AA','#B8C0C6','#D6DCE0'],'wool').mat('w',['#8A9298','#D0D6DA','#E6EAEE','#FAFCFE'])
piece(220,'Bottomland mist cloak','cloak',p,layers=cape2(p,'m',16,back=lambda r,c,ch:'w' if r>3 and r%4==1 and (c+r*3)%11<6 else ch))

# 221 Batture boots: black leather up the shin, red-brown batture clay over the feet
p=Piece().mat('l',['#060404','#16100C','#201812','#2E241C']).mat('m',['#2A1208','#6A341A','#864626','#A6623A'])
mo,ms,mb,ml=M(p,'m')[:4]
piece(221,'Batture boots','boots',p,remap=boots(p,'l',top=16,shoe='m',B=mb+ml+mb+ms,extra=[(21,21,{'T':mb+ms+mb+'.'+mb,'t':ms})]))

# 222 Sounding pole with the old marks: dark ash, the lowest fathoms painted white and black
p=Piece().mat('w',HICK,'grain').mat('p',['#4A4A44','#C8C8BE','#E4E4DA','#FAFAF2']).mat('k',['#060606','#141414','#1E1E1E','#2A2A2A']).mat('i',IRON)
def marks(cv,x,y0):
    n=len(cv)
    for y in range(n-16,n-1):
        k='p' if ((n-1-y)//3)%2==0 else 'k'
        cv[y][x]=k;cv[y][x+1]=k
piece(222,'Sounding pole with the old marks','weapon',p,layers=staff(p,[".ii.","iiii",".ii."],'w',paint=marks))

# 223 Brass oxbow: the badge of the Walled Water, a bend the river left behind
p=Piece().mat('b',BRASS).mat('u',['#0A1E2E','#1E4A6A','#2E6A92','#7AB4DA'])
piece(223,'Brass oxbow','trinket',p,layers=badge(p.grid("bbb...bbb","bbb...bbb","bbbuuubbb","bbbuUubbb",".bbbubbb.","..bbbbb..","...bbb...")))

# ============================== THE NORTHWARD WATER: North-Runners ==============================
# 224 Wool cap with earflaps: red wool, a black band, flaps down over the ears
p=Piece().mat('k',['#2A0606','#6E1612','#922420','#B63A32'],'wool').mat('r',['#040404','#121212','#1C1C1C','#2A2A2A'])
F,S=knitcap(p)
F=F+['kkkk'+'.'*14+'kkkk']*4+['.kk.'+'.'*14+'.kk.'];S=S+['......kkkk............']*4+['.......kk.............']
piece(224,'Wool cap with earflaps','head',p,layers={'f':[-1,-3,p.grid(*F),'h'],'b':[-1,-3,p.grid(*F),'h'],'s':[-1,-3,p.grid(*S),'h']})

# 225 Quilted lake-bed coat: long, quilted in diamonds the colour of an old lake bed
p=Piece().mat('c',['#2A2414','#6A5E3A','#887A4E','#A89A68'],'wool').mat('q',['#1E1A0E','#4C4428','#5E5432','#726640'])
F,B,S=coat('c',19)
qd=lambda r,c:(r+c)%4==0 or (r-c)%4==0
for r,row in enumerate(F):
    for c,ch in enumerate(row):
        if ch=='c' and qd(r,c):row[c]='q'
B=[''.join('q' if ch=='c' and qd(r,c) else ch for c,ch in enumerate(row)) for r,row in enumerate(B)]
piece(225,'Quilted lake-bed coat','body',p,layers=coatL(p,'c',F,B,S),sleeve=p.sleeve)

# 226 Upside-down compass cloak: dark blue wool, a compass rose on the back with north pointing at the ground
p=Piece().mat('n',['#04081A','#0E1A3A','#16284E','#223A6A'],'wool').mat('l',['#5A5E66','#C8CCD2','#E2E6EA','#FAFCFF']).mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A'])
def rose(r,c,ch):
    ax,ay=abs(c-11.5),abs(r-11)
    if (ax<=1 and ay<=7) or (ay<=1 and ax<=7) or ax+ay<=3:return 'r' if r>12 and ax<=1 else 'l'
    if abs((ax*ax+ay*ay)**.5-5.5)<.55:return 'l'
    return ch
piece(226,'Upside-down compass cloak','cloak',p,layers=cape2(p,'n',16,back=rose))

# 227 Gumbo-mud boots: caked to the shin in black gumbo clay
p=Piece().mat('g',['#040404','#141210','#1E1C18','#2C2A24']).mat('l',LEATHER)
go,gs,gb,gl=M(p,'g')[:4]
piece(227,'Gumbo-mud boots','boots',p,remap=boots(p,'l',top=17,shoe='g',B=gb+gl+gs+gb+gb,extra=[(20,21,{'T':gb+gs+gl+gb,'t':gs,'Y':go})]))

# 228 Ice chisel staff: a long handle, a rope loop at the top, a flat iron chisel at the foot
p=Piece().mat('w',ASH,'grain').mat('h',HEMP).mat('i',IRON)
piece(228,'Ice chisel staff','weapon',p,layers=staff(p,[".hhh.","hh.hh","hh.hh",".hhh."],'w',foot=["iiii","iiii","iIii","iiii",".ii."]))

# 229 Upside-down compass: the badge of the Northward Water, the needle's north end pointing down
p=Piece().mat('m',PEWTER).mat('w',['#5A5E66','#C8CCD2','#E2E6EA','#FAFCFF']).mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A'])
piece(229,'Upside-down compass','trinket',p,layers=badge(p.grid("..mmmmm..",".mmmwmmm.","mmmmwmmmm","mmmm!mmmm","mmmmrmmmm",".mmmrmmm.","..mmmmm..")))
