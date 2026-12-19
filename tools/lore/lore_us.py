# Lore for the national tiles: a myth and a sourced record for every Reach, a line for every ground with Rounds, and a
# relic for every Reach that holds a fitting working place. Anchor or nothing: a myth binds to a real place in the record,
# or the Reach keeps its record alone. Alaska, Hawaii and the Caribbean stay record only.
import json,glob,re,math,hashlib,collections,sys,random
sys.path.insert(0,'/home/claude/long-water/tools/lore');sys.path.insert(0,'/home/claude/long-water/tools/ohio')
from reach_motifs import RM
from park_motifs import PKM
from relic_kinds import RK
from motifs import BANNED
from shapely.geometry import shape,Point
from shapely.strtree import STRtree
APP='/home/claude/blueblaze/app'
SLOT=re.compile(r'\{(\w+)\}')
def lint(lib,need):
    bad=[]
    for mid,t in lib:
        s={x.lower() for x in SLOT.findall(t)}
        if not s&need:bad.append((mid,'binds to nothing real'))
        if re.search(BANNED,t,re.I):bad.append((mid,'banned: '+re.search(BANNED,t,re.I)[0]))
        if len(re.findall(r'[.!?](\s|$)',t))>3:bad.append((mid,'over three sentences'))
        if re.search(r'\d',SLOT.sub('',t)):bad.append((mid,'a number not from the record'))
        if re.search(r'(?<![Tt]he )\{reach\}',t):bad.append((mid,'{reach} without its article'))
    return bad
WORD='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n):
    if n<20:return WORD[n]
    if n<100:return TENS[n//10]+('-'+WORD[n%10] if n%10 else '')
    h,r=divmod(n,100);return('a hundred' if h==1 else WORD[h]+' hundred')+(' and '+words(r) if r else '')
def miles(m):
    q=round(m*4)/4
    if q<=.25:return 'a quarter of a mile'
    if q==.5:return 'half a mile'
    if q==.75:return 'three quarters of a mile'
    w=int(q);fr={.25:' and a quarter',.5:' and a half',.75:' and three quarters'}.get(q-w,'')
    return 'a mile'+fr if w==1 else words(w)+fr+' miles'
def fill(t,v):
    need={x.lower() for x in SLOT.findall(t)}
    if not need<=set(v):return None
    out=SLOT.sub(lambda m:(v[m[1].lower()][0].upper()+v[m[1].lower()][1:]) if m[1][0].isupper() else v[m[1]],t)
    return out[0].upper()+out[1:]
H=lambda *a:int(hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest(),16)
REGION=dict(zip(['%02d'%i for i in range(1,22)],['New England','Mid-Atlantic','South Atlantic-Gulf','Great Lakes','Ohio','Tennessee','Upper Mississippi','Lower Mississippi','Souris-Red-Rainy','Missouri','Arkansas-White-Red','Texas-Gulf','Rio Grande','Upper Colorado','Lower Colorado','Great Basin','Pacific Northwest','California','Alaska','Hawaii','Caribbean']))
HELD={'19','20','21','22'}
WBD='https://www.usgs.gov/national-hydrography/watershed-boundary-dataset'
# ---- the record we hold
HF=[];[HF.extend(json.load(open(f))['features']) for f in glob.glob('/home/claude/us/huc/*.json')]
HG={f['properties']['huc8']:shape(f['geometry']) for f in HF};HN={f['properties']['huc8']:f['properties']['name'] for f in HF}
HP=list(HG.values());HK=list(HG.keys());HT=STRtree(HP)
def huc_at(lat,lng):
    p=Point(lng,lat)
    for i in HT.query(p):
        if HP[i].contains(p):return HK[i]
def sqmi(g):return g.area*111.32*111.32*math.cos(math.radians(g.centroid.y))/2.58999
SEALS=collections.defaultdict(list);REACH={}
for f in glob.glob(APP+'/packs/*.json'):
    if f.endswith('index.json'):continue
    t=json.load(open(f))
    for s in t['seals']:SEALS[s['reach']].append(s)
    for r in t['reaches']:REACH[r['id']]=r
BASE=json.load(open(APP+'/reaches.json'))
for s in BASE['seals']:SEALS[s['reach']].append(s)
for r in BASE['reaches']:
    if r.get('myth') or r['id'] not in REACH:REACH[r['id']]=r
year=lambda s:int(m[1]) if (m:=re.search(r'\bDated (\d{4})\b',s.get('fact') or '')) and 1650<int(m[1])<=2026 else None
def vals(s,reach):
    v={'place':s['name'],'reach':rname(reach)}
    y=year(s)
    if y:v['year']=str(y);a=2026-y;v['age']=words(a)+' years' if a>=20 else None
    return {k:x for k,x in v.items() if x}
KPRI={'mill':6,'lock':6,'dam':5,'covered bridge':6,'bridge':4,'station':4,'courthouse':4,'hall':3,'theater':3,'library':3,'tower':3,'lighthouse':5,'falls':4,'spring':3,'district':2,'museum':2,'building':2,'park':1,'preserve':1,'gate':2}
BUILT={'mill','lock','dam','covered bridge','bridge','station','courthouse','hall','theater','library','tower','lighthouse','building','gate','museum'}
def rname(rid):
    n=(REACH.get(rid) or {'name':HN.get(rid,'')+' Reach'})['name']
    while re.search(r',[^,]+ Reach$',n):n=re.sub(r',[^,]+( Reach)$',r'\1',n)
    return n
KW=r'\s+(Railroad Station|Railway Station|Union Station|Station|Depot|Railroad Depot|Passenger Depot|Covered Bridge|Bridge|Mill|Mills|Grist Mill|Lock|Locks|Dam|Lighthouse|Light|Tower|Falls|Spring|Springs)$'
def relic_name(nm,s):
    sh=re.sub(KW,'',re.sub(r'\s*\(.*\)$','',s['name'])).strip()
    sh=re.sub(r'^(The|Old)\s+','',sh)
    return nm.replace('The ','The '+sh+' ',1) if sh and len(sh.split())<=2 and len(sh)<=18 and sh!=s['name'] else nm
def anchors(rid):
    L=[s for s in SEALS.get(rid,[]) if s.get('myth') and not s.get('own')]
    return sorted(L,key=lambda s:(-(KPRI.get(s.get('sort'),1)+(2 if year(s) else 0)+(1 if 'wikipedia' in (s.get('src') or '') else 0)),H(rid,s['id'])))
def reach_lore():
    out={};used=collections.defaultdict(set)
    for rid in sorted(set(REACH)|set(SEALS)):
        r=REACH.get(rid,{'id':rid,'name':HN.get(rid,rid)+' Reach'});rec=[]
        g=HG.get(rid)
        if g:rec.append([f"Its boundary is hydrologic unit {rid} in the U.S. Geological Survey's Watershed Boundary Dataset, about {round(sqmi(g),-1 if sqmi(g)<1000 else -2):,.0f} square miles.",WBD])
        if rid[:2] in REGION:rec.append([f"Its water drains to the {REGION[rid[:2]]} region, one of the 21 water resource regions the Survey divides the country into.",WBD])
        dated=[(year(s),s) for s in SEALS.get(rid,[]) if year(s) and s.get('sort') in BUILT]
        if dated:y,s=min(dated,key=lambda x:x[0]);rec.append([f"The earliest-built place among its seals is {s['name']}, dated {y}.",s.get('src') or ''])
        nr=sum(1 for s in SEALS.get(rid,[]) if 'National Register' in (s.get('fact') or ''))
        if nr>=2:rec.append([f"{words(nr).capitalize()} of the places marked as its seals are on the National Register of Historic Places.",'https://www.nps.gov/subjects/nationalregister/database-research.htm'])
        myth=None;mid=None;anc=None
        if r.get('myth'):myth=r['myth'];mid='hand'
        elif rid[:2] not in HELD:
            for s in anchors(rid)[:6]:
                v=vals(s,rid)
                for m,t in sorted(RM,key=lambda m:H(rid,s['id'],m[0])):
                    if m in used[rid[:4]]:continue
                    x=fill(t,v)
                    if x:myth,mid,anc=x,m,s['name'];used[rid[:4]].add(m);break
                if myth:break
        out[rid]={'name':r['name'],'myth':myth,'motif':mid,'anchor':anc,'facts':r.get('facts') or rec,'held':rid[:2] in HELD}
    return out
def clean_round(n):return bool(re.fullmatch(r"[A-Z][A-Za-z'’ .&-]{2,40}",n)) and len(n.split())<=5 and bool(re.search(r'\b(Trail|Loop|Walk|Way|Circuit|Path)$',n)) and not re.search(r'\b(Trails|Track|Course|Network)\b',n)
def the(n):return n if n.lower().startswith('the ') else 'the '+n
def park_lore():
    out={};used=collections.defaultdict(set)
    for f in glob.glob(APP+'/rounds/*.json'):
        if f.endswith('index.json'):continue
        t=json.load(open(f));by=collections.defaultdict(list)
        for r in t['rounds']:by[r['g']].append(r)
        for g in t['grounds']:
            rs=sorted([r for r in by[g['id']] if clean_round(r['n'])],key=lambda r:(abs(r['mi']-1.5),r['id']))
            rid=huc_at(g['lat'],g['lng'])
            if not rs or not rid or rid[:2] in HELD:continue
            r=rs[0];v={'park':g['n'],'round':the(r['n']),'mi':miles(r['mi']),'reach':rname(rid)}
            for m,tx in sorted(PKM,key=lambda m:H(g['id'],m[0])):
                if m in used[rid]:continue
                x=fill(tx,v)
                if x and len(x)<=300:out[g['id']]={'n':g['n'],'line':x,'motif':m,'round':r['n'],'mi':r['mi'],'reach':v['reach']};used[rid].add(m);break
    return out
def relics():
    out={};used=collections.defaultdict(set)
    for rid in sorted(SEALS):
        if rid[:2] in HELD or any(x['reach']==rid for x in BASE['relics']):continue
        c=[s for s in anchors(rid) if s.get('sort') in RK and year(s) and not s['id'].startswith('relic') and not re.search(r'windmill|power',s['name'],re.I)]
        for s in c[:4]:
            v=vals(s,rid);done=False
            for k,nm,tx in sorted(RK[s['sort']],key=lambda x:H(rid,x[0])):
                if k in used[rid[:4]]:continue
                x=fill(tx,v)
                if x:out[rid]={'id':'relic-'+s['id'],'seal':s['id'],'reach':rid,'name':relic_name(nm,s),'place':s['name'],'lat':s['lat'],'lng':s['lng'],'r':40,'fact':s.get('fact'),'src':s.get('src'),'myth':x,'motif':k};used[rid[:4]].add(k);done=True;break
            if done:break
    return out
if __name__=='__main__':
    bad=lint([(m,t) for m,t in RM],{'place','year','age'})+lint([(m,t) for m,t in PKM],{'round','mi'})+lint([(k,t) for L in RK.values() for k,n,t in L],{'place','year','age','reach'})
    print('lint:',bad or 'clean')
    R=reach_lore();P=park_lore();K=relics()
    print('reaches',len(R),'with myth',sum(1 for x in R.values() if x['myth']),'hand',sum(1 for x in R.values() if x['motif']=='hand'),'held',sum(1 for x in R.values() if x['held']),'motif use',collections.Counter(x['motif'] for x in R.values()).most_common(4))
    print('parks',len(P),'relics',len(K),collections.Counter(x['motif'] for x in K.values()).most_common(5))
    json.dump({'reaches':R,'parks':P,'relics':K},open('/home/claude/lore_all.json','w'),ensure_ascii=False)
