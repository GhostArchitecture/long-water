"""Shared shapes for the Water sets, batches 2-6. Original work, drawn for the 48 px walker."""
from items import Piece,add,canvas,stamp,pole,rows,bres
from set1 import ASH,HICK,IRON,TIN,LEATHER,HORN,PAPER,HEMP,held,remap,skirt,put,ctr,brimhat,knitcap
from set2 import longcoat,hip
from set_w1 import cape,PEWTER,BRASS,CANAL,GRANITE,_hood,_HD

TIER={'head':1,'body':2,'cloak':2,'boots':1,'weapon':3,'trinket':0}
def piece(cat,n,slot,p,**kw):
    it={'id':'c%d'%cat,'cat':cat,'n':n,'slot':slot,'tier':TIER[slot],'pal':p.pal}
    if slot=='trinket':it['earn']=1
    it.update(kw);add(it)

def M(p,k):return p.mats[k][0]

# ---------- heads ----------
def peakcap(p,a='a',v='v',band=None,badge=None,h=5,flat=False):
    """A peaked cap: crown, optional band and badge, a visor at the brow."""
    crown=([ctr(a*16,22)]+[ctr(a*20,22)]*(h-1)) if flat else ([ctr(a*12,22),ctr(a*16,22),ctr(a*18,22)]+[ctr(a*20,22)]*(h-3))
    r1=list(crown[1]);i=r1.index(a);r1[i+1:i+4]=[a.upper()]*3;crown[1]=''.join(r1)
    if band:crown.append(ctr(band*20,22))
    F=crown+[v*22,'..'+v*18+'..'];B=crown+[ctr(a*18,22)]
    S=[r+'..' for r in crown]+['..'+a*15+v*7]
    if badge:
        F=[list(r) for r in F];S=[list(r) for r in S]
        for y,row in enumerate(badge):
            for x,ch in enumerate(row):
                if ch!='.':F[1+y][10-len(row)//2+x]=ch;S[1+y][16+x]=ch
        F=[''.join(r) for r in F];S=[''.join(r) for r in S]
    dy=4-len(crown)
    return {'f':[-1,dy,p.grid(*F),'h'],'b':[-1,dy,p.grid(*B),'h'],'s':[-1,dy,p.grid(*S),'h']}

def hood(p,face_f=lambda r,c:5<=r<=16 and 4<=c<=15,face_s=lambda r,c:5<=r<=16 and 12<=c<=19):
    """A hood over the head (materials h and b, the edge)."""
    return {'f':[-1,-1,p.grid(*_hood(_HD['f'],face_f)),'h'],'b':[-1,-1,p.grid(*_hood(_HD['b'],lambda r,c:False)),'h'],'s':[-1,-1,p.grid(*_hood(_HD['s'],face_s)),'h']}

# ---------- bodies ----------
def shirt(p,k,r0=0,r1=12,C=None):
    o,s,b,l=M(p,k)[:4];return (r0,r1,{'X':o,'C':C or b,'c':s,'D':l})
def legs(p,k,r0=13,r1=21,T=None):
    o,s,b,l=M(p,k)[:4];return (r0,r1,{'Y':o,'T':T or b,'t':s})
def cols(p,k,base,at,ch='C'):
    """One body row recoloured in chosen columns only (buttons, seams): a 24-wide pattern, step 24."""
    b=M(p,base);x=M(p,k);return lambda r:(r,r,{ch:''.join(x[3] if c in at else b[2] for c in range(24))},24)
def vest(p,vf,vb,vs):
    return {'f':[6,0,p.grid(*vf),'o'],'b':[6,0,p.grid(*vb),'o'],'s':[8,0,p.grid(*vs),'o'],'sA':[7,0,p.grid(*vs),'o'],'sC':[8,0,p.grid(*vs),'o']}

# ---------- cloaks ----------
def cape2(p,k,rows_n=16,hem=None,clasp=None,short=False,back=None):
    """cape(), with a pattern painted into the back: back(r,c,ch) returns the mask letter for each cell."""
    L=cape(p,k,rows_n,hem,clasp,short)
    if not back:return L
    top=["...%s..."%(k*18),"..%s%s.."%(k,k.upper()*2+k*17),".%s%s."%(k.upper(),k*21)]
    B=top+[".%s_%s_%s_%s."%(k*6,k*4,k*4,k*5)]*rows_n+([k*24]*2 if not short else [])
    if hem:
        for i in range(1,len(hem)+1):
            r=B[-i];B[-i]=''.join(hem[-i][c] if ch==k and c<len(hem[-i]) else ch for c,ch in enumerate(r))
    B=[''.join(back(r,c,ch) if ch==k else ch for c,ch in enumerate(row)) for r,row in enumerate(B)]
    L['b']=[0,0,p.grid(*B),'o'];return L

# ---------- boots ----------
def boots(p,k,top=19,shoe=None,T=None,B=None,extra=()):
    o,s,b,l=M(p,k)[:4];so,ss,sb,sl=M(p,shoe or k)[:4]
    return remap((top,21,{'Y':o,'T':T or b+l+b,'t':s}),(22,24,{'Z':so,'B':B or sb+sl+sb,'b':ss}),*extra)

# ---------- staffs ----------
def staff(p,top,shaft='w',length=46,foot=None,paint=None):
    """A staff with a head: the head stamped over a 2-wide shaft; paint(cv,x,y0) may mark the shaft."""
    tw=max(len(r) for r in top);th=len(top);x=max(0,tw//2-1)
    cv=canvas(tw,length);pole(cv,x,th,x,length-1,shaft)
    if paint:paint(cv,x,th)
    stamp(cv,top,0,0)
    if foot:stamp(cv,foot,x-len(foot[0])//2+1,length-len(foot))
    else:cv[length-1][x]='#';cv[length-1][x+1]='#'
    f=p.grid(*rows(cv))
    cx=tw//2;cs=canvas(28,40);pole(cs,1,37,19,13,shaft);stamp(cs,top,19-cx,13-th)
    if foot:stamp(cs,foot,max(0,2-len(foot[0])//2),40-len(foot))
    s=p.grid(*rows(cs))
    return {'f':[-2-x,-28,f,'h'],'b':[-2-x,-28,f,'u'],'s':[-1,-32,s,'h']}

# ---------- badges ----------
def badge(g):
    L=hip(g,(4,5),(13,5),(12,5));L['b'][3]='u';return L
