"""Legendaries (73-74, 98, 148, 165-170) and mythics (171-175): the top of the catalog.
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr,brimhat,skirt
from set2 import hip
from set_w1 import cape,PEWTER,BRASS,CANAL
from set5 import coat,coatL

GOLD=['#3A2608','#8A6418','#C89A30','#F2D272','#FFF6C8']
STEEL=['#14181C','#5A626C','#8A929C','#C6CCD4','#FFFFFF']
SILVER=['#2A2E34','#8A929C','#B4BCC6','#E2E8EE','#FFFFFF']
PALEBRASS=['#4A3E1E','#BCA866','#D6C488','#F0E2B0','#FFFBE8']
RUST=['#1E0A04','#5A2210','#7A3418','#9A4A24']
FLAME=['#5A2A04','#E8862A','#FFC24A','#FFF0B0','#FFFFFF']
WATER=['#04142A','#0E2E58','#164278','#22609E','#BEE6FF']
def pendant(g,f=(10,3),s=(14,3)):return {'f':[f[0],f[1],g,'o'],'b':[f[0],f[1],g,'u'],'s':[s[0],s[1],g,'o']}
def waves(k,w,n,ph=0):
    """Rows of slow water: a light ripple drifting across a dark weave."""
    out=[]
    for r in range(n):
        row=''.join(w if (c+2*r+ph)%7 in (0,1) and r%2==0 else k for c in range(24))
        out.append(row)
    return out

# ============================== LEGENDARY ==============================
# 73 The Lock-keeper's Lamp: a tall staff, a brass lamp at the top whose flame holds level however it is held
p=Piece().mat('w',HICK,'grain').mat('b',BRASS).mat('f',FLAME)
top=["...b...","..bbb..",".bbbbb.","bffffffb"[:7],"bfF!Ffb","bfffffb",".bbbbb.","..bbb.."]
cv=canvas(7,46);stamp(cv,top,0,0);pole(cv,2,8,2,45,'w');put(cv,2,45,'#');put(cv,3,45,'#')
lf=p.grid(*rows(cv))
cs=canvas(12,44);stamp(cs,top,4,0);pole(cs,6,8,3,43,'w')
ls_=p.grid(*rows(cs))
add({'id':'c73','cat':73,'n':"The Lock-keeper's Lamp",'slot':'weapon','tier':4,'pal':p.pal,'layers':{'f':[-4,-32,lf,'h'],'b':[-4,-32,lf,'u'],'s':[-5,-30,ls_,'h']}})

# 74 Coat of the Long Level: navy, its lining a map of every lock stitched in gold, showing at the fronts and hem
p=Piece().mat('c',['#04081A','#0E183A','#162452','#203470'],'wool').mat('g',GOLD)
F,B,S=coat('c',20)
for r in range(1,20):
    row=F[r];idx=[j for j,ch in enumerate(row) if ch=='c'];left=[j for j in idx if j<12];right=[j for j in idx if j>=12]
    if left and r%2==0:row[max(left)]='g'
    if right and r%2==1:row[min(right)]='g'
for j,ch in enumerate(F[19]):
    if ch=='c' and j%2==0:F[19][j]='g'
add({'id':'c74','cat':74,'n':'Coat of the Long Level','slot':'body','tier':4,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 98 The Upper Mill Governor: a staff topped with a brass flyball governor, its two balls flung out
p=Piece().mat('w',WALNUT:=['#1A0E06','#4A2C14','#66401E','#865A2C'],'grain').mat('b',BRASS).mat('i',IRON)
top=["...bb...","bb.ii.bb","bBbiibBb",".b.ii.b.","..bii.b."[:8],"...ii...","..bbbb..","...ii..."]
cv=canvas(8,44);stamp(cv,top,0,0);pole(cv,3,8,3,43,'w');put(cv,3,43,'#');put(cv,4,43,'#')
gf=p.grid(*rows(cv))
cs=canvas(12,42);stamp(cs,top,2,0);pole(cs,5,8,3,41,'w')
gs=p.grid(*rows(cs))
add({'id':'c98','cat':98,'n':'The Upper Mill Governor','slot':'weapon','tier':4,'pal':p.pal,'layers':{'f':[-4,-30,gf,'h'],'b':[-4,-30,gf,'u'],'s':[-4,-28,gs,'h']}})

# 148 Oar of the Last Boat: a long oar banded in brass, its blade painted canal-blue
p=Piece().mat('w',ASH,'grain').mat('b',BRASS).mat('u',['#0A2234','#1E4E70','#2E6A92','#4A8AB4'])
cv=canvas(7,48)
for yy in range(0,31):put(cv,2,yy,'w');put(cv,3,yy,'w')
for yy in (4,12,20,28):
    for xx in range(1,5):put(cv,xx,yy,'b')
stamp(cv,[".www.","wwwww","uuuuu","uUuuu","uuuuu","uuuuu","uuuuu","uuuuu","uuuuu","uuuuu","uuuuu","uuuuu",".uuu.","..#.."],1,31)
of=p.grid(*rows(cv))
cs=canvas(30,42);pole(cs,28,0,8,30,'w')
for (x,y) in bres(28,0,8,30)[3::7]:put(cs,x,y,'b');put(cs,x+1,y,'b')
stamp(cs,["...www","..wuuu",".uuuuu","uuUuu.","uuuu..","uuu...","uu....","#....."],2,30)
os_=p.grid(*rows(cs))
add({'id':'c148','cat':148,'n':'Oar of the Last Boat','slot':'weapon','tier':4,'pal':p.pal,'layers':{'f':[-3,-30,of,'h'],'b':[-3,-30,of,'u'],'s':[-4,-30,os_,'h']}})

# 165 Mantle of the Long Water: deep blue, slow water drifting through the weave
p=Piece().mat('k',['#020A1A','#081A3A','#0E2850','#16386A'],'wool').mat('w',['#0E2E58','#2A5E96','#3C78B4','#6AA6DA'])
L=cape(p,'k',12,short=False)
L['b']=[L['b'],[0,3,p.grid(*waves('k','w',13)),'o']]
add({'id':'c165','cat':165,'n':'Mantle of the Long Water','slot':'cloak','tier':4,'pal':p.pal,'layers':L})

# 166 The First Cut: an iron spade with a D-grip, a brass plate riveted to the blade
p=Piece().mat('w',ASH,'grain').mat('i',IRON).mat('b',BRASS)
cv=canvas(7,34);stamp(cv,["wwwww","w...w","wwwww"],1,0)
for yy in range(3,22):put(cv,3,yy,'w')
stamp(cv,[".iii.","iiiii","ibbbi","ibBbi","iiiii","iiiii","iiiii",".iii.","..i.."],1,22)
sf=p.grid(*rows(cv))
cs=canvas(20,32);stamp(cs,["www","w.w","www"],0,0);pole(cs,2,3,10,21,'w');stamp(cs,["..ii..",".iiiii","iibbii","iiBbii",".iiiii","..iii."],8,21)
ss=p.grid(*rows(cs))
add({'id':'c166','cat':166,'n':'The First Cut','slot':'weapon','tier':4,'pal':p.pal,'layers':held(sf,3,1,ss,1,1)})

# 167 Helm of the Court of Air: an open helm of pale brass, small wind vanes for a crest
p=Piece().mat('b',PALEBRASS).mat('v',['#3A3018','#9A8656','#B8A472','#D8C692'])
HF=["........v.v.........",".......vvvvv........","....bbbbbbbbbbbb....","..bbBBbbbbbbbbbbbb..",".bBbbbbbbbbbbbbbbbb.",".bbbbbbbbbbbbbbbbbb.","bb.bbbbbbbbbbbbbb.bb","bb................bb","bb................bb"]
HB=["........v.v.........",".......vvvvv........","....bbbbbbbbbbbb....","..bbBBbbbbbbbbbbbb..",".bBbbbbbbbbbbbbbbbb.",".bbbbbbbbbbbbbbbbbb.","bbbbbbbbbbbbbbbbbbbb","bbbbbbbbbbbbbbbbbbbb","bbbbbbbbbbbbbbbbbbbb"]
HS=[".......v.v..........","......vvvvv.........","....bbbbbbbbbbb.....","..bbBBbbbbbbbbbbb...",".bBbbbbbbbbbbbbbbbb.",".bbbbbbbbbbbbbbbbbbb","bbbbbbbbbbbbb.......","bbbbbbbbbbb.........","bbbbbbbbbb.........."]
add({'id':'c167','cat':167,'n':'Helm of the Court of Air','slot':'head','tier':4,'pal':p.pal,'layers':{'f':[0,-3,p.grid(*HF),'h'],'b':[0,-3,p.grid(*HB),'h'],'s':[0,-3,p.grid(*HS),'h']}})

# 168 Hauberk of Lock Iron: mail forged from lock-gate iron, its links gone rust-red, to mid-thigh
p=Piece().mat('m',RUST,'wool')
m_=p.mats['m'][0]
add({'id':'c168','cat':168,'n':'Hauberk of Lock Iron','slot':'body','tier':4,'pal':p.pal,'remap':remap((0,12,{'X':m_[0],'C':m_[2]+m_[1]+m_[3]+m_[1],'c':m_[1],'D':m_[3]},2)),'layers':skirt(p,['m']*4,slit=True)})

# 169 Ring of the Held Gate: an iron ring with a gate on a hinge, worn on a cord at the chest
p=Piece().mat('i',IRON).mat('c',['#3A2C14','#8A7044','#B09264','#D2B886']).mat('g',BRASS)
add({'id':'c169','cat':169,'n':'Ring of the Held Gate','slot':'trinket','tier':4,'pal':p.pal,'layers':pendant(p.grid("c...c",".c.c.",".iii.","iggi.","igig.","iggi.",".iii."),(10,2),(14,2))})

# 170 Boots of the Divide: each boot dyed for a different river basin, one blue, one green
p=Piece().mat('l',['#04060A','#141A22','#1E2630','#2C3642']).mat('u',['#0A1A34','#1E3C70','#2E5694','#4A76B8']).mat('g',['#0A2414','#1E5032','#2C6C46','#46905E'])
lo=p.mats['l'][0][0];BL=p.mats['u'][0];GR=p.mats['g'][0]
row=lambda a:''.join([a]*12)
add({'id':'c170','cat':170,'n':'Boots of the Divide','slot':'boots','tier':4,'pal':p.pal,'remap':remap(
 (18,21,{'Y':lo,'T':row(BL[2])+row(GR[2]),'t':row(BL[1])+row(GR[1])},24),(22,24,{'Z':lo,'B':row(BL[3])+row(GR[3]),'b':row(BL[1])+row(GR[1])},24))})

# ============================== MYTHIC ==============================
# 171 The Level: a brass spirit level whose bubble is a drop of the Long Water, lit from within
p=Piece().mat('b',BRASS).mat('w',WATER)
add({'id':'c171','cat':171,'n':'The Level','slot':'trinket','tier':5,'pal':p.pal,'layers':hip(p.grid("bbbbbbbbb","bwwW!Wwwb","bbbbbbbbb"),(13,8),(2,8),(11,8))})

# 172 Crown of the Four Courts: four metals in turn round the brow, water-silver, mask-gilt, air-brass, razor-steel
p=Piece().mat('s',SILVER).mat('g',GOLD).mat('b',PALEBRASS).mat('r',STEEL)
add({'id':'c172','cat':172,'n':'Crown of the Four Courts','slot':'head','tier':5,'pal':p.pal,'layers':{
 'f':[0,0,p.grid("..s....g....b....r..",".sss..ggg..bbb..rrr.","sssssggggbbbbbrrrrr.","sSsssgGggbBbbbrRrrr.","sssssggggbbbbbrrrrr."),'h'],
 'b':[0,1,p.grid(".rrr..bbb..ggg..sss.","rrrrrbbbbbgggggsssss","rrrrrbbbbbgggggsssss"),'h'],
 's':[0,0,p.grid("...........g....b...","..........ggg..bbb..",".......ggggggbbbbbbb",".......gGggggbBbbbbb",".......ggggggbbbbbbb"),'h']}})

# 173 The Long Water: a floor-length cloak of moving water, lamps lit along its hem
p=Piece().mat('k',['#020814','#06183A','#0C2652','#14366E'],'wool').mat('w',['#0E2E58','#2E6AA6','#4488C6','#7AB6E8']).mat('f',FLAME)
L=cape(p,'k',18,hem=[''.join('f' if c%4==1 else 'k' for c in range(24)),''.join('F' if c%4==1 else 'k' for c in range(24))])
L['b']=[L['b'],[0,3,p.grid(*waves('k','w',15,ph=3)),'o']]
L['f']=L['f']+[[0,3,p.grid(*[('w'+'.'*22+'w') if r%2==0 else ('k'+'.'*22+'k') for r in range(15)]),'u']]
add({'id':'c173','cat':173,'n':'The Long Water','slot':'cloak','tier':5,'pal':p.pal,'layers':L})

# 174 The Last Key: a key as long as a staff, its bit cut in the shape of the last lock
p=Piece().mat('i',['#06080C','#1E2430','#2E3646','#44506A']).mat('g',GOLD)
cv=canvas(9,48);stamp(cv,["..iiiii..",".ii...ii.","ii..g..ii","ii.ggg.ii","ii..g..ii",".ii...ii.","..iiiii.."],0,0)
for yy in range(7,38):put(cv,4,yy,'i');put(cv,5,yy,'i')
for yy in (12,20,28):put(cv,4,yy,'g');put(cv,5,yy,'g')
stamp(cv,["iiiiii","iii.ii","iiiiii","i.iiii","iiiiii","ii.iii"],4,38)
kf=p.grid(*rows(cv))
cs=canvas(14,46);stamp(cs,[".iiii.","ii..ii","i.gg.i","ii..ii",".iiii."],0,0);pole(cs,3,5,6,37,'i');stamp(cs,["iiiii","ii.ii","iiiii","i.iii","iiiii"],6,38)
ks=p.grid(*rows(cs))
add({'id':'c174','cat':174,'n':'The Last Key','slot':'weapon','tier':5,'pal':p.pal,'layers':{'f':[-6,-30,kf,'h'],'b':[-6,-30,kf,'u'],'s':[-4,-30,ks,'h']}})

# 175 Coat of the First Keeper: a canal-blue greatcoat to the boot, every button a different metal for a different lock
p=Piece().mat('c',CANAL,'wool').mat('b',BRASS).mat('s',SILVER).mat('k',['#2A1206','#7A4020','#A05A30','#C87A48'])
F,B,S=coat('c',21)
mats=['b','s','k']
for n,r in enumerate((1,3,5,7,9,11)):F[r][7]=mats[n%3];F[r][16]=mats[(n+1)%3]
for j,ch in enumerate(F[0]):
    if ch=='c':F[0][j]='b'
add({'id':'c175','cat':175,'n':'Coat of the First Keeper','slot':'body','tier':5,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})
