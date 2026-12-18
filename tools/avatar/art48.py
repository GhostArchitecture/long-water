"""Striddent avatar at 48 px. Same letters and palettes as art.py (see there), on a 48x48 cell.
The head is drawn at x=14,y=3; the body at x=12,y=21; feet rest on y=45.
Symmetric views are drawn as a left half and mirrored; the mirrored side then takes the shadow, since light comes from the upper left.
Original work, drawn for this game."""
import json,sys
sys.path.insert(0,'/home/claude/avatar');import art as A32
HX,HY,BX,BY,CELL=14,3,12,21,48
def G(*rows,name=''):
    w=len(rows[0])
    for i,r in enumerate(rows):assert len(r)==w,(name,i,len(r),w,r)
    return list(rows)
DIM={'L':'S','J':'H','D':'C'}
def M(*half,name='',shade=True,keep=''):
    """mirror a left half; the right half loses its highlights, and the pixel inside its outline darkens"""
    out=[]
    for r in half:
        right=''.join(DIM.get(c,c) if c not in keep else c for c in reversed(r))
        if shade:
            rr=list(right)
            for i in range(1,len(rr)):
                if rr[i] in 'KQXY' and rr[i-1] in 'SHC':rr[i-1]={'S':'s','H':'h','C':'c'}[rr[i-1]]
            right=''.join(rr)
        out.append(r+right)
    return G(*out,name=name)
def P(g,r,c,ch):g[r]=g[r][:c]+ch+g[r][c+1:]

# ---------------- head ----------------
HEAD_F=M("......KKKK",
         "....KKSSSS",
         "...KSSSSSS",
         "..KSSLLSSS",
         "..KSLLLSSS",
         ".KSLLLSSSS",
         ".KSLLSSSSS",
         ".KSLSSSSSS",
         ".KSSSSSSSS",
         "KSKSSSSSSS",
         "KSKSSSSSSS",
         "KsKSSSSSSS",
         ".KKsSSSSSS",
         "..KsSSSSSS",
         "..KsSSSSSS",
         "...KsSSSSS",
         "....KKssSS",
         "......KKKK",name='head f')
HEAD_B=[r.replace('L','S') for r in HEAD_F]
FACE_F=G(*["."*20]*8,
         "....QQQ......QQQ....",
         "....................",
         ".....II.......II....",
         ".....wi.......wi....",
         ".....iI.......iI....",
         "..........s.........",
         "....................",
         ".........mm.........",
         "....................",
         "....................",name='face f')
HEAD_S=G(".......KKKKKK.......",
         ".....KKSSSSSSKK.....",
         "....KSSSSSSSSSSK....",
         "...KSSSSSSSSLLSSK...",
         "..KSSSSSSSSLLLSSSK..",
         "..KSSSSSSSSSLLSSSSK.",
         ".KSSSSSSSSSSSLSSSSK.",
         ".KSSSSSSSSSSSSSSSSSK",
         ".KSSSSSSSSSSSSSSSSSK",
         ".KSSSKKSSSSSSSSSSSSK",
         ".KSSKSSKSSSSSSSSSSSK",
         ".KsSKSsKSSSSSSSSSSSK",
         ".KsSSKKSSSSSSSSSSSSK",
         "..KsSSSSSSSSSSSSSSK.",
         "..KssSSSSSSSSSSSSK..",
         "...KsSSSSSSSSSSSK...",
         "....KKssSSSSSSKK....",
         "......KKKKKKKK......",name='head s')
FACE_S=G(*["."*20]*8,
         "..............QQQ...",
         "....................",
         "...............II...",
         "...............wi...",
         "...............iI...",
         "..................s.",
         "....................",
         ".................m..",
         "....................",
         "....................",name='face s')

# ---------------- bodies: linen shirt with an open neck, breeches, shoes ----------------
LEGS_F=["......YTTTtY","......YTTTtY","......YTTTtY","......YTTTtY","......YTTTtY","......YTTtTY","......YTTtTY","......YTttTY",
        "......YTttTY",".....ZBBBBbZ","....ZBBBBBbZ","....ZZZZZZZZ"]
BODY={'1':{},'2':{}}
BODY['1']['f']=M("....XXXXXXXX",
                 "...XCCCCCCcS",
                 "..XDCCCCCCcS",
                 "..XDCCcCCCCc",
                 "..XDCCcCCCCC",
                 "..XDCCcCCCCC",
                 "..XCCCcCCCCC",
                 "..XCCCcCCCCC",
                 "..XcCCccCCCC",
                 "..XcccXYYYYY",
                 "..KSSKYTTTTT",
                 "..KLSKYTTTTT",
                 "...KKKYTTTTT",*LEGS_F,name='b1f',keep='S')
BODY['2']['f']=M("...XXXXXXXXX",
                 "..XCCCCCCCcS",
                 ".XDCCCCCCCcS",
                 ".XDCCCcCCCCc",
                 ".XDCCCcCCCCC",
                 ".XDCCCcCCCCC",
                 ".XCCCCcCCCCC",
                 ".XCCCCcCCCCC",
                 ".XcCCCccCCCC",
                 ".XcccXYYYYYY",
                 ".KSSSKYTTTTT",
                 ".KLSSKYTTTTT",
                 "..KKKKYTTTTT",*LEGS_F,name='b2f',keep='S')
for b in '12':
    f=BODY[b]['f'];bk=[r for r in f];bk[1]=bk[1].replace('S','C').replace('cC','CC');bk[2]=bk[2].replace('S','C');bk[3]=bk[3][:11]+'CC'+bk[3][13:]
    BODY[b]['b']=bk
SIDE_TOP=["........XXXXXXXX........",
          ".......XCCCCCCCDX.......",
          "......XCCCCCCCCDX.......",]
SIDE_ARM=["......XCCXXXXXCDX.......",
          "......XCXDCCCXCCX.......",
          "......XCXDCCCXCCX.......",
          "......XcXDCCCXCCX.......",
          "......XcXDCCcXCCX.......",
          "......XcXDCcCXCcX.......",
          "......YYXccccXYYY.......",
          "......YTKSSSSKTTY.......",
          "......YTKLSSsKTTY.......",
          "......YTTKKKKTTTY......."]
SIDE_IDLE_LEGS=[".......YTTTTTTtY........"]*8+[".......YTTTTTttY........",
          ".......ZBBBBBBBZ........",
          ".......ZBBBBBBBBZ.......",
          ".......ZZZZZZZZZZ......."]
BODY['1']['s']=G(*SIDE_TOP,*SIDE_ARM,*SIDE_IDLE_LEGS,name='b1s')
ARM_BACK=["......XCCXXXXXCDX.......",
          "......XCXDCCCXCCX.......",
          "......XXDCCCXCCCX.......",
          ".....XXDCCCXCCCCX.......",
          ".....XDCCCXCCCCCX.......",
          ".....XcCccXCCCCcX.......",
          ".....XcccXYYYYYYY.......",
          ".....KSSSKTTTTTTY.......",
          ".....KLSsKTTTTTTY.......",
          "......KKKYTTTTTTY......."]
ARM_FWD=["......XCCXXXXXCDX.......",
          "......XCCXDCCCXCX.......",
          "......XCCCXDCCCXX.......",
          "......XCCCXDCCCXX.......",
          "......XCCCCXDCCCXX......",
          "......XcCCcXDCCcXX......",
          "......YYYYYXccccXY......",
          "......YTTTTKSSSSKY......",
          "......YTTTTKLSSsK.......",
          "......YTTTTTKKKK........"]
STRIDE_A=["........YtttTTTY........",
          "........YtttYTTTY.......",
          ".......YtttYYTTTY.......",
          ".......YttY..YTTTY......",
          "......YttY...YTTTY......",
          "......YttY....YTTTY.....",
          ".....YttY.....YTTTY.....",
          ".....YttY......YTTTY....",
          "....YttY.......YTTTY....",
          "...ZbbbZ.......ZBBBBZ...",
          "...ZbbbbZ......ZBBBBBZ..",
          "...ZZZZZZ......ZZZZZZZ.."]
STRIDE_C=["........YTTTtttY........",
          "........YTTTYtttY.......",
          ".......YTTTYYtttY.......",
          ".......YTTY..YtttY......",
          "......YTTY...YtttY......",
          "......YTTY....YtttY.....",
          ".....YTTY.....YtttY.....",
          ".....YTTY......YtttY....",
          "....YTTY.......YtttY....",
          "...ZBBBZ.......ZbbbbZ...",
          "...ZBBBBZ......ZbbbbbZ..",
          "...ZZZZZZ......ZZZZZZZ.."]
BODY['1']['sA']=G(*SIDE_TOP,*ARM_BACK,*STRIDE_A,name='b1sA')
BODY['1']['sC']=G(*SIDE_TOP,*ARM_FWD,*STRIDE_C,name='b1sC')
for k in('s','sA','sC'):
    g=list(BODY['1'][k]);g[0]=".......XXXXXXXXXX.......";g[1]="......XCCCCCCCCDX.......";g[2]=".....XCCCCCCCCCDX.......";BODY['2'][k]=g

# ---------------- hair (24 wide grids, drawn from x=HX-2) ----------------
HAIR={}
def H(n,f,b,s,fb=None):HAIR[n]={'f':f,'b':b,'s':s,**({'fb':fb} if fb else {})}
CROP_TOP=["........QQQQ","......QQhHHH","....QQhHHJJH","...QhHHJJJHH","..QhHHJJHHHH","..QhHJJHHHHH",".QhHHJHHHHHH",".QhHHHHHHHHH"]
H('crop',(-2,-2,M(*CROP_TOP,
 ".QhHHHHhHHHh",
 ".QhHhHQhHHQh",
 ".QhhQ.Q.QhQ.",
 ".Qhh........",
 ".Qhh........",
 "..Qh........",
 "..Q.........",name='crop f')),
 (-2,-2,M(*CROP_TOP,".QhHHHHHHHHH",".QhHHHHHHHHH",".QhHHHHHhHHH",".QhhHHHHHHHH","..QhHHHhHHHH","..QhhHHHHHHH","...QhhhHHHHH","....QQhhhhhh",".....QQQQQQQ",name='crop b')),
 (-2,-2,G("..........QQQQQQ........",
          "........QQhHHHHHQQ......",
          "......QQhHHHHJJJHHQ.....",
          ".....QhHHHHHHHJJJHHQ....",
          "....QhHHHHHHHHHJJHHHQ...",
          "...QhHHHHHHHHHHHHHHHhQ..",
          "..QhHHHHHHHHHHHHHHhhhQ..",
          "..QhHHHHHHHHHHHHhQQQQ...",
          "..QhHHHHHHHHHQQQ........",
          "..QhHHHHHHhhQ...........",
          "..QhHHHHHhQ.............",
          "..QhhHHhhQ..............",
          "...QhhhhQ...............",
          "....QQQQ................",name='crop s')))
H('swept',(-2,-3,M("........QQQQ","......QQhHHH","....QQhHHJJH","...QhHHJJJJH","..QhHHJJJHHH","..QhHJJHHHHH",".QhHHJHHHHHH",".QhHHHHHHHHH",".QhHHHHHHHHH",
 ".QhHHHhhHHHH",".QhHQQ..QhHH",".Qhh.....QhH",".Qhh......Qh","..Qh........","..Q.........",name='swept f',shade=True)),
 (-2,-3,M("........QQQQ","......QQhHHH","....QQhHHJJH","...QhHHJJJJH","..QhHHJJJHHH","..QhHJJHHHHH",".QhHHJHHHHHH",".QhHHHHHHHHH",".QhHHHHHHHHH",".QhHHHHHhHHH",".QhhHHHHHHHH",
 "..QhHHHhHHHH","..QhhHHHHHHH","...QhhhHHHHH","....QQhhhhhh",".....QQQQQQQ",name='swept b')),
 (-2,-3,G("..........QQQQQQ........",
          "........QQhHHHHHQQ......",
          "......QQhHHHHJJJJHQQ....",
          ".....QhHHHHHHHJJJJHHQ...",
          "....QhHHHHHHHHHHJJJHHQ..",
          "...QhHHHHHHHHHHHHHHHHQ..",
          "..QhHHHHHHHHHHHHHHHHhQ..",
          "..QhHHHHHHHHHHHHHHhhQ...",
          "..QhHHHHHHHHHHHhhQQ.....",
          "..QhHHHHHHHHHQQQ........",
          "..QhHHHHHHhhQ...........",
          "..QhHHHHHhQ.............",
          "..QhhHHhhQ..............",
          "...QhhhhQ...............",
          "....QQQQ................",name='swept s')))
def ringlets(mask,shade_from=None):
    """fill a silhouette with 3x3 ringlets lit from the upper left, outline it, darken the far side"""
    R,W=len(mask),len(mask[0]);inm=lambda r,c:0<=r<R and 0<=c<W and mask[r][c]=='x';out=[]
    for r in range(R):
        row=''
        for c in range(W):
            if not inm(r,c):row+='.';continue
            if not(inm(r-1,c) and inm(r+1,c) and inm(r,c-1) and inm(r,c+1)):row+='Q';continue
            band=r//3;cc=(c+(band%2)*1)%3;rr=r%3
            ch='J' if (rr,cc)==(0,0) else 'h' if (rr,cc)==(2,2) else 'Q' if (rr,cc)==(2,0) and (band+c)%4==0 else 'H'
            if shade_from is not None and c>=shade_from:ch={'J':'H','H':'h'}.get(ch,ch)
            row+=ch
        out.append(row)
    return out
def mir(*half):return [r+r[::-1] for r in half]
CF=mir(".......xx..x",".....xxxxxxx","....xxxxxxxx","...xxxxxxxxx","..xxxxxxxxxx",".xxxxxxxxxxx",".xxxxxxxxxxx","xxxxxxxxxxxx","xxxxxxxxxxxx","xxxxxxxxxxxx",
 "xxxxx.xx.xx.","xxxx........","xxxx........",".xxx........","xxxx........",".xxx........","..x.........")
CB=mir(".......xx..x",".....xxxxxxx","....xxxxxxxx","...xxxxxxxxx","..xxxxxxxxxx",".xxxxxxxxxxx",".xxxxxxxxxxx","xxxxxxxxxxxx","xxxxxxxxxxxx","xxxxxxxxxxxx",
 "xxxxxxxxxxxx","xxxxxxxxxxxx",".xxxxxxxxxxx",".xxxxxxxxxxx","..xxxxxxxxxx","...xxxxxxxxx",".....xx.xx.x")
CS=["..........xx.xx.xx......","........xxxxxxxxxx......","......xxxxxxxxxxxxx.....",".....xxxxxxxxxxxxxxx....","....xxxxxxxxxxxxxxxxx...",
 "...xxxxxxxxxxxxxxxxxx...","..xxxxxxxxxxxxxxxxxxxx..",".xxxxxxxxxxxxxxxxxxxxx..",".xxxxxxxxxxxxxxxxxx.x...","xxxxxxxxxxxxxxxx.x......","xxxxxxxxxxxx.x..........",
 "xxxxxxxxxx..............","xxxxxxxxx...............",".xxxxxxx................","..xxxxx.................","...x.x.................."]
H('curls',(-2,-5,G(*ringlets(CF,15),name='curls f')),(-2,-5,G(*ringlets(CB,15),name='curls b')),(-2,-5,G(*ringlets(CS,17),name='curls s')))
LOCS_F=M("........QQQQ","......QQhHHH","....QQhHHJJH","...QhHHJJJHH","..QhHHJJHHHH","..QhHJJHHHHH",".QhHHJHHHHHH",".QhHHHHHHHHH",
 ".QhHQhHQhHQh",".QhHQhHQ.QQ.",".QhHQ.Q.....",".QhHQ.......",".QhhQ.......",".QHhQ.......",".QhhQ.......",".QhHQ.......","..QQ........",name='locs f')
LOCS_B=M("........QQQQ","......QQhHHH","....QQhHHJJH","...QhHHJJJHH","..QhHHJJHHHH","..QhHJJHHHHH",".QhHHJHHHHHH",".QhHHHHHHHHH",
 ".QhHQhHQhHQh",".QhHQhHQhHQh",".QhHQhHQhHQh",".QhhQhhQhhQh",".QHhQHhQHhQH",".QhhQhhQhhQh",".QhHQhHQhHQh",".QHhQHhQHhQH",".QhhQhhQhhQh",
 ".QhHQhHQhHQh","..QQ.QQ.QQ.Q",name='locs b')
H('locs',(-2,-2,LOCS_F),(-2,-2,LOCS_B),
 (-2,-2,G("..........QQQQQQ........",
          "........QQhHHHHHQQ......",
          "......QQhHHHHJJJHHQ.....",
          ".....QhHHHHHHHJJJHHQ....",
          "....QhHHHHHHHHHJJHHHQ...",
          "...QhHHHHHHHHHHHHHHHhQ..",
          "..QhHHHHHHHHHHHHHHhhhQ..",
          "..QhHQhHQhHHHHhhQQQQ....",
          "..QhHQhHQhHQQQQ.........",
          "..QhHQhHQhHQ............",
          "..QhhQhhQhhQ............",
          "..QHhQHhQHhQ............",
          "..QhhQhhQhhQ............",
          "..QhHQhHQhHQ............",
          "..QHhQHhQHhQ............",
          "..QhhQhhQhhQ............",
          "..QhHQhHQhHQ............",
          "...QQ.QQ.QQ.............",name='locs s')),
 fb=(-2,-2,M(*["............"]*17,".QhHQ.......",".QHhQ.......",".QhhQ.......","..QQ........",name='locs fb')))
LONG_TOP=["........QQQQ","......QQhHHH","....QQhHHJJH","...QhHHJJJHH","..QhHHJJHHHH","..QhHJJHHHHH",".QhHHJHHHHHH",".QhHHHHHHHHH"]
H('long',(-2,-2,M(*LONG_TOP,".QhHHHHHHhhh",".QhHHhQQQQQQ",".QhHQ.......",".QhHQ.......",".QhHQ.......",".QhHQ.......",".QhhQ.......",".QhhQ.......",".QhhQ.......",name='long f')),
 (-2,-2,M(*LONG_TOP,".QhHHHHHHHHH",".QhHHHHHHHHH",".QhHHHHHHHHH",".QhHHHHHhHHH",".QhHHHHHhHHH",".QhhHHHHhHHH",".QhhHHHHhHHH",".QhhHHHhhHHH",
 ".QhhhHHhhHHH",".QhhhHHhhHHh",".QhhhhHhhhHh","..QhhhhhhhhH","...QQQQQQQQQ",name='long b')),
 (-2,-2,G("..........QQQQQQ........",
          "........QQhHHHHHQQ......",
          "......QQhHHHHJJJHHQ.....",
          ".....QhHHHHHHHJJJHHQ....",
          "....QhHHHHHHHHHJJHHHQ...",
          "...QhHHHHHHHHHHHHHHHhQ..",
          "..QhHHHHHHHHHHHHHHhhhQ..",
          "..QhHHHHHHHHHHhhQQQQ....",
          "..QhHHHHHHHHQQQ.........",
          "..QhHHHHHHHQ............",
          "..QhHHHHHHhQ............",
          "..QhHHHHHhhQ............",
          "..QhhHHHHhhQ............",
          "..QhhHHHhhhQ............",
          "..QhhHHHhhhQ............",
          "..QhhhHHhhhQ............",
          "..QhhhhHhhhQ............",
          "..QhhhhhhhhQ............",
          "...QQQQQQQQ.............",name='long s')),
 fb=(-2,-2,M(*["............"]*15,".QhhQ.......",".QhHhQ......",".QhHhQ......",".QhhhQ......","..QQQ.......",name='long fb')))
BRAID_TOP=["........QQQQ","......QQhHHH","....QQhHHJJH","...QhHHJJJHH","..QhHHJJHHHH","..QhHJJHHHHH",".QhHHJHHHHHH",".QhHHHHHHHHH"]
H('braid',(-2,-2,M(*BRAID_TOP,".QhHHhQQQQQQ",".QhhQ.......",".Qhh........",".Qh.........","..Q.........",name='braid f')),
 (-2,-2,M(*BRAID_TOP,".QhHHhHHHHhH",".QhhHHhHHhHH","..QhhHHhhHHH","...QQhHHHHHh",".....QQQQQQQ",
  "..........QJ","..........Qh","..........QJ","..........Qh","..........QJ","..........Qh","..........QJ","...........Q",name='braid b',shade=False)),
 (-2,-2,G("..........QQQQQQ........",
          "........QQhHHHHHQQ......",
          "......QQhHHHHJJJHHQ.....",
          ".....QhHHHHHHHJJJHHQ....",
          "....QhHHHHHHHHHJJHHHQ...",
          "...QhHHHHHHHHHHHHHHHhQ..",
          "..QhHHHHHHHHHHHHHHhhhQ..",
          "..QhHHHHHHHHHHhhQQQQ....",
          "..QhHHHHHHHHQQQ.........",
          "..QhHHHHHhhQ............",
          ".QJHQhHHhQ..............",
          ".QhHQQhhQ...............",
          ".QJHQ.QQ................",
          ".QhHQ...................",
          ".QJHQ...................",
          ".QhHQ...................",
          ".QJHQ...................",
          "..QQ....................",name='braid s')))
BUN=["..........QQ","........QQhH","........QhHJ","........QhHH","........QQhh","..........QQ"]
H('bun',(-2,-7,M(*BUN,*BRAID_TOP,".QhHHhQQQQQQ",".QhhQ.......",".Qhh........",".Qh.........","..Q.........",name='bun f')),
 (-2,-7,M(*BUN,*BRAID_TOP,".QhHHhHHHHhH",".QhhHHhHHhHH","..QhhHHhhHHH","...QQhhhhhhh",".....QQQQQQQ",name='bun b')),
 (-2,-7,G("..........QQQQ..........",
          "........QQhHHJQ.........",
          "........QhHHJJQ.........",
          "........QhHHHHQ.........",
          "........QQhhhQQ.........",
          "..........QQQQQQ........",
          "........QQhHHHHHQQ......",
          "......QQhHHHHJJJHHQ.....",
          ".....QhHHHHHHHJJJHHQ....",
          "....QhHHHHHHHHHJJHHHQ...",
          "...QhHHHHHHHHHHHHHHHhQ..",
          "..QhHHHHHHHHHHHHHHhhhQ..",
          "..QhHHHHHHHHHHhhQQQQ....",
          "..QhHHHHHHHHQQQ.........",
          "..QhHHHHHhhQ............",
          "...QhhhhhQ..............",
          "....QQQQQ...............",name='bun s')))
SHAVE_TOP=["........QQQQ","......QQhhhh","....QQhhhHhh","...QhhhHhhhh","..QhhHhhhhhh","..Qhhhhhhhhh",".Qhhhhhhhhhh"]
H('shaved',(-2,-2,M(*SHAVE_TOP,".Qh.........",name='shaved f',shade=False)),
 (-2,-2,M(*SHAVE_TOP,".Qhhhhhhhhhh",".Qhhhhhhhhhh",".Qhhhhhhhhhh","Qhhhhhhhhhhh","Qhhhhhhhhhhh",".Qhhhhhhhhhh","..QQhhhhhhhh","....QQQQQQQQ",name='shaved b',shade=False)),
 (-2,-2,G("..........QQQQQQ........",
          "........QQhhhhhhQQ......",
          "......QQhhhhHhHhhhQ.....",
          ".....QhhhhhhhhhhhhhQ....",
          "....QhhhhhhhhhhhhhhhQ...",
          "...QhhhhhhhhhhhhhQQQ....",
          "..QhhhhhhhhhhQQQ........",
          "..QhhhhhhhQQ............",
          "..QhhhhhhQ..............",
          "..Qhhh.Q................",
          "..Qhh...................",
          "..QhQ...................",name='shaved s')))
HAIR['none']={'f':None,'b':None,'s':None}
NAMES={'crop':'Crop','swept':'Swept','curls':'Curls','locs':'Locs','long':'Long','braid':'Braid','bun':'Bun','shaved':'Shaved','none':'Bare'}
for k,v in HAIR.items():v['n']=NAMES[k]

# ---------------- facial hair (20 wide, head coordinates) ----------------
E20="."*20
BEARD={'none':{'n':'None','f':None,'s':None},
 'stubble':{'n':'Stubble','f':(0,0,G(*[E20]*11,"..h..............h..","..hh............hh..","...h.h.h....h.h.h...","....h.h.h..h.h.h....",".....h.h.hh.h.h.....",E20,E20,name='stub f')),
            's':(0,0,G(*[E20]*11,"........h...........","........hh.h.h......","........h.h.h.h.h...",".........h.h.h.h....","..........h.h.h.....",E20,E20,name='stub s'))},
 'moustache':{'n':'Moustache','f':(0,0,G(*[E20]*13,".......QQhhQQ.......","......QhHHHHhQ......","......Qh....hQ......",E20,E20,name='mo f')),
              's':(0,0,G(*[E20]*13,"...............QQQ..","..............QhHHQ.","..............QhQ...",E20,E20,name='mo s'))},
 'beard':{'n':'Full beard','f':(0,0,G(*[E20]*9,".Qh..............hQ.",".QhH............HhQ.",".QhHH..........HHhQ.",".QhHHH........HHHhQ.",".QhHHHQQhhhhQQHHHhQ.","..QhHHHh....hHHHhQ..","..QhHHHHhhhhHHHHhQ..","...QhHHHHHHHHHHhQ...","....QhhHHHHHHhhQ....",".....QQhhhhhhQQ.....",".......QQQQQQ.......",name='beard f')),
          's':(0,0,G(*[E20]*9,"..Qh................","..QhH...............","..QhHH..............","..QhHHHH..........Q.","..QhHHHHHHHHQQhhhQ..","..QhHHHHHHHHHHh.QQ..","...QhHHHHHHHHHHHQ...","....QhHHHHHHHHHhQ...",".....QhhhHHHHhhQ....","......QQhhhhhQQ.....","........QQQQQ.......",name='beard s'))},
 'goatee':{'n':'Goatee','f':(0,0,G(*[E20]*13,".......QQhhQQ.......","......QhHHHHhQ......",".......Q....Q.......","........QhhQ........","........QhHQ........",".........QQ.........",name='goat f')),
           's':(0,0,G(*[E20]*13,"...............QQQ..","..............QhHHQ.","..............Q.Q...","..............QhQ...","..............QhQ...","...............Q....",name='goat s'))}}

# anchors for gear in later sections: where a hat sits, where the hand holds, per view
ANCHOR={'head':{'f':[HX+10,HY],'b':[HX+10,HY],'s':[HX+11,HY]},'hand':{'f':[BX+4,BY+11],'s':[BX+11,BY+11],'sA':[BX+8,BY+11],'sC':[BX+13,BY+11]}}
def export():
    hair={k:{kk:(list(vv[:2])+[vv[2]] if isinstance(vv,tuple) else vv) for kk,vv in v.items()} for k,v in HAIR.items()}
    beard={k:{kk:(list(vv[:2])+[vv[2]] if isinstance(vv,tuple) else vv) for kk,vv in v.items()} for k,v in BEARD.items()}
    return {'v':2,'cell':CELL,'at':{'hx':HX,'hy':HY,'bx':BX,'by':BY,'cut':13},'anchor':ANCHOR,'head':{'f':HEAD_F,'b':HEAD_B,'s':HEAD_S},'face':{'f':FACE_F,'s':FACE_S},
      'body':BODY,'hair':hair,'beard':beard,'skin':A32.SKIN,'hairc':A32.HAIRC,'eyes':A32.EYES,'cloth':A32.CLOTH,'legs':A32.LEGS,'shoes':A32.SHOES}
if __name__=='__main__':
    json.dump(export(),open('/home/claude/avatar/avatar48.json','w'),separators=(',',':'));print('ok')
