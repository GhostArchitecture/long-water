"""Rares, batch 3: Union and home guard (111-114) and Frontier marksmen and drovers (129-132).
Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,held,remap,put,ctr,brimhat,skirt
from set2 import hip
from set_w1 import cape,PEWTER,BRASS

STEEL=['#14181C','#5A626C','#8A929C','#C6CCD4','#FFFFFF']
NICKEL=['#22262A','#7A8088','#A8AEB6','#D6DCE2','#FFFFFF']
WALNUT=['#1A0E06','#4A2C14','#66401E','#865A2C']
GOLD=['#3A2608','#8A6418','#C89A30','#F2D272','#FFF6C8']

# ============================== UNION AND HOME GUARD ==============================
# 111 Cavalry sabre: curved, in a steel scabbard, carried by the hilt
p=Piece().mat('s',STEEL).mat('b',BRASS).mat('l',LEATHER)
sb=p.grid(".bb.","bllb","bllb",".bb.","bbbb",".ss.",".ss.",".ss.",".ss.","..ss","..ss","..ss","..ss","...s","...s","..ss",".ss.")
sbs=p.grid("bb..........",".bll........",".bbb........","...sss......",".....sss....",".......sss..","........ssss","..........ss")
add({'id':'c111','cat':111,'n':'Cavalry sabre','slot':'weapon','tier':2,'pal':p.pal,'layers':held(sb,1,1,sbs,1,1)})

# 112 Officer's sash: crimson silk round the waist, tasselled at the hip
p=Piece().mat('r',['#2A0408','#8E1426','#B8243A','#E04A5E'],'sheen').mat('t',GOLD)
SF=p.grid("rrrrrrrrrrrr","rRrrrrrrrrrr","rrrrrrrrrrrr","..........rr","..........tt","..........tt","...........t")
SB=p.grid("rrrrrrrrrrrr","rRrrrrrrrrrr","rrrrrrrrrrrr","rr..........","tt..........","tt..........","t...........")
SS=p.grid("rrrrrrrr","rRrrrrrr",".......r","......tt","......tt")
add({'id':'c112','cat':112,'n':"Officer's sash",'slot':'trinket','tier':2,'pal':p.pal,'layers':{'f':[6,9,SF,'o'],'b':[6,9,SB,'o'],'s':[8,9,SS,'o']}})

# 113 Field nurse's apron: a long white apron over a dark dress, and no emblem on it
p=Piece().mat('d',['#06080E','#141A26','#1E2636','#2C364A'],'wool').mat('w',['#5A5850','#D6D2C6','#ECE8DE','#FAF8F2'])
d_=p.mats['d'][0]
dress=skirt(p,['d']*13,slit=False)
AF=["..wwwwwwww.."]*7+["wwwwwwwwwwww"]*13+[".wwwwwwwwww."]
AS=["..www"]*7+["wwwww"]*14
add({'id':'c113','cat':113,'n':"Field nurse's apron",'slot':'body','tier':2,'pal':p.pal,'remap':remap((0,12,{'X':d_[0],'C':d_[2],'c':d_[1],'D':d_[3]})),'layers':{
 'f':[dress['f'],[6,1,p.grid(*AF),'o']],'b':[dress['b'],[6,8,p.grid("w..........w",".w........w.","..ww....ww..","....wwww....","....w..w...."),'o']],'s':[dress['s'],[15,1,p.grid(*AS),'o']],'sA':[dress['sA'],[15,1,p.grid(*AS),'o']],'sC':[dress['sC'],[15,1,p.grid(*AS),'o']]}})

# 114 Cavalry boots: tall black boots up over the knee
p=Piece().mat('l',['#040405','#121216','#1E1E24','#32323A'])
lo,ls,lb,ll=p.mats['l'][0][:4]
add({'id':'c114','cat':114,'n':'Cavalry boots','slot':'boots','tier':2,'pal':p.pal,'remap':remap(
 (13,14,{'Y':lo,'T':ll+lb+ll,'t':lb}),(15,21,{'Y':lo,'T':lb+ll+lb,'t':ls}),(22,24,{'Z':lo,'B':lb+ll+lb,'b':ls}))})

# ============================== FRONTIER MARKSMEN AND DROVERS ==============================
# 129 Exhibition marksman's jacket: fitted deep red jacket worked with stars, a row of medals across the chest
p=Piece().mat('r',['#1A0406','#5A1018','#7A1C26','#A03440']).mat('s',NICKEL).mat('g',GOLD).mat('b',['#06180C','#16502A','#22703C','#36925A'])
r_=p.mats['r'][0]
add({'id':'c129','cat':129,'n':"Exhibition marksman's jacket",'slot':'body','tier':2,'pal':p.pal,'remap':remap((0,9,{'X':r_[0],'C':r_[2],'c':r_[1],'D':r_[3]})),'layers':{
 'f':[[6,1,p.grid("rrrrrrrrrrrr","rgrrrrrrrrgr","rrrrrrrrrrrr","rbbrrbbrrbbr","rssrrggrrssr","rrrrgrrgrrrr","rrrrrrrrrrrr"),'o']],'b':[6,1,p.grid("rrrrrrrrrrrr","rrrgrrrrgrrr","rrrrrrrrrrrr","rgrrrrrrrrgr","rrrrrrrrrrrr"),'o']}})

# 130 Cap-and-ball revolver: six shots, a brass frame, a walnut grip, carried barrel down
p=Piece().mat('w',WALNUT,'grain').mat('b',BRASS).mat('i',IRON)
rv=p.grid(".ww.","wwww","wWww","bbbb","iiii","iIii","iiii",".ii.",".ii.",".ii.",".ii.",".#.")
rvs=p.grid("ww......","wWw.....",".bbb....","..iiii..","..iIiii.","...iiiii","......ii")
add({'id':'c130','cat':130,'n':'Cap-and-ball revolver','slot':'weapon','tier':2,'pal':p.pal,'layers':held(rv,1,1,rvs,1,1)})

# 131 Drover's duster: long cream canvas to the boot, a short cape over the shoulders
p=Piece().mat('d',['#4A4232','#C4B894','#DACEAE','#EEE6CC'],'grain').mat('k',['#3A3426','#A89C7A','#BEB290','#D2C8A8'])
L=cape(p,'d',17)
CF=["..dddddd........dddddd..",".kdddddddk....kdddddddk.",".dddddddd......dddddddd.",".kkkkkkkk......kkkkkkkk."]
CB=["...dddddddddddddddddd...",".kddddddddddddddddddddk.",".dddddddddddddddddddddd.",".kkkkkkkkkkkkkkkkkkkkkk."]
CS=["......dddddd....","....kddddddddk..","...dddddddddddd.","...kkkkkkkkkkkk."]
L['f']=L['f']+[[0,0,p.grid(*CF),'o']];L['b']=[L['b'],[0,0,p.grid(*CB),'o']];L['s']=[L['s'],[2,0,p.grid(*CS),'o']]
add({'id':'c131','cat':131,'n':"Drover's duster",'slot':'cloak','tier':2,'pal':p.pal,'layers':L})

# 132 Concho hat: black wide brim, silver conchos round the band
p=Piece().mat('f',['#060606','#18181A','#242428','#36363C'],'sheen').mat('b',['#020202','#0A0A0C','#121214','#1C1C20']).mat('u',['#060606','#121214','#1A1A1E','#24242A']).mat('n',NICKEL)
L=brimhat(p,12,5,26,sag=0,band=True,crease=True,low=0)
dx,dy=L['f'][0],L['f'][1]
L['f']=[L['f'],[dx+6,dy+5,p.grid("n!nfn!nfn!nfn!n"),'h']]
sdx,sdy=L['s'][0],L['s'][1]
L['s']=[L['s'],[sdx+8,sdy+5,p.grid("n!nfn!nfn!n"),'h']]
add({'id':'c132','cat':132,'n':'Concho hat','slot':'head','tier':2,'pal':p.pal,'layers':L})
