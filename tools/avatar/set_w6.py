"""Water sets, batch 6: the Kept Water (266-271), the Heavy Water (272-277) and the Meeting Water (278-283).
Original work, drawn for the 48 px walker."""
from wkit import *
from set5 import coat,coatL

SALT=['#6A6A64','#E4E4DE','#F4F4F0','#FFFFFF']
RIVER=['#0A1E2E','#1E4A6A','#2E6A92','#7AB4DA']

# ============================== THE KEPT WATER: Sink-Wardens ==============================
# 266 Cloud-watcher's hat: tall-crowned pale grey felt, a sky-blue band
p=Piece().mat('f',['#3A3E44','#8A9098','#A6ACB4','#C6CCD2'],'grain').mat('b',['#1A3A5A','#3A6E9A','#5088B4','#78A8D2']).mat('u',['#2A2E34','#646A72','#7A8088','#90969E'])
piece(266,"Cloud-watcher's hat",'head',p,layers=brimhat(p,12,6,24,sag=1,band=True,crease=True))

# 267 Alkali coat: long grey wool crusted white where the dust settled
p=Piece().mat('c',['#1A1C20','#44484E','#585E64','#70767E'],'wool').mat('x',SALT)
F,B,S=coat('c',20)
al=lambda r,c:r>2 and ((r*5+c*3)%11==0 or (r>14 and (r+c)%4==0))
for r,row in enumerate(F):
    for c,ch in enumerate(row):
        if ch=='c' and al(r,c):row[c]='x'
B=[''.join('x' if ch=='c' and al(r,c) else ch for c,ch in enumerate(row)) for r,row in enumerate(B)]
piece(267,'Alkali coat','body',p,layers=coatL(p,'c',F,B,S),sleeve=p.sleeve)

# 268 Salt-rimed cloak: dark wool, rimed white at the hem and across the shoulders
p=Piece().mat('k',['#04060A','#10141C','#181E28','#242C3A'],'wool').mat('x',SALT)
piece(268,'Salt-rimed cloak','cloak',p,layers=cape2(p,'k',16,hem=[''.join('x' if c%4==1 else 'k' for c in range(24)),''.join('x' if c%2 else 'k' for c in range(24)),'x'*24],back=lambda r,c,ch:'x' if r<5 and (r*3+c)%5==0 else ch))

# 269 Playa boots: pale leather for the dry lakebed, cracked into tiles
p=Piece().mat('p',['#4A4638','#ACA68E','#C8C2A8','#E2DCC4'])
po,ps,pb,pl=M(p,'p')[:4]
piece(269,'Playa boots','boots',p,remap=boots(p,'p',top=18,T=pb+pl+pb+po+pb+pb,B=pb+pl+po+pb+pb+ps))

# 270 Brine staff: pink salt crystal grown in a brine pool, set on a staff
p=Piece().mat('p',['#5A2A3A','#C86A8A','#E08AA6','#F6B4C8']).mat('w',HICK,'grain').mat('h',HEMP)
piece(270,'Brine staff','weapon',p,layers=staff(p,["...p...","..ppp.p","p.pPp.p",".ppppp.","ppppppp",".ppppp.","..hhh.."],'w'))

# 271 A ring with no gap: the badge of the Kept Water, closed all the way round
p=Piece().mat('m',PEWTER)
piece(271,'A ring with no gap','trinket',p,layers=badge(p.grid("..mmmmm..",".mmMmmmm.","mmMmmmmmm","mmm...mmm","mmm...mmm","mmm...mmm","mmmmmmmmm",".mmmmmmm.","..mmmmm..")))

# ============================== THE HEAVY WATER: Door-Wardens ==============================
# 272 Drip-brim rain hat: waxed green, the brim dripping behind
p=Piece().mat('d',['#5A7A8A','#A6C6D6','#C6E0EC','#E8F6FF']).mat('f',['#0A1A10','#1E3A26','#2A4E34','#3A6646'],'sheen').mat('u',['#06120A','#142A1A','#1C3824','#284A32'])
L=brimhat(p,12,4,26,sag=2,band=False,crease=False)
dx,dy,g,_=L['b'];H=len(g)
L['b']=[L['b'],[dx,dy+H,p.grid(*['.!....!.....!.....!...!...'[:len(g[0])],'....!.....!....!.....!...'[:len(g[0])]]),'h']]
piece(272,'Drip-brim rain hat','head',p,layers=L)

# 273 Oiled canvas coat: long tan canvas oiled until the rain beads on it
p=Piece().mat('c',['#2A220E','#6A5A2E','#88763E','#A89452'],'sheen')
piece(273,'Oiled canvas coat','body',p,layers=longcoat(p,'c',20,vent=True),sleeve=p.sleeve)

# 274 Moss cloak: dark green wool grown over with moss on the shoulders
p=Piece().mat('k',['#060E08','#142A18','#1C3A22','#284E30'],'wool').mat('l',['#1A3A0E','#3E6E22','#548A2E','#74AA44'])
def moss(r,c,ch):
    if r<6 and (r*3+c*5)%7<4:return 'l'
    if r<12 and (r*3+c*5)%7<2:return 'l'
    if (r*3+c*5)%11==0:return 'l'
    return ch
piece(274,'Moss cloak','cloak',p,layers=cape2(p,'k',16,hem=[''.join('.' if c%6==4 else 'k' for c in range(24))],back=moss))

# 275 Fish-ladder boots: grey rubber, pale steps worked up the side like the ladder beside a dam
p=Piece().mat('g',['#14181C','#3A4248','#4C565E','#646E78'],'sheen').mat('l',['#3A4A56','#8AA0B0','#A8BCCA','#C8DAE6'])
go,gs,gb,gl=M(p,'g')[:4];ll=M(p,'l')[2]
piece(275,'Fish-ladder boots','boots',p,remap=remap((16,21,{'Y':go,'T':gb+gb+gb+ll,'t':gs},2),(22,24,{'Z':go,'B':gb+gl+gb,'b':gs})))

# 276 Doorkeeper's key-pole: an iron ring of brass keys on a pole
p=Piece().mat('i',IRON).mat('b',BRASS).mat('w',ASH,'grain')
piece(276,"Doorkeeper's key-pole",'weapon',p,layers=staff(p,["..iiiii..",".ii...ii.","ii.....ii","ii.....ii",".ii...ii.","..iiiii..","..b...b..","..b...b..",".bb...bb."],'w'))

# 277 Open-door badge: the badge of the Heavy Water, a door left open on the river
p=Piece().mat('d',LEATHER).mat('u',RIVER)
piece(277,'Open-door badge','trinket',p,layers=badge(p.grid("ddddddd","duuu##d","duUu##d","duuu##d","duuu##d","duuu##d","ddddddd")))

# ============================== THE MEETING WATER: Two-Hand Clerks ==============================
# 278 Delta fog cap: soft fog-grey wool, a grey peak
p=Piece().mat('a',['#3A3E42','#7E848A','#969CA2','#B2B8BE'],'wool').mat('v',['#1A1C1E','#3A3E42','#4A4E54','#5E646A'])
piece(278,'Delta fog cap','head',p,layers=peakcap(p,'a','v',h=4))

# 279 Coat in two river colours: teal down one side, russet down the other, woven together at the hem
p=Piece().mat('c',['#0A2224','#1E4E52','#2A666A','#3E8488'],'wool').mat('r',['#2A1206','#6A3418','#884622','#A86234'],'wool')
F,B,S=coat('c',20)
mix=lambda r,c,left:(('c' if (r+c)%2 else 'r') if r>=16 else ('c' if left else 'r'))
for r,row in enumerate(F):
    for c,ch in enumerate(row):
        if ch=='c':row[c]=mix(r,c,c<12)
B=[''.join(mix(r,c,c>=12) if ch=='c' else ch for c,ch in enumerate(row)) for r,row in enumerate(B)]
piece(279,'Coat in two river colours','body',p,layers=coatL(p,'c',F,B,S),sleeve=p.sleeve)

# 280 Tule fog cloak: reed green above, fog white below, the ground disappearing first
p=Piece().mat('k',['#141A0E','#3A4628','#4C5A34','#646E44'],'grain').mat('w',['#6A7076','#C2C8CC','#D6DADE','#ECEEF0'],'wool')
def tule(r,c,ch):
    if r>=10:return 'w' if r>=12 or (c+r)%3 else ch
    return '_' if r>=3 and c%3==0 else ch
piece(280,'Tule fog cloak','cloak',p,layers=cape2(p,'k',16,back=tule))

# 281 Slough boots: black rubber to the knee, a red band at the top
p=Piece().mat('k',['#040404','#101012','#1A1A1E','#28282E'],'sheen').mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A'])
ro,rs,rb,rl=M(p,'r')[:4]
piece(281,'Slough boots','boots',p,remap=boots(p,'k',top=15,extra=[(15,15,{'T':rb,'t':rs,'Y':ro})]))

# 282 Two-handed ledger pole: two ledgers hung from one pole, one green, one red
p=Piece().mat('g',['#0A2214','#1E5032','#2C6C46','#46905E']).mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A']).mat('p',PAPER).mat('b',BRASS).mat('w',HICK,'grain')
piece(282,'Two-handed ledger pole','weapon',p,layers=staff(p,["bbbbbbbbbb","gggg..rrrr","gGgg..rRrr","gggg..rrrr","gggg..rrrr","pppp..pppp"],'w'))

# 283 Joined-rivers badge: the badge of the Meeting Water, two rivers become one on a disc of valley sand
p=Piece().mat('s',['#4A3E26','#A8946A','#C4B084','#E0CEA4']).mat('u',RIVER)
piece(283,'Joined-rivers badge','trinket',p,layers=badge(p.grid(".sssssss.","suusssuus","ssuusuuss","sssuuusss","sssuuusss","ssssussss",".sssusss.","..sssss..")))
