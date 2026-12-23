"""Rares, batch 1: the Order (153-159), the Canal (66-69) and the Flood of 1913 (143-145).
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr,brimhat,skirt
from set2 import hip
from set_w1 import cape,PEWTER,BRASS,CANAL
from set5 import coat,coatL

GOLD=['#3A2608','#8A6418','#C89A30','#F2D272','#FFF6C8']
BONE=['#4A4234','#BCB09A','#D6CCB6','#EEE6D2']
STEEL=['#14181C','#5A626C','#8A929C','#C6CCD4','#FFFFFF']

# ============================== THE ORDER ==============================
# 153 Mask of the Court of Masks: a half-mask of lacquered wood, painted gold as a lock gate, beams and balance arm
p=Piece().mat('l',['#120406','#3A0C12','#561620','#742432'],'sheen').mat('g',GOLD)
MF=["..llllllllllllllll..",".lglllllglgllllllgl.",".lllllllglgllllllll.","lllll...glg...lllll","lllll...glg...lllll",".llgggggglgggggglll.","..llllllglgllllll..."]
MB=["....................","....................","llllllllllllllllllll","....................","....................","....................","...................."]
MS=["...........lllllll..","..........lgllllgll.","..........llllllllll","llllllllllllll..llll","..........llll..llll","..........lggggggll.","...........llllll..."]
add({'id':'c153','cat':153,'n':'Mask of the Court of Masks','slot':'head','tier':2,'pal':p.pal,'layers':{
 'f':[0,6,p.grid(*MF),'h'],'b':[0,8,p.grid("llllllllllllllllllll"),'h'],'s':[0,6,p.grid(*MS),'h']}})

# 154 The Razor: a straight blade folded into its bone handle
p=Piece().mat('b',BONE).mat('s',STEEL)
rz=p.grid(".s.","bsb","bSb","bsb","bbb","bBb","bbb","bbb",".b.")
add({'id':'c154','cat':154,'n':'The Razor','slot':'weapon','tier':2,'pal':p.pal,'layers':held(rz,1,3,rz,1,3)})

# 155 Kite-silk cloak of the Court of Air: pale silk cut like a kite, cross spars, a tail of ribbons
p=Piece().mat('k',['#5A5670','#C8C4E0','#DEDAF2','#F4F2FF'],'sheen').mat('r',['#3A0E1E','#B23A5E','#D25A7E','#F088A6']).mat('y',['#3A3008','#B89A2A','#D8BA48','#F2DA78'])
B=[]
for r in range(20):
    w=min(24,6+r*4) if r<5 else max(4,24-int((r-4)*1.4))
    row=list(ctr('k'*w,24))
    if r==4:row=[('K' if ch=='k' else ch) for ch in row]
    if row[11]=='k':row[11]='K'
    B.append(''.join(row))
for r,t in enumerate(["...........r............","..........rr............","...........r............","..........yyy...........","...........r............","............r...........","...........r............","..........rrr..........."]):B.append(t)
F=[]
for r in range(20):
    w=min(24,6+r*4) if r<5 else max(4,24-int((r-4)*1.4))
    F.append(ctr('k'*w,24))
S=[]
for r in range(20):
    w=min(10,4+r*2) if r<5 else max(2,10-int((r-4)*.6))
    S.append(('k'*w).rjust(12,'.').ljust(16,'.'))
add({'id':'c155','cat':155,'n':'Kite-silk cloak of the Court of Air','slot':'cloak','tier':2,'pal':p.pal,'layers':{
 'f':[[0,0,p.grid(*F),'u']],'b':[0,0,p.grid(*B),'o'],'s':[0,0,p.grid(*S),'u']}})

# 156 Wet-print boots: blue-black, with a darker line where the water came up to
p=Piece().mat('l',['#04060C','#10182A','#1A2440','#283656']).mat('d',['#020306','#080C16','#0E1422','#161E32'])
lo,ls,lb,ll=p.mats['l'][0][:4];do,ds,db,dl=p.mats['d'][0][:4]
add({'id':'c156','cat':156,'n':'Wet-print boots','slot':'boots','tier':2,'pal':p.pal,'remap':remap(
 (17,19,{'Y':lo,'T':lb+ll+lb,'t':ls}),(20,20,{'Y':do,'T':db,'t':ds}),(21,21,{'Y':lo,'T':lb,'t':ls}),(22,24,{'Z':lo,'B':lb+ll+lb,'b':ls}))})

# 157 Sealreader's lens: a brass loupe on a chain, a sigil etched into the glass
p=Piece().mat('b',BRASS).mat('g',['#183038','#4E8A96','#86C2CC','#D4F4F8','#FFFFFF']).mat('h',IRON)
ln=p.grid("..h....","..h....","..bbb..",".bgGgb.","bgg!ggb","bgGgggb",".bgggb.","..bbb..")
add({'id':'c157','cat':157,'n':"Sealreader's lens",'slot':'trinket','tier':2,'pal':p.pal,'layers':hip(ln,(15,6),(2,6),(12,6))})

# 158 Warden's coat: long green coat, ring buttons, a pewter cup at the belt
p=Piece().mat('c',['#06140C','#143422','#1E4830','#2E6444'],'wool').mat('m',PEWTER).mat('l',LEATHER)
F,B,S=coat('c',20,belt='l')
for r in (2,5,8):F[r][7]='m';F[r][16]='m'
F[10][17]='m';F[10][18]='m';F[11][17]='m';F[11][18]='m'
add({'id':'c158','cat':158,'n':"Warden's coat",'slot':'body','tier':2,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 159 Sealreader's robe: ink-dark and closed to the ankle, a band of gold sigils at the hem
p=Piece().mat('k',['#030308','#0C0C1A','#141428','#20203A'],'wool').mat('g',GOLD)
F,B,S=coat('k',21)
RF=[]
for r,br in enumerate(B):
    row=list(br)
    if r in (18,19):
        for j,ch in enumerate(row):
            if ch=='k' and (j+r)%3==0:row[j]='g'
    RF.append(row)
RB=[''.join(r) for r in RF]
add({'id':'c159','cat':159,'n':"Sealreader's robe",'slot':'body','tier':2,'pal':p.pal,'layers':coatL(p,'k',RF,RB,S),'sleeve':p.sleeve})

# ============================== THE CANAL ==============================
# 66 Aqueduct keeper's cloak: grey wool, a row of stone arches round the hem
p=Piece().mat('g',['#24262A','#5C6066','#767A82','#949AA2'],'wool').mat('d',['#101114','#2A2C30','#36383E','#46484E'])
L=cape(p,'g',16,hem=['gggddggggddggggddggggddg','ggddddggddddggddddggdddd','ggddddggddddggddddggdddd'][::-1])
add({'id':'c66','cat':66,'n':"Aqueduct keeper's cloak",'slot':'cloak','tier':2,'pal':p.pal,'layers':L})

# 67 Packet captain's frock coat: long blue frock, two rows of brass buttons, a watch chain across
p=Piece().mat('c',['#060C1E','#122046','#1C3062','#2A4686'],'wool').mat('b',BRASS)
F,B,S=coat('c',20)
for r in (2,4,6,8):F[r][6]='b';F[r][17]='b'
for j in (4,5,6,7):F[7][j]='b'
add({'id':'c67','cat':67,'n':"Packet captain's frock coat",'slot':'body','tier':2,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 68 Brass lock key: large, on a ring, its teeth worn
p=Piece().mat('b',BRASS)
ky=p.grid(".bbb.","b...b","b...b",".bbb.","..b..","..b..","..b..","..b..","..bb.","..b..","..bbb","..bb.")
add({'id':'c68','cat':68,'n':'Brass lock key','slot':'trinket','tier':2,'pal':p.pal,'layers':hip(ky,(16,5),(2,5),(13,5))})

# 69 Canal engineer's top hat: tall black felt, a folded plan tucked into the band
p=Piece().mat('f',['#060606','#18181A','#242428','#36363C'],'sheen').mat('b',['#020202','#0A0A0C','#121214','#1C1C20']).mat('u',['#060606','#121214','#1A1A1E','#24242A']).mat('p',['#4A5468','#B8C4DA','#D2DCEE','#EEF4FF'])
L=brimhat(p,14,7,22,sag=0,band=True,crease=False,low=2)
dx,dy=L['f'][0],L['f'][1]
L['f']=[L['f'],[dx+12,dy+4,p.grid("ppp","pPp","ppp"),'h']]
add({'id':'c69','cat':69,'n':"Canal engineer's top hat",'slot':'head','tier':2,'pal':p.pal,'layers':L})

# ============================== THE FLOOD OF 1913 ==============================
# 143 High-water mark: a small brass plaque, a line across it and a date beneath
p=Piece().mat('b',BRASS).mat('k',['#140C02','#2A1C06','#3A2808','#4A340C'])
hw=p.grid("bbbbbbb","bBbbbbb","kkkkkkk","bbbbbbb","bkbkkbb","bbbbbbb")
add({'id':'c143','cat':143,'n':'High-water mark','slot':'trinket','tier':2,'pal':p.pal,'layers':hip(hw,(15,7),(2,7),(12,7))})

# 144 Conservancy surveyor's coat: khaki field coat, a notebook pocket, pencils in loops on the chest
p=Piece().mat('c',['#2E2A14','#6E6634','#8C8244','#AEA460'],'grain').mat('k',['#1E1A0A','#4A4420','#5C5428','#706834']).mat('y',['#4A3606','#C8962A','#E6B444','#FAD878'])
F,B,S=coat('c',16)
for r,row in ((6,'kkkk'),(7,'kcck'),(8,'kcck'),(9,'kkkk')):
    for i,ch in enumerate(row):F[r][17+i]=ch
F[3][4]='y';F[3][5]='y';F[2][4]='y'
add({'id':'c144','cat':144,'n':"Conservancy surveyor's coat",'slot':'body','tier':2,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 145 Rescue boat captain's cap: a white cover over the crown, black peak, the boat's number on a ribbon
p=Piece().mat('w',['#5A5850','#D6D2C6','#ECE8DE','#FAF8F2']).mat('r',['#040406','#121216','#1C1C22','#2A2A32']).mat('n',GOLD).mat('p',['#040506','#14161A','#202328','#363A42'])
add({'id':'c145','cat':145,'n':"Rescue boat captain's cap",'slot':'head','tier':2,'pal':p.pal,'layers':{
 'f':[-1,-2,p.grid("....wwwwwwwwwwwwww....","..wwWWWwwwwwwwwwwwww..",".wWwwwwwwwwwwwwwwwwww.",".wwwwwwwwwwwwwwwwwwww.",".rrrrrrrrnnrnrrrrrrrr.","pppppppppppppppppppppp","..pPpppppppppppppppp.."),'h'],
 'b':[-1,-2,p.grid("....wwwwwwwwwwwwww....","..wwWWWwwwwwwwwwwwww..",".wWwwwwwwwwwwwwwwwwww.",".wwwwwwwwwwwwwwwwwwww.",".rrrrrrrrrrrrrrrrrrrr.","........rr..rr........"),'h'],
 's':[-1,-2,p.grid("....wwwwwwwwwwww........","..wwWWWwwwwwwwwww.......",".wWwwwwwwwwwwwwwww......",".wwwwwwwwwwwwwwwww......",".rrrrrrrrnnrrrrrrrpp....","........pppppppppppppp..","..........pppppppppp...."),'h']}})
