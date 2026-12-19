"""Water sets, batch 1: the Falling Water (176-181), the Fall-Line Water (188-193) and the First Water (200-205).
Five worn pieces drop only in caches opened inside their Water; the badge is given for finding every keepsake there.
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,PAPER,HEMP,held,remap,skirt,put,ctr,brimhat
from set2 import longcoat,hip

PEWTER=['#1C1E22','#5A6068','#868C94','#B4BAC2','#E4E8EC']
BRASS=['#3A2A08','#8A6420','#C89A3A','#F0D070','#FFF4C0']
CANAL=['#0A1622','#163650','#22506E','#3A7092']
GRANITE=['#24262A','#5E6268','#84888E','#AEB2B6']

def cape(p,k,rows_n=16,hem=None,clasp=None,short=False):
    """A shoulder cape (front over the body's back, back over everything, side behind the arm)."""
    top=["...%s..."%(k*18),"..%s%s.."%(k,k.upper()*2+k*17),".%s%s."%(k.upper(),k*21)]
    body=[".%s."%(k*22)]*rows_n
    F=top+body+([("%s"%k*24)]*2 if not short else [])
    B=top+[".%s_%s_%s_%s."%(k*6,k*4,k*4,k*5)]*rows_n+([("%s"%k*24)]*2 if not short else [])
    S=[".....%s....."%(k*6),"...%s%s...."%(k,k.upper()+k*7),"..%s%s...."%(k.upper(),k*9)]+["."+k*11+"...."]*rows_n+([k*12+"...."]*2 if not short else [])
    if hem:
        for G,w in ((F,24),(B,24),(S,16)):
            for i in range(1,len(hem)+1):
                r=G[-i];G[-i]=''.join(hem[-i][c] if ch==k and c<len(hem[-i]) else ch for c,ch in enumerate(r))
    L={'f':[[0,0,p.grid(*F),'u']],'b':[0,0,p.grid(*B),'o'],'s':[2,0,p.grid(*S),'u']}
    if clasp:L['f'].append([10,1,p.grid(*clasp),'o'])
    return L

# ============================== THE FALLING WATER: Millrace Keepers ==============================
# 176 Millwright's flat cap: brown herringbone, rounder crown than the workman's, a pewter pin
p=Piece().mat('a',['#241A12','#54402C','#6E563C','#8E7454'],'tweed').mat('p',['#1A130C','#3A2C1E','#4E3C2A','#64503A']).mat('m',PEWTER)
add({'id':'c176','cat':176,'n':"Millwright's flat cap",'slot':'head','tier':1,'pal':p.pal,'layers':{
 'f':[-1,-1,p.grid(".....aaaaaaaaaaaa.....","...aaAAAaaaaaaaaaaa...","..aAaaaaaaaaaaaammaa..",".aAaaaaaaaaaaaaaM!aa..",".aaaaaaaaaaaaaaaaaaaa.","pppppppppppppppppppppp","..pppppppppppppppppp.."),'h'],
 'b':[-1,-1,p.grid(".....aaaaaaaaaaaa.....","...aaAAAaaaaaaaaaaa...","..aAaaaaaaaaaaaaaaaa..",".aAaaaaaaaaaaaaaaaaaa.",".aaaaaaaaaaaaaaaaaaaa.","..aaaaaaaaaaaaaaaaaa.."),'h'],
 's':[-1,-1,p.grid(".....aaaaaaaaaaa........","...aaAAAaaaaaaaaaa......","..aAaaaaaaaaaammaaaa....",".aAaaaaaaaaaaaM!aaaap...",".aaaaaaaaaaaaaaaaaapppp.","..aaaaaaaaaaaaaaapppppp."),'h']}})

# 177 Ledger-clerk's waistcoat: bottle-green waistcoat, pewter buttons, a watch chain, ink on one pocket
p=Piece().mat('v',['#0C1A12','#1E3A28','#2A5038','#3E6A4E'],'wool').mat('b',PEWTER).mat('k',['#0A0C10','#1A2028','#242C36','#323C48']).mat('i',['#06080E','#141A2E','#1E2844','#2C3A60'])
vf=["vvvv....vvvv","vvvvv..vvvvv","vvvvv..vvvvv","vvvvvv.vvvvv","vvvvvvbvvvvv","vbbbvvvvvvvv","vvvb!bbvvvvv","vvvvvvvvviiv","vvvvvvbvvivv","vvvv.vv.vvvv"]
vb=["vvvvvvvvvvvv","vvvvvvvvvvvv","vvvvvvvvvvvv","kkkkkkkkkkkk","kkkkkkkkkkkk","kkkkkkkkkkkk","kkkkkbbkkkkk","kkkkkkkkkkkk","kkkkkkkkkkkk","kkkkkkkkkkkk"]
vs=[".vvvvvvvv",".vvvvvvvv","vvvvvvvvv","vvvvvvvvv","vvvvvvvvb","vvvvvvbbv","vvvvvvvvb","vvvvvvvvv","vvvvvvvvb","vvvvvvvv."]
add({'id':'c177','cat':177,'n':"Ledger-clerk's waistcoat",'slot':'body','tier':2,'pal':p.pal,'layers':{
 'f':[6,0,p.grid(*vf),'o'],'b':[6,0,p.grid(*vb),'o'],'s':[8,0,p.grid(*vs),'o'],'sA':[7,0,p.grid(*vs),'o'],'sC':[8,0,p.grid(*vs),'o']}})

# 178 Spray-stained mill cloak: slate wool, darkened by spray toward the hem, a few bright drops
p=Piece().mat('s',['#161C24','#3A4656','#4E5C6E','#6E7E92'],'wool').mat('d',['#0E1218','#222A36','#2E3846','#46546A']).mat('w',['#46546A','#9AB0C4','#C4D6E6','#EEF6FF']).mat('m',PEWTER)
L=cape(p,'s',16,hem=['dddddddwddddddddddwddddd','dddwdddddddddwdddddddddd','ssssddssssdssssddssssdds','ssdssssssdsssssssdsssss.'][::-1],clasp=["....","mM!m","mmmm"])
add({'id':'c178','cat':178,'n':'Spray-stained mill cloak','slot':'cloak','tier':2,'pal':p.pal,'layers':L})

# 179 Wet-floor clogs: carved alder clogs, an iron band over the instep, dark with wet at the toe
p=Piece().mat('c',['#4A3018','#A87C4E','#C89A64','#E6BC84']).mat('i',IRON)
co,cs,cb,cl=p.mats['c'][0][:4];io,is_,ib,il=p.mats['i'][0][:4]
add({'id':'c179','cat':179,'n':'Wet-floor clogs','slot':'boots','tier':1,'pal':p.pal,
 'remap':[{'rows':[21,21],'map':{'Y':co,'T':cb+cl,'t':cs}},
          {'rows':[22,22],'map':{'Z':io,'B':ib+il,'b':is_}},
          {'rows':[23,24],'map':{'Z':co,'B':cb+cl+cb+cs,'b':cs}}]})

# 180 Sluice-gate wrench: a long iron T-key for the gate stems of a millrace, ash grip, square socket
p=Piece().mat('i',IRON).mat('w',ASH,'grain')
cv=canvas(11,44);stamp(cv,["iiiiiiiiiii","iIIiiiiiiii","####iii####"],0,0)
pole(cv,4,3,4,36,'i');pole(cv,4,14,4,24,'w');stamp(cv,["..iiiii..","..i!..i..","..i...i..","..iiiii.."],1,37);cv[41][5]='#'
wf=p.grid(*rows(cv))
cs=canvas(26,38);pole(cs,2,35,20,10,'i');pole(cs,7,28,12,21,'w');stamp(cs,["...iii..","..iiii..",".iii....","iii.....","ii......"],18,4);stamp(cs,["iiii","i!.i","iiii"],0,34)
ws=p.grid(*rows(cs))
add({'id':'c180','cat':180,'n':'Sluice-gate wrench','slot':'weapon','tier':3,'pal':p.pal,'layers':{
 'f':[-6,-26,wf,'h'],'b':[-6,-26,wf,'u'],'s':[-2,-30,ws,'h']}})

# 181 Pewter wheel, one paddle missing: the badge of the Falling Water
p=Piece().mat('m',PEWTER).mat('b',['#0A1422','#1E3A5C','#2E5680','#5A86B4'])
wh=p.grid("..m.m.m..",".mmmmmmm.","mmm...mmm",".m.mbm.m.","mm.bBb.m.",".m.mbm.m.","mmm...mmm",".mmmmmmm.","..m.m.m..")
L=hip(wh,(4,5),(13,5),(12,5));L['b'][3]='u'
add({'id':'c181','cat':181,'n':'Pewter wheel, one paddle missing','slot':'trinket','tier':0,'earn':1,'pal':p.pal,'layers':L})

# ============================== THE FALL-LINE WATER: Fall-Line Porters ==============================
# 188 Bateau-hand's straw hat: low flat crown, wide stiff brim, a clay-red band
p=Piece().mat('f',['#5E4A1A','#BCA050','#DCC274','#F4E09E'],'grain').mat('b',['#3A120C','#7A2C1E','#A2402A','#C8644A']).mat('u',['#4A3A14','#8A7034','#A88A44','#C0A258'])
add({'id':'c188','cat':188,'n':"Bateau-hand's straw hat",'slot':'head','tier':1,'pal':p.pal,'layers':brimhat(p,12,3,28,sag=0,band=True,crease=False,low=1)})

# 189 Shoal-crossing vest: tan canvas, patched pockets, a rope cinch at the waist
p=Piece().mat('v',['#22200E','#4E4A24','#666030','#827A42'],'grain').mat('r',HEMP).mat('k',['#1A180A','#38341A','#464022','#58502C'])
vf=["vvvv....vvvv","vkkvv..vvkkv","vkkvv..vvkkv","vvvvvv.vvvvv","vvvvvv.vvvvv","rrrrrrrrrrrr","vkkkvvvvkkkv","vkkkvvvvkkkv","vvvvvvvvvvvv","vvvv.vv.vvvv"]
vb=["vvvvvvvvvvvv"]*5+["rrrrrrrrrrrr"]+["vvvvvvvvvvvv"]*3+["vvvvv..vvvvv"]
vs=[".vvvvvvvv",".vvvvkkvv","vvvvvkkvv","vvvvvvvvv","vvvvvvvvv","rrrrrrrrr","vvvvkkkvv","vvvvkkkvv","vvvvvvvvv","vvvvvvvv."]
add({'id':'c189','cat':189,'n':'Shoal-crossing vest','slot':'body','tier':2,'pal':p.pal,'layers':{
 'f':[6,0,p.grid(*vf),'o'],'b':[6,0,p.grid(*vb),'o'],'s':[8,0,p.grid(*vs),'o'],'sA':[7,0,p.grid(*vs),'o'],'sC':[8,0,p.grid(*vs),'o']}})

# 190 Canvas rain cape: ochre waxed canvas to the waist, horn toggles
p=Piece().mat('o',['#3A2A0C','#80601E','#A4802E','#C8A24A']).mat('h',['#3A2E1C','#A08A5E','#D2BE8E','#F0E4C0'])
L=cape(p,'o',9,clasp=["hh..","hH..","...."],short=True)
L['f'].append([10,5,p.grid("hh","hH"),'o'])
add({'id':'c190','cat':190,'n':'Canvas rain cape','slot':'cloak','tier':2,'pal':p.pal,'layers':L})

# 191 Shoal-walkers: canvas uppers laced with cord, soaked dark below the ankle
p=Piece().mat('c',['#3E3420','#8C7A54','#AC9A6E','#CABA8E']).mat('d',['#1E1A12','#3E3628','#504634','#665A44']).mat('r',HEMP)
co,cs,cb,cl=p.mats['c'][0][:4];do,ds,db,dl=p.mats['d'][0][:4];ro,rs,rb,rl=p.mats['r'][0][:4]
add({'id':'c191','cat':191,'n':'Shoal-walkers','slot':'boots','tier':1,'pal':p.pal,
 'remap':[{'rows':[19,21],'map':{'Y':co,'T':cb+rl+cb,'t':cs}},
          {'rows':[22,24],'map':{'Z':do,'B':db+dl+db,'b':ds}}]})

# 192 Bateau setting pole: a long ash pole shod with an iron spike, worn bright where the hands go
p=Piece().mat('w',ASH,'grain').mat('i',IRON)
cv=canvas(5,48);pole(cv,1,0,1,42,'w');stamp(cv,["iii","iii",".i.",".i.",".#."],0,43);cv[14][1]='W';cv[15][1]='W';cv[26][1]='W';cv[27][1]='W'
pf=p.grid(*rows(cv))
cs=canvas(28,40);pole(cs,26,0,4,34,'w');stamp(cs,["ii.","ii.","i..","#.."],1,35)
ps=p.grid(*rows(cs))
add({'id':'c192','cat':192,'n':'Bateau setting pole','slot':'weapon','tier':3,'pal':p.pal,'layers':{
 'f':[-3,-30,pf,'h'],'b':[-3,-30,pf,'u'],'s':[-2,-30,ps,'h']}})

# 193 Stepped-stone badge: three granite steps with a blue line of water falling over them
p=Piece().mat('g',GRANITE).mat('b',['#0A1E2E','#1E4A6A','#2E6A92','#7AB4DA'])
st=p.grid("bb......","gbb.....","ggbbb...","gggbb...","ggggbbb.","gggggbbb","gggggggg")
L=hip(st,(4,6),(13,6),(12,6));L['b'][3]='u'
add({'id':'c193','cat':193,'n':'Stepped-stone badge','slot':'trinket','tier':0,'earn':1,'pal':p.pal,'layers':L})

# ============================== THE FIRST WATER: the First Keepers ==============================
# 200 Gate-warden's hood: canal-blue wool hood, brass-edged at the face
p=Piece().mat('h',CANAL,'wool').mat('b',BRASS)
HF=["......hhhhhhhhhhhh......","....hhhHHHhhhhhhhhhh....","...hhHHhhhhhhhhhhhhhh...","..hhHhhhhhhhhhhhhhhhhh..",".hhhhhhhhhhhhhhhhhhhhhh.",".hhhbbbbbbbbbbbbbbbbhhh.",
    ".hhhb..............bhhh."]+[".hhhb..............bhhh."]*9+["..hhb..............bhh..","..hhhb............bhhh..","...hhhb..........bhhh...","...hhhh..........hhhh..."]
HB=["......hhhhhhhhhhhh......","....hhhHHHhhhhhhhhhh....","...hhHHhhhhhhhhhhhhhh...","..hhHhhhhhhhhhhhhhhhhh.."]+[".hhhhhhhhhhhhhhhhhhhhhh."]*13+["..hhhhhhhhhhhhhhhhhhhh..","...hhhhhhhhhhhhhhhhhh...","....hhhhhhhhhhhhhhhh...."]
HS=[".....hhhhhhhhhhhh.......","...hhhHHHhhhhhhhhhh.....","..hhHhhhhhhhhhhhhhhh....",".hhHhhhhhhhhhhhhhhhhh...",".hhhhhhhhhhhhhhhhhhhhb..",".hhhhhhhhhhhhhhhhhhhb...",".hhhhhhhhhhhhhb.........",]+[".hhhhhhhhhhhhhb........."]*9+["..hhhhhhhhhhhhb.........","..hhhhhhhhhhhb..........","...hhhhhhhhhh...........","...hhhhhhhhh............"]
import json as _j
_HD=_j.load(open('/home/claude/blueblaze/app/avatar.json'))['head']
def _dil(g):
    H,W=len(g),len(g[0]);m=[[False]*(W+2) for _ in range(H+2)]
    for r in range(H):
        for c in range(W):
            if g[r][c]!='.':
                for dr in (-1,0,1):
                    for dc in (-1,0,1):m[r+1+dr][c+1+dc]=True
    return m
def _hood(g,face):
    m=_dil(g);out=[]
    for r,row in enumerate(m):
        line=''
        for c,v in enumerate(row):
            if not v:line+='.';continue
            fr,fc=r-1,c-1
            if face(fr,fc):line+='.';continue
            edge=any(face(fr+dr,fc+dc) for dr in (-1,0,1) for dc in (-1,0,1))
            line+='b' if edge else ('H' if (r<=3 and c<=6 and r+c in (3,4,5)) else 'h')
        out.append(line)
    return out
HB=_hood(_HD['b'],lambda r,c:False)
HS=_hood(_HD['s'],lambda r,c:5<=r<=16 and 12<=c<=19)
HF2=_hood(_HD['f'],lambda r,c:5<=r<=16 and 4<=c<=15)
add({'id':'c200','cat':200,'n':"Gate-warden's hood",'slot':'head','tier':1,'pal':p.pal,'layers':{
 'f':[-1,-1,p.grid(*HF2),'h'],'b':[-1,-1,p.grid(*HB),'h'],'s':[-1,-1,p.grid(*HS),'h']}})

# 201 Gatehouse coat: knee-length canal-blue coat, open at the front, a brass-buckled belt
p=Piece().mat('c',CANAL,'wool').mat('b',BRASS)
L=longcoat(p,'c',20,vent=True,belt='b')
add({'id':'c201','cat':201,'n':'Gatehouse coat','slot':'body','tier':2,'pal':p.pal,'layers':L,'sleeve':p.sleeve})

# 202 Long gatekeeper's cloak: near-black wool to the boot, lined in canal blue, a brass chain at the throat
p=Piece().mat('k',['#06080C','#12161E','#1C222C','#2E3644'],'wool').mat('l',CANAL).mat('b',BRASS)
F=["...kkkkkkkkkkkkkkkkkk...","..kKKkkkkkkkkkkkkkkkkk..",".kKkkkkkkkkkkkkkkkkkkkk."]+[".lkkkkkkkkkkkkkkkkkkkkl."]*18+["lkkkkkkkkkkkkkkkkkkkkkkl","lkkkkkkkkkkkkkkkkkkkkkkl","l.kkkk.kkkkkkkkkkk.kkkkl"]
B=["...kkkkkkkkkkkkkkkkkk...","..kKKkkkkkkkkkkkkkkkkk..",".kKkkkkkkkkkkkkkkkkkkkk."]+[".kkkkkk_kkkk_kkkk_kkkkk."]*18+["kkkkkk_kkkkk_kkkk_kkkkkk","kkkkkk_kkkkk_kkkk_kkkkkk","k.kkk.kkkk.kkkk.kkkk.kk."]
S=[".....kkkkkk.....","...kKkkkkkkk....","..kKkkkkkkkk....",".kKkkkkkkkk....."]+[".kkkkkkkkkkl...."]*17+["kkkkkkkkkkkl....","kkkkkkkkkkkl....","k.kkk.kkkkkl...."]
add({'id':'c202','cat':202,'n':"Long gatekeeper's cloak",'slot':'cloak','tier':2,'pal':p.pal,'layers':{
 'f':[[0,0,p.grid(*F),'u'],[8,1,p.grid("b.bb.b","!b..b!"),'o']],'b':[0,0,p.grid(*B),'o'],'s':[2,0,p.grid(*S),'u']}})

# 203 Towpath brogans: black leather, brass eyelets up the lacing
p=Piece().mat('l',['#08080A','#1A1A1E','#28282E','#3C3C44']).mat('b',BRASS)
lo,ls,lb,ll=p.mats['l'][0][:4];bo,bs,bb,bl=p.mats['b'][0][:4]
add({'id':'c203','cat':203,'n':'Towpath brogans','slot':'boots','tier':1,'pal':p.pal,
 'remap':[{'rows':[19,21],'map':{'Y':lo,'T':lb+bl+lb,'t':ls}},
          {'rows':[22,24],'map':{'Z':lo,'B':lb+ll+lb,'b':ls}}]})

# 204 The Level-staff: a black staff with a brass head holding a spirit level, its bubble always a little to one side
p=Piece().mat('w',['#0A0A0C','#1E1E22','#2C2C32','#44444C'],'grain').mat('b',BRASS).mat('g',['#0E3A1C','#2F9A4E','#86E0A0','#E8FFF0'])
top=["bbbbbbbbb","bgggGgggb","bggg!gggb","bbbbbbbbb","..bbbbb..","...bbb..."]
cv=canvas(9,46);stamp(cv,top,0,0);pole(cv,3,6,3,45,'w');cv[45][3]='#';cv[45][4]='#'
lf=p.grid(*rows(cv))
cs=canvas(26,38);pole(cs,1,35,19,13,'w');stamp(cs,top,15,6)
ls_=p.grid(*rows(cs))
add({'id':'c204','cat':204,'n':'The Level-staff','slot':'weapon','tier':3,'pal':p.pal,'layers':{
 'f':[-5,-28,lf,'h'],'b':[-5,-28,lf,'u'],'s':[-1,-32,ls_,'h']}})

# 205 Tin lock key: the badge of the First Water
p=Piece().mat('t',TIN)
ky=p.grid(".ttt.","t...t","t...t",".ttt.","..t..","..t..","..tt.","..t..","..tt.")
L=hip(ky,(5,5),(14,5),(13,5));L['b'][3]='u'
add({'id':'c205','cat':205,'n':'Tin lock key','slot':'trinket','tier':0,'earn':1,'pal':p.pal,'layers':L})
