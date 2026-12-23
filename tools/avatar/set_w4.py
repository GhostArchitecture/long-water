"""Water sets, batch 4: the Carrying Water (230-235), the Climbing Water (236-241) and the Many Water (242-247).
Original work, drawn for the 48 px walker."""
from wkit import *
from set5 import coat,coatL

# ============================== THE CARRYING WATER: Cup-Measurers ==============================
# 230 Silt-brimmed hat: felt gone the colour of the river, a brown leather band
p=Piece().mat('f',['#2A241A','#6A5E48','#887A60','#A89A7E'],'grain').mat('b',LEATHER).mat('u',['#2A2216','#5A4C36','#6E5E44','#867452'])
piece(230,'Silt-brimmed hat','head',p,layers=brimhat(p,12,5,26,sag=1,band=True,crease=True))

# 231 Sandbar-hand's shirt: faded chambray, leather braces crossed at the back
p=Piece().mat('c',['#1E2A3A','#5A7090','#7088A8','#90A8C4'],'grain').mat('k',LEATHER)
FB=[''.join('k' if c in (8,15) else '.' for c in range(24))]*10
BB=[''.join('k' if c in (8+r,15-r) or c in (9+r,14-r) else '.' for c in range(24)) if r<4 else ''.join('k' if c in (11,12) else '.' for c in range(24)) for r in range(10)]
piece(231,"Sandbar-hand's shirt",'body',p,remap=remap(shirt(p,'c')),layers={'f':[0,0,p.grid(*FB),'o'],'b':[0,0,p.grid(*BB),'o'],'s':[0,0,p.grid(*[''.join('k' if c==14 else '.' for c in range(24))]*10),'o']})

# 232 River-mud cloak: brown wool, the mud rising from the hem
p=Piece().mat('m',['#1A140C','#4A3A26','#5E4A32','#7A6244'],'wool').mat('d',['#0E0A06','#2A2016','#382C1E','#4A3A28'])
piece(232,'River-mud cloak','cloak',p,layers=cape2(p,'m',16,hem=['dmddmddddmdddmddmdddmddd','dddddddddddddddddddddddd','dddddddddddddddddddddddd'],back=lambda r,c,ch:'d' if (r>10 and (r*7+c*3)%5==0) or r>17 else ch))

# 233 Sandbar boots: canvas the colour of a dry bar, freckled with sand
p=Piece().mat('c',['#3E3420','#8C7A54','#AC9A6E','#CABA8E']).mat('s',['#5A4E34','#B8A47A','#D4C296','#EEDEB4'])
co,cs,cb,cl=M(p,'c')[:4];so,ss,sb,sl=M(p,'s')[:4]
piece(233,'Sandbar boots','boots',p,remap=boots(p,'c',top=19,B=cb+sl+cb+cb+sl+cs))

# 234 Marrow's sounding cup: a tin cup on a short chain, hung from a staff with a brass arm
p=Piece().mat('w',ASH,'grain').mat('b',BRASS).mat('i',IRON).mat('t',TIN)
piece(234,"Marrow's sounding cup",'weapon',p,layers=staff(p,["....bbbbbi.","....ww...i.","....ww...i.","....ww..ttt","....ww..ttt","....ww..ttt","....ww...t."],'w'))

# 235 Silt cup badge: the badge of the Carrying Water, a cup half river and half land
p=Piece().mat('t',TIN).mat('u',['#0A1E2E','#1E4A6A','#2E6A92','#7AB4DA']).mat('s',['#2A1E10','#6A5034','#866844','#A6865A'])
piece(235,'Silt cup badge','trinket',p,layers=badge(p.grid("tt.....tt","ttuuuuutt","ttuuUuutt","ttsssssst","ttssssstt",".ttttttt.","..ttttt..")))

# ============================== THE CLIMBING WATER: High-to-Lock ==============================
# 236 Snowmelt toque: white knit, a deep blue band, a pompom
p=Piece().mat('k',['#4A5058','#C2C8CE','#DCE0E4','#F4F6F8'],'wool').mat('r',['#061230','#12285E','#1A367A','#284C9C'])
F,S=knitcap(p);F=[ctr('kkkk',22),ctr('kkkkkk',22)]+F;S=[ctr('kkkk',22),ctr('kkkkkk',22)]+S
piece(236,'Snowmelt toque','head',p,layers={'f':[-1,-5,p.grid(*F),'h'],'b':[-1,-5,p.grid(*F),'h'],'s':[-1,-5,p.grid(*S),'h']})

# 237 Two-climate coat: snow wool down one side, prairie canvas down the other
p=Piece().mat('c',['#3E3420','#8C7A54','#AC9A6E','#CABA8E'],'grain').mat('w',['#4A5058','#B8BEC4','#D2D8DC','#ECF0F2'],'wool')
F,B,S=coat('c',19)
for row in F:
    for c in range(12):
        if row[c]=='c':row[c]='w'
B=[''.join('w' if ch=='c' and c>=12 else ch for c,ch in enumerate(row)) for row in B]
piece(237,'Two-climate coat','body',p,layers=coatL(p,'c',F,B,S),sleeve=p.sleeve)

# 238 Switchback cloak: red-earth wool, a pale switchback trail zigzagging down the back
p=Piece().mat('k',['#2A0C06','#6A2614','#88361E','#A84E30'],'wool').mat('l',['#5A4A34','#C8B48A','#E0CEA4','#F6E8C4'])
def zig(t):
    seg,w=divmod(t,7);x=3+round(w*17/6);return x if seg%2==0 else 23-x
def switch(r,c,ch):
    if r<3:return ch
    a,b=zig(r-3),zig(r-2);return 'l' if min(a,b)<=c<=max(a,b) else ch
piece(238,'Switchback cloak','cloak',p,layers=cape2(p,'k',16,back=switch))

# 239 Scree-to-towpath boots: grey with scree at the shin, black with towpath at the sole
p=Piece().mat('g',['#1E2024','#56595E','#6E7278','#8C9096']).mat('k',['#040404','#121212','#1C1C1C','#2A2A2A'])
go,gs,gb,gl=M(p,'g')[:4]
piece(239,'Scree-to-towpath boots','boots',p,remap=boots(p,'g',top=17,shoe='k',T=gb+gl+gs+gb))

# 240 Headwater staff: a white stone from the snowline, a thread of blue running down the shaft
p=Piece().mat('w',['#4A5058','#C2C8CE','#DCE0E4','#F4F6F8']).mat('u',['#0A2A4A','#1E5A8E','#2E74B0','#5A9ADA']).mat('s',HICK,'grain')
def trickle(cv,x,y0):
    for y in range(y0,y0+14):cv[y][x]='u'
piece(240,'Headwater staff','weapon',p,layers=staff(p,["..ww..",".wwww.","wwWwww","wwwwww",".wwww.","..ww.."],'s',paint=trickle))

# 241 Mountain-and-lock badge: the badge of the Climbing Water, a white peak over a lock gate
p=Piece().mat('w',['#4A5058','#C2C8CE','#DCE0E4','#F4F6F8']).mat('g',GRANITE)
piece(241,'Mountain-and-lock badge','trinket',p,layers=badge(p.grid("...ww...","..wwww..",".wwwwww.","gggggggg","gg#gg#gg","gg#gg#gg","gggggggg")))

# ============================== THE MANY WATER: Twelve-Book Readers ==============================
# 242 Reader's broad hat: low-crowned brown felt, a wide flat brim, an ochre band
p=Piece().mat('f',['#140E08','#3A2A1A','#4C3824','#624A32'],'grain').mat('b',['#3A2A06','#8A6A1E','#AA8630','#CCA648']).mat('u',['#0E0A06','#2A1E12','#36281A','#463424'])
piece(242,"Reader's broad hat",'head',p,layers=brimhat(p,12,3,28,sag=0,band=True,crease=False,low=1))

# 243 Vest of twelve pockets: khaki, six slot pockets a side, a brass button
p=Piece().mat('v',['#22200E','#4E4A24','#666030','#827A42'],'grain').mat('k',['#14120A','#2E2A16','#3A361E','#4A4428']).mat('b',BRASS)
vf=["vvvv....vvvv","vkvkv..vkvkv","vkvkv..vkvkv","vvvvv..vvvvv","vkvkvv.vkvkv","vkvkvv.vkvkv","vvvvvvbvvvvv","vkvkvvvvkvkv","vkvkvvvvkvkv","vvvv.vv.vvvv"]
vb=["vvvvvvvvvvvv"]*9+["vvvvv..vvvvv"]
vs=[".vvvvvvvv",".vvvvvkvk","vvvvvvkvk","vvvvvvvvv","vvvvvvkvk","vvvvvvkvk","vvvvvvvvv","vvvvvvkvk","vvvvvvkvk","vvvvvvvv."]
piece(243,'Vest of twelve pockets','body',p,layers=vest(p,vf,vb,vs))

# 244 Twelve-stripe cloak: twelve stripes down the back in indigo, river blue and sand
p=Piece().mat('k',['#060A1E','#141C46','#1C285E','#28387E'],'wool').mat('l',['#0E2A44','#24587E','#3070A0','#5A98C8']).mat('m',['#4A3E22','#A8925E','#C4AE78','#E0CC98'])
piece(244,'Twelve-stripe cloak','cloak',p,layers=cape2(p,'k',16,back=lambda r,c,ch:'klm'[(c//2)%3] if r>=3 else ch))

# 245 Coastal-prairie boots: tan leather to the shin, a red-brown stitch line up the shaft
p=Piece().mat('l',['#2A1A0A','#6A4A26','#8A6234','#AA7E48']).mat('r',['#2A0C06','#6A2614','#88361E','#A84E30'])
lo,ls,lb,ll=M(p,'l')[:4];rb=M(p,'r')[2]
piece(245,'Coastal-prairie boots','boots',p,remap=boots(p,'l',top=16,T=''.join(rb if c in (8,9,14,15) else lb for c in range(24)),extra=[(16,21,{'T':''.join(rb if c in (8,15) else lb for c in range(24))},24)]))

# 246 Staff of twelve bookmarks: a brass bar, twelve silk ribbons hanging from it in three colours
p=Piece().mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A']).mat('u',['#06142C','#163470','#204894','#3462B4']).mat('y',['#4A3606','#B08A26','#CEA83C','#E8C25A']).mat('b',BRASS).mat('w',['#2E1E10','#5E4224','#86603A','#AE8458'],'grain')
piece(246,'Staff of twelve bookmarks','weapon',p,layers=staff(p,["bbbbbbbbbbbb","ruyruyruyruy","ruyruyruyruy","ruyruyruyruy","ru.ruyr.yruy",".u.r.y..y.u."],'w'))

# 247 Twelve-ribbon badge: the badge of the Many Water, a brass rosette and its ribbons in one knot
p=Piece().mat('b',BRASS).mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A']).mat('u',['#06142C','#163470','#204894','#3462B4']).mat('y',['#4A3606','#B08A26','#CEA83C','#E8C25A'])
piece(247,'Twelve-ribbon badge','trinket',p,layers=badge(p.grid(".bbbbb.","bbbBbbb","bbbbbbb",".bbbbb.",".ruyru.",".ruyru.",".r.y.u.")))
