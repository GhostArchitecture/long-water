"""Striddent gear, drawn for the 48 px walker. Pieces are authored as material masks; the kit outlines them, lights them
from the upper left and adds each material's finish. Hand-placed details override the kit where it matters.
  mask letters: a material key (lowercase) | its UPPERCASE = force light | '_' shadow | '#' outline | '!' glint
Remap pieces (boots, coats) recolour the body's own pixels instead, so they follow every stride and both builds.
Catalog numbers refer to the doc 'Striddent: the gear catalog'. Original work."""
import json,sys
sys.path.insert(0,'/home/claude/avatar');import art48
BX,BY,HX,HY=art48.BX,art48.BY,art48.HX,art48.HY
SYM='123456789AEFGMNOPRUVW'
LAST=[None]
class Piece:
    def __init__(s):s.pal={};s.mats={};s.n=0;LAST[0]=s
    def mat(s,key,ramp,finish=None):
        """ramp: outline, shadow, base, light[, glint]"""
        sy=[]
        for hx in ramp:
            k=SYM[s.n];s.n+=1;s.pal[k]=hx;sy.append(k)
        s.mats[key]=(sy,finish);return s
    def sym(s,key,i):return s.mats[key][0][i]
    def grid(s,*rows):
        W=max(len(r) for r in rows);m=[r.ljust(W,'.') for r in rows];H=len(m)
        at=lambda r,c:m[r][c] if 0<=r<H and 0<=c<W else '.'
        def base(ch):return ch.lower() if ch.isalpha() else None
        def near(r,c):
            for rad in (1,2,3):
                for dr in range(-rad,rad+1):
                    for dc in range(-rad,rad+1):
                        b=base(at(r+dr,c+dc))
                        if b and b in s.mats:return b
            return next(iter(s.mats))
        out=[]
        for r in range(H):
            row=''
            for c in range(W):
                ch=m[r][c]
                if ch=='.':row+='.';continue
                if ch in '_#!':
                    k=near(r,c);sy=s.mats[k][0];row+={'#':sy[0],'_':sy[1],'!':sy[4] if len(sy)>4 else sy[3]}[ch];continue
                k=ch.lower();sy,fin=s.mats[k]
                nb=[at(r-1,c),at(r+1,c),at(r,c-1),at(r,c+1)]
                if any(x=='.' for x in nb):row+=sy[0];continue
                if ch.isupper():row+=sy[3];continue
                same=lambda x:x.lower()==k
                if not same(nb[0]) or not same(nb[2]):v=3
                elif not same(nb[1]) or not same(nb[3]):v=1
                else:v=2
                if fin=='tweed' and v==2 and (r*3+c)%7==0:v=1
                if fin=='wool' and v==2 and (r+2*c)%7==0:v=1
                if fin=='sheen' and v==2 and (c-r)%9==0:v=3
                if fin=='grain' and v==2 and r%3==0:v=1
                row+=sy[v]
            out.append(row)
        return out
def bres(x0,y0,x1,y1):
    pts=[];dx=abs(x1-x0);dy=-abs(y1-y0);sx=1 if x0<x1 else -1;sy=1 if y0<y1 else -1;e=dx+dy
    while True:
        pts.append((x0,y0))
        if x0==x1 and y0==y1:break
        e2=2*e
        if e2>=dy:e+=dy;x0+=sx
        if e2<=dx:e+=dx;y0+=sy
    return pts
def canvas(w,h):return [['.']*w for _ in range(h)]
def stamp(cv,rows,x,y):
    for r,row in enumerate(rows):
        for c,ch in enumerate(row):
            if ch!='.' and 0<=y+r<len(cv) and 0<=x+c<len(cv[0]):cv[y+r][x+c]=ch
def pole(cv,x0,y0,x1,y1,k,width=2):
    for (x,y) in bres(x0,y0,x1,y1):
        for w in range(width):
            if 0<=y<len(cv) and 0<=x+w<len(cv[0]):cv[y][x+w]=k
def rows(cv):return [''.join(r) for r in cv]

ITEMS=[]
def add(it):
    p=LAST[0]
    if p and p.mats and 'main' not in it:it['main']=p.mats[next(iter(p.mats))][0]
    ITEMS.append(it);return it

# 45 Hoggee's cap: grey tweed flat cap, deep torn peak
p=Piece().mat('a',['#2A2416','#5A4E36','#76684A','#968866'],'tweed').mat('p',['#1E1A10','#3E3624','#544A32','#6A5E42'])
add({'id':'c45','cat':45,'n':"Hoggee's cap",'slot':'head','tier':0,'pal':p.pal,'layers':{
 'f':[-1,-1,p.grid("......aaaaaaaaaa......","...aaaAAAaaaaaaaaaa...","..aAAaaaaaaaaaaaaaaa..",".aAaaaaaaaaaaaaaaaaaa.",".aaaaaaaaaaaaaaaaaaaa.","pppppppppppppppppppppp",".pppppppppppppppppppp.","...ppppppppppppp.pp..."),'h'],
 'b':[-1,-1,p.grid("......aaaaaaaaaa......","...aaaAAAaaaaaaaaaa...","..aAAaaaaaaaaaaaaaaa..",".aAaaaaaaaaaaaaaaaaaa.",".aaaaaaaaaaaaaaaaaaaa.",".aaaaaaaaaaaaaaaaaaaa.","..aaaaaaaaaaaaaaaaaa.."),'h'],
 's':[-1,-1,p.grid("........aaaaaaaa........",".....aaaAAAaaaaaaa......","...aAAaaaaaaaaaaaaaa....","..aAaaaaaaaaaaaaaaaaa...","..aaaaaaaaaaaaaaaaaaapp.","..aaaaaaaaaaaaaaaapppppp","...aaaaaaaaaaaaaapppp..."),'h']}})

# 57 Lock-keeper's greatcoat: navy wool remap of shirt and upper legs, double row of brass buttons
p=Piece().mat('n',['#0E1424','#1E2A48','#2C3C66','#45598A'],'wool').mat('b',['#3A2A08','#8A6420','#C89A3A','#F0D070','#FFF4C0'])
o,sh,ba,li=p.mats['n'][0][:4];B0,B1,B2,B3,B4=p.mats['b'][0]
def buttons(cols,rws,w=24,h=25):
    cv=canvas(w,h)
    for r in rws:
        for c in cols:cv[r][c]=B3
    return rows(cv)
coat={'id':'c57','cat':57,'n':"Lock-keeper's greatcoat",'slot':'body','tier':1,'pal':p.pal,
 'remap':[{'rows':[0,12],'map':{'X':o,'c':sh,'C':ba+ba+ba+sh,'D':li}},
          {'rows':[13,17],'map':{'Y':o,'T':ba,'t':sh}},
          {'rows':[18,18],'map':{'Y':o,'T':o,'t':o}}],
 'layers':{'f':[0,0,buttons([9,14],[4,6,8]),'o'],'s':[0,0,buttons([15],[4,6,8]),'o'],'sA':[0,0,buttons([15],[4,6,8]),'o'],'sC':[0,0,buttons([15],[4,6,8]),'o']}}
add(coat)

# 52 Towpath oilcloth: black oilcloth cape with a brass clasp
p=Piece().mat('o',['#0A0A0C','#1C1E22','#2C2F35','#4E5560']).mat('b',['#3A2A08','#8A6420','#C89A3A','#F0D070','#FFF4C0'])
cape_f_back=p.grid(*(["...oooooooooooooooooo...","..oOOoooooooooooooooo..",".oOooooooooooooooooooo."]+[".oooooooooooooooooooooo."]*13+["oooooooooooooooooooooooo","oooooooooooooooooooooooo","o.oooo.ooooooooooo.oooo."]))
cape_b=p.grid(*(["...oooooooooooooooooo...","..oOOooooooooooooooooo..",".oOoooooooooooooooooooo.",".oooooooooooooooooooooo.",".oooooooooooooooooooooo."]+[".oooooo_oooo_oooo_ooooo."]*12+["oooooo_ooooo_oooo_oooooo","oooooo_ooooo_oooo_oooooo","o.ooo.oooo.oooo.oooo.oo."]))
clasp=p.grid("....","bB!b","bbbb")
cape_s=p.grid(*([".....oooooo.....","...oOooooooo....","..oOoooooooo....",".oOoooooooo....."]+[".ooooooooooo...."]*11+["oooooooooooo....","oooooooooooo....","o.ooo.oooooo...."]))
add({'id':'c52','cat':52,'n':'Towpath oilcloth','slot':'cloak','tier':0,'pal':p.pal,'layers':{
 'f':[[0,0,cape_f_back,'u'],[10,1,clasp,'o']],'b':[0,0,cape_b,'o'],'s':[2,0,cape_s,'u']}})

# 46 Towpath boots: short leather boots caked in pale clay
p=Piece().mat('l',['#24140A','#4A2E18','#6A4424','#8C5E36']).mat('c',['#5E4A2C','#9A8458','#B9A27A','#D8C69C'])
lo,ls,lb,ll=p.mats['l'][0][:4];co,cs,cb,cl=p.mats['c'][0][:4]
add({'id':'c46','cat':46,'n':'Towpath boots','slot':'boots','tier':0,'pal':p.pal,
 'remap':[{'rows':[18,18],'map':{'Y':lo,'T':ll,'t':ll}},
          {'rows':[19,21],'map':{'Y':lo,'T':lb+lb+ll,'t':ls}},
          {'rows':[22,24],'map':{'Z':lo,'B':lb+cb+lb+cl,'b':ls+cs}}]})

# 55 Boat hook: ash pole with an iron hook and spike, held at the side
p=Piece().mat('w',['#3A2814','#7A5A34','#A07A48','#C8A26A'],'grain').mat('i',['#121418','#3A3E46','#5E646E','#8C929C','#D0D6E0'])
cv=canvas(7,44);pole(cv,3,6,3,43,'w');stamp(cv,["..##...","..ii...","...i...","....i..","....i..","...ii..","..iii..",".!iiii."],0,0)
cv[43][3]='#';cv[43][4]='#'
hook_f=p.grid(*rows(cv))
cvs=canvas(24,36);pole(cvs,1,33,19,8,'w');stamp(cvs,["...##.","..ii..","..i...",".i....","!i....","iii..."],17,2)
hook_s=p.grid(*rows(cvs))
add({'id':'c55','cat':55,'n':'Boat hook','slot':'weapon','tier':0,'pal':p.pal,'layers':{
 'f':[-5,-26,hook_f,'h'],'b':[-5,-26,hook_f,'u'],'s':[-1,-30,hook_s,'h']}})

# 56 Pierced tin lantern: a cone of punched tin at the belt, throwing star-shaped light
p=Piece().mat('t',['#1E2024','#4E545C','#7A828C','#B0B8C2']).mat('g',['#7A5A10','#E0A830','#FFE08A','#FFF6CC'])
lan=p.grid(".ttt.","t...t",".ttt.","tTgtt","tgtgt","ttgtt","tgtgt",".ttt.")
add({'id':'c56','cat':56,'n':'Pierced tin lantern','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[15,8,lan,'o'],'b':[4,8,lan,'o'],'s':[12,8,lan,'o']}})

# 65 Lantern of the Lower Lock (rare): brass ship lantern on a staff, green and red panes
p=(Piece().mat('w',['#2A1A0C','#5A3A1C','#7E5228','#A6703A'],'grain').mat('b',['#3A2A08','#8A6420','#C89A3A','#F0D070','#FFF6D0'])
   .mat('g',['#0E3A1C','#1F6A36','#2F9A4E','#86E0A0']).mat('r',['#4A100E','#8A2422','#C03A32','#F48A78']).mat('f',['#8A5A10','#F0B040','#FFE08A','#FFFBE0']))
top=["...bb...","..bBBb..","..bbbb..",".bbbbbb.","bbbbbbbb","bgGfFrrb","bggfFrrb","bggffrrb","bbbbbbbb",".bbbbbb.","...bb..."]
cv=canvas(9,46);stamp(cv,[r.ljust(9,'.') for r in top],0,0);pole(cv,3,11,3,45,'w');cv[45][3]='#';cv[45][4]='#'
lamp_f=p.grid(*rows(cv))
cvs=canvas(26,38);pole(cvs,1,35,19,13,'w');stamp(cvs,top,15,2)
lamp_s=p.grid(*rows(cvs))
add({'id':'c65','cat':65,'n':'Lantern of the Lower Lock','slot':'weapon','tier':2,'pal':p.pal,'layers':{
 'f':[-5,-28,lamp_f,'h'],'b':[-5,-28,lamp_f,'u'],'s':[-1,-32,lamp_s,'h']}})

def export():return ITEMS
if __name__=='__main__':
    A=json.load(open('/home/claude/blueblaze/app/avatar.json'));A['items']=ITEMS
    A['anchor']['hand']['f']=[BX+2,BY+11]
    json.dump(A,open('/home/claude/blueblaze/app/avatar.json','w'),separators=(',',':'));print(len(ITEMS),'pieces')
