"""Batch 2 of the commons: the Canal (47-54) and mill and workshop (75-84). Original work."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,PAPER,HEMP,held,remap,skirt,put,ctr,brimhat

CANVAS=['#4A4436','#9A9078','#BCB296','#DAD2B6']
STEEL=['#101216','#40464E','#6A727C','#A0A8B2','#E6ECF2']

def raw(p,rws,m):
    """Exact pixels, no outline: m maps a char to (material, ramp index)."""
    return [''.join(p.mats[m[ch][0]][0][m[ch][1]] if ch in m else '.' for ch in r) for r in rws]
def hip(g,f=(15,8),b=(3,8),s=(12,8)):
    return {'f':[f[0],f[1],g,'o'],'b':[b[0],b[1],g,'o'],'s':[s[0],s[1],g,'o']}

def longcoat(p,k='c',length=20,vent=True,belt=None):
    """An open-fronted long coat over everything: sleeves to the wrist, panels to the knee, hands left free."""
    F=[];B=[];S=[]
    for r in range(length):
        if r==0:row=ctr(k*18,24)
        elif r<=2:row=('..'+k*8+'....'+k*8+'..')
        elif r<=9:row=('..'+k*6+'.'*8+k*6+'..')
        elif r<=12:row=('.....'+k*3+'.'*8+k*3+'.....')
        else:
            sp=min(2,(r-13)//3);row=('.'*(4-sp)+k*(4+sp)+'.'*8+k*(4+sp)+'.'*(4-sp))
        if belt and r==9:row=row.replace(k,belt)
        F.append(row)
        if r==0:br=ctr(k*18,24)
        elif r<=9:br='..'+k*20+'..'
        elif r<=12:br='.....'+k*14+'.....'
        else:
            sp=min(2,(r-13)//3);br='.'*(4-sp)+k*(16+2*sp)+'.'*(4-sp)
            if vent and r>=14:br=br[:11]+'..'+br[13:]
        if belt and r==9:br=br.replace(k,belt)
        B.append(br)
        if r==0:sr='.......'+k*9+'........'
        elif r<=12:sr='......'+k*11+'.......'
        else:
            sp=min(2,(r-13)//3);sr='.'*(6-sp)+k*(11+sp)+'.'*(7)
        if belt and r==9:sr=sr.replace(k,belt)
        S.append(sr[:24])
    # back hem ragged by a pixel
    B[-1]=B[-1][:5]+'.'+B[-1][6:18]+'.'+B[-1][19:]
    f,b,s=p.grid(*F),p.grid(*B),p.grid(*S)
    sy=p.mats[k][0]
    p.sleeve={'X':sy[0],'C':sy[2],'c':sy[1],'D':sy[3]}
    return {'f':[0,0,f,'o'],'b':[0,0,b,'o'],'s':[0,0,s,'o'],'sA':[0,0,s,'o'],'sC':[0,0,s,'o']}

# =====================================================================
# 47 Driver's switch: thin willow switch, frayed tip
p=Piece().mat('w',['#2E2A12','#6A6230','#8E8442','#B4AA62'])
cv=canvas(7,30)
stamp(cv,["w...w..",".w.w...","..ww...","..ww..."],0,0)
for yy in range(4,30):put(cv,2,yy,'w');put(cv,3,yy,'w')
sw_f=p.grid(*rows(cv))
cs=canvas(24,28);pole(cs,1,27,18,6,'w',2)
stamp(cs,["...w..w","....ww.","...ww..","..ww..."],16,0)
sw_s=p.grid(*rows(cs))
add({'id':'c47','cat':47,'n':"Driver's switch",'slot':'weapon','tier':0,'pal':p.pal,'layers':held(sw_f,2,24,sw_s,4,24)})

# 48 Lock wrench: iron crank handle, square socket
p=Piece().mat('i',IRON).mat('w',ASH,'grain')
W48=["......ww","......ww","iiiiiiii","iIiiiiii","iii.....","iii.....","iii.....","iii.....","iii.....","iii.....","iii.....","iii.....","iiii....","i__i....","iiii...."]
wr_f=p.grid(*W48)
wr_s=p.grid(*[r[::-1] for r in W48])
add({'id':'c48','cat':48,'n':'Lock wrench','slot':'weapon','tier':0,'pal':p.pal,'layers':held(wr_f,6,1,wr_s,1,1)})

# 49 Lock tender's apron: canvas apron over a striped shirt
p=Piece().mat('a',CANVAS,'grain').mat('s',['#101A30','#26406E','#3A5A94','#5A7CB4']).mat('w',['#5A5850','#C8C4B8','#E4E0D4','#F6F2E8']).mat('t',HEMP)
s_=p.mats['s'][0];w_=p.mats['w'][0];a_=p.mats['a'][0]
bands=[(r,r,{'X':s_[0],'C':(s_[2] if r%2 else w_[2]),'c':(s_[1] if r%2 else w_[1]),'D':(s_[3] if r%2 else w_[3])}) for r in range(0,10)]
bib=["...........","..aaaaaaa..","..aaaaaaa..","..aAaaaaa..","..aaaaaaa..","..aa___aa..",".aaaaaaaaa.","aaaaaaaaaaa","aaaaaaaaaaa","aaaaaaaaaaa","aaaaaaaaaaa","aaaaaaaaaaa","aaaaaaaaaaa","aaaaa_aaaaa","aaaaa_aaaaa",".aaaa_aaaa."]
bibf=[r for r in bib];bibf[0]='..t.....t..'
ties=p.grid(*["t..........t",".t........t.","..t......t..","...tt..tt...","....tttt....","....t..t....","...t....t..."])
side=p.grid(*["..a","..a",".aa",".aa","aaa","aaa","aaa","aaa","aaa","aaa","aaa","aaa",".aa"])
add({'id':'c49','cat':49,'n':"Lock tender's apron",'slot':'body','tier':0,'pal':p.pal,'remap':remap(*bands),'layers':{
 'f':[7,1,p.grid(*bibf),'o'],'b':[6,1,ties,'o'],'s':[15,5,side,'o'],'sA':[15,5,side,'o'],'sC':[15,5,side,'o']}})

# 50 Tow-rope coil: hemp coil worn across the chest
p=Piece().mat('r',HEMP).mat('d',['#3E3018','#6E5A36','#8C7448','#A88E5E'])
def coil(x0,y0,x1,y1,w=24,h=14):
    cv=canvas(w,h)
    for i,(x,yy) in enumerate(bres(x0,y0,x1,y1)):
        for d_ in range(4):put(cv,x,yy+d_,'d' if (i+d_)%3==0 else 'r')
    return rows(cv)
add({'id':'c50','cat':50,'n':'Tow-rope coil','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[0,-1,p.grid(*coil(18,0,3,9)),'o'],'b':[0,-1,p.grid(*coil(3,0,18,9)),'o'],
 's':[0,-1,p.grid(*coil(8,0,16,8)),'o'],'sA':[0,-1,p.grid(*coil(8,0,16,8)),'o'],'sC':[0,-1,p.grid(*coil(8,0,16,8)),'o']}})

# 51 Packet ticket: printed ticket stub, fare by the mile, tucked in the belt
p=Piece().mat('p',['#4E4630','#C8BC98','#E6DCBA','#FAF4E0']).mat('k',['#141414','#2A2A2A','#3C3C3C','#505050'])
tk=p.grid("pppp","pPpp","pkkp","pppp","pkpp","pppp","pkkp","pppp")
add({'id':'c51','cat':51,'n':'Packet ticket','slot':'trinket','tier':0,'pal':p.pal,'layers':hip(tk,(5,6),(14,6),(13,6))})

# 53 Boatman's waistcoat: brown wool waistcoat over shirtsleeves
p=Piece().mat('v',['#1E120A','#4A3018','#664222','#865A30'],'wool').mat('b',['#3A2A08','#8A6420','#C89A3A','#F0D070']).mat('k',['#140C08','#2A1C12','#382618','#4A3420'])
vf=["vvvv....vvvv","vvvvv..vvvvv","vvvvv..vvvvv","vvvvvv.vvvvv","vvvvvvbvvvvv","vvvvvvvvvvvv","vvvvvvbvvvvv","vvvvvvvvvvvv","vvvvvvbvvvvv","vvvv.vv.vvvv"]
vb=["vvvvvvvvvvvv","vvvvvvvvvvvv","vvvvvvvvvvvv","kkkkkkkkkkkk","kkkkkkkkkkkk","kkkkkkkkkkkk","kkkkkbbkkkkk","kkkkkkkkkkkk","kkkkkkkkkkkk","kkkkkkkkkkkk"]
vs=[".vvvvvvvv",".vvvvvvvv","vvvvvvvvv","vvvvvvvvv","vvvvvvvvb","vvvvvvvvv","vvvvvvvvb","vvvvvvvvv","vvvvvvvvb","vvvvvvvv."]
add({'id':'c53','cat':53,'n':"Boatman's waistcoat",'slot':'body','tier':0,'pal':p.pal,'layers':{
 'f':[6,0,p.grid(*vf),'o'],'b':[6,0,p.grid(*vb),'o'],'s':[8,0,p.grid(*vs),'o'],'sA':[7,0,p.grid(*vs),'o'],'sC':[8,0,p.grid(*vs),'o']}})

# 54 Towpath straw: summer straw hat, frayed brim
p=Piece().mat('f',['#5A4618','#B8984C','#D8BC6E','#F0DA96'],'grain').mat('b',['#1A2236','#2E3A58','#3E4E74','#566894']).mat('u',['#4A3A14','#8A7034','#A88A44','#C0A258'])
L=brimhat(p,14,4,26,sag=0,crease=True,low=0)
for k in ('f','b','s'):
    g=L[k][2];i=len(g)-2;r=list(g[i]);
    for c in (0,3,9,16,22,len(r)-1):
        if c<len(r):r[c]='.'
    g[i]=''.join(r)
add({'id':'c54','cat':54,'n':'Towpath straw','slot':'head','tier':0,'pal':p.pal,'layers':L})

# 75 Mill apron: heavy canvas apron to the shin, pulp-stained
p=Piece().mat('a',['#4A4A44','#A8A89C','#CACABC','#E6E6DA'],'grain').mat('s',['#4A4A44','#8C8878','#9E9A88','#B0AC98']).mat('t',['#2A2A26','#5A5A50','#707064','#88887A'])
ap=["..t.......t..","..aaaaaaaaa..","..aaaaaaaaa..","..aAaaaaaaa..","..aaaaaaaaa..","..aaaasaaaa..","..aaaaaaaaa..","aaaaaaaaaaaaa","aaaaaaaaaaaaa","aaasaaaaaaaaa","aaaaaaaaaaaaa","aaaaaaaasaaaa","aaaaaaaaaaaaa","aaaaaaaaaaaaa","aassaaaaaaaaa","aaaaaaaaasaaa","aaaaaaaaaaaaa","aaaaaaaaaaaaa",".aaaaaaaaaaa."]
mside=p.grid(*["..a","..a",".aa",".aa","aaa","aaa","aaa","aaa","aaa","aaa","aaa","aaa","aaa","aaa","aaa",".aa"])
add({'id':'c75','cat':75,'n':'Mill apron','slot':'body','tier':0,'pal':p.pal,'layers':{
 'f':[6,2,p.grid(*ap),'o'],'b':[6,1,p.grid(*["t...........t",".t.........t.","..tt.....tt..","....ttttt....","....t...t....","...t.....t..."]),'o'],
 's':[15,4,mside,'o'],'sA':[15,4,mside,'o'],'sC':[15,4,mside,'o']}})

# 76 Workman's flat cap: grey tweed, low and sloped forward, a sharper peak than the Hoggee's
p=Piece().mat('a',['#202226','#4A4C52','#686A70','#8C8E94'],'tweed').mat('p',['#16171A','#303236','#45474C','#5C5E64'])
add({'id':'c76','cat':76,'n':"Workman's flat cap",'slot':'head','tier':0,'pal':p.pal,'layers':{
 'f':[-1,0,p.grid("....aaaaaaaaaaaaaa....","..aaAAAaaaaaaaaaaaaa..",".aAaaaaaaaaaaaaaaaaaa.",".aaaaaaaaaaaaaaaaaaaa.","pppppppppppppppppppppp","..pppppppppppppppppp.."),'h'],
 'b':[-1,0,p.grid("....aaaaaaaaaaaaaa....","..aaAAAaaaaaaaaaaaaa..",".aAaaaaaaaaaaaaaaaaaa.",".aaaaaaaaaaaaaaaaaaaa.",".aaaaaaaaaaaaaaaaaaaa.","..aaaaaaaaaaaaaaaaaa.."),'h'],
 's':[-1,0,p.grid("....aaaaaaaaaaaaa.......","..aAAAaaaaaaaaaaaaaa....",".aAaaaaaaaaaaaaaaaaaaa..",".aaaaaaaaaaaaaaaaaaaapp.","..aaaaaaaaaaaaaaaapppppp"),'h']}})

# 77 Shop boots: thick-soled black boots, steel-capped
p=Piece().mat('l',['#08080A','#18181C','#26262C','#3C3C44']).mat('s',STEEL).mat('o',['#1A1A1A','#3A3A3A','#4A4A4A','#5A5A5A'])
l=p.mats['l'][0];st=p.mats['s'][0];so=p.mats['o'][0]
add({'id':'c77','cat':77,'n':'Shop boots','slot':'boots','tier':0,'pal':p.pal,'remap':remap(
 (18,18,{'Y':l[0],'T':l[0],'t':l[0]}),
 (19,21,{'Y':l[0],'T':l[2]+l[2]+l[3],'t':l[1]}),
 (22,22,{'Z':l[0],'B':l[2]+st[3]+st[2]+l[2],'b':l[1]}),
 (23,23,{'Z':so[0],'B':so[2],'b':so[1]}),
 (24,24,{'Z':so[0]}))})

# 78 Spanner: long iron spanner, worn jaw
p=Piece().mat('i',STEEL)
cv=canvas(7,26)
stamp(cv,["ii..ii.","ii..ii.","iiiiii.",".iiii.."],0,0)
for yy in range(4,26):put(cv,2,yy,'i');put(cv,3,yy,'i');put(cv,4,yy,'i' if yy%5 else '.')
for yy in range(4,26):put(cv,4,yy,'.')
sp_f=p.grid(*rows(cv))
cs=canvas(18,22);pole(cs,1,21,13,5,'i',3)
stamp(cs,["..ii.ii","..ii.ii",".iiiii.",".iii..."],11,0)
sp_s=p.grid(*rows(cs))
add({'id':'c78','cat':78,'n':'Spanner','slot':'weapon','tier':0,'pal':p.pal,'layers':held(sp_f,2,18,sp_s,5,17)})

# 79 Lunch pail: round tin pail with a cup lid, hung from the belt by its bail
p=Piece().mat('t',TIN).mat('l',['#202020','#3A3E46','#5A606A','#8A909A'])
pail=p.grid("..lll..",".l...l.",".ttttt.","tTtttTt","ttttttt","tTttt_t","ttttttt","ttt_ttt",".ttttt.")
add({'id':'c79','cat':79,'n':'Lunch pail','slot':'trinket','tier':0,'pal':p.pal,'layers':hip(pail,(15,7),(2,7),(11,7))})

# 80 Mould and deckle: wooden frame with a wire screen, held by its edge
p=Piece().mat('w',ASH,'grain').mat('m',['#2E2A22','#7A746A','#9A9488','#BCB6A8'])
fr=["wwwwwwwwwwww","wmmmmmmmmmmw","wmwmwmwmwmmw","wmmmmmmmmmmw","wmwmwmwmwmmw","wmmmmmmmmmmw","wmwmwmwmwmmw","wmmmmmmmmmmw","wwwwwwwwwwww"]
fs=["...wwww","..wwww.",".wwww..","wwww...","www...."]
add({'id':'c80','cat':80,'n':'Mould and deckle','slot':'weapon','tier':0,'pal':p.pal,'layers':held(p.grid(*fr),10,4,p.grid(*fs),1,2)})

# 81 Shop duster: long tan duster, oil-marked
p=Piece().mat('c',['#3A2E1A','#8A7650','#AE9868','#CEB888'],'wool').mat('o',['#2A2418','#5A4E36','#6E6044','#807050'])
L=longcoat(p,'c',20)
for k in ('f','b'):
    g=L[k][2];r=list(g[15]);r[4]=p.mats['o'][0][2];g[15]=''.join(r);r=list(g[8]);r[19]=p.mats['o'][0][2];g[8]=''.join(r)
add({'id':'c81','cat':81,'n':'Shop duster','slot':'cloak','tier':0,'pal':p.pal,'sleeve':p.sleeve,'layers':L})

# 82 Trouser clips: a pair of steel bicycle clips at the ankles
p=Piece().mat('s',STEEL)
M={'a':('s',3),'b':('s',1)}
def clip(cols):
    return raw(p,[''.join('a' if x in cols else '.' for x in range(24)),''.join('b' if x in cols else '.' for x in range(24))],M)
cf=clip(set(range(6,11))|set(range(13,18)))
add({'id':'c82','cat':82,'n':'Trouser clips','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[0,18,cf,'o'],'b':[0,18,cf,'o'],
 's':[0,18,clip(set(range(8,15))),'o'],'sA':[0,18,clip(set(range(6,9))|set(range(15,18))),'o'],'sC':[0,18,clip(set(range(6,9))|set(range(15,18))),'o']}})

# 83 Carpenter's pencil: flat red pencil behind the ear
p=Piece().mat('r',['#3A0A08','#8A1E18','#B42A22','#DA5040']).mat('w',['#4A3820','#C8A878','#E2C69A','#F4E0BC'])
PM={'r':('r',2),'R':('r',3),'d':('r',1),'w':('w',2),'k':('r',0)}
add({'id':'c83','cat':83,'n':"Carpenter's pencil",'slot':'trinket','anchor':'head','tier':0,'pal':p.pal,'layers':{
 'f':[18,4,raw(p,["Rd","Rd","Rd","Rd","Rd","ww"],PM),'h'],
 'b':[0,4,raw(p,["dR","dR","dR","dR","dR","ww"],PM),'h'],
 's':[1,7,raw(p,["kw.......","kRRd.....",".dRRRd...","...dRRRd.",".....ddk."],PM),'h']}})

# 84 Riveting hammer: ball-peen hammer, hickory handle
p=Piece().mat('w',HICK,'grain').mat('i',STEEL)
cv=canvas(10,20)
stamp(cv,[".iiiiiiii.","iiIiiiiiii","iiiiiiiii.",".iii......"],0,0)
for yy in range(3,20):put(cv,6,yy,'w');put(cv,7,yy,'w')
cv[3][6]='i';cv[3][7]='i'
hm_f=p.grid(*rows(cv))
cs=canvas(17,18);pole(cs,1,17,10,4,'w',3)
stamp(cs,["...iii..","..iiiiii",".iiiii..","iiii....","ii......"],9,0)
hm_s=p.grid(*rows(cs))
add({'id':'c84','cat':84,'n':'Riveting hammer','slot':'weapon','tier':0,'pal':p.pal,'layers':held(hm_f,6,14,hm_s,4,13)})
