import sys,importlib
from PIL import Image,ImageDraw
sys.path.insert(0,'/home/claude/avatar');import art48 as art;importlib.reload(art)
N=48;HX,HY,BX,BY=art.HX,art.HY,art.BX,art.BY;CUT=13
def hexc(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,)
def palette(o):
    sk=art.A32.SKIN[o.get('skin',2)][1];hc=art.A32.HAIRC[o.get('hairc',1)][1];ey=art.A32.EYES[o.get('eyes',0)][1];cl=art.A32.CLOTH[o.get('shirt',0)][1];lg=art.A32.LEGS[o.get('legs',0)][1];sh=art.A32.SHOES
    m={'K':sk[0],'s':sk[1],'S':sk[2],'L':sk[3],'Q':hc[0],'h':hc[1],'H':hc[2],'J':hc[3],'X':cl[0],'c':cl[1],'C':cl[2],'D':cl[3],'Y':lg[0],'t':lg[1],'T':lg[2],'Z':sh[0],'b':sh[1],'B':sh[2],'I':ey[0],'i':ey[1],'w':'#FFFFFF','m':sk[0]}
    return {k:hexc(v) for k,v in m.items()}
def put(im,g,x,y,P):
    for r,row in enumerate(g):
        for c,ch in enumerate(row):
            if ch in '. ':continue
            xx,yy=x+c,y+r
            if 0<=xx<N and 0<=yy<N:im.putpixel((xx,yy),P[ch])
def legs_up(g,c0,c1,r0=CUT):
    a=[list(r) for r in g];o=[r[:] for r in a]
    for r in range(r0,len(a)):
        for c in range(c0,c1+1):o[r][c]='.'
    for r in range(r0,len(a)):
        for c in range(c0,c1+1):
            if a[r][c]!='.':o[r-1][c]=a[r][c]
    return [''.join(r) for r in o]
bob=lambda g:g[:CUT+1]+g[CUT:]
def frame(o,d,f):
    P=palette(o);im=Image.new('RGBA',(N,N),(0,0,0,0));ImageDraw.Draw(im).ellipse((14,43,33,47),fill=(20,12,8,70))
    side=d in 'ew';v='s' if side else d;bd=art.BODY[o.get('body','1')]
    if side:g=[bd['s'],bd['sA'],bob(bd['s']),bd['sC'],bob(bd['s'])][f]
    else:b0=bd[v];g=[b0,legs_up(b0,12,17),bob(b0),legs_up(b0,6,11),bob(b0)][f]
    up=-1 if f in(2,4) else 0;hs=art.HAIR[o.get('hair','crop')];bs=art.BEARD[o.get('beard','none')]
    L=lambda s:s and put(im,s[2],HX+s[0],HY+s[1]+up,P)
    if v=='f'and hs.get('fb'):L(hs['fb'])
    put(im,g,BX,BY+up,P);put(im,art.HEAD_F if v=='f' else art.HEAD_B if v=='b' else art.HEAD_S,HX,HY+up,P)
    if v=='f':put(im,art.FACE_F,HX,HY+up,P);L(bs['f']);L(hs['f'])
    elif v=='s':put(im,art.FACE_S,HX,HY+up,P);L(bs['s']);L(hs['s'])
    else:L(hs['b'])
    return im.transpose(Image.FLIP_LEFT_RIGHT) if d=='w' else im
def sheet(path,configs,scale=4,frames=(0,1,2,3,4),dirs='fbew',bg=(234,223,196)):
    W=len(dirs)*len(frames);im=Image.new('RGB',(W*N*scale+20,len(configs)*N*scale+20),bg)
    for j,o in enumerate(configs):
        k=0
        for d in dirs:
            for f in frames:
                fr=frame(o,d,f).resize((N*scale,N*scale),Image.NEAREST);im.paste(fr,(10+k*N*scale,10+j*N*scale),fr);k+=1
    im.save(path)
