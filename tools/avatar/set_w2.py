"""Water sets, batch 2: the Turning Water (182-187), the Held Water (194-199) and the Stepped Water (206-211).
Original work, drawn for the 48 px walker."""
from wkit import *

# ============================== THE TURNING WATER: Tide-Reckoners ==============================
# 182 Oilskin sou'wester: buoy-yellow oilskin, the back brim drooping long
p=Piece().mat('f',['#4A3A06','#B8901A','#DCB432','#F6D86A'],'sheen').mat('b',['#3A2C04','#8A6C12','#A88420','#C8A232']).mat('u',['#3A2C04','#806410','#9C7C1C','#B8962C'])
L=brimhat(p,12,4,24,sag=2,band=False,crease=False,low=1)
dx,dy,g,_=L['b'];L['b']=[L['b'],[dx+3,dy+len(g)-1,p.grid('f'*18,'.'+'f'*16+'.'),'h']]
piece(182,"Oilskin sou'wester",'head',p,layers=L)

# 183 Sloop-hand's smock: salt-faded red duck to the thigh, a navy kerchief at the throat
p=Piece().mat('s',['#2A0E06','#6A2E1A','#8A4228','#AA6040'],'grain').mat('n',['#060C1C','#142450','#1E3468','#304C8C'])
K=[ctr('nnnnnnnn',24),ctr('nnNnnn',24),ctr('nnnn',24),ctr('nn',24)]
S=skirt(p,['s']*5);S['f']=[S['f'],[0,0,p.grid(*K[:3]),'o']];S['b']=[S['b'],[0,0,p.grid(*K),'o']]
piece(183,"Sloop-hand's smock",'body',p,remap=remap(shirt(p,'s')),layers=S)

# 184 Two-way cloak: river-green wool, flood arrows and ebb arrows woven in a band at the hem
p=Piece().mat('g',['#121A16','#34443A','#46584C','#5E7464'],'wool').mat('l',['#3A4A40','#96AC9C','#BCD0C2','#E4F2E8']).mat('b',BRASS)
ch=lambda hit:''.join('l' if c%8 in hit else 'g' for c in range(24))
L=cape(p,'g',16,hem=[ch((2,5)),ch((1,6)),ch((2,5)),'g'*24,'g'*24],clasp=["....","bB!b","bbbb"])
piece(184,'Two-way cloak','cloak',p,layers=L)

# 185 Mudflat boots: tall brown leather, caked grey to the ankle
p=Piece().mat('l',['#0A0C08','#1C2016','#282E1E','#38402A']).mat('m',['#2A2620','#5E5850','#7A7468','#9A9488'])
lo,ls,lb,ll=M(p,'l')[:4];mo,ms,mb,ml=M(p,'m')[:4]
piece(185,'Mudflat boots','boots',p,remap=remap((15,20,{'Y':lo,'T':lb+lb+ll,'t':ls}),(21,24,{'Y':mo,'T':mb+ml+mb+ms,'t':ms,'Z':mo,'B':mb+ms+ml+mb,'b':ms})))

# 186 Tide pole marked both ways: white-painted, black ticks every foot, a red band at the slack
p=Piece().mat('p',['#4A4A44','#C8C8BE','#E4E4DA','#FAFAF2']).mat('k',['#060606','#141414','#1E1E1E','#2A2A2A']).mat('r',['#3A0606','#9A1E1A','#C2322A','#E2544A']).mat('b',BRASS)
def tide(cv,x,y0):
    n=len(cv);mid=(y0+n)//2
    for y in range(y0,n):
        if (y-y0)%4==0:cv[y][x]='k'
        if (y-y0)%8==0:cv[y][x+1]='k'
    for y in range(mid-1,mid+2):cv[y][x]='r';cv[y][x+1]='r'
piece(186,'Tide pole marked both ways','weapon',p,layers=staff(p,[".bbb.","bb.bb",".bbb.","..b.."],'p',paint=tide))

# 187 Brass half-moon: the badge of the Turning Water
p=Piece().mat('b',BRASS)
piece(187,'Brass half-moon','trinket',p,layers=badge(p.grid("..bbb..",".bbbb..","bbB....","bb.....","bb.....","bbb....",".bbbb..","..bbb..")))

# ============================== THE HELD WATER: Lightkeepers ==============================
# 194 Lightkeeper's cap: navy wool, flat-topped, a black peak, a brass tower at the brow
p=Piece().mat('n',['#060A16','#121A32','#1A2644','#28385E'],'wool').mat('v',['#020204','#0C0C10','#16161C','#26262E'],'sheen').mat('b',BRASS)
piece(194,"Lightkeeper's cap",'head',p,layers=peakcap(p,'n','v',band='v',badge=[".b.","bbb","b!b","bbb"],h=5,flat=True))

# 195 Lake-freight pea coat: heavy navy, double-breasted, two rows of brass buttons
p=Piece().mat('b',['#3A2A08','#8A6420','#C89A3A','#F0D070']).mat('n',['#04081A','#101A34','#182646','#24365C'],'wool')
nb=M(p,'n');BF=[''.join('!' if c in (8,15) and r%3==0 else '.' for c in range(24)) for r in range(12)];BS=[''.join('!' if c==16 and r%3==0 else '.' for c in range(24)) for r in range(12)]
S=skirt(p,['n']*6)
for v,g in (('f',BF),('s',BS),('sA',BS),('sC',BS)):S[v]=[S[v],[0,2,p.grid(*g),'o']]
piece(195,'Lake-freight pea coat','body',p,remap=remap(shirt(p,'n')),layers=S,sleeve={'X':nb[0],'C':nb[2],'c':nb[1],'D':nb[3]})

# 196 Gale cloak: storm-grey wool torn ragged at the hem, salt driven across the back
p=Piece().mat('g',['#0C0E12','#262A32','#343A44','#4A525E'],'wool').mat('w',['#3A4048','#7E8892','#A6B0BA','#CCD6E0'])
L=cape2(p,'g',16,hem=[''.join('.' if c%5==3 else 'g' for c in range(24)),''.join('.' if c%5 in (1,3) else 'g' for c in range(24))],
        back=lambda r,c,ch:'w' if r>3 and (c-r)%9==0 and (c-r)%18!=0 else ch)
piece(196,'Gale cloak','cloak',p,layers=L)

# 197 Ice-cleated boots: black leather, a row of iron teeth under the sole
p=Piece().mat('l',['#040406','#121216','#1C1C22','#2A2A32']).mat('i',IRON)
lo=M(p,'l')[0];il=M(p,'i')[3]
piece(197,'Ice-cleated boots','boots',p,remap=boots(p,'l',top=18,extra=[(24,24,{'Z':il+lo})]))

# 198 Lamp-trimmer's hook: a dark staff, a long brass hook for the wick and the chimney glass
p=Piece().mat('b',BRASS).mat('w',HICK,'grain')
piece(198,"Lamp-trimmer's hook",'weapon',p,layers=staff(p,["..bbbb.",".bb!.bb","....!bb","....bb.","...bb..","..bbbb.","..bbbb.","...bb.."],'w'))

# 199 A level whose bubble never moves: the badge of the Held Water
p=Piece().mat('b',BRASS).mat('g',['#0E3A1C','#2F9A4E','#86E0A0','#E8FFF0'])
piece(199,'A level whose bubble never moves','trinket',p,layers=badge(p.grid(".bbbbbbbbb.","bbbbbbbbbbb","bbgg#!#ggbb","bbbbbbbbbbb",".bbbbbbbbb.")))

# ============================== THE STEPPED WATER: Stair-Wardens ==============================
# 206 Spillway hard hat: ridged aluminium, a dent at the back
p=Piece().mat('a',['#2A2E34','#7A828A','#A2AAB2','#CED4DA','#FFFFFF'],'sheen')
HF=["......aaaaaaaaaa......","....aaAAAaaaaaaaaa....","...aAAaaaaAaaaaaaaa...","..aAaaaaaaAaaaaaaaaa..","..aaaaaaaaAaaaaaaaaa..","..aaaaaaaaAaaaaaaaaa..","aaaaaaaaaaaaaaaaaaaaaa",".aaaaaaaaaaaaaaaaaaaa."]
HB=[r for r in HF];HB[3]=HB[3][:14]+'_'+HB[3][15:]
HS=[".....aaaaaaaaaa.......","...aaAAAaaaaaaaaa.....","..aAaaaaaaaaaaaaaa....",".aAaaaaaaaaaaaaaaaa...",".aaaaaaaaaaaaaaaaaa...",".aaaaaaaaaaaaaaaaaa...","aaaaaaaaaaaaaaaaaaaaaa",".aaaaaaaaaaaaaaaaaaaaa"]
piece(206,'Spillway hard hat','head',p,layers={'f':[-1,-2,p.grid(*HF),'h'],'b':[-1,-2,p.grid(*HB),'h'],'s':[-1,-2,p.grid(*HS),'h']})

# 207 Turbine-hall coveralls: blue-grey from collar to cuff, a chest pocket with a pencil
p=Piece().mat('c',['#0E141C','#2A3A4A','#3A4E62','#56708A'],'grain').mat('k',['#080C12','#1C2834','#263646','#34485C'])
co,cs,cb,cl=M(p,'c')[:4]
PK=["..............kkkk......","..............k!kk......","..............kkkk......","..............kkkk......"]
piece(207,'Turbine-hall coveralls','body',p,remap=remap(shirt(p,'c'),legs(p,'c',9,21)),layers={'f':[0,2,p.grid(*PK),'o']},sleeve={'X':co,'C':cb,'c':cs,'D':cl})

# 208 Cape banded in steps: slate wool, nine steps of river blue going down the back
p=Piece().mat('k',['#0E1218','#283442','#344456','#4A5E76'],'wool').mat('l',['#0E2A44','#24587E','#3070A0','#5A98C8'])
L=cape2(p,'k',16,back=lambda r,c,ch:'l' if r>=3 and -1+((r-3)//2)*2<c<=2+((r-3)//2)*2 else ch)
piece(208,'Cape banded in steps','cloak',p,layers=L)

# 209 Spillway boots: green rubber to the knee, black soles
p=Piece().mat('g',['#0A1A0E','#1E4026','#2A5634','#3E744A'],'sheen').mat('k',['#040404','#101010','#1A1A1A','#262626'])
piece(209,'Spillway boots','boots',p,remap=boots(p,'g',top=15,extra=[(24,24,{'Z':M(p,'k')[1]})]))

# 210 Gate-valve wheel staff: a red-painted valve wheel off a dam gallery, set on a staff
p=Piece().mat('r',['#3A0806','#8A1E16','#B02E22','#D84A3A']).mat('i',IRON).mat('w',HICK,'grain')
piece(210,'Gate-valve wheel staff','weapon',p,layers=staff(p,["...rrr...",".r!.r.rr.",".r..r..r.","r...r...r","rrriiirrr","r..iii..r",".r..r..r.",".rr.r.rr.","...rrr..."],'w'))

# 211 Stair badge: the badge of the Stepped Water, white steps on blue enamel
p=Piece().mat('b',['#06142C','#163470','#204894','#3462B4']).mat('w',['#5A5E66','#D8DCE2','#EEF0F4','#FFFFFF'])
piece(211,'Stair badge','trinket',p,layers=badge(p.grid(".bbbbbb.","bbbbbbwb","bbbbbwwb","bbbbwwwb","bbbwwwwb","bbwwwwwb","bwwwwwwb",".bbbbbb.")))
