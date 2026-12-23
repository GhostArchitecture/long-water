"""Rares, batch 2: the Traces (17-20), Fur and river (39-42) and Mill and workshop (92-95).
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr,brimhat,skirt
from set2 import hip
from set_w1 import cape,_hood,_HD,PEWTER,BRASS,CANAL
from set5 import coat,coatL

WALNUT=['#1A0E06','#4A2C14','#66401E','#865A2C']
SPRUCE=['#4A3418','#B8925A','#D6B278','#F0D29C']

# ============================== THE TRACES ==============================
# 17 Trace-cutter's felling axe: a long notched haft, a brass ferrule below the head
p=Piece().mat('w',HICK,'grain').mat('i',IRON).mat('b',BRASS)
cv=canvas(10,32);stamp(cv,["...iiiiii.","..iiiiiiii","..iIiiiiii","..iiiiiii.","...iiiii..","...bb.....","...bb....."],0,0)
for yy in range(7,32):put(cv,3,yy,'w');put(cv,4,yy,'w')
for yy in (12,15,18):put(cv,3,yy,'_')
af=p.grid(*rows(cv))
cs=canvas(24,30);pole(cs,2,29,14,6,'w',2);stamp(cs,["..iiii..",".iiiiii.","iiIiiii.",".iiiiii.","..iii...","..bb...."],12,0)
as_=p.grid(*rows(cs))
add({'id':'c17','cat':17,'n':"Trace-cutter's felling axe",'slot':'weapon','tier':2,'pal':p.pal,'layers':held(af,4,24,as_,5,23)})

# 18 Surveyor's cocked hat: black felt, the brim turned up three ways, a brass rule tucked in the band
p=Piece().mat('k',['#040404','#141416','#1E1E22','#2E2E34'],'sheen').mat('y',BRASS)
CF=["....kkkkkkkkkkkkkk....","..kkkkkkkkkkkkkkyyyy..","kkKkkkkkkkkkkkkkkkkkkk",".kkkkkkkkkkkkkkkkkkkk.","...kkkkkkkkkkkkkkkk...",".......kkkkkkkk......."]
CB=["....kkkkkkkkkkkkkk....","..kkkkkkkkkkkkkkkkkk..","kkKkkkkkkkkkkkkkkkkkkk",".kkkkkkkkkkkkkkkkkkkk.","....kkkkkkkkkkkkkk...."]
CS=["......kkkkkkkkk.........","....kkkkkkkkkkkkk.......","..kkKkkkkkkkkkkkkkkk....","kkkkkkkkkkkkkkkkkkkkkk..","..kkkkkkkkkkkkkkkkkkkkk.","................kkkk...."]
add({'id':'c18','cat':18,'n':"Surveyor's cocked hat",'slot':'head','tier':2,'pal':p.pal,'layers':{
 'f':[-1,-3,p.grid(*CF),'h'],'b':[-1,-3,p.grid(*CB),'h'],'s':[-2,-3,p.grid(*CS),'h']}})

# 19 Turnpike keeper's coat: green, white facings at the chest, a red and white toll-ticket rosette
p=Piece().mat('c',['#06160C','#143A22','#1E5030','#2C6C44'],'wool').mat('w',['#5A5850','#D6D2C6','#ECE8DE','#FAF8F2']).mat('r',['#2A0806','#8A2018','#B2321E','#D85440'])
F,B,S=coat('c',18)
for r in range(1,9):
    row=F[r];idx=[j for j,ch in enumerate(row) if ch=='c'];left=[j for j in idx if j<12];right=[j for j in idx if j>=12]
    for j in (left[-2:] if left else [])+(right[:2] if right else []):row[j]='w'
F[3][4]='r';F[3][5]='w';F[4][4]='w';F[4][5]='r'
add({'id':'c19','cat':19,'n':"Turnpike keeper's coat",'slot':'body','tier':2,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 20 Hobnail boots: heavy brown boots, iron hobnails ringing the soles
p=Piece().mat('l',['#0A0402','#2A1208','#3E1C0E','#582A16']).mat('i',IRON)
lo,ls,lb,ll=p.mats['l'][0][:4];io,is_,ib,il=p.mats['i'][0][:4]
add({'id':'c20','cat':20,'n':'Hobnail boots','slot':'boots','tier':2,'pal':p.pal,'remap':remap(
 (19,21,{'Y':lo,'T':lb+ll+lb,'t':ls}),(22,23,{'Z':lo,'B':lb+lb+ll,'b':ls}),(24,24,{'Z':io,'B':il+lo+il,'b':ib}))})

# ============================== FUR AND RIVER ==============================
# 39 Expedition air rifle: a slim walnut stock with a brass air flask for a butt
p=Piece().mat('i',IRON).mat('w',WALNUT,'grain').mat('b',BRASS)
cv=canvas(5,44)
for yy in range(0,26):put(cv,2,yy,'i')
for yy in range(26,36):
    for xx in ([2] if yy<30 else [1,2]):put(cv,xx,yy,'w')
stamp(cv,[".bbb.","bbbbb","bBbbb","bbbbb","bbbbb","bbbbb",".bbb."],0,36);put(cv,2,25,'i')
rf_=p.grid(*rows(cv))
cs=canvas(30,42);pole(cs,27,0,13,26,'i',1);pole(cs,13,26,8,35,'w',2);stamp(cs,["..bbb..",".bbbbb.","bbBbbbb","bbbbbbb",".bbbbb.","..bbb.."],2,35)
rs_=p.grid(*rows(cs))
add({'id':'c39','cat':39,'n':'Expedition air rifle','slot':'weapon','tier':2,'pal':p.pal,'layers':{
 'f':[-4,-24,rf_,'h'],'b':[-4,-24,rf_,'u'],'s':[-6,-28,rs_,'h']}})

# 40 Patched sailcloth cloak: canvas patched in three shades, rope round the hem
p=Piece().mat('s',['#3E3A2E','#A49A80','#BEB498','#D8D0B6'],'grain').mat('a',['#2E2C24','#7E7864','#968E76','#B0A88E']).mat('c',['#4A4232','#C2B490','#D6CAA8','#EAE0C2']).mat('r',HEMP_:=['#3A2C14','#8A7044','#B09264','#D2B886'])
L=cape(p,'s',16,hem=[''.join('R' if i%3==0 else 'r' for i in range(24)),''.join('r' if i%3==1 else 'R' for i in range(24))])
PB=["........................","...aaaa.................","...aaaa.................","...aaaa..........cccc...","................cccc....","................cccc....","........................","..........aaaaa.........","..........aaaaa.........","..........aaaaa.........","........................","...cccc.................","...cccc.................","...cccc..........aaa....","..................aaa...","........................"]
L['b']=[L['b'],[0,2,p.grid(*PB),'o']]
add({'id':'c40','cat':40,'n':'Patched sailcloth cloak','slot':'cloak','tier':2,'pal':p.pal,'layers':L})

# 41 Oilcloth journal wrap: a notebook in dark green oilcloth, tied round with cord
p=Piece().mat('o',['#0A140C','#1E3622','#2A4A2E','#3C6242'],'sheen').mat('r',['#3A2C14','#8A7044','#B09264','#D2B886'])
jw=p.grid("oooroo","ooOroo","rrrrrr","ooorOo","ooorOo","ooorOo","oooroo")
add({'id':'c41','cat':41,'n':'Oilcloth journal wrap','slot':'trinket','tier':2,'pal':p.pal,'layers':hip(jw,(16,7),(2,7),(13,7))})

# 42 Pilot's chart cap: grey-blue peaked cap; under the peak, the river printed in pale lines
p=Piece().mat('c',['#141C26','#344658','#46607A','#5E7C98'],'wool').mat('p',['#040506','#14161A','#202328','#363A42']).mat('m',['#4A5A6A','#AEC4D8','#C8DAEA','#E8F2FA'])
add({'id':'c42','cat':42,'n':"Pilot's chart cap",'slot':'head','tier':2,'pal':p.pal,'layers':{
 'f':[-1,-2,p.grid("....cccccccccccccc....","..ccCCCccccccccccccc..",".cCcccccccccccccccccc.",".cccccccccccccccccccc.",".pppppppppppppppppppp.","pppppppppppppppppppppp","..mMmmMmmmMmmmmMmmm.."),'h'],
 'b':[-1,-2,p.grid("....cccccccccccccc....","..ccCCCccccccccccccc..",".cCcccccccccccccccccc.",".cccccccccccccccccccc.",".pppppppppppppppppppp."),'h'],
 's':[-1,-2,p.grid("....cccccccccccc........","..ccCCCcccccccccc.......",".cCcccccccccccccccc.....",".cccccccccccccccccc.....",".pppppppppppppppppp.....","........pppppppppppppp..","..........mmMmmmMmmm...."),'h']}})

# ============================== MILL AND WORKSHOP ==============================
# 92 Inventor's frock coat: long black frock, a pocket for every drawing, papers showing at the tops
p=Piece().mat('k',['#020204','#0E0E12','#18181E','#26262E'],'wool').mat('q',['#0A0A0E','#1E1E26','#2A2A34','#3A3A46']).mat('w',PAPER)
F,B,S=coat('k',20)
for (r0,c0) in ((3,3),(3,17),(7,3),(7,17),(11,5),(11,16)):
    for dr in range(3):
        for dc in range(3):
            if F[r0+dr][c0+dc]=='k':F[r0+dr][c0+dc]='q'
    if F[r0][c0+1]=='q':F[r0][c0+1]='w'
add({'id':'c92','cat':92,'n':"Inventor's frock coat",'slot':'body','tier':2,'pal':p.pal,'layers':coatL(p,'k',F,B,S),'sleeve':p.sleeve})

# 93 Spruce wing rib: a curved rib of spruce, a scrap of muslin still tacked to it
p=Piece().mat('w',SPRUCE,'grain').mat('m',['#5A5444','#D8D0B8','#ECE6D0','#FAF6E8'])
cv=canvas(9,22)
for (x,y) in bres(2,0,5,6)+bres(5,6,6,12)+bres(6,12,5,18)+bres(5,18,3,21):put(cv,x,y,'w');put(cv,x+1,y,'w')
stamp(cv,["mm","mm","Mm"],7,8)
wf=p.grid(*rows(cv))
cs=canvas(22,12)
for (x,y) in bres(0,10,6,4)+bres(6,4,12,2)+bres(12,2,18,3)+bres(18,3,21,6):put(cs,x,y,'w');put(cs,x,y+1,'w')
stamp(cs,["mmm","mMm"],11,4)
ws=p.grid(*rows(cs))
add({'id':'c93','cat':93,'n':'Spruce wing rib','slot':'weapon','tier':2,'pal':p.pal,'layers':held(ws,2,9,ws,2,9)})

# 94 Chain-link watch fob: a length of bicycle chain, a brass watch at the end
p=Piece().mat('i',IRON).mat('b',BRASS).mat('f',['#5A5444','#E8E0CC','#F4EEDE','#FFFFFF'])
wf_=p.grid("..i..","..I..","..i..","..I..","..i..",".bbb.","bfffb","bfbfb","bfffb",".bbb.")
add({'id':'c94','cat':94,'n':'Chain-link watch fob','slot':'trinket','tier':2,'pal':p.pal,'layers':hip(wf_,(16,5),(3,5),(13,5))})

# 95 Flying cap and goggles: close leather cap, fleece at the edges, smoked goggles up on the brow
p=Piece().mat('h',['#140A04','#3E2410','#563418','#704624'],'grain').mat('b',['#5A5444','#D8D0B8','#ECE6D0','#FAF6E8']).mat('g',['#06080A','#1A2026','#2A323A','#56606C','#C8D4E0']).mat('r',BRASS)
HF=[list(r) for r in _hood(_HD['f'],lambda r,c:6<=r<=16 and 4<=c<=15)]
for x,ch in enumerate("..rrrr......rrrr..."):
    if ch!='.':HF[3][x+1]='r'
for x,ch in enumerate(".rggggr....rggggr.."):
    if ch!='.':HF[4][x+1]=ch
HF=[''.join(r) for r in HF]
add({'id':'c95','cat':95,'n':'Flying cap and goggles','slot':'head','tier':2,'pal':p.pal,'layers':{
 'f':[-1,-1,p.grid(*HF),'h'],'b':[-1,-1,p.grid(*_hood(_HD['b'],lambda r,c:False)),'h'],'s':[-1,-1,p.grid(*_hood(_HD['s'],lambda r,c:6<=r<=16 and 12<=c<=19)),'h']}})
