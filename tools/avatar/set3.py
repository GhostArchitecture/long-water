"""Batch 3 of the commons: Union and home guard (99-105), frontier marksmen and drovers (117-123), the Flood of 1913 (135-138). Original work."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,PAPER,HEMP,HORN,held,remap,skirt,put,ctr,brimhat
from set2 import CANVAS,STEEL,raw,hip,longcoat

BRASS=['#3A2A08','#8A6420','#C89A3A','#F0D070','#FFF4C0']
NAVY=['#0C1226','#1C2A50','#2A3C70','#44589A']

def strap(p,k,a,b,w=24,h=11):
    cv=canvas(w,h)
    for (x,y) in bres(*a,*b):put(cv,x,y,k)
    return cv

# =====================================================================
# 99 Forage cap: dark blue kepi, sagging crown, leather visor
p=Piece().mat('n',NAVY,'wool').mat('v',['#060606','#141414','#222222','#3A3A3A','#6A6A6A']).mat('b',BRASS)
KF=["....nnnnnnnnnnnnnn....","...nnNNnnnnnnnnnnnn...","...nnnnnnnnnnnnnnnn...","....nnnnnnnnnnnnnn....","..vvvvvvvvvvvvvvvvvv..","..nnnnnnnnnnnnnnnnnn..","..vvvvvvvvvvvvvvvvvv..",".....vvvvvvvvvvvv....."]
KS=["...........nnnnnnnn.....","........nnnnnnnnnnnn....",".....nnnNNnnnnnnnnnn....","...nnnnnnnnnnnnnnnn.....","..vvvvvvvvvvvvvvvvv.....","..nnnnnnnnnnnnnnnnnvvv..","..vvvvvvvvvvvvvvvvvvvvv."]
add({'id':'c99','cat':99,'n':'Forage cap','slot':'head','tier':0,'pal':p.pal,'layers':{
 'f':[-1,-2,p.grid(*KF),'h'],'b':[-1,-2,p.grid(*[r for r in KF[:6]]),'h'],'s':[-2,-1,p.grid(*KS),'h']}})

# 100 Sack coat: loose dark blue wool coat to the hip, four brass buttons, fall collar
p=Piece().mat('n',['#0E1630','#22325E','#304684','#4C64A6'],'wool').mat('b',BRASS)
o,sh,ba,li=p.mats['n'][0][:4];B3=p.mats['b'][0][3]
def btn(cols,rws):
    cv=canvas(24,14)
    for r in rws:
        for c in cols:cv[r][c]=B3
    return rows(cv)
add({'id':'c100','cat':100,'n':'Sack coat','slot':'body','tier':0,'pal':p.pal,
 'remap':remap((0,9,{'X':o,'c':sh,'C':ba*5+sh,'D':li,'Y':o}),(10,12,{'Y':o,'T':ba,'t':sh})),
 'layers':{'f':[0,0,btn([12],[3,5,7,10]),'o'],'s':[0,0,btn([15],[3,5,7]),'o'],'sA':[0,0,btn([15],[3,5,7]),'o'],'sC':[0,0,btn([15],[3,5,7]),'o']}})

# 101 Brogans: rough black ankle boots
p=Piece().mat('l',['#060608','#141418','#202026','#32323A'])
l=p.mats['l'][0]
add({'id':'c101','cat':101,'n':'Brogans','slot':'boots','tier':0,'pal':p.pal,'remap':remap(
 (20,20,{'Y':l[0],'T':l[0],'t':l[0]}),(21,21,{'Y':l[0],'T':l[2]+l[1]+l[2],'t':l[1]}),
 (22,24,{'Z':l[0],'B':l[2]*3+l[3]+l[2]+l[1],'b':l[1]}))})

# 102 Haversack: tarred canvas bag on a strap from the far shoulder
p=Piece().mat('c',['#08080A','#1C1C20','#2A2A30','#404048'],'sheen').mat('s',['#1E1A12','#4A4232','#5E5440','#766A52']).mat('b',TIN)
cv=strap(p,'s',(5,0),(19,10),24,18)
stamp(cv,["ccccccc","cCcccccc","cccccccc","ccc_cccc","cccbcccc","cccccccc","cccccccc",".cccccc."],15,9)
hv_f=p.grid(*rows(cv))
cb=strap(p,'s',(19,0),(5,10),24,11)
hv_b=p.grid(*rows(cb))
add({'id':'c102','cat':102,'n':'Haversack','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[0,0,hv_f,'o'],'b':[0,0,hv_b,'o'],'s':[[3,8,p.grid("cccccc","cCcccc","cccccc","ccbccc","cccccc",".cccc."),'u']]}})

# 103 Canteen: round tin canteen in a wool cover, on a cord
p=Piece().mat('w',['#2A2620','#5E564A','#786E5E','#968A76'],'wool').mat('t',TIN).mat('k',['#1A1208','#3A2A16','#4E3A20','#6A502C'])
ct=p.grid("k.......","..k.....","..tt....",".wwwwww.","wwWwwwww","wwwwwwww","wwwwwwww","wwwwwwww",".wwwwww.")
add({'id':'c103','cat':103,'n':'Canteen','slot':'trinket','tier':0,'pal':p.pal,'layers':hip(ct,(1,7),(15,7),(11,7))})

# 104 Blanket roll: grey blanket rolled over one shoulder, tied
p=Piece().mat('g',['#24262A','#55585E','#71757C','#9196A0'],'wool').mat('t',LEATHER)
def roll(x0,y0,x1,y1,w=24,h=15,ties=(3,9)):
    cv=canvas(w,h)
    pts=bres(x0,y0,x1,y1)
    for i,(x,y) in enumerate(pts):
        for d_ in range(5):put(cv,x,y+d_,'t' if i in ties else 'g')
    return rows(cv)
add({'id':'c104','cat':104,'n':'Blanket roll','slot':'cloak','tier':0,'pal':p.pal,'layers':{
 'f':[0,-2,p.grid(*roll(3,0,19,9,ties=(4,12))),'o'],'b':[0,-2,p.grid(*roll(19,0,3,9,ties=(4,12))),'o'],
 's':[0,-2,p.grid(*roll(7,0,16,8,ties=(5,))),'o'],'sA':[0,-2,p.grid(*roll(7,0,16,8,ties=(5,))),'o'],'sC':[0,-2,p.grid(*roll(7,0,16,8,ties=(5,))),'o']}})

# 105 Drummer's sticks: a pair of rosewood drumsticks, fanned in the hand
p=Piece().mat('r',['#1E0A06','#4A1C10','#6A2C1A','#8E4428'])
DM={'a':('r',3),'b':('r',1),'k':('r',0)}
fs=["ka....ak","ab....ba",".ab..ba.",".ab..ba.","..abba..","..abba..","..abba..","...bb...","...bb...","...bb..."]
ss=[".......ka",".....kab.","....kab..","..kab....","..ab.....",".ab..ka..","ab.kab...","bkab.....","ab......."]
add({'id':'c105','cat':105,'n':"Drummer's sticks",'slot':'weapon','tier':0,'pal':p.pal,'layers':held(raw(p,fs,DM),3,8,raw(p,ss,DM),1,7)})

# 117 Hunting frock: fringed linen shirt-coat, belted, a fringed cape collar
p=Piece().mat('l',['#3A3620','#8A8458','#AAA270','#C8C090'],'wool').mat('b',LEATHER)
l_=p.mats['l'][0]
L=skirt(p,'blllll',slit=True)
for k in L:
    g=L[k][2];last=list(g[-1])
    for i in range(len(last)):
        if last[i]!='.' and i%2:last[i]='.'
    g[-1]=''.join(last)
cape=p.grid(*[ctr('l'*16,24),ctr('l'*22,24),'.'+'l'*22+'.','.'+'l'*22+'.','..'+'l.'*10+'..'])
capes=p.grid(*["......lllllllll.......","....llllllllllll......","...lllllllllllll......","...l.l.l.l.l.l.l......"])
add({'id':'c117','cat':117,'n':'Hunting frock','slot':'body','tier':0,'pal':p.pal,
 'remap':remap((0,8,{'X':l_[0],'C':l_[2]*6+l_[1],'c':l_[1],'D':l_[3]})),
 'layers':{'f':[L['f'],[0,0,cape,'o']],'b':[L['b'],[0,0,cape,'o']],'s':[L['s'],[0,0,capes,'o']],'sA':[L['sA'],[0,0,capes,'o']],'sC':[L['sC'],[0,0,capes,'o']]}})

# 118 Powder horn: cow horn with a carved map, wooden plug, on a strap
p=Piece().mat('h',HORN).mat('w',ASH).mat('s',['#1E1208','#3A2614','#4E341C','#664628'])
cv=strap(p,'s',(18,0),(5,9),24,16)
stamp(cv,["w.........","wwhhh.....",".hhHhhhh..",".hh_h_hhhh","..hhhhhhh.","....hhhh.."],0,9)
hn_f=p.grid(*rows(cv))
hn_b=p.grid(*rows(strap(p,'s',(5,0),(18,9),24,11)))
add({'id':'c118','cat':118,'n':'Powder horn','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[0,0,hn_f,'o'],'b':[0,0,hn_b,'o'],'s':[10,9,p.grid("whhh....","whhHhhh.",".hh_hhhh","..hhhhh."),'o']}})

# 119 Drover's hat: buff felt, low crown, very wide brim
p=Piece().mat('f',['#3A3020','#9A8A66','#B8A880','#D2C49E']).mat('b',['#14100A','#2E2418','#3E3222','#544430']).mat('u',['#3A3020','#7A6C4E','#8C7E5E','#9E9070'])
add({'id':'c119','cat':119,'n':"Drover's hat",'slot':'head','tier':0,'pal':p.pal,'layers':brimhat(p,14,3,30,sag=1,crease=True,low=0)})

# 120 Drover's coat: long dark oilcloth coat, split behind for walking and riding
p=Piece().mat('c',['#0A0806','#22190F','#342616','#4A3820'],'sheen')
add({'id':'c120','cat':120,'n':"Drover's coat",'slot':'cloak','tier':0,'pal':p.pal,'layers':longcoat(p,'c',22,vent=True),'sleeve':p.sleeve})

# 121 Riding boots: brown stovepipe boots, polished
p=Piece().mat('l',['#1E0E06','#4A2410','#6E3618','#965024','#D09060'])
l=p.mats['l'][0]
add({'id':'c121','cat':121,'n':'Riding boots','slot':'boots','tier':0,'pal':p.pal,'remap':remap(
 (13,13,{'Y':l[0],'T':l[3],'t':l[2]}),(14,14,{'Y':l[0],'T':l[0],'t':l[0]}),
 (15,21,{'Y':l[0],'T':l[2]+l[3]+l[2]+l[2],'t':l[1]},4),
 (22,24,{'Z':l[0],'B':l[2]+l[4]+l[2]+l[3],'b':l[1]}))})

# 122 Lariat: a coil of hemp rope with a honda knot, hung from the hand
p=Piece().mat('r',HEMP)
RM={'a':('r',3),'b':('r',2),'c':('r',1),'k':('r',0)}
lf=["..kbbk..",".kbaabk.","kba..abk","ba....ab","ba....ab","ba....ab","ba....ab","kba..abk",".kbaabk.","..kbbk..","...kc...","...bk...","....c..."]
ls=["..kbk.","kba.ab","ba...b","ba...b","ba...b","ba...b","kba.ab","..kbk.","..kc..","..b...","...c.."]
add({'id':'c122','cat':122,'n':'Lariat','slot':'weapon','tier':0,'pal':p.pal,'layers':held(raw(p,lf,RM),3,1,raw(p,ls,RM),2,1)})

# 123 Bandana: red neckerchief, white figure print
p=Piece().mat('r',['#3A0806','#8A1A14','#B42420','#D8483A']).mat('w',['#6A6A66','#C8C8C0','#E8E8E0','#FFFFFF'])
RW={'r':('r',2),'d':('r',1),'k':('r',0),'w':('w',3),'R':('r',3)}
bf=["kddRRRRRRddk",".krrwrrwrrk.","..krrrrrrk..","...krwwrk...","....krrk....",".....kk....."]
bb=["kddRRRRRRddk","...kkddkk...","....krrk....","....kddk...."]
bs=["kdRRRRRk","..krrwk.","...krrk.","....kk.."]
add({'id':'c123','cat':123,'n':'Bandana','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[6,0,raw(p,bf,RW),'o'],'b':[6,0,raw(p,bb,RW),'o'],'s':[9,0,raw(p,bs,RW),'o'],'sA':[8,0,raw(p,bs,RW),'o'],'sC':[9,0,raw(p,bs,RW),'o']}})

# 135 Sou'wester: yellow oilskin hat, long back brim
p=Piece().mat('y',['#4A3A08','#C09A18','#E6BE2C','#FADC6A'],'sheen')
SF=["......yyyyyyyyyy......","....yyyyYYyyyyyyyy....","...yyyyyyyyyyyyyyyy...","...yyyyyyyyyyyyyyyy...","..yyyyyyyyyyyyyyyyyy..",".yyyyyyyyyyyyyyyyyyyy.","yyyyyyyyyyyyyyyyyyyyyy","yyy................yyy","yy..................yy"]
SB=["......yyyyyyyyyy......","....yyyyYYyyyyyyyy....","...yyyyyyyyyyyyyyyy...","...yyyyyyyyyyyyyyyy...","..yyyyyyyyyyyyyyyyyy..",".yyyyyyyyyyyyyyyyyyyy.","yyyyyyyyyyyyyyyyyyyyyy","yyyyyyyyyyyyyyyyyyyyyy","yyyyyyyyyyyyyyyyyyyyyy","yyyyyyyyyyyyyyyyyyyyyy",".yyyyyyyyyyyyyyyyyyyy."]
SS=[".......yyyyyyyy.........",".....yyyYYyyyyyyy.......","....yyyyyyyyyyyyyy......","....yyyyyyyyyyyyyyy.....","...yyyyyyyyyyyyyyyyy....","..yyyyyyyyyyyyyyyyyyyyy.",".yyyyyyy.........yyyyyyy","yyyyyy..................","yyyyy...................","yyyyy...................","yyyy....................",".yy....................."]
add({'id':'c135','cat':135,'n':"Sou'wester",'slot':'head','tier':0,'pal':p.pal,'layers':{
 'f':[-1,-3,p.grid(*SF),'h'],'b':[-1,-3,p.grid(*SB),'h'],'s':[-3,-3,p.grid(*SS),'h']}})

# 136 Rubber boots: black rubber to the knee, a rolled top and a pale sole
p=Piece().mat('l',['#0A0C10','#1C2028','#2A3038','#46505C']).mat('s',['#3A3A38','#8A8A84','#A8A8A0','#C8C8C0'])
l=p.mats['l'][0];so=p.mats['s'][0]
add({'id':'c136','cat':136,'n':'Rubber boots','slot':'boots','tier':0,'pal':p.pal,'remap':remap(
 (14,15,{'Y':l[0],'T':l[3]+l[2],'t':l[2]}),
 (16,21,{'Y':l[0],'T':l[2]*3+l[3],'t':l[1]},4),
 (22,22,{'Z':l[0],'B':l[2]+l[3]+l[2],'b':l[1]}),
 (23,23,{'Z':l[0],'B':so[2],'b':so[1]}),(24,24,{'Z':so[0]}))})

# 137 Rescue line: a coil of rope with a cork float, at the hip
p=Piece().mat('r',HEMP).mat('c',['#3A2410','#9A6A3A','#C0905A','#DCB47E'])
RC={'a':('r',3),'b':('r',2),'k':('r',0),'C':('c',3),'c':('c',2),'d':('c',1),'K':('c',0)}
rl=[".kbbk....",
    "kbaabk...",
    "ba..ab...",
    "ba..ab...",
    "kbaabk...",
    ".kbbkKcK.",
    "....KCcdK",
    "....KcddK",
    ".....KdK."]
add({'id':'c137','cat':137,'n':'Rescue line','slot':'trinket','tier':0,'pal':p.pal,'layers':hip(raw(p,rl,RC),(14,7),(2,7),(10,7))})

# 138 Oilskin coat: long yellow oilskin, buckled shut
p=Piece().mat('y',['#4A3A08','#C09A18','#E6BE2C','#FADC6A'],'sheen').mat('b',['#101010','#2A2A2A','#3C3C3C','#5A5A5A','#9A9A9A'])
L=longcoat(p,'y',20,vent=False)
F=L['f'][2]
y_=p.mats['y'][0];bk=p.mats['b'][0]
for r in range(1,20):
    row=list(F[r])
    lo,hi=(8,16) if r<=9 else (8,16)
    if r>=10 and r<=12:lo,hi=(8,16)
    for c in range(lo,hi):row[c]=y_[2] if c not in (11,12) else (y_[1] if c==11 else y_[2])
    if r in (3,6,9,13,16):row[11]=bk[3];row[12]=bk[4]
    F[r]=''.join(row)
add({'id':'c138','cat':138,'n':'Oilskin coat','slot':'cloak','tier':0,'pal':p.pal,'sleeve':p.sleeve,'layers':L})
