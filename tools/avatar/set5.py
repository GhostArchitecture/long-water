"""Uncommons, batch 2: the Traces (11-16), Fur and river (33-38) and Mill and workshop (85-87).
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr,brimhat,skirt
from set2 import hip
from set_w1 import cape,PEWTER,BRASS

COPPER=['#2A1008','#7A3A1C','#B0602E','#E0925A','#FFD2A8']
def coat(k,length,belt=None):
    """The long coat's rows (front open, back whole, side), so pockets and buttons can be set into them."""
    F=[];B=[];S=[]
    for r in range(length):
        if r==0:row=ctr(k*18,24)
        elif r<=2:row='..'+k*8+'....'+k*8+'..'
        elif r<=9:row='..'+k*6+'.'*8+k*6+'..'
        elif r<=12:row='.....'+k*3+'.'*8+k*3+'.....'
        else:sp=min(2,(r-13)//3);row='.'*(4-sp)+k*(4+sp)+'.'*8+k*(4+sp)+'.'*(4-sp)
        if belt and r==9:row=row.replace(k,belt)
        F.append(list(row))
        if r==0:br=ctr(k*18,24)
        elif r<=9:br='..'+k*20+'..'
        elif r<=12:br='.....'+k*14+'.....'
        else:sp=min(2,(r-13)//3);br='.'*(4-sp)+k*(16+2*sp)+'.'*(4-sp)
        if belt and r==9:br=br.replace(k,belt)
        B.append(br)
        if r==0:sr='.......'+k*9+'........'
        elif r<=12:sr='......'+k*11+'.......'
        else:sp=min(2,(r-13)//3);sr='.'*(6-sp)+k*(11+sp)+'.'*7
        S.append(sr[:24])
    return F,B,S
def coatL(p,k,F,B,S):
    f=p.grid(*[''.join(r) for r in F]);b=p.grid(*B);s=p.grid(*S);sy=p.mats[k][0];p.sleeve={'X':sy[0],'C':sy[2],'c':sy[1],'D':sy[3]}
    return {'f':[0,0,f,'o'],'b':[0,0,b,'o'],'s':[0,0,s,'o'],'sA':[0,0,s,'o'],'sC':[0,0,s,'o']}

# ============================== THE TRACES ==============================
# 11 Surveyor's coat: long brown coat, flapped pockets on both panels, brass buttons
p=Piece().mat('c',['#1E120A','#4A301C','#6A4628','#8C6238'],'wool').mat('p',['#140C06','#30200E','#422C16','#583C20']).mat('b',BRASS)
F,B,S=coat('c',20)
for r in (3,5,7):F[r][7]='b';F[r][16]='b'
for r,row in ((6,'pppp'),(7,'pccp'),(8,'pccp')):
    for i,ch in enumerate(row):F[r][3+i]=ch;F[r][17+i]=ch
add({'id':'c11','cat':11,'n':"Surveyor's coat",'slot':'body','tier':1,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 12 Surveyor's chain: iron links coiled in the hand, brass tally tags every ten
p=Piece().mat('i',IRON).mat('b',BRASS)
ch=p.grid("...ii....","..i..i...",".iiiiiii.","i..b....i","i.......i","i....b..i",".i.....i.","..iiiii..","....i....","....i....","...bbb...","....i....","....i....")
add({'id':'c12','cat':12,'n':"Surveyor's chain",'slot':'weapon','tier':1,'pal':p.pal,'layers':held(ch,4,0,ch,4,0)})

# 13 Wagoner's smock: indigo smock-frock to the knee, smocked across the chest
p=Piece().mat('s',['#0A1430','#1E3466','#2C4A8C','#4A6CB0'],'grain')
s_=p.mats['s'][0]
bands=[(0,1,{'X':s_[0],'C':s_[2],'c':s_[1],'D':s_[3]}),(2,5,{'X':s_[0],'C':s_[3]+s_[1],'c':s_[1],'D':s_[3]}),(6,9,{'X':s_[0],'C':s_[2],'c':s_[1],'D':s_[3]})]
add({'id':'c13','cat':13,'n':"Wagoner's smock",'slot':'body','tier':1,'pal':p.pal,'remap':remap(*bands),'layers':skirt(p,['s']*6)})

# 14 Mile peg: a pine peg, a white band painted with its mile
p=Piece().mat('w',['#3A2814','#8A6A40','#AE8A58','#D2AE78']).mat('p',['#5A5850','#D8D4C8','#ECE8DC','#FAF8F0']).mat('k',['#080808','#141414','#1E1E1E','#2A2A2A'])
pg=p.grid(".ww.","wwww","wWww","pppp","pkkp","ppkp","pkpp","pppp","wwww","wwww",".ww.","..w.")
add({'id':'c14','cat':14,'n':'Mile peg','slot':'trinket','tier':1,'pal':p.pal,'layers':hip(pg,(16,6),(3,6),(13,6))})

# 15 Coachman's caped coat: drab greatcoat to the boot, three short capes stepped over the shoulders
p=Piece().mat('c',['#2A2410','#5E5428','#7E7238','#A0944E'],'wool').mat('k',['#1A160A','#3E3618','#504624','#665A30'])
L=cape(p,'c',16)
CF=["..cccccc........cccccc..",".kcccccck......kcccccck.",".kkkkkkkk......kkkkkkkk.",".cccccccc......cccccccc.",".kkkkkkkkk....kkkkkkkkk.",".ccccccccc....ccccccccc.",".kkkkkkkkk....kkkkkkkkk."]
CB=["...cccccccccccccccccc...",".kcccccccccccccccccccck.",".kkkkkkkkkkkkkkkkkkkkkk.",".cccccccccccccccccccccc.",".kkkkkkkkkkkkkkkkkkkkkk.","cccccccccccccccccccccccc","kkkkkkkkkkkkkkkkkkkkkkkk"]
CS=["......cccccc....","....kccccccck...","...kkkkkkkkkk...","...cccccccccccc.","..kkkkkkkkkkkkk.","..ccccccccccccc.","..kkkkkkkkkkkkk."]
L['f']=L['f']+[[0,0,p.grid(*CF),'o']];L['b']=[L['b'],[0,0,p.grid(*CB),'o']];L['s']=[L['s'],[2,0,p.grid(*CS),'o']]
add({'id':'c15','cat':15,'n':"Coachman's caped coat",'slot':'cloak','tier':1,'pal':p.pal,'layers':L})

# 16 Inn lantern: a small iron lantern, its panes of scraped horn glowing amber
p=Piece().mat('i',IRON).mat('h',['#5A3A10','#C8862E','#E8B060','#FFE0A0','#FFF6DA'])
ln=p.grid("..i..",".iii.","iiiii","ihHhi","ih!hi","ihhhi","iiiii",".iii.")
add({'id':'c16','cat':16,'n':'Inn lantern','slot':'trinket','tier':1,'pal':p.pal,'layers':hip(ln,(16,6),(3,6),(13,6))})

# ============================== FUR AND RIVER ==============================
# 33 Beaver-felt top hat: tall brushed felt, a silk band
p=Piece().mat('f',['#0C0A08','#221C16','#30281E','#463A2C'],'sheen').mat('b',['#040404','#0E0E10','#16161A','#24242A']).mat('u',['#0C0A08','#1A1612','#221C16','#2C241C'])
add({'id':'c33','cat':33,'n':'Beaver-felt top hat','slot':'head','tier':1,'pal':p.pal,'layers':brimhat(p,14,7,22,sag=0,band=True,crease=False,low=2)})

# 34 Keelboat captain's coat: blue coat to mid-thigh, brass buttons down both fronts
p=Piece().mat('c',['#080E22','#16244A','#22366A','#34508E'],'wool').mat('b',BRASS)
F,B,S=coat('c',15)
for r in (2,4,6,8):F[r][7]='b';F[r][16]='b'
add({'id':'c34','cat':34,'n':"Keelboat captain's coat",'slot':'body','tier':1,'pal':p.pal,'layers':coatL(p,'c',F,B,S),'sleeve':p.sleeve})

# 35 Winter trader's cloak: heavy oxblood wool, a deep charcoal collar standing round the neck
p=Piece().mat('r',['#1E0808','#4A1614','#66221E','#86342C'],'wool').mat('k',['#0A0A0C','#1E1E22','#2A2A30','#3C3C44'],'wool')
L=cape(p,'r',16)
L['f']=L['f']+[[4,-2,p.grid(".kkkk........kkkk.","kkkkkk......kkkkkk","kkkkkkk....kkkkkkk",".kkkkkkk..kkkkkkk."),'o']]
L['b']=[L['b'],[3,-2,p.grid("..kkkkkkkkkkkkkkkk..",".kkkkkkkkkkkkkkkkkk.","kkkkkkkkkkkkkkkkkkkk")[:3],'o']]
L['s']=[L['s'],[4,-2,p.grid("..kkkkkk..",".kkkkkkkk.","kkkkkkkkkk"),'o']]
add({'id':'c35','cat':35,'n':"Winter trader's cloak",'slot':'cloak','tier':1,'pal':p.pal,'layers':L})

# 36 Copper kettle: small and riveted, its handle up
p=Piece().mat('c',COPPER).mat('h',IRON)
kt=p.grid("..hhhhh..",".h.....h.","..cc!cc..",".ccccccc.c","cCcccccccc","cccccccc..","ccccccccc.",".ccccccc..")
add({'id':'c36','cat':36,'n':'Copper kettle','slot':'trinket','tier':1,'pal':p.pal,'layers':hip(kt,(15,6),(1,6),(12,6))})

# 37 Pilot's spyglass: brass in three draws, a leather grip
p=Piece().mat('b',BRASS).mat('l',LEATHER)
sg=p.grid(".b.",".b.","bbb","bBb","bbb","bbb","bbb",".b.","bbbb","bBbb","bbbb","llll","llll","llll","bbbb","bBbbb","bbbbb","bbbbb","!!!!!")
sgs=p.grid("b......","bb.....",".bbb...","..bBb..","...bbb.","....lll","....llll",".....bbb",".....bBbb","......bbbb","......!!!!")
add({'id':'c37','cat':37,'n':"Pilot's spyglass",'slot':'weapon','tier':1,'pal':p.pal,'layers':held(sg,1,12,sgs,5,5)})

# 38 Boat horn: a long tin horn with a flared bell
p=Piece().mat('t',TIN)
cv=canvas(9,24)
for yy in range(0,15):put(cv,3,yy,'t');put(cv,4,yy,'T');put(cv,5,yy,'t')
stamp(cv,["..ttttt..","..ttTtt..",".tttTttt.",".tttTttt.","tttttTttt","ttttttttt","!!!!!!!!!"],0,15);put(cv,3,0,'#');put(cv,4,0,'#');put(cv,5,0,'#')
hf=p.grid(*rows(cv))
cs=canvas(22,20);pole(cs,1,1,13,11,'t',3);stamp(cs,["...tt...","..tttt..",".ttTttt.","tttttttt",".ttttt!!","..ttt!!."],13,10)
hs=p.grid(*rows(cs))
add({'id':'c38','cat':38,'n':'Boat horn','slot':'weapon','tier':1,'pal':p.pal,'layers':held(hf,4,4,hs,3,3)})

# ============================== MILL AND WORKSHOP ==============================
# 85 Machinist's goggles: round brass goggles pushed up on the brow, a leather strap round the head
p=Piece().mat('b',BRASS).mat('g',['#0E2A30','#2E6A74','#5AA6AE','#B8ECF0','#FFFFFF']).mat('l',LEATHER)
gF=["...bbbb......bbbb...","..bggggb....bggggb..","llbgG!gbllllbgG!gbll","..bggggb....bggggb..","...bbbb......bbbb..."]
add({'id':'c85','cat':85,'n':"Machinist's goggles",'slot':'head','tier':1,'pal':p.pal,'layers':{
 'f':[0,2,p.grid(*gF),'h'],'b':[0,4,p.grid("llllllllllllllllllll"),'h'],'s':[0,2,p.grid("..........bbbb......","lllllllllbggggb.....","lllllllllbgG!gb.....",".........bggggb.....","..........bbbb......"),'h']}})

# 86 Leather shop apron: heavy brown leather, pockets hung with a hammer and a rule
p=Piece().mat('a',['#1E1008','#4A2C16','#6A4220','#8E5C30'],'grain').mat('i',IRON).mat('w',HICK).mat('t',LEATHER)
bib=["..t.....t..","..aaaaaaa..","..aaaaaaa..","..aAaaaaa..","..aaaaaaa..","..aaaaaaa..",".aaaaaaaaa.","aaiiawaaaaa","aaaiawaaaaa","aa_____aaaa","aaaaaaaa_aa","aaaaaaaa_aa","aaaaaaaaaaa","aaaaaaaaaaa","aaaaa_aaaaa",".aaaa_aaaa."]
ties=p.grid(*["t..........t",".t........t.","..t......t..","...tt..tt...","....tttt....","....t..t....","...t....t..."])
side=p.grid(*["..a","..a",".aa",".aa","aaa","aaa","aaa","aaa","aaa","aaa","aaa","aaa",".aa"])
add({'id':'c86','cat':86,'n':'Leather shop apron','slot':'body','tier':1,'pal':p.pal,'layers':{
 'f':[7,1,p.grid(*bib),'o'],'b':[6,1,ties,'o'],'s':[15,5,side,'o'],'sA':[15,5,side,'o'],'sC':[15,5,side,'o']}})

# 87 Pressman's paper hat: a box folded from yesterday's paper, columns of type still showing
p=Piece().mat('n',['#3A3A36','#B8B6AE','#D8D6CE','#F0EEE6']).mat('k',['#181816','#46443E','#5A5850','#6E6C64'])
hF=["...nnnnnnnnnnnnnn...","...nknknnknknnkknn..","...nnnnnnnnnnnnnnn..","...nkknknnkknknnkn..","..nnnnnnnnnnnnnnnnn.",".nNNNNNNNNNNNNNNNNNn","nnnnnnnnnnnnnnnnnnnn"]
hS=["....nnnnnnnnnnn.....","....nknkknknnkn.....","....nnnnnnnnnnnn....","....nkknknkknknn....","...nnnnnnnnnnnnnn...","..nNNNNNNNNNNNNNNn..",".nnnnnnnnnnnnnnnnn.."]
add({'id':'c87','cat':87,'n':"Pressman's paper hat",'slot':'head','tier':1,'pal':p.pal,'layers':{
 'f':[0,-2,p.grid(*hF),'h'],'b':[0,-2,p.grid(*hF),'h'],'s':[0,-2,p.grid(*hS),'h']}})
