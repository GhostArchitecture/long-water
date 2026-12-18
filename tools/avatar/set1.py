"""Batch 1 of the commons: the Traces (1-10) and fur and river (23-32). Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres

# ---------- shared ramps: outline, shadow, base, light[, glint] ----------
ASH=['#3A2814','#7A5A34','#A07A48','#C8A26A']
HICK=['#2E1E10','#5E4224','#86603A','#AE8458']
CHERRY=['#3A140C','#6E2C1A','#984228','#C46A44']
IRON=['#121418','#3A3E46','#5E646E','#8C929C','#D0D6E0']
TIN=['#1E2024','#4E545C','#7A828C','#B0B8C2','#E8EEF4']
LEATHER=['#24140A','#4A2E18','#6A4424','#8C5E36']
HORN=['#3A2E1C','#A08A5E','#D2BE8E','#F0E4C0']
PAPER=['#4A4232','#B8AC8C','#DCD2B4','#F6F0DC']
HEMP=['#3E3018','#8C7448','#B49A66','#D8C490']

# ---------- helpers ----------
def held(gf,cf,rf,gs,cs,rs,back='u'):
    """A held piece: (col,row) of the grip in the front and side grids lands in the hand."""
    L={'f':[-2-cf,-rf,gf,'h'],'s':[2-cs,-rs,gs,'h']}
    if back:L['b']=[-2-cf,-rf,gf,back]
    return L
def skirt(p,mats,slit=True):
    """A coat skirt over the thighs, drawn on the body layer for every view. mats: one material key per row, from the belt down."""
    n=len(mats);F=[];B=[];S=[]
    for i,k in enumerate(mats):
        w=14+2*(i*2//n);row=ctr(k*w,24)
        F.append(row[:11]+'_'+row[12:] if slit and i>0 else row);B.append(row)
        S.append(('.'*(6-(i*2//n))+k*(11+(i*2//n))).ljust(24,'.'))
    g=lambda R:[9,p.grid(*R),'o']
    f,b,sd=p.grid(*F),p.grid(*B),p.grid(*S)
    return {'f':[0,9,f,'o'],'b':[0,9,b,'o'],'s':[0,9,sd,'o'],'sA':[0,9,sd,'o'],'sC':[0,9,sd,'o']}
def remap(*bands):
    """bands: (r0,r1,{baseChar: pattern})"""
    return [({'rows':[x[0],x[1]],'map':x[2],'step':x[3]} if len(x)>3 else {'rows':[x[0],x[1]],'map':x[2]}) for x in bands]
def put(cv,x,y,ch):
    if 0<=y<len(cv) and 0<=x<len(cv[0]):cv[y][x]=ch
def ctr(s,w):
    pad=(w-len(s))//2;return ('.'*pad+s).ljust(w,'.')

def brimhat(p,crown_w,crown_h,brim_w,sag=0,band=True,crease=True,low=0):
    """A felt or straw hat with a brim, front/back and side. Material keys: f felt, b band, u underside."""
    W=brim_w;F=[]
    F.append(ctr('f'*(crown_w-4),W))
    for i in range(crown_h-1):
        row=list(ctr('f'*crown_w,W))
        if crease and i<2:row[W//2-1]='_';row[W//2]='_'
        F.append(''.join(row))
    if band:F.append(ctr('f'*3+'b'*crown_w+'f'*3,W))
    else:F.append(ctr('f'*(crown_w+6),W))
    F.append(ctr('f'*(W-2),W));F.append('f'*W)
    if sag:F.append('fff'+'u'*(W-6)+'fff')
    else:F.append('f'*W);F.append(ctr('u'*(W-6),W))
    S=[];sw=W;c0=(sw-crown_w)//2-1
    S.append('.'*(c0+2)+'f'*(crown_w-4));S[-1]=S[-1].ljust(sw,'.')
    for i in range(crown_h-1):S.append(('.'*c0+'f'*crown_w).ljust(sw,'.'))
    S.append(('.'*c0+('b' if band else 'f')*crown_w).ljust(sw,'.'))
    if sag:
        S.append('.'+'f'*(sw-2)+'.');S.append('f'*sw);S.append('ff'+'.'*(sw-4)+'ff')
    else:
        S.append('f'*sw);S.append('f'*sw);S.append('.'+'u'*(sw-2)+'.')
    dy=-(len(F)-(2 if sag else 1))+5+low
    dx=-(W-20)//2
    return {'f':[dx,dy,p.grid(*F),'h'],'b':[dx,dy,p.grid(*F),'h'],'s':[dx+1,dy,p.grid(*S),'h']}

# =====================================================================
# 1 Homespun shirt: undyed linsey-woolsey, darker yoke, rolled sleeves (a pale cuff band at the elbow)
p=Piece().mat('w',['#3E3426','#8E7C5E','#B4A27E','#D2C2A0']).mat('y',['#3E3426','#6E5E44','#8A785A','#A89474'])
w=p.mats['w'][0];y=p.mats['y'][0]
add({'id':'c1','cat':1,'n':'Homespun shirt','slot':'body','tier':0,'pal':p.pal,'remap':remap(
 (0,2,{'X':y[0],'C':y[2]*5+y[3],'c':y[1],'D':y[3]}),
 (3,9,{'X':w[0],'C':w[2]*8+w[1],'c':w[1],'D':w[3]}))})

# 2 Felt wide-brim: sagging brown felt, sweat-dark band
p=Piece().mat('f',['#1E140C','#4A3420','#6A4C30','#8C6A46']).mat('b',['#120C08','#24180E','#33241A','#4A3626']).mat('u',['#120C08','#24180E','#2E2014','#3A2A1C'])
add({'id':'c2','cat':2,'n':'Felt wide-brim','slot':'head','tier':0,'pal':p.pal,'layers':brimhat(p,14,5,28,sag=1,low=1)})

# 3 Trace boots: rough-out leather to the shin, mud to the ankle
p=Piece().mat('l',['#2A1A0E','#5A3C24','#7A5636','#9A7450']).mat('m',['#2A2216','#4E4230','#6A5A40','#86765A'])
l=p.mats['l'][0];m=p.mats['m'][0]
add({'id':'c3','cat':3,'n':'Trace boots','slot':'boots','tier':0,'pal':p.pal,'remap':remap(
 (14,14,{'Y':l[0],'T':l[0],'t':l[0]}),
 (15,19,{'Y':l[0],'T':l[2]*5+l[3],'t':l[1]}),
 (20,21,{'Y':l[0],'T':m[2]*3+l[2],'t':m[1]}),
 (22,24,{'Z':l[0],'B':m[2]*4+m[3],'b':m[1]}))})

# 4 Blazing hatchet: short axe, pale ash haft
p=Piece().mat('w',['#4A3820','#A08458','#C8AA7A','#E6CE9E'],'grain').mat('i',IRON)
cv=canvas(9,19)
stamp(cv,["...iiii..","..iiiiii.","!iiiiiii.","iiiiiiii.","iii.iiii.","ii...iii.","......ii."],0,0)
pole(cv,6,0,6,18,'w');put(cv,6,18,'#');put(cv,7,18,'#')
hat_f=p.grid(*rows(cv))
cs=canvas(18,17);pole(cs,1,16,11,3,'w',3)
stamp(cs,["..iiii",".iiiii","iiiii!","iiii..","ii...."],11,0)
hat_s=p.grid(*rows(cs))
add({'id':'c4','cat':4,'n':'Blazing hatchet','slot':'weapon','tier':0,'pal':p.pal,'layers':held(hat_f,6,13,hat_s,3,14)})

# 5 Waymark tin: dented tin with a stub of chalk on a cord
p=Piece().mat('t',TIN).mat('c',['#8A8A80','#D8D8D0','#F2F2EA','#FFFFFF']).mat('r',HEMP)
tin=p.grid("r.......",".r......","..tttttt","..tTTttt","..tTtttt","..ttt_tt","..tttttt",".cc.....",".cc.....",".cc.....")
add({'id':'c5','cat':5,'n':'Waymark tin','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[14,8,tin,'o'],'b':[4,8,tin,'o'],'s':[11,8,tin,'o']}})

# 6 Hickory staff: straight staff, bark left at the grip
p=Piece().mat('w',HICK,'grain').mat('k',['#140C06','#2E2014','#3E2C1C','#54402A'],'tweed')
cv=canvas(4,44)
for yy in range(0,44):
    for xx in (1,2):put(cv,xx,yy,'k' if 22<=yy<=31 else 'w')
put(cv,1,0,'.');put(cv,2,0,'#')
staff_f=p.grid(*rows(cv))
cs=canvas(23,38);pole(cs,1,37,20,1,'w',3)
for (x,yy) in [(x,yy) for yy,r in enumerate(cs) for x,ch in enumerate(r) if ch=='w' and 28<=yy<=35]:cs[yy][x]='k'
staff_s=p.grid(*rows(cs))
add({'id':'c6','cat':6,'n':'Hickory staff','slot':'weapon','tier':0,'pal':p.pal,'layers':held(staff_f,1,26,staff_s,3,32)})

# 7 Road blanket: grey wool blanket pinned at one shoulder
p=Piece().mat('g',['#24262A','#55585E','#71757C','#9196A0'],'wool').mat('s',['#1A1418','#3A2A30','#4E3840','#6A4C56']).mat('i',IRON)
back=[]
for r in range(19):
    w_=20+(2 if r>3 else 0)+(2 if r>9 else 0);row='g'*w_
    if r in (15,16):row='s'*w_
    back.append(ctr(row,24))
back[-1]=ctr('g.ggg.gggg.ggg.ggg.g',24)
flap=["gg......","ggg.....","gggg....",".gggg...","..gggg..","...gggg.","....gggg",".....ggg","......gg"]
pin=p.grid("i!","ii")
add({'id':'c7','cat':7,'n':'Road blanket','slot':'cloak','tier':0,'pal':p.pal,'layers':{
 'f':[[0,0,p.grid(*[r[:7] for r in back]),'u'],[2,0,p.grid(*flap),'o'],[3,0,pin,'o']],
 'b':[0,0,p.grid(*back),'o'],
 's':[[1,0,p.grid(*([".gggggggg.....","gggggggggg...."]+["ggggggggggg..."]*13+["sssssssssss...","sssssssssss...","ggggggggggg...","g.gg.ggg.gg..."])),'u']]}})

# 8 Shot pouch: small leather pouch, horn button, strap from the far shoulder
p=Piece().mat('l',LEATHER,'grain').mat('h',HORN)
cv=canvas(22,15)
for (x,yy) in bres(17,0,4,9):put(cv,x,yy,'l')
stamp(cv,["llllll","lLllll","llhhll","llhhll","llllll","llllll",".llll."],1,8)
pouch_f=p.grid(*rows(cv))
cb=canvas(22,10)
for (x,yy) in bres(4,0,17,9):put(cb,x,yy,'l')
pouch_b=p.grid(*rows(cb))
pouch_s=p.grid("llllll","lLllll","lhhlll","lhhlll","llllll",".llll.")
add({'id':'c8','cat':8,'n':'Shot pouch','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[1,1,pouch_f,'o'],'b':[1,1,pouch_b,'o'],'s':[[10,9,pouch_s,'o']]}})

# 9 Turnpike ticket: paper ticket on a string, toll stamp
p=Piece().mat('p',PAPER).mat('r',['#3A0E0C','#8A2420','#B03A30','#D86A58']).mat('s',HEMP)
tk=p.grid("s.....","s.....",".s....","pppppp","pPpppp","pprrpp","prpprp","pprrpp","pppppp")
add({'id':'c9','cat':9,'n':'Turnpike ticket','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[15,8,tk,'o'],'b':[3,8,tk,'o'],'s':[12,8,tk,'o']}})

# 10 Knit cap: butternut-dyed knit cap, folded brim (ribbed)
def knitcap(p,tail=0):
    F=[ctr('k'*10,22),ctr('k'*16,22),ctr('k'*18,22),ctr('k'*20,22),ctr('k'*20,22),ctr('k'*20,22),
       '.'+'r'*20+'.', '.'+'r'*20+'.', '.'+'r'*20+'.']
    F=[''.join(('R' if (ch=='r' and i%2==0) else ch) for i,ch in enumerate(r)) for r in F]
    S=[ctr('k'*10,22),ctr('k'*16,22),'..'+'k'*18+'..','.'+'k'*20+'.','.'+'k'*20+'.','.'+'k'*20+'.',
       '.'+'r'*16+'.....','.'+'r'*14+'.......','.'+'r'*13+'........']
    S=[''.join(('R' if (ch=='r' and i%2==0) else ch) for i,ch in enumerate(r)) for r in S]
    return F,S
p=Piece().mat('k',['#2A1A0C','#5E3E1E','#7E5428','#A0703A'],'wool').mat('r',['#2A1A0C','#4E3218','#6A4422','#8A5C30'])
F,S=knitcap(p)
add({'id':'c10','cat':10,'n':'Knit cap','slot':'head','tier':0,'pal':p.pal,'layers':{
 'f':[-1,-3,p.grid(*F),'h'],'b':[-1,-3,p.grid(*F),'h'],'s':[-1,-3,p.grid(*S),'h']}})

# 23 Blanket coat: hooded white wool coat, coloured bars at the hem
p=Piece().mat('w',['#5E5A54','#BCB6AA','#DCD6CA','#F4F0E6'],'wool').mat('n',['#0E1230','#1E2A60','#2C3C84','#4A5CA8']).mat('l',LEATHER)
w=p.mats['w'][0];n=p.mats['n'][0];lt=p.mats['l'][0]
hood_b=p.grid(*[ctr(r,24) for r in ['wwwwwwwwww','wwwwwwwwwwww','wwwwwwwwwwww','.wwwwwwwwww.','..wwwwwwww..','....wwww....']])
hood_f=p.grid('ww..............ww','.ww............ww.')
add({'id':'c23','cat':23,'n':'Blanket coat','slot':'body','tier':0,'pal':p.pal,
 'remap':remap((0,8,{'X':w[0],'C':w[2]*4+w[1]+w[2]*2+w[3],'c':w[1],'D':w[3]}),
               (9,9,{'X':lt[0],'Y':lt[1],'c':lt[1]}),
),
 'layers':{**{k:[v] for k,v in skirt(p,'llwwwwnnwnw').items()},'b':[skirt(p,'llwwwwnnwnw',False)['b'],[0,-1,hood_b,'o']],'f':[skirt(p,'llwwwwnnwnw')['f'],[3,0,hood_f,'o']]}})

# 24 Wool toque: scarlet knit cap with a long fold, the tip flopped to one side
p=Piece().mat('k',['#300808','#7A1414','#A82020','#D84A3A'],'wool').mat('r',['#300808','#5E1010','#861A1A','#A82A26'])
TF=[".....kkkkkkkkkk..........","...kkkkkkkkkkkkkkkk.......","..kkkkkkkkkkkkkkkkkkkk....",".kkkkkkkkkkkkkkkkkkkkkk...",".kkkkkkkkkkkkkkkkkkkkkkk..",".kkkkkkkkkkkkkkkkkkkkkkkk.",
    ".rRrRrRrRrRrRrRrRrRrr.kkkk",".rRrRrRrRrRrRrRrRrRrr.kkkk",".rRrRrRrRrRrRrRrRrRrr..kkk",".......................kkk",".......................kk."]
TS=["......kkkkkkkkkk......","....kkkkkkkkkkkkkk....","..kkkkkkkkkkkkkkkkkk..",".kkkkkkkkkkkkkkkkkkkk.","kkkkkkkkkkkkkkkkkkkkk.","kkkkkkkkkkkkkkkkkkkkk.",
    "kkkkrRrRrRrRrRrRrR....","kkkkrRrRrRrRrRrRr.....","kkkk.rRrRrRrRrR.......","kkkk..................","kkk...................",".kk..................."]
add({'id':'c24','cat':24,'n':'Wool toque','slot':'head','tier':0,'pal':p.pal,'layers':{
 'f':[-1,-3,p.grid(*TF),'h'],'b':[-5,-3,p.grid(*[r[::-1] for r in TF]),'h'],'s':[-2,-3,p.grid(*TS),'h']}})

# 25 Keelboat pole: long ash pole, iron shoe, shoulder knob
p=Piece().mat('w',ASH,'grain').mat('i',IRON).mat('k',['#2A1A0C','#6A4424','#8E6236','#B48650'])
cv=canvas(6,48)
stamp(cv,[".kkkk.","kkkkkk","kkkkkk",".kkkk."],0,0)
for yy in range(4,48):put(cv,2,yy,'w');put(cv,3,yy,'w')
for yy in range(43,48):put(cv,2,yy,'i');put(cv,3,yy,'i')
pole_f=p.grid(*rows(cv))
cs=canvas(27,40);pole(cs,1,39,22,4,'w',3)
for (x,yy) in bres(1,39,4,34):
    for d_ in (0,1,2):put(cs,x+d_,yy,'i')
stamp(cs,[".kkk.","kkkkk","kkkkk",".kkk."],20,0)
pole_s=p.grid(*rows(cs))
add({'id':'c25','cat':25,'n':'Keelboat pole','slot':'weapon','tier':0,'pal':p.pal,'layers':held(pole_f,2,30,pole_s,6,32)})

# 26 Paddle: cherry blade, worn throat, carried blade-down
p=Piece().mat('w',CHERRY,'grain').mat('t',['#3A140C','#8A5A3A','#B07A54','#D4A07A'])
cv=canvas(7,40)
stamp(cv,[".www...","wwwww..","..w....",],0,0)
for yy in range(2,24):put(cv,2,yy,'w');put(cv,3,yy,'w')
for yy in range(20,24):put(cv,2,yy,'t');put(cv,3,yy,'t')
stamp(cv,[".wwww..","wwwwww.","wwwwww.","wwWwww.","wwWwww.","wwWwww.","wwWwww.","wwwwww.","wwwwww.","wwwwww.","wwwwww.",".wwww..","..ww..."],0,24)
pad_f=p.grid(*rows(cv))
cs=canvas(18,38)
pole(cs,13,2,6,24,'w',3)
stamp(cs,["...www","..wwww",".wwww."],11,0)
stamp(cs,["...ww.","..wwww",".wwwww","wwwwww","wwwww.","wwwww.","wwww..","www...",".w...."],1,24)
pad_s=p.grid(*rows(cs))
add({'id':'c26','cat':26,'n':'Paddle','slot':'weapon','tier':0,'pal':p.pal,'layers':held(pad_f,2,12,pad_s,10,12)})

# 27 River brogans: low laced shoes, salt-stained
p=Piece().mat('l',['#1E1008','#5A341A','#7E4A26','#A26A3C']).mat('s',['#6E6A60','#B8B2A4','#D6D0C2','#F0ECE0'])
l=p.mats['l'][0];s=p.mats['s'][0]
add({'id':'c27','cat':27,'n':'River brogans','slot':'boots','tier':0,'pal':p.pal,'remap':remap(
 (22,22,{'Z':l[0],'B':l[2]+s[3]+l[2],'b':l[1]}),
 (23,23,{'Z':l[0],'B':l[2]+s[2]+l[2]+l[2]+l[3]+s[1],'b':l[1]}),
 (21,21,{'Y':l[0],'T':l[2],'t':l[1]}))})

# 28 Riverman's hat: low crown, wide flat brim
p=Piece().mat('f',['#0E0E10','#222428','#33363C','#4C5058']).mat('b',['#1A1408','#4A3A1C','#6A5428','#8A7038']).mat('u',['#08080A','#141518','#1C1E22','#26282C'])
add({'id':'c28','cat':28,'n':"Riverman's hat",'slot':'head','tier':0,'pal':p.pal,'layers':brimhat(p,14,3,28,sag=0,crease=False,low=0)})

# 29 Trader's ledger: small ledger, pencil through the spine
p=Piece().mat('c',['#1E1410','#4A2C22','#6A3E30','#8A5644']).mat('p',PAPER).mat('g',['#202020','#3A2A10','#E0A830','#F0C860'])
led=p.grid("...g..","...g..","cccgcc","cCcccc","cccccc","cpppcc","cccccc","cccccc","cccccc")
add({'id':'c29','cat':29,'n':"Trader's ledger",'slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[3,6,led,'o'],'b':[14,6,led,'o'],'s':[11,6,led,'o']}})

# 30 Waxed rain cape: waxed canvas capelet to the waist, wooden toggle
p=Piece().mat('o',['#1A1C10','#3E4224','#565C34','#767C4A'],'sheen').mat('t',ASH)
cf=[ctr('o'*18,24),ctr('o'*22,24),'o'*24,'o'*24,'o'*24,'o'*24,'o'*24,'o'*24,'oooo.oooooooooooooo.oooo']
cap_o=p.grid(*cf)
for r in range(2,9):cf[r]='oo'+'.'*20+'oo'
cap_f=p.grid(*[ctr('o'*18,24),ctr('oo'+'.'*16+'oo',24)]+[r for r in cf[1:]])
tog=p.grid(".tt.","tttt")
add({'id':'c30','cat':30,'n':'Waxed rain cape','slot':'cloak','tier':0,'pal':p.pal,'layers':{
 'f':[[0,-1,p.grid(*[ctr('o'*12,24),ctr('o'*18,24),ctr('o'*22,24),'o'*24,'o'*24,'oooooo_oooo_oooo_ooooo','oooooo_oooo_oooo_ooooo','oooooo_ooo..ooo_oooooo','.ooooo_oo....oo_ooooo.','..oooooo......oooooo..']),'o'],[10,1,tog,'o']],
 'b':[0,-1,p.grid(*[ctr('o'*12,24),ctr('o'*18,24),ctr('o'*22,24),'o'*24,'o'*24,'oooooo_oooooooo_ooooo.','oooooo_oooooooo_ooooo.','oooooo_oooooooo_oooooo','.ooooo_oooooooo_ooooo.','..oooooooooooooooooo..']),'o'],
 's':[0,-1,p.grid(*[".....oooooo......","...oooooooooo....","..ooooooooooooo..",".oooooooooooooo..",".oooooooooooooo..","oooooooooooooo...","oooooooooooooo...","ooooooooooooo....","oo.ooooo.oooo...."]),'o']}})

# 31 Tin cup: dented tin cup on a thong
p=Piece().mat('t',TIN).mat('l',LEATHER)
cup=p.grid(".l.....","..l....","tttttt.","tTtttt.","tttt_tt","ttttt.t","tttttt.",".tttt..")
add({'id':'c31','cat':31,'n':'Tin cup','slot':'trinket','tier':0,'pal':p.pal,'layers':{
 'f':[14,8,cup,'o'],'b':[3,8,cup,'o'],'s':[11,8,cup,'o']}})

# 32 Waxed river boots: tall boots, dark with tallow
p=Piece().mat('l',['#08070A','#16131A','#221E26','#3A3440','#8A8296'])
l=p.mats['l'][0]
add({'id':'c32','cat':32,'n':'Waxed river boots','slot':'boots','tier':0,'pal':p.pal,'remap':remap(
 (12,12,{'Y':l[0],'T':l[0],'t':l[0]}),
 (13,21,{'Y':l[0],'T':l[2]+l[3]+l[2]+l[2]+l[2],'t':l[1]},5),
 (22,24,{'Z':l[0],'B':l[2]+l[3]+l[2],'b':l[1]}))})
