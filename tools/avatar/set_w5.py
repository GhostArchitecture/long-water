"""Water sets, batch 5: the Dry Water (248-253), the Promised Water (254-259) and the Spent Water (260-265).
Original work, drawn for the 48 px walker."""
from wkit import *
from set5 import coat,coatL

SAND=['#4A3E26','#A8946A','#C4B084','#E0CEA4']
RIVER=['#0A1E2E','#1E4A6A','#2E6A92','#7AB4DA']

# ============================== THE DRY WATER: Bed-Sweepers ==============================
# 248 Sweeper's sun hood: undyed linen, loose about the face
p=Piece().mat('h',SAND,'grain').mat('b',['#3A2E1A','#7A6848','#988458','#B49E6E'])
piece(248,"Sweeper's sun hood",'head',p,layers=hood(p))

# 249 Dust coat: a long pale duster, split behind for walking
p=Piece().mat('c',['#3A3426','#8A8064','#A69C7E','#C4BA9C'],'grain')
piece(249,'Dust coat','body',p,layers=longcoat(p,'c',21,vent=True),sleeve=p.sleeve)

# 250 Shade cloak: indigo cotton, bleached pale across the shoulders where the sun sat
p=Piece().mat('k',['#060A1E','#141C46','#1C285E','#28387E'],'grain').mat('l',['#2A3448','#6A7C9A','#8496B2','#A4B4CC'])
piece(250,'Shade cloak','cloak',p,layers=cape2(p,'k',16,back=lambda r,c,ch:'l' if r<7 or (r<9 and (c*3+r)%4==0) else ch))

# 251 Arroyo boots: sun-cracked tan leather
p=Piece().mat('c',['#3A2A14','#8A6A3E','#A8844E','#C6A26A'])
co,cs,cb,cl=M(p,'c')[:4]
piece(251,'Arroyo boots','boots',p,remap=boots(p,'c',top=18,T=cb+cl+cb+co+cb+cb+cs,B=cb+cl+co+cb+cb))

# 252 The Long Broom: a long-handled broom of bound straw, for keeping the riverbed swept
p=Piece().mat('w',ASH,'grain').mat('h',['#4A3A14','#B09450','#CCB06A','#E8CE8C']).mat('c',['#2A0C06','#6A2614','#88361E','#A84E30'])
piece(252,'The Long Broom','weapon',p,layers=staff(p,["..ww...","..ww...","..ww..."],'w',foot=["..ccc..",".hhhhh.","hhhhhhh","hhHhhhh","hhhhhhh","hhhhhhh","h.h.h.h"]))

# 253 Swept-bed badge: the badge of the Dry Water, a swept bed across an ochre disc
p=Piece().mat('o',['#3A2406','#8A5A1A','#AA742A','#CA9040']).mat('w',SAND)
piece(253,'Swept-bed badge','trinket',p,layers=badge(p.grid(".ooooo.","ooooooo","wwooooo","owwwooo","oooowww","ooooooo",".ooooo.")))

# ============================== THE PROMISED WATER: Compact-Keepers ==============================
# 254 Weir-measurer's cap: olive canvas, a black peak, a brass rule at the brow
p=Piece().mat('a',['#1E2010','#4E5228','#646A34','#808844'],'grain').mat('v',['#020204','#0C0C10','#16161C','#26262E'],'sheen').mat('b',BRASS)
piece(254,"Weir-measurer's cap",'head',p,layers=peakcap(p,'a','v',badge=["!bbb!"]))

# 255 Coat lined with promises: dark wool, the lining written over in ink, showing at both fronts
p=Piece().mat('c',['#0A0A0E','#1C1C26','#282834','#383848'],'wool').mat('p',PAPER)
F,B,S=coat('c',19)
for r,row in enumerate(F):
    idx=[j for j,ch in enumerate(row) if ch=='c']
    for j in [max([j for j in idx if j<12],default=None),min([j for j in idx if j>=12],default=None)]:
        if j is not None and r>0:row[j]='p' if r%2 else '_'
piece(255,'Coat lined with promises','body',p,layers=coatL(p,'c',F,B,S),sleeve=p.sleeve)

# 256 Canyon-strata cloak: red, ochre and cream in bands, like the walls the river cut
p=Piece().mat('k',['#2A0C06','#6A2614','#88361E','#A84E30'],'grain').mat('l',['#3A2406','#8A5A1A','#AA742A','#CA9040'],'grain').mat('m',['#4A4032','#B4A68A','#D0C2A4','#ECE0C4'],'grain')
piece(256,'Canyon-strata cloak','cloak',p,layers=cape2(p,'k',16,back=lambda r,c,ch:'klm'[((r+(c//6)%2)//3)%3] if r>=3 else ch))

# 257 Slickrock boots: red suede the colour of the rock, pale soles
p=Piece().mat('r',['#2A0E06','#7A3418','#9A4622','#BA6236']).mat('s',['#4A4032','#B4A68A','#D0C2A4','#ECE0C4'])
piece(257,'Slickrock boots','boots',p,remap=boots(p,'r',top=18,extra=[(24,24,{'Z':M(p,'s')[1]})]))

# 258 Stream-gauge rod: painted white, marked in red at every tenth, a brass cap
p=Piece().mat('p',['#4A4A44','#C8C8BE','#E4E4DA','#FAFAF2']).mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A']).mat('b',BRASS)
def gauge(cv,x,y0):
    for y in range(y0,y0+24):
        cv[y][x]='p';cv[y][x+1]='p'
        if (y-y0)%3==0:cv[y][x+1]='r'
        if (y-y0)%6==0:cv[y][x]='r'
piece(258,'Stream-gauge rod','weapon',p,layers=staff(p,[".bbbb.","bbBbbb",".bbbb."],'p',paint=gauge))

# 259 Split-drop badge: the badge of the Promised Water, one drop divided before it fell
p=Piece().mat('u',RIVER)
piece(259,'Split-drop badge','trinket',p,layers=badge(p.grid("...u...","..uuu..",".uu.uu.","uuu.uuu","uUu.uuu",".uu.uu.","..u.u..")))

# ============================== THE SPENT WATER: Last-Mile Keepers ==============================
# 260 Heat veil: a light sand hood with a gauze veil across the face
p=Piece().mat('v',['#8A8678','#D8D4C6','#ECE8DA','#FAF8F0']).mat('h',SAND,'grain').mat('b',['#3A2E1A','#7A6848','#988458','#B49E6E'])
L=hood(p)
vf=[''.join('!' if 6<=r<=15 and 5<=c<=16 and r%2==0 and (r//2+c)%2==0 else '.' for c in range(22)) for r in range(17)]
vs=[''.join('!' if 6<=r<=15 and 13<=c<=19 and r%2==0 and (r//2+c)%2==0 else '.' for c in range(22)) for r in range(17)]
L['f']=[L['f'],[-1,-1,p.grid(*vf),'h']];L['s']=[L['s'],[-1,-1,p.grid(*vs),'h']]
piece(260,'Heat veil','head',p,layers=L)

# 261 Salt-flat smock: white cotton to the thigh, stiff with salt at the hem
p=Piece().mat('s',['#4A4A46','#BABAB2','#D6D6CE','#F0F0EA'],'grain').mat('x',['#6A6A64','#E4E4DE','#F4F4F0','#FFFFFF'])
S=skirt(p,['s','s','s','x','x'])
piece(261,'Salt-flat smock','body',p,remap=remap(shirt(p,'s')),layers=S)

# 262 Mirage cloak: pale sky above, sand below, a shimmer where they meet
p=Piece().mat('l',['#3A4A5A','#8AA4BC','#A6BED4','#C6DAEA'],'sheen').mat('k',SAND,'grain').mat('w',['#8A9AA8','#DCE8F2','#ECF4FA','#FFFFFF'])
def mirage(r,c,ch):
    if r<9:return 'l'
    if r in (9,10,12) and (c+(r%2)*2)%4<2:return 'w'
    return ch
piece(262,'Mirage cloak','cloak',p,layers=cape2(p,'k',16,back=mirage))

# 263 Delta-mud boots: grey-green mud dried and cracked into tiles
p=Piece().mat('m',['#1A1E16','#4A5240','#5E6852','#788466'])
mo,ms,mb,ml=M(p,'m')[:4]
piece(263,'Delta-mud boots','boots',p,remap=boots(p,'m',top=17,T=mb+mb+mo+mb+ml+mb+mo,B=mb+ml+mb+mo+mb+mb))

# 264 Dry-gauge staff: a brass gauge on a staff, its needle resting at nothing
p=Piece().mat('b',BRASS).mat('p',PAPER).mat('w',HICK,'grain')
piece(264,'Dry-gauge staff','weapon',p,layers=staff(p,[".bbbbb.","bpppppb","bpppppb","b##pppb","bpppppb",".bbbbb.","..bbb.."],'w'))

# 265 Last-drop badge: the badge of the Spent Water, one drop kept for the sea
p=Piece().mat('u',RIVER)
piece(265,'Last-drop badge','trinket',p,layers=badge(p.grid("...u...","..uuu..",".uuuuu.",".uUuuu.",".uuuuu.","..uuu..")))
