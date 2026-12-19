"""Uncommons, batch 1: the Canal (58-64), the Flood of 1913 told through its rescuers (139-142) and the Order (149-152).
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr
from set2 import hip
from set_w1 import cape,_hood,_HD,PEWTER,BRASS,CANAL

NAVY=['#080E1C','#142240','#1E3460','#2E4C84']
GOLD=['#3A2608','#8A6418','#C89A30','#F2D272','#FFF6C8']
GREY=['#26282C','#565A62','#767C86','#9AA0AA']

# 58 Packet captain's cap: navy peaked cap, a braided gold band, black visor
p=Piece().mat('c',NAVY,'wool').mat('g',GOLD).mat('p',['#040506','#14161A','#202328','#363A42'])
add({'id':'c58','cat':58,'n':"Packet captain's cap",'slot':'head','tier':1,'pal':p.pal,'layers':{
 'f':[-1,-2,p.grid("....cccccccccccccc....","..ccCCCccccccccccccc..",".cCcccccccccccccccccc.",".cccccccccccccccccccc.",".gGgGgGgGgGgGgGgGgGgg.","pppppppppppppppppppppp","..pPpppppppppppppppp.."),'h'],
 'b':[-1,-2,p.grid("....cccccccccccccc....","..ccCCCccccccccccccc..",".cCcccccccccccccccccc.",".cccccccccccccccccccc.",".gGgGgGgGgGgGgGgGgGgg."),'h'],
 's':[-1,-2,p.grid("....cccccccccccc........","..ccCCCcccccccccc.......",".cCcccccccccccccccc.....",".cccccccccccccccccc.....",".gGgGgGgGgGgGgGgGgpp....","........pppppppppppppp..","..........pppppppppp...."),'h']}})

# 59 Boatwright's adze: a curved iron blade across a hickory handle
p=Piece().mat('w',HICK,'grain').mat('i',IRON)
cv=canvas(11,26);stamp(cv,["iiiiiiiiii.","iIIiiiiiiii","##.ww...iii","...ww....ii","...ww.....i"],0,0)
for yy in range(5,26):put(cv,3,yy,'w');put(cv,4,yy,'w')
af=p.grid(*rows(cv))
cs=canvas(22,26);pole(cs,2,25,14,5,'w',2);stamp(cs,["..iiii..","iiiIIii.","....iiii",".....iii","......ii"],12,0)
as_=p.grid(*rows(cs))
add({'id':'c59','cat':59,'n':"Boatwright's adze",'slot':'weapon','tier':1,'pal':p.pal,'layers':held(af,4,18,as_,5,20)})

# 60 Toll collector's ledger: oxblood boards, a brass clasp, page edges showing
p=Piece().mat('l',['#1E0806','#4A1610','#6A2218','#8E3426']).mat('p',PAPER).mat('b',BRASS)
lg=p.grid("lllllll.","lLllllpl","lllllllp","lllllbbp","lllllbbp","lllllllp","llllllpl","lllllll.")
add({'id':'c60','cat':60,'n':"Toll collector's ledger",'slot':'trinket','tier':1,'pal':p.pal,'layers':hip(lg,(15,7),(2,7),(12,7))})

# 61 Canal-blue cloak: deep canal blue to the calf, a towrope braid round the hem
p=Piece().mat('b',CANAL,'wool').mat('r',['#3A2C14','#8A7044','#B09264','#D2B886'])
hem=[''.join('R' if i%3==0 else 'r' for i in range(24)),''.join('r' if i%3==1 else 'R' for i in range(24))]
L=cape(p,'b',16,hem=hem,clasp=["rr..","rR.."])
add({'id':'c61','cat':61,'n':'Canal-blue cloak','slot':'cloak','tier':1,'pal':p.pal,'layers':L})

# 62 Mule-team bells: three brass bells on a leather strap
p=Piece().mat('l',LEATHER).mat('b',BRASS)
bl=p.grid("lllllllllll",".b...b...b.","bBb.bBb.bBb","bbb.bbb.bbb",".#...#...#.")
add({'id':'c62','cat':62,'n':'Mule-team bells','slot':'trinket','tier':1,'pal':p.pal,'layers':hip(bl,(12,9),(1,9),(10,9))})

# 63 Lock-keeper's boots: tall black boots to below the knee, brass-capped toes
p=Piece().mat('l',['#060607','#16161A','#242428','#3A3A40']).mat('b',BRASS)
lo,ls,lb,ll=p.mats['l'][0][:4];bo,bs,bb,bl_=p.mats['b'][0][:4]
add({'id':'c63','cat':63,'n':"Lock-keeper's boots",'slot':'boots','tier':1,'pal':p.pal,'remap':remap(
 (15,15,{'Y':lo,'T':ll,'t':lb}),(16,21,{'Y':lo,'T':lb+ll+lb,'t':ls}),(22,23,{'Z':lo,'B':lb+lb+ll,'b':ls}),(24,24,{'Z':bo,'B':bb+bl_,'b':bs}))})

# 64 Packet steward's jacket: short white jacket, black piping down the front and round the hem
p=Piece().mat('w',['#5A5852','#C8C4BA','#E6E2D8','#FAF8F2']).mat('k',['#040406','#121216','#1C1C22','#2A2A32'])
w=p.mats['w'][0];k=p.mats['k'][0]
add({'id':'c64','cat':64,'n':"Packet steward's jacket",'slot':'body','tier':1,'pal':p.pal,'remap':remap(
 (0,8,{'X':w[0],'C':w[2]*5+w[3],'c':w[1],'D':w[3]}),(9,9,{'X':k[0],'C':k[2],'c':k[1],'D':k[3]})),
 'layers':{'f':[11,1,p.grid("k","k","k","k","k","k","k","k"),'o']}})

# 139 Rowboat oar: ash, a leather collar where it sits in the lock, the blade tip painted red
p=Piece().mat('w',ASH,'grain').mat('l',LEATHER).mat('r',['#2A0806','#6E1A12','#9E2A1C','#C8483A'])
cv=canvas(7,46)
for yy in range(0,30):put(cv,2,yy,'w');put(cv,3,yy,'w')
for yy in range(16,19):
    for xx in range(1,5):put(cv,xx,yy,'l')
stamp(cv,[".www.",".www.","wwwww","wwwww","wwwww","wwwww","wwwww","wwwww","wwwww","wwwww","rrrrr","rrrrr","rrrrr",".rrr.","..#.."],1,30)
of=p.grid(*rows(cv))
cs=canvas(30,40);pole(cs,28,0,8,30,'w');stamp(cs,["...www","..wwww",".wwwww","wwwww.","rrrr..","rrr...","rr....","#....."],2,30);stamp(cs,["ll","ll"],22,8)
os_=p.grid(*rows(cs))
add({'id':'c139','cat':139,'n':'Rowboat oar','slot':'weapon','tier':1,'pal':p.pal,'layers':{
 'f':[-3,-28,of,'h'],'b':[-3,-28,of,'u'],'s':[-4,-30,os_,'h']}})

# 140 Cork life ring: cork wrapped in white canvas, red bands, on a lanyard
p=Piece().mat('w',['#5A564C','#CCC6B6','#E8E2D2','#FAF6EA']).mat('r',['#2A0806','#7E1C14','#A8301E','#CE503C']).mat('h',['#3A2E1C','#8A7A5A','#AE9C76','#CCBC94'])
rg=p.grid("....h....","...h.h...","..rrwww..",".rrw..wr.","ww.....rr","ww.....rr",".ww...ww.","..rrwww..","...rrr...")
add({'id':'c140','cat':140,'n':'Cork life ring','slot':'trinket','tier':1,'pal':p.pal,'layers':hip(rg,(14,6),(1,6),(11,6))})

# 141 Rescue crew sweater: thick cream wool, cabled, a rolled neck
p=Piece().mat('w',['#4E4838','#D8CFB4','#EDE6D0','#FFFBEE'],'wool').mat('n',['#4E4838','#C8BE9E','#E2DAC0','#F6F0DC'])
w=p.mats['w'][0]
add({'id':'c141','cat':141,'n':'Rescue crew sweater','slot':'body','tier':1,'pal':p.pal,'remap':remap(
 (0,8,{'X':w[0],'C':w[2]*2+w[3]+w[2]*2+w[1],'c':w[1],'D':w[3]}),(9,9,{'X':w[0],'C':w[1]+w[3],'c':w[1],'D':w[1]})),
 'layers':{'f':[8,0,p.grid(".nNnNnNn.","nnnnnnnnn"),'o'],'b':[8,0,p.grid(".nnnnnnn.","nnnnnnnnn"),'o'],'s':[10,0,p.grid(".nNnN.","nnnnnn"),'o']}})

# 142 Speaking trumpet: a tin megaphone, leather grip, carried mouth down
p=Piece().mat('t',TIN).mat('l',LEATHER)
cv=canvas(11,20);stamp(cv,["...lll.....","...lll.....","...ttt.....","...ttt.....","...ttt.....","..ttttt....","..tTttt....","..ttttt....",".ttttttt...",".tTtttttt..",".ttttttttt.","ttttttttttt","tTtttttttTt","ttttttttttt","!!!!!!!!!!!"],0,0)
tf=p.grid(*rows(cv))
cs=canvas(20,16);stamp(cs,["ll..........","lll.........",".tt.........","..ttt.......","..tTtt......","...tttt.....","...ttTtt....","....ttttt...","....tttttt..",".....tttttt!",".....ttttTt!","......tttt!.","......ttt!.."],0,0)
ts=p.grid(*rows(cs))
add({'id':'c142','cat':142,'n':'Speaking trumpet','slot':'weapon','tier':1,'pal':p.pal,'layers':held(tf,4,1,ts,1,1)})

# 149 Seeker's hood: plain grey wool, a small V stitched at the brow
p=Piece().mat('h',GREY,'wool').mat('b',['#1A1C20','#3A3E46','#4C5058','#626872']).mat('v',CANAL)
HF=_hood(_HD['f'],lambda r,c:5<=r<=16 and 4<=c<=15);HF=[list(r) for r in HF]
for (x,y) in [(9,2),(10,3),(11,2)]:
    if HF[y][x]!='.':HF[y][x]='v'
HF=[''.join(r) for r in HF]
add({'id':'c149','cat':149,'n':"Seeker's hood",'slot':'head','tier':1,'pal':p.pal,'layers':{
 'f':[-1,-1,p.grid(*HF),'h'],'b':[-1,-1,p.grid(*_hood(_HD['b'],lambda r,c:False)),'h'],'s':[-1,-1,p.grid(*_hood(_HD['s'],lambda r,c:5<=r<=16 and 12<=c<=19)),'h']}})

# 150 Lampbearer's lamp: a small brass lamp on a short chain, its glass lit
p=Piece().mat('b',BRASS).mat('g',['#5A3A08','#E8A630','#FFD266','#FFF4C8','#FFFFFF']).mat('c',IRON)
lamp=["...c...","...c...","...c...","..bbb..",".bbbbb.","bgggggb","bgG!ggb","bgGggg b".replace(' ',''),"bgggggb",".bbbbb.","..bbb.."]
lf=p.grid(*lamp)
add({'id':'c150','cat':150,'n':"Lampbearer's lamp",'slot':'weapon','tier':1,'pal':p.pal,'layers':held(lf,3,0,lf,3,0)})

# 151 Warden's cup: pewter on a cord, a bead of water always at the brim
p=Piece().mat('m',PEWTER).mat('h',['#3A2E1C','#8A7A5A','#AE9C76','#CCBC94']).mat('w',['#0E2A3A','#3A86A8','#7CC4E0','#D8F4FF'])
cp=p.grid("..h....","..h....","mwWwwm.","mmmmmmm","mMmmmmm","mmmmmm.",".mmmmm.","..mmm..")
add({'id':'c151','cat':151,'n':"Warden's cup",'slot':'trinket','tier':1,'pal':p.pal,'layers':hip(cp,(15,7),(2,7),(12,7))})

# 152 Seeker's mantle: a short grey mantle to the waist, lined in canal blue
p=Piece().mat('g',GREY,'wool').mat('l',CANAL)
L=cape(p,'g',9,short=True,clasp=["ll..","lL.."])
f0=L['f'][0];G=f0[2]
# the lining shows along both front edges and at the hem of the front view
def lined(g):
    out=[]
    for i,r in enumerate(g):
        r=list(r);idx=[j for j,ch in enumerate(r) if ch!='.']
        if idx and i>2:r[idx[0]]=p.sym('l',2);r[idx[-1]]=p.sym('l',2)
        out.append(''.join(r))
    return out
f0[2]=lined(G)
add({'id':'c152','cat':152,'n':"Seeker's mantle",'slot':'cloak','tier':1,'pal':p.pal,'layers':L})
