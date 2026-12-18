"""Compose avatar frames from art.py and draw review sheets. The page and the game use the same rules in JS."""
import sys,importlib
from PIL import Image,ImageDraw
sys.path.insert(0,'/home/claude/avatar');import art;importlib.reload(art)
HX,HY,BX,BY=8,2,8,15
def hexc(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,)
def palette(o):
    sk=art.SKIN[o.get('skin',2)][1];hc=art.HAIRC[o.get('hairc',1)][1];ey=art.EYES[o.get('eyes',0)][1];cl=art.CLOTH[o.get('shirt',0)][1];lg=art.LEGS[o.get('legs',0)][1];sh=art.SHOES
    m={'K':sk[0],'s':sk[1],'S':sk[2],'L':sk[3],'Q':hc[0],'h':hc[1],'H':hc[2],'J':hc[3],'X':cl[0],'c':cl[1],'C':cl[2],'D':cl[3],'Y':lg[0],'t':lg[1],'T':lg[2],
       'Z':sh[0],'b':sh[1],'B':sh[2],'I':ey[0],'i':ey[1],'w':'#FFFFFF','m':sk[0]}
    return {k:hexc(v) for k,v in m.items()}
def put(im,grid,x,y,P,flip=False):
    W=len(grid[0])
    for r,row in enumerate(grid):
        for c,ch in enumerate(row):
            if ch=='.' or ch==' ':continue
            xx=x+(W-1-c if flip else c);yy=y+r
            if 0<=xx<32 and 0<=yy<32:im.putpixel((xx,yy),P[ch])
def legs_up(g,c0,c1,r0=9):
    g=[list(r) for r in g];out=[r[:] for r in g]
    for r in range(r0,len(g)):
        for c in range(c0,c1+1):out[r][c]='.'
    for r in range(r0,len(g)):
        for c in range(c0,c1+1):
            if g[r][c]!='.':out[r-1][c]=g[r][c]
    return [''.join(r) for r in out]
def bob(g,cut=9):
    return g[:cut+1]+g[cut:]
def frame(o,d,f):
    """d: f (toward you), b (away), e (right), w (left). f: 0 idle, 1..4 walk A B C D"""
    P=palette(o);im=Image.new('RGBA',(32,32),(0,0,0,0));dr=ImageDraw.Draw(im)
    dr.ellipse((9,28,22,31),fill=(20,12,8,70))
    side=d in 'ew';v='s' if side else d;bd=art.BODY[o.get('body','1')]
    if side:g={0:bd['s'],1:bd['sA'],2:bob(bd['s']),3:bd['sC'],4:bob(bd['s'])}[f]
    else:
        g=bd[v];g={0:g,1:legs_up(g,8,11),2:bob(g),3:legs_up(g,4,7),4:bob(g)}[f]
    up=-1 if f in(2,4) else 0
    hs=art.HAIR[o.get('hair','crop')];bs=art.BEARD[o.get('beard','none')]
    def layer(spec,dx0=0,dy0=0):
        if spec:put(im,spec[2],HX+spec[0],HY+spec[1]+up,P)
    if v=='f'and hs.get('fb'):layer(hs['fb'])
    if v=='s'and hs.get('sb'):layer(hs['sb'])
    put(im,g,BX,BY+(-1 if f in(2,4) else 0),P)
    put(im,art.HEAD_F if v=='f' else art.HEAD_B if v=='b' else art.HEAD_S,HX,HY+up,P)
    if v=='f':put(im,art.FACE_F,HX,HY+up,P);layer(bs['f']);layer(hs['f'])
    elif v=='s':put(im,art.FACE_S,HX,HY+up,P);layer(bs['s']);layer(hs['s'])
    else:layer(hs['b'])
    if d=='w':im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return im
def sheet(path,configs,scale=6,frames=(0,1,2,3,4),dirs='fbew',bg=(234,223,196)):
    W=len(dirs)*len(frames);im=Image.new('RGB',(W*32*scale+20,len(configs)*32*scale+20),bg)
    for j,o in enumerate(configs):
        k=0
        for d in dirs:
            for f in frames:
                fr=frame(o,d,f).resize((32*scale,32*scale),Image.NEAREST);im.paste(fr,(10+k*32*scale,10+j*32*scale),fr);k+=1
    im.save(path)
if __name__=='__main__':
    sheet('/tmp/av_walk.png',[{'body':'1','hair':'crop','skin':2},{'body':'2','hair':'long','skin':7,'hairc':0,'beard':'beard','shirt':3,'legs':1}],scale=5)
    hs=[k for k in art.HAIR if k!='none']
    sheet('/tmp/av_hair.png',[{'body':'1','hair':h,'skin':i%10,'hairc':(i*3)%12} for i,h in enumerate(hs)],scale=4,frames=(0,),dirs='fbe')
