"""Uncommons, batch 3: the last of Mill and workshop (88-91), Union and home guard (106-110) and Frontier marksmen and
drovers (124-128). Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr,brimhat,skirt
from set2 import hip
from set_w1 import cape,PEWTER,BRASS
from set5 import coat,coatL

NICKEL=['#22262A','#7A8088','#A8AEB6','#D6DCE2','#FFFFFF']
WALNUT=['#1A0E06','#4A2C14','#66401E','#865A2C']
MAPLE=['#3A1E08','#A0642A','#C88438','#E8AA5A']
BLUED=['#06080E','#1A2234','#28344E','#41547A','#9AB4E0']

# ============================== MILL AND WORKSHOP ==============================
# 88 Brass oilcan: a small can, its long spout up
p=Piece().mat('b',BRASS)
oc=p.grid(".......b","......b.",".....b..","..bbb...",".bBbbb..","bbbbbbb.","bBbbbbb.","bbbbbbb.",".bbbbb..")
add({'id':'c88','cat':88,'n':'Brass oilcan','slot':'trinket','tier':1,'pal':p.pal,'layers':hip(oc,(15,7),(1,7),(12,7))})

# 89 Safe dial: a nickel combination dial on a fob chain
p=Piece().mat('n',NICKEL).mat('h',IRON).mat('k',['#0A0A0C','#1E1E22','#2C2C32','#3E3E46'])
sd=p.grid("...h...","...h...","..nnn..",".nNkNn.","nnkKknn",".nnknn.","..nnn..")
add({'id':'c89','cat':89,'n':'Safe dial','slot':'trinket','tier':1,'pal':p.pal,'layers':hip(sd,(16,7),(2,7),(13,7))})

# 90 Foundry boots: brown leather under grey felt spats, scorched at the toes
p=Piece().mat('f',['#24262A','#5A5E66','#747880','#9096A0']).mat('l',['#140A04','#3A2210','#52301A','#6E4426'])
fo,fs,fb,fl=p.mats['f'][0][:4];lo,ls,lb,ll=p.mats['l'][0][:4]
add({'id':'c90','cat':90,'n':'Foundry boots','slot':'boots','tier':1,'pal':p.pal,'remap':remap(
 (19,21,{'Y':fo,'T':fb+fl+fb,'t':fs}),(22,23,{'Z':lo,'B':lb+ll+lb+lo,'b':ls}),(24,24,{'Z':lo,'B':lo+ls,'b':lo}))})

# 91 Felt mill cape: thick grey felt to the knee, a darker seam where the machine's blanket was joined
p=Piece().mat('g',['#202226','#4E5258','#666A72','#868A92'],'wool').mat('d',['#141618','#34373C','#44484E','#565A62'])
L=cape(p,'g',12,hem=['dddddddddddddddddddddddd','gggggggggggggggggggggggg','dddddddddddddddddddddddd'])
add({'id':'c91','cat':91,'n':'Felt mill cape','slot':'cloak','tier':1,'pal':p.pal,'layers':L})

# ============================== UNION AND HOME GUARD ==============================
# 106 Frock coat: long dark blue frock, sky-blue piping down both fronts, brass buttons
p=Piece().mat('c',['#060A18','#121C38','#1C2A50','#2A3C6C'],'wool').mat('s',['#2A4A6A','#6E9CC8','#8EB8E0','#B8D6F2']).mat('b',BRASS)
F,B,S=coat('c',20)
for r in range(1,20):
    row=F[r];idx=[j for j,ch in enumerate(row) if ch=='c']
    if idx:
        left=[j for j in idx if j<12];right=[j for j in idx if j>=12]
        if left:row[max(left)]='s'
        if right:row[min(right)]='s'
for r in (2,4,6,8):
    for j,ch in enumerate(F[r]):
        if ch=='s':
            k=j-1 if j<12 else j+1
            if F[r][k]=='c':F[r][k]='b'
add({'id':'c106','cat':106,'n':'Frock coat','slot':'body','tier':1,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 107 Slouch hat with bugle: black felt, the brim let down, a brass bugle on the crown
p=Piece().mat('f',['#060606','#18181A','#242428','#36363C'],'sheen').mat('b',['#040404','#0C0C0E','#141416','#1E1E22']).mat('u',['#060606','#121214','#1A1A1E','#24242A']).mat('g',BRASS)
L=brimhat(p,12,5,24,sag=1,band=True,crease=True,low=0)
dx,dy=L['f'][0],L['f'][1]
L['f']=[L['f'],[dx+9,dy+2,p.grid("gg..","g.gg",".gg."),'h']]
add({'id':'c107','cat':107,'n':'Slouch hat with bugle','slot':'head','tier':1,'pal':p.pal,'layers':L})

# 108 Rifle-musket: long and plain, walnut stock, iron bands, carried at the shoulder
p=Piece().mat('i',IRON).mat('w',WALNUT,'grain')
cv=canvas(5,46)
for yy in range(0,26):put(cv,2,yy,'i')
for yy in (6,14,22):put(cv,1,yy,'i');put(cv,3,yy,'i')
for yy in range(26,46):
    w_=1 if yy<30 else 2 if yy<38 else 2
    for xx in range(2-(1 if yy>=30 else 0),3+(1 if yy>=38 else 0)+(1 if yy>=30 else 0)):put(cv,xx,yy,'w')
put(cv,2,25,'i');put(cv,1,32,'i')
rf_=p.grid(*rows(cv))
cs=canvas(30,42);pole(cs,26,0,12,26,'i',1);pole(cs,12,26,4,41,'w',2);pole(cs,11,28,5,40,'w',2)
rs_=p.grid(*rows(cs))
add({'id':'c108','cat':108,'n':'Rifle-musket','slot':'weapon','tier':1,'pal':p.pal,'layers':{
 'f':[-4,-24,rf_,'h'],'b':[-4,-24,rf_,'u'],'s':[-6,-28,rs_,'h']}})

# 109 Caped greatcoat: sky-blue wool to the calf, a short cape over the shoulders
p=Piece().mat('s',['#1E3448','#56789A','#7092B4','#94B2D0'],'wool').mat('k',['#16283A','#4A6A8A','#6082A4','#7E9EBE'])
L=cape(p,'s',16)
CF=["..ssssss........ssssss..",".kssssssk......ksssssk..",".ssssssss......ssssssss.",".kkkkkkkk......kkkkkkkk."]
CB=["...ssssssssssssssssss...",".kssssssssssssssssssssk.",".ssssssssssssssssssssss.",".kkkkkkkkkkkkkkkkkkkkkk."]
CS=["......ssssss....","....ksssssssk...","...sssssssssss..","...kkkkkkkkkkk.."]
L['f']=L['f']+[[0,0,p.grid(*CF),'o']];L['b']=[L['b'],[0,0,p.grid(*CB),'o']];L['s']=[L['s'],[2,0,p.grid(*CS),'o']]
add({'id':'c109','cat':109,'n':'Caped greatcoat','slot':'cloak','tier':1,'pal':p.pal,'layers':L})

# 110 Home guard armband: white, a county initial stitched in dark thread
p=Piece().mat('w',['#5A5850','#D4D0C4','#ECE8DC','#FAF8F0']).mat('k',['#0E1018','#1E2434','#2A3248','#3A4460'])
ab=p.grid("wwww","wkww","wwww")
add({'id':'c110','cat':110,'n':'Home guard armband','slot':'trinket','tier':1,'pal':p.pal,'layers':{'f':[2,4,ab,'o'],'b':[18,4,ab,'o'],'s':[11,4,ab,'o']}})

# ============================== FRONTIER MARKSMEN AND DROVERS ==============================
# 124 Long rifle: a long octagon barrel, curly maple stock, brass patchbox
p=Piece().mat('i',IRON).mat('m',MAPLE,'grain').mat('b',BRASS)
cv=canvas(5,47)
for yy in range(0,28):put(cv,2,yy,'i')
for yy in range(28,47):
    for xx in ([2] if yy<31 else [1,2] if yy<36 else [1,2,3]):put(cv,xx,yy,'m')
for yy in (33,38,43):put(cv,2,yy,'M')
put(cv,1,40,'b');put(cv,1,41,'b');put(cv,2,27,'i')
lf_=p.grid(*rows(cv))
cs=canvas(32,44);pole(cs,28,0,13,28,'i',1);pole(cs,13,28,4,43,'m',2);pole(cs,12,30,5,42,'m',2);put(cs,7,38,'b');put(cs,8,37,'b')
ls_=p.grid(*rows(cs))
add({'id':'c124','cat':124,'n':'Long rifle','slot':'weapon','tier':1,'pal':p.pal,'layers':{
 'f':[-4,-26,lf_,'h'],'b':[-4,-26,lf_,'u'],'s':[-6,-30,ls_,'h']}})

# 125 Spurred boots: tall black boots, blued steel at the heel
p=Piece().mat('l',['#050506','#141418','#222228','#36363E']).mat('s',BLUED)
lo,ls,lb,ll=p.mats['l'][0][:4];so,ss,sb,sl=p.mats['s'][0][:4]
add({'id':'c125','cat':125,'n':'Spurred boots','slot':'boots','tier':1,'pal':p.pal,'remap':remap(
 (16,21,{'Y':lo,'T':lb+ll+lb,'t':ls}),(22,22,{'Z':lo,'B':lb+ll,'b':ls}),(23,23,{'Z':lo,'B':lb+lb+lb+sl,'b':ls}),(24,24,{'Z':lo,'B':lo+ls,'b':lo}))})

# 126 Leather vest: brown leather over a cream bib-front shirt
p=Piece().mat('v',['#180C04','#46280E','#5E3816','#7C4E22'],'grain').mat('k',['#0E0804','#2A180A','#3A220E','#4E3016'])
vf=["vvvv....vvvv","vvvvv..vvvvv","vvvvv..vvvvv","vvvvvv.vvvvv","vkkvvv.vkkvv","vvvvvv.vvvvv","vvvvvv.vvvvv","vvvvvv.vvvvv","vkkkvv.vkkkv","vvvv....vvvv"]
vb=["vvvvvvvvvvvv"]*9+["vvvvv..vvvvv"]
vs=[".vvvvvvvv",".vvvvvvvv","vvvvvvvvv","vvvvvvvvv","vvvvvkkvv","vvvvvvvvv","vvvvvvvvv","vvvvvvvvv","vvvvkkkvv","vvvvvvvv."]
q=Piece().mat('c',['#5A5444','#D2C8AC','#E8E0C6','#F8F2DE'])
c_=q.mats['c'][0]
p.pal=p.pal
add({'id':'c126','cat':126,'n':'Leather vest','slot':'body','tier':1,'pal':p.pal,'remap':remap((0,9,{'X':c_[0],'C':c_[2],'c':c_[1],'D':c_[3]})),'layers':{
 'f':[6,0,p.grid(*vf),'o'],'b':[6,0,p.grid(*vb),'o'],'s':[8,0,p.grid(*vs),'o'],'sA':[7,0,p.grid(*vs),'o'],'sC':[8,0,p.grid(*vs),'o']}})

# 127 Shooting-match medal: a silver medal on a green ribbon
p=Piece().mat('g',['#06180C','#16502A','#22703C','#36925A']).mat('s',NICKEL)
md=p.grid("ggg","gGg","ggg",".s.","sss","sSs","sss",".s.")
add({'id':'c127','cat':127,'n':'Shooting-match medal','slot':'trinket','tier':1,'pal':p.pal,'layers':{'f':[14,2,md,'o'],'b':[14,2,md,'u'],'s':[14,2,md,'o']}})

# 128 Snakeskin-band hat: cream wide brim, a diamond-patterned band
p=Piece().mat('f',['#5A503A','#CEC2A0','#E4DABC','#F6EED6'],'grain').mat('b',['#1E1408','#5E4220','#8A6634','#B48C50']).mat('u',['#4A422E','#A89C7C','#BCB090','#CEC2A2'])
L=brimhat(p,12,5,26,sag=0,band=True,crease=True,low=0)
add({'id':'c128','cat':128,'n':'Snakeskin-band hat','slot':'head','tier':1,'pal':p.pal,'layers':L})
